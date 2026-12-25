// SPDX-License-Identifier: GPL-2.0-or-later
// Settings, self-test and display animations. To draw something else, define oled_task_user() in the keymap and return false.
#include "lunet.h"
#ifdef VIA_ENABLE
#    include "via.h"
#endif

// Settings, kept in the EEPROM
#define CONFIG_MAGIC 0x4D // anything else means "never saved"

typedef union {
    uint32_t raw;
    struct {
        uint8_t magic;
        uint8_t screen;
        uint8_t brightness;
        uint8_t encoder_30;
    };
} lunet_config_t;

static lunet_config_t config = {.magic = CONFIG_MAGIC, .screen = LUNET_DISPLAY_SCREEN, .brightness = LUNET_DISPLAY_BRIGHTNESS, .encoder_30 = LUNET_ENCODER_30};

static uint8_t  fkey      = 0; // last F1 to F12 pressed, 0 for none
static uint32_t fkey_time = 0;

#define BOOT_HOLD_MS 2000 // QK_BOOT only works when held for this long
static bool     boot_down = false;
static uint32_t boot_time = 0;

static bool testing = false, type_report = false;

#define FIRST_TEST_MS 2000 // on the first power-on, a display that answers this late still gets the self-test
static bool     test_pending = false;
static uint32_t first_on     = 0;

static void config_save(void) {
    eeconfig_update_kb(config.raw);
}

bool lunet_encoder_30(void) {
    return config.encoder_30;
}

static void selftest_begin(void) {
#ifdef OLED_ENABLE
    type_report = !lunet_display_present();
#else
    type_report = true;
#endif
    if (type_report) send_string("LUNET TEST - PRESS EVERY KEY AND TURN THE KNOB, THEN HOLD ONE KEY FOR 2 SECONDS. ");
    lunet_selftest_start(!type_report);
    testing = true;
}

void keyboard_post_init_kb(void) {
    const lunet_config_t saved = {.raw = eeconfig_read_kb()};
    test_pending               = false;
    if (saved.magic == CONFIG_MAGIC && saved.screen < SCREEN_COUNT && saved.encoder_30 < 2) {
        config = saved;
    } else {
#ifdef OLED_ENABLE
        // first time on: test the build, if there is a display to show it (it may answer a little later)
        first_on     = timer_read32();
        test_pending = !lunet_display_present();
        if (!test_pending) selftest_begin();
#endif
    }
    keyboard_post_init_user();
}

void housekeeping_task_kb(void) {
    if (boot_down && timer_elapsed32(boot_time) >= BOOT_HOLD_MS) {
        boot_down = false;
        reset_keyboard();
    }

    if (testing && !lunet_selftest_active()) {
        testing = false;
        config_save(); // the test only starts by itself once
        if (type_report) {
            for (uint8_t i = 0; lunet_selftest_message(i); i++) {
                send_string(lunet_selftest_line(0));
                send_string(" - ");
                send_string(lunet_selftest_line(1));
                send_string(". ");
            }
            if (!lunet_selftest_message(0)) send_string("ALL OK. ");
        }
    }

#ifdef OLED_ENABLE
    // Set the display up again when it answers after missing its setup: plugged back, or slower than the keyboard at
    // power on (QMK tries oled_init() only once). A display that took its setup is left alone.
    static bool     present = true;
    static uint32_t checked = 0;
    if (timer_elapsed32(checked) >= 250) {
        checked         = timer_read32();
        const bool here = lunet_display_present();
        if (here && (!present || lunet_display_lost())) {
            oled_init(OLED_ROTATION_0);
            // oled_init() leaves the display at full brightness but QMK still remembers the old value and would not
            // send it again: tell it, so that the next drawing sends the saved brightness
            oled_set_brightness(OLED_BRIGHTNESS);
        }
        present = here;
        if (timer_elapsed32(first_on) >= FIRST_TEST_MS) test_pending = false;
        if (here && test_pending) {
            test_pending = false;
            selftest_begin();
        }
    }
#endif
    housekeeping_task_user();
}

bool process_record_kb(uint16_t keycode, keyrecord_t *record) {
    if (!process_record_user(keycode, record)) return false;
    if (keycode >= KC_F1 && keycode <= KC_F12 && record->event.pressed) {
        fkey      = keycode - KC_F1 + 1;
        fkey_time = timer_read32();
    }
    switch (keycode) {
        case DISP_NXT:
            if (record->event.pressed) {
                config.screen = (config.screen + 1) % SCREEN_COUNT;
                config_save();
            }
            return false;
        case LN_KNOB:
            if (record->event.pressed) {
                config.encoder_30 = !config.encoder_30;
                config_save();
            }
            return false;
        case LN_TEST:
            if (record->event.pressed) selftest_begin();
            return false;
        case QK_BOOT: // a slip of the finger must not stop the keyboard
            boot_down = record->event.pressed;
            boot_time = timer_read32();
            return false;
    }
    return true;
}

#ifdef VIA_ENABLE
// A saved keymap is kept for as long as the build date is the same, and all variants of a release share it: without this,
// flashing another variant would leave the keymap of the previous one. Lunet has no layout options, so they hold the variant.
void via_init_kb(void) {
    if (via_get_layout_options() != VIA_EEPROM_LAYOUT_OPTIONS_DEFAULT) via_eeprom_set_valid(false);
}

enum { VALUE_SCREEN = 1, VALUE_BRIGHTNESS, VALUE_ENCODER };

// data = [command, channel, value id, value]
void via_custom_value_command_kb(uint8_t *data, uint8_t length) {
    if (data[1] == id_custom_channel) {
        switch (data[0]) {
            case id_custom_set_value:
                if (data[2] == VALUE_SCREEN && data[3] < SCREEN_COUNT) config.screen = data[3];
                if (data[2] == VALUE_BRIGHTNESS) config.brightness = data[3];
                if (data[2] == VALUE_ENCODER && data[3] < 2) config.encoder_30 = data[3];
                return;
            case id_custom_get_value:
                if (data[2] == VALUE_SCREEN) data[3] = config.screen;
                if (data[2] == VALUE_BRIGHTNESS) data[3] = config.brightness;
                if (data[2] == VALUE_ENCODER) data[3] = config.encoder_30;
                return;
            case id_custom_save:
                config_save();
                return;
        }
    }
    data[0] = id_unhandled;
}
#endif

#ifdef OLED_ENABLE
#    include OLED_FONT_H
#    include "art.h"

oled_rotation_t oled_init_kb(oled_rotation_t rotation) {
    return oled_init_user(LUNET_OLED_ROTATION);
}

// Everything is drawn here first; only the parts that changed go to the display
#    define WIDTH 64
#    define HEIGHT 32
static uint8_t frame[WIDTH * HEIGHT / 8];

static void pixel(int16_t x, int16_t y, bool on) {
    if (x < 0 || x >= WIDTH || y < 0 || y >= HEIGHT) return;
    uint8_t *const byte = &frame[x + y / 8 * WIDTH];
    const uint8_t  bit  = 1 << (y % 8);
    *byte               = on ? *byte | bit : *byte & ~bit;
}

static void draw_art(int16_t left, int16_t top, const char *const rows[], uint8_t count) {
    for (uint8_t y = 0; y < count; y++) {
        for (uint8_t x = 0; rows[y][x]; x++) {
            if (rows[y][x] != ' ') pixel(left + x, top + y, rows[y][x] == '#');
        }
    }
}
#    define DRAW(x, y, art) draw_art(x, y, art, ARRAY_SIZE(art))

static void draw_text(int16_t left, int16_t top, uint8_t scale, const char *text) {
    for (; *text; text++, left += scale * OLED_FONT_WIDTH) {
        for (uint8_t x = 0; x < scale * OLED_FONT_WIDTH; x++) {
            const uint8_t column = pgm_read_byte(&font[(uint8_t)*text * OLED_FONT_WIDTH + x / scale]);
            for (uint8_t y = 0; y < scale * 8; y++) {
                if ((column >> (y / scale)) & 1) pixel(left + x, top + y, true);
            }
        }
    }
}

// Triangle whose tip is at (x, y), pointing to (dx, dy)
static void draw_arrow(int16_t x, int16_t y, int8_t dx, int8_t dy, uint8_t size) {
    for (int8_t i = 0; i < size; i++) {
        for (int8_t j = -i; j <= i; j++) {
            pixel(x - dx * i + dy * j, y - dy * i + dx * j, true);
        }
    }
}

static void draw_z(int16_t x, int16_t y, uint8_t size) {
    for (uint8_t i = 0; i < size; i++) {
        pixel(x + i, y, true);
        pixel(x + size - 1 - i, y + i, true);
        pixel(x + i, y + size - 1, true);
    }
}

// Crescent moon: outer disc minus a shifted disc
static void draw_moon(int16_t left, int16_t top, int16_t size) {
    const int16_t r = size - 1, cut = size * 19 / 24;
    for (int16_t y = 0; y < size; y++) {
        for (int16_t x = 0; x < size; x++) {
            const int16_t ax = 2 * x - r, ay = 2 * y - r, bx = ax - size * 10 / 24, by = ay + size * 4 / 24;
            if (ax * ax + ay * ay <= r * r && bx * bx + by * by > cut * cut) pixel(left + x, top + y, true);
        }
    }
}

// Each star shines for a moment and then blinks, in a 2.4 s loop
static void draw_stars(const uint8_t stars[][2], uint8_t count, uint32_t t) {
    for (uint8_t i = 0; i < count; i++) {
        const uint8_t x = stars[i][0], y = stars[i][1], phase = (t / 400 + i) % 6;
        if (phase == 5) continue;
        pixel(x, y, true);
        if (phase == 2) {
            pixel(x - 1, y, true);
            pixel(x + 1, y, true);
            pixel(x, y - 1, true);
            pixel(x, y + 1, true);
        }
    }
}

// Asleep under the moon: breathes and lets three Z go, in a 2.4 s loop
static void draw_sleeping_cat(uint32_t t) {
    static const uint8_t stars[][2] = {{10, 5}, {60, 28}, {19, 9}, {45, 27}, {2, 10}};
    draw_moon(46, 9, 16);
    draw_stars(stars, ARRAY_SIZE(stars), t);
    if (t % 2400 < 1200) {
        DRAW(0, 14, cat_sleep_in);
    } else {
        DRAW(0, 14, cat_sleep_out);
    }
    for (uint8_t i = 0; i < 3; i++) {
        const uint16_t age = (t + i * 800) % 2400;
        if (age < 2100) draw_z(24 + age / 75 + (age / 300) % 2, 13 - age / 160, 3 + age / 700);
    }
}

static void draw_night(uint32_t t) {
    static const uint8_t stars[][2] = {{6, 6}, {13, 24}, {52, 5}, {58, 17}, {49, 27}, {3, 16}};
    draw_moon(20, 4, 24);
    draw_stars(stars, ARRAY_SIZE(stars), t);
}

// Jumps that fade out: height in pixels
static uint8_t bounce(uint32_t t) {
    static const uint8_t heights[] = {0, 4, 7, 8, 7, 4, 0, 3, 4, 3, 0, 1, 1, 0};
    return t / 50 < ARRAY_SIZE(heights) ? heights[t / 50] : 0;
}

// The Caps Lock symbol jumps on the right side
static void draw_caps(uint32_t t) {
    const int16_t top = 9 - bounce(t);
    draw_arrow(47, top, 0, -1, 10);
    for (int8_t x = -4; x <= 4; x++) {
        for (uint8_t y = 10; y < 15; y++) {
            pixel(47 + x, top + y, true);
        }
        for (uint8_t y = 0; y < 3; y++) {
            pixel(47 + x, 26 + y, true);
        }
    }
}

// Arrows for NAV, spinning digits for NUM, "Fn" for FUN and the number of any other layer
static void draw_layer(uint8_t layer, uint32_t t) {
    static const int8_t sides[4][2] = {{0, -1}, {1, 0}, {0, 1}, {-1, 0}};
    char                text[]      = "123";

    switch (layer) {
        case 1:
            for (uint8_t i = 0; i < 4; i++) {
                const uint8_t reach = (t / 150) % 4 == i ? 15 : 12;
                draw_arrow(47 + sides[i][0] * reach, 16 + sides[i][1] * reach, sides[i][0], sides[i][1], 6);
            }
            break;
        case 2:
            for (uint8_t i = 0; i < 3; i++) { // each digit stops a little after the previous one
                if (t < 400 + i * 250) text[i] = '0' + (t / 50 * 3 + i * 4) % 10;
            }
            draw_text(30, 9, 2, text);
            break;
        case 3:
            draw_text(30, 6 - bounce(t) / 2, 3, "Fn");
            break;
        default:
            text[0] = 'L';
            text[1] = '0' + layer / 10;
            text[2] = '0' + layer % 10;
            draw_text(30, 9 - bounce(t), 2, text);
    }
}

static void draw_fkey(uint32_t t) {
    char text[4] = "F";
    if (fkey < 10) {
        text[1] = '0' + fkey;
        draw_text(30, 6 - bounce(t) / 2, 3, text);
    } else {
        text[1] = '1';
        text[2] = '0' + fkey - 10;
        draw_text(30, 9 - bounce(t), 2, text);
    }
}

typedef enum { ASLEEP, CAPS, LAYER, FKEY } mood_t;

static void draw_frame(void) {
    static mood_t   mood  = ASLEEP;
    static uint8_t  layer = 0;
    static uint32_t since = 0, awake_since = 0; // start of the current animation; when the cat woke up

    const uint32_t now       = timer_read32();
    const uint8_t  new_layer = get_highest_layer(layer_state);
    mood_t         new_mood  = ASLEEP;

    if (fkey && timer_elapsed32(fkey_time) >= 900) fkey = 0;
    if (fkey) {
        new_mood = FKEY;
    } else if (new_layer) {
        new_mood = LAYER;
    } else if (host_keyboard_led_state().caps_lock) {
        new_mood = CAPS;
    }
    if (new_mood != mood || new_layer != layer) {
        if (mood == ASLEEP) awake_since = now;
        since = now;
        mood  = new_mood;
        layer = new_layer;
    }

    memset(frame, 0, sizeof(frame));
    const uint32_t t = now - since, awake = now - awake_since;
    if (mood == ASLEEP) {
        if (config.screen == SCREEN_CAT) draw_sleeping_cat(t);
        if (config.screen == SCREEN_MOON) draw_night(t);
        return;
    }

    const int16_t top = awake < 200 ? 32 - awake * 26 / 200 : 6; // the cat pops up from below
    if (mood == CAPS && t < 700 && t / 175 % 2 == 0) {
        DRAW(0, top, cat_meow);
    } else if (awake % 2400 > 2250) {
        DRAW(0, top, cat_blink);
    } else {
        DRAW(0, top, cat_awake);
    }
    if (mood == CAPS) draw_caps(t);
    if (mood == LAYER) draw_layer(layer, t);
    if (mood == FKEY) draw_fkey(timer_elapsed32(fkey_time));
}

// Map of the two halves: hollow square = not pressed yet. The knob is the column of three on the right half
static void draw_selftest(void) {
    static const uint8_t tops[] = {3, 3, 1, 0, 1, 2}; // the stagger of the board
    for (uint8_t row = 0; row < MATRIX_ROWS; row++) {
        for (uint8_t col = 0; col < MATRIX_COLS; col++) {
            const uint8_t r = row % 3;
            if (row == 2 && col == 7) continue;
            uint8_t x = col * 4, y = r * 4;
            if (col < 6) {
                y += tops[col];
            } else if (col == 7) {
                x = 24;
                y += 2;
            } else {
                x = 13 + r * 4;
                y = 13 + r / 2;
            }
            if (row >= 3) x = 61 - x;
            for (uint8_t i = 0; i < 9; i++) {
                if (i != 4 || lunet_selftest_seen(row, col)) pixel(x + i % 3, y + i / 3, true);
            }
        }
    }
    lunet_selftest_page();
    draw_text(2, 17, 1, lunet_selftest_line(0));
    draw_text(2, 25, 1, lunet_selftest_line(1));
}

bool oled_task_kb(void) {
    if (lunet_selftest_active()) {
        oled_on();
        oled_set_brightness(config.brightness);
        memset(frame, 0, sizeof(frame));
        draw_selftest();
        oled_write_raw((const char *)frame, sizeof(frame));
        return false;
    }
    // An animation would keep the display on forever, so it stops when nobody is typing. Any key turns it on again.
    const bool idle = LUNET_DISPLAY_TIMEOUT > 0 && last_input_activity_elapsed() > LUNET_DISPLAY_TIMEOUT;
    if (idle || config.screen == SCREEN_OFF) {
        oled_off();
        return false;
    }
    oled_on();
    oled_set_brightness(config.brightness); // only sent when it changes

    if (oled_task_user()) {
        draw_frame();
        oled_write_raw((const char *)frame, sizeof(frame));
    }
    return false;
}
#endif

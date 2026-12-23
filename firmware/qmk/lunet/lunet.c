// SPDX-License-Identifier: GPL-2.0-or-later
// Display screens and their settings. To draw something else, define oled_task_user() in the keymap and return false.
#include "lunet.h"
#ifdef VIA_ENABLE
#    include "via.h"
#endif
#ifdef ENCODER_MAP_ENABLE
#    include "keymap_introspection.h"
#endif

#ifdef OLED_ENABLE
#    include OLED_FONT_H

#    define CONFIG_MAGIC 0x4C // anything else in the EEPROM means "never saved"

typedef union {
    uint32_t raw;
    struct {
        uint8_t magic;
        uint8_t screen;
        uint8_t brightness;
    };
} display_config_t;

static display_config_t config = {.magic = CONFIG_MAGIC, .screen = LUNET_DISPLAY_SCREEN, .brightness = LUNET_DISPLAY_BRIGHTNESS};

static void config_save(void) {
    eeconfig_update_kb(config.raw);
}

void keyboard_post_init_kb(void) {
    const display_config_t saved = {.raw = eeconfig_read_kb()};
    if (saved.magic == CONFIG_MAGIC && saved.screen < SCREEN_COUNT) config = saved;
    keyboard_post_init_user();
}

bool process_record_kb(uint16_t keycode, keyrecord_t *record) {
    if (!process_record_user(keycode, record)) return false;
    if (keycode == DISP_NXT) {
        if (record->event.pressed) {
            config.screen = (config.screen + 1) % SCREEN_COUNT;
            config_save();
        }
        return false;
    }
    return true;
}

#    ifdef VIA_ENABLE
enum { VALUE_SCREEN = 1, VALUE_BRIGHTNESS };

// data = [command, channel, value id, value]
void via_custom_value_command_kb(uint8_t *data, uint8_t length) {
    if (data[1] == id_custom_channel) {
        switch (data[0]) {
            case id_custom_set_value:
                if (data[2] == VALUE_SCREEN && data[3] < SCREEN_COUNT) config.screen = data[3];
                if (data[2] == VALUE_BRIGHTNESS) config.brightness = data[3];
                return;
            case id_custom_get_value:
                if (data[2] == VALUE_SCREEN) data[3] = config.screen;
                if (data[2] == VALUE_BRIGHTNESS) data[3] = config.brightness;
                return;
            case id_custom_save:
                config_save();
                return;
        }
    }
    data[0] = id_unhandled;
}
#    endif

oled_rotation_t oled_init_kb(oled_rotation_t rotation) {
    return oled_init_user(LUNET_OLED_ROTATION);
}

// Crescent moon: outer disc minus a shifted disc
static void draw_moon(uint8_t left, uint8_t top, int16_t size) {
    const int16_t r = size - 1, cut = size * 19 / 24;
    for (int16_t y = 0; y < size; y++) {
        for (int16_t x = 0; x < size; x++) {
            const int16_t ax = 2 * x - r, ay = 2 * y - r, bx = ax - size * 10 / 24, by = ay + size * 4 / 24;
            oled_write_pixel(left + x, top + y, ax * ax + ay * ay <= r * r && bx * bx + by * by > cut * cut);
        }
    }
}

// Text at twice the font size: 4 characters take 48 x 16 pixels
static void draw_large(uint8_t left, uint8_t top, const char *text) {
    for (; *text; text++, left += 2 * OLED_FONT_WIDTH) {
        for (uint8_t x = 0; x < 2 * OLED_FONT_WIDTH; x++) {
            const uint8_t column = pgm_read_byte(&font[(uint8_t)*text * OLED_FONT_WIDTH + x / 2]);
            for (uint8_t y = 0; y < 16; y++) {
                oled_write_pixel(left + x, top + y, (column >> (y / 2)) & 1);
            }
        }
    }
}

static uint8_t current_layer(void) {
    return get_highest_layer(layer_state | default_layer_state);
}

// Always 4 characters, so it erases the previous name
static const char *layer_name(uint8_t layer) {
    static const char *const names[] = {"BASE", "NAV ", "NUM ", "FUN "};
    static char              other[] = "L00 ";
    if (layer < ARRAY_SIZE(names)) return names[layer];
    other[1] = '0' + layer / 10;
    other[2] = '0' + layer % 10;
    return other;
}

// Read from the encoder map, so it follows changes made in VIA. Always 10 characters.
static const char *encoder_name(uint8_t layer) {
#    ifdef ENCODER_MAP_ENABLE
    switch (keycode_at_encodermap_location(layer, 0, true)) {
        case KC_VOLU:
        case KC_VOLD:
            return "Volume    ";
        case MS_WHLD:
        case MS_WHLU:
            return "Scroll    ";
        case C(KC_TAB):
        case C(S(KC_TAB)):
            return "Tabs      ";
        case KC_BRIU:
        case KC_BRID:
            return "Brightness";
    }
#    endif
    return "          ";
}

static void screen_layer(void) {
    const uint8_t layer = current_layer();
    const uint8_t mods  = get_mods() | get_oneshot_mods();

    draw_large(0, 0, layer_name(layer));
    draw_moon(51, 1, 13);
    oled_set_cursor(0, 2);
    oled_write(encoder_name(layer), false);
    oled_set_cursor(0, 3);
    oled_write_char(mods & MOD_MASK_SHIFT ? 'S' : ' ', false);
    oled_write_char(mods & MOD_MASK_CTRL ? 'C' : ' ', false);
    oled_write_char(mods & MOD_MASK_ALT ? 'A' : ' ', false);
    oled_write_char(mods & MOD_MASK_GUI ? 'G' : ' ', false);
    oled_set_cursor(6, 3);
    oled_write(host_keyboard_led_state().caps_lock ? "CAPS" : "    ", false);
}

static void screen_speed(void) {
#    ifdef WPM_ENABLE
    char text[] = "000";
    uint8_t wpm = get_current_wpm();
    for (int8_t i = 2; i >= 0; i--, wpm /= 10) {
        text[i] = '0' + wpm % 10;
    }
    draw_large(0, 0, text);
#    endif
    oled_set_cursor(7, 1);
    oled_write("wpm", false);
    oled_set_cursor(0, 3);
    oled_write(layer_name(current_layer()), false);
}

static void screen_moon(void) {
    draw_moon(0, 4, 24);
    oled_set_cursor(5, 1);
    oled_write(layer_name(current_layer()), false);
}

bool oled_task_kb(void) {
    static uint8_t shown = SCREEN_COUNT;

    if (!oled_task_user()) {
        shown = SCREEN_COUNT; // the keymap drew over the screen
        return false;
    }
    if (shown != config.screen) {
        oled_clear();
        shown = config.screen;
    }
    oled_set_brightness(config.brightness); // only sent when it changes

    switch (config.screen) {
        case SCREEN_LAYER:
            screen_layer();
            break;
        case SCREEN_SPEED:
            screen_speed();
            break;
        case SCREEN_MOON:
            screen_moon();
            break;
    }
    return false;
}
#endif

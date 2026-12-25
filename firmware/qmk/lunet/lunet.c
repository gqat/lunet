// SPDX-License-Identifier: GPL-2.0-or-later
// Settings, self-test and the keycodes of the keyboard.
#include "lunet.h"
#ifdef VIA_ENABLE
#    include "via.h"
#endif

// Settings, kept in the EEPROM
#define CONFIG_MAGIC 0x4E // anything else means "never saved"

typedef union {
    uint32_t raw;
    struct {
        uint8_t magic;
        uint8_t encoder_30;
    };
} lunet_config_t;

static lunet_config_t config = {.magic = CONFIG_MAGIC, .encoder_30 = LUNET_ENCODER_30};

#define BOOT_HOLD_MS 2000 // QK_BOOT only works when held for this long
static bool     boot_down = false;
static uint32_t boot_time = 0;

static bool testing = false;

static void config_save(void) {
    eeconfig_update_kb(config.raw);
}

bool lunet_encoder_30(void) {
    return config.encoder_30;
}

static void selftest_begin(void) {
    send_string("LUNET TEST - PRESS EVERY KEY AND TURN THE KNOB, THEN HOLD ONE KEY FOR 2 SECONDS. ");
    lunet_selftest_start();
    testing = true;
}

void keyboard_post_init_kb(void) {
    const lunet_config_t saved = {.raw = eeconfig_read_kb()};
    if (saved.magic == CONFIG_MAGIC && saved.encoder_30 < 2) config = saved;
    keyboard_post_init_user();
}

void housekeeping_task_kb(void) {
    if (boot_down && timer_elapsed32(boot_time) >= BOOT_HOLD_MS) {
        boot_down = false;
        reset_keyboard();
    }

    if (testing && !lunet_selftest_active()) {
        testing = false;
        for (uint8_t i = 0; lunet_selftest_message(i); i++) {
            send_string(lunet_selftest_line(0));
            send_string(" - ");
            send_string(lunet_selftest_line(1));
            send_string(". ");
        }
        if (!lunet_selftest_message(0)) send_string("ALL OK. ");
    }
    housekeeping_task_user();
}

bool process_record_kb(uint16_t keycode, keyrecord_t *record) {
    if (!process_record_user(keycode, record)) return false;
    switch (keycode) {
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

enum { VALUE_ENCODER = 1 };

// data = [command, channel, value id, value]
void via_custom_value_command_kb(uint8_t *data, uint8_t length) {
    if (data[1] == id_custom_channel) {
        switch (data[0]) {
            case id_custom_set_value:
                if (data[2] == VALUE_ENCODER && data[3] < 2) config.encoder_30 = data[3];
                return;
            case id_custom_get_value:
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

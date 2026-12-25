// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
#include "quantum.h"

// The three select wires: A0 and A1 of the 74HC138 double as SDA and SCL of the display.
#define LUNET_SDA_PIN GP3
#define LUNET_SCL_PIN GP4
#define LUNET_A2_PIN GP5

enum lunet_keycodes {
    DISP_NXT = QK_KB_0, // next display option; the choice is saved
    LN_TEST,            // self-test: press every key, see what is missing
    LN_KNOB,            // encoder type: 20 or 30 clicks per turn; the choice is saved
};

// Order used by VIA (firmware/lunet-via.json)
enum lunet_screens {
    SCREEN_CAT,  // sleeping cat; wakes up for Caps Lock, layers and F keys
    SCREEN_MOON, // the same, with the moon and stars at rest
    SCREEN_OFF,
    SCREEN_COUNT,
};

// matrix.c asks where the encoder rests (see LUNET_ENCODER_30 in config.h)
bool lunet_encoder_30(void);

// oled_link.c: true when the display answers, which also proves that the cable is connected
bool lunet_display_present(void);
// true when the display missed a message since its last setup (oled_init), or was never set up
bool lunet_display_lost(void);

// selftest.c
#define SELFTEST_COLUMNS 10
void        lunet_selftest_start(bool display); // display: it answered, so the cable and F1 work
bool        lunet_selftest_active(void);
bool        lunet_selftest_scan(const matrix_row_t contacts[MATRIX_ROWS]); // true: keep these keys from the computer
bool        lunet_selftest_seen(uint8_t row, uint8_t col);
uint8_t     lunet_selftest_missing(void);
bool        lunet_selftest_message(uint8_t index); // writes one problem to the two lines; false: no more
void        lunet_selftest_page(void);             // writes what the display shows now
const char *lunet_selftest_line(uint8_t i);

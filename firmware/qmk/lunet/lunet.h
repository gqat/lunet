// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
#include "quantum.h"

// SW24, the key above the encoder: where it is reported and the row it ties to GND (see matrix.c)
#define LUNET_SW24_ROW 2
#define LUNET_SW24_COL 7
#define LUNET_SW24_SHARED_ROW 5

enum lunet_keycodes {
    LN_TEST = QK_KB_0, // self-test: press every key, it types what is missing
    LN_KNOB,           // encoder type: 20 or 30 clicks per turn; the choice is saved
};

// matrix.c asks where the encoder rests (see LUNET_ENCODER_30 in config.h)
bool lunet_encoder_30(void);

// selftest.c
#define SELFTEST_COLUMNS 10
void        lunet_selftest_start(void);
bool        lunet_selftest_active(void);
bool        lunet_selftest_scan(const matrix_row_t contacts[MATRIX_ROWS]); // true: keep these keys from the computer
uint8_t     lunet_selftest_missing(void);
bool        lunet_selftest_message(uint8_t index); // writes one problem to the two lines; false: no more
const char *lunet_selftest_line(uint8_t i);

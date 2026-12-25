// SPDX-License-Identifier: GPL-2.0-or-later
// Lunet: 3x8 local on the RP2040 + 3x8 remote through a 74HC138 (3 select wires, 3 return wires).
// Active-low columns, pulled-up rows. No duplexing: one key = one diode path.
// Column 7: the two inner keys on the left; encoder phases A and B and its button on the right.
// The key above the encoder (SW24) has no column: it ties the third row of the right half to GND, so all eight
// columns of that row read closed at once. It is reported at row 2, column 7, the contact the left half does not use.
#include "lunet.h"
#include "encoder.h"

#define HALF_ROWS 3
#define ENC_COL 7
#define ENC_MIN 2 // transitions that make a click; a click has 4 (20 clicks, 20 pulses) or 2 (30 clicks, 15 pulses)
// The 74HC138 always keeps one column active; the wait covers the row rise time (10k) between columns
#define SETTLE_US 20

static const pin_t col_pins[MATRIX_COLS] = {GP29, GP28, GP27, GP26, GP15, GP14, GP9, GP10};
static const pin_t row_pins[HALF_ROWS]   = {GP0, GP1, GP2};
static const pin_t sel_pins[3]           = {GP3, GP4, GP5}; // A0, A1 and A2 of the 74HC138
static const pin_t link_pins[HALF_ROWS]  = {GP8, GP7, GP6};

static void select_remote(uint8_t n) {
    for (uint8_t i = 0; i < 3; i++) {
        gpio_write_pin(sel_pins[i], (n >> i) & 1);
    }
}

void matrix_init_custom(void) {
    for (uint8_t c = 0; c < MATRIX_COLS; c++) {
        gpio_write_pin_high(col_pins[c]);
        gpio_set_pin_output(col_pins[c]);
    }
    for (uint8_t i = 0; i < 3; i++) {
        gpio_set_pin_output(sel_pins[i]);
    }
    select_remote(0);
    for (uint8_t r = 0; r < HALF_ROWS; r++) {
        gpio_set_pin_input_high(row_pins[r]);
        gpio_set_pin_input_high(link_pins[r]);
    }
}

// Quadrature decoder; impossible transitions (noise) count as zero.
static void encoder_update_phase(uint8_t phase) {
    static const int8_t table[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
    static uint8_t      last      = 0;
    static int8_t       count     = 0;

    count += table[(last << 2) | phase];
    last = phase;
    if (phase == 0 || (phase == 3 && lunet_encoder_30())) { // mechanical rest: contacts open, or both closed
        if (count >= ENC_MIN) {
            encoder_queue_event(0, LUNET_ENCODER_CW);
        } else if (count <= -ENC_MIN) {
            encoder_queue_event(0, !LUNET_ENCODER_CW);
        }
        count = 0;
    }
}

void encoder_driver_init(void) {}
void encoder_driver_task(void) {} // read together with the matrix

bool matrix_scan_custom(matrix_row_t current_matrix[]) {
    matrix_row_t next[MATRIX_ROWS] = {0};

    for (uint8_t c = 0; c < MATRIX_COLS; c++) {
        gpio_write_pin_low(col_pins[c]);
        select_remote(c);
        wait_us(SETTLE_US);

        for (uint8_t r = 0; r < HALF_ROWS; r++) {
            if (!gpio_read_pin(row_pins[r])) next[r] |= (matrix_row_t)1 << c;
            if (!gpio_read_pin(link_pins[r])) next[r + HALF_ROWS] |= (matrix_row_t)1 << c;
        }

        gpio_write_pin_high(col_pins[c]);
    }

    // SW24 may close or open halfway through a scan: that row only counts when two scans agree
    static matrix_row_t row_raw = 0, row_ok = 0;
    if (next[LUNET_SW24_SHARED_ROW] == row_raw) row_ok = row_raw;
    row_raw                     = next[LUNET_SW24_SHARED_ROW];
    next[LUNET_SW24_SHARED_ROW] = row_ok;
    if (row_ok == 0xFF) {
        // The row says nothing about its own keys while SW24 is down: they stay as the debounced matrix has them
        next[LUNET_SW24_SHARED_ROW] = matrix_get_row(LUNET_SW24_SHARED_ROW);
        next[LUNET_SW24_ROW] |= (matrix_row_t)1 << LUNET_SW24_COL;
    }

    if (lunet_selftest_scan(next)) memset(next, 0, sizeof(next));

    const matrix_row_t enc = (matrix_row_t)1 << ENC_COL;
    encoder_update_phase(((next[3] & enc) ? 2 : 0) | ((next[4] & enc) ? 1 : 0));
    next[3] &= ~enc; // phases A and B are not keys
    next[4] &= ~enc;

    bool changed = memcmp(current_matrix, next, sizeof(next)) != 0;
    if (changed) memcpy(current_matrix, next, sizeof(next));
    return changed;
}

// SPDX-License-Identifier: GPL-2.0-or-later
// Self-test: the user presses every key once and turns the knob; what is missing points to the part to check.
// Only the logic lives here. matrix.c feeds the raw contacts, lunet.c types the result.
#include "lunet.h"

#define LEFT_ROWS 3
#define KNOB_COL 7
#define HINT_MS 4000  // without a new key for this long: show what is wrong
#define DONE_MS 2500  // everything works: ends by itself
#define HOLD_MS 2000  // holding one key ends the test
#define IDLE_MS 60000 // nobody is there: ends by itself

// Every contact of the board. Row 2, column 7 is SW24, on the right half; right column 7 is knob A, knob B and knob push
static const matrix_row_t all[MATRIX_ROWS] = {0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF};

static enum { OFF, RUNNING, LEAVING } state = OFF;
static matrix_row_t seen[MATRIX_ROWS], opened[MATRIX_ROWS], prev[MATRIX_ROWS];
static uint8_t      pair[2], pair_count, aliases[3]; // contacts that close together
static uint32_t     last_new, last_press;
static char         line[2][SELFTEST_COLUMNS + 1];

static bool bit(const matrix_row_t *m, uint8_t row, uint8_t col) {
    return (m[row] >> col) & 1;
}

static uint8_t count(matrix_row_t v) {
    uint8_t n = 0;
    for (; v; v &= v - 1) n++;
    return n;
}

void lunet_selftest_start(void) {
    memset(seen, 0, sizeof(seen));
    memset(opened, 0, sizeof(opened));
    memset(prev, 0xFF, sizeof(prev)); // keys already down are not new
    memset(aliases, 0, sizeof(aliases));
    pair_count = 0;
    pair[0] = pair[1] = 0xFF;
    last_new = last_press = timer_read32();
    state                 = RUNNING;
}

bool lunet_selftest_active(void) {
    return state == RUNNING;
}

uint8_t lunet_selftest_missing(void) {
    uint8_t n = 0;
    for (uint8_t r = 0; r < MATRIX_ROWS; r++) n += count(all[r] & ~seen[r]);
    return n;
}

// Two contacts that close in the very same scan are one key with two paths, not two fingers
static void note_together(uint8_t a, uint8_t b) {
    const uint8_t diff = (a ^ b) & 7;
    if (a / 8 == b / 8 && a / 8 >= LEFT_ROWS && count(diff) == 1) {
        aliases[diff >> 1] |= 1 << (a & 7); // 1, 2, 4 -> select wire 0, 1, 2
    }
    if (pair[0] == a && pair[1] == b) {
        if (pair_count < 255) pair_count++;
    } else if (pair_count < 2) {
        pair[0]    = a;
        pair[1]    = b;
        pair_count = 1;
    }
}

bool lunet_selftest_scan(const matrix_row_t now[MATRIX_ROWS]) {
    if (state == OFF) return false;

    uint8_t fresh[2], n = 0, down = 0;
    bool    any_new = false;
    for (uint8_t r = 0; r < MATRIX_ROWS; r++) {
        opened[r] |= ~now[r];
        const matrix_row_t edges = now[r] & ~prev[r] & all[r];
        any_new |= (edges & ~seen[r]) != 0;
        seen[r] |= edges;
        prev[r] = now[r];
        for (uint8_t c = 0; c < MATRIX_COLS; c++) {
            const bool phase = c == KNOB_COL && (r == 3 || r == 4); // knob phases overlap by design
            if (phase) continue;
            if (bit(now, r, c) && bit(opened, r, c)) down++;
            if (bit(&edges, 0, c)) {
                if (n < 2) fresh[n] = r * 8 + c;
                n++;
            }
        }
    }

    if (state == LEAVING) {
        if (!down) state = OFF; // the key that ended the test is not typed
        return true;
    }

    const uint32_t t = timer_read32();
    if (n == 2) note_together(fresh[0], fresh[1]);
    if (n || !down) last_press = down ? t : last_press;
    if (any_new) last_new = t;

    const bool held = down && timer_elapsed32(last_press) >= HOLD_MS;
    const bool done = !lunet_selftest_missing() && !lunet_selftest_message(0) && timer_elapsed32(last_new) >= DONE_MS;
    if (held || done || (timer_elapsed32(last_press) >= IDLE_MS && timer_elapsed32(last_new) >= IDLE_MS)) state = LEAVING;
    return true;
}

static void say(uint8_t i, const char *text) {
    uint8_t n = strlen(line[i]);
    while (*text && n < SELFTEST_COLUMNS) line[i][n++] = *text++;
    line[i][n] = 0;
}

static void say_number(uint8_t i, uint8_t v) {
    const char text[] = {'0' + v / 10, '0' + v % 10, 0};
    say(i, v < 10 ? text + 1 : text);
}

static bool is_sw24(uint8_t row, uint8_t col) {
    return row == LUNET_SW24_ROW && col == LUNET_SW24_COL;
}

// Name of a contact as printed on the board
static void say_key(uint8_t i, uint8_t row, uint8_t col) {
    const uint8_t r = row % LEFT_ROWS;
    if (is_sw24(row, col)) {
        say(i, "SW24");
        return;
    }
    if (row >= LEFT_ROWS && col == KNOB_COL) {
        say(i, r == 2 ? "KNOB PUSH" : r ? "KNOB B" : "KNOB A");
        return;
    }
    say(i, "SW");
    say_number(i, col < 6 ? r * 6 + col + 1 : col == 6 ? 19 + r : 22 + r);
}

static bool closed(uint8_t row, uint8_t col) { // never opened since the start
    if (row >= LEFT_ROWS && row < LEFT_ROWS + 2 && col == KNOB_COL) return false; // a 30-click knob may rest closed
    return bit(all, row, col) && !bit(opened, row, col);
}

static bool missing(uint8_t row, uint8_t col) {
    return bit(all, row, col) && !bit(seen, row, col) && !closed(row, col);
}

static bool row_missing(uint8_t row) {
    const matrix_row_t own = row == LUNET_SW24_ROW ? 0x7F : 0xFF; // SW24 is not on the left half
    return !(seen[row] & all[row] & own) && missing(row, 0);
}

static bool col_missing(uint8_t first_row, uint8_t col) {
    uint8_t n = 0;
    for (uint8_t r = first_row; r < first_row + LEFT_ROWS; r++) {
        if (is_sw24(r, col)) continue;
        if (bit(all, r, col) && !missing(r, col)) return false;
        n += missing(r, col);
    }
    return n > 1;
}

// Writes problem number `index` in line[]; false when there are fewer problems. From the widest cause to the narrowest.
static bool describe(uint8_t index) {
    static const uint8_t left_pins[]  = {29, 28, 27, 26, 15, 14, 9, 10};
    static const uint8_t right_pins[] = {15, 14, 13, 12, 11, 10, 9, 7};
    line[0][0] = line[1][0] = 0;
#define NEXT (index-- == 0)

    for (uint8_t r = 0; r < MATRIX_ROWS; r++) {
        uint8_t n = 0;
        for (uint8_t c = 0; c < MATRIX_COLS; c++) n += closed(r, c);
        if (n > 3) {
            if (!NEXT) continue;
            say(0, r < LEFT_ROWS ? "LEFT ROW" : "RIGHT ROW");
            say_number(0, r % LEFT_ROWS + 1);
            say(1, "GND SHORT");
            return true;
        }
        for (uint8_t c = 0; c < MATRIX_COLS; c++) {
            if (!closed(r, c) || !NEXT) continue;
            say_key(0, r, c);
            say(0, " ");
            say(0, r < LEFT_ROWS && !is_sw24(r, c) ? "L" : "R");
            say(1, "STUCK DOWN");
            return true;
        }
    }

    bool alias = false;
    for (uint8_t i = 0; i < 3; i++) {
        if (count(aliases[i]) < 2) continue; // a single pair is a solder bridge
        alias = true;
        if (!NEXT) continue;
        say(0, "SELECT A");
        say_number(0, i);
        say(1, "U2 PIN ");
        say_number(1, i + 1);
        return true;
    }
    if (pair_count > 1 && !alias && NEXT) {
        say(0, "SHORT ");
        say(0, pair[0] / 8 < LEFT_ROWS ? "LEFT" : "RGHT");
        say_key(1, pair[0] / 8, pair[0] % 8);
        say(1, " ");
        say_key(1, pair[1] / 8, pair[1] % 8);
        return true;
    }

    // nothing from the right half: the cable and its fuse come first
    const bool right_dead = row_missing(3) && row_missing(4) && row_missing(5);
    if (right_dead && NEXT) {
        say(0, "RIGHT HALF");
        say(1, "CABLE F1");
        return true;
    }
    for (uint8_t r = 0; r < MATRIX_ROWS; r++) {
        const bool tied = r == LUNET_SW24_SHARED_ROW && closed(LUNET_SW24_ROW, LUNET_SW24_COL); // SW24 stuck down hides it
        if (!row_missing(r) || tied || (right_dead && r >= LEFT_ROWS) || !NEXT) continue;
        say(0, r < LEFT_ROWS ? "LEFT ROW" : "RIGHT ROW");
        say_number(0, r % LEFT_ROWS + 1);
        say(1, r < LEFT_ROWS ? "U1 GP" : "JP");
        say_number(1, r < LEFT_ROWS ? r : r % LEFT_ROWS + 1);
        return true;
    }
    for (uint8_t half = 0; half < MATRIX_ROWS; half += LEFT_ROWS) {
        for (uint8_t c = 0; c < MATRIX_COLS; c++) {
            if (!col_missing(half, c) || (row_missing(half) && row_missing(half + 1)) || !NEXT) continue;
            say(0, half ? "RIGHT COL" : "LEFT COL");
            say_number(0, c + 1);
            say(1, half ? "U2 PIN " : "U1 GP");
            say_number(1, half ? right_pins[c] : left_pins[c]);
            return true;
        }
    }
    for (uint8_t r = 0; r < MATRIX_ROWS; r++) {
        for (uint8_t c = 0; c < MATRIX_COLS; c++) {
            if (is_sw24(r, c)) { // no diode of its own; without its row, the row is the problem
                if (!missing(r, c) || row_missing(LUNET_SW24_SHARED_ROW) || !NEXT) continue;
                say(0, "SW24 R");
                say(1, "SOCKET");
                return true;
            }
            if (!missing(r, c) || row_missing(r) || col_missing(r / LEFT_ROWS * LEFT_ROWS, c) || !NEXT) continue;
            say_key(0, r, c);
            if (r < LEFT_ROWS || c != KNOB_COL) say(0, r < LEFT_ROWS ? " L" : " R");
            say(1, "CHECK D");
            say_number(1, c < 6 ? r % LEFT_ROWS * 6 + c + 1 : (c == 6 ? 19 : 22) + r % LEFT_ROWS);
            return true;
        }
    }
    return false;
#undef NEXT
}

const char *lunet_selftest_line(uint8_t i) {
    return line[i];
}

bool lunet_selftest_message(uint8_t index) {
    // keys still to be pressed are only a problem after the user stops
    if (lunet_selftest_missing() && state == RUNNING && timer_elapsed32(last_new) < HINT_MS) return false;
    return describe(index);
}

// SPDX-License-Identifier: GPL-2.0-or-later
// The key map shared by every variant. With LUNET_ABNT2 the symbols follow a computer set to Portuguese (Brazil ABNT2).
#pragma once

#ifdef LUNET_ABNT2
#    include "keymap_brazilian_abnt2.h"
#    define SY_CIRC BR_CIRC
#    define SY_LCBR BR_LCBR
#    define SY_LBRC BR_LBRC
#    define SY_RCBR BR_RCBR
#    define SY_RBRC BR_RBRC
#    define SY_BSLS BR_BSLS
#    define SY_PIPE BR_PIPE
#    define SY_SLSH BR_SLSH
#    define SY_NUM1 BR_DQUO // outer column of NUM: the symbols that lost their key to the accents
#    define SY_NUM2 BR_QUOT
#    define SY_NUM3 BR_SCLN
#else
#    define SY_CIRC KC_CIRC
#    define SY_LCBR KC_LCBR
#    define SY_LBRC KC_LBRC
#    define SY_RCBR KC_RCBR
#    define SY_RBRC KC_RBRC
#    define SY_BSLS KC_BSLS
#    define SY_PIPE KC_PIPE
#    define SY_SLSH KC_SLSH
#    define SY_NUM1 _______
#    define SY_NUM2 _______
#    define SY_NUM3 _______
#endif

enum layers { BASE, NAV, NUM, FUN };

#define SPC_NAV LT(NAV, KC_SPC)
#define ENT_NUM LT(NUM, KC_ENT)
#define WIN_FUN LT(FUN, KC_LGUI)

// Left rows 1 and 2 end at the inner keys; right row 1 starts at the key above the encoder and right row 2 at the encoder button.
const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [BASE] = LAYOUT(
        KC_TAB,  KC_Q,         KC_W,         KC_E,         KC_R,         KC_T, KC_MPLY, KC_PSCR, KC_Y, KC_U,         KC_I,         KC_O,         KC_P,            KC_LBRC,
        KC_LCTL, LGUI_T(KC_A), LALT_T(KC_S), LCTL_T(KC_D), LSFT_T(KC_F), KC_G, KC_ESC,  KC_MUTE, KC_H, RSFT_T(KC_J), RCTL_T(KC_K), LALT_T(KC_L), RGUI_T(KC_SCLN), KC_QUOT,
        KC_LSFT, KC_Z,         KC_X,         KC_C,         KC_V,         KC_B,                   KC_N, KC_M,         KC_COMM,      KC_DOT,       SY_SLSH,         KC_RSFT,
                                             KC_DEL,       SPC_NAV,      WIN_FUN,       KC_RALT, ENT_NUM, KC_BSPC
    ),
    [NAV] = LAYOUT(
        _______, KC_VOLD, KC_VOLU, KC_MUTE, KC_MPRV, KC_MNXT, _______, _______, KC_HOME, KC_PGDN, KC_PGUP, KC_END,  KC_DEL,  _______,
        _______, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, KC_CAPS, _______, MS_BTN3, KC_LEFT, KC_DOWN, KC_UP,   KC_RGHT, KC_RBRC, _______,
        _______, C(KC_Z), C(KC_X), C(KC_C), C(KC_V), C(KC_Y),                   MS_LEFT, MS_DOWN, MS_UP,   MS_RGHT, KC_GRV,  _______,
                                   _______, _______, _______,          MS_BTN2, MS_BTN1, _______
    ),
    [NUM] = LAYOUT(
        _______, KC_EXLM, KC_AT,   KC_HASH, KC_DLR,  KC_PERC, _______, _______, SY_CIRC, KC_7,    KC_8,    KC_9,    KC_ASTR, SY_NUM1,
        _______, SY_LCBR, SY_LBRC, KC_LPRN, KC_MINS, KC_EQL,  _______, _______, KC_AMPR, KC_4,    KC_5,    KC_6,    KC_PLUS, SY_NUM2,
        _______, SY_RCBR, SY_RBRC, KC_RPRN, KC_UNDS, SY_BSLS,                   SY_PIPE, KC_1,    KC_2,    KC_3,    SY_SLSH, SY_NUM3,
                                   KC_COMM, KC_0,    KC_DOT,           _______, _______, _______
    ),
    [FUN] = LAYOUT(
        XXXXXXX, QK_BOOT, XXXXXXX, XXXXXXX, XXXXXXX, LN_KNOB, _______, _______, KC_F12,  KC_F7,   KC_F8,   KC_F9,   XXXXXXX, XXXXXXX,
        _______, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, XXXXXXX, _______, _______, KC_F11,  KC_F4,   KC_F5,   KC_F6,   XXXXXXX, XXXXXXX,
        _______, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, LN_TEST,                   KC_F10,  KC_F1,   KC_F2,   KC_F3,   XXXXXXX, _______,
                                   _______, _______, _______,          _______, _______, _______
    )
};

// Encoder per layer: (counterclockwise, clockwise)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [BASE] = {ENCODER_CCW_CW(KC_VOLD, KC_VOLU)},          // volume
    [NAV]  = {ENCODER_CCW_CW(MS_WHLU, MS_WHLD)},          // page scroll
    [NUM]  = {ENCODER_CCW_CW(C(S(KC_TAB)), C(KC_TAB))},   // switch tabs
    [FUN]  = {ENCODER_CCW_CW(KC_BRID, KC_BRIU)}           // screen brightness
};

// Shift and the thumb layers answer at once; only Win, Alt and Ctrl wait for a pause in the typing
uint16_t get_flow_tap_term(uint16_t keycode, keyrecord_t *record, uint16_t prev_keycode) {
    if (IS_QK_LAYER_TAP(keycode)) return 0;
    if (IS_QK_MOD_TAP(keycode) && (QK_MOD_TAP_GET_MODS(keycode) & MOD_LSFT)) return 0;
    return is_flow_tap_key(keycode) && is_flow_tap_key(prev_keycode) ? FLOW_TAP_TERM : 0;
}

// SPDX-License-Identifier: GPL-2.0-or-later
#include QMK_KEYBOARD_H

enum layers { BASE, NAV, NUM, FUN };

#define SPC_NAV LT(NAV, KC_SPC)
#define ENT_NUM LT(NUM, KC_ENT)
#define WIN_FUN LT(FUN, KC_LGUI)

// Linhas 1 e 2 da esquerda terminam nas teclas internas; a linha 2 da direita comeca no botao do encoder.
const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [BASE] = LAYOUT(
        KC_TAB,  KC_Q,         KC_W,         KC_E,         KC_R,         KC_T, KC_MPLY,          KC_Y, KC_U,         KC_I,         KC_O,         KC_P,            KC_LBRC,
        KC_LCTL, LGUI_T(KC_A), LALT_T(KC_S), LCTL_T(KC_D), LSFT_T(KC_F), KC_G, KC_ESC,  KC_MUTE, KC_H, RSFT_T(KC_J), RCTL_T(KC_K), LALT_T(KC_L), RGUI_T(KC_SCLN), KC_QUOT,
        KC_LSFT, KC_Z,         KC_X,         KC_C,         KC_V,         KC_B,                   KC_N, KC_M,         KC_COMM,      KC_DOT,       KC_SLSH,         KC_RSFT,
                                             KC_DEL,       WIN_FUN,      SPC_NAV,       ENT_NUM, KC_BSPC, KC_RALT
    ),
    [NAV] = LAYOUT(
        _______, KC_VOLD, KC_VOLU, KC_MUTE, KC_MPRV, KC_MNXT, _______,          KC_HOME, KC_PGDN, KC_PGUP, KC_END,  KC_DEL,  _______,
        _______, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, KC_CAPS, _______, MS_BTN3, KC_LEFT, KC_DOWN, KC_UP,   KC_RGHT, KC_RBRC, _______,
        _______, C(KC_Z), C(KC_X), C(KC_C), C(KC_V), KC_PSCR,                   MS_LEFT, MS_DOWN, MS_UP,   MS_RGHT, KC_GRV,  _______,
                                   _______, _______, _______,          MS_BTN1, MS_BTN2, _______
    ),
    [NUM] = LAYOUT(
        _______, KC_EXLM, KC_AT,   KC_HASH, KC_DLR,  KC_PERC, _______,          KC_CIRC, KC_7,    KC_8,    KC_9,    KC_ASTR, _______,
        _______, KC_LCBR, KC_LBRC, KC_LPRN, KC_MINS, KC_EQL,  _______, _______, KC_AMPR, KC_4,    KC_5,    KC_6,    KC_PLUS, _______,
        _______, KC_RCBR, KC_RBRC, KC_RPRN, KC_UNDS, KC_BSLS,                   KC_PIPE, KC_1,    KC_2,    KC_3,    KC_SLSH, _______,
                                   _______, _______, _______,          _______, KC_0,    KC_DOT
    ),
    [FUN] = LAYOUT(
        XXXXXXX, QK_BOOT, XXXXXXX, XXXXXXX, UG_NEXT, UG_TOGG, _______,          KC_F12,  KC_F7,   KC_F8,   KC_F9,   XXXXXXX, XXXXXXX,
        _______, KC_LGUI, KC_LALT, KC_LCTL, KC_LSFT, XXXXXXX, _______, _______, KC_F11,  KC_F4,   KC_F5,   KC_F6,   XXXXXXX, XXXXXXX,
        _______, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX, XXXXXXX,                   KC_F10,  KC_F1,   KC_F2,   KC_F3,   XXXXXXX, _______,
                                   _______, _______, _______,          _______, _______, _______
    )
};

// Encoder por camada: (anti-horario, horario)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [BASE] = {ENCODER_CCW_CW(KC_VOLD, KC_VOLU)},          // volume
    [NAV]  = {ENCODER_CCW_CW(MS_WHLU, MS_WHLD)},          // rolagem da pagina
    [NUM]  = {ENCODER_CCW_CW(C(S(KC_TAB)), C(KC_TAB))},   // troca de aba
    [FUN]  = {ENCODER_CCW_CW(KC_BRID, KC_BRIU)}           // brilho da tela
};

// SPDX-License-Identifier: GPL-2.0-or-later
// Lunet: 3x6 local no RP2040 + 3x6 remota por um 74HC138 (3 linhas de selecao, 3 de retorno).
// Coluna ativa em nivel baixo; linhas com pull-up. Sem duplex: uma tecla = um caminho de diodo.
// Coluna 6: na esquerda, as duas teclas internas; na direita, fases A e B do encoder e o botao.
#include "quantum.h"
#include "encoder.h"

#define HALF_ROWS 3
#define ENC_COL 6
#define ENC_STEPS 4 // transicoes por clique do EC11
#define SETTLE_US 10
#define SELECT_NONE 7 // Y7 do 74HC138 nao e ligada: todas as colunas remotas em repouso

static const pin_t col_pins[MATRIX_COLS] = {GP29, GP28, GP27, GP26, GP15, GP14, GP9};
static const pin_t row_pins[HALF_ROWS]   = {GP0, GP1, GP2};
static const pin_t sel_pins[3]           = {GP3, GP4, GP5};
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
    select_remote(SELECT_NONE);
    for (uint8_t r = 0; r < HALF_ROWS; r++) {
        gpio_set_pin_input_high(row_pins[r]);
        gpio_set_pin_input_high(link_pins[r]);
    }
}

// Decodifica quadratura; transicoes impossiveis (ruido) valem zero.
static void encoder_update_phase(uint8_t phase) {
    static const int8_t table[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};
    static uint8_t      last      = 0;
    static int8_t       count     = 0;

    count += table[(last << 2) | phase];
    last = phase;
    if (phase == 0) { // repouso mecanico: contatos abertos
        if (count >= ENC_STEPS / 2) {
            encoder_queue_event(0, LUNET_ENCODER_CW);
        } else if (count <= -ENC_STEPS / 2) {
            encoder_queue_event(0, !LUNET_ENCODER_CW);
        }
        count = 0;
    }
}

void encoder_driver_init(void) {}
void encoder_driver_task(void) {} // a leitura acontece junto com a matriz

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
        select_remote(SELECT_NONE);
        wait_us(SETTLE_US);
    }

    const matrix_row_t enc = (matrix_row_t)1 << ENC_COL;
    encoder_update_phase(((next[3] & enc) ? 2 : 0) | ((next[4] & enc) ? 1 : 0));
    next[3] &= ~enc; // as fases A e B nao sao teclas
    next[4] &= ~enc;

    bool changed = memcmp(current_matrix, next, sizeof(next)) != 0;
    if (changed) memcpy(current_matrix, next, sizeof(next));
    return changed;
}

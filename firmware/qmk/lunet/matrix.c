// SPDX-License-Identifier: GPL-2.0-or-later
// Lunet: 3x8 local no RP2040 + 3x8 remota por um 74HC138 (3 linhas de selecao, 3 de retorno).
// Coluna ativa em nivel baixo; linhas com pull-up. Sem duplex: uma tecla = um caminho de diodo.
// Coluna 7: na esquerda, as duas teclas internas; na direita, fases A e B do encoder e o botao.
#include "lunet.h"
#include "encoder.h"

#define HALF_ROWS 3
#define ENC_COL 7
#define ENC_STEPS 4 // transicoes por clique do EC11
// O 74HC138 sempre mantem uma coluna ativa; a espera cobre a subida das linhas (10k) entre colunas
#define SETTLE_US 20

static const pin_t col_pins[MATRIX_COLS] = {GP29, GP28, GP27, GP26, GP15, GP14, GP9, GP10};
static const pin_t row_pins[HALF_ROWS]   = {GP0, GP1, GP2};
static const pin_t sel_pins[3]           = {LUNET_SDA_PIN, LUNET_SCL_PIN, LUNET_A2_PIN};
static const pin_t link_pins[HALF_ROWS]  = {GP8, GP7, GP6};

// Um fio de selecao muda por vez, e A0 (SDA do display) so muda com A1 (SCL) baixo:
// durante a varredura o display nunca recebe START. A ordem termina em 1, o repouso do barramento.
static const uint8_t scan_order[MATRIX_COLS] = {0, 2, 6, 4, 5, 7, 3, 1};
#define SELECT_IDLE 1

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
    select_remote(SELECT_IDLE);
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

    for (uint8_t i = 0; i < MATRIX_COLS; i++) {
        const uint8_t c = scan_order[i];
        gpio_write_pin_low(col_pins[c]);
        select_remote(c);
        wait_us(SETTLE_US);

        for (uint8_t r = 0; r < HALF_ROWS; r++) {
            if (!gpio_read_pin(row_pins[r])) next[r] |= (matrix_row_t)1 << c;
            if (!gpio_read_pin(link_pins[r])) next[r + HALF_ROWS] |= (matrix_row_t)1 << c;
        }

        gpio_write_pin_high(col_pins[c]);
    }

    const matrix_row_t enc = (matrix_row_t)1 << ENC_COL;
    encoder_update_phase(((next[3] & enc) ? 2 : 0) | ((next[4] & enc) ? 1 : 0));
    next[3] &= ~enc; // as fases A e B nao sao teclas
    next[4] &= ~enc;

    bool changed = memcmp(current_matrix, next, sizeof(next)) != 0;
    if (changed) memcpy(current_matrix, next, sizeof(next));
    return changed;
}

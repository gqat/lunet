// SPDX-License-Identifier: GPL-2.0-or-later
// Transporte do display: I2C por software nos fios de selecao de coluna, sempre entre duas varreduras.
// matrix.c descansa com SCL baixo e SDA alto e nunca muda SDA com SCL alto; por isso o display
// so enxerga START e STOP aqui.
#include "lunet.h"
#include "oled_driver.h"

#define T_US 1 // o clock fica abaixo de 400 kHz

static void sda(bool v) {
    gpio_write_pin(LUNET_SDA_PIN, v);
    wait_us(T_US);
}

static void scl(bool v) {
    gpio_write_pin(LUNET_SCL_PIN, v);
    wait_us(T_US);
}

static void i2c_begin(void) {
    scl(1);
    sda(0); // START
    scl(0);
}

static void i2c_end(void) {
    sda(0);
    scl(1);
    sda(1); // STOP
    scl(0); // volta ao repouso da matriz
}

static bool i2c_byte(uint8_t b) {
    for (uint8_t i = 0; i < 8; i++, b <<= 1) {
        sda(b & 0x80);
        scl(1);
        scl(0);
    }
    gpio_set_pin_input_high(LUNET_SDA_PIN); // o display responde nesta linha
    wait_us(T_US);
    scl(1);
    const bool ack = !gpio_read_pin(LUNET_SDA_PIN);
    scl(0);
    gpio_write_pin_high(LUNET_SDA_PIN);
    gpio_set_pin_output(LUNET_SDA_PIN);
    return ack;
}

static bool i2c_send(const uint8_t *prefix, const uint8_t *data, uint16_t size) {
    i2c_begin();
    bool ok = i2c_byte(OLED_DISPLAY_ADDRESS << 1);
    if (ok && prefix) ok = i2c_byte(*prefix);
    while (ok && size--) {
        ok = i2c_byte(*data++);
    }
    i2c_end();
    return ok;
}

void oled_driver_init(void) {
    // termina qualquer byte interrompido por um reset do controlador
    gpio_set_pin_input_high(LUNET_SDA_PIN);
    for (uint8_t i = 0; i < 9; i++) {
        scl(1);
        scl(0);
    }
    gpio_write_pin_high(LUNET_SDA_PIN);
    gpio_set_pin_output(LUNET_SDA_PIN);
    i2c_end();
}

// data ja comeca com o byte de controle dos comandos
bool oled_send_cmd(const uint8_t *data, uint16_t size) {
    return i2c_send(NULL, data, size);
}

bool oled_send_cmd_P(const uint8_t *data, uint16_t size) {
    return i2c_send(NULL, data, size);
}

bool oled_send_data(const uint8_t *data, uint16_t size) {
    static const uint8_t control = 0x40;
    return i2c_send(&control, data, size);
}

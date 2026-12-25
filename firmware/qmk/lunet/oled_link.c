// SPDX-License-Identifier: GPL-2.0-or-later
// Display transport: software I2C on the column select wires, always between two scans.
// matrix.c idles with SCL low and SDA high and never changes SDA while SCL is high, so the display
// only sees START and STOP from here.
#include "lunet.h"
#include "oled_driver.h"

#define T_US 1 // keeps the clock below 400 kHz
// Without the right half nothing answers and a released SDA that was low rises only through the internal pull-up
// (80 kohm at most) and the cable (3 m of network cable, pins and ESD diodes: about 320 pF): RC = 26 us, and 2 V
// (logic high) is reached after 0.93 RC = 24 us. Waiting 100 us (about 4 RC) keeps a missing display from reading
// as an ACK. Only the address byte waits this long; once the display answered it, its next ACKs are a strong low.
#define PRESENCE_US 100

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
    scl(0); // back to the matrix idle state
}

// ack_us: how long a released SDA gets to rise before the ACK is read
static bool i2c_byte(uint8_t b, uint8_t ack_us) {
    for (uint8_t i = 0; i < 8; i++, b <<= 1) {
        sda(b & 0x80);
        scl(1);
        // the display pulls SDA low from the next falling edge: a high last bit is let go before it, a low one after
        if (i == 7 && (b & 0x80)) gpio_set_pin_input_high(LUNET_SDA_PIN);
        scl(0);
    }
    gpio_set_pin_input_high(LUNET_SDA_PIN); // the display answers on this wire
    wait_us(ack_us);
    scl(1);
    const bool ack = !gpio_read_pin(LUNET_SDA_PIN);
    scl(0);
    gpio_write_pin_high(LUNET_SDA_PIN);
    gpio_set_pin_output(LUNET_SDA_PIN);
    return ack;
}

static bool lost = true; // no setup yet

bool lunet_display_lost(void) {
    return lost;
}

static bool i2c_send(const uint8_t *prefix, const uint8_t *data, uint16_t size) {
    i2c_begin();
    bool ok = i2c_byte(OLED_DISPLAY_ADDRESS << 1, PRESENCE_US); // a missing display must not pass for a present one
    if (ok && prefix) ok = i2c_byte(*prefix, T_US);
    while (ok && size--) {
        ok = i2c_byte(*data++, T_US);
    }
    i2c_end();
    if (!ok) lost = true;
    return ok;
}

bool lunet_display_present(void) {
    i2c_begin();
    const bool ok = i2c_byte(OLED_DISPLAY_ADDRESS << 1, PRESENCE_US);
    i2c_end();
    return ok;
}

// The first thing oled_init() does: a failed command after this one means the setup did not finish
void oled_driver_init(void) {
    lost = false;
    // finish any byte interrupted by a controller reset
    gpio_set_pin_input_high(LUNET_SDA_PIN);
    for (uint8_t i = 0; i < 9; i++) {
        scl(1);
        scl(0);
    }
    gpio_write_pin_high(LUNET_SDA_PIN);
    gpio_set_pin_output(LUNET_SDA_PIN);
    i2c_end();
}

// data already starts with the command control byte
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

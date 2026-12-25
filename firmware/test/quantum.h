// Hardware simulation to test matrix.c on a PC
#pragma once
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#include <stddef.h>
#define MATRIX_ROWS 6
#define MATRIX_COLS 8
#ifndef LUNET_ENCODER_CW
#define LUNET_ENCODER_CW 1
#endif
#define QK_KB_0 0x7E00
typedef uint8_t matrix_row_t; typedef uint8_t pin_t; matrix_row_t matrix_get_row(uint8_t row);
enum {GP0,GP1,GP2,GP3,GP4,GP5,GP6,GP7,GP8,GP9,GP10,GP14=14,GP15,GP26=26,GP27,GP28,GP29};
uint32_t timer_read32(void); uint32_t timer_elapsed32(uint32_t since);
void gpio_write_pin(pin_t p,bool v); bool gpio_read_pin(pin_t p); void gpio_set_pin_output(pin_t p); void gpio_set_pin_input_high(pin_t p); void wait_us(int us);
#define gpio_write_pin_low(p) gpio_write_pin(p,0)
#define gpio_write_pin_high(p) gpio_write_pin(p,1)

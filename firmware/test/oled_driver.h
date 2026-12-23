#pragma once
#include "quantum.h"
#define OLED_DISPLAY_ADDRESS 0x3C
void oled_driver_init(void); bool oled_send_cmd(const uint8_t *data, uint16_t size); bool oled_send_data(const uint8_t *data, uint16_t size);

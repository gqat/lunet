// VIA command ids used by lunet.c
#pragma once
#include <stdint.h>
#include <stdbool.h>
#ifndef VIA_EEPROM_LAYOUT_OPTIONS_DEFAULT
#    define VIA_EEPROM_LAYOUT_OPTIONS_DEFAULT 0
#endif
uint32_t via_get_layout_options(void); void via_eeprom_set_valid(bool valid); void via_init_kb(void);
enum {id_custom_channel=0,id_custom_set_value=7,id_custom_get_value,id_custom_save,id_unhandled=0xFF};
void via_custom_value_command_kb(uint8_t *data, uint8_t length);

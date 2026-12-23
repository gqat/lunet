// VIA command ids used by lunet.c
#pragma once
#include <stdint.h>
enum {id_custom_channel=0,id_custom_set_value=7,id_custom_get_value,id_custom_save,id_unhandled=0xFF};
void via_custom_value_command_kb(uint8_t *data, uint8_t length);

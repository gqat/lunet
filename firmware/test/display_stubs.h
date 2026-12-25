// The parts of QMK that lunet.c uses, to test the display screens on a PC. The font is QMK's own glcdfont.c.
#pragma once
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
#define PROGMEM
#define pgm_read_byte(p) (*(p))
#define ARRAY_SIZE(a) (sizeof(a)/sizeof(*(a)))
#define OLED_FONT_H "glcdfont.c"
#define OLED_FONT_WIDTH 6
#define OLED_BRIGHTNESS 255
enum {QK_BOOT=0x7C00,KC_A=4,KC_F1=0x3A,KC_F12=0x45};
typedef enum {OLED_ROTATION_0,OLED_ROTATION_180=2} oled_rotation_t;
typedef struct {bool caps_lock;} led_t; typedef struct {struct {bool pressed;} event;} keyrecord_t;
extern uint32_t layer_state;
uint8_t get_highest_layer(uint32_t s); uint32_t timer_read32(void); uint32_t timer_elapsed32(uint32_t since); uint32_t last_input_activity_elapsed(void);
led_t host_keyboard_led_state(void);
uint32_t eeconfig_read_kb(void); void eeconfig_update_kb(uint32_t v); void keyboard_post_init_user(void);
bool process_record_user(uint16_t k,keyrecord_t*r); bool oled_task_user(void); oled_rotation_t oled_init_user(oled_rotation_t r);
bool oled_on(void); bool oled_off(void); uint8_t oled_set_brightness(uint8_t b); void oled_write_raw(const char*data,uint16_t size);
void keyboard_post_init_kb(void); void housekeeping_task_kb(void); void housekeeping_task_user(void); void reset_keyboard(void); void send_string(const char*s); bool oled_init(oled_rotation_t r); bool process_record_kb(uint16_t k,keyrecord_t*r); bool oled_task_kb(void); oled_rotation_t oled_init_kb(oled_rotation_t r);

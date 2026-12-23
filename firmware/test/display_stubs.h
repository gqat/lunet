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
#define MOD_MASK_CTRL 0x11
#define MOD_MASK_SHIFT 0x22
#define MOD_MASK_ALT 0x44
#define MOD_MASK_GUI 0x88
#define C(k) (0x100|(k))
#define S(k) (0x200|(k))
enum {KC_TAB=0x2B,KC_VOLU=0xA9,KC_VOLD,KC_BRIU=0xBD,KC_BRID,MS_WHLU=0xD9,MS_WHLD};
typedef enum {OLED_ROTATION_0,OLED_ROTATION_180=2} oled_rotation_t;
typedef struct {bool caps_lock;} led_t; typedef struct {struct {bool pressed;} event;} keyrecord_t;
extern uint32_t layer_state,default_layer_state;
uint8_t get_highest_layer(uint32_t s); uint8_t get_mods(void); uint8_t get_oneshot_mods(void); uint8_t get_current_wpm(void);
led_t host_keyboard_led_state(void); uint16_t keycode_at_encodermap_location(uint8_t l,uint8_t e,bool cw);
uint32_t eeconfig_read_kb(void); void eeconfig_update_kb(uint32_t v); void keyboard_post_init_user(void);
bool process_record_user(uint16_t k,keyrecord_t*r); bool oled_task_user(void); oled_rotation_t oled_init_user(oled_rotation_t r);
void oled_clear(void); uint8_t oled_set_brightness(uint8_t b); void oled_write_pixel(uint8_t x,uint8_t y,bool on);
void oled_set_cursor(uint8_t c,uint8_t l); void oled_write_char(char c,bool inv); void oled_write(const char*s,bool inv);
void keyboard_post_init_kb(void); bool process_record_kb(uint16_t k,keyrecord_t*r); bool oled_task_kb(void); oled_rotation_t oled_init_kb(oled_rotation_t r);

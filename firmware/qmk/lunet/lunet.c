// SPDX-License-Identifier: GPL-2.0-or-later
#include "lunet.h"

#ifdef OLED_ENABLE
oled_rotation_t oled_init_kb(oled_rotation_t rotation) {
    return oled_init_user(LUNET_OLED_ROTATION);
}

// Lua crescente de 24x24 a esquerda: disco externo menos disco deslocado
static void draw_moon(void) {
    for (int8_t y = 0; y < 24; y++) {
        for (int8_t x = 0; x < 24; x++) {
            const int16_t ax = 2 * x - 23, ay = 2 * y - 23, bx = ax - 10, by = ay + 4;
            oled_write_pixel(x, y + 4, ax * ax + ay * ay <= 23 * 23 && bx * bx + by * by > 19 * 19);
        }
    }
}

bool oled_task_kb(void) {
    if (!oled_task_user()) return false;

    static const char *const names[] = {"BASE", "NAV ", "NUM ", "FUN "};
    const uint8_t            layer   = get_highest_layer(layer_state | default_layer_state);
    const uint8_t            mods    = get_mods() | get_oneshot_mods();

    draw_moon();
    oled_set_cursor(5, 0);
    oled_write(layer < ARRAY_SIZE(names) ? names[layer] : "    ", false);
    oled_set_cursor(5, 2);
    oled_write_char(mods & MOD_MASK_SHIFT ? 'S' : ' ', false);
    oled_write_char(mods & MOD_MASK_CTRL ? 'C' : ' ', false);
    oled_write_char(mods & MOD_MASK_ALT ? 'A' : ' ', false);
    oled_write_char(mods & MOD_MASK_GUI ? 'G' : ' ', false);
    oled_set_cursor(5, 3);
    oled_write(host_keyboard_led_state().caps_lock ? "CAPS" : "    ", false);
    return false;
}
#endif

// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
#include "quantum.h"

// The three select wires: A0 and A1 of the 74HC138 double as SDA and SCL of the display.
#define LUNET_SDA_PIN GP3
#define LUNET_SCL_PIN GP4
#define LUNET_A2_PIN GP5

enum lunet_keycodes {
    DISP_NXT = QK_KB_0, // next display screen; the choice is saved
};

// Order used by VIA (firmware/lunet-via.json)
enum lunet_screens {
    SCREEN_LAYER, // layer, encoder function, modifiers and Caps Lock
    SCREEN_SPEED, // typing speed and layer
    SCREEN_MOON,  // moon and layer
    SCREEN_OFF,
    SCREEN_COUNT,
};

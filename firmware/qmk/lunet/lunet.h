// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once
#include "quantum.h"

// The three select wires: A0 and A1 of the 74HC138 double as SDA and SCL of the display.
#define LUNET_SDA_PIN GP3
#define LUNET_SCL_PIN GP4
#define LUNET_A2_PIN GP5

enum lunet_keycodes {
    DISP_NXT = QK_KB_0, // next display option; the choice is saved
};

// Order used by VIA (firmware/lunet-via.json)
enum lunet_screens {
    SCREEN_CAT,  // sleeping cat; wakes up for Caps Lock, layers and F keys
    SCREEN_MOON, // the same, with the moon and stars at rest
    SCREEN_OFF,
    SCREEN_COUNT,
};

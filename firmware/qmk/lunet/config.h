// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once

// Home row mods: hold for the modifier, fast rolls keep typing
#define TAPPING_TERM 200
#define PERMISSIVE_HOLD
#define QUICK_TAP_TERM 120
// The modifier only wins early with a key of the other hand; thumbs work with both ("hand" in keyboard.json)
#define CHORDAL_HOLD
// While typing fast, home row keys are letters. Shift and the thumb layers are left out in layers.h
#define FLOW_TAP_TERM 120

// Encoder read through the matrix ("custom" driver)
#define NUM_ENCODERS 1

// Encoder direction: set to 0 if the volume goes up when turning left
#ifndef LUNET_ENCODER_CW
#    define LUNET_ENCODER_CW 1
#endif

// EC11 with 20 clicks and 20 pulses: 0. With 30 clicks and 15 pulses: 1. VIA can change it
#ifndef LUNET_ENCODER_30
#    define LUNET_ENCODER_30 0
#endif

// 0.49 in display on the right half (optional). Use OLED_ROTATION_180 if the image is upside down
#define OLED_DISPLAY_64X32
#ifndef LUNET_OLED_ROTATION
#    define LUNET_OLED_ROTATION OLED_ROTATION_0
#endif

// Display settings of a keyboard that never saved its own (enum lunet_screens in lunet.h)
#ifndef LUNET_DISPLAY_SCREEN
#    define LUNET_DISPLAY_SCREEN SCREEN_CAT
#endif
#ifndef LUNET_DISPLAY_BRIGHTNESS
#    define LUNET_DISPLAY_BRIGHTNESS 255
#endif
// Turns the display off after this long without a key press, in ms (0: never)
#ifndef LUNET_DISPLAY_TIMEOUT
#    define LUNET_DISPLAY_TIMEOUT 300000
#endif
#define OLED_TIMEOUT 0 // replaced by the one above
#define OLED_UPDATE_INTERVAL 50

// Double-tap RESET on the RP2040-Zero to enter the bootloader
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET_TIMEOUT 500U

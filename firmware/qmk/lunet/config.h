// SPDX-License-Identifier: GPL-2.0-or-later
#pragma once

// Home row mods: segurar vira modificador, rolar rapido continua digitando
#define TAPPING_TERM 200
#define PERMISSIVE_HOLD
#define QUICK_TAP_TERM 120

// Encoder lido pela matriz (driver "custom")
#define NUM_ENCODERS 1

// Sentido do encoder: troque para 0 se o volume subir ao girar para a esquerda
#ifndef LUNET_ENCODER_CW
#    define LUNET_ENCODER_CW 1
#endif

// Dois toques no botao RESET do RP2040-Zero abrem o modo de gravacao
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET_TIMEOUT 500U

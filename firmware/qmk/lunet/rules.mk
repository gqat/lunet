SRC += matrix.c oled_link.c selftest.c
OLED_TRANSPORT = custom
# QMK's oled_driver.c leaves weak functions without a return when the transport is "custom"; oled_link.c overrides them all
EXTRAFLAGS += -Wno-error=return-type

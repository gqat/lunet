SRC += matrix.c oled_link.c
OLED_TRANSPORT = custom
# o oled_driver.c do QMK deixa funcoes weak sem return quando o transporte e "custom"; oled_link.c substitui todas
EXTRAFLAGS += -Wno-error=return-type

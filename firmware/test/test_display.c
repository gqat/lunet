// Runs the real lunet.c, checks the display settings and draws every screen.
// Usage: test_display [folder]  writes each screen as a PBM image.
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "lunet.h"
#include "via.h"
#include "glcdfont.c"
static uint8_t px[32][64]; static int cx,cy; static uint32_t eeprom; static uint8_t bright;
uint32_t layer_state,default_layer_state=1; static uint8_t mods_,wpm_; static bool caps_; static const char *dir;
uint8_t get_highest_layer(uint32_t s){uint8_t n=0; while(s>>=1)n++; return n;}
uint8_t get_mods(void){return mods_;} uint8_t get_oneshot_mods(void){return 0;} uint8_t get_current_wpm(void){return wpm_;}
led_t host_keyboard_led_state(void){led_t l={caps_};return l;}
uint32_t eeconfig_read_kb(void){return eeprom;} void eeconfig_update_kb(uint32_t v){eeprom=v;}
void keyboard_post_init_user(void){} bool process_record_user(uint16_t k,keyrecord_t*r){(void)k;(void)r;return true;}
bool oled_task_user(void){return true;} oled_rotation_t oled_init_user(oled_rotation_t r){return r;}
void oled_clear(void){memset(px,0,sizeof px);} uint8_t oled_set_brightness(uint8_t b){return bright=b;}
void oled_write_pixel(uint8_t x,uint8_t y,bool on){assert(x<64&&y<32); px[y][x]=on;}
void oled_set_cursor(uint8_t c,uint8_t l){cx=c*6;cy=l*8;}
void oled_write_char(char c,bool inv){assert(cx+6<=64&&cy+8<=32);
    for(int x=0;x<6;x++)for(int y=0;y<8;y++)px[cy+y][cx+x]=(font[(uint8_t)c*6+x]>>y&1)^inv;
    cx+=6;}
void oled_write(const char*s,bool inv){while(*s)oled_write_char(*s++,inv);}
uint16_t keycode_at_encodermap_location(uint8_t l,uint8_t e,bool cw){assert(!e&&cw); // same as the default keymap
    static const uint16_t m[]={KC_VOLU,MS_WHLD,C(KC_TAB),KC_BRIU}; return l<4?m[l]:0;}
static int lit(void){int n=0; for(int i=0;i<64*32;i++)n+=px[i/64][i%64]; return n;}
static void show(const char*name){ oled_task_kb(); printf("%s\n",name);
    for(int y=0;y<32;y+=2){for(int x=0;x<64;x++)fputs(px[y][x]?px[y+1][x]?"#":"'":px[y+1][x]?".":" ",stdout);puts("|");}
    if(dir){char p[300];snprintf(p,300,"%s/%s.pbm",dir,name);FILE*f=fopen(p,"w");assert(f);fprintf(f,"P1\n64 32\n");
        for(int i=0;i<64*32;i++)fprintf(f,"%d%c",px[i/64][i%64],i%64==63?'\n':' ');
        fclose(f);}}
static void next(void){keyrecord_t r={{1}}; assert(!process_record_kb(DISP_NXT,&r)); r.event.pressed=0; assert(!process_record_kb(DISP_NXT,&r));}
static uint8_t via(uint8_t cmd,uint8_t id,uint8_t v){uint8_t d[32]={cmd,id_custom_channel,id,v}; via_custom_value_command_kb(d,32); return d[0]==id_unhandled?0xFF:d[3];}
int main(int n,char**a){ dir=n>1?a[1]:0;
    keyboard_post_init_kb(); show("layer-base"); assert(bright==255&&lit());       // blank EEPROM: defaults
    static uint8_t base[32][64]; memcpy(base,px,sizeof px);
    layer_state=1<<1; show("layer-nav"); layer_state=1<<2; show("layer-num"); layer_state=1<<3; show("layer-fun"); layer_state=1<<12; show("layer-12");
    mods_=MOD_MASK_SHIFT|MOD_MASK_CTRL|MOD_MASK_ALT|MOD_MASK_GUI; caps_=1; layer_state=0; show("layer-mods");
    mods_=caps_=0; oled_task_kb(); assert(!memcmp(base,px,sizeof px));             // nothing left behind
    wpm_=87; next(); show("speed"); next(); show("moon"); next(); oled_task_kb(); assert(!lit()); // off
    keyboard_post_init_kb(); oled_task_kb(); assert(!lit());                       // the choice survives a reset
    next(); oled_task_kb(); assert(!memcmp(base,px,sizeof px));                    // back to the first screen
    assert(via(id_custom_set_value,1,1)==1&&via(id_custom_get_value,1,0)==1);
    via(id_custom_set_value,1,200); assert(via(id_custom_get_value,1,0)==1);       // invalid screen is ignored
    via(id_custom_set_value,2,40); oled_task_kb(); assert(bright==40);
    via(id_custom_save,0,0); via(id_custom_set_value,2,99); keyboard_post_init_kb(); assert(via(id_custom_get_value,2,0)==40);
    assert(via(0x55,1,0)==0xFF);
    puts("OK: every screen drawn; settings saved, restored and validated"); return 0;}

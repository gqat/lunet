// Runs the real lunet.c with a simulated clock: checks when each animation plays and the saved settings.
// Usage: test_display [folder]  writes the frames as PBM images.
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "lunet.h"
#include "via.h"
static uint8_t fb[256],bright; static bool on; static uint32_t eeprom,now,last_key; static bool caps_; static const char *dir;
uint32_t layer_state;
uint8_t get_highest_layer(uint32_t s){uint8_t n=0; while(s>>=1)n++; return n;}
uint32_t timer_read32(void){return now;} uint32_t timer_elapsed32(uint32_t t){return now-t;} uint32_t last_input_activity_elapsed(void){return now-last_key;}
led_t host_keyboard_led_state(void){led_t l={caps_};return l;}
uint32_t eeconfig_read_kb(void){return eeprom;} void eeconfig_update_kb(uint32_t v){eeprom=v;}
void keyboard_post_init_user(void){} bool process_record_user(uint16_t k,keyrecord_t*r){(void)k;(void)r;return true;}
bool oled_task_user(void){return true;} oled_rotation_t oled_init_user(oled_rotation_t r){return r;}
bool oled_on(void){return on=1;} bool oled_off(void){on=0;return 1;} uint8_t oled_set_brightness(uint8_t b){return bright=b;}
void oled_write_raw(const char*d,uint16_t n){assert(n==256&&on); memcpy(fb,d,n);}
static int px(int x,int y){return fb[x+y/8*64]>>y%8&1;}
static void show(void){for(int y=0;y<32;y+=2){for(int x=0;x<64;x++)fputs(px(x,y)?px(x,y+1)?"#":"'":px(x,y+1)?".":" ",stdout);puts("|");}}
static void save(const char*name,int i){if(!dir)return; char p[300];snprintf(p,300,"%s/%s-%02d.pbm",dir,name,i);FILE*f=fopen(p,"w");assert(f);fprintf(f,"P1\n64 32\n");
    for(int k=0;k<64*32;k++){fprintf(f,"%d%c",px(k%64,k/64),k%64==63?'\n':' ');}
    fclose(f);}
// 32 frames of 75 ms: one full loop of the sleeping cat
static void play(const char*name){for(int i=0;i<32;i++,now+=75){last_key=now; oled_task_kb(); save(name,i); if(i==2||i==16){printf("%s %d ms\n",name,i*75);show();}}}
static bool key(uint16_t k){keyrecord_t r={{1}}; last_key=now; bool a=process_record_kb(k,&r); r.event.pressed=0; assert(process_record_kb(k,&r)==a); return a;}
static uint8_t via(uint8_t cmd,uint8_t id,uint8_t v){uint8_t d[32]={cmd,id_custom_channel,id,v}; via_custom_value_command_kb(d,32); return d[0]==id_unhandled?0xFF:d[3];}
static bool same(const uint8_t*a){return !memcmp(a,fb,256);}
int main(int n,char**a){ dir=n>1?a[1]:0; static uint8_t cat[256],nav[256],first[256];
    keyboard_post_init_kb(); assert(oled_init_kb(OLED_ROTATION_0)==OLED_ROTATION_0);
    oled_task_kb(); assert(bright==255); memcpy(cat,fb,256); play("cat"); oled_task_kb(); assert(same(cat));   // the loop closes
    assert(key(KC_A)); oled_task_kb(); assert(same(cat));                          // ordinary keys do not wake the cat
    caps_=1; play("caps"); assert(!same(cat)); caps_=0; oled_task_kb(); assert(same(cat));
    layer_state=1<<1; play("nav"); memcpy(nav,fb,256); layer_state=1<<2; play("num"); assert(!same(nav));
    layer_state=1<<3; play("fun"); assert(key(KC_F1+4)); play("f5"); assert(key(KC_F12)); play("f12");
    layer_state=1<<12; play("l12"); layer_state=0; oled_task_kb(); assert(same(cat)); // released: back to sleep
    now+=1000; assert(key(KC_F1)); oled_task_kb(); assert(!same(cat)); now+=900; oled_task_kb(); assert(same(cat));
    caps_=1; oled_task_kb(); layer_state=1<<1; oled_task_kb(); layer_state=0; now+=5000; last_key=now; oled_task_kb(); memcpy(first,fb,256); assert(!same(cat)); caps_=0; // caps returns after the layer
    now+=LUNET_DISPLAY_TIMEOUT+1; oled_task_kb(); assert(!on); last_key=now; oled_task_kb(); assert(on); // off when idle, any key wakes it
    assert(!key(DISP_NXT)); oled_task_kb(); assert(!same(cat)); play("moon");
    assert(!key(DISP_NXT)); oled_task_kb(); assert(!on);
    keyboard_post_init_kb(); oled_task_kb(); assert(!on);                          // the choice survives a reset
    assert(!key(DISP_NXT)); oled_task_kb(); assert(on);
    via(id_custom_set_value,1,1); assert(via(id_custom_get_value,1,0)==1);
    via(id_custom_set_value,1,200); assert(via(id_custom_get_value,1,0)==1);       // invalid option is ignored
    via(id_custom_set_value,2,40); oled_task_kb(); assert(bright==40);
    via(id_custom_save,0,0); via(id_custom_set_value,2,99); keyboard_post_init_kb(); assert(via(id_custom_get_value,2,0)==40);
    assert(via(0x55,1,0)==0xFF);
    for(now=0;now<20000;now+=7){last_key=now; caps_=now/900&1; layer_state=now/2300%5<4?1u<<now/2300%5:0; if(now%1700<7)key(KC_F1+now/1700%12); oled_task_kb();} // any order, no crash
    puts("OK: cat, Caps Lock, layers, F keys and timeout; settings saved, restored and validated"); return 0;}

// Runs the real lunet.c with a simulated clock: checks when each animation plays and the saved settings.
// Usage: test_display [folder]  writes the frames as PBM images.
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "lunet.h"
#include "via.h"
static uint8_t fb[256],bright=255,panel=255; static bool on;   // bright: what QMK believes; panel: what the display got
static bool plugged,lost; static int resets,inits; static char typed[600];   // lost: the display missed a message since its last setup
bool lunet_display_present(void){return plugged;} bool lunet_display_lost(void){return lost;} void housekeeping_task_user(void){} void reset_keyboard(void){resets++;} void send_string(const char*s){strcat(typed,s);} bool oled_init(oled_rotation_t r){(void)r;inits++;panel=255;lost=!plugged;return plugged;}
 static uint32_t eeprom,now,last_key; static bool caps_; static const char *dir;
uint32_t layer_state;
uint8_t get_highest_layer(uint32_t s){uint8_t n=0; while(s>>=1)n++; return n;}
uint32_t timer_read32(void){return now;} uint32_t timer_elapsed32(uint32_t t){return now-t;} uint32_t last_input_activity_elapsed(void){return now-last_key;}
led_t host_keyboard_led_state(void){led_t l={caps_};return l;}
uint32_t eeconfig_read_kb(void){return eeprom;} void eeconfig_update_kb(uint32_t v){eeprom=v;}
void keyboard_post_init_user(void){} bool process_record_user(uint16_t k,keyrecord_t*r){(void)k;(void)r;return true;}
bool oled_task_user(void){return true;} oled_rotation_t oled_init_user(oled_rotation_t r){return r;}
bool oled_on(void){return on=1;} bool oled_off(void){on=0;return 1;} uint8_t oled_set_brightness(uint8_t b){if(b!=bright)panel=b; return bright=b;}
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
static uint32_t variant; static bool keymap_valid=1; uint32_t via_get_layout_options(void){return variant;} void via_eeprom_set_valid(bool v){keymap_valid=v;}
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
    // the keymap saved by the same variant is kept, the one of another variant is not
    variant=VIA_EEPROM_LAYOUT_OPTIONS_DEFAULT; via_init_kb(); assert(keymap_valid); variant++; via_init_kb(); assert(!keymap_valid);
    for(now=0;now<20000;now+=7){last_key=now; caps_=now/900&1; layer_state=now/2300%5<4?1u<<now/2300%5:0; if(now%1700<7)key(KC_F1+now/1700%12); oled_task_kb();} // any order, no crash
    // bootloader: a tap does nothing, 2 s do
    caps_=0; layer_state=0; keyrecord_t boot={{1}}; assert(!process_record_kb(QK_BOOT,&boot)); now+=500; housekeeping_task_kb(); boot.event.pressed=0; process_record_kb(QK_BOOT,&boot); now+=5000; housekeeping_task_kb(); assert(!resets);
    boot.event.pressed=1; process_record_kb(QK_BOOT,&boot); now+=2000; housekeeping_task_kb(); housekeeping_task_kb(); assert(resets==1);
    // display pulled out and back: set up again, once
    inits=0; plugged=1; now+=300; housekeeping_task_kb(); inits=0; now+=300; housekeeping_task_kb(); assert(!inits); plugged=0; now+=300; housekeeping_task_kb(); plugged=1; now+=300; housekeeping_task_kb(); now+=300; housekeeping_task_kb(); assert(inits==1);
    // display that did not answer the setup at power on, being slower than the keyboard: set up once it answers, once
    lost=1; inits=0; now+=300; housekeeping_task_kb(); now+=300; housekeeping_task_kb(); assert(inits==1&&!lost);
    // a display set up again starts at full brightness, and QMK does not know it: the saved one must be sent again
    via(id_custom_set_value,2,40); last_key=now; oled_task_kb(); assert(panel==40); lost=1; now+=300; housekeeping_task_kb(); oled_task_kb(); assert(panel==40);
    // encoder type
    via(id_custom_set_value,3,1); assert(lunet_encoder_30()); via(id_custom_set_value,3,7); assert(lunet_encoder_30()); via(id_custom_set_value,3,0); assert(!lunet_encoder_30());
    { keyrecord_t k={{1}}; assert(!process_record_kb(LN_KNOB,&k)&&lunet_encoder_30()); k.event.pressed=0; process_record_kb(LN_KNOB,&k); keyboard_post_init_kb(); assert(lunet_encoder_30()); assert(!key(LN_KNOB)&&!lunet_encoder_30()); } // from the keyboard, saved
    // self-test: a display that answers a moment after the first power-on still shows it; a later one does not start it
    { matrix_row_t z[6]={0}; eeprom=0; plugged=0; keyboard_post_init_kb(); now+=300; housekeeping_task_kb(); assert(!lunet_selftest_active());
      plugged=1; now+=300; housekeeping_task_kb(); assert(lunet_selftest_active()); now+=61000; lunet_selftest_scan(z); housekeeping_task_kb(); assert(eeprom&&!typed[0]);
      uint32_t saved=eeprom; eeprom=0; plugged=0; keyboard_post_init_kb(); for(int i=0;i<10;i++){now+=300; housekeeping_task_kb();} plugged=1; now+=300; housekeeping_task_kb(); assert(!lunet_selftest_active()); eeprom=saved; }
    // self-test: a keyboard that already has settings does not start it; the first power-on with a display does
    keyboard_post_init_kb(); assert(!lunet_selftest_active()); eeprom=0; plugged=0; keyboard_post_init_kb(); assert(!lunet_selftest_active());
    plugged=1; keyboard_post_init_kb(); assert(lunet_selftest_active()&&!typed[0]); matrix_row_t none[6]={0}; lunet_selftest_scan(none);
    for(int i=0;i<30;i++){matrix_row_t p[6]={0}; p[i/8]=1<<i%8; lunet_selftest_scan(p); lunet_selftest_scan(none);} last_key=now-999999; oled_task_kb(); assert(on); save("test",0); show(); now+=5000; oled_task_kb(); save("test",1); show();
    now+=61000; lunet_selftest_scan(none); assert(!lunet_selftest_active()); housekeeping_task_kb(); assert((eeprom&0xFF)==0x4D&&!typed[0]); keyboard_post_init_kb(); assert(!lunet_selftest_active());
    // without a display the result is typed
    lunet_selftest_scan(none); plugged=0; assert(!key(LN_TEST)); assert(lunet_selftest_active()); lunet_selftest_scan(none); now+=61000; lunet_selftest_scan(none); housekeeping_task_kb(); puts(typed); assert(strstr(typed,"RIGHT HALF - CABLE F1."));
    puts("OK: cat, Caps Lock, layers, F keys and timeout; settings saved, restored and validated; bootloader hold, display reconnection and self-test"); return 0;}

// Runs the real matrix.c against the circuit extracted from the netlist (hw.h).
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "quantum.h"
#include "encoder.h"
#include "oled_driver.h"
#include "hw.h"
#include "lunet.h"
static bool half_clicks, testing;                 // encoder type; self-test running
bool lunet_encoder_30(void){return half_clicks;} bool lunet_selftest_scan(const matrix_row_t c[MATRIX_ROWS]){(void)c;return testing;}
void matrix_init_custom(void); bool matrix_scan_custom(matrix_row_t m[]);
static bool out[32],lvl[32],pull[32]; static bool lk[23],rk[24]; static int cw,ccw;
// I2C display listening on the same wires: counts START/STOP and stores the received bytes
// A released SDA rises through the pull-up and the cable capacitance: it reads low for `rise` us after the MCU let go of a 0.
// The display must never pull SDA low while the MCU drives it high.
static int starts,stops,bits,present=1,rise; static bool psda=1,pscl=1,hold,sel_ok,rel_low; static uint8_t sh,rx[600]; static int nrx; static long t_us,t_rel;
static bool sda_line(void){ if(out[SDA])return lvl[SDA]; return !hold&&!(rel_low&&t_us-t_rel<rise); }
static void bus(void){
    assert(!(hold&&out[SDA]&&lvl[SDA]));
    bool c=out[SCL]?lvl[SCL]:1, d=sda_line();
    if(c&&pscl&&d!=psda){ if(!d){starts++;bits=0;nrx=0;sel_ok=1;} else {stops++;sel_ok=0;} }
    if(c&&!pscl&&sel_ok){ if(bits<8)sh=sh<<1|d; bits++; }
    if(!c&&pscl&&sel_ok){
        if(bits==8){ if(!nrx&&sh!=OLED_DISPLAY_ADDRESS<<1)sel_ok=0; else {rx[nrx++]=sh; hold=present;} }
        else if(bits==9){hold=0;bits=0;} }
    psda=sda_line(); pscl=c;}
void gpio_write_pin(pin_t p,bool v){lvl[p]=v;bus();} void gpio_set_pin_output(pin_t p){out[p]=1;bus();}
void gpio_set_pin_input_high(pin_t p){if(p==SDA&&out[SDA]){rel_low=!lvl[SDA];t_rel=t_us;} pull[p]=1;out[p]=0;bus();} void wait_us(int us){t_us+=us;bus();}
bool encoder_queue_event(uint8_t i,bool c){assert(i==0); if(c)cw++;else ccw++; return true;}
bool gpio_read_pin(pin_t p){ if(p==SDA){assert(!out[SDA]);return sda_line();} // a row goes low when a closed key ties it to a low column
    assert(pull[p]&&!out[p]);
    int y=0; for(int i=0;i<3;i++){assert(out[SEL[i]]); y|=lvl[SEL[i]]<<i;}
    for(int k=0;k<23;k++)if(lk[k]&&LEFT[k][0]==p){assert(out[LEFT[k][1]]); if(!lvl[LEFT[k][1]])return 0;}
    for(int k=0;k<24;k++)if(rk[k]&&RIGHT[k][0]==p&&RIGHT[k][1]==y)return 0;
    return 1;}
static void pos(int i,int*r,int*c){if(i<18){*r=i/6;*c=i%6;}else if(i<21){*r=i-18;*c=6;}else{*r=i-21;*c=7;}}
static void expect(matrix_row_t*e){int r,c; memset(e,0,6);
    for(int k=0;k<23;k++)if(lk[k]){pos(k,&r,&c);e[r]|=1<<c;}
    for(int k=0;k<24;k++)if(rk[k]&&k!=21&&k!=22){pos(k,&r,&c);e[r+3]|=1<<c;}}
// 45 user contacts: 23 left + 21 right + encoder button
static bool*sw(int i){return i<23?&lk[i]:i<44?&rk[i-23]:&rk[23];}
static matrix_row_t m[6],e[6]; static int n;
static void check(void){matrix_scan_custom(m);expect(e);assert(!memcmp(m,e,6));assert(!matrix_scan_custom(m));n++;}
static void phase(int a,int b){rk[21]=a;rk[22]=b;check();}
int main(void){
    matrix_init_custom(); assert(!matrix_scan_custom(m)); starts=stops=0;
    for(int a=0;a<45;a++)for(int b=a;b<45;b++)for(int c=b;c<45;c++)for(int d=c;d<45;d++){
        *sw(a)=*sw(b)=*sw(c)=*sw(d)=1;check();*sw(a)=*sw(b)=*sw(c)=*sw(d)=0;}
    for(int i=0;i<45;i++) { *sw(i)=1; }
    check(); assert(!cw&&!ccw);
    // encoder with every key pressed, then released
    for(int t=0;t<2;t++){
        for(int i=0;i<10;i++){phase(1,0);phase(1,1);phase(0,1);phase(0,0);}
        assert(cw==10*(t+1)&&ccw==10*t);
        for(int i=0;i<10;i++){phase(0,1);phase(1,1);phase(1,0);phase(0,0);}
        assert(cw==10*(t+1)&&ccw==10*(t+1));
        for(int i=0;i<45;i++)*sw(i)=0;
    }
    for(int i=0;i<50;i++){phase(1,0);phase(0,0);} assert(cw==20&&ccw==20); // bounce produces no event
    half_clicks=1; cw=ccw=0;                // 30 clicks, 15 pulses: one event at each half turn of the phases
    for(int i=0;i<10;i++){phase(1,0);phase(1,1);assert(cw==2*i+1);phase(0,1);phase(0,0);assert(cw==2*i+2);}
    for(int i=0;i<10;i++){phase(0,1);phase(1,1);phase(1,0);phase(0,0);}
    assert(cw==20&&ccw==20); for(int i=0;i<50;i++){phase(1,0);phase(0,0);} assert(cw==20&&ccw==20); half_clicks=0;
    testing=1; *sw(3)=1; matrix_scan_custom(m); for(int i=0;i<6;i++)assert(!m[i]); testing=0; check(); *sw(3)=0; check(); // no key leaves during the self-test
    assert(!starts&&!stops);              // no scan produced a START or STOP
    uint8_t cmd[]={0,0xAE,0xA8,31}, px[32]; for(int i=0;i<32;i++)px[i]=i*37^0x5A;
    oled_driver_init(); assert(!starts); stops=0;
    for(int i=0;i<200;i++){               // display and scans interleaved, with keys pressed
        *sw(i%45)=1; check(); assert(starts==2*i&&stops==2*i);
        assert(oled_send_cmd(cmd,4)&&nrx==5&&rx[0]==0x78&&!memcmp(rx+1,cmd,4)); check();
        assert(oled_send_data(px,32)&&nrx==34&&rx[1]==0x40&&!memcmp(rx+2,px,32)); check(); *sw(i%45)=0;}
    assert(lunet_display_present()); check(); present=0; assert(!lunet_display_present()); check(); assert(!oled_send_cmd(cmd,4)); check();   // no display: clean failure, the keyboard keeps working
    // Without the right half only the internal pull-up (80k max) and up to 3 m of cable (320 pF) are left: 24 us to reach 2 V
    rise=24; assert(!lunet_display_present()); check(); assert(!oled_send_cmd(cmd,3)&&lunet_display_lost()); /* bytes ending in 0 */ check(); present=1; assert(lunet_display_present()); check();
    long t0=t_us; assert(oled_send_data(px,32)); long frame=t_us-t0; assert(frame<34*33); check();  // frames stay fast
    t0=t_us; lunet_display_present(); long probe=t_us-t0; assert(probe<200); check();                        // and so does the check
    printf("frame of 32 bytes: %ld us; presence check: %ld us\n",frame,probe); printf("OK: %d scans; every combination of 1 to 4 out of 45 contacts, no ghosting; encoder exact; no display interference\n",n);return 0;}

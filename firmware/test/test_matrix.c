// Runs the real matrix.c against the circuit extracted from the netlist (hw.h).
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "quantum.h"
#include "encoder.h"
#include "hw.h"
#include "lunet.h"
static bool half_clicks, testing;                 // encoder type; self-test running
bool lunet_encoder_30(void){return half_clicks;} bool lunet_selftest_scan(const matrix_row_t c[MATRIX_ROWS]){(void)c;return testing;}
void matrix_init_custom(void); bool matrix_scan_custom(matrix_row_t m[]);
static bool out[32],lvl[32],pull[32]; static bool lk[23],rk[24],tie; static int cw,ccw; // tie: SW24, the row TIE to GND
static matrix_row_t m[6], e[6]; static int n;
void gpio_write_pin(pin_t p,bool v){lvl[p]=v;} void gpio_set_pin_output(pin_t p){out[p]=1;}
void gpio_set_pin_input_high(pin_t p){pull[p]=1;out[p]=0;}
static int tie_at=-1,waits; void wait_us(int us){assert(us>=10); if(waits++==tie_at)tie=!tie;} // SW24 can change halfway through a scan
bool encoder_queue_event(uint8_t i,bool c){assert(i==0); if(c)cw++;else ccw++; return true;}
bool gpio_read_pin(pin_t p){ // a row goes low when a closed key ties it to a low column
    assert(pull[p]&&!out[p]);
    int y=0; for(int i=0;i<3;i++){assert(out[SEL[i]]); y|=lvl[SEL[i]]<<i;}
    if(tie&&p==TIE)return 0;
    for(int k=0;k<23;k++)if(lk[k]&&LEFT[k][0]==p){assert(out[LEFT[k][1]]); if(!lvl[LEFT[k][1]])return 0;}
    for(int k=0;k<24;k++)if(rk[k]&&RIGHT[k][0]==p&&RIGHT[k][1]==y)return 0;
    return 1;}
static void pos(int i,int*r,int*c){if(i<18){*r=i/6;*c=i%6;}else if(i<21){*r=i-18;*c=6;}else{*r=i-21;*c=7;}}
static void expect(matrix_row_t*e){int r,c; memset(e,0,6);
    for(int k=0;k<23;k++)if(lk[k]){pos(k,&r,&c);e[r]|=1<<c;}
    for(int k=0;k<24;k++)if(rk[k]&&k!=21&&k!=22){pos(k,&r,&c);e[r+3]|=1<<c;}
    if(tie){e[2]|=1<<7;e[5]=m[5];}} // while SW24 is down its row keeps the state it had
// 45 user contacts: 23 left + 21 right + encoder button
static bool*sw(int i){return i<23?&lk[i]:i<44?&rk[i-23]:&rk[23];}
static void check(void){expect(e);matrix_scan_custom(m);matrix_scan_custom(m);assert(!memcmp(m,e,6));assert(!matrix_scan_custom(m));n++;}
static void phase(int a,int b){rk[21]=a;rk[22]=b;check();}
int main(void){
    matrix_init_custom(); assert(!matrix_scan_custom(m));
    for(int a=0;a<45;a++)for(int b=a;b<45;b++)for(int c=b;c<45;c++)for(int d=c;d<45;d++){
        *sw(a)=*sw(b)=*sw(c)=*sw(d)=1;check();*sw(a)=*sw(b)=*sw(c)=*sw(d)=0;}
    for(int i=0;i<44;i++) { *sw(i)=1; } // all but the knob push: the whole third row together is, by design, SW24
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
    // SW24: alone, then with every other key; the keys of its row neither appear nor disappear while it is down
    tie=1;check();assert(m[2]==1<<7&&!m[5]);tie=0;check();assert(!m[2]);
    for(int i=0;i<45;i++){
        *sw(i)=1;check();tie=1;check();assert(m[2]>>7&1);*sw(i)=0;check();tie=0;check();     // key first, released while SW24 is down
        tie=1;check();*sw(i)=1;check();tie=0;check();*sw(i)=0;check();}                       // SW24 first
    *sw(37)=1;check();const matrix_row_t held=m[5];assert(held);
    for(int k=0;k<8;k++)for(int d=0;d<2;d++){                                                // closing and opening in the middle of a scan
        waits=0;tie_at=k;matrix_scan_custom(m);tie_at=-1;assert(m[5]==held);check();assert(m[5]==held);}
    *sw(37)=0;check();
    // a key released, or pressed, right before SW24 keeps its new state (the debounced matrix would still have the old one)
    *sw(37)=1;check();*sw(37)=0;matrix_scan_custom(m);matrix_scan_custom(m);tie=1;check();assert(!m[5]);tie=0;check();
    *sw(37)=1;matrix_scan_custom(m);matrix_scan_custom(m);tie=1;check();assert(m[5]==held);*sw(37)=0;tie=0;check();assert(!m[5]);
    for(int t=0;t<2;t++){int c0=cw;tie=!t;for(int i=0;i<10;i++){phase(1,0);phase(1,1);phase(0,1);phase(0,0);}assert(cw==c0+10);} // the knob turns with it down
    printf("OK: %d checks; every combination of 1 to 4 out of 45 contacts, no ghosting; SW24 with every key; encoder exact\n",n);return 0;}

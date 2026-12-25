// Runs the real selftest.c with a simulated clock: each build fault must name the part to check.
#undef NDEBUG
#include <stdio.h>
#include <assert.h>
#include "lunet.h"
static uint32_t now; static matrix_row_t dead[6], stuck[6]; static int alias_bit=-1, bridge[2]={-1,-1};
uint32_t timer_read32(void){return now;} uint32_t timer_elapsed32(uint32_t t){return now-t;}
static void scan(int key,bool expect){ matrix_row_t m[6]; memcpy(m,stuck,6);
    if(key>=0){ int r=key/8,c=key%8; if(!(dead[r]>>c&1)){ m[r]|=1<<c; if(alias_bit>=0&&r>2)m[r]|=1<<(c^(1<<alias_bit)); }
        if(key==bridge[0]||key==bridge[1])for(int i=0;i<2;i++)m[bridge[i]/8]|=1<<bridge[i]%8; }
    assert(lunet_selftest_scan(m)==expect); now++; }
static void press(int key){for(int i=0;i<30;i++)scan(key,true); for(int i=0;i<30;i++)scan(-1,true);}
static void reset(void){memset(dead,0,6);memset(stuck,0,6);alias_bit=-1;bridge[0]=bridge[1]=-1;}
static void run(void){lunet_selftest_start(); for(int i=0;i<20;i++)scan(-1,true); for(int k=0;k<48;k++)press(k);}
static void expect(const char*a,const char*b){ now+=5000; bool ok=false; int n=0;
    for(;lunet_selftest_message(n);n++){ const char*x=lunet_selftest_line(0),*y=lunet_selftest_line(1); assert(strlen(x)<=10&&strlen(y)<=10); if(!strcmp(a,x)&&!strcmp(b,y))ok=true; else printf("  also: %s / %s\n",x,y); }
    printf("%-10s | %-10s %s (%d)\n",a,b,ok?"ok":"MISSING",n); assert(ok&&n==1); }
int main(void){ setbuf(stdout,NULL);
    assert(!lunet_selftest_active()); matrix_row_t z[6]={1}; assert(!lunet_selftest_scan(z));      // off: keys pass
    run(); assert(!lunet_selftest_missing()&&!lunet_selftest_message(0));
    now+=2500; scan(-1,true); assert(!lunet_selftest_active()); scan(-1,true); scan(-1,false);     // good board: ends by itself
    // half way: asks for the rest, complains only after the user stops
    lunet_selftest_start(); scan(-1,true); press(0); assert(lunet_selftest_missing()==47); assert(!lunet_selftest_message(0)); now+=5000; assert(lunet_selftest_message(0));
    for(int i=0;i<2100;i++)scan(0,true);
    assert(!lunet_selftest_active()); scan(0,true); scan(-1,true); scan(-1,false); // holding ends it; that key is not typed
    lunet_selftest_start(); scan(-1,true); now+=61000; scan(-1,true); assert(!lunet_selftest_active()); scan(-1,true);
    reset(); dead[0]=1<<4; run(); expect("SW5 L","CHECK D5");
    reset(); dead[4]=1<<6; run(); expect("SW20 R","CHECK D20");
    reset(); dead[1]=1<<7; run(); expect("SW23 L","CHECK D23");
    reset(); dead[3]=1<<7; run(); expect("KNOB A","CHECK D22");
    reset(); dead[5]=1<<7; run(); expect("KNOB PUSH","CHECK D24");
    reset(); dead[1]=0xFF; run(); expect("LEFT ROW2","U1 GP1");
    reset(); dead[2]=0x7F; run(); expect("LEFT ROW3","U1 GP2");
    reset(); dead[4]=0xFF; run(); expect("RIGHT ROW2","JP2");
    reset(); dead[3]=dead[4]=dead[5]=0xFF; dead[2]=1<<7; run(); expect("RIGHT HALF","CABLE F1");
    reset(); dead[2]=1<<7; run(); expect("SW24 R","SOCKET");
    reset(); dead[5]=0xFF; dead[2]=1<<7; run(); expect("RIGHT ROW3","JP3");
    reset(); dead[1]=dead[0]=1<<7; run(); expect("LEFT COL8","U1 GP13");
    reset(); stuck[2]=1<<7; dead[5]=0xFF; run(); expect("SW24 R","STUCK DOWN"); // or its row shorted to GND
    for(int c=0;c<8;c++){static const int L[]={29,28,27,26,15,14,9,13},R[]={15,14,13,12,11,10,9,7}; char a[12],b[12];
        reset(); dead[0]=dead[1]=1<<c; if(c<7)dead[2]=1<<c; run(); sprintf(a,"LEFT COL%d",c+1); sprintf(b,"U1 GP%d",L[c]); expect(a,b);
        reset(); dead[3]=dead[4]=dead[5]=1<<c; run(); sprintf(a,"RIGHT COL%d",c+1); sprintf(b,"U2 PIN %d",R[c]); expect(a,b);}
    for(int b=0;b<3;b++){char x[12],y[12]; reset(); alias_bit=b; run(); sprintf(x,"SELECT A%d",b); sprintf(y,"U2 PIN %d",b+1); expect(x,y);}
    reset(); bridge[0]=1; bridge[1]=2; run(); expect("SHORT LEFT","SW2 SW3");
    reset(); bridge[0]=3*8+0; bridge[1]=4*8+0; run(); expect("SHORT RGHT","SW1 SW7");
    reset(); stuck[1]=1<<3; run(); expect("SW10 L","STUCK DOWN");
    reset(); stuck[0]=0xFF; run(); expect("LEFT ROW1","GND SHORT");
    // 30-click encoder resting with both phases closed and not turned yet: still to be tested, not stuck
    reset(); stuck[3]=stuck[4]=1<<7; lunet_selftest_start(); scan(-1,true); now+=5000; for(int i=0;lunet_selftest_message(i);i++)assert(strcmp(lunet_selftest_line(1),"STUCK DOWN"));
    // two faults at once: both are shown
    reset(); dead[0]=1; dead[5]=1<<2; run(); now+=5000; assert(lunet_selftest_message(0)&&!strcmp(lunet_selftest_line(0),"SW1 L")); assert(lunet_selftest_message(1)&&!strcmp(lunet_selftest_line(0),"SW15 R")); assert(!lunet_selftest_message(2));
    // the right half dead does not hide a fault of the left half
    reset(); dead[3]=dead[4]=dead[5]=0xFF; dead[2]=1<<7; dead[0]=1<<4; run(); now+=5000; assert(lunet_selftest_message(0)&&!strcmp(lunet_selftest_line(0),"RIGHT HALF"));
    assert(lunet_selftest_message(1)&&!strcmp(lunet_selftest_line(0),"SW5 L")&&!strcmp(lunet_selftest_line(1),"CHECK D5")); assert(!lunet_selftest_message(2));
    puts("OK: a good board passes; missing keys, rows, columns, select wires, shorts and stuck keys name the part"); return 0;}

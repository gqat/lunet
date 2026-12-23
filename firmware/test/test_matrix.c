// Executa o matrix.c real contra o circuito extraido do netlist (hw.h).
#include <stdio.h>
#include <assert.h>
#include "quantum.h"
#include "encoder.h"
#include "hw.h"
void matrix_init_custom(void); bool matrix_scan_custom(matrix_row_t m[]);
static bool out[32],lvl[32],pull[32]; static bool lk[20],rk[21]; static int cw,ccw;
void gpio_write_pin(pin_t p,bool v){lvl[p]=v;} void gpio_set_pin_output(pin_t p){out[p]=1;}
void gpio_set_pin_input_high(pin_t p){pull[p]=1;} void wait_us(int us){(void)us;}
bool encoder_queue_event(uint8_t i,bool c){assert(i==0); if(c)cw++;else ccw++; return true;}
bool gpio_read_pin(pin_t p){ // a linha cai se uma tecla fechada a leva a uma coluna em nivel baixo
    assert(pull[p]&&!out[p]);
    int y=0; for(int i=0;i<3;i++){assert(out[SEL[i]]); y|=lvl[SEL[i]]<<i;}
    for(int k=0;k<20;k++)if(lk[k]&&LEFT[k][0]==p){assert(out[LEFT[k][1]]); if(!lvl[LEFT[k][1]])return 0;}
    for(int k=0;k<21;k++)if(rk[k]&&RIGHT[k][0]==p&&RIGHT[k][1]==y)return 0;
    return 1;}
static void pos(int i,int*r,int*c){if(i<15){*r=i/5;*c=i%5;}else if(i<18){*r=i-15;*c=5;}else{*r=i-18;*c=6;}}
static void expect(matrix_row_t*e){int r,c; memset(e,0,6);
    for(int k=0;k<20;k++)if(lk[k]){pos(k,&r,&c);e[r]|=1<<c;}
    for(int k=0;k<21;k++)if(rk[k]&&k!=18&&k!=19){pos(k,&r,&c);e[r+3]|=1<<c;}}
// 39 contatos do usuario: 20 esquerda + 18 direita + botao do encoder
static bool*sw(int i){return i<20?&lk[i]:i<38?&rk[i-20]:&rk[20];}
static matrix_row_t m[6],e[6]; static int n;
static void check(void){matrix_scan_custom(m);expect(e);assert(!memcmp(m,e,6));assert(!matrix_scan_custom(m));n++;}
static void phase(int a,int b){rk[18]=a;rk[19]=b;check();}
int main(void){
    matrix_init_custom(); assert(!matrix_scan_custom(m));
    for(int a=0;a<39;a++)for(int b=a;b<39;b++)for(int c=b;c<39;c++)for(int d=c;d<39;d++){
        *sw(a)=*sw(b)=*sw(c)=*sw(d)=1;check();*sw(a)=*sw(b)=*sw(c)=*sw(d)=0;}
    for(int i=0;i<39;i++) { *sw(i)=1; }
    check(); assert(!cw&&!ccw);
    // encoder com todas as teclas pressionadas e depois soltas
    for(int t=0;t<2;t++){
        for(int i=0;i<10;i++){phase(1,0);phase(1,1);phase(0,1);phase(0,0);}
        assert(cw==10*(t+1)&&ccw==10*t);
        for(int i=0;i<10;i++){phase(0,1);phase(1,1);phase(1,0);phase(0,0);}
        assert(cw==10*(t+1)&&ccw==10*(t+1));
        for(int i=0;i<39;i++)*sw(i)=0;
    }
    for(int i=0;i<50;i++){phase(1,0);phase(0,0);} assert(cw==20&&ccw==20); // repique nao gera evento
    printf("OK: %d leituras; todas as combinacoes de 1 a 4 entre 39 contatos, sem fantasma; encoder exato\n",n);return 0;}

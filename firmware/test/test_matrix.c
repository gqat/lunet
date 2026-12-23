#include <stdio.h>
#include <assert.h>
#include "quantum.h"
#include "hw.h"
void matrix_init_custom(void); bool matrix_scan_custom(matrix_row_t m[]);
static bool out[32],lvl[32],pull[32]; static bool key[36];
void gpio_write_pin(pin_t p,bool v){lvl[p]=v;} void gpio_set_pin_output(pin_t p){out[p]=1;}
void gpio_set_pin_input_high(pin_t p){pull[p]=1;} void wait_us(int us){(void)us;}
bool gpio_read_pin(pin_t p){ // linha cai se alguma tecla dela leva a uma coluna em nivel baixo
    assert(pull[p]&&!out[p]);
    int y=0; for(int i=0;i<3;i++){assert(out[SEL[i]]); y|=lvl[SEL[i]]<<i;}
    for(int k=0;k<18;k++){
        if(key[k]&&LEFT[k][0]==p){assert(out[LEFT[k][1]]); if(!lvl[LEFT[k][1]])return 0;}
        if(key[18+k]&&RIGHT[k][0]==p&&RIGHT[k][1]==y)return 0;
    } return 1;}
static void expect(matrix_row_t*e){memset(e,0,6);
    for(int k=0;k<36;k++)if(key[k]){int h=k/18,i=k%18,r=i<15?i/5:i-15,c=i<15?i%5:5;e[r+3*h]|=1<<c;}}
int main(void){
    matrix_row_t m[6]={0},e[6]; int n=0; matrix_init_custom(); assert(!matrix_scan_custom(m));
    #define CHECK() do{matrix_scan_custom(m);expect(e);assert(!memcmp(m,e,6));assert(!matrix_scan_custom(m));n++;}while(0)
    for(int a=0;a<36;a++)for(int b=a;b<36;b++)for(int c=b;c<36;c++)for(int d=c;d<36;d++){key[a]=key[b]=key[c]=key[d]=1;CHECK();key[a]=key[b]=key[c]=key[d]=0;}
    memset(key,1,sizeof key);CHECK();
    printf("OK: %d combinacoes (todas de 1 a 4 teclas + 36 juntas), sem fantasma\n",n);return 0;}

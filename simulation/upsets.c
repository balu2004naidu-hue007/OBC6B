#include "obc.h"
#include <stdio.h>
#include <assert.h>
int main(void){
 puts("flipped,restored,rejected,wrong_accepted");
 for(int n=1;n<=4;n++){
  int ok=0,reject=0,wrong=0;
  for(int m=1;m<8192;m++)if(__builtin_popcount(m)==n)
   for(int a=0;a<256;a++){
    uint16_t w=encode(a)^m;uint8_t b;
    if(decode(&w,&b)<0)reject++;else if(b==a)ok++;else wrong++;
   }
  if(n==1)assert(ok==3328);
  if(n==2)assert(reject==19968);
  printf("%d,%d,%d,%d\n",n,ok,reject,wrong);
 }
}

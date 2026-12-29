#include <stdio.h>
#include <assert.h>
#include "core.h"
int main(void){
 health h={0};frame f[3];decision d;
 for(unsigned e=0;e<65536;e++){
  for(int i=0;i<3;i++)f[i]=pack(e,encode(e&255));
  d=step(&h,e,f,7);assert(d.enable&&d.value==(e&255)&&d.agree==7);
 }
 for(int i=0;i<3;i++)for(int bit=0;bit<48;bit++){
  h=(health){0};for(int j=0;j<3;j++)f[j]=pack(0,encode(42));
  f[i].b[bit/8]^=1<<(bit%8);
  d=step(&h,0,f,7);assert(d.enable&&d.value==42&&d.valid==(7^(1<<i)));
 }
 h=(health){0};
 for(int i=0;i<3;i++)f[i]=pack(1,encode(42));
 f[2]=pack(0,encode(42));
 for(int k=0;k<3;k++){d=step(&h,1,f,7);assert(d.enable&&d.valid==3);}
 assert(h.blocked==4);f[2]=f[0];
 d=step(&h,1,f,5);assert(!d.enable);
 for(int k=0;k<4;k++){d=step(&h,1,f,7);assert(h.blocked==(k==3?0:4));}
 f[1]=pack(1,encode(42)^1);d=step(&h,1,f,7);assert(d.corrected==2&&d.value==42);
 f[1]=pack(1,encode(42)^3);d=step(&h,1,f,7);assert(d.valid==5&&d.value==42);
 f[1]=f[2]=pack(1,encode(43));d=step(&h,1,f,7);assert(d.enable&&d.value==43);
 puts("PASS all 65536 epochs, 144 single frame flips, stale quarantine, inhibit, re-entry, ECC, correlated-error counterexample.");
}

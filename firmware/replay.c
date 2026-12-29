#include "core.h"
#include <stdio.h>
#include <assert.h>
int main(void){
 puts("[");
 for(int k=0;k<6;k++){
  health h={0};puts("[");
  for(int e=0;e<12;e++){
   uint8_t x=e^90;frame f[3];unsigned mask=7;int fault=e>=2&&e<=4;
   for(int i=0;i<3;i++)f[i]=pack(e,encode(x));
   if(fault)switch(k){
    case 0:f[2]=pack(e,encode(x)^8);break;
    case 1:f[2]=pack(e,encode(x)^3);break;
    case 2:f[2]=pack(e-1,encode(x));break;
    case 3:f[2].b[3]^=8;break;
    case 4:mask=1;break;
    case 5:f[1]=f[2]=pack(e,encode(x+1));break;
   }
   decision d=step(&h,e,f,mask);
   assert(d.enable==!(k==4&&e>=2));
   if(d.enable)assert(d.value==x+(k==5&&fault));
   printf("[%d,%d,%d,%d,%d,%d,%d,%d,%d,%d]%s\n",x,d.value,d.enable,d.valid,d.corrected,d.agree,h.blocked,h.clean[0],h.clean[1],h.clean[2],e==11?"":",");
  }
  puts(k==5?"]":"],");
 }
 puts("]");
}

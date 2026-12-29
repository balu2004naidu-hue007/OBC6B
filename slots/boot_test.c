#include "select.h"
#include <assert.h>
#include <stdio.h>
static uint8_t buf[2][SLOT_BYTES];
int main(void){
 slot s[2];journal j={0,1,0};
 for(unsigned i=0;i<2;i++){
  FILE *f=fopen(i?"laneB.bin":"laneA.bin","rb");assert(f);
  unsigned n=fread(buf[i],1,SLOT_BYTES,f);assert(feof(f));fclose(f);
  s[i]=(slot){i?BBASE:ABASE,n,checksum(buf[i],n),buf[i]};assert(valid(s[i],i));
 }
 assert(choose(s,&j)==1);assert(!confirm(&j,1,0));assert(choose(s,&j)==0);
 j.trial=1;assert(choose(s,&j)==1);assert(confirm(&j,1,1));assert(choose(s,&j)==1);
 for(int i=0;i<2;i++){
  for(unsigned k=0;k<s[i].size;k++){
   j=(journal){1-i,i,0};buf[i][k]^=1;assert(choose(s,&j)==1-i);buf[i][k]^=1;
   unsigned n=s[i].size;s[i].size=k;assert(!valid(s[i],i));s[i].size=n;
  }
 }
 s[0].crc^=1;s[1].crc^=1;assert(choose(s,&j)==-1);
 printf("PASS trial, rollback, confirmation, %u truncated and %u single-bit damaged images, both invalid\n",s[0].size+s[1].size,s[0].size+s[1].size);
}

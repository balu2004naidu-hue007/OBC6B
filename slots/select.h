#pragma once
#include <stdint.h>
#include <stddef.h>
#define SLOT_BYTES (56u*1024)
#define ABASE 0x08004000u
#define BBASE 0x08012000u
typedef struct {uint32_t base,size,crc;const uint8_t *image;} slot;
typedef struct {unsigned confirmed,trial,attempted;} journal;
static uint32_t checksum(const uint8_t *p,unsigned n){
 uint32_t v=~0u;for(;n;n--){v^=*p++;for(int k=0;k<8;k++)v=(v>>1)^((v&1)?0xedb88320u:0);}
 return ~v;
}
static uint32_t le(const uint8_t *p){
 return p[0]|(uint32_t)p[1]<<8|(uint32_t)p[2]<<16|(uint32_t)p[3]<<24;
}
static int valid(slot s,unsigned i){
 if(s.base!=(i?BBASE:ABASE)||s.size<64||s.size>SLOT_BYTES||!s.image)return 0;
 uint32_t sp=le(s.image),pc=le(s.image+4);
 return sp>0x20000000&&sp<=0x20004000&&!(sp&7)&&(pc&1)&&pc>=s.base+64&&pc<s.base+s.size&&checksum(s.image,s.size)==s.crc;
}
// Caller must persist the attempted flag atomically before transfer. -1 means remain in recovery.
int choose(slot s[2],journal *j){
 if(j->confirmed>1||j->trial>2||j->attempted>1)return -1;
 if(j->trial<2&&j->trial!=j->confirmed&&!j->attempted&&valid(s[j->trial],j->trial)){
  j->attempted=1;return (int)j->trial;
 }
 j->trial=2;j->attempted=0;
 return valid(s[j->confirmed],j->confirmed)?(int)j->confirmed:-1;
}
int confirm(journal *j,unsigned active,int selfcheck){
 if(!selfcheck||active>1||j->trial!=active||j->attempted!=1)return 0;
 j->confirmed=active;j->trial=2;j->attempted=0;return 1;
}

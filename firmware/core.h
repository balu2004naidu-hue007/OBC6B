#pragma once
#include "../simulation/obc.h"
typedef struct {uint8_t b[6];} frame;
typedef struct {uint8_t strikes[3],clean[3],blocked;} health;
typedef struct {uint8_t value,valid,corrected,agree,enable;} decision;
static inline uint8_t crc(const uint8_t *p,unsigned n){
 uint8_t z=0;
 while(n--){z^=*p++;for(int i=0;i<8;i++)z=(z<<1)^((z&128)?7:0);}
 return z;
}
static inline frame pack(uint16_t epoch,uint16_t word){
 frame r={{0xa5,epoch,epoch>>8,word,word>>8,0}};
 r.b[5]=crc(r.b,5);return r;
}
static inline decision step(health *h,uint16_t epoch,frame f[3],unsigned present){
 decision d={0};uint8_t x[3]={0};
 for(int i=0;i<3;i++){
  uint8_t *b=f[i].b;
  if(!(present>>i&1)||b[0]!=165||(b[1]+256*b[2])!=epoch||crc(b,5)!=b[5])continue;
  uint16_t w=b[3]+256*b[4];int rc=decode(&w,&x[i]);
  if(rc>=0)d.valid|=1<<i;
  if(rc>0)d.corrected|=1<<i;
 }
 unsigned eligible=d.valid&~h->blocked;
 for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
  if((eligible>>i&1)&&(eligible>>j&1)&&x[i]==x[j]){d.enable=1;d.value=x[i];}
 for(int i=0;i<3;i++){
  unsigned bit=1<<i;
  if(d.enable&&(d.valid&bit)&&x[i]==d.value){
   d.agree|=bit;h->strikes[i]=0;
   if((h->blocked&bit)&&++h->clean[i]>=4){h->blocked&=~bit;h->clean[i]=0;}
  }else{
   h->clean[i]=0;
   if((d.enable||!(d.valid&bit))&&h->strikes[i]<3)h->strikes[i]++;
   if(h->strikes[i]>=3)h->blocked|=bit;
  }
 }
 return d;
}

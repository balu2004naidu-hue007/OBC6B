#pragma once
#include "core.h"
// Bench profile only. Bits 6:0 reserve percent, bit 7 eclipse.
// Commands 0 hold, 1 housekeeping, 2 sample, 3 high-rate collection.
static inline uint8_t schedule(uint8_t sample){
 unsigned soc=sample&127;
 if(soc>100||soc<20)return 0;
 if(sample&128)return soc>=75?2:1;
 if(soc>=70)return 3;
 return soc>=40?2:1;
}
static inline uint8_t orbit(uint16_t e){
 static const uint8_t samples[16]={85,83,75,65,45,39,208,193,163,145,22,41,60,69,73,82};
 return samples[e&15];
}
typedef struct {uint8_t streak;} interlock;
typedef struct {uint8_t level,reason;} output;
// Independently expressed allowed intervals for a proposed activity level.
static inline output authorize(interlock *s,decision d,uint8_t sample,uint8_t changes){
 unsigned r=sample&127,night=sample>>7;
 bool permitted=false;
 switch(d.value){
  case 0:permitted=r<=19;break;
  case 1:permitted=r>=20&&r<=(night?74:39);break;
  case 2:permitted=night?r>=75:(r>=40&&r<=69);break;
  case 3:permitted=!night&&r>=70;break;
 }
 unsigned reason=!d.enable?1:r>100?2:changes?3:!permitted?4:0;
 if(reason||!d.value){s->streak=0;return (output){0,reason?reason:5};}
 if(s->streak<2)s->streak++;
 if(s->streak!=2){s->streak=1;return (output){0,6};}
 return (output){d.value,0};
}
#define PACKET 14
static inline void telemetry(uint8_t *p,uint16_t e,uint8_t sample,uint8_t rails,uint8_t changed,uint8_t blocked,decision d,output o){
 p[0]=0xd6;p[1]=e;p[2]=e>>8;p[3]=sample;p[4]=rails;p[5]=changed;p[6]=blocked;
 p[7]=d.valid;p[8]=d.corrected;p[9]=d.agree;p[10]=d.enable?d.value:255;
 p[11]=o.level;p[12]=o.reason;p[13]=crc(p,13);
}
// A vetoed majority cannot use its bad proposal to isolate the dissenter.
static inline decision evaluate(health *h,interlock *s,uint16_t e,frame f[3],unsigned mask,
                               uint8_t sample,uint8_t changes,output *o){
 health candidate=*h;
 decision d=step(&candidate,e,f,mask);
 *o=authorize(s,d,sample,changes);
 if(d.enable && (sample&127)<=100){
  interlock scratch={2};
  output independent=authorize(&scratch,d,sample,0);
  if(independent.reason==4){
   for(int j=0;j<3;j++)h->clean[j]=0;
   return d;
  }
 }
 *h=candidate;
 return d;
}

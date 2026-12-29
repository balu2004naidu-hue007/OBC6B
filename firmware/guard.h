#pragma once
#include "mission.h"
// SECDED-protected persistent-in-RAM voter state. No command is restored on reset.
typedef struct {uint16_t words[8];} protected_state;
static inline void guard_store(volatile protected_state *m,const health *h,const interlock *s){
 for(unsigned i=0;i<3;i++){
  m->words[i]=encode(h->strikes[i]);m->words[i+3]=encode(h->clean[i]);
 }
 m->words[6]=encode(h->blocked);m->words[7]=encode(s->streak);
}
static inline int guard_load(volatile protected_state *m,health *h,interlock *s){
 uint8_t b[8];int corrected=0;
 for(unsigned i=0;i<8;i++){
  uint16_t w=m->words[i];int rc=decode(&w,&b[i]);
  if(rc<0)return -1;
  if(rc){m->words[i]=w;corrected++;}
 }
 if(b[6]>7||b[7]>2)return -1;
 for(unsigned j=0;j<6;j++)if(b[j]>3)return -1;
 for(unsigned i=0;i<3;i++){h->strikes[i]=b[i];h->clean[i]=b[i+3];}
 h->blocked=b[6];s->streak=b[7];return corrected;
}
// Diverse recomputation from raw frames. Check authorization after the primary vote.
static inline bool independent_check(const frame f[3],unsigned mask,unsigned blocked,unsigned e,
 unsigned sample,unsigned change,unsigned prior,unsigned level){
 if(!level)return true;
 if(!prior||change||level!=schedule(sample))return false;
 unsigned matches=0;
 for(int j=0;j<3;j++){
  const uint8_t *p=f[j].b;
  if(!(mask&(1u<<j))||(blocked&(1u<<j))||p[0]!=165||p[1]!=(e&255)||p[2]!=(e>>8)||crc(p,5)!=p[5])continue;
  unsigned distance=(p[3]+256u*p[4])^encode(level);
  if(distance<8192&&!(distance&(distance-1)))matches++;
 }
 return matches>=2;
}

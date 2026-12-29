#ifndef OBC_H
#define OBC_H
#include <stdint.h>
#include <stdbool.h>
// Extended Hamming (13,8), data at positions 3,5,6,7,9,10,11,12.
static inline uint16_t encode(uint8_t x){
 unsigned word=0,j=0,s=0;
 for(unsigned i=1;i<=12;i++) if(i&(i-1)){
   if(x & (1u<<j)){ word|=1u<<(i-1); s^=i; }
   ++j;
 }
 for(unsigned i=1;i<=8;i*=2)if(i&s)word|=1u<<(i-1);
 return word|((unsigned)__builtin_parity(word)<<12);
}
// Return -1 on detected uncorrectable error. Scrub corrected codewords in place.
static inline int decode(uint16_t *stored,uint8_t *result){
 unsigned x=*stored,s=0,j=0,y=0;
 if(x>>13)return -1;
 for(unsigned i=1;i<=12;i++)if(x&(1u<<(i-1)))s^=i;
 unsigned bad=__builtin_parity(x);
 if((!bad&&s)||s>12)return -1;
 if(bad)x^=1u<<(s?s-1:12);
 for(unsigned i=1;i<=12;i++)if(i&(i-1)){
  y|=((x>>(i-1))&1u)<<j; ++j;
 }
 *stored=x;*result=y;return (int)bad;
}
typedef struct {uint32_t epoch;uint16_t protected_byte;bool present;} reply;
static inline bool vote(reply lanes[3], uint32_t now, uint8_t *out){
 uint8_t v[3]={0};bool ok[3];
 for(int i=0;i<3;i++)ok[i]=lanes[i].present&&lanes[i].epoch==now&&decode(&lanes[i].protected_byte,&v[i])>=0;
 for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)
  if(ok[i]&&ok[j]&&v[i]==v[j]){*out=v[i];return true;}
 return false; // caller must inhibit transmission
}
#endif

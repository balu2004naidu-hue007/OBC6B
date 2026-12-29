#include "obc.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 int singles=0,doubles=0,tmr=0;
 for(int x=0;x<256;x++){
  uint16_t w=encode(x),t=w;uint8_t y;
  assert(!decode(&t,&y)&&y==x);
  for(int i=0;i<13;i++){
   t=w^(1u<<i);assert(decode(&t,&y)==1&&y==x&&t==w);singles++;
   for(int j=0;j<i;j++){t=w^(1u<<i)^(1u<<j);assert(decode(&t,&y)<0);doubles++;}
  }
  for(int i=0;i<3;i++){
   reply a[3]={{42,w,true},{42,w,true},{42,w,true}};
   for(int z=0;z<256;z++){
    a[i].protected_byte=encode(z);assert(vote(a,42,&y)&&y==x);tmr++;
   }
   a[i].present=false;assert(vote(a,42,&y)&&y==x);
   a[(i+1)%3].epoch=41;assert(!vote(a,42,&y));
  }
 }
 reply b[3]={{1,encode(1),true},{1,encode(2),true},{1,encode(3),true}};
 uint8_t r=0;assert(!vote(b,1,&r));
 b[1].protected_byte=encode(1);assert(vote(b,1,&r)&&r==1);
 printf("PASS 256 clean words, %d corrected singles, %d detected doubles, %d one-lane substitutions, 768 missing-lane and 768 lost-quorum cases, split vote and recovery.\n",singles,doubles,tmr);
}

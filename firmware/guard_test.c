#include <assert.h>
#include <stdio.h>
#include "guard.h"
int main(void){
 health h={{1,2,3},{3,0,1},2};interlock s={1};protected_state base;
 guard_store(&base,&h,&s);
 int count=0;
 for(int i=0;i<8;i++)for(int j=0;j<13;j++){
  protected_state t=base;t.words[i]^=1<<j;
  assert(guard_load(&t,&h,&s)==1&&t.words[i]==base.words[i]);
  for(int k=j+1;k<13;k++){
   t=base;t.words[i]^=(1<<j)|(1<<k);assert(guard_load(&t,&h,&s)<0);
  }
 }
 for(unsigned x=0;x<256;x++)for(unsigned a=0;a<4;a++)for(unsigned b=0;b<4;b++)
 for(unsigned c=0;c<4;c++)for(unsigned mask=0;mask<8;mask++)for(unsigned q=1;q<=3;q++){
  frame f[]={pack(255,encode(a)),pack(255,encode(b)),pack(255,encode(c))};
  int n=((mask&1)&&a==q)+((mask&2)&&b==q)+((mask&4)&&c==q);
  assert(independent_check(f,mask,0,255,x,0,1,q)==(n>=2&&schedule(x)==q));
  assert(!independent_check(f,mask,0,255,x,1,1,q));
  assert(!independent_check(f,mask,0,255,x,0,0,q));
  count++;
 }
 printf("PASS state scrub 104 single and 624 double faults. Secondary vote %d combinations plus source and cold-start vetoes.\n",count);
}

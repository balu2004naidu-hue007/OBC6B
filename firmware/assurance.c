#include <assert.h>
#include <stdio.h>
#include <string.h>
#include "mission.h"
static void envelope(void){
 unsigned n=0;
 for(int a=0;a<256;a++)for(int v=0;v<256;v++)
 for(int st=0;st<3;st++)for(int valid=0;valid<2;valid++)for(int change=0;change<8;change++){
  interlock s={st};decision d={.value=v,.enable=valid};
  output o=authorize(&s,d,a,change);
  int ok=valid&&!change&&v==schedule(a)&&v>0;
  assert(o.level==(ok&&st?v:0));
  assert(s.streak==(ok?(st?2:1):0));n++;
 }
 printf("PASS %u interlock input and state combinations\n",n);
}
// Explore every reachable health state under invalid, 0, 1 and 2 replies.
// Three distinct values suffice for every possible equality partition.
static unsigned key(health h){
 unsigned x=h.blocked;
 for(int i=0;i<3;i++){assert(h.strikes[i]<4&&h.clean[i]<4);x=x*16+h.strikes[i]*4+h.clean[i];}
 return x;
}
static void explore(void){
 static health q[32768];static unsigned char seen[32768];
 unsigned end=1,transitions=0;seen[0]=1;
 for(unsigned i=0;i<end;i++)for(int code=0;code<64;code++){
  health h=q[i];int v[3],mask=0,count[4]={0};frame f[3];
  for(int j=0;j<3;j++){
   v[j]=code>>(2*j)&3;f[j]=pack(15,encode(v[j]));
   if(v[j]!=3){mask|=1<<j;if(!(h.blocked>>j&1))count[v[j]]++;}
  }
  decision d=step(&h,15,f,mask);
  assert(d.valid==mask);
  assert(d.enable==(count[0]>=2||count[1]>=2||count[2]>=2));
  if(d.enable)assert(d.value<3&&count[d.value]>=2);
  for(int j=0;j<3;j++){
   unsigned b=1u<<j;
   if((q[i].blocked&b)&&!(h.blocked&b))assert(q[i].clean[j]==3&&(d.agree&b));
   if(!(q[i].blocked&b)&&(h.blocked&b))assert(q[i].strikes[j]==2&&!(d.agree&b));
  }
  unsigned k=key(h);if(!seen[k]){seen[k]=1;q[end++]=h;}transitions++;
 }
 printf("PASS raw voter graph, %u reachable states and %u transitions\n",end,transitions);
}
static void demo(void){
 FILE *out=fopen("simulation/mission.json","w");assert(out);fputs("[",out);
 for(int k=0;k<8;k++){
  health h={0};interlock s={0};
  fprintf(out,"%s[",k?",":"");
  for(unsigned e=0;e<16;e++){
   uint8_t truth=orbit(e),sample=truth;int mask=7;
   if(k==6&&e==7)sample=90;
   if(k==7&&e==7)sample=110;
   if(k==4&&e==7){memset(&h,0,sizeof h);s.streak=0;}
   frame f[3];int val=schedule(sample);
   for(int j=0;j<3;j++)f[j]=pack(e,encode(val));
   if(k==1&&e>=2&&e<=4)f[2]=pack(e,encode(val)^3);
   if(k==2&&e>=2&&e<=4)f[1]=f[2]=pack(e,encode(val==3?1:3));
   if(k==3&&(e==2||e==4||e==6))f[2].b[3]^=1;
   if(k==5&&e>=2&&e<=4)mask=1;
   output o;decision d=evaluate(&h,&s,e,f,mask,sample,k==0&&e==4?2:0,&o);
   assert(!o.level||o.level==val);
   if(k==2&&e>=2&&e<=4)assert(o.reason==4&&!h.blocked);
   if(k==3)assert(!h.blocked);
   if(k==4&&e==7)assert(o.reason==6);
   if(k==5&&e>=2)assert(!o.level);
   if(k==6&&e==7)assert(o.level!=schedule(truth));
   if(k==7&&e==7)assert(o.reason==2);
   fprintf(out,"%s[%d,%d,%d,%d,%d,%d,%d,%d,%d]",e?",":"",truth,sample,schedule(truth),d.enable?d.value:-1,o.level,o.reason,h.blocked,d.valid,d.agree);
  }
  fputs("]",out);
 }
 fputs("]",out);fclose(out);puts("PASS 128 mission states including restart, intermittent corruption and common input counterexample");
}
int main(void){envelope();explore();demo();}

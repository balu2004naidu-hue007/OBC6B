// STM32G431CBT6 bench demonstrator. Reset clock HSI16. Polling, no IRQ.
#include "mission.h"
#define R(a) (*(volatile uint32_t *)(uintptr_t)(a))
enum {A=0x48000000,B=A+1024,RCC=0x40021000,U1=0x40013800,U2=0x40004400,U3=0x40004800,WD=0x40003000};
#define TICK R(0xe0001004)
#define PET (R(WD)=0xaaaa)
static void wait_ticks(uint32_t n){uint32_t t=TICK;while(TICK-t<n){}}
static void mode(unsigned p,unsigned i,unsigned m){
 R(p)=(R(p)&~(3u<<(i*2)))|(m<<(i*2));
}
static void uart(unsigned u,unsigned port,unsigned pin,unsigned dir){
 unsigned a=port+32+4*(pin/8),s=4*(pin%8);
 R(a)=(R(a)&~(15u<<s))|(7u<<s);
 mode(port,pin,2); R(u+12)=139;R(u)=1|dir;
}
static void init(void){
 R(0xe000edfc)|=1<<24;R(0xe0001000)|=1;
 R(RCC+0x4c)|=3;R(RCC+0x58)|=3<<17;R(RCC+0x60)|=1<<14;
 (void)R(RCC+0x60);
 R(WD)=0xcccc;R(WD)=0x5555;R(WD+4)=4;R(WD+8)=500;
 while(R(WD+12)&3){} PET;
}
#define BIT 3200u
#ifdef RECORDER
#define BUS_IO 1
#endif
#ifdef BUS_IO
#define VOTER 1
#include "buses.h"
#ifdef RECORDER
#include "journal.h"
#endif
#endif
#ifdef VOTER
#include "spi.h"
#include "guard.h"
volatile protected_state protected_ram;
volatile uint32_t scrubbed,guard_fault;
volatile uint32_t scenario_override;
typedef struct {uint16_t epoch;uint8_t rails,change,blocked;decision vote;uint8_t sample;output command;uint8_t digest;} event;
volatile event logbook[64];
volatile uint32_t head;
static void sendbyte(unsigned b){
 R(A+24)=1<<16;wait_ticks(BIT);
 for(int i=0;i<8;i++){R(A+24)=(b>>i&1)?1:65536;wait_ticks(BIT);}
 R(A+24)=1;wait_ticks(3*BIT);
}
static void run(void){
 const unsigned u[3]={U1,U2,U3};
 R(A+24)=1;mode(A,0,1);
 for(int i=0;i<3;i++)mode(B,i,0);
 uart(U1,A,10,4);uart(U2,A,3,4);uart(U3,B,11,4);
 spi_init();interlock gate={0};health h={0};uint8_t last=R(B+16)&7;
#ifdef BUS_IO
 bool can_ready=buses_init();
#ifdef RECORDER
 journal_boot();
#endif
#endif
 for(uint16_t e=0;;e++){
  wait_ticks(800000);PET;
#ifdef BUS_IO
  uint8_t sample=acquire();
#else
  uint32_t injection=scenario_override;
  uint8_t sample=(injection&256)?(uint8_t)injection:orbit(e);
#endif
  uint8_t msg[3]={e,e>>8,sample};
  for(int i=0;i<3;i++){R(u[i]+32)=15;R(u[i]+24)=8;}
  sendbyte(msg[0]);sendbyte(msg[1]);sendbyte(sample);sendbyte(crc(msg,3));
  uint32_t t=TICK;frame f[3]={0};unsigned count[3]={0},bad=0,mask=0;
  while(TICK-t<80000)for(int i=0;i<3;i++){
   unsigned st=R(u[i]+28);
   if(st&15){bad|=1<<i;R(u[i]+32)=15;}
   if(st&32){uint8_t b=R(u[i]+36);if(count[i]<6)f[i].b[count[i]++]=b;else bad|=1<<i;}
  }
  for(int i=0;i<3;i++)if(count[i]==6)mask|=1<<i;
  uint8_t rails=R(B+16)&7;
  int corrections=guard_load(&protected_ram,&h,&gate);
  if(corrections<0)guard_fault=1;else scrubbed+=corrections;
  unsigned prior=gate.streak,blocked=h.blocked;
  output o;decision d=evaluate(&h,&gate,e,f,mask&~bad,sample,rails^last,&o);
  if(!independent_check(f,mask&~bad,blocked,e,sample,rails^last,prior,o.level))guard_fault=2;
  if(guard_fault){o=(output){0,7};gate.streak=0;h.blocked=7;}
  else guard_store(&protected_ram,&h,&gate);
  uint8_t packet[PACKET];telemetry(packet,e,sample,rails,rails^last,h.blocked,d,o);
#ifdef SUPERVISOR
  packet[0]=0xd7;packet[7]=0;packet[8]=0;packet[9]=blocked;
  for(unsigned j=0;j<3;j++){uint16_t w=f[j].b[3]+256u*f[j].b[4];uint8_t x;
   if((d.valid>>j&1)&&decode(&w,&x)>=0&&x<4){packet[7]|=1<<j;packet[8]|=x<<(2*j);}}
  packet[13]=crc(packet,13);
#endif
  transmit(packet);
#ifdef BUS_IO
  can_status=can_ready?publish(e,sample,rails,h.blocked,o):NO_CLOCK;
  if(can_status)can_dropped++;
#ifdef RECORDER
  if(eps_status!=TIMEOUT)journal_save(packet);
#endif
#endif
  logbook[head%64]=(event){e,rails,rails^last,h.blocked,d,sample,o,packet[13]};head++;last=rails;
 }
}
#else
volatile uint16_t inject_mask;
volatile uint8_t substitute;
static int readbyte(void){
 while(R(A+16)&1){}wait_ticks(BIT+BIT/2);
 int b=0;
 for(int i=0;i<8;i++){b|=(R(A+16)&1)<<i;wait_ticks(BIT);}
 return (R(A+16)&1)?b:-1;
}
static void run(void){
 mode(A,0,0);R(A+12)=(R(A+12)&~3u)|1;uart(U2,A,2,8);
 for(;;){
  unsigned t=TICK;
  while(TICK-t<8*BIT)if(!(R(A+16)&1))t=TICK;
  int a=readbyte(),b=readbyte(),sample=readbyte(),c=readbyte();uint8_t m[3]={a,b,sample};
  if(a<0||b<0||sample<0||c!=crc(m,3))continue;
  PET;
  // Payload scheduling for bench testing. Inject before transport CRC.
  wait_ticks(16000); // 1 ms guard while U7 finishes stop and idle bits
  frame f=pack(a+256*b,encode(schedule(sample)^substitute)^inject_mask);
  for(int i=0;i<6;i++){while(!(R(U2+28)&128)){}R(U2+40)=f.b[i];}
 }
}
#endif
extern uint32_t _bss,_end;
void reset(void){for(uint32_t *p=&_bss;p<&_end;p++)*p=0;init();run();}
static void trap(void){for(;;){}}
__attribute__((section(".vectors"),used))
void (*const vectors[16])(void)={[0]=(void(*)(void))0x20004000,[1]=reset,[2 ... 15]=trap};

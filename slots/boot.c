#include "select.h"
#include "manifest.h"
#include "record.h"
// RAM mailbox in a gap above .bss and below the 4 KiB stack. Caller writes both words.
#define BOX ((volatile uint32_t*)0x20002f00)
#define TRY 0x719aa317u
#define RUN 0x669c1241u
#define GOOD 0x32aff8e3u
static void mark(uint32_t n){BOX[1]=~n;BOX[0]=n;}
static void stop(void){for(;;){}}
void reset(void){
 slot s[2]={{ABASE,ASIZE,ACRC,(void*)ABASE},{BBASE,BSIZE,BCRC,(void*)BBASE}};
 uint32_t v=BOX[0];if(BOX[1]!=~v)v=0;
 unsigned trial=v==TRY;
 unsigned selectB=(trial||v==GOOD||(v==0&&persistentB()))&&valid(s[1],1);
 if(!selectB&&!valid(s[0],0)){mark(0);stop();}
 mark(selectB?(trial?RUN:GOOD):0);
 uint32_t base=selectB?BBASE:ABASE;
 *(volatile unsigned*)0xe000ed08=base;
 uint32_t sp=*(uint32_t*)base,pc=*(uint32_t*)(base+4);
 __asm__ volatile("dsb\n isb\n msr msp,%0\n bx %1"::"r"(sp),"r"(pc):"memory");
 __builtin_unreachable();
}
__attribute__((section(".vectors"),used))
void (*const vector[16])(void)={[0]=(void(*)(void))0x20004000,[1]=reset,[2 ... 15]=stop};

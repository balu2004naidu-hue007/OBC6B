// Optional external 3.3 V FRAM on J15, 7-bit 0x50, 16-bit addresses.
// One writer. No recovered record ever authorizes a command.
#pragma once
static bool fram_xfer(unsigned addr,uint8_t *p,unsigned n,bool rd){
 unsigned t=TICK;
 while(R(I2C+24)&32768)if(TICK-t>96000)return false;
 R(I2C+28)=0x3f38;
 R(I2C+4)=0xa0|(1<<13)|((2+(rd?0:n))<<16)|(rd?0:(1<<25));
 unsigned i=0;bool reading=false;
 for(;;){
  unsigned s=R(I2C+24);
  if(s&0x3f10||TICK-t>96000)return false;
  if(s&2){
   if(reading||i>=2+(rd?0:n))return false;
   R(I2C+40)=i==0?addr>>8:i==1?addr&255:p[i-2];i++;
  }
  if(s&64){
   if(!rd||reading||i!=2)return false;
   reading=true;i=0;R(I2C+4)=0xa0|(1<<10)|(1<<13)|(n<<16)|(1<<25);
  }
  if(s&4){if(!reading||i>=n)return false;p[i++]=R(I2C+36);}
  if(s&32){R(I2C+28)=32;return reading==rd&&i==n+(rd?0:2);}
 }
}
static uint32_t get32(const uint8_t *p){
 uint32_t v=0;for(int i=3;i>=0;i--)v=(v<<8)|p[i];return v;
}
static void set32(uint8_t *p,uint32_t v){for(int i=0;i<4;i++,v>>=8)p[i]=v;}
static uint32_t checksum(const uint8_t *b){
 uint32_t c=~0u;
 for(int i=1;i<20;i++){c^=b[i];for(int j=0;j<8;j++)c=(c>>1)^((c&1)?0xedb88320u:0);}
 return ~c;
}
static bool valid_record(uint8_t *b){return b[0]==0xa5&&b[1]==1&&get32(b+20)==checksum(b);}
volatile uint32_t recovered_seq,recovered_valid,storage_fault;
volatile uint8_t recovered_packet[14];
static uint32_t serial;
static unsigned slot;
static void journal_boot(void){
 for(unsigned j=0;j<2;j++){
  uint8_t b[24];
  if(!fram_xfer(24*j,b,24,true)){storage_fault=1;i2c_reset();return;}
  if(!valid_record(b))continue;
  uint32_t x=get32(b+2),gap=x-serial;
  if(!recovered_valid||(gap&&gap<0x80000000u)){
   recovered_valid=1;recovered_seq=serial=x;slot=j^1;
   for(int k=0;k<14;k++)recovered_packet[k]=b[6+k];
  }
 }
}
static void journal_save(const uint8_t *p){
 if(storage_fault)return;
 uint8_t b[24],marker=0,check[24];unsigned a=slot*24;
 b[0]=0xa5;b[1]=1;set32(b+2,serial+1);
 for(int i=0;i<14;i++)b[6+i]=p[i];
 set32(b+20,checksum(b));
 if(!fram_xfer(a,&marker,1,false)||!fram_xfer(a+1,b+1,23,false)||
    !fram_xfer(a,b,1,false)||!fram_xfer(a,check,24,true))goto fail;
 for(int i=0;i<24;i++)if(check[i]!=b[i])goto fail;
 serial++;slot^=1;return;
fail:storage_fault=1;i2c_reset();
}

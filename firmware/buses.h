#pragma once
// Bench EPS at 7-bit address 0x2a. No output authority over CAN.
enum {I2C=0x40005400,CAN=0x40006400,TXRAM=0x4000a400+632};
enum {GOOD,NACK,LINE,TIMEOUT,BADCRC,OLD,RANGE};
enum {SENT,NO_CLOCK,FULL,BUS_OFF,NO_ACK,EXPIRED};
volatile uint8_t eps_status,can_status;
volatile uint32_t eps_rejected,can_dropped;
static uint16_t sequence;
static bool have_sequence;
static void alternate(unsigned port,unsigned pin,unsigned af){
 unsigned r=port+32+4*(pin/8),s=(pin%8)*4;
 R(r)=(R(r)&~(15u<<s))|(af<<s);
 mode(port,pin,2);
}
static void i2c_reset(void){
 R(I2C)=0;wait_ticks(64);
 // 16 MHz PCLK1. Prescaler 2, low 48 ticks, high 36 ticks.
 R(I2C+16)=0x1042232f;
 R(I2C+28)=0x3f38;
 R(I2C)=1;
}
static unsigned eps_read(uint8_t *sample){
 uint32_t start=TICK;uint8_t buf[4];unsigned n=0;
 while(R(I2C+24)&(1<<15))if(TICK-start>32000)return TIMEOUT;
 R(I2C+28)=0x3f38;
 R(I2C+4)=(0x2a<<1)|(1<<10)|(1<<13)|(4<<16)|(1<<25);
 for(;;){
  unsigned st=R(I2C+24);
  if(st&(1<<4))return NACK;
  if(st&0x3f00)return LINE;
  if(st&4){if(n>=4)return LINE;buf[n++]=(uint8_t)R(I2C+36);}
  if(st&32)break;
  if(TICK-start>32000)return TIMEOUT;
 }
 R(I2C+28)=32;
 if(n!=4)return LINE;
 if(crc(buf,3)!=buf[3])return BADCRC;
 uint16_t seq=buf[0]+256*buf[1],gap=seq-sequence;
 if(have_sequence&&(gap==0||gap>=32768))return OLD;
 if((buf[2]&127)>100)return RANGE;
 sequence=seq;have_sequence=true;*sample=buf[2];return GOOD;
}
static uint8_t acquire(void){
 uint8_t sample=127;
 eps_status=eps_read(&sample);
 if(eps_status){eps_rejected++;i2c_reset();}
 return sample;
}
static bool wait_reg(unsigned reg,unsigned mask,unsigned want){
 unsigned t=TICK;
 while((R(reg)&mask)!=want)if(TICK-t>80000)return false;
 return true;
}
static bool buses_init(void){
 R(RCC+0x58)|=(1<<21)|(1<<25);(void)R(RCC+0x58);
 R(B+4)|=(1<<6)|(1<<7);alternate(B,6,4);alternate(B,7,4);i2c_reset();
 R(RCC)|=1<<18;R(RCC)|=1<<16; // HSE bypass, 8 MHz at PF0
 if(!wait_reg(RCC,1<<17,1<<17))return false;
 R(RCC+0x88)&=~(3u<<24);
 R(CAN+0x18)&=~(1u<<4);
 if(!wait_reg(CAN+0x18,8,0))return false;
 R(CAN+0x18)|=1;
 if(!wait_reg(CAN+0x18,1,1))return false;
 R(CAN+0x18)|=2;R(CAN+0x100)=0;
 R(CAN+0x18)=3|(1<<6); // classical CAN, disable automatic retries
 R(CAN+0x1c)=(11u<<8)|2u; // 8 MHz / (1 + 12 + 3), SJW 1
 R(CAN+0xc0)=0;R(CAN+0x80)=0x3f;
 for(unsigned i=0;i<848;i+=4)R(0x4000a400+i)=0;
 alternate(A,11,9);alternate(A,12,9);
 R(CAN+0x18)&=~1u;
 return wait_reg(CAN+0x18,1,0);
}
static unsigned publish(uint16_t epoch,uint8_t sample,uint8_t rails,uint8_t blocked,output o){
 if(R(CAN+0x44)&128)return BUS_OFF;
 unsigned q=R(CAN+0xc4),idx=(q>>16)&3;
 if((q&(1<<21))||idx>=3)return FULL;
 unsigned base=TXRAM+72*idx,bit=1u<<idx;
 uint8_t bytes[8]={epoch,epoch>>8,sample,o.level,o.reason,rails|(blocked<<4),eps_status,0};
 bytes[7]=crc(bytes,7);
 R(base)=0x321u<<18;R(base+4)=8u<<16;
 for(int i=0;i<8;i+=4)R(base+8+i)=bytes[i]|bytes[i+1]<<8|bytes[i+2]<<16|(uint32_t)bytes[i+3]<<24;
 R(CAN+0xcc)=bit;
 unsigned t=TICK;
 for(;;){
  if(R(CAN+0xd4)&bit)return SENT;
  if(R(CAN+0xd8)&bit)return NO_ACK;
  if(TICK-t>32000){R(CAN+0xd0)=bit;return EXPIRED;}
 }
}

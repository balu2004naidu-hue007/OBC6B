// J14 write-only GPIO SPI, mode 0. Bench telemetry only.
static void spi_init(void){
 R(A+24)=(1<<4)|(1<<21)|(1<<23);
 mode(A,4,1);mode(A,5,1);mode(A,7,1);
}
static void transmit(const uint8_t *p){
 R(A+24)=1<<20;
 for(unsigned i=0;i<PACKET;i++)for(unsigned mask=128;mask;mask>>=1){
  R(A+24)=(p[i]&mask)?1<<7:1<<23;
  wait_ticks(160);R(A+24)=1<<5;
  wait_ticks(160);R(A+24)=1<<21;
 }
 wait_ticks(160);R(A+24)=1<<4;
}

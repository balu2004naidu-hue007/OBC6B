// Two 2 KiB pages, programmed externally while reset is held.
// Write three doublewords in order. No generation wrap supported.
static unsigned generation(uint32_t address){
 const uint32_t *p=(const uint32_t*)address;
 if(p[0]!=0x36424a31u||!p[1]||p[2]>1||p[3]!=(p[2]?BCRC:ACRC)||
    p[4]!=checksum((const uint8_t*)p,16)||p[5]!=0x55aa5aa5u)return 0;
 return p[1];
}
static unsigned persistentB(void){
 const uint32_t x=0x08003000,y=0x08003800;
 unsigned i=generation(x),j=generation(y);
 return i==j?0:((const uint32_t*)(i>j?x:y))[2];
}

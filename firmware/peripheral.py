"""Run the bus image against synthetic I2C1/FDCAN1 registers and ARM lane images."""
from emulate import execute,UC_HOOK_MEM_READ,UC_HOOK_MEM_WRITE,Path
import struct,csv,json
I=0x40005400
F=0x40006400
RCC=0x40021000
def crc(data):
 z=0
 for v in data:
  z^=v
  for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
 return z
faults=['normal','normal','wrap','repeat','normal','normal','CRC','NACK','busy','line','range','backwards','normal','normal','normal','normal']
class Peripheral:
 def __init__(self,clock=True):
  self.clock=clock;self.sent={};self.status=[];self.cancel=[];self.started=False
 def attach(self,m,syms,events):
  def wr(a,v):m.mem_write(a,struct.pack('<I',v))
  def read(a):return int.from_bytes(m.mem_read(a,4),'little')
  def onread(m,kind,a,size,v,user):
   i=len(events)
   if a==RCC and self.clock and read(a)&65536:wr(a,read(a)|131072)
   if a==I+24:
    if getattr(self,"mem_mode",False):wr(a,self.flags());return
    flags=32768 if i==8 else 0
    if self.started:flags={7:16,9:256}.get(i,4 if self.buf else 32)
    wr(a,flags)
   if a==I+36 and getattr(self,"mem_mode",False):wr(a,self.take());return
   if a==I+36:wr(a,self.buf.pop(0))
   if a==F+0xc4:wr(a,((i%3)<<16)|(1<<21 if i==5 else 0))
   if a==F+0x44:wr(a,128 if i==14 else 0)
  def onwrite(m,kind,a,size,v,user):
   i=len(events)
   if a==I and not v:self.started=False
   if a==I+4:
    self.mem_mode=(v&1023)==0xa0
    if self.mem_mode:self.begin(v);return
    assert v==0x2042454
    seq={3:0,11:1}.get(i,(65534+i)&65535)
    self.buf=[seq&255,seq>>8,110 if i==10 else 81]
    self.buf.append(crc(self.buf)^(i==6));self.started=True
   if a==I+40:self.put(v)
   if (a==I and not v) or (a==I+28 and v&32):self.mem_mode=False
   if a==I+28 and v&32:self.started=False
   if a==F+0xcc:
    assert v==1<<(i%3)
    base=0x4000a678+72*(i%3)
    assert read(base)==0x321<<18 and read(base+4)==8<<16
    data=bytes(m.mem_read(base+8,8));assert crc(data)==0
    self.sent[i]=data.hex()
    wr(F+0xd4,0 if i in (12,13) else v);wr(F+0xd8,v if i==12 else 0)
   if a==F+0xd0:self.cancel.append(i)
   if a==syms['head'] and v:
    self.status.append([read(syms[s])&255 for s in ['eps_status','can_status']])
  for a in [RCC,I+24,I+36,F+0xc4,F+0x44]:m.hook_add(UC_HOOK_MEM_READ,onread,begin=a,end=a)
  for a in [I,I+4,I+40,I+28,F+0xcc,F+0xd0,syms['head']]:m.hook_add(UC_HOOK_MEM_WRITE,onwrite,begin=a,end=a)

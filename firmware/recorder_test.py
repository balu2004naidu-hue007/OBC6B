"""Power cuts are between complete FRAM bytes. Every boot loads recorder.bin again."""
import emulate, zlib
from peripheral import *
class Stop(Exception):pass
class Model(Peripheral):
 def __init__(self,data,limit=26,mode=''):
  super().__init__();self.data=data;self.limit=limit;self.writes=0;self.mode=mode
 def attach(self,m,syms,events):
  super().attach(m,syms,events)
  def snapshot(m,kind,a,size,v,user):
   if v!=0x2042454:return
   val=lambda s:int.from_bytes(m.mem_read(syms[s],4),'little')
   self.snap=(val('recovered_valid'),val('recovered_seq'),bytes(m.mem_read(syms['recovered_packet'],14)),val('storage_fault'))
   if self.mode=='boot':raise Stop()
  m.hook_add(UC_HOOK_MEM_WRITE,snapshot,begin=I+4,end=I+4)
 def begin(self,v):
  self.left=(v>>16)&255;self.rd=bool(v&1024);self.end=bool(v>>25)
  if not self.rd:self.addr=[]
 def flags(self):
  if self.mode=='absent':return 16
  if self.mode=='timeout':return 0
  if self.left:return 4 if self.rd else 2
  return 32 if self.end else 64
 def put(self,v):
  assert self.left and not self.rd
  self.left-=1
  if len(self.addr)<2:
   self.addr.append(v);self.ptr=int.from_bytes(bytes(self.addr),'big');return
  if self.writes==self.limit:raise Stop()
  self.data[self.ptr]=v;self.ptr+=1;self.writes+=1
  if self.writes==self.limit:raise Stop()
 def take(self):
  assert self.left and self.rd
  self.left-=1;self.ptr+=1;return self.data[self.ptr-1]
def run(data,limit=26,mode=''):
 b=Model(data,limit,mode)
 try:b.result=execute('recorder',bus=b)
 except Stop:pass
 return b
emulate.N=1
d=bytearray([255]*48)
for i in [1,2]:
 b=run(d);assert b.writes==25 and b.snap[:2]==(i>1,i-1) and not b.snap[-1]
 assert d[(i-1)*24+6:i*24]==b.result[2][0]+zlib.crc32(d[(i-1)*24+1:i*24-4]).to_bytes(4,'little')
def boot(data,n):
 r=run(data,mode='boot').snap
 assert r[:2]==(n!=0,n) and not r[-1],(r,n)
 if n:assert r[2]==data[(0 if n%2 else 24)+6:(0 if n%2 else 24)+20]
for k in range(26):
 t=d.copy();assert run(t,k).writes==k;boot(t,2+(k==25))
print('PASS compiled ARM restart after 26 byte-boundary power cuts')
for k in range(192):
 t=d.copy();t[24+k//8]^=1<<(k%8);boot(t,1)
print('PASS 192 bit flips in latest slot, older record selected')
for fault in ['absent','timeout']:
 x=run(d.copy(),mode=fault);assert x.snap[-1] and not x.writes and len(x.result[1])==1
t=d.copy()
for offset,num in [(0,0xffffffff),(24,0)]:
 t[offset+2:offset+6]=num.to_bytes(4,'little')
 t[offset+20:offset+24]=zlib.crc32(t[offset+1:offset+20]).to_bytes(4,'little')
assert run(t,mode='boot').snap[:2]==(1,0)
print('PASS serial wrap, absent memory and timeout. Cold boot never restores actuator authority.')
emulate.N=16
wave,_,_=execute('recorder',bus=Model(bytearray(48),1000))
frames=[execute('lane',wave,lane=k) for k in range(3)]
d=bytearray(48);b=Model(d,1000)
same,ev,packets=execute('recorder',rx=frames,bus=b)
assert same==wave and b.writes==375 and len(packets)==16,(same==wave,b.writes,len(packets),b.snap)
assert d[6:20]==packets[-1] and d[30:44]==packets[-2]
assert [x[11] for x in ev]==[3 if k in (1,2,13,14,15) else 0 for k in range(16)]
boot(d,15)
print('PASS 16 integrated ARM epochs, three lanes, EPS faults, CAN, 15 saves with busy-bus skip and recovery of last exact SPI packet')

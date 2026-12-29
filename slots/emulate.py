from unicorn import *
from unicorn.arm_const import *
from pathlib import Path
import struct
a,b=0x8004000,0x8012000
def run(state,damage=0,pages=()):
 m=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
 for addr,n in [(0x8000000,131072),(0x20000000,16384),(0xe0000000,65536)]:m.mem_map(addr,n)
 for addr,name in [(0x8000000,'loader'),(a,'laneA'),(b,'laneB')]:
  image=bytearray(Path(name+'.bin').read_bytes())
  if (addr==b and damage&1) or (addr==a and damage&2):image[88]^=8
  m.mem_write(addr,bytes(image))
 for k in range(2):m.mem_write(0x8003000+k*2048,(pages[k] if k<len(pages) else b"").ljust(2048,b"\xff"))
 m.mem_write(0x20002f00,struct.pack('<II',state,state^0xffffffff))
 sp,pc=struct.unpack('<II',m.mem_read(0x8000000,8));m.reg_write(UC_ARM_REG_SP,sp)
 def hook(m,address,*args):
  if address>=a:m.emu_stop()
 m.hook_add(UC_HOOK_CODE,hook);m.emu_start(pc,0,count=400000)
 dest=int.from_bytes(m.mem_read(0xe000ed08,4),'little')
 if dest:assert m.reg_read(UC_ARM_REG_PC)==(int.from_bytes(m.mem_read(dest+4,4),'little')&~1)
 return dest,int.from_bytes(m.mem_read(0x20002f00,4),'little')
assert run(0)[0]==a
dest,state=run(0x719aa317);assert dest==b and run(state)[0]==a
assert run(0x32aff8e3)[0]==b and run(0x32aff8e3,1)[0]==a
assert run(0x719aa317,3)[0]==0
print('PASS ARM loader default A, trial B, warm rollback A, externally confirmed B, corrupted B, both invalid')
import zlib
def record(seq,id):
 data=struct.pack('<4I',0x36424a31,seq,id,zlib.crc32(Path('lane'+'AB'[id]+'.bin').read_bytes()))
 return data+struct.pack('<II',zlib.crc32(data),0x55aa5aa5)
x,y,z=record(1,0),record(2,1),record(3,0)
for k,data in enumerate([x,y,z]):Path('example'+str(k+1)+'.bin').write_bytes(data)
assert run(0,0,[x,y])[0]==b and run(0,1,[x,y])[0]==a
assert run(0,0,[z,y])[0]==a
for k in range(24):
 assert run(0,0,[x,y[:k]])[0]==a
 assert run(0,0,[z[:k],y])[0]==b
print('PASS cold B, corrupt B fallback, newer cold A, 48 incomplete record prefixes')

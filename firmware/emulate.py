"""Execute the actual ARM images. Synthetic DWT time and MMIO, not cycle-accurate."""
from unicorn import Uc, UC_ARCH_ARM, UC_MODE_THUMB, UC_MODE_MCLASS, UC_HOOK_MEM_READ, UC_HOOK_MEM_WRITE
from unicorn.arm_const import UC_ARM_REG_SP
from elftools.elf.elffile import ELFFile
import os,struct,bisect
from pathlib import Path
os.chdir(Path(__file__).parent)
T=0xe0001004
A=0x48000000
U=[0x40013800,0x40004400,0x40004800]
N=16
def execute(role,wave=None,rx=None,lane=0,bus=None):
 with open(role+'.elf','rb') as stream:
  elf=ELFFile(stream)
  syms={s.name:s['st_value'] for s in elf.get_section_by_name('.symtab').iter_symbols()}
  rom=Path(role+'.bin').read_bytes()
  sp,pc=struct.unpack_from('<II',rom)
  assert sp==0x20004000 and pc==elf.header['e_entry']==syms['reset'] and pc&1
  assert rom[:elf.get_section_by_name('.text').data_size]==elf.get_section_by_name('.text').data()
 m=Uc(UC_ARCH_ARM,UC_MODE_THUMB|UC_MODE_MCLASS)
 for base,size in [(0x8000000,0x20000),(0x20000000,0x4000),(0x40000000,0x30000),(A,4096),(0xe0000000,65536)]:m.mem_map(base,size)
 m.mem_write(0x8000000,rom);m.reg_write(UC_ARM_REG_SP,sp)
 bits=[];packets=[];mosi=0;t=0;io=[];index=[0]*3;tx=[];starts=[];events=[];primed=False
 def put(addr,x):m.mem_write(addr,struct.pack('<I',x))
 def read(m,kind,a,size,v,user):
  nonlocal t,primed
  if a==T:
   t+=32
   if wave and not primed:
    primed=True
    if lane==2:m.mem_write(syms['inject_mask'],b'\x03\x00')
   if wave and lane==2 and t>=wave[1+3*40][0]:m.mem_write(syms['inject_mask'],b'\0\0')
   put(a,t)
  elif a==A+16:t+=16;put(a,wave[bisect.bisect_right(wave,(t,2))-1][1])
  elif a==A+1024+16:put(a,7 if len(events)<4 else 5)
  elif a in [u+28 for u in U]:
   if wave:put(a,128)
   else:
    i=U.index(a-28);j=index[i]
    if rx is not None and j<len(rx[i]) and rx[i][j][0]<=t:
     ready,b=rx[i][j];assert t-ready<1390,('overrun',t,ready)
     put(a,32);put(a+8,b);index[i]+=1
    else:put(a,0)
 def write(m,kind,a,size,v,user):
  nonlocal mosi
  if a==A+24:
   if v in (1,65536):io.append((t,int(v==1)))
   if v==1<<20:bits.clear()
   if v in (128,1<<23):mosi=int(v==128)
   if v==32:bits.append(str(mosi))
   if v==16:
    assert len(bits)==112
    packets.append(int("".join(bits),2).to_bytes(14,"big"))
  if a==U[1]+40:
   ready=max(t,tx[-1][0] if tx else 0)+1390
   tx.append((ready,v))
   if len(tx)==6*N:m.emu_stop()
  if a==syms.get('head') and v:
   events.append(tuple(m.mem_read(syms['logbook']+(v-1)*14,14)))
   if v==N:m.emu_stop()
 for base,end in [(T,T),(A,A+1040),(0x40004400,0x40013830)]:
  m.hook_add(UC_HOOK_MEM_READ,read,begin=base,end=end)
 if bus:bus.attach(m,syms,events)
 for a in [A+24,U[1]+40,syms.get('head',0x20003ffc)]:m.hook_add(UC_HOOK_MEM_WRITE,write,begin=a,end=a)
 m.emu_start(pc,0,count=32000000)
 if wave:
  assert len(tx)==6*N,len(tx)
  return tx
 assert len(events)==N,(len(events),t)
 return io,events,packets
if __name__=='__main__':
 wave,blank,closed=execute('voter')
 assert all(not e[9] and not e[11] for e in blank)
 assert len(wave)==1+40*N
 frames=[execute('lane',wave,lane=i) for i in range(3)]
 wave2,log,packets=execute('voter',rx=frames)
 assert wave==wave2
 from binascii import hexlify
 def valid(p):
  z=0
  for byte in p:
   z^=byte
   for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
  return z==0
 expected=[3,3,3,2,2,1,2,1,1,0,1,2,2,2,3,3]
 assert len(packets)==N
 for i,e in enumerate(log):
  p=packets[i]
  assert p[:3]==bytes([214,i,0]) and valid(p)
  assert p[3:]==bytes([e[10],*e[2:5],*e[6:9],e[5],*e[11:]])
  assert e[:2]==(i,0) and e[9] and e[5]==expected[i]
  assert e[4]==(4 if 2<=i<6 else 0)
  assert e[6]==(3 if i<3 else 7)
  assert e[3]==(2 if i==4 else 0)
  assert e[11]==(0 if i in (0,4,5,9,10) else expected[i])
  for bit in range(112):
   fault=bytearray(p);fault[bit//8]^=1<<(bit%8)
   assert not valid(fault)
  print(i,p.hex(),e[11],e[12])
 Path('../checks/telemetry.bin').write_bytes(b''.join(packets))
 print('PASS 16 ARM epochs, SPI pin-level decoding, 1792 corruptions rejected and source change. Cold start and silent lanes inhibited.')
 # Inject a valid but incorrect result on both B and C in the captured data stream.
 # Lane A stays correct. B and C replay the real frame from the same epoch with
 # a new Hamming word and recomputed transport CRC. Level one encodes as 0x1007.
 def checksum(data):
  z=0
  for b in data:
   z^=b
   for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
  return z
 wrong=[list(stream) for stream in frames]
 for j in (1,2):
  for i in (0,1,2):
   forged=bytes([165,i,0,7,16])
   for pos,b in enumerate(forged+bytes([checksum(forged)])):
    k=i*6+pos
    wrong[j][k]=(wrong[j][k][0],b)
 _,veto,wire=execute('voter',rx=wrong)
 for i in (0,1,2):
  assert veto[i][4]==0 and veto[i][5]==1 and veto[i][8]==6 and veto[i][11:13]==(0,4)
  assert valid(wire[i])
 print('PASS ARM correlated wrong pair. Three CRC-valid majorities vetoed, healthy A remains eligible.')

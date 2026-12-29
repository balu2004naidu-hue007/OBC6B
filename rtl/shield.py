"""Synthesizable supplemental RTL. Inputs must already be framed, fresh and synchronized."""
from amaranth import *
from amaranth.back import verilog
from amaranth.sim import Simulator
from pathlib import Path
from itertools import product, combinations
from functools import reduce
from operator import xor
import os
os.chdir(Path(__file__).parent)
class Shield(Elaboratable):
 def __init__(self):
  for key,w in dict(lanes=6,valid=3,permit=1,level=2,quorum=1,alarm=1,addr=5,we=1,wd=8,rd=8,corrected=1,fatal=1,flip=13,voter_fault=6).items():
   setattr(self,key,Signal(w,name=key))
 def elaborate(self,platform):
  m=Module()
  # Dedicated 32 x 13 SECDED store. Zero is a valid initial word.
  ram=Array(Signal(13,name='word'+str(x)) for x in range(32))
  raw=Signal(13);m.d.comb+=raw.eq(ram[self.addr]^self.flip)
  indexes=[3,5,6,7,9,10,11,12]
  def parity(ix):return reduce(xor,ix)
  d={n:self.wd[i] for i,n in enumerate(indexes)}
  for p in [1,2,4,8]:d[p]=parity(d[n] for n in indexes if n&p)
  coded=Cat(*(d[i] for i in range(1,13)))
  syn=Signal(4)
  m.d.comb+=syn.eq(Cat(*(parity(raw[i-1] for i in range(1,13) if i&p) for p in (1,2,4,8))))
  odd=raw.xor()
  fixed=Signal(13)
  m.d.comb+=[self.fatal.eq((syn>12)|((syn!=0)&~odd)),self.corrected.eq(odd&~self.fatal),
             fixed.eq(Cat(*(raw[j-1]^((syn==j)&odd) for j in range(1,13)),raw[12]^((syn==0)&odd))),
             self.rd.eq(Mux(self.fatal,0,Cat(*(fixed[j-1] for j in indexes))))]
  with m.If(self.we):m.d.sync+=ram[self.addr].eq(Cat(coded,coded.xor()))
  with m.Elif(self.corrected):m.d.sync+=ram[self.addr].eq(fixed)
  # Independent pair comparison, per-code count and bit majority with whole-word support.
  a,b,c=[self.lanes.word_select(i,2) for i in range(3)]
  x,y,z=self.valid
  ab=x&y&(a==b);bc=y&z&(b==c);ac=x&z&(a==c)
  q=ab|bc|ac
  v1=Mux(ab|ac,a,Mux(bc,b,0))
  v2=Const(0,2)
  for k in range(1,4):
   cnt=(x&(a==k))+(y&(b==k))+(z&(c==k))
   v2=Mux(cnt>=2,k,v2)
  v3=Mux(q,((a&b)|(a&c)|(b&c)),0)
  votes=[Signal(2,name='vote'+str(j),attrs={'keep':1}) for j in range(3)]
  for i,v in enumerate((v1,v2,v3)):m.d.comb+=votes[i].eq(v^self.voter_fault.word_select(i,2))
  u,v,w=votes
  agree=(u==v)|(v==w)|(u==w)
  result=Mux((u==v)|(u==w),u,v)
  m.d.comb+=[self.quorum.eq(q),self.alarm.eq(~q|(u!=v)|(v!=w)|self.fatal),self.level.eq(Mux(self.permit&q&agree&~self.fatal,result,0))]
  return m
dut=Shield()
sim=Simulator(dut);sim.add_clock(1e-6)
async def check(ctx):
 for addr in range(32):
  ctx.set(dut.addr,addr);ctx.set(dut.wd,(addr*71)%256);ctx.set(dut.we,1);await ctx.tick()
 ctx.set(dut.we,0)
 for addr in range(32):
  ctx.set(dut.addr,addr);assert ctx.get(dut.rd)==addr*71%256
 for data in range(256):
  ctx.set(dut.addr,data%32);ctx.set(dut.flip,0);ctx.set(dut.wd,data);ctx.set(dut.we,1);await ctx.tick();ctx.set(dut.we,0)
  for i in range(13):
   ctx.set(dut.flip,1<<i);assert ctx.get(dut.rd)==data and ctx.get(dut.corrected) and not ctx.get(dut.fatal)
   await ctx.tick()
  for i,j in combinations(range(13),2):
   ctx.set(dut.flip,(1<<i)|(1<<j));assert ctx.get(dut.fatal) and not ctx.get(dut.rd) and not ctx.get(dut.level)
 print('PASS 32 addresses, 3328 single and 19968 double errors')
 ctx.set(dut.flip,0);n=0
 for packed,mask in product(range(64),range(8)):
  ctx.set(dut.valid,mask);ctx.set(dut.lanes,packed)
  vals=[(packed>>(2*i))&3 for i in range(3) if mask>>i&1]
  expected=next((v for v in vals if vals.count(v)>=2),None)
  for permit in [0,1]:
   ctx.set(dut.permit,permit)
   for fault in [0]+[k<<(2*i) for k in [1,2,3] for i in range(3)]:
    ctx.set(dut.voter_fault,fault)
    assert ctx.get(dut.level)==((expected or 0) if permit else 0)
    assert ctx.get(dut.quorum)==(expected is not None)
    assert ctx.get(dut.alarm)==(expected is None or fault!=0)
    n+=1
 print('PASS',n,'lane, enable and single voter corruption cases')
 ctx.set(dut.voter_fault,0);ctx.set(dut.lanes,63);ctx.set(dut.valid,7);ctx.set(dut.permit,1);ctx.set(dut.flip,3)
 assert ctx.get(dut.level)==0 and ctx.get(dut.fatal)
 print('PASS double error inhibits valid command')
sim.add_testbench(check);sim.run()
Path('shield.v').write_text(verilog.convert(dut,name='obc_shield',ports=[s for s in vars(dut).values() if isinstance(s,Signal)]))
print('PASS Verilog export via Yosys')

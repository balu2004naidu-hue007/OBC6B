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
  for key,w in dict(lanes=6,valid=3,permit=1,level=2,quorum=1,alarm=1,addr=8,we=1,wd=8,rd=8,corrected=1,fatal=1,flip=13,voter_fault=6).items():
   setattr(self,key,Signal(w,name=key))
 def elaborate(self,platform):
  m=Module()
  # Read ahead one clock. The counter increments every clock.
  ram=Memory(width=13,depth=256,init=[])
  m.submodules.rp=rp=ram.read_port(transparent=False)
  m.submodules.wp=wp=ram.write_port()
  raw=Signal(13);m.d.comb+=[rp.addr.eq(self.addr+1),raw.eq(rp.data^self.flip),wp.addr.eq(self.addr)]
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
  m.d.comb+=[wp.en.eq(self.we|self.corrected),wp.data.eq(Mux(self.we,Cat(coded,coded.xor()),fixed))]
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

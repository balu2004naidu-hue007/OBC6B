from core import *
from amaranth.back import rtlil
class Proof(Elaboratable):
 def __init__(self):
  self.d=Shield();self.bad=Signal()
 def elaborate(self,platform):
  m=Module();x=self.d;m.submodules.x=x
  # A reference counts equal whole symbols among valid lanes.
  ref=Signal(2);q=Signal()
  for k in range(4):
   n=sum(x.valid[i]&(x.lanes.word_select(i,2)==k) for i in range(3))
   with m.If(n>=2):m.d.comb+=[q.eq(1),ref.eq(k)]
  nbad=sum(x.voter_fault.word_select(i,2)!=0 for i in range(3))
  m.d.comb+=self.bad.eq((x.quorum!=q)|((nbad<=1)&(x.level!=Mux(q&x.permit&~x.fatal,ref,0)))|((~x.permit|~q|x.fatal)&(x.level!=0)))
  return m
p=Proof();x=p.d
Path('proof.il').write_text(rtlil.convert(p,name='miter',ports=[p.bad,x.lanes,x.valid,x.permit,x.voter_fault,x.flip]))

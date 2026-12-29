from core import *
from amaranth.back import rtlil
class Top(Elaboratable):
 def __init__(self,ms=12000):
  self.ms=ms
  for k,w in dict(clk=1,ready=1,settle=1,cs=1,sck=1,mosi=1,hold=6,done=1,alarm=1,live=1,level=2).items():
   setattr(self,k,Signal(w,name=k))
  self.core=Shield()
 def elaborate(self,platform):
  m=Module();c=self.core;m.submodules.voter=c
  m.domains.sync=ClockDomain("sync",reset_less=True)
  if self.ms==12000:m.d.comb+=ClockSignal().eq(self.clk)
  def sync(x,initial=0):
   t=Signal(3,init=initial);m.d.sync+=t.eq(Cat(x,t[:2]));return t
  r=sync(self.ready);g=sync(self.settle);s=sync(self.sck);a=sync(self.cs,7);d=sync(self.mosi)
  step=Signal(range(8));timer=Signal(range(110*self.ms))
  with m.If(~r[2]):m.d.sync+=[step.eq(0),timer.eq(0)]
  with m.Elif(step<7):
   with m.If(~g[2]):m.d.sync+=timer.eq(0)
   with m.Elif(timer==110*self.ms-1):m.d.sync+=[step.eq(step+1),timer.eq(0)]
   with m.Else():m.d.sync+=timer.eq(timer+1)
  m.d.comb+=[self.hold.eq(Array([63,47,15,14,12,8,0,0])[step]),self.done.eq((step==7)&r[2]&g[2])]
  bits=Signal(112);count=Signal(8);crc=Signal(8)
  with m.If(a[1]):m.d.sync+=[count.eq(0),crc.eq(0)]
  with m.Elif(s[1]&~s[2]):
   m.d.sync+=[bits.eq(Cat(d[1],bits[:111])),crc.eq((crc<<1)^Mux(crc[7]^d[1],7,0))]
   with m.If(count<113):m.d.sync+=count.eq(count+1)
  b=[bits.word_select(13-i,8) for i in range(14)]
  epoch=Cat(b[1],b[2]);last=Signal(16);seen=Signal();age=Signal(range(250*self.ms+1))
  end=a[1]&~a[2];frame=(count==112)&(crc==0)&(b[0]==215)
  fatal=Signal();scan=Signal(5);out=Signal(2);good=Signal()
  m.d.sync+=scan.eq(scan+1)
  with m.If(c.fatal):m.d.sync+=fatal.eq(1)
  m.d.comb+=[c.addr.eq(scan),c.we.eq(end&frame&self.done&~c.fatal),c.wd.eq(b[11]),c.valid.eq(b[7]&~b[9]),c.lanes.eq(b[8]),c.permit.eq((b[5]==0)&(b[12]==0))]
  soc=b[3][:7];night=b[3][7]
  expected=Mux((soc>100)|(soc<20),0,Mux(night,Mux(soc>=75,2,1),Mux(soc>=70,3,Mux(soc>=40,2,1))))
  with m.If(~self.done|(age>=250*self.ms)):
   m.d.sync+=[out.eq(0),good.eq(0),seen.eq(0),age.eq(0)]
  with m.Elif(end):
   m.d.sync+=[seen.eq(frame),last.eq(epoch),age.eq(0),good.eq(0),out.eq(0)]
   with m.If(frame&seen&(epoch==(last+1)[:16])&c.quorum&(c.level==b[11])&(b[10]==expected)&(c.level==expected)&(expected!=0)):
    m.d.sync+=[out.eq(c.level),good.eq(1)]
  with m.Else():m.d.sync+=age.eq(age+1)
  m.d.comb+=[self.live.eq(good&self.done&~fatal&~c.fatal),self.alarm.eq(~self.live),self.level.eq(Mux(self.live,out,0))]
  return m
if __name__=='__main__':
 t=Top();Path('top.il').write_text(rtlil.convert(t,name='top',ports=[v for v in vars(t).values() if isinstance(v,Signal)]))

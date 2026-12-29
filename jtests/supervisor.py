from core import *
from amaranth.back import rtlil
class Top(Elaboratable):
 def __init__(self,ms=12000):
  self.ms=ms
  for k,w in dict(req=1,rx=3,en=3,fan=3,clk=1,ready=1,settle=1,cs=1,sck=1,mosi=1,hold=6,done=1,alarm=1,live=1,level=2).items():
   setattr(self,k,Signal(w,name=k))
  self.core=Shield()
 def elaborate(self,platform):
  m=Module();c=self.core;m.submodules.voter=c
  m.domains.sync=ClockDomain("sync",reset_less=True)
  if self.ms==12000:m.d.comb+=ClockSignal().eq(self.clk)
  def sync(x,initial=0):
   t=Signal(3,init=initial);m.d.sync+=t.eq(Cat(x,t[:2]));return t
  r=sync(self.ready);g=sync(self.settle);s=sync(self.sck);a=sync(self.cs,7);d=sync(self.mosi)
  # EPS meter frame E1, milliwatts MSB, LSB, CRC8. A trip requires reload.
  p=Signal(32);cnt=Signal(6);crc=Signal(8);trip=Signal();lease=Signal(range(200*self.ms+1))
  with m.If(a[1]):m.d.sync+=[cnt.eq(0),crc.eq(0)]
  with m.Elif(s[1]&~s[2]):
   m.d.sync+=[p.eq(Cat(d[1],p[:31])),crc.eq((crc<<1)^Mux(crc[7]^d[1],7,0))]
   with m.If(cnt<33):m.d.sync+=cnt.eq(cnt+1)
  with m.If(a[1]&~a[2]):
   with m.If((cnt!=32)|(crc!=0)|(p[24:]!=225)):m.d.sync+=lease.eq(0)
   with m.Elif(p[8:24]>=4800):m.d.sync+=trip.eq(1)
   with m.Else():m.d.sync+=lease.eq(200*self.ms)
  with m.Elif(lease!=0):m.d.sync+=lease.eq(lease-1)
  permit=Signal();m.d.comb+=permit.eq(r[2]&(lease!=0)&~trip)
  step=Signal(range(8));timer=Signal(range(110*self.ms))
  with m.If(~permit):m.d.sync+=[step.eq(0),timer.eq(0)]
  with m.Elif(step<7):
   with m.If(~g[2]):m.d.sync+=timer.eq(0)
   with m.Elif(timer==110*self.ms-1):m.d.sync+=[step.eq(step+1),timer.eq(0)]
   with m.Else():m.d.sync+=timer.eq(timer+1)
  m.d.comb+=[self.hold.eq(Mux(permit,Array([63,47,15,14,12,8,0,0])[step],63)),self.done.eq((step==7)&permit&g[2])]
  def uart(pin,period,n):
   line=sync(pin,7)[2];idx=Signal(4);wait=Signal(range(period*2));data=Signal(8)
   word=Signal(n*8);count=Signal(range(n+2));gap=Signal(range(period*6+1));z=Signal(8)
   pulse=Signal();m.d.sync+=pulse.eq(0)
   with m.If(idx==0):
    with m.If(~line):m.d.sync+=[idx.eq(1),wait.eq(period//2-1),gap.eq(0)]
    with m.Elif(gap==period*6):m.d.sync+=[count.eq(0),z.eq(0)]
    with m.Else():m.d.sync+=gap.eq(gap+1)
   with m.Elif(wait):m.d.sync+=wait.eq(wait-1)
   with m.Else():
    m.d.sync+=[idx.eq(idx+1),wait.eq(period-1)]
    with m.If(idx==1):
     with m.If(line):m.d.sync+=idx.eq(0)
    with m.Elif(idx<10):m.d.sync+=data.eq(Cat(data[1:],line))
    with m.Else():
     m.d.sync+=idx.eq(0)
     with m.If(~line):m.d.sync+=count.eq(n+1)
     with m.Elif(count<n):
      nxt=z^data
      for k in range(8):
       temp=Signal(8);m.d.comb+=temp.eq((nxt<<1)^Mux(nxt[7],7,0));nxt=temp
      m.d.sync+=[z.eq(nxt),count.eq(count+1),word.eq(Cat(word[8:],data)),pulse.eq((count==n-1)&(nxt==0))]
   return word,pulse
  request,new=uart(self.req,self.ms//5,4)
  pending=Signal();epoch=Signal(16);sample=Signal(8);fresh=Signal();seen=Signal();due=Signal(range(4*self.ms+1))
  age=Signal(range(150*self.ms+1));evaluate=(due==1)&pending
  code=Signal(2);active=Signal();lastok=Signal();fatal=Signal();scan=Signal(8)
  m.d.sync+=scan.eq(scan+1)
  with m.If(c.fatal):m.d.sync+=fatal.eq(1)
  soc=sample[:7];night=sample[7]
  expected=Mux((soc>100)|(soc<20),0,Mux(soc<20,0,Mux(night,Mux(soc>=75,2,1),Mux(soc>=70,3,Mux(soc>=40,2,1)))))
  with m.If(~self.done|(age>=150*self.ms)):
   m.d.sync+=[seen.eq(0),active.eq(0),pending.eq(0),lastok.eq(0),age.eq(0)]
  with m.Elif(new):
   m.d.sync+=[fresh.eq(seen&(request[:16]==(epoch+1)[:16])),seen.eq(1),epoch.eq(request[:16]),sample.eq(request[16:24]),pending.eq(1),due.eq(4*self.ms),age.eq(0),active.eq(0)]
  with m.Else():
   m.d.sync+=age.eq(age+1)
   with m.If(due):m.d.sync+=due.eq(due-1)
   with m.If(evaluate):
    ok=c.quorum&(c.level==expected)&(expected!=0)
    m.d.sync+=[active.eq(ok&lastok&fresh),code.eq(c.level),lastok.eq(ok),pending.eq(0)]
  for i in range(3):
   frame,strobe=uart(self.rx[i],104 if self.ms==12000 else 8,6)
   val=Signal(2);valid=Signal();strikes=Signal(2);cool=Signal(range(20*self.ms+1));probation=Signal(3);got=Signal()
   m.d.comb+=[self.en[i].eq(self.done&(cool==0)),self.fan[i].eq(self.en[i]&self.req)]
   with m.If(new|~self.done):m.d.sync+=[valid.eq(0),got.eq(0)]
   with m.Elif(strobe&pending):
    m.d.sync+=[got.eq(1),valid.eq(0)]
    with m.If(~got&(frame[:8]==165)&(frame[8:24]==epoch)&self.en[i]):
     for j,w in enumerate([0,0x1007,0x1019,0x1e]):
      with m.If(frame[24:40]==w):m.d.sync+=[val.eq(j),valid.eq(1)]
   with m.If(cool):m.d.sync+=cool.eq(cool-1)
   with m.Elif(evaluate&fresh):
    with m.If(valid&(val==expected)):
     m.d.sync+=strikes.eq(0)
     with m.If(probation):m.d.sync+=probation.eq(probation-1)
    with m.Elif(strikes==2):m.d.sync+=[cool.eq(20*self.ms),probation.eq(4),strikes.eq(0)]
    with m.Else():m.d.sync+=strikes.eq(strikes+1)
   m.d.comb+=[c.lanes.word_select(i,2).eq(val),c.valid[i].eq(valid&(probation==0)&self.en[i])]
  m.d.comb+=[c.addr.eq(scan),c.we.eq(evaluate&~c.fatal),c.wd.eq(Cat(c.level,c.valid,c.quorum)),c.permit.eq(self.done),self.live.eq(active&self.done&~fatal&~c.fatal),self.alarm.eq(~self.live),self.level.eq(Mux(self.live,code,0))]
  return m
if __name__=='__main__':
 t=Top();Path('top.il').write_text(rtlil.convert(t,name='top',ports=[v for v in vars(t).values() if isinstance(v,Signal)]))

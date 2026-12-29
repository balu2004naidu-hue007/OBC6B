from supervisor import *
def packet(*v):
 z=0
 for b in v:
  z^=b
  for i in range(8):z=((z<<1)^(7 if z&128 else 0))&255
 return bytes([*v,z])
def frame(e,v):
 w=[0,4103,4121,30][v];return packet(165,e%256,e>>8,w%256,w>>8)
t=Top(200);sim=Simulator(t);sim.add_clock(1e-6)
async def check(ctx):
 async def wait(n):await ctx.tick().repeat(n)
 async def meter(mw=4200,bad=False):
  ctx.set(t.cs,0);await wait(6)
  for x in packet(225,mw>>8,mw%256):
   for k in range(7,-1,-1):
    ctx.set(t.mosi,(x>>k&1)^bad);await wait(3);ctx.set(t.sck,1);await wait(3);ctx.set(t.sck,0);await wait(3)
  ctx.set(t.cs,1);await wait(6)
 async def serial(pin,rows,period):
  for group in zip(*rows):
   for bit in [-1,*range(8),8]:
    value=sum((int(bit==8) if bit<0 or bit==8 else x>>bit&1)<<j for j,x in enumerate(group))
    ctx.set(pin,value);await wait(period)
   if pin is t.req:await wait(2*period)
 async def epoch(e,vals,expected):
  await meter()
  await serial(t.req,[packet(e%256,e>>8,85)],40)
  await wait(40);await serial(t.rx,[frame(e,v) for v in vals],8)
  await wait(300)
  got=ctx.get(t.level)
  print(e,vals,got,ctx.get(t.en),ctx.get(t.core.valid))
  assert got==expected,(e,got,expected)
 ctx.set(t.req,1);ctx.set(t.rx,7);ctx.set(t.cs,1);ctx.set(t.ready,1);ctx.set(t.settle,1)
 await wait(30);assert ctx.get(t.hold)==63
 for i in range(7):await meter();await wait(22000)
 assert ctx.get(t.done)
 await epoch(0,[3]*3,0);await epoch(1,[3]*3,3)
 for e in range(2,5):await epoch(e,[3,3,1],3)
 assert ctx.get(t.en)==3
 await wait(21*t.ms);assert ctx.get(t.en)==7
 for e in range(5,10):await epoch(e,[3]*3,3)
 assert ctx.get(t.core.valid)==7
 await epoch(10,[0,0,3],0)
 await epoch(10,[3]*3,0)
 await wait(151*t.ms);assert ctx.get(t.live)==0
 await meter(bad=True);assert ctx.get(t.hold)==63
 await meter(4800);await meter(4000);await wait(111*t.ms);assert ctx.get(t.hold)==63
 print('PASS startup, UART decisions, isolation and recovery, vote veto, repeat, timeout, invalid telemetry and latched power trip')
sim.add_testbench(check);sim.run()

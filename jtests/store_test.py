from core import *
c=Shield()
s=Simulator(c);s.add_clock(1e-6)
async def bench(ctx):
 ctx.set(c.we,1)
 for i in range(256):
  ctx.set(c.addr,i);ctx.set(c.wd,i^172);await ctx.tick()
 ctx.set(c.we,0)
 for i in range(256):
  ctx.set(c.addr,i);expected=i^172
  assert ctx.get(c.rd)==expected and not ctx.get(c.fatal)
  for bit in range(13):
   ctx.set(c.flip,1<<bit)
   assert ctx.get(c.corrected) and ctx.get(c.rd)==expected
   for bit2 in range(bit):
    ctx.set(c.flip,(1<<bit)|(1<<bit2))
    assert ctx.get(c.fatal) and not ctx.get(c.rd)
  ctx.set(c.flip,0);await ctx.tick()
 print('PASS 256 scan addresses, 3328 one-bit read corrections, 19968 two-bit read rejections')
s.add_testbench(bench);s.run()

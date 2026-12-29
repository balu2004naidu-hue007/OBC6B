from supervisor import *
t=Top(6)
sim=Simulator(t);sim.add_clock(1/12e6)
async def test(ctx):
 ctx.set(t.cs,1);ctx.set(t.ready,1)
 async def ticks(n):await ctx.tick().repeat(n)
 await ticks(800);assert ctx.get(t.hold)==63
 ctx.set(t.settle,1)
 for val in [47,15,14,12,8,0,0]:
  await ticks(664);assert ctx.get(t.hold)==val
 assert ctx.get(t.done)
 print('PASS settle stalls and six staged releases plus final wait')
 async def send(p):
  ctx.set(t.cs,0);await ticks(5)
  for byte in p:
   for bit in range(7,-1,-1):
    ctx.set(t.mosi,byte>>bit&1);await ticks(3);ctx.set(t.sck,1);await ticks(3);ctx.set(t.sck,0);await ticks(3)
  ctx.set(t.cs,1);await ticks(5)
  return ctx.get(t.level)
 stream=Path('arm.bin').read_bytes();packets=[stream[j:j+14] for j in range(0,len(stream),14)]
 assert len(packets)==16 and any(p[11] for p in packets)
 for p in packets:
  got=await send(p);assert got==p[11],(p.hex(),got)
 print('PASS 16 ARM-to-FPGA frame decisions',list(p[11] for p in packets))
 assert not await send(p)
 assert not await send(p[:-1])
 assert not await send(p[:-1]+bytes([p[-1]^1]))
 assert not await send(packets[0])
 assert await send(packets[1])
 await ticks(1510);assert not ctx.get(t.live)
 print('PASS repeat, truncated, CRC, timeout')
 def damaged(i,lanes):
  p=bytearray(packets[i]);p[8]=lanes;p[7]=7;p[9]=0
  z=0
  for byte in p[:-1]:
   z^=byte
   for _ in range(8):z=((z<<1)^(7 if z&128 else 0))&255
  p[13]=z
  return p
 await send(packets[0]);assert await send(damaged(1,60))==3
 assert not await send(damaged(2,48))
 ctx.set(t.core.flip,3);await ticks(4);ctx.set(t.core.flip,0)
 assert not await send(packets[0]);assert not await send(packets[1])
 ctx.set(t.ready,0);await ticks(6);assert ctx.get(t.hold)==63
 print('PASS single lane masked, bad majority vetoed, ECC fatal latched, EPS loss')
sim.add_testbench(test);sim.run()

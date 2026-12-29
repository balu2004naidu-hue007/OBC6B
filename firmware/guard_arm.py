"""Inject on first read after reset, without changing the firmware binary."""
import emulate,struct
from emulate import execute,UC_HOOK_MEM_READ
class Fault:
 def __init__(self,mask):self.mask=mask;self.done=False
 def attach(self,m,s,events):
  addr=s['protected_ram']+14
  def inject(m,kind,a,size,v,user):
   if not self.done and len(events)==1:
    assert int.from_bytes(m.mem_read(addr,2),'little')!=0
    m.mem_write(addr,struct.pack('<H',int.from_bytes(m.mem_read(addr,2),'little')^self.mask))
    self.done=True
  m.hook_add(UC_HOOK_MEM_READ,inject,begin=addr,end=addr)
  self.m=m;self.s=s
 def value(self,k):return int.from_bytes(self.m.mem_read(self.s[k],4),'little')
emulate.N=4
wave,_,_=execute('voter')
frames=[execute('lane',wave,lane=k) for k in range(3)]
for mask in (1,3):
 f=Fault(mask)
 _,ev,sp=execute('voter',rx=frames,bus=f)
 assert f.done
 if mask==1:assert f.value('scrubbed')==1 and ev[1][11]==3 and not f.value('guard_fault')
 else:assert f.value('guard_fault')==1 and all((p[11],p[12])==(0,7) for p in sp[1:])
 print('PASS injected mask',mask,'scrub count',f.value('scrubbed'),'latched fault',f.value('guard_fault'),'levels',[p[11] for p in sp])

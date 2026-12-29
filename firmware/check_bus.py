from bench import response,decode
from pathlib import Path
import json
rows=json.loads((Path(__file__).resolve().parents[1]/'checks/bus.json').read_text())
n=0
for step,_,eps,can,sample,out,reason,data in rows:
 if not data:
  assert can in [2,3]
  continue
 packet=bytes.fromhex(data)
 rec=decode(packet)
 assert [rec[k] for k in ('epoch','eps_status','sample','output','reason')]==[step,eps,sample,out,reason]
 for j in range(64):
  mutated=bytearray(packet);mutated[j//8]^=1<<(j%8)
  try:decode(mutated)
  except ValueError:n+=1
  else:raise AssertionError('Single-bit error escaped')
assert n==896
for i in range(65536):
 assert int.from_bytes(response(i,81,False)[:2],'little')==i
print('PASS 14 CAN requests decoded and 896 single-bit changes rejected. All 65536 EPS counter encodings round-trip.')

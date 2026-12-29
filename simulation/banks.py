"""Paired supply transfer on the Rev C bank counts extracted from KiCad."""
from transfer import command,Path,tempfile,csv,os
import xml.etree.ElementTree as ET
import json
root=ET.parse('../checks/net.xml')
nodes={(e.get('ref'),int(e.get('pin'))):n.get('name').lstrip('/') for n in root.findall('.//nets/net') for e in n.findall('node')}
refs=[a.get('ref') for a in root.findall('.//components/comp') if a.findtext('value')=='47u/10V']
rows=[];plots={}
with tempfile.TemporaryDirectory() as t:
 for name,v,a,count in [('5V',5,.12,3),('3V3',3.3,.32,7),('1V8',1.8,.08,3)]:
  bank=[r for r in refs if nodes[r,1]==name and nodes[r,2]=='GND']
  assert len(bank)==count
  for source in [1,.99,.98,.96]:
   for ratio in [.50,.65,.8]:
    cap=count*47*ratio
    for delay in [1,5,10,20]:
     deck=f"""Rev C {name} effective bank. A and B at equal initial voltage.
Va a 0 {v*source}
Vb b 0 {v*source}
V1 x 0 PWL(0 1 10u 1 10.01u 0)
V2 y 0 PWL(0 0 {10+delay}u 0 {10.01+delay}u 1)
Sa a out x 0 mux
Sb b out y 0 mux
.model mux SW(Ron=.1 Roff=1G Vt=.5 Vh=.01)
Resr out c .02
Cbank c 0 {cap}u
Iload out 0 {a}
.tran 0.05u 150u
.end
"""
     Path('bank.cir').write_text(deck)
     command('source bank.cir');command('run')
     file=t+'/out'
     command('wrdata '+file+' v(out)')
     data=[tuple(map(float,r.split())) for r in Path(file).read_text().splitlines()]
     os.remove(file);command('destroy all');command('remcirc')
     low=min(y for x,y in data)
     assert len(data)>2900 and abs(low-(v*source-a*(.12+delay/cap)))<.002
     rows.append([name,count,source,ratio,round(cap,3),delay,round(low,6),round(1000*(low-.95*v),2),int(low>=.95*v)])
     if source==.98 and ratio==.5:
      plots[f'{v}_bank_{delay}']=[[round(x*1e6,3),round(y,5)] for j,(x,y) in enumerate(data) if x<=.00005 and (j%6==0 or y==low)]
with open('banks.csv','w') as f:
 w=csv.writer(f);w.writerow(['rail','parts','source_fraction','retained_fraction','Ceff_uF','gap_us','min_V','margin_mV','within_screen']);w.writerows(rows)
for label,group in [('98–100% input',[r for r in rows if r[2]>=.98]),('96% stress',[r for r in rows if r[2]==.96])]:
 print(label,sum(r[-1] for r in group),'of',len(group),'within 95% screen. Lowest margin',min(r[-2] for r in group),'mV')
Path('banks.json').write_text(json.dumps(plots,separators=(',',':')))
assert all(r[-1] for r in rows if r[2]>=.98)

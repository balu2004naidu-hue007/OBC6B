"""Electrical contract between the two KiCad sheets, plus deterministic and seeded tests."""
from transfer import command,Path,tempfile,csv,os
import json,random,itertools,xml.etree.ElementTree as ET
def netlist(path):
 r=ET.parse(path)
 return ({(e.get('ref'),int(e.get('pin'))):n.get('name').lstrip('/') for n in r.findall('.//nets/net') for e in n.findall('node')},
 {x.get('ref'):x.findtext('value') for x in r.findall('.//components/comp')})
pins,values=netlist('../power/pack.xml')
main,mv=netlist('../checks/net.xml')
profiles=json.load(open('profiles.json'))
pack_R={x["Net"]:float(x["trace_sum_ohm_20C"]) for x in csv.DictReader(open("../power/routes.csv"))}
rows=[];spec={};rng=random.Random(6007)
def terminal(top,ref,tol,offset):
 return ref*(1+top*(1+tol)/(10000*(1-tol)))+offset*(.010+top*(1+tol)*115e-9)
for j,(name,(v,i,n,r)) in enumerate(profiles.items()):
 r+=1.26*max(pack_R[name+k] for k in "AB")
 for k in range(2):
  idx=2*j+k;port='J'+str(3+idx);chip='U'+str(idx+1);branch='AB'[k];out=name+branch
  assert mv[port]=='PACK '+out
  for z in [2,3,4]:assert pins[port,z]==main[port,z]
  assert pins[port,1].startswith('unconnected') and main[port,1].startswith('unconnected')
  assert [pins[chip,p] for p in [2,3,4,8,9,10,11]]==['EN'+out,'IN'+branch]+[out,'CC'+out,'FB'+out,'GND','RT'+out]
  assert pins['J'+str(idx+10),1]=='EN'+out and pins['J'+str(idx+10),2]=='GND'
  en='R'+str(idx*20+19)
  assert values[en]=='100k' and pins[en,1]=='IN'+branch and pins[en,2]=='EN'+out
  reservoir='C'+str(150+k)
  assert pins[reservoir,1]=='IN'+branch and pins[reservoir,2]=='GND' and values[reservoir]=='15mF/25V polarized'
  assert values[chip]=='TPSM365R6FRDNR'
  for p in [1,5,6,7]:assert pins[chip,p].startswith('unconnected')
  for q,(a,b) in enumerate([(out,'FB'+out),('FB'+out,'GND'),('RT'+out,'GND')]):
   ref='R'+str(idx*20+4+q)
   assert (pins[ref,1],pins[ref,2])==(a,b)
  top=int(values['R'+str(idx*20+4)].split()[0])
  assert int(values['R'+str(idx*20+5)].split()[0])==10000
  assert int(values['R'+str(idx*20+6)].split()[0])==[15800,19800,26700][j]
  cnt=sum(values[c]=='22u/25V' and pins[c,1]==out and pins[c,2]=='GND' for c in values if c.startswith('C'))
  assert cnt*22*.5>=[25,40,120][j]
  if k:assert top==prev
  prev=top
 low=terminal(top,.985,-.001,-1);high=terminal(top,1.010,.001,1)
 assert high<=1.05*v
 spec[name]=[v,i,n,r,low,high,top]
print('PASS 6 harness maps, six module pin maps, dividers, frequency settings and effective output banks')
with tempfile.TemporaryDirectory() as t:
 for name,(v,i,n,r,lo,hi,top) in spec.items():
  for sa,sb,ret,gap in itertools.product([lo,hi],[lo,hi],[.5,.65,.8],[1,5,10,20]):
   cap=47*n*ret
   deck=f"""G selected A removed, B engaged. Extreme ordered pairs include forced transfers.
VA a 0 {sa}
VB b 0 {sb}
V1 x 0 PWL(0 1 10u 1 10.01u 0)
V2 y 0 PWL(0 0 {10+gap}u 0 {10.01+gap}u 1)
Sa a bank x 0 mux
Sb b bank y 0 mux
.model mux SW(Ron=.18 Roff=1G Vt=.5 Vh=.01)
Resr bank c .03
Cbank c 0 {cap}u
Rroute bank load {r}
Iload load 0 {i}
.tran .1u 450u
.end
"""
   Path('regulator.cir').write_text(deck)
   command('source regulator.cir');command('run');command('wrdata '+t+'/z v(load)')
   a=[float(s.split()[1]) for s in Path(t+'/z').read_text().splitlines()]
   os.remove(t+'/z');command('destroy all');command('remcirc')
   assert len(a)>4400
   floor=min(sa-i*(.21+r+gap/cap),sb-i*(.18+r))
   assert abs(min(a)-floor)<.002
   rows.append([name,sa,sb,ret,gap,min(a),max(a),1000*(min(a)-v*.95),1000*(1.05*v-max(a))])
with open('regulator.csv','w') as f:
 w=csv.writer(f);w.writerow('rail from_V to_V retention gap_us min_V max_V lower_margin_mV upper_margin_mV'.split());w.writerows(rows)
for key in spec:
 a=[row for row in rows if row[0]==key]
 print(key,'trials',len(a),'min low/high margin mV',round(min(x[-2] for x in a),2),round(min(x[-1] for x in a),2))
assert all(min(x[-2:])>=0 for x in rows)
print('PASS',len(rows),'ngspice ordered transfers with specified static source bounds')
u=rng.uniform;worst=0
with open('sensitivity.csv','w') as f:
 w=csv.writer(f);w.writerow('rail trials below_or_above worst_margin_mV'.split())
 for name,(v,i,n,r,lo,hi,top) in spec.items():
  margins=[]
  for j in range(10000):
   low=terminal(top,u(.985,1.01),u(-.001,.001),u(-1,1))
   drop=u(.2,1)*i*(u(.07,.14)+r+u(.01,.04)+u(.01,.03)+u(1,20)/(47*n*u(.5,.8)))
   margins.append(1000*min(low-drop-.95*v,1.05*v-low))
  w.writerow([name,len(margins),sum(m<0 for m in margins),min(margins)])
  assert min(margins)>0
print('PASS 30000 seeded static tolerance and interruption samples, seed 6007')
with open('budget_G.csv','w') as f:
 w=csv.writer(f);w.writerow('input_V efficiency loss_case input_W'.split())
 for vin,eff,absent in itertools.product([6,7.5,9,10.5,12],[.55,.65,.75,.85],['none','A','B','5VA','5VB','3V3A','3V3B','1V8A','1V8B']):
  watts=sum((hi+i*(r+.18))*i for v,i,n,r,lo,hi,top in spec.values())/eff+.15+6*.005*vin
  w.writerow([vin,eff,absent,watts]);worst=max(worst,watts)
assert worst<5
print('PASS 180 steady-state budget rows. Largest assumed input W',round(worst,4))
Path('regulated.json').write_text(json.dumps(spec))

"""Source acceptance study. Explicit series impedances and fixed current loads."""
from transfer import command,Path,tempfile,csv,os
import itertools,json
r={x['Net']:float(x['trace_sum_ohm_20C']) for x in csv.DictReader(open('../checks/routes.csv'))}
rows=[];profiles={}
with tempfile.TemporaryDirectory() as t:
 for net,v,i,n in [('5V',5,.12,3),('3V3',3.3,.32,7),('1V8',1.8,.08,3)]:
  feed=max(r[net+'A'],r[net+'B'])*1.26
  path=r[net]*1.26+.02
  profiles[net]=[v,i,n,feed+path]
  for src,ret,gap in itertools.product([.96,.98,1,1.02,1.04],[.5,.65,.8],[1,5,10,20]):
   cap=n*47*ret
   deck=f"""Rev D transfer sensitivity {net}
VA a 0 {src*v}
VB b 0 {src*v}
V1 x 0 PWL(0 1 10u 1 10.01u 0)
V2 y 0 PWL(0 0 {10+gap}u 0 {10.01+gap}u 1)
Sa a bank x 0 mux
Sb b bank y 0 mux
.model mux SW(Ron={.14+feed} Roff=1G Vt=.5 Vh=.01)
Resr bank c .03
Cbank c 0 {cap}u
Rroute bank load {path}
Iload load 0 {i}
.tran 0.05u 100u
.end
"""
   Path('envelope.cir').write_text(deck)
   command('source envelope.cir');command('run');command('wrdata '+t+'/out v(load)')
   low=min(float(x.split()[1]) for x in Path(t+'/out').read_text().splitlines())
   os.remove(t+'/out');command('destroy all');command('remcirc')
   assert abs(low-(src*v-i*(feed+path+.17+gap/cap)))<.002
   rows.append([net,src,ret,gap,round(low,6),round((low-v*.95)*1000,3),int(low>=.95*v and src<=1.04)])
with open('envelope.csv','w') as f:
 w=csv.writer(f);w.writerow('rail fraction retention gap_us min_V margin_mV pass'.split());w.writerows(rows)
for floor in [.96,.98,1]:
 z=[x for x in rows if x[1]==floor]
 print(floor,sum(x[-1] for x in z),'of',len(z),'minimum margin',min(x[-2] for x in z),'mV')
z=[x for x in rows if x[1]>=1]
assert all(x[-1] for x in z)
print('PASS proposed 100 to 104% terminal envelope',len(z),'cases. Model only.')
Path('profiles.json').write_text(json.dumps(profiles))
with open('thermal.csv','w') as f:
 w=csv.writer(f);w.writerow(['rail','current_A','mux_W','trace_proxy_W','ambient_C','theta_K_W','mux_proxy_C'])
 for net,(v,i,n,path) in profiles.items():
  for a,theta in itertools.product([25,50,70],[60,100,150]):
   w.writerow([net,i,round(.14*i*i,6),round(path*i*i,6),a,theta,round(a+theta*.14*i*i,3)])

"""Behavioral break-before-make sensitivity study. Requires libngspice.so.0."""
import ctypes as c,os,csv,tempfile,json
from pathlib import Path
os.chdir(Path(__file__).parent)
lib=c.CDLL('libngspice.so.0')
@c.CFUNCTYPE(c.c_int,c.c_char_p,c.c_int,c.c_void_p)
def log(s,i,p):
 if b'Error' in s or b'Warning' in s:print(s.decode())
 return 0
assert lib.ngSpice_Init(log,None,None,None,None,None,None)==0
def command(s):
 if lib.ngSpice_Command(s.encode()):raise RuntimeError(s)
import itertools,numpy as np
def run(body,nodes,name):
 Path(name+'.cir').write_text(body+'\n.end\n')
 command('source '+name+'.cir');command('run')
 with tempfile.TemporaryDirectory() as t:
  command('wrdata '+t+'/data '+' '.join('v('+x+')' for x in nodes))
  data=np.loadtxt(t+'/data')
 command('destroy all');command('remcirc')
 assert len(data)>100
 return data[:,0],data[:,1::2]
spec=json.load(open('../simulation/regulated.json'))
with open('combined.csv','w') as f:
 w=csv.writer(f);w.writerow('vin branch_loss corner delay_us load_fraction min5 min33 min18 max5 max33 max18 pass'.split())
 for vin,loss,hi,gap,frac in itertools.product([6,9,12],'ab',[0,1],[1,10,20],[.5,1]):
  other='b' if loss=='a' else 'a'
  s=f"""Coupled rail model, ideal regulated outputs with dropout ceiling
Vin raw 0 {vin}
Rin raw bus .05
Rfa bus a .08
Rfb bus b .08
Ca a 0 12m
Cb b 0 12m
Va1 x 0 PWL(0 1 100u 1 100.01u 0)
Vb1 y 0 PWL(0 0 {100+gap}u 0 {100+gap+.01}u 1)
.model mux SW(Ron=.18 Roff=1G Vt=.5 Vh=.01)
"""
  for j,(v,i,n,r,lo,high,_) in enumerate(spec.values()):
   for branch,ctrl in [(loss,'x'),(other,'y')]:
    key=branch+str(j)
    s+=f"""B{key} src{key} 0 V=min({high if hi else lo},V({branch})-.45)
Vs{key} src{key} u{key} 0
S{key} u{key} z{j} {ctrl} 0 mux
Bi{key} {branch} 0 I=.005+max(0,I(Vs{key}))*V(src{key})/(.55*max(1,V({branch})))
"""
   s+=f"""R{j} z{j} l{j} {r}
Re{j} z{j} c{j} .03
C{j} c{j} 0 {47*n*.5}u
I{j} l{j} 0 PWL(0 {i*.5} 40u {i*.5} 42u {i*frac})
"""
  t,y=run(s+'.tran .1u 400u',['l0','l1','l2'],'combined')
  assert t[-1]>=399e-6
  low=y.min(0);high=y.max(0);nom=np.array([5,3.3,1.8])
  w.writerow([vin,loss,hi,gap,frac,*low,*high,int(np.all((low>=.95*nom)&(high<=1.05*nom)))])
rows=list(csv.DictReader(open('combined.csv')))
print('Combined simultaneous rail cases',sum(int(r['pass']) for r in rows),'/',len(rows),'minima',*[min(float(r[k]) for r in rows) for k in ['min5','min33','min18']])
def routes(path):return {r[0]:float(r[-1]) for r in list(csv.reader(open(path)))[1:]}
a,b=routes('../checks/routes.csv'),routes('../bridge/routes.csv')
with open('lines.csv','w') as f:
 w=csv.writer(f);w.writerow('net cable_mm Zohm rise_ns series_ohm low_V high_V within_screen'.split())
 for n,l,z,tr,r in itertools.product(['CS','MOSI','SCK'],[50,150,300],[45,60,80],[1,4],[0,33,47]):
  s=f"""Lossless line, assumed 20 ohm driver, 8 pF receiver
Vd d 0 pulse(0 3.3 2n {tr}n {tr}n 35n 90n)
Rd d a {20+r}
T1 a 0 y 0 Z0={z} TD={a[n]+b[n]+l*5}p
Cl y 0 8p
.tran .03n 80n"""
  t,y=run(s,['y'],'line');assert t[-1]>=79e-9
  w.writerow([n,l,z,tr,r,y.min(),y.max(),int(y.min()>=-.3 and y.max()<=3.6)])
rows=list(csv.DictReader(open('lines.csv')))
for r in ['0','33','47']:
 v=[x for x in rows if x['series_ohm']==r];print('series',r,'pass',sum(int(x['within_screen']) for x in v),'/',len(v))

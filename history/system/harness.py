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
def routes(path):return {r[0]:float(r[-1]) for r in list(csv.reader(open(path)))[1:]}
a,b=routes('../checks/routes.csv'),routes('../bridge/routes.csv')
with open('harness.csv','w') as f:
 w=csv.writer(f);w.writerow('net cable_mm Zohm rise_ns series_ohm low_V high_V within_screen'.split())
 for n,l,z,tr,r in itertools.product(['CS','MOSI','SCK'],[50,150,300],[45,60,80],[1,4],[56,62,68]):
  s=f"""Lossless line, assumed 20 ohm driver, 8 pF receiver
Vd d 0 pulse(0 3.3 2n {tr}n {tr}n 35n 90n)
Rd d src 20
Tsrc src 0 end1 0 Z0=55 TD={a[n]}p
Rterm end1 a {r}
T1 a 0 y 0 Z0={z} TD={b[n]+l*5}p
Cl y 0 8p
.tran .03n 80n"""
  t,y=run(s,['y'],'harness');assert t[-1]>=79e-9
  w.writerow([n,l,z,tr,r,y.min(),y.max(),int(y.min()>=-.3 and y.max()<=3.6)])
rows=list(csv.DictReader(open('harness.csv')))
for r in ['56','62','68']:
 v=[x for x in rows if x['series_ohm']==r];print('series',r,'pass',sum(int(x['within_screen']) for x in v),'/',len(v))

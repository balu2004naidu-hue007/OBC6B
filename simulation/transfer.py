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
traces={}
with tempfile.TemporaryDirectory() as t,open('transients.csv','w') as f:
 w=csv.writer(f);w.writerow(['rail','Ceff_uF','gap_us','min_V','above_95pct'])
 for v,a in [(5,.12),(3.3,.32),(1.8,.08)]:
  for cap in [10,22,56]:
   for delay in [1,5,10,20]:
    deck=f"""OBC6B abstract transfer, nominal A to B at -1 percent
Va a 0 {v}
Vb b 0 {v*.99}
V1 x 0 PWL(0 1 10u 1 10.01u 0)
V2 y 0 PWL(0 0 {10+delay}u 0 {10.01+delay}u 1)
Sa a out x 0 mux
Sb b out y 0 mux
.model mux SW(Ron=.10 Roff=1G Vt=.5 Vh=.01)
C1 out 0 {cap}u
I1 out 0 {a}
.tran 0.05u 50u
.end
"""
    Path('example.cir').write_text(deck)
    command('source example.cir');command('run')
    file=f'{t}/data'
    command('wrdata '+file+' v(out)')
    data=[tuple(map(float,r.split())) for r in Path(file).read_text().splitlines()]
    os.remove(file)
    assert len(data)>900 and data[-1][0]>49e-6
    low=min(y for x,y in data)
    assert abs(low-min(v-.1*a-a*delay/cap,v*.99-.1*a))<.004
    w.writerow([v,cap,delay,round(low,5),int(low>=.95*v)])
    traces[f'{v}_{cap}_{delay}']=[[round(x*1e6,3),round(y,5)] for j,(x,y) in enumerate(data) if j%6==0 or y==low or j==len(data)-1]
    command('destroy all');command('remcirc')
Path('traces.json').write_text(json.dumps(traces,separators=(',',':')))
print('PASS',len(traces),'ngspice runs match idealized droop within 4 mV. Screen failures are recorded.')

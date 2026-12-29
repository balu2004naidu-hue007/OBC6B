"""Energy feasibility with a protected EPS. This calculation does not implement the EPS."""
import json,csv,math,itertools
from pathlib import Path
root=Path(__file__).resolve().parent
rails=json.loads((root/'regulated.json').read_text())
rows=[]
# A,B reservoirs separately. A loss, B loss and both present. Nonessential loads held off during enable.
for vin,live in itertools.product([6,7.5,9,10.5,12],['AB','A','B']):
 # Precharge current <=0.3 A TOTAL, 18 mF per branch plus 0.1 mF allowance.
 pre=.0181*len(live)*vin/.3
 for name in ['1V8','5V','3V3']:
  v,i,n,r,lo,hi,top=rails[name]
  for branch in live:
   # Assume each individual start charges the whole downstream bank, even on second branch.
   c=1.2e-6*(47*n+22*{'5V':4,'3V3':6,'1V8':12}[name]+40)
   # Peak energy bound per start from full output charge, 5ms budget for new channel load.
   energy=(.5*c*hi**2+.005*i*hi)/.55
   initial=vin-.10
   end=math.sqrt(initial**2-2*energy/.012)-.10
   recovery=energy/(4.8-4.018)
   assert end>5.5 and recovery<.10 and vin*.30<=4.8
   rows.append([vin,live,name+branch,pre,energy,end,recovery])
with open(root/'startup.csv','w') as f:
 w=csv.writer(f);w.writerow('vin live channel precharge_ideal_s buffer_J residual_V ideal_refill_s'.split());w.writerows(rows)
print('PASS',len(rows),'conditional energy cases. Lowest estimated buffer V',round(min(x[-2] for x in rows),3),'longest ideal refill ms',round(max(x[-1] for x in rows)*1000,2))
print('External 4.8 W EPS limit assumed. No switching peak, stability, current-limit or startup time certification.')

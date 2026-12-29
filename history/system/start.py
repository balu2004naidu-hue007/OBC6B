"""Run from the package root. Parameter studies only."""
import csv,itertools,math,json
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
def save(name,fields,rows):
 with open('simulation/'+name+'.csv','w') as f:
  w=csv.writer(f);w.writerow(fields.split());w.writerows(rows)
rows=[]
for v,c,t,staged in itertools.product([6,9,12],[.012,.0181],[.001,.005,.01],[True,False]):
 # Conservative full steady load throughout. Independent storage per branch.
 energy=list(csv.reader(open('simulation/startup.csv')))[1:]
 starts=[float(r[4]) for r in energy if float(r[0])==v and r[1]=='AB']
 assert len(starts)==6
 dt=.0001; full=.5*c*(v-.1)**2; e=[full]*2;low=v;peak=0
 for k in range(6600):
  loads=[sum(q/t for j,q in enumerate(starts) if j%2==i and 0<=k-(1100*j if staged else 0)<round(t/dt)) for i in range(2)]
  peak=max(peak,4.018+sum(loads))
  for i in range(2):
   e[i]=min(full,e[i]+dt*((4.35-4.018)/2-loads[i]))
   low=min(low,math.sqrt(max(0,2*e[i]/c))-.1)
 rows.append([v,c,t,staged,2*c*v/.3,peak,low,min(e)>=full,low>5.5])
save('inrush_I','vin branch_F burst_s staged precharge_s internal_demand_W min_buffer_V replenished above_screen',rows)
for flag in [True,False]:
 sub=[r for r in rows if r[3]==flag];print('Staged',flag,'minimum V',round(min(r[6] for r in sub),3),'passing',sum(r[-1] for r in sub),'/',len(sub))

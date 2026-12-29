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
 for k in range(6000):
  loads=[sum(q/t for j,q in enumerate(starts) if j%2==i and 0<=k-(1000*j if staged else 0)<round(t/dt)) for i in range(2)]
  peak=max(peak,4.018+sum(loads))
  for i in range(2):
   e[i]=min(full,e[i]+dt*((4.8-4.018)/2-loads[i]))
   low=min(low,math.sqrt(max(0,2*e[i]/c))-.1)
 rows.append([v,c,t,staged,2*c*v/.3,peak,low,min(e)>=full,low>5.5])
save('inrush','vin branch_F burst_s staged precharge_s internal_demand_W min_buffer_V replenished above_screen',rows)
for flag in [True,False]:
 sub=[r for r in rows if r[3]==flag];print('Staged',flag,'minimum V',round(min(r[6] for r in sub),3),'passing',sum(r[-1] for r in sub),'/',len(sub))
rails=json.load(open('simulation/regulated.json'))
mods=[r for r in csv.DictReader(open('power/assembly/smd.csv')) if r['Ref'].startswith('U')]
rows=[]
for g,edge,active in itertools.product([.01,.02],['corners','perimeter','straps'],[0,1]):
 A=lil_matrix((576,576));q=np.zeros(576)
 for i in range(576):
  x,y=i%24,i//24
  for j in [i-1,i+1,i-24,i+24]:
   if 0<=j<576 and abs(x-j%24)<=1:A[i,i]+=g;A[i,j]-=g
  if (x in (0,23))+(y in (0,23))>=(2 if edge!='perimeter' else 1):A[i,i]+=.05
 for r in mods:
  idx=int(r['Ref'][1:])-1
  v,i,_,_,_,hi,_=list(rails.values())[idx//2]
  if edge=='straps':
   k=int(-float(r['PosY'])/4)*24+int(float(r['PosX'])/4);A[k,k]+=.05
  q[int(-float(r['PosY'])/4)*24+int(float(r['PosX'])/4)]+=.06+(idx%2==active)*hi*i*(1/.55-1)
 rise=spsolve(A.tocsr(),q);j=int(rise.argmax())
 assert np.allclose(A@rise,q)
 rows.append([g,edge,'AB'[active],sum(q),rise[j],j%24*4+2,j//24*4+2])
save('spread','W_per_square sink active loss_W rise_K x_mm y_mm',rows)
print('Power board peak rise range K',min(r[4] for r in rows),max(r[4] for r in rows))
routes={r[0]:float(r[-1]) for r in list(csv.reader(open('checks/routes.csv')))[1:]}
rows=[]
for n,tr in itertools.product(['SCL','SDA','SCK','MISO','MOSI','CANH','CANL'],[.5,1,2,5]):
 rows.append([n,tr,routes[n],routes[n]*2>tr*1000/3])
save('edges','net assumed_edge_ns summed_ps review_distributed_effects',rows)
save('pullup','pF rise_ns within_1000ns within_300ns',[[c,t,t<=1000,t<=300] for c in range(25,425,25) for t in [.8473*4700*c/1000]])
print('CAN pair delay difference ps',abs(routes['CANH']-routes['CANL']))

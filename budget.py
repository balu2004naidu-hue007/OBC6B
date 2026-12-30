import csv,json,itertools
rails=json.load(open('simulation/regulated.json'))
with open('evidence/power.csv','w') as file:
 w=csv.writer(file)
 w.writerow('case input_V efficiency input_W min5_V min3_lane_V min1v8_V pass'.split())
 for case,amps,lane in [('allocation',[.12,.18,.08],.025),('stress',[.12,.32,.08],.05)]:
  results=[]
  for vin,eff in itertools.product([6,7.5,9,10.5,12],[.55,.65,.75,.85]):
   floor=[];power=.15+vin*.005*6+(.06*3.3+.1*1.2+.01*2.5)/.8+.2
   for (v,_,n,r,lo,hi,top),a in zip(rails.values(),amps):
    drop=a*(r+.21+20/(47*n*.5))
    if v==3.3:drop+=3*lane*(.23478*1.26+.10)+lane*(.20941*1.26+.22)
    floor.append(lo-drop)
    power+=a*(hi+a*(r+.18))/eff
   ok=power<=5 and all(x>=.95*v for x,v in zip(floor,[5,3.3,1.8]))
   results.append((power,ok))
   w.writerow([case,vin,eff,round(power,5),*map(lambda x:round(x,5),floor),ok])
  print(case,'max W',round(max(results)[0],4),'rail minima',floor,'pass',sum(ok for _,ok in results),'of 20')
  assert len(results)==20 and all(ok == (case=='allocation') for _,ok in results)

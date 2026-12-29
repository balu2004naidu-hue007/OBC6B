"""90 days with one simulated decision per second. Abstract fault scenarios."""
import csv,math,collections,json
from pathlib import Path
def test(scenario,n=5400):
 counters=collections.Counter();strikes=[0]*3;cool=[0]*3;clean=[0]*3;trace=[];last=False
 trip=False
 for t in range(n):
  phase=t%5400
  eclipse=phase>=3420
  soc=round(30+60*(phase/3420 if not eclipse else (5400-phase)/1980))
  aim=(2 if soc>=75 else 1) if eclipse else 3 if soc>=70 else 2 if soc>=40 else 1
  raw=[aim]*3
  if scenario in ('isolated','campaign') and 1100<=phase<1110:raw[0]=3-aim
  if scenario in ('majority','campaign') and 2400<=phase<2408:raw[:2]=[0,0]
  if scenario in ('lost','campaign') and 3810<=phase<3820:raw=[None]*3
  if scenario=='common' and 950<=phase<1000:raw=[3]*3
  reference=3 if scenario=='common' and 950<=phase<1000 else aim
  power=3800+200*aim
  if scenario=='trip' and phase>=2980:power=4890
  if power>=4800:trip=True
  candidates=[];state=[]
  for i,x in enumerate(raw):
   if cool[i]:
    cool[i]-=1;state.append('off');continue
   ok=x==reference
   if not clean[i] and x!=None:candidates.append(x)
   state.append('test' if clean[i] else 'ok' if ok else 'fault')
   if x is None:continue
   if ok:clean[i]=max(0,clean[i]-1);strikes[i]=0
   else:
    strikes[i]+=1
    if strikes[i]>=3:
     cool[i]=1;clean[i]=4;strikes[i]=0;counters['cycles']+=1
  accepted=not trip and candidates.count(reference)>=2
  cmd=reference if accepted and last else 0
  last=accepted
  counters['seconds']+=1;counters['holds']+=int(cmd==0);counters['wrong']+=int(cmd!=0 and cmd!=aim)
  if n==5400:trace.append([soc,aim,cmd,0 if trip else power,state,int(trip)])
 return counters,trace
if __name__=='__main__':
 out={}
 for name in ['nominal','isolated','majority','lost','trip','common']:
  c,t=test(name);print(name,dict(c));out[name]=t
  if name!='common':assert not c['wrong']
  else:assert c['wrong']==50
 c,_=test('campaign',90*86400)
 assert not c['wrong']
 print('90-day campaign',dict(c))
 Path('mission.json').write_text(json.dumps(dict(c)))
 Path('../OBC6B-J-Twin.html').write_text(Path('twin.html').read_text().replace('DATA_HERE',json.dumps(out,separators=(',',':'))))

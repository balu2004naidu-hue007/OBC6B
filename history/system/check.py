import xml.etree.ElementTree as ET, csv,json,math,itertools
from pathlib import Path
def nets(f):return {(x.get('ref'),int(x.get('pin'))):n.get('name').strip('/') for n in ET.parse(f).findall('.//nets/net') for x in n.findall('node')}
mb=nets('checks/net.xml');pack=nets('power/pack.xml');br=nets('bridge/pack.xml')
for p in (1,2,3,4,6):assert mb['J14',p]==br['J5',p]
assert br['J5',5].startswith('unconnected')
with open('system/wiring.csv','w') as f:
 w=csv.writer(f);w.writerow('bridge pin net other_terminal requirement'.split())
 for i in range(6):
  q='Q'+str(i+1);port='J'+str(10+i)
  assert br[port,1]==br[q,3]=='EN'+str(i)
  assert br[q,2]==br[port,2]==pack[port,2]=='GND'
  assert br[q,1]==br['R'+str(i+1),2]==br['J'+str(1+i//4),1+i%4]=='H'+str(i)
  assert pack[port,1]=='EN'+['5VA','5VB','3V3A','3V3B','1V8A','1V8B'][i]
  for pin in [1,2]:w.writerow([port,pin,br[port,pin],'Pack '+port+'.'+str(pin),pack[port,pin]])
 for i in range(1,8):
  j='J'+str(i)
  for p in range(1,4 if i==6 else 7):
   net=br[j,p]
   other=('P1'+('A' if i<3 else 'B')+'.'+str(p+6*((i-1)%2))) if i<5 else ('Main J14.'+str(p) if i==5 else 'EPS' if i==6 else 'Monitor')
   w.writerow([j,p,net,other,'Leave open' if net.startswith('unconnected') else '62 ohm at J14' if i==5 and p in [1,2,4] else 'Direct'])
print('PASS SPI and six enable harness maps')
with open('system/dfm.csv','w') as f:
 w=csv.writer(f);w.writerow('board width_mm spacing_mm drill_mm vias annulus_mm'.split())
 for folder,name in [('','OBC6B'),('power/','PowerPack'),('bridge/','Bridge')]:
  import sexpdata as sx
  pcb=sx.loads(Path(folder+('' if folder else 'design/')+name+'.kicad_pcb').read_text())
  def items(o,k):return [x for x in o if type(x)==list and str(x[0])==k]
  def val(o,k):return items(o,k)[0][1]
  vias=items(pcb,'via')
  width=min(val(x,'width') for x in items(pcb,'segment'))
  gap=min(json.load(open(folder+'plots/'+name+'-job.gbrjob'))['DesignRules'][0][k] for k in ['PadToTrack','PadToPad','TrackToTrack'])
  dr=min(val(x,'drill') for x in vias);ring=min((val(x,'size')-val(x,'drill'))/2 for x in vias)
  assert min(width,gap)>=.1 and dr>=.25 and ring>=.1
  w.writerow([name,width,gap,dr,len(vias),ring])
print('PASS three-board local manufacturing geometry screen')
with open('Procurement-I.csv','w') as f:
 w=csv.writer(f);w.writerows(csv.reader(open('Procurement.csv')))
 for r,v,fp in list(csv.reader(open('bridge/Bridge.csv')))[1:]:
  a=('Samtec TSW-10'+fp.split('1x0')[1][0]+'-07-G-S' if r.startswith('J') else {'100n':'Murata GRM188R71H104KA93D','10k':'Yageo RC0603FR-0710KL','47k':'Yageo RC0603FR-0747KL','BSS138':'onsemi BSS138LT1G'}[v])
  w.writerow(['Bridge',v,fp,*a.split(),1,r,'Candidate'])
 w.writerow(['Harness','62 ohm','inline 0603','Yageo','RC0603FR-0762RL',3,'CS SCK MOSI','Near J14'])
 w.writerow(['External','iCEBreaker UP5K','PMOD cables','1BitSquared','iCEBreaker',1,'FPGA','Confirm revision and power'])
assert sum(int(r['Fit_qty']) for r in csv.DictReader(open('Procurement-I.csv')) if r['Board'] not in ['External','Harness'])==235
print('PASS 235 fitted positions plus harness resistors and external module')
# Rate sensitivity only. P(>=2) within a scrub window for each 13-bit word.
with open('system/upset_rate.csv','w') as f:
 w=csv.writer(f);w.writerow('events_per_bit_day scrub_s expected_multi_windows_per_year common_bursts_per_day expected_wrong_triples_per_year'.split())
 for rate,interval,burst in itertools.product([1e-9,1e-6,1e-3],[32/12e6,.1,10],[0,1e-5,.01]):
  x=rate*13*interval/86400
  p=math.exp(-x)*sum(x**k/math.factorial(k) for k in range(2,10))
  w.writerow([rate,interval,32*365*86400/interval*p,burst,365*burst*56320/(56320+16896)])
# Re-evaluate the power board grid for each thermal interface conductance.
src=Path('simulation/advanced.py').read_text()
pre=src[:src.index('rows=[]')]
src=src[src.index('rails=json'):src.index('routes=')].replace("['corners','perimeter','straps']","['straps']").replace('A[k,k]+=.05','A[k,k]+=strap').replace("save('spread'", "save('interface_'+str(strap)")
for strap in [.025,.05,.075,.10]:
 exec(pre+src)

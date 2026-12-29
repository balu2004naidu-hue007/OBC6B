import csv,xml.etree.ElementTree as et,re
from pathlib import Path
from pypdf import PdfWriter
def pins(path):return {(x.get('ref'),int(x.get('pin'))):n.get('name').strip('/') for n in et.parse(path).findall('.//nets/net') for x in n.findall('node')}
n,b,p,m=map(pins,['node/pack.xml','bridge/pack.xml','power/pack.xml','checks/net.xml'])
mapping={'clk':'CLK','sck':'SCLK','level[0]':'D0','level[1]':'D1'}
for k in range(6):mapping['hold[%d]'%k]='H'+str(k)
for i,k in enumerate('ABC'):
 for a,z in [('en','ON'),('fan','F'),('rx','RX')]:mapping[a+'[%d]'%i]=z+k
 assert n['U'+str(i+2),10]=='RX'+k and n['U'+str(i+2),8]=='F'+k
 assert n['U'+str(5+i),6]==n['U'+str(2+i),24]=='P'+k
 assert m['R'+str(14+i),2]=='RX_'+k
assert m['R11',1]=='SYNC' and m['J2',5]=='3V3'
for line in open('jtests/ice.pcf'):
 _,port,num=line.split();assert n['U1',int(num)]==mapping.get(port,port.upper()),port
with open('Wiring-J.csv','w') as f:
 w=csv.writer(f);w.writerow(['Source','Pin','Net','Destination'])
 for j in range(1,5):
  for i in range(1,7):
   r='J'+str(j);net=n[r,i]
   if net.startswith('unconnected'):continue
   assert net==b[r,i].replace('SCK','SCLK')
   w.writerow(['Node '+r,i,net,'Bridge '+r+'.'+str(i)])
 for j,labels in {5:['3.3 V always-on','GND','1.2 V','GND','2.5 V','GND'],6:['CRESET low','CDONE','SS','SCK','SI','SO','GND','VTref'],7:['Main R11.1','GND','Main R14.2','Main R15.2','Main R16.2','GND'],8:['Main J2.5','Main J2.6']}.items():
  for i,x in enumerate(labels,1):w.writerow(['Node J'+str(j),i,n['J'+str(j),i],x])
 for j in [5,6,7,*range(10,16)]:
  r='J'+str(j)
  for i in range(1,7):
   if (r,i) not in b:continue
   w.writerow(['Bridge '+r,i,b[r,i],'Pack '+r+'.'+str(i) if j>=10 else 'Open' if i==5 and j==5 else {5:'EPS meter',6:'EPS ready / settle',7:'Advisory monitor'}[j]])
 for j in range(3,9):
  r='J'+str(j)
  for i in (2,3,4):
   assert m[r,i]==p[r,i];w.writerow(['Main '+r,i,m[r,i],'Pack '+r+'.'+str(i)])
parts={x['Requirement']:(x['Manufacturer'],x['Candidate_MPN']) for x in csv.DictReader(open('history/Procurement-I.csv'))}
parts.update({'ASE 12MHz':('Abracon','ASE-12.000MHZ-LC-T'),'ICE40UP5K-SG48ITR':('Lattice','ICE40UP5K-SG48ITR'),'TPS22919DCKR':('TI','TPS22919DCKR')})
with open('Procurement-J.csv','w') as f:
 w=csv.writer(f);w.writerow(['Board','Ref','Value','Package','Candidate manufacturer','Candidate MPN','Fit'])
 total=0
 for name,file,folder in [('Main','BOM.csv',''),('Pack','power/PowerPack.csv','power/'),('Bridge','bridge/Bridge.csv','bridge/'),('Node','node/Node.csv','node/')]:
  fitted={x['Ref'] for x in csv.DictReader(open(folder+'assembly/position.csv'))}
  for r,v,fp,*rest in list(csv.reader(open(file)))[1:]:
   part=('Samtec','TSW-10'+fp.split('1x0')[1][0]+'-07-G-S') if r.startswith('J') else parts[v.split(' / ')[0] if v.startswith('STM') else v]
   w.writerow([name,r,v,fp,*part,int(r in fitted)])
  total+=len(fitted)
 assert total==287
out=PdfWriter()
for s in ['Schematic','power/PowerPack','bridge/Bridge','node/Node']:out.append(s+'.pdf')
out.write('OBC6B-J-Schematics.pdf')
print('PASS 27 FPGA assignments, lane pin and harness checks, 287 fitted references, four schematic sheets')

from pathlib import Path
import xml.etree.ElementTree as ET
import csv,os
os.chdir(Path(__file__).parent)
root=ET.parse('../checks/net.xml')
nodes={(e.get('ref'),int(e.get('pin'))):n.get('name').lstrip('/') for n in root.findall('.//nets/net') for e in n.findall('node')}
values={a.get('ref'):a.findtext('value') for a in root.findall('.//components/comp')}
def check(ref,pins):
 for p,n in pins.items():assert nodes[ref,p]==n,(ref,p,n)
for i,k in enumerate('ABC'):
 check('U'+str(4+i),{8:'SYNC_'+k,10:'TX_'+k})
 check('R'+str(11+i),{1:'SYNC',2:'SYNC_'+k})
 check('R'+str(14+i),{1:'TX_'+k,2:'RX_'+k})
check('U7',{8:'SYNC',32:'RX_A',11:'RX_B',25:'RX_C',33:'CAN_RX',34:'CAN_TX',43:'SCL',44:'SDA',12:'CS',13:'SCK',14:'MISO',15:'MOSI'})
check('U8',{1:'CAN_TX',2:'GND',3:'3V3',4:'CAN_RX',6:'CANL',7:'CANH',8:'GND'})
for i in range(4):
 check('U'+str(i+4),{p:'3V3' for p in [1,20,21,24,36,48]})
 check('U'+str(i+4),{p:'GND' for p in [19,23,35,47]})
print('PASS netlist checks for MCU power, lane links, CAN transceiver and controller buses')
rails=[('5V',5,.12),('3V3',3.3,.32),('1V8',1.8,.08)]
for i,(n,v,load) in enumerate(rails):
 sel='ST'+str(i+1)
 check('U'+str(i+1),{1:'GND',2:n,3:n+'A',4:'GND',5:'GND',6:n+'B',7:n,8:sel})
 for j,k in enumerate('AB'):check('J'+str(3+2*i+j),{2:'IN'+k,3:'GND',4:n+k})
 u='R'+str(1+2*i)
 check(u,{1:'3V3',2:sel});assert values[u]=='10k'
 check('U7',{16+i:sel})
print('PASS dual sources, automatic mode straps and status pullups to U7')
with open('power.csv','w') as f:
 w=csv.writer(f);w.writerow(['VIN_V','efficiency','state','5V','3V3','1V8','estimated_W','margin_W'])
 for vin in [6,7.5,9,10.5,12]:
  for eff in [.65,.75,.85]:
   for state in ['normal','A lost','B lost','5VA lost','3V3A lost','1V8A lost','5VB lost','3V3B lost','1V8B lost']:
    src=['B' if state in ('A lost',n+'A lost') else 'A' if state in ('B lost',n+'B lost') else 'higher' for n,v,a in rails]
    watts=sum((v*1.04+a*.1)*a for n,v,a in rails)/eff+6*.001*vin+.15
    assert watts<5
    w.writerow([vin,eff,state,*src,round(watts,3),round(5-watts,3)])
print('PASS 135 assumed steady-state corners. Worst estimated input',round((1.8*1.04+.1*(.12**2+.32**2+.08**2))/.65+.072+.15,3),'W')

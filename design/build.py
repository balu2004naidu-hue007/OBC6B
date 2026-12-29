import json,uuid,re,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def uid(k):return str(uuid.uuid5(uuid.NAMESPACE_URL,'obc6b.r1/'+k))
root=uid('root')
P=[];body=[];libs={};G='GND';V='3V3'
def note(x,y,s,size=2):
 body.append(f'(text "{s}" (exclude_from_sim no)(at {x} {y} 0)(effects(font(size {size} {size}))(justify left bottom))(uuid {uid(s+str(x)+str(y))}))')
def add(r,v,fp,names,nets,x,y,bx,by,types={},width=12):
 names=names.split();assert len(nets)==len(names)
 P.append(dict(ref=r,value=v,fp=fp,nets=nets,x=bx,y=by,id=uid(r)))
 if r=='J1':types={1:'power_out',2:'power_out'}
 if v.startswith('D24'):types={4:'power_out'}
 snap=lambda a:round(round(a/1.27)*1.27,4)
 x,y,width=map(snap,(x,y,width))
 h=(len(names)+1)//2;w=width;top=h*1.905+1.3
 sym='OBC:'+r
 def prop(k,t,a,b,hide=''):
  return f'(property "{k}" "{t}" (at {a} {b} 0)(effects(font(size 1.27 1.27)){hide}))'
 def props(a,b):
  return prop('Reference',r,a,b-top-4)+prop('Value',v,a,b-top-1.7)+prop('Footprint',fp,a,b,'(hide yes)')+prop('Datasheet','',a,b,'(hide yes)')
 lib=f'(symbol "{sym}" (pin_names(offset 0.6))(in_bom yes)(on_board yes){props(0,0)}(symbol "{r}_0_1"(rectangle(start {-w} {top})(end {w} {-top})(stroke(width 0.3)(type default))(fill(type background))))(symbol "{r}_1_1"'
 if r[0] in "CRF":
  def line(x1,y1,x2,y2,t=.32):
   return f'(polyline(pts(xy {x1} {y1})(xy {x2} {y2}))(stroke(width {t})(type default))(fill(type none)))'
  if r[0]=="C":shape=line(-w,0,-.65,0)+line(.65,0,w,0)+line(-.65,-2,-.65,2,.55)+line(.65,-2,.65,2,.55)
  else:
   shape=f'(rectangle(start {-w} 1.05)(end {w} -1.05)(stroke(width .32)(type default))(fill(type none)))'
   if r[0]=="F":shape+=line(-w,0,w,0)
  lib=f'(symbol "{sym}" (pin_numbers hide)(pin_names(offset 0) hide)(in_bom yes)(on_board yes){props(0,0)}(symbol "{r}_0_1"{shape})(symbol "{r}_1_1"'
 ins=f'(symbol(lib_id "{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(dnp {"yes" if r=="R18" else "no"})(uuid {uid(r)}){props(x,y)}'
 for i,(n,net) in enumerate(zip(names,nets)):
  side=-1 if i<h else 1
  dy=snap(((h-1)/2-i%h)*3.81);dx=side*(w+5.08);a=round(x+dx,4);b=round(y-dy,4);e=round(a+side*3.81,4)
  typ=types.get(i+1,'passive')
  lib+=f'(pin {typ} line(at {dx} {dy} {0 if side<0 else 180})(length 5.08)(name "{n}"(effects(font(size 1.1 1.1))))(number "{i+1}"(effects(font(size 1 1)))))'
  ins+=f'(pin "{i+1}"(uuid {uid(r+"."+str(i+1))}))'
  if net:
   body.append(f'(wire(pts(xy {a} {b})(xy {e} {b}))(stroke(width 0)(type default))(uuid {uuid.uuid4()}))(label "{net}"(at {e} {b} {180 if side<0 else 0})(effects(font(size 1.2 1.2))(justify {"right" if side<0 else "left"} bottom))(uuid {uuid.uuid4()}))')
  else:body.append(f'(no_connect(at {a} {b})(uuid {uuid.uuid4()}))')
 libs[r]=lib+'))'
 body.append(ins+f'(instances(project "OBC6B"(path "/{root}"(reference "{r}")(unit 1)))))')
def header(r,v,nets,x,y,bx,by,names=None):
 add(r,v,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%len(nets),names or ' '.join('P'+str(i+1) for i in range(len(nets))),nets,x,y,bx,by,width=7)
def pair(r,v,n,m,x,y,bx,by):
 fp={'R':'Resistor_SMD:R_0603_1608Metric','C':'Capacitor_SMD:C_0603_1608Metric','F':'Fuse:Fuse_1206_3216Metric'}[r[0]]
 if 'u/' in v:fp='Capacitor_SMD:C_1206_3216Metric'
 add(r,v,fp,'~ ~',[n,m],x,y,bx,by,width=3)
note(19,24,'OBC6B    /    CubeSat onboard computer                                          01    Dual power paths',3.5)
header('J1','EPS 6-12 V',['VIN',G],51,49,4,5)
for i,k in enumerate('AB'):
 pair('F'+str(i+1),'1A / 32V','VIN','IN'+k,114+i*65,49,12,5+i*5)
 pair('C'+str(i+1),'10u/25V','IN'+k,G,249+i*62,49,17,5+i*5)
header('J2','AUX rails',['5V',G,'1V8',G,V,G],387,50,91,5)
note(435,43,'J2   •   Total external loads included in 5 W limit')
note(435,53,'Highest input   /   ST1–3 to U7 PB0–2')
for i,(name,part,rt) in enumerate([('5V','5','33k'),(V,'3','17k8'),('1V8','1','5k36')]):
 y=86+i*44;bx=27+i*23; a=name+'A';b=name+'B';sel='ST'+str(i+1)
 for j,k in enumerate('AB'):
  header('J'+str(3+i*2+j),'D24V5F'+part+' / '+k,[None,'IN'+k,G,name+k],53+83*j,y,bx,3+j*16,'SHDN VIN GND OUT')
  pair('C'+str(3+i*2+j),'1u/10V',name+k,G,210+66*j,y,bx+5,12+j*6)
 add('U'+str(i+1),'TPS2116DRL','Package_TO_SOT_SMD:SOT-583-8','GND OUT IN1 PR1 MODE IN2 OUT ST',[G,name,a,G,G,b,name,sel],356,y,bx+9,15,{1:'power_in',2:'power_out',3:'power_in',4:'input',5:'input',6:'power_in',8:'open_collector'})
 pair('R'+str(1+i*2),'10k',V,sel,431,y,bx+9,10)
 pair('C'+str(9+i),'47u/10V',name,G,548,y,bx+13,15)
pair('C42','47u/10V',V,G,485,119,63,19)
pair('C43','47u/10V',V,G,485,141,63,23)
for i,(rail,x,y) in enumerate([('5V',40,19),('5V',40,23),(V,68,9),(V,68,13),(V,68,17),(V,68,21),('1V8',85,19),('1V8',85,23)]):
 pair('C'+str(44+i),'47u/10V',rail,G,616+56*(i%4),388+24*(i//4),x,y)
note(19,204,'02    Triplicated processing lanes     /     3.3 V logic',3)
note(440,204,'03    Voter and bus controller',3)
note(592,370,'05    Hold-up capacitor banks    /    See C9–C11 and C42–C43',2.6)
note(591,432,'Verify effective capacitance under bias and measure startup inrush before release.',1.9)
mcu='VBAT PC13 PC14 PC15 PF0 PF1 NRST PA0 PA1 PA2 PA3 PA4 PA5 PA6 PA7 PB0 PB1 PB2 VSSA VREF+ VDDA PB10 VSS VDD PB11 PB12 PB13 PB14 PB15 PA8 PA9 PA10 PA11 PA12 VSS VDD SWDIO SWCLK PA15 PB3 PB4 PB5 PB6 PB7 PB8 PB9 VSS VDD'
for i,k in enumerate('ABCV'):
 x=83+i*141;bx,by=[(16,39),(16,61),(16,83),(54,61)][i]
 reset='RST_'+k;dio='DIO_'+k;clk='CLK_'+k
 pins={1:V,7:reset,19:G,20:V,21:V,23:G,24:V,35:G,36:V,37:dio,38:clk,45:'BOOT_'+k,47:G,48:V}
 if i<3:pins.update({8:'SYNC_'+k,10:'TX_'+k})
 else:pins.update({16:'ST1',17:'ST2',18:'ST3',5:'HSE',8:'SYNC',11:'RX_B',12:'CS',13:'SCK',14:'MISO',15:'MOSI',25:'RX_C',32:'RX_A',33:'CAN_RX',34:'CAN_TX',43:'SCL',44:'SDA'})
 typ={n:('power_in' if z in (V,G) else 'bidirectional') for n,z in pins.items()}
 typ.update({8:'input',10:'output'} if i<3 else {16:'input',17:'input',18:'input',5:'input',8:'output',11:'input',25:'input',32:'input',33:'input',34:'output',12:'output',13:'output',14:'input',15:'output'})
 add('U'+str(4+i),'STM32G431CBT6 / '+k,'Package_QFP:LQFP-48_7x7mm_P0.5mm',mcu,[pins.get(j) for j in range(1,49)],x,266,bx,by,typ)
 header('J'+str(9+i),'SWD '+k,[V,dio,G,clk,reset],x-37,331,bx-(18 if i==3 else 12),by-5)
 pair('R'+str(7+i),'10k','BOOT_'+k,G,x+30,328,bx+2,by-7)
 for j,(dx,dy,val) in enumerate([(-3,-6,'100n'),(7.6,3,'100n'),(-7.6,3,'100n'),(-3,6,'100n'),(1,7,'1u/10V'),(7.6,-4,'4.7u/10V'),(-7.6,0,'100n')]):
  pair('C'+str(12+7*i+j),val,reset if j==6 else V,G,x-43+(j%3)*43,348+(j//3)*15,bx+dx,by+dy)
 if i<3:
  pair('R'+str(11+i),'1k','SYNC','SYNC_'+k,x-43,393,bx-6,by+6)
  pair('R'+str(14+i),'330','TX_'+k,'RX_'+k,x+10,393,bx-6,by+9)
note(19,412-6,'Lane A / B / C    •    UART results to U7    •    GPIO sync from U7    •    Independent SWD ports',1.6)
note(590,24,'04    Clock and spacecraft interfaces',3.5)
add('Y1','ASE 8 MHz 3V3','Oscillator:Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm','OE GND OUT VDD',[V,G,'HSE',V],638,52,42,60,{1:'input',2:'power_in',3:'output',4:'power_in'},7)
pair('C40','100n',V,G,752,52,42,56)
add('U8','SN65HVD230D','Package_SO:SOIC-8_3.9x4.9mm_P1.27mm','D GND VCC R Vref CANL CANH Rs',['CAN_TX',G,V,'CAN_RX',None,'CANL','CANH',G],638,98,81,47,{1:'input',2:'power_in',3:'power_in',4:'output',5:'output',6:'bidirectional',7:'bidirectional',8:'input'})
pair('C41','100n',V,G,717,98,74,50)
pair('R17','10k',V,'CAN_TX',780,98,74,44)
header('J13','CAN',['CANH','CANL',G],637,139,91,44)
pair('R18','120R DNP','CANH','CANL',715,139,87,43)
header('J14','SPI 3V3',['CS','SCK',G,'MOSI','MISO',G],637,183,91,59)
pair('R19','10k',V,'CS',715,183,73,62)
header('J15','I2C 3V3',['SCL','SDA',G],637,225,91,81)
pair('R20','4k7',V,'SCL',715,225,85,80)
pair('R21','4k7',V,'SDA',780,225,85,84)
for i,t in enumerate(['Voter receives A / B / C on USART1 / 2 / 3.', 'CAN     PA11 / PA12     •     External 8 MHz clock', 'SPI1    PA4 through PA7     •     Active-low CS', 'I2C1    PB6 / PB7     •     Onboard pull-ups','Fit R18 only at a bus endpoint.','All logic and SWD reference pins use 3.3 V.','Design review   /   No qualification or flight release.']):note(592,270+13*i,t,2.4)
json.dump(P,open('parts.json','w'),indent=1)
open('OBC6B.kicad_sch','w').write(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {root})(paper "User" 841 465)(title_block(title "OBC6B | Redundant CubeSat computer")(rev "C - review")(company "OpenEDA / Space Electronics"))(lib_symbols'+''.join(libs.values())+')'+'\n'.join(body)+'(sheet_instances(path "/"(page "1"))))')

import shutil
open('OBC.kicad_sym','w').write('(kicad_symbol_lib(version 20250114)(generator "kicad_symbol_editor")'+''.join(libs.values()).replace('symbol "OBC:', 'symbol "')+')')
open('sym-lib-table','w').write('(sym_lib_table (version 7) (lib(name "OBC")(type "KiCad")(uri "${KIPRJMOD}/OBC.kicad_sym")(options "")(descr "")))')
fps=set()
for p in P:
 lib,f=p['fp'].split(':')
 d=Path(lib+'.pretty');d.mkdir(exist_ok=True)
 shutil.copyfile(Path('/usr/share/kicad/footprints')/d/(f+'.kicad_mod'),d/(f+'.kicad_mod'))
 fps.add(lib)
open('fp-lib-table','w').write('(fp_lib_table (version 7) '+''.join('(lib(name "'+l+'")(type "KiCad")(uri "${KIPRJMOD}/'+l+'.pretty")(options "")(descr ""))' for l in sorted(fps))+')')
if not Path('OBC6B.kicad_pro').exists():open('OBC6B.kicad_pro','w').write('{"meta":{"filename":"OBC6B.kicad_pro","version":1}}')
for f in ['sym-lib-table','fp-lib-table']:
 p=Path(f);p.write_text(p.read_text().replace('_lib_table ','_lib_table\n ').replace('(lib(', '\n (lib (').replace(')(',') (')+'\n')

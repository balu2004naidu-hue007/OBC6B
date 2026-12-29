import json,uuid,re,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def uid(k):return str(uuid.uuid5(uuid.NAMESPACE_URL,'node.j/'+k))
root=uid('root')
P=[];body=[];libs={};G='GND';V='3V3'
def note(x,y,s,size=2):
 body.append(f'(text "{s}" (exclude_from_sim no)(at {x} {y} 0)(effects(font(size {size} {size}))(justify left bottom))(uuid {uid(s+str(x)+str(y))}))')
def add(r,v,fp,names,nets,x,y,bx,by,types={},width=12):
 names=names.split();assert len(nets)==len(names)
 P.append(dict(ref=r,value=v,fp=fp,nets=nets,x=bx,y=by,id=uid(r)))
 if False:types={1:'power_out',2:'power_out'}
 if False:types={4:'power_out'}
 snap=lambda a:round(round(a/1.27)*1.27,4)
 x,y,width=map(snap,(x,y,width))
 h=(len(names)+1)//2;w=width;top=h*1.905+1.3
 sym='JNODE:'+r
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
 ins=f'(symbol(lib_id "{sym}")(at {x} {y} 0)(unit 1)(in_bom yes)(on_board yes)(dnp {"yes" if False else "no"})(uuid {uid(r)}){props(x,y)}'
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
 body.append(ins+f'(instances(project "Node"(path "/{root}"(reference "{r}")(unit 1)))))')
def header(r,v,nets,x,y,bx,by,names=None):
 add(r,v,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%len(nets),names or ' '.join('P'+str(i+1) for i in range(len(nets))),nets,x,y,bx,by,width=7)
def pair(r,v,n,m,x,y,bx,by):
 fp={'R':'Resistor_SMD:R_0603_1608Metric','C':'Capacitor_SMD:C_0603_1608Metric','F':'Fuse:Fuse_1206_3216Metric'}[r[0]]
 if 'u/' in v:fp='Capacitor_SMD:C_1206_3216Metric'
 add(r,v,fp,'~ ~',[n,m],x,y,bx,by,width=3)
import csv
mcu='VBAT PC13 PC14 PC15 PF0 PF1 NRST PA0 PA1 PA2 PA3 PA4 PA5 PA6 PA7 PB0 PB1 PB2 VSSA VREF+ VDDA PB10 VSS VDD PB11 PB12 PB13 PB14 PB15 PA8 PA9 PA10 PA11 PA12 VSS VDD SWDIO SWCLK PA15 PB3 PB4 PB5 PB6 PB7 PB8 PB9 VSS VDD'
names='VIO2 B6 B9 B8 VCC B13 CDONE RESET B16 B18 B20 B22 B24 SO SCK SS SI B31 B29 B25 B23 VIO1 T37 VPP T36 T39 T38 T41 PLL VCC T42 T43 VIO0 T44 CLK T48 T45 T50 RGB0 RGB1 RGB2 T51 T49 B3 B5 B0 B2 B4 EP'
nets='AUX H1 H4 H0 CORE REQ CDONE RESET RXA RXB RXC ONA ONB SO SCK SS SI ONC FA FB FC AUX NC VPP NC NC NC DONE CORE CORE ALARM LIVE AUX MOSI CLK D1 NC SCLK NC NC NC D0 CS H5 H3 READY H2 SETTLE GND'.split()
nets=[None if x=='NC' else x for x in nets]
note(18,16,'OBC6B  /  J    •    Direct lane supervisor    /    12 MHz    •    external configuration and housekeeping supply',3.4)
add('U1','ICE40UP5K-SG48ITR','Package_DFN_QFN:QFN-48-1EP_7x7mm_P0.5mm_EP5.6x5.6mm',names,nets,65,92,52,40,width=14)
for i,(name,z,x,y) in enumerate([
 ('Bridge J1','H0 H1 H2 H3 GND AUX',12,6),('Bridge J2','H4 H5 READY SETTLE GND -',27,6),
 ('Bridge J3','CS SCLK MOSI ALARM GND -',68,6),('Bridge J4','D0 D1 LIVE DONE GND -',84,6),
 ('EPS logic','AUX GND CORE GND VPP GND',43,6),('SPI slave','RESET CDONE SS SCK SI SO GND AUX',88,32),
 ('Main taps','REQ GND RA RB RC GND',6,32),('Main J2.5-6','LANE GND',5,62)]):
 header('J'+str(i+1),name,[None if k=='-' else k for k in z.split()],155+85*(i%4),46+45*(i//4),x,y)
add('Y1','ASE 12MHz','Oscillator:Oscillator_SMD_Abracon_ASE-4Pin_3.2x2.5mm','OE GND OUT VDD',['AUX',G,'CLK','AUX'],157,139,65,34,width=8)
for i,net in enumerate(['AUX','CORE','AUX','VPP','CORE','CORE','AUX','AUX','CORE','VPP','AUX']):
 x,y=[(45,35),(44,40),(55,48),(59,46),(60,41),(60,37),(57,33),(67,29),(47,23),(53,23),(39,23)][i]
 pair('C'+str(i+1),'100n' if i<8 else '4.7u/10V',net,G,222+i%5*66,129+i//5*21,x,y)
for i,net in enumerate(['CDONE','RESET','SS','REQ']):
 pair('R'+str(i+1),'10k','AUX',net,42+67*i,179,[39,39,79,13][i],[42,46,37,35][i])
for i,k in enumerate('ABC'):
 v='P'+k;rst='RST'+k;clk='SWC'+k;dio='SWD'+k;x=90+198*i;bx=18+30*i;by=76
 pins={1:v,7:rst,8:'F'+k,10:'RX'+k,19:G,20:v,21:v,23:G,24:v,35:G,36:v,37:dio,38:clk,45:'BOOT'+k,47:G,48:v}
 add('U'+str(i+2),'STM32G431CBT6','Package_QFP:LQFP-48_7x7mm_P0.5mm',mcu,[pins.get(j) for j in range(1,49)],x,266,bx,by,width=12)
 add('U'+str(i+5),'TPS22919DCKR','Package_TO_SOT_SMD:SOT-363_SC-70-6','IN GND ON NC QOD OUT',['LANE',G,'ON'+k,None,v,v],x-36,210,bx,60,width=8)
 header('J'+str(i+9),'SWD '+k,[v,dio,G,clk,rst],x+46,209,bx-12,70)
 for j,(dx,dy,val,net) in enumerate([(-3,-6,'100n',v),(7.6,3,'100n',v),(-7.6,3,'100n',v),(-3,6,'100n',v),(1,7,'1u/10V',v),(7.6,-4,'4.7u/10V',v),(-7.6,0,'100n',rst),(-4,-17,'1u/10V','LANE'),(4,-16,'1u/10V',v)]):
  pair('C'+str(20+i*10+j),val,net,G,x-54+(j%3)*53,333+j//3*19,bx+dx,by+dy)
 for j,(a,b,val,dx,dy) in enumerate([('ON'+k,G,'47k',-4,-13),('BOOT'+k,G,'10k',2,-7),('RX'+k,'R'+k,'330',-5,10)]):
  pair('R'+str(10+i*3+j),val,a,b,x-54+j*53,391,bx+dx,by+dy)
note(16,414,'J7 to depopulated main board resistor pads only    •    J6 is the volatile configuration port    •    Dedicated switches isolate lane supply paths',2)
Path('Node.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {root})(paper "User" 615 440)(title_block(title "OBC6B - Direct lane supervisor")(rev "J"))(lib_symbols'+''.join(libs.values())+')'+'\n'.join(body)+'(sheet_instances(path "/"(page "1"))))')
Path('JNODE.kicad_sym').write_text('(kicad_symbol_lib(version 20250114)(generator "kicad_symbol_editor")'+''.join(libs.values()).replace('symbol "JNODE:', 'symbol "')+')')
Path('sym-lib-table').write_text('(sym_lib_table\n (version 7)\n (lib (name "JNODE") (type "KiCad") (uri "${KIPRJMOD}/JNODE.kicad_sym") (options "") (descr "")))')
with open('Node.csv','w') as f:
 w=csv.writer(f);w.writerow(['Ref','Value','Package']);w.writerows([(p['ref'],p['value'],p['fp'] or ('TI RDN-11, verify land pattern' if p['ref'][0]=='U' else 'External reservoir, verify polarity and ESR')) for p in P])

Path('parts.json').write_text(json.dumps(P))

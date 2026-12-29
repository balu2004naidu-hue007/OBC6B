import json,uuid,re,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def uid(k):return str(uuid.uuid5(uuid.NAMESPACE_URL,'pack.g/'+k))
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
 sym='PWR:'+r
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
 body.append(ins+f'(instances(project "PowerPack"(path "/{root}"(reference "{r}")(unit 1)))))')
def header(r,v,nets,x,y,bx,by,names=None):
 add(r,v,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%len(nets),names or ' '.join('P'+str(i+1) for i in range(len(nets))),nets,x,y,bx,by,width=7)
def pair(r,v,n,m,x,y,bx,by):
 fp={'R':'Resistor_SMD:R_0603_1608Metric','C':'Capacitor_SMD:C_0603_1608Metric','F':'Fuse:Fuse_1206_3216Metric'}[r[0]]
 if 'u/' in v:fp='Capacitor_SMD:C_1206_3216Metric'
 add(r,v,fp,'~ ~',[n,m],x,y,bx,by,width=3)
import csv
note(18,18,"OBC6B   /   H      •      External power assemblies      /      Six separate converter outputs, common ground",3.6)
note(18,27,"One harness per channel   •   Pin 1 open   /   2 fused feed   /   3 ground   /   4 regulated return   •   Keep SW and BOOT pads local. Verify the RDN land pattern before layout.",2)
spec=[('5V',41200,15800,4),('3V3',24000,19800,6),('1V8',8250,26700,12)]
for i in range(6):
 rail,top,rt,count=spec[i//2];tag=rail+'AB'[i%2];vin='IN'+'AB'[i%2];fb='FB'+tag;cc='CC'+tag;clk='RT'+tag
 x=22+412*(i%2);y=46+134*(i//2)
 note(x,y,tag+'     /     Mate J'+str(i+3)+'     •     '+str(count)+' × 22 µF at output',2.6)
 # External ports represent feed and return from the motherboard.
 add('J'+str(i+3),'Harness '+tag,'Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical','NC VIN GND OUT',[None,vin,G,tag],x+28,y+28,0,0,{2:'passive',3:'passive'},width=9)
 add('U'+str(i+1),'TPSM365R6FRDNR','RDN:RDN0011A','PGOOD EN VIN VOUT SW SW BOOT VCC FB GND RT',[None,'EN'+tag,vin,tag,None,None,None,cc,fb,G,clk],x+105,y+30,0,0,{2:'input',4:'power_out',8:'power_out',9:'input'},width=16)
 for j,(r,v,a,b) in enumerate([('C','10u/25V',vin,G),('C','100n',vin,G),('C','1u/10V',cc,G),('R',str(top)+' 0.1%',tag,fb),('R','10000 0.1%',fb,G),('R',str(rt)+' 1%',clk,G)]):
  pair(r+str(20*i+j+1),v,a,b,x+189+67*(j%3),y+18+23*(j//3),0,0)
 for j in range(count):
  add('C'+str(i*20+7+j),'22u/25V','Capacitor_SMD:C_1210_3225Metric','~ ~',[tag,G],x+27+61*(j%6),y+70+24*(j//6),0,0,width=3)
 pair('R'+str(i*20+19),'100k',vin,'EN'+tag,x+202,y+56,0,0)
 header('J'+str(i+10),'EPS inhibit',['EN'+tag,G],x+286,y+56,0,0,'EN GND')
 if i<2:add('C'+str(150+i),'15mF/25V polarized','Capacitor_THT:CP_Radial_D22.0mm_P10.00mm_SnapIn','+ -',[vin,G],x+360,y+56,0,0,width=4)
 note(x,y+110,'Local divider and bypass capacitors   •   '+str(top)+' ohm upper   /   10k lower   •   EPS holds EN low during precharge',1.65)
Path('PowerPack.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {root})(paper "User" 850 450)(title_block(title "OBC6B - external regulators")(rev "H"))(lib_symbols'+''.join(libs.values())+')'+'\n'.join(body)+'(sheet_instances(path "/"(page "1"))))')
Path('PWR.kicad_sym').write_text('(kicad_symbol_lib(version 20250114)(generator "kicad_symbol_editor")'+''.join(libs.values()).replace('symbol "PWR:', 'symbol "')+')')
Path('sym-lib-table').write_text('(sym_lib_table\n (version 7)\n (lib (name "PWR") (type "KiCad") (uri "${KIPRJMOD}/PWR.kicad_sym") (options "") (descr "")))')
with open('PowerPack.csv','w') as f:
 w=csv.writer(f);w.writerow(['Ref','Value','Package']);w.writerows([(p['ref'],p['value'],p['fp'] or ('TI RDN-11, verify land pattern' if p['ref'][0]=='U' else 'External reservoir, verify polarity and ESR')) for p in P])

Path('parts.json').write_text(json.dumps(P))

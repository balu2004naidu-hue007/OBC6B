import json,uuid,re,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def uid(k):return str(uuid.uuid5(uuid.NAMESPACE_URL,'bridge.i/'+k))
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
 sym='BRG:'+r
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
 body.append(ins+f'(instances(project "Bridge"(path "/{root}"(reference "{r}")(unit 1)))))')
def header(r,v,nets,x,y,bx,by,names=None):
 add(r,v,'Connector_PinHeader_2.54mm:PinHeader_1x%02d_P2.54mm_Vertical'%len(nets),names or ' '.join('P'+str(i+1) for i in range(len(nets))),nets,x,y,bx,by,width=7)
def pair(r,v,n,m,x,y,bx,by):
 fp={'R':'Resistor_SMD:R_0603_1608Metric','C':'Capacitor_SMD:C_0603_1608Metric','F':'Fuse:Fuse_1206_3216Metric'}[r[0]]
 if 'u/' in v:fp='Capacitor_SMD:C_1206_3216Metric'
 add(r,v,fp,'~ ~',[n,m],x,y,bx,by,width=3)
import csv
note(16,15,'OBC6B  /  I     •     FPGA supervisor adapter    /    3.3 V logic only',3)
note(16,24,'J1-J4 connect to the Node board. J5 receives power telemetry. J6 takes EPS ready and settle. J7 exports advisory data only.',1.8)
for i,(name,nets) in enumerate([
 ('P1A 1-6',['H0','H1','H2','H3',G,'AUX']),
 ('P1A 7-12',['H4','H5','READY','SETTLE',G,None]),
 ('P1B 1-6',['CS','SCK','MOSI','ALARM',G,None]),
 ('P1B 7-12',['D0','D1','LIVE','DONE',G,None]),
 ('EPS meter',['CS','SCK',G,'MOSI',None,G]),
 ('EPS',['READY','SETTLE',G]),
 ('Monitor',['D0','D1','LIVE','ALARM','DONE',G])]):
 header('J'+str(i+1),name,nets,45+i%4*92,47+i//4*38,[12,21,36,45,56,7,72][i],[24,24,24,24,24,47,24][i])
for i in range(6):
 x=40+64*i;y=130
 tag='H'+str(i);n='EN'+str(i)
 pair('R'+str(i+1),'10k','AUX',tag,x,y,17+13*i,55)
 add('Q'+str(i+1),'BSS138','Package_TO_SOT_SMD:SOT-23','G S D',[tag,G,n],x,y+22,17+13*i,64,width=6)
 header('J'+str(10+i),'Pack J'+str(i+10),[n,G],x,y+45,17+13*i,78)
for i,n in enumerate(['READY','SETTLE','CS','SCK','MOSI','LIVE','D0','D1','DONE']):
 pair('R'+str(7+i),'47k',n,G,38+72*(i%5),206+i//5*22,9+9*i,43 if i>1 else 40)
pair('C1','100n','AUX',G,344,85,14,42)
note(18,250,'Power the Node first. Keep EPS input off until configured. H0..H5 high pulls each enable low. READY must stay asserted. SETTLE qualifies each release.',1.8)
note(18,260,'Pack order J10 to J15 = 5A, 5B, 3.3A, 3.3B, 1.8A, 1.8B. Sequence = J14, J15, J10, J11, J12, J13. Consult integration notes before use.',1.8)
Path('Bridge.kicad_sch').write_text(f'(kicad_sch(version 20250114)(generator "eeschema")(uuid {root})(paper "User" 420 297)(title_block(title "OBC6B - FPGA supervisor")(rev "J"))(lib_symbols'+''.join(libs.values())+')'+'\n'.join(body)+'(sheet_instances(path "/"(page "1"))))')
Path('BRG.kicad_sym').write_text('(kicad_symbol_lib(version 20250114)(generator "kicad_symbol_editor")'+''.join(libs.values()).replace('symbol "BRG:', 'symbol "')+')')
Path('sym-lib-table').write_text('(sym_lib_table\n (version 7)\n (lib (name "BRG") (type "KiCad") (uri "${KIPRJMOD}/BRG.kicad_sym") (options "") (descr "")))')
with open('Bridge.csv','w') as f:
 w=csv.writer(f);w.writerow(['Ref','Value','Package']);w.writerows([(p['ref'],p['value'],p['fp'] or ('TI RDN-11, verify land pattern' if p['ref'][0]=='U' else 'External reservoir, verify polarity and ESR')) for p in P])

Path('parts.json').write_text(json.dumps(P))

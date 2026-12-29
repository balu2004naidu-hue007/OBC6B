import pcbnew as p,json,os,uuid,xml.etree.ElementTree as ET,csv
from pathlib import Path
P=json.load(open('parts.json'))
lookup={(e.get('ref'),int(e.get('pin'))):n.get('name') for n in ET.parse('pack.xml').findall('.//nets/net') for e in n.findall('node')}
b=p.BOARD();b.SetCopperLayerCount(4)
pt=p.VECTOR2I_MM
for a,z in zip([(0,0),(96,0),(96,96),(0,96)],[(96,0),(96,96),(0,96),(0,0)]):
 s=p.PCB_SHAPE(b);s.SetShape(p.SHAPE_T_SEGMENT);s.SetLayer(p.Edge_Cuts);s.SetStart(pt(*a));s.SetEnd(pt(*z));s.SetWidth(p.FromMM(.05));b.Add(s)
nets={}
for n in sorted(set(lookup.values())):
 net=p.NETINFO_ITEM(b,n);b.Add(net);nets[n]=net
root=str(uuid.uuid5(uuid.NAMESPACE_URL,'pack.g/root'))
xy={'C150':(19,81,0),'C151':(67,81,0)}
for i in range(6):
 x=20+48*(i%2);y=9+22*(i//2)
 def put(r,a,c,d=0):xy[r]=(x+a,y+c,d)
 put('U'+str(i+1),.05,0);put('J'+str(3+i),-16,-3);put('J'+str(10+i),23,-3)
 for j,(a,c,d) in enumerate([(-9,-1,180),(-4,-.65,180),(5,-2,0),(.9,-6.6,-90),(4.3,-5,0),(-1.6,-5,180)]):
  put(('C' if j<3 else 'R')+str(20*i+j+1),a,c,d)
 put('R'+str(20*i+19),-5,-3.4)
 for j in range([4,6,12][i//2]):
  put('C'+str(20*i+7+j),-11+(j%6)*5.4,5.55+5.2*(j//6),-90)
for a in P:
 r=a['ref'];lib,fp=a['fp'].split(':');base=Path('.') if lib in ['RDN','Capacitor_THT'] else Path('../design')
 u=p.FootprintLoad(str((base/(lib+'.pretty')).absolute()),fp);assert u
 x,y,rot=xy[r];u.SetFPID(p.LIB_ID(lib,fp));u.SetReference(r);u.SetValue(a['value']);u.SetPosition(pt(x,y));u.SetOrientationDegrees(rot);u.SetPath(p.KIID_PATH('/'+root+'/'+a['id']))
 u.Value().SetVisible(False);rr=u.Reference();rr.SetTextSize(pt(.8,.8));rr.SetTextThickness(p.FromMM(.13));rr.SetLayer(p.F_Fab)
 if r.startswith('J'):rr.SetLayer(p.F_SilkS);rr.SetPosition(pt(x,y-2.4))
 if r.startswith('U'):rr.SetVisible(True);rr.SetPosition(pt(x,y))
 for d in u.Pads():
  if d.GetNumber():d.SetNet(nets[lookup[r,int(d.GetNumber())]])
 b.Add(u)
for x,y,t,h in [(48,78,'OBC6B / H',1.65),(48,83,'POWER',1.5),(48,88,'A    |    B',1.2)]+[(i,yy,tag+k,1.2) for i,k in [(32,'A'),(80,'B')] for yy,tag in [(7,'5V'),(29,'3V3'),(51,'1V8')]]:
 l=p.PCB_TEXT(b);l.SetText(t);l.SetLayer(p.F_SilkS);l.SetTextSize(pt(h,h));l.SetTextThickness(p.FromMM(.17));l.SetPosition(pt(x,y));b.Add(l)
p.SaveBoard('PowerPack.kicad_pcb',b)
with open('pads.txt','w') as f:
 for u in b.GetFootprints():
  seen=set()
  for d in u.Pads():
   num=d.GetNumber()
   if not num:continue
   z=d.GetPosition();bb=d.GetBoundingBox()
   print(d.GetNetname() if num not in seen else '-',z.x/1e5,z.y/1e5,bb.GetWidth()/2e5,bb.GetHeight()/2e5,int(d.GetDrillSize().x>0),file=f);seen.add(num)

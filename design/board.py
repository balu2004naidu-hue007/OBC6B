import pcbnew as p,json,os,uuid,xml.etree.ElementTree as ET,csv
from pathlib import Path
os.chdir(Path(__file__).parent)
P=json.load(open('parts.json'))
netlist=ET.parse('../checks/net.xml')
lookup={(e.attrib['ref'],int(e.attrib['pin'])):n.attrib['name'] for n in netlist.findall('.//nets/net') for e in n.findall('node')}
b=p.BOARD();b.SetCopperLayerCount(4)
pt=p.VECTOR2I_MM
for a,z in zip([(0,0),(96,0),(96,96),(0,96)],[(96,0),(96,96),(0,96),(0,0)]):
 s=p.PCB_SHAPE(b);s.SetShape(p.SHAPE_T_SEGMENT);s.SetLayer(p.Edge_Cuts);s.SetStart(pt(*a));s.SetEnd(pt(*z));s.SetWidth(p.FromMM(.05));b.Add(s)
nets={}
for n in sorted(set(lookup.values())):
 net=p.NETINFO_ITEM(b,n);b.Add(net);nets[n]=net
root=str(uuid.uuid5(uuid.NAMESPACE_URL,'obc6b.r1/root'))
with open('../BOM.csv','w') as f:
 w=csv.writer(f);w.writerow(['Reference','Value / function','Footprint','X_mm','Y_mm','Assembly'])
 for a in P:
  r=a['ref'];lib,fp=a['fp'].split(':');u=p.FootprintLoad(str(Path(lib+'.pretty').absolute()),fp);assert u
  u.SetFPID(p.LIB_ID(lib,fp));u.SetReference(r);u.SetValue(a['value']);u.SetPosition(pt(a['x'],a['y']));u.SetPath(p.KIID_PATH('/'+root+'/'+a['id']))
  u.Value().SetVisible(False);rr=u.Reference();rr.SetTextSize(pt(.8,.8));rr.SetTextThickness(p.FromMM(.13))
  if r[0] not in 'JU':rr.SetLayer(p.F_Fab)
  if r=='R18':u.SetDNP(True)
  assert set(int(d.GetNumber()) for d in u.Pads())==set(range(1,len(a['nets'])+1))
  for d in u.Pads():
   i=int(d.GetNumber());name=lookup.get((r,i));x=a['nets'][i-1]
   if x:assert name=='/'+x,(r,i,name,x)
   if name:d.SetNet(nets[name])
  if r[0] not in 'JU':rr.SetLayer(p.F_Fab)
  b.Add(u);w.writerow([r,a['value'],a['fp'],a['x'],a['y'],'DNP' if r=='R18' else 'fit'])
for x,y,t,h in [(43,83,'OBC6B   /   REV C',1.7),(43,87,'SPACE ELECTRONICS',1),(50,74,'VOTER',1),(25,40,'LANE A',1.2),(25,62,'LANE B',1.2),(25,84,'LANE C',1.2),(5,20,'6-12V',1),(74,54,'CAN',1),(81,68,'SPI',1),(78,89,'I2C',1)]:
 l=p.PCB_TEXT(b);l.SetText(t);l.SetLayer(p.F_SilkS);l.SetTextSize(pt(h,h));l.SetTextThickness(p.FromMM(.16));l.SetPosition(pt(x,y));b.Add(l)
p.SaveBoard('OBC6B.kicad_pcb',b)
with open('pads.txt','w') as f:
 for u in b.GetFootprints():
  for d in u.Pads():
   pt0=d.GetPosition();bb=d.GetBoundingBox()
   print(d.GetNetname() or '-',pt0.x/1e5,pt0.y/1e5,bb.GetWidth()/2e5,bb.GetHeight()/2e5,int(d.GetDrillSize().x>0),file=f)

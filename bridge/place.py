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
root=str(uuid.uuid5(uuid.NAMESPACE_URL,'bridge.i/root'))
xy={a['ref']:(a['x'],a['y'],0) for a in P}
for a in P:
 r=a['ref'];lib,fp=a['fp'].split(':');base=Path('.') if lib in ['RDN','Capacitor_THT'] else Path('../design')
 u=p.FootprintLoad(str((base/(lib+'.pretty')).absolute()),fp);assert u
 x,y,rot=xy[r];u.SetFPID(p.LIB_ID(lib,fp));u.SetReference(r);u.SetValue(a['value']);u.SetPosition(pt(x,y));u.SetOrientationDegrees(rot);u.SetPath(p.KIID_PATH('/'+root+'/'+a['id']))
 u.Value().SetVisible(False);rr=u.Reference();rr.SetTextSize(pt(.8,.8));rr.SetTextThickness(p.FromMM(.13));rr.SetLayer(p.F_Fab)
 if r.startswith(('J','Q')):rr.SetLayer(p.F_SilkS);rr.SetPosition(pt(x,y-2.4))
 if r.startswith('U'):rr.SetVisible(True);rr.SetPosition(pt(x,y))
 for d in u.Pads():
  if d.GetNumber():d.SetNet(nets[lookup[r,int(d.GetNumber())]])
 b.Add(u)
for x,y,t,h in [(48,7,'OBC6B  /  I     SUPERVISOR',2),(48,13,'P1A      |      P1B       |   SPI    |    OUT',1.3),(48,90,'5A      5B      3A      3B      1A      1B',1.55)]:
 l=p.PCB_TEXT(b);l.SetText(t);l.SetLayer(p.F_SilkS);l.SetTextSize(pt(h,h));l.SetTextThickness(p.FromMM(.17));l.SetPosition(pt(x,y));b.Add(l)
p.SaveBoard('Bridge.kicad_pcb',b)
with open('pads.txt','w') as f:
 for u in b.GetFootprints():
  seen=set()
  for d in u.Pads():
   num=d.GetNumber()
   if not num:continue
   z=d.GetPosition();bb=d.GetBoundingBox()
   print(d.GetNetname() if num not in seen else '-',z.x/1e5,z.y/1e5,bb.GetWidth()/2e5,bb.GetHeight()/2e5,int(d.GetDrillSize().x>0),file=f);seen.add(num)

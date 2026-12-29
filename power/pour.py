import pcbnew as p
b=p.LoadBoard('PowerPack.kicad_pcb')
pt=p.VECTOR2I_MM
def pos(x,y):return pt((float(x)+.5)/10,(float(y)+.5)/10)
for line in open('tracks2.txt'):
 n,t,x,y,a,c,z,w=line.split()
 if t=='T':
  o=p.PCB_TRACK(b);o.SetStart(pos(x,y));o.SetEnd(pos(a,c));o.SetWidth(p.FromMM(float(w)/10));o.SetLayer([p.F_Cu,p.B_Cu][int(z)])
 else:
  o=p.PCB_VIA(b);o.SetPosition(pos(x,y));o.SetWidth(p.FromMM(.6));o.SetDrill(p.FromMM(.3));o.SetLayerPair(p.F_Cu,p.B_Cu)
 o.SetNet(b.FindNet(n));b.Add(o)
for n,l in [('/GND',p.In1_Cu),('/INA',p.In2_Cu),('/INB',p.In2_Cu)]:
 q=p.ZONE(b);q.SetLayer(l);q.SetNet(b.FindNet(n));q.SetLocalClearance(p.FromMM(.22));q.SetMinThickness(p.FromMM(.2));q.SetPadConnection(p.ZONE_CONNECTION_FULL)
 q.Outline().NewOutline()
 lo,hi={'/INA':(1,47.6),'/INB':(48.4,95)}.get(n,(1,95))
 for x,y in [(lo,1),(hi,1),(hi,95),(lo,95)]:q.Outline().Append(p.FromMM(x),p.FromMM(y))
 b.Add(q)
f=p.ZONE_FILLER(b);f.Fill(b.Zones());p.SaveBoard('PowerPack.kicad_pcb',b)

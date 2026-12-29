from pathlib import Path
s='(footprint "RDN0011A" (version 20250114) (generator "pcbnew")(layer "F.Cu")(attr smd)\n'
def pad(pin,x,y,w,h,layers='"F.Cu" "F.Mask" "F.Paste"'):
 global s
 s+=f'(pad "{pin}" smd rect (at {x} {y}) (size {w} {h})(layers {layers}))\n'
for i,x,y,w,h in [(1,-1.3875,-1.9625,1.125,.375),(8,1.3875,-1.9625,1.125,.375),(2,-1.4,-1.15,1.1,.25),(3,-1.4,-.65,1.1,.25),(6,1.4,-.65,1.1,.25),(7,1.4,-1.15,1.1,.25),(10,0,-1.675,.30,1.55),(9,.5,-2.05,.25,.8),(11,-.5,-2.05,.25,.8)]:pad(i,x,y,w,h)
for pin,d in [(4,-1),(5,1)]:
 pad(pin,d*1,1,1.1,2.05,'"F.Cu" "F.Mask"')
 for y in [.3,.8,1.3,1.8]:
  pad(pin,d*1.74,y,.42,.25,'"F.Cu" "F.Mask"')
  pad('',d*1.75,y,.4,.25,'"F.Paste"')
 for y,h in [(.2325,.515),(1,.62),(1.7675,.515)]:pad('',d*.9,y,.90,h,'"F.Paste"')
s+='(fp_rect (start -2.25 -2.75)(end 2.25 2.75)(stroke(width 0.05)(type default))(fill none)(layer "F.CrtYd"))(fp_rect (start -2 -2.5)(end 2 2.5)(stroke(width 0.10)(type default))(fill none)(layer "F.Fab"))(fp_circle(center -2.3 -2.4)(end -2.15 -2.4)(stroke(width .1)(type default))(fill solid)(layer "F.SilkS")))'
Path('RDN.pretty/RDN0011A.kicad_mod').write_text(s)

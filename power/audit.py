"""Board-specific geometric screens, not a field solver or vendor DFM."""
import sexpdata as sx, math,csv,json,os,re
from pathlib import Path
from collections import defaultdict,Counter
os.chdir(Path(__file__).resolve().parent)
def items(n,k):return [x for x in n if type(x)==list and str(x[0])==k]
def one(n,k):return items(n,k)[0][1:]
board=sx.loads(Path('PowerPack.kicad_pcb').read_text())
bom={x['Ref']:x for x in csv.DictReader(open('PowerPack.csv'))}
pos=list(csv.DictReader(open('assembly/position.csv')))
assert len(pos)==len(bom)==106 and {x['Ref'] for x in pos}==set(bom)
for r in pos:assert bom[r['Ref']]['Package'].split(':')[1]==r['Package'] and bom[r['Ref']]['Value']==r['Val']
for name,rows in [('smd',[r for r in pos if not r['Package'].startswith(('PinHeader','CP_'))]),('tht',[r for r in pos if r['Package'].startswith(('PinHeader','CP_'))])]:
 with open('assembly/'+name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print(name,len(rows))
job=json.load(open('plots/PowerPack-job.gbrjob'))
assert len(job['FilesAttributes'])==10 and job['GeneralSpecs']['LayerNumber']==4
for file in job['FilesAttributes']:
 s=Path('plots',file['Path']).read_text()
 assert s.strip().endswith('M02*') and 'TF.FileFunction' in s
edge=re.findall(r'X(-?\d+)Y(-?\d+)D0[12]',Path('plots/PowerPack-Edge_Cuts.gm1').read_text())
assert Counter(edge)==Counter({(x,y):2 for x in ['0','96000000'] for y in ['0','-96000000']})
drills=Counter((round(float(x),3),round(-float(y),3)) for x,y in re.findall(r'^X([\d.-]+)Y([\d.-]+)',Path('plots/PowerPack.drl').read_text(),re.M))
vias=items(board,'via')
for v in vias:
 xy=tuple(round(z,3) for z in one(v,'at'))
 assert drills[xy]>0;drills[xy]-=1
for fp in items(board,'footprint'):
 x,y,*ang=one(fp,'at');a=math.radians(-ang[0] if ang else 0)
 for p in items(fp,'pad'):
  if str(p[2])!='thru_hole':continue
  dx,dy=one(p,'at')[:2]
  xy=(round(x+dx*math.cos(a)-dy*math.sin(a),3),round(y+dy*math.cos(a)+dx*math.sin(a),3))
  assert drills[xy]>0,xy
  drills[xy]-=1
assert not any(drills.values())
print('PASS positions, packages, outline, Gerber set and drill coordinates including',len(vias),'vias')
nets=defaultdict(lambda:[0,0,0,0])
for s in items(board,'segment'):
 r=nets[one(s,'net')[0].strip('/')];l=math.dist(one(s,'start'),one(s,'end'))
 r[int(one(s,'layer')[0]=='B.Cu')]+=l
 r[2]+=0.01724*l/(35*one(s,'width')[0])
for v in vias:nets[one(v,'net')[0].strip('/')][3]+=1
with open('routes.csv','w') as f:
 w=csv.writer(f);w.writerow(['Net','front_mm','back_mm','trace_sum_ohm_20C','vias','length_sum_ps_at_6ps_mm'])
 for name,(top,back,r,n) in sorted(nets.items()):
  w.writerow([name,round(top,3),round(back,3),round(r,5),n,round((top+back)*6,1)])
positions={r['Ref']:r for r in pos}
for fp in items(board,'footprint'):
 ref=next(p[2] for p in items(fp,'property') if p[1]=='Reference')
 x,y,*rot=one(fp,'at')
 r=positions[ref]
 assert math.hypot(float(r['PosX'])-x,float(r['PosY'])+y)<.001,ref
 assert abs(math.remainder(float(r['Rot'])-(rot or [0])[0],360))<.001,ref
print('PASS all 106 placement coordinates and rotations match board')

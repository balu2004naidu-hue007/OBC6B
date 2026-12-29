"""Board-specific geometric screens, not a field solver or vendor DFM."""
import sexpdata as sx, math,csv,json,os,re
from pathlib import Path
from collections import defaultdict,Counter
os.chdir(Path(__file__).resolve().parents[1])
def items(n,k):return [x for x in n if type(x)==list and str(x[0])==k]
def one(n,k):return items(n,k)[0][1:]
board=sx.loads(Path('design/OBC6B.kicad_pcb').read_text())
bom={x['Reference']:x for x in csv.DictReader(open('BOM.csv'))}
pos=list(csv.DictReader(open('assembly/position.csv')))
assert len(bom)==95 and len(pos)==76 and {r['Ref'] for r in pos}=={k for k,row in bom.items() if row['Assembly']=='fit'}
assert bom['R18']['Assembly']=='DNP'
for p in pos:
 b=bom[p['Ref']]
 assert p['Package']==b['Footprint'].split(':')[1] and p['Side']=='top'
 assert math.dist([float(p['PosX']),-float(p['PosY'])],[float(b[k]) for k in ('X_mm','Y_mm')])<.001,p
for name,rows in [('SMD',[r for r in pos if not r['Ref'].startswith('J')]),('Headers',[r for r in pos if r['Ref'].startswith('J')])]:
 with open('assembly/'+name+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 print(name,len(rows))
job=json.load(open('plots/OBC6B-job.gbrjob'))
assert len(job['FilesAttributes'])==10 and job['GeneralSpecs']['LayerNumber']==4
for file in job['FilesAttributes']:
 s=Path('plots',file['Path']).read_text()
 assert s.strip().endswith('M02*') and 'TF.FileFunction' in s
edge=re.findall(r'X(-?\d+)Y(-?\d+)D0[12]',Path('plots/OBC6B-Edge_Cuts.gm1').read_text())
assert Counter(edge)==Counter({(x,y):2 for x in ['0','96000000'] for y in ['0','-96000000']})
drills=Counter((round(float(x),3),round(-float(y),3)) for x,y in re.findall(r'^X([\d.-]+)Y([\d.-]+)',Path('plots/OBC6B.drl').read_text(),re.M))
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
print('PASS positions, packages, DNP, outline, Gerber set and drill coordinates including',len(vias),'vias')
nets=defaultdict(lambda:[0,0,0,0])
for s in items(board,'segment'):
 r=nets[one(s,'net')[0].strip('/')];l=math.dist(one(s,'start'),one(s,'end'))
 r[int(one(s,'layer')[0]=='B.Cu')]+=l
 r[2]+=0.01724*l/(35*one(s,'width')[0])
for v in vias:nets[one(v,'net')[0].strip('/')][3]+=1
with open('checks/routes.csv','w') as f:
 w=csv.writer(f);w.writerow(['Net','front_mm','back_mm','trace_sum_ohm_20C','vias','length_sum_ps_at_6ps_mm'])
 for name,(top,back,r,n) in sorted(nets.items()):
  w.writerow([name,round(top,3),round(back,3),round(r,5),n,round((top+back)*6,1)])
print('CAN length difference mm',round(abs(sum(nets['CANH'][:2])-sum(nets['CANL'][:2])),3))
for pf in (50,100,150,200,250,300):
 print('4k7 rise estimate at',pf,'pF',round(.8473*4700*pf*.001),'ns')

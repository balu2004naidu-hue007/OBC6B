import re,csv,subprocess,tempfile,sexpdata as sx,shutil
from pathlib import Path
rows=list(csv.DictReader(open('Procurement-J.csv')))
def refs(p):return set(re.findall(r'%TO.C,([^*]+)',p.read_text()))
for board,d in [('Main','.'),('Pack','power'),('Bridge','bridge'),('Node','node')]:
 p=next(Path(d,'plots').glob('*.gtp'))
 fit={r['Ref'] for r in rows if r['Board']==board and r['Fit']=='1' and 'PinHeader' not in r['Package'] and '_THT' not in r['Package']}
 if board=='Main':
  pcb=sx.loads(Path('design/OBC6B.kicad_pcb').read_text())
  def keep(item):
   if not isinstance(item,list) or str(item[0])!='footprint':return True
   r=next(i[2] for i in item if isinstance(i,list) and str(i[0])=='property' and i[1]=='Reference')
   return r in fit
  with tempfile.TemporaryDirectory() as t:
   tmp=Path(t,'OBC6B.kicad_pcb')
   tmp.write_text(sx.dumps(list(filter(keep,pcb))))
   subprocess.run(['kicad-cli','pcb','export','gerbers','-l','F.Paste','-o',t+'/',str(tmp)],check=True)
   q=Path(t,p.name)
   assert refs(q)==fit,(refs(q)-fit,fit-refs(q))
   shutil.copyfile(q,p)
 print(board,len(fit),'SMD references. Extra',refs(p)-fit,'Missing',fit-refs(p))
 assert refs(p)==fit

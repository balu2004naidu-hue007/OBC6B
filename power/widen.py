import re,json,subprocess
from pathlib import Path
p=Path('PowerPack.kicad_pcb')
s=p.read_text()
reg=r'\(segment\n[^)]*\(start .*?\n\t\)'
power=[m for m in re.findall(reg,s,re.S) if re.search(r'\(net "/(5V|1V8|3V3|IN|GND)[AB]?"\)',m)]
print(len(power))
uid=lambda m:re.search(r'uuid "(.*?)"',m)[1]
width={uid(m):float(re.search(r'width (.*?)\)',m)[1]) for m in power}
def check():
 def change(m):
  if '(uuid "' not in m[0] or uid(m[0]) not in width:return m[0]
  return re.sub(r'width .*?\)','width '+str(width[uid(m[0])])+')',m[0])
 p.write_text(re.sub(reg,change,s,flags=re.S))
 subprocess.run(['kicad-cli','pcb','drc','--refill-zones','--all-track-errors','--format','json','-o','route-drc.json',str(p)],check=True,stdout=subprocess.DEVNULL)
 obj=json.load(open('route-drc.json'))
 issue=obj['violations']+obj['unconnected_items']
 print(len(issue),'issues')
 return {a['uuid'] for i in issue for a in i['items']}
for w in [.65,.45,.32,.24]:
 group={k for k in width if width[k]<.21}
 for k in group:width[k]=w
 bad=check()
 for k in bad&group:width[k]=.20
 print(w,len(group-bad))
assert not check()

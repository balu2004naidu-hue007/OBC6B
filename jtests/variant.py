import re,csv
from pathlib import Path
skip={'U4','U5','U6','J9','J10','J11','R7','R8','R9','R11','R12','R13','R14','R15','R16','C18','C25','C32'}
s=Path('design/OBC6B.kicad_sch')
lines=s.read_text().splitlines()
for i,l in enumerate(lines):
 if any(l.startswith('(symbol(lib_id "OBC:'+r+'")') for r in skip):lines[i]=l.replace('(dnp no)','(dnp yes)')
s.write_text('\n'.join(lines))
assert len(re.findall(r'\(dnp yes\)',s.read_text()))==len(skip)+1
p=Path('design/OBC6B.kicad_pcb')
pieces=p.read_text().split('\n\t(footprint "')
for i,fp in enumerate(pieces):
 if any('(property "Reference" "'+ref+'"' in fp for ref in skip):
  pieces[i]=re.sub(r'\(attr (smd|through_hole)\)',r'(attr \1 dnp)',fp)
p.write_text('\n\t(footprint "'.join(pieces))
assert len(re.findall(r'\(attr .* dnp\)',p.read_text()))==len(skip)+1
bom=list(csv.reader(open('BOM.csv')))
for row in bom:
 if row[0] in skip:row[-1]='DNP'
with open('BOM.csv','w') as f:csv.writer(f).writerows(bom)

from pathlib import Path
import json,itertools
p=Path('OBC6B-J-Twin.html');t=p.read_text();a,b=t.split('const runs=',1);s,c=b.split(',$=k=>',1);r=json.loads(s)
recs={k:[[sum(1 for _ in g),v] for v,g in itertools.groupby(data)] for k,data in r.items()}
p.write_text(a+'const records='+json.dumps(recs,separators=(',',':'))+',runs=Object.fromEntries(Object.entries(records).map(([k,v])=>[k,v.flatMap(([n,row])=>Array(n).fill(row))])),$=k=>'+c)

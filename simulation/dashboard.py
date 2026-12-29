from pathlib import Path
import os,json
os.chdir(Path(__file__).parent)
Path('../OBC6B-Lab.html').write_text(Path('template.html').read_text().replace('REPLAYS',Path('replay.json').read_text()).replace('TRACES',json.dumps(json.loads(Path('traces.json').read_text())|json.loads(Path('banks.json').read_text()))))
p=Path('../OBC6B-Lab.html')
packets=Path('../checks/telemetry.bin').read_bytes()
assert len(packets)==224
p.write_text(p.read_text().replace('MISSION_DATA',Path('mission.json').read_text()).replace('ARM_DATA',json.dumps([packets[i:i+14].hex() for i in range(0,len(packets),14)])))
p.write_text(p.read_text().replace('BUS_ROWS',Path('../checks/bus.json').read_text()))
p.write_text(p.read_text().replace('</html>','').replace('EXTRA_PANEL',Path('extra.html').read_text())+'\n<script>\n'+Path('extra.js').read_text().replace('PROFILE_DATA',Path('profiles.json').read_text())+'\n</script></html>\n')
import csv
trials=[[x[0]]+list(map(float,x[1:])) for x in list(csv.reader(open('regulator.csv')))[1:]]
guards=[json.loads(x.split('levels ')[1]) for x in Path('../checks/guard-arm.txt').read_text().splitlines() if 'levels ' in x]
assert len(trials)==144 and len(guards)==2
p.write_text(p.read_text().replace('TRIALS_G',json.dumps(trials)).replace('GUARD_G',json.dumps(guards)))

set -e
python3 build.py
kicad-cli sch export pdf OBC6B.kicad_sch -o ../Schematic.pdf
kicad-cli sch erc OBC6B.kicad_sch -o ../checks/erc.txt
kicad-cli sch export netlist --format kicadxml OBC6B.kicad_sch -o ../checks/net.xml
grep '^\[' ../checks/erc.txt|cut -d: -f1|sort|uniq -c

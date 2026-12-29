set -e
bash check.sh
/usr/bin/python3 board.py
kicad-cli pcb drc --schematic-parity OBC6B.kicad_pcb -o ../checks/placement.txt
grep '^\[' ../checks/placement.txt|cut -d: -f1|sort|uniq -c
head -30 ../checks/placement.txt

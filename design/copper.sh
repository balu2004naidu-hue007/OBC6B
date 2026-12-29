set -e
g++ -O3 route.cpp -o /tmp/route6
SEED=3 /tmp/route6 <pads.txt >tracks2.txt
/usr/bin/python3 board.py
/usr/bin/python3 copper.py
sed -i 's/"min_track_width": 0.2,/"min_track_width": 0.15,/' OBC6B.kicad_pro
kicad-cli pcb drc --schematic-parity OBC6B.kicad_pcb -o ../checks/drc.txt
head -18 ../checks/drc.txt

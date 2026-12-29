#!/bin/bash
set -eu
cd "$(dirname "$0")"
/usr/bin/python3 place.py
g++ -O3 router.cpp -o /tmp/obcHroute
/tmp/obcHroute <pads.txt >tracks2.txt
/usr/bin/python3 pour.py
kicad-cli pcb drc --refill-zones --schematic-parity --exit-code-violations PowerPack.kicad_pcb -o drc.txt

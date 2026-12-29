#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for pair in design/OBC6B power/PowerPack bridge/Bridge;do
 name=${pair#*/}
 kicad-cli sch erc --exit-code-violations "$pair.kicad_sch" -o "system/$name-erc.txt"
 kicad-cli pcb drc --refill-zones --schematic-parity --exit-code-violations "$pair.kicad_pcb" -o "system/$name-drc.txt"
done
python simulation/audit.py
python power/audit.py
python bridge/audit.py
python system/start.py
python system/check.py |tee system/check.log
bash firmware/build_i.sh
python firmware/capture_i.py
(cd system; python replay.py |tee replay.log; python spice.py |tee spice.log; python harness.py |tee harness.log)

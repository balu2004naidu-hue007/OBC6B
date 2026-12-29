#!/bin/bash
set -eu
cd "$(dirname "$0")"
p=design/OBC6B.kicad_pcb
s=design/OBC6B.kicad_sch
kicad-cli sch erc --exit-code-violations "$s" -o checks/erc.txt
kicad-cli pcb drc --refill-zones --schematic-parity --exit-code-violations "$p" -o checks/drc.txt
kicad-cli sch export pdf "$s" -o Schematic.pdf
kicad-cli pcb export pos --format csv --units mm --exclude-dnp "$p" -o assembly/position.csv
kicad-cli pcb export pdf --mode-single -l F.Fab,F.Silkscreen,Edge.Cuts --sketch-pads-on-fab-layers --crossout-DNP-footprints-on-fab-layers "$p" -o assembly/Top.pdf
kicad-cli pcb export pdf --mode-multipage -l F.Cu,In1.Cu,In2.Cu,B.Cu --cl Edge.Cuts "$p" -o assembly/Copper.pdf
kicad-cli pcb export gerbers -l F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,Edge.Cuts "$p" -o plots/
kicad-cli pcb export drill "$p" -o plots/
kicad-cli pcb export svg --mode-single --page-size-mode 2 --exclude-drawing-sheet -l F.Cu,F.Silkscreen,Edge.Cuts "$p" -o Board.svg
kicad-cli sch export netlist --format kicadxml "$s" -o checks/net.xml
python stencil.py

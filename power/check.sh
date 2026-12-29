#!/bin/bash
set -eu
cd "$(dirname "$0")"
kicad-cli sch export pdf PowerPack.kicad_sch -o PowerPack.pdf
kicad-cli sch export netlist --format kicadxml PowerPack.kicad_sch -o pack.xml
kicad-cli sch erc --exit-code-violations PowerPack.kicad_sch -o erc.txt

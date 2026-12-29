#!/bin/bash
set -eu
cd "$(dirname "$0")"
kicad-cli sch export pdf Bridge.kicad_sch -o Bridge.pdf
kicad-cli sch export netlist --format kicadxml Bridge.kicad_sch -o pack.xml
kicad-cli sch erc --exit-code-violations Bridge.kicad_sch -o erc.txt

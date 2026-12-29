#!/bin/bash
set -eu
cd "$(dirname "$0")"
kicad-cli sch export pdf Node.kicad_sch -o Node.pdf
kicad-cli sch export netlist --format kicadxml Node.kicad_sch -o pack.xml
kicad-cli sch erc --exit-code-violations Node.kicad_sch -o erc.txt

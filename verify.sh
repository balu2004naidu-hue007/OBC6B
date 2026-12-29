#!/bin/bash
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
kicad-cli version
kicad-cli sch erc --exit-code-violations design/OBC6B.kicad_sch -o "$tmp/erc.txt"
kicad-cli pcb drc --refill-zones --schematic-parity --exit-code-violations design/OBC6B.kicad_pcb -o "$tmp/drc.txt"
kicad-cli sch export netlist --format kicadxml design/OBC6B.kicad_sch -o checks/net.xml
gcc -std=c11 -Wall -Wextra -Werror simulation/test.c -o "$tmp/test"
"$tmp/test"
python3 simulation/check.py
for role in -DLANE -DVOTER -DBUS_IO;do gcc -std=gnu11 -Wall -Wextra -Werror -ffreestanding -fsyntax-only "$role" firmware/main.c;done
gcc -Wall -Wextra -Werror firmware/test.c -o "$tmp/protocol"
"$tmp/protocol"
gcc -Wall -Wextra -Werror firmware/replay.c -o "$tmp/replay"
"$tmp/replay" > simulation/replay.json
python3 simulation/banks.py
gcc -O2 -Wall -Wextra -Werror firmware/assurance.c -o "$tmp/assure"
"$tmp/assure"
gcc -O2 -Wall -Wextra -Werror firmware/guard_test.c -o "$tmp/guard"
"$tmp/guard"

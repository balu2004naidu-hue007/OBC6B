set -eu
cd "$(dirname "$0")"
python supervisor.py
yowasp-yosys -p 'read_rtlil top.il; synth_ice40 -top top -json top.json' > synthesis.log
yowasp-nextpnr-ice40 --up5k --package sg48 --json top.json --pcf ice.pcf --asc top.asc --freq 12 > timing.log 2>&1
yowasp-icepack top.asc supervisor.bin

set -eu
cd "$(dirname "$0")"
python formal.py
yowasp-yosys -p 'read_rtlil proof.il; prep -top miter -flatten; memory_map; opt; sat -seq 1 -set-def-inputs -prove bad 0 -verify' > proof.log
grep 'SUCCESS' proof.log

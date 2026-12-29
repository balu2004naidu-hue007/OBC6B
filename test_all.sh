#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bash export.sh
bash power/export.sh
python3 power/audit.py |tee power/audit.txt
python3 simulation/audit.py |tee checks/audit.txt
python3 simulation/envelope.py |tee checks/envelope.txt
bash verify.sh |tee checks/verification.txt
bash firmware/build.sh |tee checks/build.txt
python3 firmware/emulate.py |tee checks/arm.txt
python3 firmware/bus_test.py |tee checks/bus-test.txt
python3 firmware/recorder_test.py |tee checks/recorder.txt
python3 firmware/check_bus.py |tee checks/codec.txt
python3 firmware/decode.py checks/telemetry.bin > checks/telemetry.csv
bash verify_G.sh
python3 rtl/shield.py |tee rtl/test.txt
python3 simulation/dashboard.py
node simulation/test_lab.js |tee checks/lab.txt
python3 simulation/browser_test.py |tee checks/browser.txt
bash extensions.sh | tee checks/advanced.txt
python3 procurement.py

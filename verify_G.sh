#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bash power/check.sh
python3 simulation/regulators.py | tee checks/regulators.txt
python3 simulation/startup.py | tee checks/startup.txt
python3 firmware/guard_arm.py | tee checks/guard-arm.txt

#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/jtests" "$tmp/evidence"
cp jtests/{mission.py,twin.html,compact.py} "$tmp/jtests/"
cp budget.py "$tmp/"
mkdir "$tmp/simulation"
cp simulation/regulated.json "$tmp/simulation/"
(cd "$tmp/jtests" && python3 mission.py && python3 compact.py)
cmp "$tmp/OBC6B-J-Twin.html" OBC6B-J-Twin.html
cmp "$tmp/jtests/mission.json" jtests/mission.json
(cd "$tmp" && python3 budget.py)
cmp "$tmp/evidence/power.csv" evidence/power.csv
python3 jtests/independent_check.py

set -eu
exe=$(mktemp)
trap 'rm -f "$exe"' EXIT
cc -O2 simulation/upsets.c -o "$exe"
"$exe" > simulation/upsets.csv
cat simulation/upsets.csv
python3 simulation/advanced.py

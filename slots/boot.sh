set -eu
cd "$(dirname "$0")"
python - <<'PY' > manifest.h
from pathlib import Path
import zlib
for k in 'AB':
 b=Path('lane'+k+'.bin').read_bytes()
 print('#define',k+'SIZE',len(b));print('#define',k+'CRC',hex(zlib.crc32(b))+'u')
PY
sed 's/LENGTH = 128K/LENGTH = 12K/' ../firmware/link.ld > loader.ld
python -m ziglang cc -target thumb-freestanding-eabi -mcpu=cortex_m4 -mthumb -Oz -ffreestanding -nostdlib -fno-stack-protector -fno-unwind-tables -Wl,-e,reset -Tloader.ld boot.c -o loader.elf
python -m ziglang objcopy -O binary loader.elf loader.bin
python emulate.py

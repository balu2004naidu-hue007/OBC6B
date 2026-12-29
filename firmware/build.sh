#!/bin/bash
set -eu
cd "$(dirname "$0")"
for role in lane voter bus_io recorder;do
 python3 -m ziglang cc -target thumb-freestanding-eabi -mcpu=cortex_m4 -mthumb -Oz -g -ffreestanding -nostdlib -fno-stack-protector -fno-unwind-tables -std=gnu11 -Wall -Wextra -Werror -Wl,-e,reset -Tlink.ld -D${role^^} main.c -o "$role.elf"
 python3 -m ziglang objcopy -O binary "$role.elf" "$role.bin"
 readelf -h "$role.elf" |grep -E 'Machine|Entry point'
 wc -c "$role.bin"
done

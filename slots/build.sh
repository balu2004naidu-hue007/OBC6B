set -eu
cd "$(dirname "$0")"
for x in A B; do
 origin=0x08004000
 if [ "$x" = B ];then origin=0x08012000;fi
 sed "s/0x08000000, LENGTH = 128K/$origin, LENGTH = 56K/" ../firmware/link.ld > "$x.ld"
 python3 -m ziglang cc -target thumb-freestanding-eabi -mcpu=cortex_m4 -mthumb -Oz -ffreestanding -nostdlib -fno-stack-protector -fno-unwind-tables -Wl,-e,reset -T"$x.ld" ../firmware/main.c -o lane$x.elf
 python3 -m ziglang objcopy -O binary lane$x.elf lane$x.bin
done
cc -Wall -O2 boot_test.c -o /tmp/obc6bslot
/tmp/obc6bslot

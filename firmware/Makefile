CC = arm-none-eabi-gcc
FLAGS = -mcpu=cortex-m4 -mthumb -Os -g -ffreestanding -nostartfiles -std=gnu11 -Wall -Wextra -Tlink.ld --specs=nosys.specs
all: lane.elf voter.elf bus_io.elf recorder.elf
lane.elf: main.c guard.h mission.h spi.h core.h ../simulation/obc.h link.ld
	$(CC) $(FLAGS) main.c -o $@
voter.elf: main.c guard.h mission.h spi.h core.h ../simulation/obc.h link.ld
	$(CC) $(FLAGS) -DVOTER main.c -o $@
bus_io.elf: main.c guard.h buses.h mission.h spi.h core.h ../simulation/obc.h link.ld
	$(CC) $(FLAGS) -DBUS_IO main.c -o $@
recorder.elf: main.c journal.h buses.h mission.h spi.h core.h ../simulation/obc.h link.ld
	$(CC) $(FLAGS) -DRECORDER main.c -o $@

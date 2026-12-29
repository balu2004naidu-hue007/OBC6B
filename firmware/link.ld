ENTRY(reset)
MEMORY {
 FLASH (rx) : ORIGIN = 0x08000000, LENGTH = 128K
 RAM (rw) : ORIGIN = 0x20000000, LENGTH = 16K
}
SECTIONS {
 .text : { KEEP(*(.vectors)) *(.text*) *(.rodata*) } > FLASH
 .data : { *(.data*) } > RAM
 ASSERT(SIZEOF(.data)==0, "Add data startup before introducing initialized globals")
 .bss (NOLOAD) : { . = ALIGN(4); _bss = .; *(.bss*) *(COMMON) . = ALIGN(4); _end = .; } > RAM
 ASSERT(_end <= 0x20003000, "Stack reserve")
}

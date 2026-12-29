# OBC6B • Release H bus demonstration

This release uses the Revision E board and Revision C signal mapping. Start with panel 04 in OBC6B-Lab.html. Steps 02 and 03 show a sequence rollover followed by a duplicate. Compare 08 and 14. A stuck input bus forces hold, while a failed telemetry channel leaves the local decision available. The output is an advisory payload level. No physical actuator is driven.

## Firmware selection

| Image in firmware/ | Processor | Function |
|---|---|---|
| lane.bin | U4, U5 and U6 | Compute proposed activity and send protected reply |
| voter.bin | U7 offline option | Generates an internal profile, records events and sends SPI telemetry |
| bus_io.bin | U7 bus option | Requires external EPS data and sends SPI plus classical CAN telemetry |

Choose one U7 image. Each BIN also has an ELF with debug information. All images are unflashed engineering builds. See REPORT.md for the remaining release gates. The bus demonstration does not require connecting to a live spacecraft system.

## J15 power input

J15 carries PB6 SCL, PB7 SDA and return. Use an independently powered 3.3 V I²C target with common ground. The 7-bit address 0x2A and message format are original bench conventions. No specific commercial power controller was specified. The controller uses a four-byte master read, no register address and automatic stop. HSI16 is the default peripheral source through PCLK1. TIMINGR 0x1042232F aims below 100 kHz. Check bus capacitance, setup times and line rise time before connection.

| Byte | Content |
|---|---|
| 0–1 | Unsigned little-endian sample counter |
| 2 | Bits 0–6 reserve from 0 to 100, bit 7 eclipse |
| 3 | CRC-8 of the first three bytes, polynomial 0x07, initial zero, no reflection or final XOR |

Generate a test reply with `python3 firmware/bench.py eps 0 81`. The four bytes are `00 00 51 b0`. Increment the counter for each fresh acquisition. After the first accepted packet, the forward modular difference must lie in 1–32767. The 65535 to 0 rollover is valid. A target restart may require supervised resynchronization. A changing counter cannot establish the physical accuracy or age of a reading. Do not substitute an arbitrary target device at the same address.

Invalid reads use marker 127 for that epoch and reset the release streak. The voter never substitutes the offline profile in bus mode. A 2 ms polling deadline bounds the read. Resetting I²C locally cannot free a physically stuck target. Inspect eps_status and eps_rejected via SWD. Status codes 0 through 6 mean accepted, NACK, line or length error, timeout, CRC mismatch, old sequence and range error.

## J13 telemetry

J13 carries CANH, CANL and return. Use an isolated bench network with correct end termination and another active node to acknowledge. R18 is optional and applies only at a bus end. The controller requests classical CAN, standard ID 0x321, 8 data bytes and 500 kbit/s from 8 MHz external bypass using 16 nominal time quanta. The node only sends diagnostics. There is no CAN command handler.

| Byte | Content |
|---|---|
| 0–1 | Local epoch, low byte first |
| 2 | Input sample or invalid marker |
| 3–4 | Authorized level and decision reason from REPORT.md |
| 5 | Rail mask in bits 0–2 and blocked lanes in bits 4–6 |
| 6 | I²C status |
| 7 | Application CRC-8 of bytes 0–6 |

Decode using `python3 firmware/bench.py can 0100510300070016`. The expected result is epoch 1, sample 81, level 3, reason 0, rail mask 7, no isolation and accepted input. The decoder assumes the caller filtered the CAN ID. The application CRC detects accidental errors and provides no authentication.

Automatic CAN retry is disabled. An expired request triggers cancellation after approximately 2 ms. A cancellation request does not guarantee the frame was never delivered. Inspect can_status and can_dropped via SWD. Codes 0 through 5 indicate reported completion, startup unavailable, FIFO full, bus-off, cancellation observed and timeout. Cancellation alone does not establish the cause. A real bus-off may require supervised reinitialization. There is no autonomous bus-off recovery. A missing HSE at initialization disables CAN until restart.

## Test scope

Run `bash test_all.sh` with the dependencies in REPORT.md. firmware/bus_test.py models register responses and checks outgoing message RAM against the decision log. It runs the compiled voter, uses its GPIO waveform to execute the three lane images, then feeds the recorded serial replies back to the voter. checks/bus.csv and checks/bus.json record requested bytes, including requests that timed out or were cancelled. These are simulated controller events. They do not establish differential waveforms, CAN arbitration, physical acknowledgement, electrical clock margins, or recovery of real devices. The missing-clock run also withholds lane replies. The bus-off flag is injected for one step, then cleared by the model.

The 3.121 W estimate remains a preliminary budget. The bus image has no measured current data. The 96% supply stress failures remain open. No fabrication, hardware certification or full hosted Agent EDA run is claimed.

### Register sources reviewed

- STMicroelectronics CMSIS device header, stm32g431xx.h, Git blob e1794444a40b55c7717ff8483d7946ba3d18a11b
- STMicroelectronics STM32G4 HAL FDCAN driver, Git blob 809275117de00ce13ed2cc297b8cb8dfc4a5335f
- STMicroelectronics GPIO extension header, Git blob e1513a213383adb7b5825f25e47a4bff57ab865d
- STMicroelectronics RCC extension header, Git blob d50f4e57e7138b4e3f8f2eeb8ef12204d156d810
- https://www.st.com/resource/en/datasheet/stm32g431rb.pdf

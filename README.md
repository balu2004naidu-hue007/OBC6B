# OBC6B · Fault-tolerant CubeSat onboard computer

**Balaji Naidu V** · Revision 2 · KiCad · STM32G431 · iCE40UP5K

OBC6B is a four-board computer design for studying how a CubeSat can keep making decisions when a processor fails. Three STM32 microcontrollers respond to the same request. An FPGA compares their replies, reports an advisory command and controls power to each processor.

**Project status** — The design has undergone simulation, firmware emulation and automated PCB checks. Physical validation, peak power measurements and flight qualification remain open.

[Run the mission replay](https://balu2004naidu-hue007.github.io/OBC6B-J-Twin.html) · [Explore the boards in 3D](https://balu2004naidu-hue007.github.io/Board-Explorer.html) · [View schematics](OBC6B-J-Schematics.pdf) · [Engineering portfolio](https://balu2004naidu-hue007.github.io/)

## Revision 2

[Watch the narrated workflow](OBC6B-Revision2.mp4) · [Read the design review](OBC6B-Revision2.pdf) · [Download the complete project](OBC6B-Revision2.zip)

The archive contains the original Release J files and the new work under `R2/`. Release J remains the fabrication baseline. The two alternative bridge layouts and the capacitor test fixture are experimental designs.

| Engineering question | Result |
|---|---|
| Do the two connectivity checks agree? | The Agent-EDA schematic parser and PCB preprocessor agreed on 926 connected pin assignments across four boards. |
| Does changing the bridge placement affect routing? | LineExplore completed all 24 nets in both variants. The new placement required silkscreen cleanup. Harness fit remains untested. |
| How long can the supply tolerate a break? | At 180 mA, the modeled lane voltage stayed above 3.135 V through 40 µs. At 220 mA it fell below the limit at 40 µs. At 320 mA it failed even at 5 µs. |

For the simulation inputs, open `R2/rail/` in the archive. Run `R2/analysis.py` with libngspice and Agent-EDA's tools directory on PYTHONPATH. The walkthrough uses a custom dashboard to show the checks and results with synthetic narration.

## How fault recovery works

```mermaid
flowchart TD
 A[Shared request] --> B[Three STM32 lanes]
 B --> C[FPGA majority voter]
 D[EPS telemetry] --> C
 C --> E[Advisory output]
 C --> F[Lane power switches]
 F --> B
```

The main controller (U7) sends a shared request. The FPGA reads each reply directly. After three disagreements, the supervisor switches off the dissenting processor for 20 ms. The processor must return four matching replies before it can rejoin the vote.

**Try two failure cases.** In the mission replay, select an isolated fault and choose **Jump to event**. Compare the commanded level with the expected level. Repeat with the shared false input. A majority can mask one wrong reply, but all three processors can agree on a bad input.

## Verification results

| Test | Result | Evidence |
|---|---|---|
| 90-day behavioral simulation | 7,776,000 decisions, 34,561 holds, 8,640 simulated power cycles and zero incorrect nonzero commands. This campaign excluded the shared false input. | [Mission log](jtests/mission.log) |
| Shared false input | 50 incorrect nonzero commands in 50 affected seconds | [Separate fault scenario](jtests/mission.log) |
| 256-byte ECC store | 3,328 single-bit errors corrected and 19,968 double-bit errors detected | [ECC log](jtests/store_test.log) |
| FPGA timing | Estimated 33.20 MHz after routing against a 12 MHz target | [Timing report](jtests/timing.log) |
| PCB design | All four boards passed the configured electrical and layout checks | [KiCad reports](evidence/) |
| Power model | The proposed load reached 3.713 W in the worst modeled case. Under higher load the processor supply fell to 3.061 V, below the 3.135 V design floor. | [Power sweep](evidence/power.csv) |

The mission simulation models one decision per second. It cannot establish continuous RTL behavior or radiation tolerance. The ECC tests cover the dedicated store only.

## Hardware

| Board | Function | Fitted components |
|---|---|---:|
| [Motherboard](design/) | Shared requests, power selection and CAN, SPI and I²C interfaces | 76 |
| [PowerPack](power/) | Redundant 5 V, 3.3 V and 1.8 V converters | 106 |
| [Bridge](bridge/) | Converter enables, electrical power system (EPS) telemetry and advisory output | 35 |
| [Node](node/) | FPGA voting, three processors and switched power | 70 |

Keep all four board folders together so KiCad can resolve local libraries. See the [parts list](Procurement-J.csv), [wiring map](Wiring-J.csv), [fabrication archives](fabrication/) and [hardware review](HARDWARE.md). The root `plots/` and `assembly/` folders belong to the motherboard. Each other board has its own folders.

### Integration limits

The motherboard omits the former U4–U6 lanes. Node J7 requires a custom harness using unpopulated R11 pin 1 and R14–R16 pin 2 on the motherboard. Node J8 uses the main 3.3 V rail. The new processor switches share that upstream rail. They cannot guarantee containment of a hard short or I/O backfeed. Check cable signal integrity, strain relief, return paths, switched-rail loss, partial power and firmware timing. Node uses six layers, 0.15 mm nominal clearance and 0.25 mm via drills. The FPGA ground-pad via needs an approved filled and capped process. Verify skipped KiCad rules, mask, paste, drill and stackup constraints with a manufacturer.

Node J5 requires always-on 3.3 V, 1.2 V and 2.5 V logic supplies. Node J6 exposes volatile SPI configuration. External configuration is required after loss of power. Verify startup ordering and logic levels before any build. Bridge J5 now takes EPS telemetry, never the old motherboard J14 connection. Bridge J6 takes READY and SETTLE. Bridge J7 reports advisory output. External power protection must remain active even if the FPGA stops.

### Power supervision

The EPS must supply mode-0 SPI packets of E1 hex, total milliwatts high byte, low byte and CRC-8 polynomial 07 initialized to zero. A report of 4,800 mW or more latches all converter inhibits until reconfiguration. Invalid or missing data cancels the permit, with a 200 ms timeout. A 110 ms settling interval qualifies each step. These controls cannot guarantee a 5 W peak. The external EPS needs an independent limiter and must measure all auxiliary inputs.

## Reproduce the checks

Run `bash verify-release.sh` from the root for a standalone Linux check using Python 3, Bash and coreutils. It verifies the manifest and rebuilds the power sweep and replay in a temporary directory. The separate independent-reference study uses the simulator’s expected command as an ideal second source. It vetoed all 50 wrong commands in that scenario. Real independent sensing, source freshness checks and a hardware veto are still required. Correlated errors can still pass.

**Power acceptance** — Keep the 320 mA stress case outside the proposed operating envelope. Confirm cable and switch losses and measure at each processor before increasing the load. The simulator cannot substitute for those measurements.

The toolchain includes KiCad 10.0.8, Python, sexpdata, pypdf, Amaranth 0.5.10, YoWASP Yosys, nextpnr-ice40, Zig 0.14.1, GCC and Unicorn. The standalone Agent EDA library finder supported symbol discovery.

Run these commands from the repository root in a working copy. Some scripts regenerate artifacts.

```bash
sha256sum -c SHA256SUMS
python jtests/release.py
python budget.py
cd jtests
bash build.sh
bash prove.sh
python test.py
python store_test.py
python mission.py
python compact.py
```

The single-step formal proof covers whole-command voting, one corrupted internal voter and output inhibition. It does not establish temporal correctness or independence after mapping. UART tests use scaled clocks and synthetic frames.

### Boot recovery

From the repository root, run `cd slots && bash build.sh && bash boot.sh`. The experimental loader reserves 16 KiB followed by two 56 KiB slots containing separately linked builds of the same lane firmware.

A checked RAM mailbox selects trial or confirmed B. An unconfirmed warm reset returns to A. A lost mailbox selects the newest valid external confirmation record, defaulting to A when neither page is valid. Confirmation requires an external supervisor or debugger. The checksum tests corruption only. There is no autonomous flash update service, authentication or hardware flash trial. Do not combine a single-image lane build and the loader at the same address. The baseline U7 voter issues requests and retains its own software checks. The applications and loader were tested separately.

[KiCad library licensing](https://www.kicad.org/libraries/license/)

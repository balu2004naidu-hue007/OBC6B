# OBC6B • Release J • Balaji Naidu V

[**Run a simulated orbit ↗**](https://balu2004naidu-hue007.github.io/OBC6B-J-Twin.html) · [Engineering portfolio](https://balu2004naidu-hue007.github.io/)

Compare an isolated lane failure with the common-input fault. Voting masks one dissenting reply, but three processors can agree on the same bad input.

[Explore the four boards](https://balu2004naidu-hue007.github.io/Board-Explorer.html) · [Schematics](OBC6B-J-Schematics.pdf) · [Mission results](jtests/mission.log) · [Build limitations](HARDWARE.md)

```mermaid
flowchart TD
 A[Shared request] --> B[Three STM32 lanes]
 B --> C[FPGA majority voter]
 D[EPS telemetry] --> C
 C --> E[Advisory output]
 C --> F[Lane power switches]
 F --> B
```

This four-board OpenEDA 6B design is ready for engineering review. The FPGA receives all three lane replies directly. U7 still issues the shared request. External EPS logic and the common input remain dependencies. No hardware was tested. No manufacturing or competition submission was made.

## Start here

Read SUBMISSION.md and HARDWARE.md first. Use fabrication for stencil-corrected board archives. The audit in evidence supersedes earlier baseline results.

Open OBC6B-J-Schematics.pdf, Board-Explorer.html and OBC6B-J-Twin.html. The latter replays six synthetic scenarios. Use the jump button and compare the commanded level with the expected level. The shared false-input scenario produced 50 wrong nonzero commands in 50 seconds. The separate 90-day run excludes that fault. Its 7,776,000 one-second decisions included 34,561 holds and 8,640 simulated lane power cycles with zero wrong nonzero commands. This is a behavioral model, not radiation qualification or continuous RTL simulation.

## Integration

Keep design/, power/, bridge/ and node/ together for the local KiCad libraries. Use each board's own plots/ and assembly/ folders, with the root folders belonging to the motherboard. Use only Procurement-J.csv and Wiring-J.csv for this revision. The four fitted counts are 76, 106, 35 and 70. The older baseline work in history/ is reference only. Earlier power and SPI results do not qualify the changed harness or new board. The four-board design has no verified spacecraft envelope.

The motherboard omits the former U4–U6 lanes. Node J7 requires a custom harness using unpopulated R11 pin 1 and R14–R16 pin 2 on the motherboard. Node J8 uses the main 3.3 V rail. The new processor switches share that upstream rail. They cannot guarantee containment of a hard short or I/O backfeed. Check cable signal integrity, strain relief, return paths, switched-rail loss, partial power and firmware timing. Node uses six layers, 0.15 mm nominal clearance and 0.25 mm via drills. The FPGA ground-pad via needs an approved filled and capped process. Verify skipped KiCad rules, mask, paste, drill and stackup constraints with a manufacturer.

Node J5 requires always-on 3.3 V, 1.2 V and 2.5 V logic supplies. Node J6 exposes volatile SPI configuration. External configuration is required after loss of power. Verify startup ordering and logic levels before any build. Bridge J5 now takes EPS telemetry, never the old motherboard J14 connection. Bridge J6 takes READY and SETTLE. Bridge J7 reports advisory output. External power protection must remain active even if the FPGA stops.

## Tests and boundaries

The EPS must supply mode-0 SPI packets of E1 hex, total milliwatts high byte, low byte and CRC-8 polynomial 07 initialized to zero. A report of 4,800 mW or more latches all converter inhibits until reconfiguration. Invalid or missing data cancels the permit, with a 200 ms timeout. A 110 ms settling interval qualifies each step. These controls cannot guarantee a 5 W peak. The external EPS needs an independent limiter and must measure all auxiliary inputs. Release I's 4.618 W estimate cannot be reused as evidence for J.

jtests/ contains the FPGA target, mapped design and pin map. Run bash build.sh there for the UP5K SG48 and 12 MHz clock, then bash prove.sh, python test.py and python store_test.py. The single-step SAT proof checks whole-command majority, one corrupted internal voter and inhibit behavior. It does not prove independence after mapping or temporal correctness. UART tests scale clocks and use synthetic frames. Three disagreements trigger a 20 ms power cycle and four matching probation replies. The ECC scan store holds 256 bytes. Its tests cover all addresses and one- and two-bit read masks. It does not protect all MCU state.

Run python mission.py then python compact.py from jtests/ for the replay. From the package root run python jtests/release.py to check FPGA assignments and harness maps. Release tools include KiCad 10.0.8, Python, sexpdata, pypdf, Amaranth 0.5.10, YoWASP Yosys and nextpnr-ice40, Zig 0.14.1, GCC and Unicorn. The stand-alone Agent EDA finder was used for the baseline and Node symbol searches. No hosted Agent EDA run is claimed.

slots/ contains an experimental loader and two separately linked builds of the same lane source. Run bash build.sh then bash boot.sh there. The loader reserves 16 KiB followed by two 56 KiB slots. A checked RAM mailbox selects trial or confirmed B. An unconfirmed warm reset returns to A. A lost mailbox selects the newest valid external confirmation record, defaulting to A when neither page is valid. Confirmation requires an external supervisor or debugger. The checksum tests corruption only. There is no autonomous flash update service, authentication or hardware flash trial. Do not combine a single-image lane build and the loader at the same address. The baseline U7 voter issues requests and retains its own software checks. The applications and loader were tested separately.

## References

[Challenge brief](https://docs.google.com/document/d/1ZyKogjsJq3TNxYKat9i6mNu3bxirSRMRllNPHhHFs7k/edit?usp=sharing) · [TI TPS22919](https://www.ti.com/lit/ds/symlink/tps22919.pdf) · [iCE40 hardware checklist](https://git.xobs.io/xobs/tomu-fpga/raw/branch/master/reference/FPGA-TN-1252-iCE40HardwareChecklist.pdf) · [KiCad library license](https://www.kicad.org/libraries/license/)

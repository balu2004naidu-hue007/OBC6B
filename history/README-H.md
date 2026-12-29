# OBC6B | Fault-tolerant CubeSat onboard computer
OpenEDA Challenge · Space Electronics · second problem · Release H software · Rev E motherboard and H power pack · engineering review

Open Schematic.pdf at 200–400% for the electrical design. Open design/OBC6B.kicad_pro in KiCad 10 for the editable schematic and four-layer board. Keep the local library folders and tables beside the project. Board.svg shows front copper and silkscreen only. BOM.csv lists 95 references including one optional resistor. The plots folder contains review Gerbers and Excellon drills. Do not order this board pending the closure tests below.

[Organizer's problem statement](https://docs.google.com/document/d/1ZyKogjsJq3TNxYKat9i6mNu3bxirSRMRllNPHhHFs7k/edit?usp=sharing) • Section 6, second bullet. The published task requests a schematic. Placement, routing and functional models are supplementary. Confirm the final submission format with the organizer.

Read REVIEW.md first. Release H pairs the revision E motherboard with power/PowerPack.kicad_sch. Use both schematic sheets together. The new ARM firmware uses a four-byte request. Program all roles from the same release. Do not mix firmware or power budgets across revisions. Start with BUS-GUIDE.md and REPORT.md and open OBC6B-Lab.html locally for the interactive demonstration. See checks/verification.txt for the combined test log. Run node simulation/test_lab.js for the JavaScript checks.

## Design and evidence

| Target | Implementation | Evidence and limits |
|---|---|---|
| 6–12 V DC | J1 pin 1 positive, pin 2 ground. F1 and F2 split the feed into two independent fused branches. | Assumes a regulated, protected spacecraft EPS. Shared connector, source and return. No reverse connection or surge protection on this board. Verify the 5 V channel's dropout at 6 V after wiring and fuse losses. |
| Redundant rails | Six external TPSM365R6FRDNR channels, one per branch per rail. U1–U3 TPS2116 select the higher input with both branches powered. | Redundant converters. Each multiplexer and downstream rail is shared. A failed-short load, overvoltage or selector fault can defeat redundancy. |
| Triple modular redundancy | U4, U5 and U6 run the same computation. U7 issues a common epoch trigger and votes on three independent serial replies. | C tests cover one incorrect or absent reply. No hardware isolation for a lane shorting the shared 3.3 V plane. U7, its clock and shared buses are single points of failure. |
| ECC memory | STM32G431 internal flash with ECC. For selected RAM bytes the portable C code uses extended Hamming (13,8) with correction and writeback. | Only encoded bytes have software protection. Ordinary SRAM and CPU registers remain exposed. No separate hardware ECC RAM. Confirm this interpretation with the organizer if dedicated ECC RAM is expected. |
| CAN, SPI, I²C | U7 has pins assigned to all three ports. U8 provides the physical CAN interface. | Pin connectivity checked. Signal timing, bus errors and physical transceiver behavior have not been tested. |
| ≤5 W | Design allocation below, including auxiliary loads | 4.018 W revised steady-state estimate. No hardware power cutoff, no measured maximum. |

## Power design

J3–J8 mate with the matching external regulator ports on the power schematic. Pin 1 is open, 2 is fused input, 3 ground and 4 regulated return. C150 and C151 are external polarized reservoirs. J10 through J15 on the separate power sheet are EPS inhibit ports. See REVIEW.md for the external power contract. Do not substitute earlier converters.

U1–U3 have MODE and PR1 grounded for automatic higher-input operation per TPS2116 section 7.6.1. The former A divider could transfer too late on 1.8 V. This revision removes its threshold dependency. Either branch can win. R1, R3 and R5 pull open-drain ST1–3 to 3.3 V. U7 PB0–2 sample them in rail order. Low indicates IN1 is not in use. High cannot establish good voltage. Test near-equal inputs for chatter, recovery and reverse current.

The 47 µF nominal banks are C9/C44/C45 on 5 V, C10/C42/C43/C46–49 on 3.3 V and C11/C50/C51 on 1.8 V. Totals are 141, 329 and 141 µF. Qualify effective capacitance over bias, temperature, aging and tolerance. See REPORT.md for limits and inrush checks.

| Rail | Allocated total current | Nominal power |
|---|---:|---:|
| 5 V | 120 mA auxiliary | 0.600 W |
| 3.3 V | 320 mA including four MCUs, transceiver, oscillator and auxiliary | 1.056 W |
| 1.8 V | 80 mA auxiliary | 0.144 W |

The older baseline calculation sweeps five input voltages, three assumed efficiencies and nine source states. It assumes +4% voltage, 0.1 Ω path resistance, 1 mA quiescent per module, and 150 mW other losses. Worst case uses 12 V and 65% efficiency. The 135 rows are budgeting scenarios. The script assigns the expected source for each loss and does not simulate switchover. The 5 W requirement is unverified at startup, inrush, actual maximum duty, temperature extremes and faults.

## Signals and operation

* J2 pins 1–6 carry 5 V, GND, 1.8 V, GND, 3.3 V, GND. No external backfeed.
* J9–J12 expose VTref, SWDIO, GND, SWCLK and reset for A, B, C and voter. Use 3.3 V logic. VTref is sense only.
* J13 pins 1–3 carry CANH, CANL, GND. U7 PA11/PA12 feed U8. Fit R18 only if this node terminates the bus. Use classical CAN. Y1 supplies 8 MHz to PF0 for optional HSE bypass. U4–U6 use their internal clocks.
* J14 exposes active-low CS, SCK, GND, MOSI, MISO, GND on the SPI1 port. J15 exposes SCL, SDA and GND with 4.7 kΩ pull-ups. Check rise time against harness capacitance.
* U7 PA0 triggers lane PA0 through 1 kΩ resistors. Each lane sends one result on PA2 through 330 Ω to a dedicated voter input (PA10, PA3 and PB11). Collect at most one validated reply per lane per epoch. Reject late frames. Require two matching decoded values. Withhold output if no quorum exists.
* The firmware/ bench source distributes a 16-bit epoch and simulated reserve/eclipse byte over PA0. It uses HSI16 on all four MCUs. The bus_io variant uses Y1 for CAN. The C decision logic was host-tested. The ARM images were built and emulated. They have never run on physical hardware. The voter transmits a 14-byte trace on J14 using software SPI. The optional bus_io voter uses a custom I²C power input and sends classical CAN telemetry. See BUS-GUIDE.md for protocol and limitations.

## Verification and release limits

KiCad 10.0.8 produced zero reported ERC and final DRC violations, zero unconnected pads and zero schematic parity differences. See checks/erc.txt and checks/drc.txt, including the checks ignored by KiCad defaults. The placement report records the intentionally unrouted intermediate stage. Electrical pin types are simplified in the custom symbols. Exported netlist checks cover named wiring and power paths. CAD rules cannot establish datasheet compliance or successful operation.

The 96 × 96 mm outline is provisional. Front and back carry signals. Inner 1 is GND and inner 2 is 3.3 V. Routing uses 0.17, 0.24, 0.32 and 0.45 mm traces, 0.6/0.3 mm vias and a 0.15 mm minimum track rule. Confirm stackup, signal return paths, decoupling loops, bypass placement, track current capacity, mechanical mounting, clearances, environmental constraints and any required CubeSat connector standard. No mounting pattern or flight connector has been specified. No radiation, thermal-vacuum, EMC, vibration, board-level SPICE or hardware qualification has been performed.

Run bash verify.sh from this folder on Linux with KiCad 10, Python 3, GCC and libngspice.so.0. It checks the delivered CAD, exports the netlist again and runs the C and Python tests. The C tests cover each 8-bit value, single-bit correction and double-bit detection across 13 bits, three possible lane substitutions, missing replies, stale responses, loss of agreement and recovery. More than two codeword faults and two correlated wrong lanes can cause silent errors. Test details are in checks/ and simulation/.

Treat design/OBC6B.kicad_pcb as authoritative. The older layout generators reproduce the Rev C basis only. Use the top-level export.sh for E outputs. The exported 94 placements include 79 SMD parts and 15 headers. Check pick-and-place origin and rotations against the assembly house. The routed pack is in power/PowerPack.kicad_pro. Its own plots and assembly files are under power/.

## Tool provenance and component references

Hardware references for Release H include https://www.ti.com/lit/ds/symlink/tpsm365r6.pdf (Tables 5-1, 7-1 and 7-6 and electrical characteristics) and ST RM0440 section on flash ECC. The TPSM365R6FRDNR adjustable FPWM version is required.

The official Agent EDA standalone KiCad library finder performed the candidate searches recorded in checks/agent-eda.json. Its four Python files were checked against the upstream Git blob IDs. The hosted model and full Agent EDA session were unavailable. Local Python generated the project-specific embedded symbols, connectivity and placement. A separate C++ grid router produced copper paths. KiCad's pcbnew filled zones and KiCad CLI performed exports and checks. No Agent EDA hosted session or routing log is claimed.

- https://github.com/boltzeda/agent_eda/tree/main/tools/kicad_library_finder
- https://www.st.com/resource/en/datasheet/stm32g431cb.pdf
- https://www.st.com/resource/en/reference_manual/dm00355726-stm32g4-series-reference-manual-stmicroelectronics.pdf
- https://www.ti.com/lit/ds/symlink/tps2116.pdf
- https://www.ti.com/lit/ds/symlink/sn65hvd230.pdf
- https://www.pololu.com/product/2840
- Local footprint files from the KiCad library team, CC BY-SA 4.0 with the KiCad library exception. https://www.kicad.org/libraries/license/

## Release H build
Run bash test_all.sh from this directory in a disposable Linux copy. Dependencies used here include KiCad CLI 10.0.8, GCC, libngspice.so.0, Node.js, Python 3.12 with sexpdata, ziglang 0.14.1, pyelftools, unicorn 2.1.4, Playwright and Chromium. Set CHROMIUM to the browser executable if needed. Use the top-level export.sh for fabrication review plots. Earlier placement-only results are historical. The optional recorder uses external memory and writes addresses 0–47. Read REVIEW.md before trying it. Do not combine images from different releases.

## Engineering evidence
Open OBC6B-Schematics.pdf for both drawings. The motherboard and pack use separate reference namespaces. J3 to J8 pair one to one. Power-sheet J10 to J15 must connect to an external sequencer, never to identically numbered motherboard interfaces. Both boards are routed. Parts, precharge, power and test conditions are given in REVIEW.md. C150/C151 store appreciable energy. The precharge and safe discharge implementation, external protection and thermal review must be resolved by a qualified hardware team before energizing anything.

Panels 03 and 05 and the older simulations document baseline cases. Current modeled limits are in simulation/regulator.csv, sensitivity.csv, budget_G.csv and startup.csv. The limits are conditional on the source terminals meeting their specified ranges. checks/bench-results.csv is an open checklist. For synchronized captures, use the columns in checks/capture-template.csv, flag operating samples with ready=1, and run python3 checks/validate_capture.py capture.csv without Python optimization flags. The input power check runs on all samples. Sample rate and measurement uncertainty must be evaluated separately. No physical traces are included.

## H release index

Start with OBC6B-Demo.mp4, OBC6B-Review.pdf and OBC6B-Schematics.pdf. Board-Explorer.html needs a WebGL browser. It displays routed tracks and simplified component envelopes at fitted coordinates. Hidden planes, pads and mechanical details require KiCad. OBC6B-Lab.html works offline. The slides are editable. The power board has separate assembly, drill and plot directories. Procurement.csv is the combined candidate list. Review the checklist in INTEGRATION.md. The two project files and their saved boards are authoritative. Avoid rerouting with historical generators.

Additional test dependencies include NumPy, SciPy, Amaranth and amaranth-yosys. Run bash extensions.sh for the timed startup, thermal, signal and multi-bit screens alone. The full run now calls these too. checks/full-run.txt records the main regression and checks/advanced.txt records the additional run. The filename budget_G.csv is retained for script compatibility. See checks/agentH for standalone finder records.

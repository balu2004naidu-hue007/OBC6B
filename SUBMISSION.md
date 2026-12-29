# OpenEDA 6B • Fault-tolerant CubeSat onboard computer
Balaji Naidu V · AMC Engineering College · Electronics and Communication Engineering · 29 December 2026

## Abstract
Three STM32G431 processors independently compute advisory payload commands from a shared request. An iCE40UP5K checks their replies and controls lane recovery. Two power branches feed three selected rails. A protected memory store corrects single-bit faults. The design includes KiCad sources, routed boards, firmware and fault-injection results. A common erroneous input can still produce a wrong majority. This entry demonstrates a design and simulated behavior. Physical verification remains open.

## Review sequence

1. Open OBC6B-J-Schematics.pdf for the four circuit sheets. Editable KiCad projects are in design, power, bridge and node.
2. Open OBC6B-Review.pdf or the editable PPTX. OBC6B-Demo.mp4 is a silent 140-second walkthrough of design and simulation screenshots.
3. Open OBC6B-J-Twin.html locally, choose a scenario and jump to the event. Compare isolated, trip and shared-input cases. Board-Explorer.html shows the layouts.
4. Inspect HARDWARE.md, Procurement-J.csv, Wiring-J.csv, evidence and fabrication. Verify the package from this folder with sha256sum -c SHA256SUMS before rebuilding.
5. Before uploading, confirm the organizer's current form, permitted formats, size limit, exact cutoff, team fields, repository or video permissions, prototype requirement and Agent-EDA proof. These are unresolved portal questions. No upload or acceptance is represented.

## Requirement trace

| Requirement | Implementation and evidence | Remaining limitation |
|---|---|---|
| 6–12 V and dual sources per rail | Main J1, PowerPack U1–U6, Main U1–U3, 5 V / 3.3 V / 1.8 V, simulation/regulators.py | Shared upstream input and selectors. Measure dropout, inrush and transfer. |
| Triple modular redundancy | Node U2–U4, U1 supervisor, jtests/test.log and proof.log | Common request and voter hardware remain shared. No radiation test. |
| ECC memory | jtests/store_test.log covers 256 bytes, 3,328 single and 19,968 double errors | Limited store. No full RAM protection. |
| CAN, SPI, I²C | Main J13–J15, firmware/buses.h, checks/bus-test.txt | Baseline bus tests. Verify combined timing and termination on boards. |
| At most 5 W | budget.py and evidence/power.csv, 4.8 W supervisor trip | Conditional calculation only. Peak consumption unverified. |
| Manufacturability | Four ERC and DRC reports, stencil.log, assembly drawings and plot sets | Manufacturer review and physical fit pending. |

## Tool use and reproducibility

Agent-EDA's standalone KiCad library finder was run locally. See checks/agentH/README.md and git-blobs.txt for upstream revision and code hashes. Run python -m kicad_library_finder --symbol-name ICE40UP5K-SG48ITR with the upstream tools folder on PYTHONPATH. Repeat with TPS22919DCK and STM32G431CBTx. Raw matches are in evidence. Discovery does not certify pin mapping or prove use of the hosted design agent. AI assistance was used for design iteration, software, analysis and documentation.

Use README.md for FPGA and firmware rebuilds. Older material under history, simulation and checks provides baseline context. Use the current evidence directory for board checks and the system power screen. Prior board limits and old interconnects do not supersede Wiring-J.csv.

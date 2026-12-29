# OBC6B integration and release checklist

## Competition review

1. Present OBC6B-Schematics.pdf and OBC6B-Review.pdf together. The challenge asks for a schematic. Identify the external EPS as a dependency. Show OBC6B-Demo.mp4 or run the live cases in REVIEW.md.
2. Keep design/ and power/ together. Open each .kicad_pro in KiCad 10. The pack shares local footprint libraries with the motherboard. Use saved copper as the source of truth. The routing experiments and generators are intermediate design tools.
3. Read checks/erc.txt, checks/drc.txt, power/erc.txt and power/drc.txt including ignored rules. A zero result applies to configured checks only. Inspect checks/audit.txt and power/audit.txt. Use the plots and assembly folders from the same board together. Never merge their position lists. Match the six harnesses according to README.md.
4. Run bash test_all.sh in a disposable copy with the dependencies in README.md. Compare the logs with checks/full-run.txt, checks/advanced.txt and rtl/test.txt. The archive hashes describe exported files before regeneration. KiCad timestamps may change. No competition portal upload has been made.

## Assembly review

- Both provisional 96 mm square boards have four layers. The pack uses an inner ground plane and split input plane. Verify actual stackup, reference continuity, outline tolerance, drill plating, mask dams, clearances, connector keying, high-current loops and feedback routing with the selected manufacturer. Board mounting, harness lengths and the spacecraft envelope are unspecified.
- Review RDN/RDN0011A against the [TI module drawing](https://www.ti.com/lit/ds/symlink/tpsm365r6.pdf). The project uses rectangular copper, nominal mask openings and segmented paste on 4 and 5. It approximates the drawing and omits the exact mask-defined fillets. The assembler must approve stencil geometry and thermal voiding. Use the adjustable FPWM variant only.
- C150 and C151 candidates are polarized, nominal 22 mm diameter, 45 mm tall and 10 mm pitch. Allow lead, retention, vent and case clearance. The 3D viewer is a placement aid. Confirm mechanical interference using supplier models. Verify the effective MLCC bank at operating bias and temperature before relying on the transfer envelope.
- Procurement.csv gives engineering candidates at board quantities. Confirm lifecycle, ratings, tolerances, availability, land pattern and supplier ordering suffix before purchase. External EPS, harnesses, cooling hardware, optional FRAM and lab equipment are outside the fitted counts. No flight qualification is implied.

## Interpretation of additional tests

- inrush.csv uses ideal constant-current precharge, then 0.1 ms energy updates on two independent buffers. Each receives half the 0.782 W spare input budget. Each burst uses the conservative charge and load energy from startup.csv over 1, 5 or 10 ms. The 4.018 W background already includes steady load. Internal demand includes reservoir discharge and can exceed EPS input. This is a stress envelope with assumed limiting, not a switching model.
- spread.csv solves a 24 by 24 thermal grid with 4 mm cells, 0.01 or 0.02 W/K per square and 0.05 W/K per sink point. The proposed heat paths supplement corner sinks. Each module dissipates a 60 mW allowance and the active branch adds conversion losses at 55% efficiency. The A and B runs each carry all three loads on one branch. These bounds exclude other heat sources and contact details.
- edges.csv flags round trips longer than one third of the assumed edge time. Route sums at 6 ps/mm exclude external cables. pullup.csv uses a 30–70% RC rise. These sensitivity tests omit package models, actual impedance and coupled noise. Obtain stackup and harness data for detailed timing and reflections.
- upsets.csv enumerates every mask of weight one through four on each encoded byte. No mission orbit, radiation cross sections, shielding or dose profile was supplied. The tests model bit faults only.

## Supplemental RTL interface

rtl/shield.py produces shield.v. Lane A occupies the low two bits of lanes, B the next two and C the high two. Supply synchronized, CRC-checked, fresh validity bits and external permit. A zero level means hold. Alarm reports missing quorum, voter disagreement or fatal memory error. A single disagreeing voter can be masked. Common inputs, final selection and clock remain shared. Tie flip and voter_fault to zero in operation.

The memory accepts a five-bit address and eight-bit data. Writes take priority on the clock edge. Reads decode combinationally and correctable words scrub on the next edge without a write. A fatal word returns zero and suppresses the level at the selected address. Latch the fault in the external controller before changing address. Deployment also requires reset strategy, placement separation, timing and a target-specific interface. Neither PCB contains this optional programmable logic.

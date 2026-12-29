# Hardware review and acceptance procedure

## Design checks completed

The four configured KiCad 10.0.8 ERC and DRC runs report zero errors, warnings, unconnected pads and parity findings. See evidence for per-board reports and ignored rules. Review footprint filters, types, missing courtyards and SPICE model coverage separately. The four fabrication ZIPs contain Gerbers, job data and drills. Each board has placement data and drawings under assembly. The motherboard uses root plots and assembly.

The original stencil included DNP pads. Run python stencil.py from the root after any plot regeneration. It makes a temporary motherboard copy for paste plotting only. It verifies fitted SMD reference sets on all four boards, leaving copper and drill files intact. Counts are 64 main, 92 pack, 22 bridge and 59 node, plus 50 through-hole parts. Rebuild fabrication archives after changes. Reference matching cannot verify aperture dimensions or paste volume.

## Electrical envelope

Run python budget.py. The screen uses simulation/regulated.json bounds, 6–12 V in 1.5 V steps and converter efficiencies of 55, 65, 75 and 85 percent. Proposed current allocations are 120, 180 and 80 mA on 5, 3.3 and 1.8 V respectively. The 180 mA includes three 25 mA lanes. Separate auxiliary loads are 60 mA at 3.3 V, 100 mA at 1.2 V and 10 mA at 2.5 V with 80 percent conversion. Six 5 mA quiescent allowances and 350 mW of overhead are included. These are engineering assumptions requiring measurements.

The low-side screen adds a 20 microsecond interruption, half nominal capacitance, series resistance and a 1.26 copper multiplier on Node. Added common and branch resistance allowances are 0.10 and 0.22 ohm beyond traces. All 20 proposed cases meet the calculated 5 W and lower voltage limits. Worst input is 3.713 W. The 320 mA stress case with 50 mA per lane reaches 3.061 V against a 3.135 V floor. Do not use the earlier 320 mA rating for this assembly. If measured loads exceed the allocation, reduce path resistance or redesign distribution and repeat the tests. No transient peak, thermal or worst-case silicon guarantee follows from the calculation.

## Open build gates, in order

1. Obtain a manufacturer stackup and DFM review for three four-layer boards and the six-layer Node. Confirm filled and capped FPGA exposed-pad via, mask, stencil reduction, clearances and drill limits. Check polarized C150/C151 height and polarity, connector orientation, enclosure fit and mounting. Candidate MPNs require purchasing review.
2. Provide an independent current-limited power system, total input meter, configuration programmer, SWD probe, load fixture, oscilloscope and logic analyzer. The custom harness and external EPS are outside the 287 fitted parts. Verify all pins against Wiring-J.csv and strain-relieve the Main resistor-pad taps. Leave Pack J3–J8 pin 1 open. Main R18 is unpopulated. Check CAN termination at the bus ends.
3. Inspect unpowered assemblies and check continuity, shorts and ground returns. Validate power sequencing and converter inhibit defaults before joining boards. Check Node J5 logic rails and J6 volatile configuration separately. Verify reset and loss of configuration behavior. Never rely on the unconfigured FPGA for protection.
4. Use Node J9–J11 for processor SWD and Main J12 for U7. Select one U7 build, bus_io for external data or voter for baseline replay. Do not flash the old supervisor image into a lane. Check boot vectors, debugger readback and clocks. Test the FPGA with jtests/supervisor.bin and the actual programmer's required bitstream format.
5. Sweep supply, load and startup cases. Remove each converter branch independently, observe the three rails and record peaks including every auxiliary supply. Test telemetry timeout, CRC rejection and 4.8 W trip. Confirm isolation without backfeed, lane recovery and CAN/SPI/I²C traces. Record limits and waveforms in bench.csv. Stop on any out-of-range result.
6. Compare measured power against 5 W, check thermal margins and repeat under intended environmental conditions. Do not claim flight readiness from a bench pass.

## Boot record layout

Loader code occupies up to 12 KiB. Two reserved 2 KiB pages start at 0x08003000 and 0x08003800. A and B start at 0x08004000 and 0x08012000. The external programmer must verify page geometry, retain the prior valid page, write the inactive page with a higher generation and commit the final doubleword last. Reset the RAM mailbox when changing records. slots/example1.bin, example2.bin and example3.bin illustrate A, B and A in alternating pages for this exact image pair. A trial starts from A. An unconfirmed warm trial falls back to A. There is no automatic flash writer or signed update mechanism. slots/loader.log covers emulation, including 48 incomplete prefixes. Flash behavior during actual brownout remains untested.

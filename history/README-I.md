# OBC6B · Release I · Submission candidate

Begin with OBC6B-I-Review.pdf and the three-sheet OBC6B-I-Schematics.pdf. The 10-slide presentation and Board-Explorer.html cover this revision. Use the interactive viewer locally in a WebGL-enabled browser. Reference designators are local to each PCB. Read system/wiring.csv before comparing connectors. The earlier lab and demo still illustrate the two-board H baseline.

## Reproduction

1. Keep design/, power/ and bridge/ in the same directory for shared libraries. Use the saved KiCad projects as authoritative. The three sets of plots and assembly positions are separate. Read Procurement-I.csv for candidates and system/dfm.csv for local screens. The external cables, EPS and mechanical parts require a separate integration specification.
2. Run bash verify_I.sh from the root in a disposable Linux copy. This repeats all three KiCad checks, assembly audits, revised energy and thermal screens, supervisor build, ARM emulation, FPGA replay and ngspice models. The recorded results are under system/. The ngspice initialization-file warning did not prevent the simulations. For the original H regression use bash test_all.sh with its browser dependencies.
3. Run bash system/build.sh separately to regenerate the FPGA bitstream. The target is the iCEBreaker UP5K SG48 at 12 MHz. The build used Amaranth 0.5.10, yowasp-yosys 0.72 and yowasp-nextpnr-ice40 0.11.1. The core is the reusable portion of rtl/shield.py. See system/top.il, top.json, top.asc and timing.log. The synthesis stdout capture ends at the ABC subprocess. The mapped JSON, routed design, timing report and packed image were produced successfully.
4. The ARM image is firmware/supervisor.bin. It replaces the U7 voter demo only. Keep firmware/lane.bin on the three simulated lanes. The system/supervisor.bin file is for the FPGA, never the MCU. Do not mix these targets. No image has been flashed. The original bus and recorder demonstrations remain separate U7 builds.
5. The supervisor uses the synthetic orbit input. The 14-byte record begins with D7 hexadecimal, followed by the epoch low and high bytes, sample, rails, change mask, current blocked mask, valid mask, three packed two-bit proposals from A upward, previous blocked mask, software vote, authorized command, reason and CRC-8 polynomial 0x07 starting at zero. A repeated epoch, invalid packet or missing update suppresses the command. Timeout is 250 ms. J7 exports level bits 0 and 1, live, alarm, done and ground. Alarm means no live command, including scheduled holds. The simulated timers use 6 cycles per ms for faster tests. The bitstream uses 12,000. The timing estimate covers the internal clock. External paths still require characterization.
6. The FPGA reads U7 reports. Its corrected memory records recent command bytes at the scan address. It is neither a chronological logger nor an independent sensor. The three expressions share the FPGA and its configuration. No radiation hardening is claimed. The upset-rate spreadsheet assumes Poisson arrivals and uniformly distributed triple-bit masks for common bursts. Inputs are illustrative.
7. Re-run the official standalone finder from the tools directory with python -m kicad_library_finder --symbol-name BSS138 --footprint-name SOT-23. The finder version is recorded under checks/agentH. No hosted session was used.

## Design references

- [Original Section 6 brief](https://docs.google.com/document/d/1ZyKogjsJq3TNxYKat9i6mNu3bxirSRMRllNPHhHFs7k/edit?usp=sharing)
- [iCEBreaker constraint reference](https://github.com/YosysHQ/icestorm/blob/main/examples/icebreaker/icebreaker.pcf)
- [JLCPCB capabilities used for a preliminary comparison](https://jlcpcb.com/capabilities/Capabilities). No vendor was selected or contacted.
- [onsemi BSS138](https://www.onsemi.com/pdf/datasheet/bss138lt1g-d.pdf). Check the ordering variant and gate behavior over the intended temperature range.
- [TI power module](https://www.ti.com/lit/ds/symlink/tpsm365r6.pdf). The custom pad and paste approximation requires supplier review.

All baseline references and the board-specific limitations remain in README-H.md and INTEGRATION.md. This archive is a review candidate. Do not order, energize or submit on the basis of simulated results alone.

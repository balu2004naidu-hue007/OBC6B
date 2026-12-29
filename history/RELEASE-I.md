# OBC6B  /  Release I

**OpenEDA Challenge 6B · Balaji Naidu V · Engineering review**

The three KiCad drawings cover the six requested features. The third drawing adds an adapter for an external iCEBreaker FPGA. The regulator board, motherboard and adapter are routed. The FPGA bitstream is built. This is a design and simulation release. Physical validation and manufacturer approval are outstanding.

## What changed

| Test or deliverable | Result | Evidence in the archive |
|---|---|---|
| KiCad 10.0.8 | All three schematics and boards passed configured ERC, DRC and parity. No unconnected pads reported. | system/ reports, including ignored rules |
| FPGA implementation | 1,222 of 5,280 logic cells. Post-route estimate 22.07 MHz against a 12 MHz target. | timing.log and supervisor.bin under system/ |
| Firmware to FPGA | All 16 captured ARM frames produced the expected command. | system/arm.bin and replay.log |
| Supply transfers | All 72 combined cases passed. The lowest 3.3 V result was 3.1503 V. | system/combined.csv |
| SPI receiver | All 54 cases with 62 Ω at J14 met the proposed receiver voltage screen. | system/harness.csv |
| Assembly | 235 fitted positions across three boards, 341 vias, one optional resistor left open. | Procurement-I.csv and system/dfm.csv |

**Read first.** Use OBC6B-I-Schematics.pdf, then open the three .kicad_pro files in design/, power/ and bridge/. Keep these folders together. The board explorer includes all three layouts. H reports, video and the offline lab describe the two-board baseline. The I power contract and wiring below supersede earlier instructions for the FPGA variant.

## How the command reaches the FPGA

U4–U6 send independent proposals to U7. The supervisor firmware sends a 14-byte SPI record over J14. The FPGA checks framing, CRC, epoch continuity, lane eligibility, policy and agreement with the software result. It exposes a second advisory decision on adapter J7. It does not directly disconnect an actuator.

The U7 packet path remains shared. A U7 failure that fabricates a plausible packet can fool this monitor. The FPGA uses three vote expressions with a common final decision. FPGA logic optimization can merge equivalent logic. Independent fault containment requires a separate physical design review.

## Startup and power limits

Power the iCEBreaker from an independent, always-on EPS output before enabling the main input. The system requires a 4.35 W cap on the main path and a 0.60 W allocation at the supply input for all auxiliary logic and conversion loss. Combined, these limits reserve 50 mW below 5 W. **The 0.60 W allocation is an assumption.** The design cannot certify peak consumption or enforce the two limits by itself.

The highest estimated two-board steady load was 4.018 W. Adding the proposed auxiliary allocation gives 4.618 W. Precharge stays limited to 0.30 A total. Keep READY low until the buffers are charged. Qualify each step with SETTLE high for 110 ms continuously. A low SETTLE pauses advancement and suppresses the advisory output. A low READY restarts the sequence. Loss of FPGA power requires external EPS shutdown.

| Step | Adapter to power pack | Enable |
|---|---|---|
| 1 and 2 | J14 then J15 | 1.8 V A then B |
| 3 and 4 | J10 then J11 | 5 V A then B |
| 5 and 6 | J12 then J13 | 3.3 V A then B |
| 7 | J7 pin 5 | DONE after the final settling interval |

The minimum uninterrupted sequence is 770 ms after qualification begins. All 18 timed staged cases exceeded 5.5 V with 5.564 V minimum. Six simultaneous starts failed. Timing uses the revised energy allowance and 110 ms spacing. Burst power inside the reservoir network can exceed EPS input. The final step must still be confirmed by the external EPS.

## Combined electrical simulation

The ngspice deck couples a common source, two fused paths, two 12 mF buffers, six behavioral converters, three selectors, routed resistance estimates and load banks. The sweep covers 6, 9 and 12 V, both transfer directions, two voltage corners, three dead times and two loads. Rail minima were 4.9314, 3.1503 and 1.7273 V. The earlier 144 individual transfers include mixed corners and a tighter 10.06 mV margin.

The model assumes a 0.45 V dropout ceiling, 55% efficiency, static converter bounds and simultaneous handovers. It omits switching-loop dynamics, digital IC transistor models, physical shorts and measured harness parasitics. Results support design review. They cannot certify full-board electrical performance.

## Harness and component decisions

Use system/wiring.csv as the pin table. The four six-pin PMOD rows connect through cables by pin number. Supply only the J1 pin 6 AUX connection from PMOD. J5 pin 5 is open. For CS, SCK and MOSI, include 62 Ω series resistors at the motherboard end of the harness. Keep a ground return adjacent. Do not connect pack J14 to motherboard J14.

The idealized receiver model includes a 20 Ω driver, a 55 Ω PCB section, 8 pF load, 50–300 mm cable, 45–80 Ω impedance and 1 or 4 ns edges. Only one of 54 undamped cases stayed between −0.3 and 3.6 V. The 62 Ω split-line cases ranged from −0.165 to 3.465 V. Verify actual pin limits, reflections at the source, coupled noise and timing before selecting a production harness.

## Temperature and radiation sensitivity

| Heat path per converter | Peak board rise above fixed sink |
|---|---|
| 0.025 W/K | 22.5–27.7 K |
| 0.050 W/K | 13.9–16.0 K |
| 0.075 W/K | 10.1–11.3 K |
| 0.100 W/K | 8.0–8.7 K |

Use 0.075 W/K per converter as a provisional mechanical target. The 24 × 24 grid assumes corner sinks and six local thermal contacts. Results omit FPGA dissipation, junction resistance, mechanical gaps and orbital heat exchange. The 45 mm reservoirs need separate retention and clearance review.

The memory stores 32 encoded command bytes. A background scan revisits each address every 32 clocks. Writes take priority. Detected double errors latch an inhibit until reconfiguration. The memory does not protect the MCU's entire SRAM. The rate study varies independent bit events and correlated bursts over hypothetical rates. A triple upset can produce accepted wrong data. Mission predictions need orbit, shielding, component cross sections and dose data.

## Manufacturing and release decision

All three local geometry checks passed the selected 0.10 mm track and spacing screen. The minimum routed width was 0.16 mm, configured outer clearance 0.20 mm, via drill 0.30 mm and via annulus 0.15 mm. The supplier capability comparison covers selected geometry only. Confirm stencil, RDN0011A mask openings, hole finishes, component polarity, mechanical fit and supplier tolerances before any order.

The standalone Agent EDA finder located BSS138 and SOT-23. Hosted execution was unavailable. The archive includes editable CAD, per-board fabrication plots, assembly data, firmware, FPGA sources and simulation logs. No hardware was ordered, tested or submitted to the organizer.

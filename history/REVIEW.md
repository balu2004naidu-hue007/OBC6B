# OBC6B  /  CubeSat onboard computer

**OpenEDA Challenge 6B · Balaji Naidu V · Release H · Design review**

The organizer’s Electronics Design Problem Statements, Section 6, second bullet, asks for a schematic. The two KiCad drawings cover all six requested functions. Engineering tests show how the design handles faults. The 5 W ceiling and supply continuity remain conditional until measurements confirm the assumptions.

## What the two drawings implement

| Brief requirement | Design decision | Evidence and limit |
|---|---|---|
| 6–12 V DC | Motherboard J1, two fused branches and six adjustable buck modules | Input and load budgets include 6 V and 12 V. Test dropout at the low end. |
| Redundant 5, 3.3 and 1.8 V | Power sheet J3–J8 return two feeds per rail. Motherboard U1–U3 select the higher source. | All 144 new transfer simulations passed the chosen ±5% screen. The source, ground, selectors and loads remain shared. |
| Triple modular redundancy | U4–U6 compute independently. U7 votes and checks a second expression of the policy. | 196,608 single-lane substitution cases and 768 missing-lane cases passed. The voter itself is shared. |
| ECC memory | STM32G431 flash has hardware ECC. Firmware stores eight voter-state bytes as eight extended Hamming codewords. | Compiled ARM tests corrected one injected bit and latched hold for two. Uncoded RAM and CPU registers remain exposed. |
| CAN, SPI and I²C | U8 and J13 carry CAN, J14 carries SPI and J15 accepts EPS data and optional FRAM. | Emulated frames and faults passed. Measure physical timing and bus loading. |
| Maximum 5 W | Budget includes external loads, six module overheads and loss allowances. A protected external supply must enforce the startup limit. | Largest modeled steady input was 4.018 W. Actual peak consumption is unmeasured. |

**Reading the package.** Open OBC6B-Schematics.pdf first. Sheet 1 shows the motherboard. Sheet 2 defines the external power circuits. Each sheet has its own routed PCB and review plots. Match J3–J8 between boards only. No order or competition submission has been placed.

## Why the power design changed

An earlier design passed only 5 of 36 simulated transfers when both converters delivered 96% of nominal. Release H replaces the original fixed converters with six TPSM365R6FRDNR modules. Each branch supplies all three rails. Regulator adjustment raises the minimum voltage predicted at the switch inputs without changing the load allocation.

| Output | Upper / lower resistors | RT | Local 22 µF capacitors per channel | Modeled terminal range |
|---|---|---|---|---|
| 5 V | 41.2 / 10 kΩ | 15.8 kΩ | 4 | 5.020–5.194 V |
| 3.3 V | 24.0 / 10 kΩ | 19.8 kΩ | 6 | 3.332–3.452 V |
| 1.8 V | 8.25 / 10 kΩ | 26.7 kΩ | 12 | 1.785–1.856 V |

The feedback calculation uses a 0.985–1.010 V reference, opposed 0.1% resistor errors, up to 115 nA of feedback current magnitude and an assumed 10 mV additional error per source. The model includes hot trace resistance from both layouts. Confirm effective capacitance, wiring and regulator behavior under load.

## Transfer results and limits

The simulator opens one switch and closes the other after 1, 5, 10 or 20 µs. Four ordered source extremes and three effective bank fractions give 48 trials per rail. The model includes a 140 mΩ selector, 40 mΩ harness allowance, 30 mΩ bank ESR, hot copper estimates and 20 mΩ return allowance. Current allocations are 120, 320 and 80 mA respectively.

| Rail | Cases within ±5% | Narrowest margin above floor |
|---|---:|---:|
| 5 V | 48 / 48 | 181.20 mV |
| 3.3 V | 48 / 48 | 10.06 mV |
| 1.8 V | 48 / 48 | 17.16 mV |

All 30,000 seeded tolerance samples also passed. This is a sensitivity test, not a probability of survival. The simulation assumes the new regulator bounds and idealizes switching. If a source actually falls to 96%, the original failure remains possible. Test output ripple, source chatter, load steps, startup and regulator recovery on a fixture.

## Power ceiling and startup

The highest steady estimate uses 55% efficiency, 5 mA allowance per converter, 150 mW for other losses and the upper rail voltages. The 180 rows span five input voltages, four efficiencies and nine availability states. The calculation budgets all six modules even if one is absent. Each row assumes the surviving path can carry the full load.

**External supply contract.** The design requires a protected EPS with a 4.8 W total limit at the input and a 0.30 A aggregate precharge limit. It must hold all six external enable lines low before applying power. The power-sheet J10–J15 control ports require voltage-rated open-drain outputs. Each enable has a 100 kΩ pull-up to its fused input. An absent controller allows immediate startup and invalidates the estimate.

Charge the two 15 mF reservoirs first. Release one converter at a time, first 1.8 V, then 5 V, then 3.3 V, alternating A and B. Require settled rails and replenished storage before continuing, with at least 100 ms between releases. Keep external payload loads disabled until power is stable. The motherboard does not enforce this sequence.

Across 60 modeled starts, a 12 mF effective reservoir per branch left at least 5.561 V under the stated energy assumptions. The calculation allows 0.1 V of initial path loss, another 0.1 V of transient drop, 20% excess output capacitance and 5 ms of initial load. It cannot establish stable startup under current limiting. Confirm fuse stress, ESR, inrush, discharge behavior, pack dimensions and actual charging time.

## Fault injection demonstration

Open OBC6B-Lab.html locally. In panel 01 select Two wrong processors and step 03. Two votes request high rate at 65% reserve. The interlock rejects the majority. Then select False battery reading at step 07 to see the shared-input failure that remains possible.

In panel 07 select 3V3, Low to Low, 50% and 20 µs. The simulated lower margin is 10.06 mV. Panel 08 compares two compiled Cortex-M4 runs. The single-bit run produces levels 0, 3, 3, 2. A double-bit fault yields 0, 0, 0, 0 with reason 7. A reset clears the latch. The design issues advisory telemetry and has no physical actuator inhibit.

## Reliability and release decision

The secondary check independently counts matching codewords and recomputes command eligibility. It shares U7, the raw inputs and the firmware image. The state tests cover 104 single and 624 double bit changes within individual 13-bit words. The second check passed 393,216 combinations with additional cold-start and source-change vetoes.

| Failure mode | Detected response | Remaining verification |
|---|---|---|
| Corrupt or silent lane | Ignore the reply, isolate after repeated faults, require four clean replies to return. | Test physical shorts and watchdog reset. A failed lane can still load the common supply. |
| Corrupt voter state | Correct and write back a single error. Latch hold on an uncorrectable word. | Verify real memory and reset behavior. |
| Source transfer | The software requests hold when the source status changes. | Confirm ST timing and actual minimum voltage. ST alone cannot prove regulation. |
| Failed recorder | A busy bus skips a write. Other storage faults can disable logging until reset. | Verify physical FRAM at 0x50 with dedicated addresses 0–47 and separate 3.3 V supply. |
| Wrong common input or voter failure | Independent policy checks catch some inconsistent proposals. | A plausible shared error can escape. Separate sensing and independent voter hardware would reduce this risk. |

**Release decision.** Both schematics passed configured ERC. The motherboard passed DRC and schematic parity with zero open pads. Its 94 fitted positions include 79 surface-mount parts and 15 headers. The power board passed the same configured checks at 106 positions. EPS integration, board bring-up, peak power measurements and environmental qualification remain open. Do not fabricate from these review plots.

**Sources and reproduction.** The organizer’s brief and manufacturer references are linked in README.md. ST RM0440 describes flash ECC. TI TPSM365R6 tables 5-1, 7-1 and 7-6 document module pins, output networks and frequency settings. Run bash test_all.sh on a working copy. Inspect checks/ and simulation/ for raw results. The prior Agent EDA standalone library searches are preserved. A hosted workflow has not been verified.

## What the stress tests exposed

**Startup.** The staged design stayed above a 5.5 V internal screening threshold in 18 of 18 timed cases. Simultaneous enable failed four cases and reached 5.317 V. Use the external sequencer. This screen does not guarantee buck regulation.

**Cooling.** With only corner sinks, the predicted peak power-board rise was 81–152 K. An assumed heat path of 0.05 W/K at each converter reduced the range to 14–16 K. Require a mechanical heat path and review the actual thermal interfaces. These are modeled board rises above a fixed sink. Junction temperatures, spacecraft structure and orbit conditions are unknown.

**Bus loading.** With 4.7 kΩ pull-ups the modeled I²C rise at 250 pF is 996 ns. At 275 pF it exceeds the 1 µs design screen. The CAN pair delay difference is about 5 ps on the board. Include the harness and termination in the final channel model. SPI edges of 1 ns warrant transmission-line review.

**Upset injection.** The firmware decoder restored 3,328 single-bit cases and rejected 19,968 double-bit cases. It accepted wrong data in 56,320 triple-bit and 14,080 four-bit cases. This test enumerates error patterns. It provides no estimate of orbital event rates or total dose tolerance.

**Standalone digital extension.** The Verilog design adds three alternative voting circuits and a 32-byte corrected memory. Simulation passed 10,240 voter cases and the single and double error tests. The two PCBs still use a common U7 voter. Deploying this extension would require device selection, timing closure and a board change.

**Manufacturing.** Both sets of review files passed local geometry and placement checks. The purchasing list covers 200 fitted positions plus R18 left open. Verify the custom module pads and stencil, reservoir clearances, stackup, cooling and supplier rules before any fabrication decision.

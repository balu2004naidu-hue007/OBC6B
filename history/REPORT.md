# OBC6B • Fault containment and recovery
**OpenEDA Challenge 6B · Release H on Rev E · see REVIEW.md for updated limits and recorder · Engineering demonstration**

## Research question
Can a three-lane computer distinguish a bad memory word, a damaged link and an old computation, then restore a lane without allowing it to decide its own return? The design separates these failure modes and records the decision on every epoch. A second experiment asks whether the shared power rail can survive a source transfer long enough for the voter to remain alive.

## Signal path

    6–12 V EPS → two fuses → A and B converters per rail → three TPS2116 selectors
                                                         ↓ 5 V, 3.3 V, 1.8 V
    U7 PA0 → epoch + sample + CRC → U4 / U5 / U6 → independent serial replies → U7
    U1–3 ST → U7 PB0–2 → source change mask                       ↓
                                             decision + 64-event SRAM history

### Experiment and operating policy

The lane scheduler chooses a payload activity level from a simulated energy reserve and an eclipse flag. The input packs reserve percent into bits 0–6 and eclipse into bit 7. The offline voter cycles a 16-sample test sequence. The bus_io image instead requires a J15 power-controller emulator as defined in BUS-GUIDE.md. For the offline voter, in SWD set scenario_override to 256 plus a sample to override the sequence. Write zero to resume. This is a reproducible workload, with illustrative thresholds chosen for testing. There is no live battery sensor, orbital dynamics model or physical payload actuator.

| Reserve | Sunlight | Eclipse |
|---|---|---|
| 0–19% | Hold | Hold |
| 20–39% | Housekeeping | Housekeeping |
| 40–69% | Sample | Housekeeping |
| 70–74% | High rate | Housekeeping |
| 75–100% | High rate | Sample |
| 101–127% | Invalid, hold | Invalid, hold |

U7 implements a second rule using the allowed input interval for each proposed command. The lane implementation branches on input conditions. This provides an independent expression of the same policy on a shared processor. It cannot compensate for a wrong policy or a shared measurement fault. A mismatched majority cannot isolate a healthy dissenter. That update is discarded and re-entry progress clears. A rail-source change forces hold. After a hold or cold start two consecutive permitted nonzero requests are needed to release a command. The levels may differ. Only the final command appears as authorized telemetry. There is no hardware inhibit.

## Demonstration in three minutes

1. Open OBC6B-Lab.html. At step 03 in Two wrong processors the raw majority selects high rate with 65% reserve. The interlock vetoes it and keeps lane A eligible. Compare the separate raw voter experiment in panel 02, which deliberately omits this check.
2. Select Repeated ECC failure. Inspect C at steps 04 and 08. Then select Intermittent link faults. The valid frames break the strike sequence.
3. Select False battery reading. At step 07 all lanes see 90% in sunlight while the test oracle knows the spacecraft is in eclipse with 65%. The result escapes detection. Invalid battery reading shows which input errors can be rejected locally.
4. Expand the SPI decoder. Flip a data bit and observe CRC rejection. Flip it again to restore the frame. This capture comes from the ARM emulator, separately from the eight host C scenarios.
5. In panel 03 compare 22 µF to the fitted bank model at 3.3 V and 10 µs. Explain why bias derating, regulator tolerance and startup current require bench measurements.

## Evidence and falsification

- firmware/assurance.c starts at zero health state, visits every reachable raw voter state, and explores 64 reply combinations per state. Three distinct valid values plus an invalid observation cover all equality patterns of three replies. Across 217 states and 13,888 transitions the selected result always had two eligible supporters. This graph covers step(), before mission veto and without timing or physical faults.
- 3,145,728 checks enumerate every input byte, proposed byte, reachable streak length, enable value and rail-change mask. The interlock is compared against the lane scheduler. This establishes consistency, not correctness of the mission thresholds.
- Eight 16-step host traces exercise power change, recurring and intermittent faults, simulated reset of voter state, double loss, wrong majority, invalid data and plausible common corruption. When two lanes are isolated the remaining lane cannot restore quorum by itself. A supervised reset and diagnosis are needed.
- Replaying two CRC-valid incorrect UART streams through the compiled voter produced three vetoes and no false isolation of A. Separately, 1,792 single-bit mutations of 16 captured SPI frames failed CRC. A valid checksum does not establish trustworthy content.

## Telemetry interface

J14 pins 1, 2, 3 and 4 carry active-low select, clock, ground and MOSI. Firmware uses GPIO mode 0, MSB first with one 14-byte packet per select interval. MISO is unused. The emulation reconstructs data bits on rising clock edges and checks the event log against the decoded bytes. Use python3 firmware/decode.py checks/telemetry.bin to print the capture. This decoder requires aligned packets and rejects a discontinuity. Split recordings at resets.

| Offset | Field |
|---|---|
| 0 | Marker 0xD6 |
| 1–2 | Epoch, low byte first |
| 3 | Reserve and eclipse sample |
| 4–6 | Rail status, changes, blocked lanes |
| 7–9 | Valid, ECC-corrected and agreement masks |
| 10 | Raw proposal, 255 when no quorum |
| 11 | Authorized level, 0 hold through 3 high rate |
| 12 | Reason code |
| 13 | CRC-8 over bytes 0–12 |

Reasons are 0 permitted, 1 no quorum, 2 invalid reserve, 3 source change, 4 proposal veto, 5 low reserve and 6 waiting for another valid sample and 7 latched state or verification fault. The raw panel's XOR test is a legacy unit test, separate from the scheduler.

## Firmware and reproducibility

The voter sends two little-endian epoch bytes and the sample byte followed by CRC-8 (polynomial 0x07, initial zero, no reflection, no final XOR) at approximately 5 kbit/s using GPIO timing, one start bit and extended idle between bytes. Lanes use the DWT cycle counter. Each returns A5, epoch low, epoch high, extended Hamming word low, word high and CRC over the first five bytes at 115200 baud 8N1. The voter polls three USARTs for 5 ms after broadcast. UART errors and extra bytes invalidate a lane. Sequence numbers wrap after 65536 requests. Epoch comparison alone cannot reject a reply delayed by an entire wrap. Injected memory faults precede CRC generation. A wire fault follows it.

In the raw vote, three invalid or dissenting samples with no intervening agreement trigger isolation. Valid disagreements during loss of quorum freeze the strike count. A blocked lane needs four consecutive matches to a still-eligible majority. In the log, bits 0, 1, 2 correspond to A, B, C for voting and 5 V, 3.3 V, 1.8 V for rail masks. Rail changes are sampled once per epoch and can miss short events. Reset erases the history.

Run `bash test_all.sh` on a disposable copy. Requirements include KiCad 10 CLI, GCC, Python 3, libngspice.so.0, Node.js, Chromium, Playwright, ziglang 0.13.0, unicorn 2.1.4 and pyelftools 0.33. Set CHROMIUM to the Chromium executable if outside /usr/bin. The ngspice startup file warning did not prevent numerical analysis. All modeled minima were checked against hand equations. Chromium exercised the lab at 360 and 1280 px, including every epoch and all 48 plots.

The supplied lane and voter ELF and raw BIN images are built by firmware/build.sh with Zig's Clang targeting Cortex-M4 Thumb. Flash layout starts at 0x08000000. Entry vectors and text bytes are checked against each ELF. firmware/emulate.py executes the compiled images in Unicorn, first deriving the GPIO waveform from the voter, then running three lanes, then replaying their serial replies through the voter. DWT timing, GPIO, UART flags, watchdog registers and supply status are synthetic. The emulator exercises instructions and protocol behavior. It cannot certify hardware timing, peripheral configuration or watchdog reset. A 1 ms response guard lets U7 finish the last stop interval before receiving. This addresses an overrun risk in the earlier source.

The sixteen-epoch run starts with an injected double-bit fault on lane C. C becomes isolated at epoch 2 and clears isolation after epoch 6. The 3.3 V status changes at epoch 4. A second all-silent input test yields no enabled output. The host scenarios have different injection times. The SPI decoder uses the emulated trace.

Review startup and pin configuration against the purchased silicon. Lane image for U4–U6, voter or bus_io image for U7. Debug via J9–12. Inspect head and logbook using SWD. On one lane set inject_mask to 1 or 3, or substitute to 1, then clear it and observe recovery. Test stalls against the independent watchdog. Physical bring-up remains unexecuted. The startup assumes reset clock configuration, a standalone image and no bootloader. Reference header STM32G431xx from STMicroelectronics/cmsis-device-g4, blob e1794444a40b55c7717ff8483d7946ba3d18a11b.

## Baseline verification results (see REVIEW.md for Release H)

| Evidence | Result | Boundary |
|---|---|---|
| KiCad 10.0.8 | Zero ERC and DRC violations, unconnected pads and parity issues | Custom pin semantics and mechanical fit need review |
| Extended Hamming | 3,328 single-bit corrections and 19,968 double-bit detections | Exhaustive for one encoded byte, no triple-error guarantee |
| Majority function | 196,608 substitution cases | Includes unchanged values |
| Protocol | 65,536 clean epoch values and 144 single-bit frame corruptions | Host execution, no silicon timing |
| Replay | Six 12-epoch experiments | Deterministic sequences, no statistical reliability claim |
| Budget | 135 assumed corners, maximum 3.121 W | 1.879 W estimated headroom, excludes transient peaks |
| Reference transfer | 29 of 36 above the 95% screen | Generic effective capacitances |
| Rev C banks | 108 of 108 at 98–100% supply, 19 of 36 at 96% | Conditional margin, no regulator guarantee |
| ARM images | Two compiled roles, 3 lanes and 1 voter emulated | No physical board or live bus tests |

### Power sensitivity
The SPICE model opens A at 10 µs and closes B after 1, 5, 10 or 20 µs. It uses constant allocated loads, a 100 mΩ switch, nominal A, B at 99%, and 10, 22 or 56 µF effective output capacitance. The grid spans hypothetical alternatives including values beyond the fitted nominal capacitance on auxiliary rails. The model omits converter dynamics, ESR, inductance, input tracking, temperature and actual TPS2116 control. The last generated example is in simulation/example.cir.

### Rev C power qualification plan

simulation/banks.py extracts the 47 µF counts from checks/net.xml and simulates both sources at the same voltage. It sweeps 100%, 99%, 98% and 96% of nominal with 50%, 65% and 80% retained capacitance, 20 mΩ equivalent bank ESR, a 100 mΩ path and 1–20 µs forced dead time. See simulation/banks.csv for all 144 cases. The reference curves use a different source and ESR model. Only the bank sweep represents the Rev C population. The 98% floor is a proposed regulator acceptance criterion, not an established module specification.

| Rail | Nominal bank | At 50% retention | Minimum at 98% source, 20 µs | Above 95% threshold |
|---|---:|---:|---:|---:|
| 5 V | 141 µF | 70.5 µF | 4.8516 V | 101.6 mV |
| 3.3 V | 329 µF | 164.5 µF | 3.1567 V | 21.7 mV |
| 1.8 V | 141 µF | 70.5 µF | 1.7317 V | 21.7 mV |

The analytical minimum is approximately Vsource − I × (Rpath + ESR + gap/Ceff). At 96% source, 17 cases fell below 95%. On 3.3 V the 32 mV steady path loss alone consumes nearly the entire 33 mV margin. Capacitors alone cannot compensate for sustained low voltage. Reject any module or load combination that misses the required voltage under load and temperature. If necessary select tighter regulators or reduce distribution resistance. Verify actual mux dead time, unequal sources, oscillation, reverse current, ripple, ceramic capacitor curves and startup before sign-off.

The nominal bulk banks alone require 0.705, 1.086 and 0.254 mC of charge. At 500 mA per converter and full allocated load, ideal charging time lower bounds are 1.86, 6.03 and 0.61 ms. These ignore other capacitance and assume the full current rating is available. Check current limiting, staggered startup and the 5 W budget on the bench. A 95% screen does not establish all component voltage limits.

## Release gates
- Confirm regulator part markings, harness pin order, module clearances, 6 V dropout, capacitor bias curves, available EPS current and the required external loads. Source overvoltage and shared shorts remain hazards.
- With a current-limited supply and dummy loads, capture input current, all rails, ST and NRST during startup, individual branch loss and return, near-equal source ramps and full load. Verify the 5 W ceiling over the organizer's measurement interval. Reject any unexpected reset or out-of-spec voltage.
- Verify SWD and all clocks, UART timing, watchdog reset and output inhibition before enabling any payload. Exercise CAN with endpoint termination, SPI mode and I²C rise time against real peripheral specifications.
- Review the shared voter, shared rails and identical software as common failure paths. Resolve mechanical, thermal, radiation and EMC requirements before any flight use. Fabrication release is withheld.

See README.md for the connector table, sources, Agent EDA scope and regeneration workflow.

# 10 December 2026 — EGR connectors found unplugged

> Results 1–3 below were written at 20:30, **before** the drive. Where they differ (Session 2 needed, calibration check moved up), the drive section and "What the evidence says now" are the later word.

## What happened (times from the files and photos)

| Time | What |
|---|---|
| 19:18–19:25 | Bonnet open. Oil on the dipstick a little higher than before (IMG_1768 — the level marks cannot be read in the photo). Found the EGR connectors unplugged (IMG_1765, IMG_1766). |
| 19:39 | FORScan: all-module code read. Ignition ON, engine OFF, connectors still unplugged. |
| 19:40–19:41 | FORScan: all-values recording, 55 s, 181 values. |
| 19:43–19:45 | OBDwiz: codes, freeze frame, data grid, report, 19 s generic log. |
| 19:58 | IMG_1769: second connector in hand, next to the silver valve. |
| ~20:00 | Both connectors plugged back in. |
| 20:09 | FORScan: code read again (fresh read: FORScan restarted 20:08:47, file saved 20:09:38). |
| 20:09:44–20:10:14 | FORScan: all-values recording, 31 s. |

- **Engine OFF in every recording today** (RPM 0). The engine was warm from an earlier drive: coolant 61 °C at 19:40, 49 °C at 20:09.
- FORScan was left connected after 20:10 (still polling the car at 20:36).

## Result 1 — the "EGR error" was the unplugged connectors

| FORScan value | 7 Dec | 10 Dec, unplugged | 10 Dec, reconnected |
|---|---|---|---|
| EGRP_ACT (main EGR valve, actual) | "error" (raw 255) | "error" (raw 255) | raw 2 ≈ **0.8 %** (closed) |
| EGR_C_BP_ACT = LPEGRP_ACT (bypass valve, actual) | 100 % (raw 255) | 100 % (raw 255) | raw 1 ≈ **0.4 %** (closed) |
| EGRP, EGR_C_BP (commands) | 0 % | 0 % | 0 % |
| EGR_ERR#1, LPEGR_ERR | 99.22 % | 99.22 % | 99.22 % (no change, engine off) |
| EGR_LRN (learned closed position) | 0.95 V | 0.95 V | 0.95 V |

What it means:

- The 7 Dec readings are **identical** to today's unplugged readings. So the connectors were very probably **already unplugged on 6–7 Dec**, possibly since the previous garage fitted the used valves. We cannot tell when or by whom.
- Both values changed only after re-plugging, so the two plugs belong to the main EGR valve and the bypass valve.
- It rules out the "cold placeholder" idea: unplugged at 61 °C still read 255; reconnected at 49 °C read real numbers.
- After reconnecting, the PCM gets a position signal from both valves, and both say "closed", matching the 0 % command.
- **Limits:** this is engine off, no movement. It does **not** prove the valves move, flow or seal. Session 2 (warm) is still needed.
- raw 2 / raw 1 were converted with FORScan's usual 100/255 per step (raw 255 = 100.00 % on 7 Dec). Those two channels never showed a number before, so this scale is not yet confirmed against the FORScan screen.

## Result 2 — no EGR fault code, even with both plugs off

- Code reads at 19:39 (unplugged) and 20:09 (reconnected) are identical, and the same as 6–7 Dec:
  - PCM: **P2458** present; **P0101** previously set, test not complete.
  - ABS U0401, C1031 · CMU U0100 · FSC U0401, U0415, C1001 · SSU P0830 · PSM B1B36 (now history only; on 6 Dec it was "present").
  - **No EGR code.**
- The car did 22 km and one more warm-up since 7 Dec with (very probably) both valves unplugged, and the PCM stored no EGR code. A disconnected valve would normally be reported.
- This is an observation, not proof. It adds weight to the software question (Q4) and moves the **dealer calibration / CVN check (section 9) up**.
- Two plugs with locking latches rarely come off by themselves. Ask Garage 1 (new question below).

## Result 3 — everything else (engine off)

| Item | 7 Dec | 10 Dec |
|---|---|---|
| Odometer | 227,264 km | 227,286 km (+22) |
| Distance since codes cleared | 2,017 km | 2,039 km |
| Warm-ups since codes cleared | 28 | 29 |
| Distance since last regeneration (REG_DIS) | 826.7 km | 849.4 km |
| Regenerations total | 105 | 105 |
| PM_ACC (soot) | 8.87–8.94 g/L | **9.16 g/L** |
| PM_GEN | 22.90 g/L | 23.47 g/L |
| REG_REQ_A / F | Off / Off | Off / Off |
| DPF lamp | flashing | flashing |
| OIL_DIL | 0 g | 0 g (still not believable) |
| OILCHG_DIS | 6,512 km | 6,536 km |
| Battery, ignition on | 11.95 V, SOC 80 % | 12.3 V, SOC 82 % (19:40) → 12.2 V, SOC 77–78 % (20:10) |
| BARO | 104 kPa | 101 kPa (weather) |
| MAF, engine off | 0.63 g/s | 0.66–0.72 g/s (normal zero offset) |
| DP_DPF, engine off | "error" (≈ 0) | "error" (≈ 0) — normal with engine off |
| Intake shutter wanted / actual | 82.5° / 92.3° | 82.5° / 92.1–92.2° |
| ISV_LRN_C | −0.77° | −0.77° |

- OBDwiz 19:44 (engine off): coolant 59 °C, oil 62 °C, module voltage 12.13–12.16 V, commanded EGR 0 %, "EGR A/B error" 99.2 %. Only P0101 stored, same freeze frame as before.
- **Soot stop rule for the next session:** start 9.16 g/L → stop if PM_ACC goes above **10.16 g/L**, reaches 10.5 g/L, or the engine light comes on.

## Gaps

- Oil level not measured against a ruler; the photo does not show the marks.
- FORScan saved only `.fsl` today, no CSV. I decoded the `.fsl` files myself, learning each value's scaling from the 7 Dec files (cross-check: 0 wrong values out of 1.2 million). **Next time save CSV as well**, especially for EGRP_ACT and EGR_C_BP_ACT.
- OBDwiz "Vehicle Information" (EGR self-check counters) not saved today.

## Housekeeping done

- All of today's files are in **`Raw_Data/Session_2026-12-10/`**, renamed by step and clock time, with one `MANIFEST.csv` (size, SHA-256, original name and location of every file):
  - `1_IgnitionON_EGR_Unplugged/` — FORScan code read and all-values recording, OBDwiz files, debug log to 19:41
  - `2_IgnitionON_EGR_Reconnected/` — FORScan code read and all-values recording, debug log to 20:27
  - `3_Drive_WarmUp/` — 20:54 all-values drive recording (FORScan working file; not saved by the owner)
  - `4_Drive_LiftOff_1/` — 21:08 drive recording and the 32-value PID list
  - `5_Drive_LiftOff_2/` — 21:19 drive recording
  - `6_End_of_Day_Logs/` — debug log to 21:25
  - `Photos/` — copies of IMG_1765/1766/1768/1769 (originals still in the `10:12` folder)
- The FORScan debug logs are append-only: each later copy starts with the whole earlier one.
- The two code-read `.txt` files are byte-identical because the codes did not change.

## Now out of date (not edited yet)

- Checklist: section 1 "New finding", step 2.4 table, decision table first row, Appendix C "EGR" row. The cold "error / fixed 100 %" readings were the unplugged connectors.
- Garage_Brief.md: "EGR position readings (cold)".
- Appendix D, add question 6: **"Why were both EGR valve connectors unplugged, and who unplugged them?"**

## Drive tests, 20:54–21:25 (EGR reconnected, passenger on the laptop)

Files: `Raw_Data/Session_2026-12-10/` folders 3–5. No CSV was saved; decoded from `.fsl` (see Gaps).

| Recording | Length | ECT | PM_ACC |
|---|---|---|---|
| `3_Drive_WarmUp/…20-54_WarmUp_Drive.fsl`, all 181 values (FORScan's working file, backed up at 21:05) | 6 min, 1.7 km | 53 → 66 °C | 9.16 → 9.30 |
| `4_Drive_LiftOff_1/…21-08_Drive_1.fsl` (owner's name "cehcek 1 now all done"), 32 values | 10 min, 3.3 km | 69 → 84 °C | 9.34 → 9.17 |
| `5_Drive_LiftOff_2/…21-19_Drive_2.fsl` (owner's name "second check"), 32 values | 6 min, 1.7 km | 84 °C | 9.12 → 9.31 |

**EGR now works.** Warm (ECT ≥ 55 °C):

| Pair | Typical gap command vs actual | 95 % of the time within | Highest command |
|---|---|---|---|
| EGRP / EGRP_ACT (main valve) | 0.0–0.4 % | 2.0–8.2 % (short lag while moving) | 89 % |
| EGR_C_BP / EGR_C_BP_ACT (bypass) | 0.0–0.4 % | 1.2–3.5 % | 90 % |
| ISV_DSD / ISV_ACT (intake shutter) | 0.03–0.18° | 2.6–5.9° | 82.5° |

- Zero "error" readings from either valve in the three drives (about 1,750 fresh readings per channel; FORScan reads one value at a time).
- The PCM commands EGR from about 55 °C. So EGR control is **active**, not switched off. That lowers the software worry; the dealer calibration check is still useful, but less urgent.
- Warm-up recording, all 181 values: MIL Off, current DTC "---", DPF lamp flashing (On/Off), REG_REQ_A/F Off, REG_DIS 850 → 852 km, PM_GEN 23.5 g/L, OIL_DIL 0 g, battery 13.75–14.05 V, exhaust temperatures 117–302 °C.

**P0101 lift-offs.** Seen in the two long foot-offs of drive 1 (two events only, so a pattern, not a rule): the PCM first kept EGR open and the shutter nearly shut for about 10–13 s, and only then shut EGR (0 %) and opened the shutter to about 54°. That matches Mazda's P0101 test conditions. Windows in that state at ≥ 1,000 rpm: 1.5 s (drive 1); 5.2, 4.4, 3.3, 1.6 s (drive 2).

- MAF compared with the theoretical air the engine can breathe at that rpm, MAP and IAT (2.191 L, ideal gas): **0.81–0.90** (median per window), steady between windows.
- **Same sum on the P0101 freeze frame** (when the code set): 1,069 rpm, boost-sensor A 108.1 kPa (no plain MAP in the frame), IAT 15 °C → 25.5 g/s theoretical vs MAF 19.8 g/s = **0.77**.
- Tonight is only slightly higher than the failure moment, and the pressure source differs. So this does **not** show the P0101 cause is fixed. It needs the confirmation drives after clearing codes.
- Only one window reached Mazda's 5.2 s. Whether the PCM counted the test needs a code read (P0101 status).

**DPF pressure, warm driving combined:**

| MAF (g/s) | DP_DPF median (kPa) | 90 % (kPa) |
|---|---|---|
| warm idle, stationary | 2.2 | — |
| 5–10 | 4.1 | 6.0 |
| 10–15 | 7.3 | 9.7 |
| 15–20 | 11.6 | 13.4 |
| 20–30 | 14.2 | 18.6 |
| 30–40 | 19.7 | 23.3 |
| 40–60 | 24.2 | 30.8 |
| 60+ | 35.9 | 40.1 (max 42.4) |

- Heavily loaded. The CX-5 reference is about 9 kPa at 2,000 rpm just **before** a normal regeneration. Soot vs ash can only be told after a regeneration.

Owner report at 21:40: "engine light gone"; only the tyre-pressure light (C1031, there from the start) and the flashing DPF light remain. **Not yet confirmed by a code read.** The PCM's MIL was already Off while running on 7 Dec, and P0101/P2458 both say "MIL is Off for this DTC". So the light that went out was probably a different one (DSC / SCBS / i-stop?). Ask the owner which one.

## What the evidence says now

1. Both EGR valve connectors had been unplugged (very probably since at least 6 Dec). Reconnected, both valves follow the command and report back properly.
2. The unplugged EGR valve is a **possible** cause of P0101 (air-flow plausibility on overrun): no control and no position check. Tonight's numbers do not prove it either way (see the freeze-frame comparison). Only clearing the codes and repeating the lift-offs will show it.
3. P0101's safety mode blocked regeneration → 852 km without one → P2458, flashing DPF light.
4. The DPF is heavily loaded. A forced regeneration is the next step and the test of soot vs ash.
5. Oil level is rising, cause not yet measured (fuel suspected). Level against X not yet recorded.

## Next

1. Tonight, engine off: FORScan code read, all modules, save, **do not clear**. Screenshot FORScan's Service functions list (step 1.7), so the exact regeneration and injector-calibration names are known. Dipstick photo with the marks visible. Blotter drop.
2. Tomorrow morning, cold: dipstick photo against a ruler **and the coolant level** in the expansion tank (a dropping coolant level = coolant-in-oil branch: stop). Keep a jar of the old oil before any drain.
3. Oil vs X decides the order. Clearly below X → regeneration first, then oil and filter change straight after. At or near X → oil change first, then regeneration.
4. Warm, stationary **"before" DPF number**: 2 min idle, 2 min at 2,000 rpm, 1 min idle, with DP_DPF and MAF recorded.
5. FORScan, following Mazda's P2458 order: clear codes → idle 5 min → re-read (only P2458 back?) → injector calibration → DPF static regeneration (DPF values recording) → the same stationary DPF test again.
6. Pressure falls close to the reference → no professional clean needed. Regeneration refused, or pressure still high → off-car DPF clean or replacement.
7. Then the 10 lift-offs again, and a week of normal driving: P0101 must not return; REG_DIS should reset and regenerations come every 200–400 km.
8. TPMS reset (step 1.12) for the tyre-pressure light, any time.

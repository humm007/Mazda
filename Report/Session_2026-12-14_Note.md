# 14 December 2026: regeneration day (codes cleared, injector calibration, DPF regeneration, oil change)

Raw files: `Raw_Data/Session_2026-12-14/` (83 files, each with its SHA-256 in `MANIFEST.csv`). The originals are still in CrossOver `C:\Mazda_check`.

## Where things stand at the end of the day

| Item | Result |
|---|---|
| DPF (the filter itself) | **Clean.** Soot (PM_ACC) went from 9.9 to 0.02–0.15 g/L, and the filter pressure fell by about 90 % (see the table below). No professional clean needed. |
| P0101 (air-flow sensor) | Cleared at 14:28. It **did not come back** in the reads at 14:30, 14:36, 16:02 or 19:08 (not much driving yet). |
| P2458 (DPF "excess accumulation, mid") | **Still present.** Clearing works, but the engine computer sets it again at key-on. The DPF light still flashes. |
| DPF counters | DPF_REG_CNT stayed at **105** and REG_DIS stayed at **879 → 880 km**. The static regeneration was **not recorded as a completed regeneration**. |
| Injector calibration | Completed successfully (14:40–14:43). |
| Oil and filter | Changed at the garage (Castrol EDGE 5W-30 C3, MANN W 7061, new sump-plug seal). Oil data reset done 18:59 (OILCHG_DIS = 0). |
| Charging system | OK (smart charging, see R2.1). |
| Next step | A second static regeneration (Mazda: "if the message is still displayed, perform compulsory DPF regeneration again"). |

Mileage: 141,242 miles on the dash at 15:52, 141,243 at 19:00. The PCM reads 227,316 km. Fuel about 43 %.

## Timeline

| Time | What | File / screenshot |
|---|---|---|
| (before) | Dipstick: oil exactly midway between MAX and X, not rising. The owner chose regeneration first. | (photo in chat, not saved as a file) |
| 12:36 | R1 code read (all modules). | `1_Before_Clear/…12-36_R1.txt` |
| 12:36 | 30 s live data, 32-value list. | `…12-36_R1_live.fsl` |
| 12:45 | **Read Fuel Injector Correction Factors** (read only). Codes listed below. | `…Injector_Correction_Factors__12-45.png` |
| 13:50–13:55 | **R2 DPF before**: 2 min idle, 2 min at 2,000 rpm, 1 min idle, coolant 83–86 °C. | `…13-50_R2_DPF_before.fsl/.csv` |
| 13:58 | R1.1 code read. | `…13-58_R1.1.txt` |
| 14:10 | **R2.1 charge check** (loads off, then on). Pass. | `…14-10_R2.1_charge_check.csv` |
| 14:13 | FORScan bin "clear all", **engine running**. The screen went blank, but nothing was cleared. | screenshots 06–07 |
| 14:19 | R3 read: **byte-identical to R1.1**, so the clear failed. | `2_Code_Clear/…14-19_R3_FORScan_clear_FAILED.txt` |
| 14:22 | FORScan bin clear again, **ignition ON, engine OFF**. Still nothing cleared. | screenshots 09–11 |
| 14:27 | OBDwiz: P0101 confirmed; 32 warm-ups and 1,285 miles since the last clear. | screenshot 12 |
| 14:28 | **OBDwiz "Clear Trouble Codes"** (ignition ON, engine OFF): **worked**. 0 warm-ups and 0 miles since clear. | screenshots 13–15 |
| 14:30 | R3a: OBD2 None, PCM **P2458 only** (it comes straight back). | `…14-30_R3a_after_OBDwiz_clear.txt` |
| 14:36 | R3b after 5 min idle: same; P0101 did not return. Go for 3.5. | `…14-36_R3b_after_5min_idle.txt` |
| 14:40:51–14:43:43 | **Injector Calibration** ("Injection Amount Correction"): completed successfully. The engine went to about 2,000 rpm by itself (photo IMG_1812). Radio muted, Bluetooth off. | screenshots 18–23, `Photos/14-43_…IMG_1812` |
| 14:46:08 | **DPF Static Regeneration** started. Prompts: ignition OFF → run the engine and idle. | screenshots 24–26 |
| 14:48:48 | "Regeneration started. Please wait…60 min"; 14:48:58 "in the regeneration phase". | screenshot 27 |
| 14:54–15:45 | Progress 9 → 91 %, steady at about 1.6–1.7 % a minute. | screenshots 28–39 |
| 15:48 | "**The static regeneration was successful**". Prompts: ignition OFF (after idle) → ignition ON, don't start. | screenshots 40–42 |
| 15:52:16 | "Service procedure completed successfully". Dashboard with ignition ON: warning lights normal for engine off; DPF light still flashing. | screenshot 43, `Photos/15-52_…IMG_1813/1814` |
| 15:56–16:02 | **R4 DPF after** (same test as R2), then **R5** code read: OBD2 None, PCM P2458. | `3_After_Regeneration/` |
| 16:11 | 209 s, all 181 values, slow driving (file saved 18:54). PM_GEN about 16.45 and rising slowly; REG_REQ_A/F off. | `…16-11_drive_to_garage.fsl` |
| evening | Garage: oil and filter change with the owner's parts and a new sump-plug seal. Told not to touch anything else. | — |
| 18:58–18:59 | **Reset Engine Oil Deterioration Learned Value**: completed successfully. | screenshots 45–46 |
| 19:00 | Dashboard with ignition ON (141,243 miles); DPF light flashing. | `Photos/19-00_…IMG_1819` |
| 19:02–19:05 | OBDwiz: no codes (0.62 miles since the 14:28 clear) → **Clear Trouble Codes** again → none, 0 miles. | screenshots 47–50, OBDwiz html |
| 19:06–19:08 | **R6** FORScan read: P2458 again, with a **new** snapshot (CLR_DIST 0, WARM_UPS 0, RUNTM 0, RPM 0). CMU U0100 has gone too. | `4_After_Oil_Change/…19-08_R6…txt`, screenshots 51–52 |
| 19:09 | R6 all-181-values CSV (105 s). | `…19-09_R6_after_oil_and_clear.csv` |
| 19:22 | B_DPF live view (135 s, idle). The owner didn't save it; it was **rescued from FORScan's autosave**. DPF_LMP is On 49 % of the time (= flashing; the "Off" in screenshot 54 is one flash phase). | `…19-22_UNSAVED_autosave.fsl` |

## Code reads

| Module | R1 12:36 | R1.1 13:58 | R3 14:19 | R3a/R3b 14:30/36 | R5 16:02 | R6 19:08 |
|---|---|---|---|---|---|---|
| OBD2_PCM | P0101 (confirmed) | P0101 | P0101 | **None** | None | None |
| PCM | P0101:00-68 (history), P2458:00-2F | same | same | **P2458:00-2F only** | P2458:00-2F | P2458:00-2F (new snapshot) |
| CMU | U0100 history | same | same | U0100 | U0100 | **None** |
| ABS | C1031:54 (TPMS "missing calibration"), U0401 history | same | same | same | same | same |
| FSC (camera) | U0401, U0415, C1001:92, C1001:97, all history | same | same | same | same | same |
| PSM (parking sensors) | B1B36:14 (front right outer) history | same | same | same | same | same |
| SSU | **P0830:23** (clutch switch) history | None | None | None | None | None |
| Others | None | None | None | None | None | None |

The P0101 freeze frame (the same in every read before the clear): 63 km/h, 1,069 rpm, load 0.39 %, MAF 5.08 g/s, ECT 85 °C, IAT 15 °C, 1,108 km after the earlier clear.

## DPF before vs after (from `6_Analysis/R2_vs_R4_DPF_comparison.csv`)

| | R2 before 13:50 | R4 after 15:56 | 19:22 (after oil change) |
|---|---|---|---|
| DP_DPF at idle (about 750 rpm) | 2.48 kPa | **0.25 kPa** | 0.22 kPa |
| DP_DPF at about 1,970 rpm | 5.26 kPa (MAF 9.1 g/s) | **0.66 kPa** (MAF 10.1 g/s) | — |
| EXHPRES1 at idle / 2,000 rpm | 108.0 / 115.8 kPa | 105.6 / 112.7 kPa | 105.7 / — |
| PM_ACC (soot) | 9.92 g/L | **0.02** (3.08 at first, 0.02 within seconds) | 0.15 |
| PM_ACC_DSD | 9.86 | 0.02 | 0.05 |
| PM_GEN | 24.40 | 16.43 | 16.61 (creeps up while driving) |
| REG_DIS | 879.0 km | 879.0 km | 880.1 km |
| DPF_REG_CNT | 105 | **105** (the guide expected it to rise) | 105 |
| DPF_LMP | flashing | flashing | flashing |
| REG_REQ_A / F | Off / Off | Off / Off | Off / Off |

- The filter pressure fell by **about 90 %** at the same engine speeds, with slightly more air flowing. A second sensor (EXHPRES1) agrees, about 2.5–3 kPa lower.
- On 10 Dec the "about 14 kPa" was at a different air flow. Don't compare it with these.

## Charging check (R2.1, 14:10)

- During R2 the battery read only 12.4–12.9 V with the engine running (14.1 V on 7 Dec). So it was checked before clearing the codes.
- **Loads off:** GENVDSD (voltage the computer asked for) 13.0 = BATT_V 13.0; battery current +1.5 A; SOC 92 %.
- **Loads on:** GENVDSD 13.9 = BATT_V 13.9; +15 A; ALT_CUR_DSD up to 74 A.
- **Pass.** Mazda's smart charging keeps the voltage low when the battery is full. Don't flag a low running voltage again unless the current goes negative.

## Injector correction codes (backup, typed from the 12:45 screenshot; read only, never changed)

| Injector | Code |
|---|---|
| 1 | 3CFA FEFC 0205 FE04 0B00 0004 0C00 3A |
| 2 | 3CFA F7FB FFF7 FCFE F500 FF00 FA00 30 |
| 3 | 3CFD F9FE 00FE FC01 0000 FF01 0300 38 |
| 4 | 3CFD 01FD 00FF FBFF FA00 FFFF FA00 C6 |

(Numbered 1–4 as in FORScan's picture. Check against the screenshot before you ever use these.)

## Why P2458 is still there: what we know

- **Mazda's manual for P2458:00 (SKYACTIV-D 2.2):**
  - It means "DPF excess accumulation (mid)", set when soot is **above 10 g/L**.
  - It is a **continuous monitor** with **no memory**: the computer re-checks it all the time.
  - While it is set, the computer **restricts torque and blocks automatic regeneration**.
  - Bands: P2458 10–13, P2463 13–17, P242F ≥17 g/L (replace the DPF).
- **Mazda's compulsory regeneration page:**
  - There are two modes: **Normal (about 34 min) below 10 g/L** and **Long (about 60 min) at 10 g/L or above**, "not performed continuously".
  - Ours ran about 63 min (FORScan said "60 min"), which looks like Long mode, even though FORScan's PM_ACC read 9.9, just under 10. Not proven.
  - "If a message is still displayed: perform compulsory DPF regeneration again."
  - The DPF messages go off at **≤5.5 g/L**.
- **What the data shows:**
  - PM_ACC is far below 5.5 g/L, yet P2458 and the light stay.
  - So the computer's decision isn't using the PM_ACC that FORScan shows.
  - PM_GEN is not the decision value either: it was 24.4 before, which would have meant P242F, not P2458.
  - The clearest sign: **DPF_REG_CNT and REG_DIS did not change.** The computer didn't record a completed regeneration.
- **Working explanation (not proven):** the Long-mode run burned the soot but didn't set the "regeneration completed" status. A second run, probably Normal mode, should complete it.

## Lessons for next time (corrections to `Regeneration_Day_Guide`)

1. **Clear codes with OBDwiz** ("Clear Trouble Codes", ignition ON, engine OFF), **not the FORScan bin**. On this car FORScan's clear blanked the screen but erased nothing, with the engine running and with it off. Always confirm a clear with a fresh read; old history codes should be gone.
2. OBDwiz only *shows* generic codes, so it can say "no codes" while P2458 is in the PCM's own list. Check in FORScan. OBDwiz's clear does reach the PCM list (it cleared P0101).
3. P2458 can't be cleared away while the computer still sees the condition. It comes back at the next key-on.
4. One static regeneration can leave the DPF clean but the counters unchanged. Check **DPF_REG_CNT** and **REG_DIS** after every regeneration, not only the soot figure.
5. **DPF_LMP in a single screenshot means nothing** while the light flashes. Use the on/off fraction from a recording, or the dashboard.
6. The radio's power draw counts as an "electrical load". Mute it, or switch the audio off, for calibration and regeneration.
7. Save every live recording (FORScan overwrites `default_PCM.fsl` at the next Play).

## Next steps

1. **Tonight:** dipstick photo (level ground, engine off at least 10 min). *Not yet received.* This is the **oil gate** for step 2: the level must be **at or below MAX (F)**. The garage's fill hasn't been checked yet.
2. **Tomorrow after work** (doesn't need daylight; use a torch, keep nothing that can burn near the exhaust, stay with the car, mind the neighbours):
   1. Drive home (warms the engine above 70 °C).
   2. **Code read first** → `R7a before 2nd regen`. **P0101, or any PCM code other than P2458/P2463 → stop**, don't regenerate, send the file. The drive home is when P0101 could set.
   3. If tonight's dipstick photo wasn't done: engine off 5 min on level ground, check it. **Above F → stop.**
   4. **Second DPF Static Regeneration.** Plan for **up to 60 min**; it may take only about 34.
   5. Switch off, restart, and check the DPF light.
   6. Read codes → `R7 after 2nd regen`.
   7. B_DPF 1 min idle → `R7 data` + CSV.
3. **Success** = DPF light off, P2458 gone, DPF_REG_CNT 106, REG_DIS near 0. Mazda's P2458 flowchart then ends with injector calibration → **DPF Data Reset**.
   - *Research first:* what FORScan's "Reset the Diesel Particulate Filter Learned Values" actually resets. It must be done **before tomorrow evening, not at the car**.
   - Mazda's AFTER REPAIR PROCEDURE page doesn't mention it. Third-party guides say it is for after a DPF replacement or off-car clean.
4. **If P2458 is still there after the second run:** same research, then the DPF Data Reset, or a Mazda dealer with IDS.
5. **Weekend, tyres cold:** set to the door-label pressures → FORScan ABS → *Tire Pressure Monitoring System Reset* (C1031 "missing calibration" = the tyre-pressure light).
6. **P0101 confirmation** (the real test of the EGR-plug fix). A few drives don't prove it: last time it set **1,108 km and 14 warm-ups** after a clear.
   - Do Mazda's check: engine warm, accelerate to 60 km/h then **lift off and engine-brake** in gear; **repeat 10 times**; then read codes, including pending.
   - Then read codes weekly for the next 1,500 km.
7. Weekly dipstick photo. Second oil and filter change after 1,000–1,500 km (fuel dilution from the regenerations).
8. Still open: why were both EGR plugs unplugged? Who left them that way?
9. `Report/Regeneration_Day_Guide.md/.pdf` is now out of date on two points: the clear method (it says use the FORScan bin) and the DPF counter. Corrections are listed above; the guide itself has not been edited.

## Folder index: `Raw_Data/Session_2026-12-14/`

| Folder | Contents |
|---|---|
| `1_Before_Clear/` | R1, R1.1 code reads; R1 live (.fsl); injector-code screenshot; R2 DPF before (.fsl + .csv); R2.1 charge check (.csv) |
| `2_Code_Clear/` | R3 (failed FORScan clear), R3a, R3b |
| `3_After_Regeneration/` | R4 DPF after (.csv), R5 code read, 16:11 drive recording (.fsl, 181 values) |
| `4_After_Oil_Change/` | OBDwiz report/codes html, R6 code read, R6 all-values CSV, rescued 19:22 autosave (.fsl) |
| `5_End_of_Day_Logs/` | FORScan debug log, traffic dumps (current + rotated), vehicle profile, loaded value list |
| `Photos/` | IMG_1812, 1813, 1814, 1819 (HEIC), named by time |
| `Screenshots/` | All 54 screenshots sent in chat, numbered in order, with time and description |
| `6_Analysis/` | `dpf_compare.py` (reads the B_DPF CSV/.fsl files; confirmed scalings) and its output `R2_vs_R4_DPF_comparison.csv` |
| `MANIFEST.csv` | Every file: size, SHA-256, original name and location, note |

The `.fsl` files without a CSV (R1 live, 16:11 drive, 19:22 autosave) open in FORScan (Live data → folder icon), which can export CSV.

**Not archived** (not on this Mac):
- the **dipstick photo** and any other photos sent in the morning chat session;
- the post-oil-change dipstick photo (not taken yet).

Add them to `Photos/` and `MANIFEST.csv` when they arrive. OBDwiz saved no files today. Only its two temporary html views exist, and both are archived.

`Fuel injector code.png` and `IMG_1812.HEIC` were **moved** here from the project root. The copies were hash-checked before the originals were removed.

## Sources

- Mazda workshop manual: [DTC P2458:00](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100), [Compulsory DPF regeneration](https://mazda3.neocities.org/esicont/srvc/html/id0140z7993400), [DTC table](https://mazda3.neocities.org/esicont/srvc/html/id0102s4801500), [DTC P0101:00](https://mazda3.neocities.org/esicont/srvc/html/id0102s4700800), [DPF data reset](https://mazda3.neocities.org/esicont/srvc/html/id0140z7444500)
- DPF learned-values reset, third-party: [Go-Parts P2463 Mazda 3 MZR-CD](https://www.go-parts.com/garage/obd-p2463-mazda-3-2008-2013-2-2l-mzr), [CX-3 Forum thread](https://www.cx3forum.com/threads/help-reset-the-diesel-particulate-filter-learned-values.21570/)

# Mazda3 DPF results and plan for 22 December 2026

**Keep the car parked and arrange a DPF diagnosis with Mazda or a diesel specialist who has Mazda M-MDS/IDS.** P2458 returned after the FORScan clear and the DPF light is still flashing. Mazda calls for prompt inspection when the DPF light flashes. Leave further code clears, forced regeneration and the DPF learned-data reset until the fault is assessed. [Mazda owner’s manual](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8gd7ee17h/contents/05160100.html)

## What happened on 21 December

- After the second static regeneration, median idle DPF differential pressure fell from **2.4 to 0.2 kPa**, `PM_ACC` fell from **8.92 to 1.39 g/L**, and `PM_GEN` fell from **18.28 to 9.41 g/L**. The PCM’s recorded regeneration count stayed at **105** and distance since regeneration stayed at **957.3 km**. The counters give no evidence that the PCM registered a completed regeneration. [Before regeneration](../Raw_Data/Session_2026-12-21/2_Before_Regen2/FORScan_G_Regen2_36_Values__21-12_R7a_idle_before_regen2.csv) · [After regeneration](../Raw_Data/Session_2026-12-21/3_After_Regen2/FORScan_G_Regen2_36_Values__22-22_R7_idle_after_regen2.csv)
- FORScan recorded successful injector calibration at **22:39**. At **23:05**, R8 still showed P2458 in the PCM after the OBDwiz clear. At **23:14**, R9 showed all 17 modules clear after the FORScan reset. The **23:19** screenshot then showed P2458 present again. Its new FORScan snapshot shows **0 rpm, 0 km/h, 0 seconds engine run time and 81 °C coolant**, consistent with the code returning at key-on before the engine started. [Calibration log](../Raw_Data/Session_2026-12-21/3_After_Regen2/FORScan_Injector_Calibration__22-39_completed.txt) · [R8](../Raw_Data/Session_2026-12-21/4_After_Code_Clears/FORScan_All_Module_DTCs__23-05_R8_after_OBDwiz_clear.txt) · [R9](../Raw_Data/Session_2026-12-21/4_After_Code_Clears/FORScan_All_Module_DTCs__23-14_R9_after_FORScan_clear.txt) · [P2458 return](../Raw_Data/Session_2026-12-21/4_After_Code_Clears/FORScan_PCM_P2458__23-19_recurrence.png)

## The 61.9-second live log

The car was stationary at warm idle, with a median of **749 rpm** and coolant at **79–80 °C**. The log runs from 23:20:10 to 23:21:12. [FORScan CSV](../Raw_Data/Session_2026-12-21/4_After_Code_Clears/FORScan_DPF_41_Values__23-20_idle_after_P2458_return.csv)

| Signal | Observation |
|---|---|
| `REG_REQ_A` / `REG_REQ_F` | Both Off throughout the log. |
| `DP_DPF` | Median **0.1 kPa**, valid range **0.0–0.2 kPa**. Five brief groups of `error` entries were omitted from the pressure statistics. |
| `PM_ACC` / `PM_ACC_DSD` / `PM_GEN` | **0.07 / 0.02 / 9.47 g/L**. |
| `DPF_REG_CNT` / `REG_DIS` | **105 / 957.3 km**, unchanged from before the second regeneration. |
| `DPF_LMP` | Alternated between On and Off, consistent with the flashing lamp. |
| `OIL_DIL` | **198.4 g**, a PCM estimate. Oil level and actual dilution require separate assessment. |

`REG_REQ_A` is the automatic regeneration request shown in FORScan. Off describes the request during this recording. Mazda’s P2458 procedure lists regeneration inhibition as part of the fault response, so Off is consistent with the active fault and gives no evidence of a permanent inability to regenerate. The code returned although the subsequent `PM_GEN` reading was **9.47 g/L**. The earlier idea that `PM_GEN` dropping below 10 g/L would keep P2458 away did not hold. The log cannot identify the PCM value that triggered the fault. [Mazda P2458 workshop procedure](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100) · [Mazda PCM data definitions](https://mazda3.neocities.org/esicont/srvc/html/id0140z7802500)

## What to do on 22 December

1. **Photograph the oil level before starting the engine.** Use level ground and take a clear picture showing the reading relative to **MAX** and **X**. Treat this as a cold reference for the garage. Tell them if the level is above MAX or has risen since the oil change. Mazda specifies replacing the oil if it is above the X mark. Ask the garage to assess dilution and whether an oil and filter change is needed now. [Mazda oil and dipstick guidance](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8gd7ee17h/contents/07030801.html)
2. **Call Mazda or the specialist and ask about recovery.** Say the DPF lamp is flashing and P2458 returns at key-on after two static regenerations, even though DPF pressure at warm idle fell from 2.4 to about 0.1 kPa. Give them the R8 and R9 code reads, the recurrence screenshot, the idle CSV and the injector calibration result. [Evidence manifest](../Raw_Data/Session_2026-12-21/MANIFEST.csv)
3. **Ask the technician to verify the pressure signal first.** Request a Mazda-level read of present and pending PCM faults and the soot and regeneration data. Ask them to inspect the exhaust pressure sensor No. 2 pipework for blockage, damage, leaks or incorrect routing, check the connector and key-on pressure offset, and compare the reading against a reference gauge at idle and at a controlled higher exhaust flow. Low idle pressure alone cannot establish filter condition, especially with intermittent read errors. Mazda’s P2458 procedure checks the pressure pipe before the filter replacement branch. If the pressure signal and filter check out, ask them to investigate the previous rapid soot rise, including the intake and boost path, EGR operation and injector condition. [Mazda P2458 workshop procedure](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100)
4. **Ask for a post-repair scan and confirmation of the DPF lamp status.** Mazda puts the DPF data reset after repair verification with no remaining DTCs. If the garage performs another regeneration as part of diagnosis or repair, ask for the before-and-after pressure readings and whether the PCM recorded it. [Mazda P2458 workshop procedure](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100)

---

## Added 23:50: earlier part of the evening, PM_GEN analysis and the plan the owner chose

### Setup fixes
- **FORScan "No adapter found":** CrossOver stopped detecting serial ports, so FORScan tried only the Wi-Fi fallback (192.168.0.10). Fixed by mapping `COM1` to `/dev/cu.usbserial-223230452694` (the OBDLink EX) in the bottle's `HKLM\Software\Wine\Ports` key. The OBDwiz bottle has the same mapping (from 23:10). In OBDwiz, choose **Serial Port → COM1**, not USB.
- **New FORScan PID profiles** in `Setup_Profiles/`, built by `make_forscan_profiles.py` from the PID list stored in the 14 Dec `.fsl`. The method rebuilds FORScan's own `B_DPF.PCM` byte for byte. `F_Drive_Check.PCM` has 39 values (air flow/EGR/boost/DPF/codes); `G_Regen2.PCM` has 36 values (DPF counters, oil dilution, loads, codes).

### 20:19–21:04 drive (`1_Drive_Check/`, F_Drive_Check, 44 min, 22 km)
- No code appeared during the drive, the MIL stayed Off, and there were 34 lift-offs above 40 km/h. EGR, intake shutter and fuel pressure all followed their commands. Battery 14.05 V.
- **The DPF had refilled:** PM_ACC 7.0 → 8.9 g/L during the drive. DP_DPF against air flow was the same as on 10 Dec, before the first regen.
- REG_REQ_A/F stayed Off throughout and exhaust temperature peaked at 441 °C, so no automatic regen was attempted (P2458 blocks it).
- Boost ran 17–40 kPa under BP_A_CMD under load. The same shortfall appears in the decoded 10 Dec drive, so it is **not new**.

### 21:12 R7a (`2_Before_Regen2/`)
- Codes: PCM P2458 only; no P0101.
- **CLR_DIST 75 km** since the 14 Dec clear, during which PM_ACC went 0.15 → 8.92 g/L: about **0.12 g/L per km**, several times faster than normal. The cause is still open: boost leak, injectors or EGR.

### Second static regeneration: 21:18, **60 min (Long mode)**
- Mazda selects Long mode at **10 g/L or more**. PM_ACC was 8.9 and PM_GEN 18.3, so the PCM chose the mode by a value like PM_GEN, not PM_ACC.

### PM_GEN looks like the PCM's calculated soot since the last *counted* regen

| | PM_GEN (g/L) | REG_DIS (km) |
|---|---|---|
| 10 Dec | 22.9–23.5 | 850 |
| 14 Dec, before regen 1 (60 min) | 24.4 | 879 |
| after regen 1 | 16.4 | 880 |
| 21 Dec, before regen 2 (60 min) | 18.3 | 957 |
| after regen 2 | 9.4–9.5 | 957 |

- While driving it rises about 0.025 g/L per km (957 km × 0.025 ≈ 24). Each 60-min static regen removed 8–9 g/L.
- The DPF light flashed in the 23:20 log **while no code was stored**, so the lamp follows the PCM's internal soot value, not the stored code.
- Mazda's compulsory-regeneration page:
  - "If compulsory DPF regeneration is performed once and the PM combustion elimination is not completed, it is necessary to perform the compulsory DPF regeneration procedure again."
  - DPF messages go off at ≤5.5 g/L.
- **Hypothesis, not proven:** the PCM keeps P2458 and the lamp until its value drops to about 5.5. As the section above says, P2458 returned at 9.47, so the 10 g/L idea on its own is ruled out.

### Two views on what comes next
- **This note's section above (written earlier):** park the car, and have Mazda or a specialist verify the pressure signal and the DPF before any further regen or reset.
- **Owner's decision (after discussing the PM_GEN analysis):** one more static regen on 22 Dec, with these conditions.
  1. **Gate:** cold dipstick photo before work. **Above MAX → no regen**; oil change and garage instead. Also photograph the DPF pressure sensor pipes (Mazda P2458 Step 5).
  2. F_Drive_Check recording on the drive to Costco; fill up. Save as **R10 drive**.
  3. At home: G_Regen2 for 1 min → **R10 before**; code read → **R10**.
  4. Static regen. Expected: Normal mode (~34 min), since PM_GEN is under 10. Note which mode it chooses.
  5. Restart; check the lamp. G_Regen2 for 1 min → **R11 after**; code read → **R11**.
  6. 10–15 min test drive with F_Drive_Check → **R12 drive**; code read → **R12**.
- **Expected if the hypothesis is right:** PM_GEN about 4.5–5.5, lamp off, no P2458, DPF_REG_CNT 106.
- **If not:** **no 4th regen** (too much fuel in the oil). Then either the DPF learned-values reset (Mazda's DPF data reset) or the garage route above, decided after R11/R12.
- **Either way:** oil change within days; garage checks for the fast soot rise; no more code clears.

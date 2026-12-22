# Mazda3 DPF: third static regeneration, 22 December 2026

**The DPF light is off after the third static regeneration.** `PM_GEN` fell from **10.15 to 1.65 g/L**, and the lamp read Off in all 3,741 samples of the after-regen log. P2458 is still stored as an old intermittent record (MIL off, not failing now). The PCM's fuel-in-oil estimate doubled to **395 g**. All files are in `Raw_Data/Session_2026-12-22/` with `MANIFEST.csv`.

## Timeline

| Time | What | File |
|---|---|---|
| 19:25–19:55 | Drive to the petrol station, F_Drive_Check, 20.7 km | `1_Drive_To_Station/` |
| 20:31–20:59 | Drive home, F_Drive_Check, 20.7 km | `2_Drive_Home/` |
| 21:03 | R10 before, G_Regen2, warm idle | `3_Before_Regen3/` |
| about 21:05–22:15 | Third static regeneration | — |
| 22:21 | R11 after, G_Regen2, warm idle | `4_After_Regen3/` |
| 22:23 | R11 code read, all modules | `4_After_Regen3/` |
| after the regen | Dashboard video: no DPF light | `4_After_Regen3/IMG_1904_dash_after_regen3.MOV` |

## The two drives

| | 21 Dec drive | To the station | Home |
|---|---|---|---|
| DP_DPF median at 20–30 g/s MAF | 14.1 kPa | 3.0 | 4.1 |
| DP_DPF peak | 35.4 kPa | 11.7 | 15.3 |
| PM_ACC | 7.0 → 8.9 | 0.03 → 1.15 | 1.18 → 2.22 |
| PM_GEN | 18.3 | 9.54 → 9.84 | 9.87 → 10.15 |
| REG_REQ_A / F | Off | Off | Off |
| DPF lamp | flashing | flashing | flashing |
| DTC / MIL during the drive | none / Off | none / Off | none / Off |
| Peak EXHTEMP1 | 441 °C | 379 °C | 463 °C |
| Boost shortfall under load (median) | 36 kPa | 23 kPa | 21 kPa |

- The filter is physically clean. At the same air flow, pressure is about a quarter of the 21 Dec level.
- Soot built up at about 0.05 g/L per km, half the 0.12 g/L per km seen up to 21 Dec. PM_GEN rose about 0.015 g/L per km.
- EGR, intake shutter and fuel pressure followed their commands. The high EGR_ERR values occur only when EGR is commanded shut (a placeholder of 99.22). The "error" entries are read glitches.
- On the drive home the engine stopped twice and restarted (at about 1 min and 15 min). Battery dipped to 11.4 V on the restarts. This fits i-stop, or a light stall when pulling away.

## Before and after the regeneration

| | R10 before (21:03) | R11 after (22:21) |
|---|---|---|
| PM_GEN | 10.15 | **1.65** |
| PM_ACC | 2.23 g/L | 0.02 |
| DP_DPF | 0.5 kPa | 0.1 |
| DPF_LMP | On/Off about 50/50 (flashing) | **Off in all samples** |
| DPF_REG_CNT / REG_DIS | 105 / 1000.5 km | **105 / 1000.5 km (unchanged)** |
| DPF_LMP_CNT | 4 | 4 |
| OIL_DIL | 195.3 g | **395.2 g** |
| REG_REQ_A / F | Off | Off |
| CLR_DIST / WARM_UPS | 42 km / 1 | 42 km / 1 |
| Battery | 14.1 V | 14.1 V |

- The PM_GEN hypothesis from 21 Dec held: the lamp went out once PM_GEN dropped well below 5.5 g/L.
- The regen count and distance still didn't change. The PCM hasn't recorded this as a counted regeneration.
- OIL_DIL rose by about 200 g during the regen. It fell slightly (198 → 195 g) over the two warm drives.

## R11 code read

All modules clear except the PCM: **P2458:00-2C**, "DTC Maturing - Intermittent at Time of Request", MIL off for this DTC. The freeze frame has 0 rpm, 0 s run time, CLR_DIST 0 and WARM_UPS 0, matching the key-on recurrence after the 21 Dec clear. The ABS C1031 (TPMS not calibrated) and U0401 codes no longer appear.

## Next steps

1. **Don't clear P2458 tonight.** If it's still stored after the R12 test drive, clear it once. Then switch the ignition off and on, and do a code read before starting. If it returns at key-on even with PM_GEN at 1.65, don't clear again; go to the garage.
2. **Cold dipstick tomorrow morning, before starting.** Below X: the Bristol trip is fine, change the oil afterwards. At or above X: change the oil before the trip.
3. **R12:** 10–15 min with F_Drive_Check, then a code read. Check that the lamp stays off and the regen count/distance.
4. **TPMS initialisation** (checklist 1.12): with cold tyres, set 35 psi front and 33 psi rear. Then ignition ON and hold the TPMS set switch until the light flashes twice and it beeps.
5. Still open for the garage: the fast soot build-up and the boost shortfall under load.

## Plan for 23 December (before the Bristol trip)

**Morning, before starting the engine, cold, on level ground:**
1. **Dipstick photo.** Below X: the trip is fine, change the oil afterwards. At or above X: change the oil and filter before the trip.
2. **Coolant** in the expansion tank, between MIN and MAX.
3. **Brake fluid and washer fluid** levels.
4. **Tyres:** cold pressures 35 psi front, 33 psi rear (2.4 / 2.3 bar). Check tread and sidewalls (no cuts or bulges).
5. **TPMS initialisation:** after setting pressures, ignition ON, hold the TPMS set switch until the light flashes twice and it beeps. The system learns on the next drive.
6. **Under the car near the exhaust and DPF:** look for anything melted, burnt or hanging after three hot regens. The two rubber pipes to the DPF pressure sensor must be attached and not split.
7. **EGR connectors** still plugged in (found off on 10 Dec).
8. **Lights:** headlights, brake lights and indicators.

**Then:**
9. **R12:** 10–15 min test drive with F_Drive_Check, then a code read. Look at DPF_LMP, PM_GEN, DPF_REG_CNT, REG_DIS, OIL_DIL and P2458. If the DPF light or engine light comes on, don't do the long trip.
10. **P2458 (optional):** if it's still stored after R12, clear it once. Then switch the ignition off and on, and do a code read before starting. If it comes back at key-on, don't clear again; go to the garage.
11. **Bristol trip:** keep the adapter connected and record with F_Drive_Check. If the DPF light comes back or starts flashing, come off the motorway and stop.
12. **After the trip:** oil and filter change (if not done before), then oil reset.

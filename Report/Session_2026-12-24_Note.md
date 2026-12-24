# 24 December 2026: checks before the Bristol trip

Morning checks (about 10:30–10:50) before the Bristol round trip. **All trip conditions in the [23 December plan](Session_2026-12-22_Note.md#bristol-decision-and-follow-up) were met, so the trip went ahead.**

Raw files: [`Raw_Data/Session_2026-12-24`](../Raw_Data/Session_2026-12-24) (own `MANIFEST.csv` with original names and SHA-256).

## Checks

| Check | Result |
|---|---|
| Oil dipstick | Same level as 23 December (about halfway between MAX and X). No photo taken today. |
| Tyre pressures | Fronts **35 psi**, rears **33 psi** (two people, light luggage). |
| TPMS reset | Done with ignition on and engine off: held **TPMS SET** until the light flashed twice and it beeped once. The switch is bottom-left of the lower dash panel, right of the steering wheel ([photo](../Car_Photos/4_Interior/2026-12-24_1034_TPMS_SET_Switch_Panel.jpg)). This car has indirect TPMS based on ABS wheel speeds, so it doesn't need FORScan or OBDwiz. |
| DPF and engine lights | Off with the ignition on and with the engine running. |

## R12 code reads (FORScan, OBDLink EX)

1. **10:38, ignition on, engine off, before clearing.** Only the PCM had a code: `P2458:00-28` (Particulate Filter Regeneration Duration), *"Previously Set DTC – Not Present at Time of Request"*, MIL off. The status changed from `-2C` on 22 Dec to `-28`, so the pending bit has cleared: the code didn't fail on the 23 Dec drives. The freeze frame is the same old key-on snapshot (0 rpm, RUNTM 0 s, CLR_DIST 0, WARM_UPS 0). **ABS: no C1031**, so TPMS is calibrated. All other modules were clear.
2. **10:43, after one Reset DTC** (FORScan's own ignition off/on, followed by a full off, a 10 s wait and back on, engine off): **all modules None.** This is the first time since 14 Dec that P2458 didn't come straight back at key-on.
3. **10:45, engine running:** all modules still None.

The two post-clear files are byte-identical (all None).

## Live data at idle (G_Regen2, 68 s, engine cold)

Compared with the R11 idle log after the third regen (22 Dec, 22:21):

| Value | 22 Dec R11 | 24 Dec R12 | Meaning |
|---|---|---|---|
| `DPF_REG_CNT` | 105 | **106** | **An automatic regeneration completed** on the 23 Dec drives |
| `REG_DIS` | 1000.5 km | **24.9 km** | Distance since regen reset, which confirms the above |
| `PM_GEN` | 1.65 g/L | **0.94 g/L** | Soot estimate fell further |
| `PM_ACC` | 0.02 g/L | 0.21 g/L | Low |
| `DP_DPF` | 0.0–0.2 kPa | 0.4 kPa (cold) | Normal |
| `OIL_DIL` | 395.2 g | 389.1 g | Still falling slowly |
| `DPF_LMP` / `MIL` / `DTC` | Off / Off / --- | Off / Off / --- | Clear |
| ECT | 88 °C | 19 → 23 °C | Cold start |

This is the result the 22 Dec note was waiting for: the regen count advanced and the distance reset on normal driving, so the car is regenerating by itself again.

## Next

- **At Bristol:** run Read DTC and check the dipstick before the return leg. At or near X, change the oil there before driving back.
- **DPF lamp steady:** with the engine warm, drive at 20 km/h or more for 15–20 minutes. **DPF lamp flashing:** stop safely and get it inspected.
- **After the trip:** rescan, log one normal drive, and change the oil and filter ([DIY kit](DIY_Oil_Change_Kit.md)).
- If P2458 returns, save the status and freeze frame and leave it stored. Then have exhaust pressure sensor No. 2, its pipework and connector checked, as in the 22 Dec note.

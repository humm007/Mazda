# Mazda3 DPF: third static regeneration, 22 December 2026

**The DPF light went out after the third static regeneration.** `PM_GEN` fell from **10.15 to 1.65 g/L**, and the lamp read Off in all 3,741 samples of the after-regen log. The last scan showed `P2458:00-2C` as maturing/intermittent with the MIL off. The PCM's fuel-in-oil estimate doubled to **395 g**. All files are in `Raw_Data/Session_2026-12-22/` with `MANIFEST.csv`.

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

- At comparable air flow, the measured pressure difference across the DPF was about a quarter of the 21 Dec level.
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

## 23 December handover

The owner reported a smooth 10-mile commute with the DPF light off and an unusual smell. The dipstick reading and engine-bay photos were recorded on 23 December (below). The source of the drive smell and the R12 scan are still to be recorded. The 21 December clear was done while the DPF light was flashing, so the next test checks whether the code returns now that the light is off and the soot estimate is lower.

### Recorded on 23 December (13:53–13:55)

- **Dipstick**, engine off since about 09:00, level ground: [photo 1](../Car_Photos/Oil%20dipstick/2026-12-23_1353_Oil_Dipstick_1.jpg) · [photo 2](../Car_Photos/Oil%20dipstick/2026-12-23_1354_Oil_Dipstick_2.jpg). Measured in pixels on both photos, the oil edge is **about 46–49% of the way from MAX (F) to X**. The stick was held tip-up, so the true level may be slightly lower. The owner's 22 December reading, about MAX + 10%, was taken **before** the third regen and not repeated after it. The rise therefore happened across the regen and matches the `OIL_DIL` jump from 195 to 395 g (about 0.47 L of diesel, if the estimate is right). Before the 14 December oil change the level was also midway between MAX and X.
- **Against the gate below:** above MAX, but below X, and the rise is explained by the regen rather than by normal driving. Short local driving continues.
- **Oil by hand:** smell and feel normal, according to the owner. A hand check cannot detect a few per cent of diesel.
- **Engine bay**, cover off, 9 photos in `Car_Photos/Engine/`:
  - The top of the engine is dry, with no oil around the cam cover or fuel rail, and the hoses are on.
  - The grey 2-pin plug at the passenger end looks seated ([close-up](../Car_Photos/Engine/2026-12-23_1355_Engine_Passenger_End_Closeup.jpg)).
  - The two round metal holes on the black bracket on the driver side are welded sleeves with bolts inside, not electrical sockets.
  - The yellow fibre edge of the foil insulator behind the cam cover is frayed. Show the garage ([photo](../Car_Photos/Engine/2026-12-23_1355_Turbo_Exhaust_Manifold_Heat_Shield.jpg)).
  - The injector seats are under the cam cover and not visible.
- **DPF location:** not visible in any photo. On the 2.2 SkyActiv-D the DPF is part of the "catalytic converter" bolted behind the engine, against the bulkhead, under the insulator. Exhaust gas pressure sensor No. 2 sits on top of it with two clipped air hoses ([Mazda removal page and figures](https://mazda3.neocities.org/esicont/srvc/html/id0140z7443600.html)). Photographing those hoses needs a cold engine and the phone held down behind the engine. Removing the insulator is a garage job.
- **Tailpipe:** clean, no soot (finger and cloth test). That is expected with an intact DPF. It says nothing about P2458 or the soot load.
- **R12 scan:** still to be recorded.

### Before setting off from work

- **Oil and smell.** Check and photograph the dipstick on level ground before restarting. If the level is above MAX or visibly rising, speak to the garage before adding mileage. At the X mark or above, or if there are exhaust fumes inside the cabin, leave the car parked and arrange an inspection. A persistent strong fuel or burning smell, smoke or a visible leak also needs inspection before driving. [Mazda oil guidance](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/07030402.html) · [HSE exhaust-fume guidance](https://www.hse.gov.uk/mvr/mechanical-repair/exhaust.htm)
- **Tyres for two people and light luggage.** Set both fronts to **35 psi (2.4 bar)** and both rears to **33 psi (2.3 bar)**. The nearby Asda is suitable for a cold check if the car has been parked for a couple of hours and the drive there is under two miles at low speed. Leave warm tyres inflated and make the final adjustment when cold. After adjusting all four, switch the ignition on and hold TPMS SET until the light flashes twice and it beeps. [Door sticker](../Car_Photos/5_Labels_VIN_Fuses/2026-10-24_2057_Tyre_Pressure_Label.jpg) · [Michelin cold tyre guidance](https://www.michelin.co.uk/auto/advice/tyre-pressure/inflate-tyres) · [Mazda TPMS instructions](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/05120101.html)

### R12 on the Windows laptop

1. Use the wired **OBDLink EX** with [FORScan for Windows](https://forscan.org/download.html). Run one diagnostic app at a time. Use [G_Regen2.PCM](../Setup_Profiles/G_Regen2.PCM) for this drive because it includes the regeneration count, distance and oil-dilution estimate along with the pressure and soot data.
2. Park, switch the ignition on with the engine off, and save the **all-module scan and Mazda PCM freeze frame**. The last generic OBD read was clear while the Mazda PCM showed `P2458`. If `P2458` is gone, proceed to monitoring. If it is present/current or there is a new relevant fault, save the scan for the garage and skip the test drive.
3. If `P2458` is still maturing/intermittent and the DPF lamp is off, a **single code clear** is reasonable after saving the original read. Switch the ignition fully off and back on, then rescan **before starting**. Leave the DPF and pressure sensor learned values in place. [Mazda code clearing and verification](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100)
4. If it stays clear at key-on, the dipstick is in range and the smell has gone, log a **20–30 minute normal drive**. Save the live log and rescan after parking. Keep the pre-clear scan, post-key-cycle scan, drive CSV or FSL, and final scan together for the 23 December session. If the fault returns, save the new status and freeze frame and leave the code stored. If the DPF lamp flashes, end the drive safely and arrange inspection. [Mazda DPF warning guidance](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/05160100.html)

### Bristol decision and follow-up

- **Revised 23 December: the Bristol round trip (about 300 miles) can go ahead on the current oil. Change the oil and filter soon after the trip.**
  - The earlier advice to change the oil before the trip was stricter than Mazda's rule, which is to replace the oil when the level exceeds the X mark.
  - The level is about halfway between MAX and X, and the rise is explained by the third static regen. `OIL_DIL` fell slightly (198 → 195 g) on the two warm drives. The oil is under 90 km old (Castrol EDGE 5W-30 C3, 14 December).
  - `OIL_DIL` is a PCM estimate, and neither the dipstick nor a hand check can establish the oil's fuel content.
- Conditions for the trip:
  1. Next morning's cold dipstick, held level for the photo, is no higher than on 23 December.
  2. R12 shows no current P2458 or new fault, and the DPF lamp is off.
  3. No further static regen before or during the trip.
  4. Check the dipstick in Bristol before the return leg. At or near X, change the oil there before driving back.
  5. **DPF lamp steady:** with the engine warm (coolant 80 °C or more), drive at 20 km/h or more for about 15–20 minutes. **Flashing:** engine output is restricted. Stop safely and have the car inspected immediately. [Mazda DPF warning guidance](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/05160100.html)
- If the code, warning or abnormal smell returns, get it checked before the trip. Also check coolant on a cold engine, brake and washer fluid levels, tyre condition and lights before departure. [Mazda oil service guidance](https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/07030402.html)
- The oil change after the trip will be the first one done at home: kit, parts and Mazda specs are in [DIY_Oil_Change_Kit.md](DIY_Oil_Change_Kit.md). If more regenerations are needed, do them first and change the oil afterwards. Reset the engine-oil data after the change.
- A clear scan after R12 is encouraging. On later normal drives, look for an automatic regen with soot falling and either the regeneration count advancing or the distance since regen resetting. The count and distance were unchanged after the third static regen. If P2458 returns or the pressure signal is erratic, ask a Mazda specialist to check exhaust pressure sensor No. 2, its pipework and connector, and verify the pressure signal before considering another regen or a learned-value reset. [Mazda P2458 workshop procedure](https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100)

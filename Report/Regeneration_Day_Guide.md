---
title: "Mazda3 2.2 diesel — regeneration and oil-change guide"
subtitle: "Written 11 December 2026 · FORScan 2.3.72 · replaces section 8 (Session 5) of the 7 December checklist"
---

# 1. Read this first

1. **The screen is the boss.** If FORScan's own screen says something different from this guide, do what the screen says, and take a photo of it.
2. **Any refusal, error, or message you don't understand: photo, stop, no retry.** Send it to me.
3. **Never press anything on the "Never press" list (section 11).** Never open the Configuration and Programming screen (the chip icon).
4. Engine running = **outdoors**. During the regeneration, **stay with the car**.
5. **One app at a time.** Close OBDwiz before you open FORScan.
6. Laptop **charged, and on mains if possible**. Before you start, open Terminal and type `caffeinate -d` (it stops the Mac sleeping). Press Ctrl-C when you have finished.
7. Ignition on with the engine off: **keep it short** (under 15 minutes). On 10 December the battery lost 5 % in 30 minutes.
8. **Best in daylight.** Parts 1 and 2 can be done one day, and Part 3 the next.

# 2. Where we are

**How it fits together:**
P0101 (the air-flow check on lift-off) failed → the computer went into safety mode and **stopped cleaning the DPF** → no cleaning for **852 km** (normal is every 200–400 km) → the DPF filled with soot → **P2458** and the **flashing DPF light**.

**What we found on 10 December:**

- Both **EGR valve plugs were unplugged**. Plugged back in, both valves now follow the computer's command (the difference is normally 0–0.4 %). **The EGR works.**
- The unplugged EGR is a **possible** cause of P0101, but this is **not proven**. We will only know after the codes are cleared and P0101 stays away.
- Soot (PM_ACC) **9.3 g/L**. DPF pressure about **14 kPa** at medium air flow. The DPF is **very full**.
- The oil level is rising, probably from fuel. Fuel, air and other filters were all changed at the MOT service at **137,162 miles**. The car agrees: its oil data was reset 6,536 km (about 4,060 miles) ago, at about 137,170 miles.
- At that service the **MAF sensor was cleaned with throttle cleaner**. That cleaner is not made for MAF sensors, so the MAF stays on the suspect list for P0101 (see Part 6).

**Today's code read (11 Dec, 19:24) did not work.** FORScan logged "CANERROR", read no VIN, and showed "Unable to read DTC" for every module. The "OBD2: None" on that screen is **not a result**. It does **not** mean the codes have gone. Part 2 does the read again.

**The plan:** oil decision → proper code read → clean the DPF with FORScan → compare the DPF before and after → oil and filter change → check the next few days.

# 3. FORScan basics

## Left-hand icons, top to bottom

| Icon | Name | Use it for |
|---|---|---|
| Car with "i" | Vehicle / connect | Connect, disconnect, the Log tab |
| Yellow triangle "DTC" | Codes | Read and save codes. **Clear only in step 3.4** |
| Blue wave | Live data | Load value lists, record |
| Clipboard | Tests | Not needed |
| Wrench | Service procedures | Injector calibration, regeneration, oil reset |
| Chip | Configuration and Programming | **Never** |
| Gear | Settings | Not needed |
| Steering wheel "?" | Help | Not needed |

## Start FORScan the right way

1. **Quit FORScan completely, then open it again.** Your screenshots show an old recording loaded (0.00/365.32 s). Restarting clears it.
2. Ignition **ON**: foot **off** the brake and clutch, press START **twice**. All the dashboard warning lights come on. (Or start the engine.)
3. Press **connect**.
4. **Check the Log tab:**
   - the "Vehicle:" line **ends with "VIN: JMZ…"**;
   - there are **no red "Unable to read DTC" lines**.

   That is what a good connection looked like on 10 December at 20:09.
5. Red lines, or no VIN: press **disconnect**, make sure the ignition really is ON, wait 10 seconds, connect again. Still failing: photo, stop.

## Your three value lists (profiles)

All three are in `C:\Mazda_check`, the folder FORScan opens:

| File | What it is | Use it for |
|---|---|---|
| `B_DPF.PCM` | **New, made for you.** 22 DPF values: RPM, ECT, both MAF, both MAP, DP_DPF, EXHPRES1, EXHTEMP1, both EXHTEMP2, PM_ACC, PM_ACC_DSD, PM_GEN, REG_REQ_A, REG_REQ_F, REG_DIS, DPF_REG_CNT, DPF_LMP, DPF_LMP_CNT, BATT_V, VSS | DPF before and after tests |
| `PM_ACC.PCM` | Your 32-value EGR and air list from 10 Dec | Lift-off drives later |
| `profile PCM all.PCM` | All 181 values | Only for a 60-second snapshot |

**To load a list:** Live data → gear icon (Select PIDs) → press the **folder** icon under "Selected PIDs" → choose the file → OK → press the **tick** button at the bottom left of the window.

- Check that "Selected PIDs" now shows the values above.
- If `B_DPF.PCM` won't load, build it by hand:
  1. Press the **bin** icon under "Selected PIDs" to empty the list.
  2. Type each name into the Filter box and press **>** to add it.
  3. Save with the **floppy** icon under "Selected PIDs" as `B_DPF`.

**To record:** **Play** (blue triangle, bottom left) → do the test → **Stop** (square) → **Save** (floppy, bottom). If the save window offers CSV, choose CSV; if not, save as it is (I can read both). Use the file names in this guide.

# 4. Part 1 — cold checks

Car parked for at least 3 hours, on level ground.

- ☐ **1.1 Dipstick.** Pull it, wipe it, push it fully in, pull it again. Take a photo where **all the marks are visible**: **L** (low), **F** (full, the one you call "MAX") and **X** (change the oil).
- ☐ **1.2 Coolant.** Photo of the level in the expansion tank. **Only when cold. Never open the cap hot.** If the level is low, stop and tell me.
- ☐ **1.3 Oil drop.** One drop on white paper or kitchen roll. Leave it 24 hours, then take a photo.
- ☐ **1.4 Tyre pressures,** cold, set to the door-pillar label.
- ☐ **1.5 Fuel:** at least half a tank. Premium **diesel** is fine. **Check the pump says DIESEL**: "premium" on its own is often petrol.

## Oil decision: decide this before Part 3

| Your dipstick | Order |
|---|---|
| Clearly **below the middle** between F and X | Part 3 (regeneration) first, then Part 4 (oil change) |
| **At the middle or higher**, at X, above X, or **you are not sure** | **Part 4 (oil change) first**, then Part 3 |
| Strong smell of diesel | Part 4 first |

You will change the oil again after 1,000–1,500 km anyway, so "oil first" costs nothing when in doubt.

# 5. Part 2 — code read

Ignition ON, engine off, about 10 minutes.

- ☐ **2.1** Start FORScan the right way (section 3) and check the Log.
- ☐ **2.2** DTC icon → read all modules (the same read button you used on 10 December) → wait until every module has a result → **Save** (floppy) as `R1 before clear`.
  - **Do not press the bin (clear) icon yet.**
- ☐ **2.3** *(Optional, read-only)* Wrench → `Read Fuel Injector Correction Factors` → Play → photo of the result. This is a backup of your injector codes. Use **only the "Read" one**, never "Change".
- ☐ **2.4** Disconnect. Ignition off.
- **Send me:** `R1 before clear`, the dipstick and coolant photos, and **which warning light went out** on 10 December.

# 6. Part 3 — the regeneration sitting

About 2 hours, in one go.

**Before you start, all of these must be true:**

- ☐ Part 1 is done, and the oil decision says Part 3 now.
- ☐ Part 2 is done, and the codes are saved.
- ☐ About 2 hours free, with good light.
- ☐ Outdoors, with nothing that can burn near the exhaust (dry leaves, paper, plastic). Think of the neighbours: the engine will idle high for a long time.
- ☐ Laptop charged (on mains if possible), `caffeinate -d` running, OBDwiz closed.
- ☐ At least half a tank of fuel.

Everything up to step 3.3 can be stopped and done another day. **Step 3.4 (clear codes) is the point of no return:** after it, do 3.4 to 3.8 in one sitting.

- ☐ **3.1 Warm up.** 15 minutes of gentle driving, until ECT is about **80 °C**.
- ☐ **3.2 Park outdoors.** Handbrake on, neutral. A/C, lights, fan and heated screens off.
- ☐ **3.3 DPF "before" test.**
  1. Load `B_DPF` → Play.
  2. **2 min idle → 2 min steady at 2,000 rpm → 1 min idle.**
  3. Stop → Save as `R2 DPF before`. Write down PM_ACC.

**——— POINT OF NO RETURN ———**

- ☐ **3.4 Clear the codes.**
  1. DTC → **bin (clear)** icon → confirm. If FORScan asks for the engine off and ignition on, do that.
  2. Start the engine and idle for 5 minutes.
  3. Read the codes again → Save as `R3 after clear`.
  - **Go rule** (only the **PCM** and **OBD2_PCM** rows count):
    - **P2458 only, P2463 only, or no codes:** go on to 3.5.
    - **P0101, or any other PCM code:** **stop.** Photo, send it to me. Don't regenerate.
  - Codes in other modules (ABS, camera and so on) don't block the regeneration.
- ☐ **3.5 Injector calibration.**
  - Set-up: engine warm (Mazda: coolant 70–95 °C), neutral, handbrake on, A/C and all electrics off, feet off the pedals.
  - Wrench → `Injector Calibration` → Play → **follow every instruction on the screen**.
  - It can sit at "2 %" for about 5 minutes. That is normal.
  - If it fails: ignition off for 15 seconds, then try **once** more. If it fails again, or refuses because of a code: photo, stop.
- ☐ **3.6 DPF regeneration.**
  - Wrench → `Diesel Particulate Filter (DPF) Static Regeneration` → Play → **follow the screen**.
  - Bonnet open. Stay with the car. Don't touch the pedals.
  - It takes about **30–60 minutes**. The engine speed rises by itself and the exhaust gets very hot.
  - **Take a phone photo of the FORScan screen every 5 minutes.** Don't switch screens or try to record while it runs.
  - **If it stops early or shows an error:** photograph the message. Mazda's procedure is to hold about **3,000 rpm for 1 minute**, then idle or switch off. Don't start it again. Send me the photo.
  - **If it refuses to start:** photo, stop. Don't force it. (A refusal would point to a professional DPF clean.)
- ☐ **3.7 DPF "after" test.** Exactly the same as 3.3. Save as `R4 DPF after`. Write down PM_ACC and DPF_REG_CNT (it should go up from 105).
- ☐ **3.8 Final code read.** Save as `R5 after regen`.

**You don't need to judge the DPF at the car.** I'll compare the before and after files at the same engine speeds, and tell you whether the DPF is clean or needs a professional clean.

# 7. Part 4 — oil and filter change

Mazda's figures for this engine (workshop manual, "Engine oil replacement, SKYACTIV-D 2.2"):

| Item | Mazda says |
|---|---|
| Oil | **ACEA C3**, 0W-30 or 5W-30 (or Mazda's own DPF oils). C2/C3 on the can is fine; **C2 alone is not** |
| Amount | About **5.1 litres** with a new filter |
| Fill to | The **F mark** on the dipstick |
| Drain | Oil warm, **60 °C or more**; engine off for at least 5 minutes |
| Sump plug | **New gasket**, tighten to **30–41 N·m** |
| Afterwards | Oil data reset → wait 20 seconds → clear the codes |

## If a garage does it

Tell them:

- oil **and** filter, **ACEA C3** 0W-30 or 5W-30, filled to the **F mark**;
- **keep a jar of the old oil** for you;
- **don't clear codes, don't reset anything, don't spray any cleaner on the MAF sensor or into the air intake.**

Then do the FORScan oil reset yourself (end of this part).

## If you do it yourself: buy

- **Oil:** ACEA C3 5W-30 or 0W-30, **6 litres** (5 L + 1 L). The Triple QX C3 5W-30 you used last time meets this.
- **Oil filter:** MANN **W 7061**, the match for Mazda **SH01-14-302A**, or another brand's match for that number. Check it against your car when ordering.
- **New sump-plug gasket:** the small metal crush washer on the sump drain plug. Mazda **9956-41-400** (Mazda's parts lists include the 2.2 diesel), about £1–2. Buy 2 or 3. On Autodoc it is called "Seal ring, oil drain plug". Pick it with your car selected and check it is for the **M14** plug.

## Tools

- Ramps, or a jack **plus axle stands**, and wheel chocks. **Never go under a car held only by a jack.**
- A socket or spanner for the sump plug.
- A **filter wrench that fits the W 7061**.
- A torque wrench (the sump plug is 30–41 N·m).
- A drain tray (7 litres or more), funnel, gloves, rags, **a clean jar** for a sample, and a container for the old oil.

## Steps

1. Oil warm (Mazda: 60 °C or more), engine off for at least 5 minutes. After the regeneration, wait about 20–30 minutes: **the exhaust is extremely hot**. Wear gloves.
2. Chock the wheels and lift the car safely.
3. Open the oil filler cap (it helps the oil drain).
4. Remove the **service hole cover** in the front under-cover (it is there for draining the oil).
5. Undo the sump plug. **Catch a jar of oil** from the middle of the flow, put the lid on, and label it "old oil".
6. Let it drain until it only drips. Fit the **new gasket**, refit the plug, and tighten to **30–41 N·m**.
7. Change the filter. Wipe the housing face, oil the new seal, and fit it as the filter's own instructions say.
8. Refit the service hole cover. Lower the car onto **level ground**.
9. Pour in about **4.5 litres**, wait 2 minutes, and check the dipstick. Top up a little at a time to the **F mark** (about 5.1 L in total). **Never above F.**
10. Start the engine. The oil light must go off within a few seconds. Idle for 1 minute and look for leaks under the car. Switch off.
11. Wait 10 minutes, check the dipstick again, and top up to F if needed. **Photo.**
12. Take the old oil to the council recycling centre.

## Then tell the car (FORScan)

1. Ignition ON, engine off. Wrench → `Reset Engine Oil Deterioration Learned Value` (FORScan's name for Mazda's oil data reset) → Play → follow the screen. Photo of the result.
2. Wait 20 seconds.
3. Clear the codes (Mazda's last step), **but only if Part 3 is already done.** If Part 3 is still to come, skip this: step 3.4 clears them.

# 8. Part 5 — optional: tyre-pressure light

The light comes from ABS code C1031 ("missing calibration").

1. Set the tyres cold to the door label (step 1.4).
2. Use the method in your handbook, **or** FORScan: Wrench → ABS `Tire Pressure Monitoring System Reset` → follow the screen.

# 9. Part 6 — the next few days

- Drive normally. No motorway "burn-off" is needed.
- After **2–3 drives**: read the codes, save them, and send them to me. **P0101 must not come back.**
- **If P0101 does come back** with the EGR working, the next suspects are the **MAF sensor** (cleaned with throttle cleaner) and an **air leak after the MAF**. Don't buy or replace anything before we've checked. If a new MAF is ever needed, buy a genuine one, not a cheap copy.
- Within the next **200–400 km**, the car should clean the DPF by itself. REG_DIS will drop back to near 0, and DPF_REG_CNT will go up.
- **Every week:** a dipstick photo.
- **Second oil and filter change after 1,000–1,500 km.**
- Still to ask the garage: why were both EGR plugs unplugged?

# 10. What each value means

| Name | What it is | 10 December | What we want |
|---|---|---|---|
| ECT | Coolant temperature | 84 °C warm | 80–95 °C warm |
| RPM | Engine speed | 750–850 at idle | |
| MAF | Fresh air coming in (g/s) | 2–6 at idle | Low at idle is normal while the EGR is open |
| MAP | Pressure in the intake (kPa) | 100 = no boost | Rises under load |
| EGRP / EGRP_ACT | EGR valve: asked / actual (%) | Follow each other | Must follow each other |
| EGR_C_BP / EGR_C_BP_ACT | Bypass valve: asked / actual (%) | Follow each other | Must follow each other |
| ISV_DSD / ISV_ACT | Intake flap: wanted / actual (°) | Follow each other | Must follow each other |
| PM_ACC | Soot in the DPF (g/L) | 9.3 | Under about 1 after the regeneration |
| PM_GEN | A second soot figure (g/L) | 23.5 | Goes down |
| DP_DPF | Exhaust pressure across the DPF (kPa) | About 14 at medium flow | Much lower after the regeneration |
| EXHTEMP1 / 2 | Exhaust temperatures (°C) | 117–302 driving | Very high during the regeneration |
| EXHPRES1 | Exhaust pressure (kPa) | | |
| REG_DIS | km since the last regeneration | 852 | Near 0 after |
| DPF_REG_CNT | Regenerations ever done | 105 | Goes up by 1 |
| REG_REQ_A / F | Regeneration requested (automatic / forced) | Off | |
| DPF_LMP | DPF light | Flashing | Off |
| BATT_V | Battery voltage | 13.9–14.0 V running | Over 13.5 V running |
| OIL_DIL | Computer's fuel-in-oil estimate | 0 g | Not believable |
| OILCHG_DIS | km since the oil data reset | 6,536 | 0 after the oil reset |

Sources for the oil figures in Part 4: Mazda workshop manual "Engine oil replacement [SKYACTIV-D 2.2]" (mazda3.neocities.org, page id0111s6800400) and Mazda's official owner's manuals for the same 2.2 diesel (owners-manual.mazda.com). The MANN W 7061 = SH01-14-302A match comes from parts cross-reference lists; check it when you order.

# 11. Never press (taken from your FORScan screens)

**Service procedures (wrench):**

| Don't press | Why |
|---|---|
| Reset the Diesel Particulate Filter Learned Values | Mazda's very last step, only when everything is clean and there are no codes. **Only when I say.** |
| Turbocharger Initialization · EGR Initialization · ETB Initialization | Not needed. The EGR works |
| Change Fuel Injector Correction Factors | Wrong values make the engine run badly |
| Reset Fuel Injector Adaptation · Reset All Adaptations · Reset O2 Sensor Adaptation · Reset MAF Sensor Adaptation · Reset Fuel Pump Adaptation | They wipe values the engine has learned |
| Any "Module Reboot" | Not needed |
| ABS calibrations (lateral, longitudinal, yaw, pressure) · Auto Leveling Sensors Calibration · FSC Dynamic / Static aiming · SSU Special Ignition ON | They need special set-ups |

- The whole **Configuration and Programming** screen (chip icon): never.
- **No sprays:** never throttle, carb or brake cleaner, or "easy start", on the MAF sensor or into the air intake. If the MAF ever needs cleaning, use only a spray sold as MAF cleaner, or leave it alone.
- **Tests** screen (clipboard): not needed.

**OK to use:**

- Injector Calibration
- Diesel Particulate Filter (DPF) Static Regeneration
- Reset Engine Oil Deterioration Learned Value
- Read Fuel Injector Correction Factors
- ABS Tire Pressure Monitoring System Reset

# 12. What to send me

| Step | Send |
|---|---|
| Part 1 | Dipstick and coolant photos (oil drop the next day) |
| Part 2 | `R1 before clear`, and which warning light went out |
| 3.3 | `R2 DPF before` |
| 3.4 | `R3 after clear`. **Stop here if the go rule says stop** |
| 3.6 | The photos taken every 5 minutes |
| 3.7, 3.8 | `R4 DPF after`, `R5 after regen` |
| Part 4 | Dipstick photo afterwards, oil-reset photo. **Keep the jar of old oil** |

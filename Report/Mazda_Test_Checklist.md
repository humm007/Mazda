---
title: "Mazda3 2.2 diesel — step-by-step test checklist"
subtitle: "Version 1 · 7 December 2026 · FORScan 2.3.72 + OBDwiz · one OBDLink USB adapter"
---

# How to use this checklist

- Work through the sessions **in order**. Tick each box ☐ as you go.
- Each step says **Do**, **Look for** and **What it means**.
- Save every file into `C:\Mazda_check\Session_1`, `Session_2` … (the same `C:\Mazda_check` folder you used before, one sub-folder per session). Never delete or overwrite a file.
- Write the **clock time and odometer** next to every step in a notebook or phone note. That is how we line up the logs with what you did.
- After each session, tell me. I copy the files into `Raw_Data` with checksums, analyse them, and tell you which branch of the plan you are on **before** you start the next session.

# 0. Safety and ground rules (read once)

- ☐ The DPF light is **flashing**. Mazda's handbook says: have the car inspected immediately; engine power is limited. Until Session 5 is done, only short, gentle local drives. **No motorway run to "burn it off"** — regeneration is blocked by the PCM, so it cannot work.
- ☐ Engine running = **outdoors only**.
- ☐ **Never use the laptop while driving.** For the road test you need a passenger.
- ☐ **One app at a time.** Close FORScan completely before opening OBDwiz, and the other way round. Both apps use COM1, which CrossOver points at the same USB adapter, and OBDLink's own support page says the adapter can only talk to one app at a time. Do not use two adapters on a Y-splitter: both tools would see each other's replies and could interrupt a regeneration.
- ☐ **Don't clear codes and don't run any service function** until a step tells you to. In particular, never run "Reset All Adaptations" or "Reset MAF Sensor Adaptation".
- ☐ Laptop on mains power. Stop the Mac sleeping during tests (open Terminal and run `caffeinate -d`; press Ctrl-C when finished).
- ☐ Your battery showed 75 % state of charge. Keep ignition-on/engine-off sessions under about 15 minutes, or connect a battery charger.
- ☐ **Soot stop rule.** Regeneration is blocked, so every minute of running adds soot. Your cold log rose 8.87 → 8.94 g/L in about 2.5 minutes, most of it during a few seconds of free revving.
  - Write down **PM_ACC at the start and end of every session.**
  - **Stop the engine and send me the data** if PM_ACC goes up by more than 1.0 g/L in one session, reaches 10.5 g/L, or the engine (MIL) light comes on. Mazda sets the engine-light code P2463 at 13 g/L.
  - Keep idling and revving to what each step asks for, no more.

# 1. What we know, and the four open questions

**The chain so far (supported by your data):**

1. **P0101** (air-flow plausibility) set while you were lifting off at 63 km/h. Mazda only runs this check on overrun: no fuel injected, 1,000–3,500 rpm, EGR commanded shut (under 1 %), intake shutter at 53°, boost under 200 kPa, charge air under 60 °C. It sets when the measured air flow stays out of range for 5.2 seconds.
2. P0101's safety mode **stops EGR, stops DPF regeneration, stops i-stop and cuts torque**.
3. With no regeneration for **827 km**, soot passed 10 g/L → **P2458** ("DPF excess accumulation"): flashing DPF light, power limited.
4. The ABS/DSC unit then logs "invalid data from PCM" (U0401), which lights **DSC, SCBS and TPMS**. TPMS is also "missing calibration" (C1031).

**Four open questions this checklist answers:**

| # | Question | Main test |
|---|---|---|
| Q1 | What makes P0101 fail? EGR valve or bypass valve not sealing / not reporting position, air leak after the MAF, MAF sensor, intake carbon, worn exhaust camshaft | Session 2 (warm stationary), then 3 and 4 |
| Q2 | Is the DPF only full of soot (regeneration can fix it) or blocked with ash / damaged (clean or replace)? | Session 2 pressure readings, Session 5 |
| Q3 | Is the oil really rising, and why (fuel? coolant?) | Steps 1.1–1.2, 2.8–2.9 |
| Q4 | Is the PCM software genuine and the latest Mazda version? | Section 9 (dealer calibration check) |

**New finding from your cold recording — correction to what I said before:**

- The PCM ramped the EGR cooler **bypass valve command from 0 % to 48 %**, but its **"actual position" stayed fixed at 100 %**. The main EGR valve's actual position read **"error"** the whole time.
- The generic OBD reading "EGR error 99.2 %" means, by the OBD standard (SAE J1979), **"commanded 0 % but actual above 0 %"**. Last time I called it normal. **That was not verified — please disregard it.**
- Mazda's manual says the actual position must follow the command (0–90 %). So either this is a placeholder value while the engine is cold or in safety mode, or the PCM is not getting valid position feedback from a valve (connector, wiring, wrong or faulty used valve). **Step 2.4 settles it.**
- **Also:** in the 26 drive cycles since the PCM was last reset, the PCM's own EGR self-check counters read **0 of 0**. The EGR monitor never once found its conditions met. That fits EGR being switched off, by P0101's safety mode or by non-standard software. It is not proof, but it is why the software check (section 9) is on the list.
- Why the cold data cannot settle Q1: Mazda keeps EGR shut below 55 °C, so the EGR could not be tested in your cold run. You need a **warm** engine.

# 2. Short answers to your questions

**Can I run both apps at the same time?** No. One adapter can serve only one app (see section 0). Use them one after the other.

**Is OBDwiz better than FORScan?** Not for this car.

- **OBDwiz** reads only the standard data every car must give: about 70 generic values on your car, emission-confirmed codes, readiness, Mode 06 self-test results and Mode 09 (VIN, software ID, CVN, counters). It **cannot** see Mazda's own values (soot load, regeneration state, real EGR positions, DPF lamp, oil dilution), it did not show P2458, and it cannot run service functions.
- **FORScan** reads all 182 Mazda PCM values plus the generic ones, scans every module and runs the service functions.
- **Plan:** FORScan is the main tool. OBDwiz is for its saved reports at the start of a session, and for a fast generic log.

**What is the OBDwiz Console?** A raw terminal that sends typed commands straight to the adapter. It is **not** for coding. The only commands to use there are `ATRV` (battery voltage at the socket) and `STI` (adapter version). Hand-typed diagnostic requests can clear codes, reset modules or move actuators, so don't send anything else.

**The "control" option — worth trying?** Yes. This is **output control** (Mazda calls it "active command" or "simulation"): you command a part, for example EGR valve to 50 %, and watch what happens.

- FORScan has it in Live data: change the PID **Type from "Read" to "Control"**.
- Nobody has documented which parts your PCM lets FORScan control. **Step 1.7 checks this on your car.**
- Mazda's dealer tool (IDS) can command the EGR valve, the bypass valve, the intake shutter and an injector cut.
- Rules: engine idling, car stationary, one item at a time, back to automatic afterwards, never during a regeneration.

**Install Mazda's official software, then regenerate from it?**

- **Which tool:** for a Mazda3 BN, Mazda's dealer tools are **IDS** (full diagnosis + active commands) and **MMP** (module reprogramming only). The newer MDARS does not cover your model.
- **What it needs:**
  - a paid subscription through Mazda Europe's independent-operator portal (`portal.mazdaeur.com`) or a reseller (one reseller lists MMP at €55 for 3 days; IDS for UK/EU at about £2,320 a year);
  - for IDS, a genuine Mazda **VCM II** interface;
  - a real **Windows 10/11 Pro** PC — it will not work under CrossOver.
- **My advice:** not worth it for you. A failed reflash can brick the PCM, and a reflash wipes the freeze frames and learned values we are using as evidence. Ask a Mazda dealer for a **calibration check** instead (section 9); they only update if Mazda has a newer official file.
- **Avoid** cracked IDS / clone VCM kits: they are pirated, and clones are known to fail in the middle of programming.
- **Regeneration doesn't need Mazda software.** FORScan already does it (DPF Static Regeneration), plus injector calibration, EGR initialisation and the oil reset. None of these needs the Extended licence.

**Who did the "software" and what does "format" mean?** See Appendix D (questions for Garage 1) and section 9.

# 3. One-time setup at home (≈ 30 min)

## 3.1 FORScan settings (gear icon → General / Connection)

- ☐ **Debug mode:** leave ON (it writes more detail to FORScan.log, which I preserve).
- ☐ Measurement **Metric**, CSV delimiter **Semicolon** — keep as they are.
- ☐ **CSV timestamps → Absolute**, so every log carries real clock time that matches your notes.
- ☐ **Connection tab:** if it lets you choose the port, pick the COM1 / USB adapter instead of automatic. Your FORScan.log shows it wastes about 5 seconds trying Wi-Fi on every connect. Screenshot the tab if unsure.
- ☐ **Licence:** none of the functions in this plan needs FORScan's Extended licence. FORScan's official list of Extended-only functions is PATS, DPS6 gearbox learning, and Configuration & Programming.

## 3.2 FORScan PID profiles (create them at the start of Session 1 — the PID list only appears when connected)

FORScan reads values **one at a time**: 10 values are read 10 times slower than 1. So we use **small profiles**. FORScan saves its profiles in a coded format I cannot write for you; tick these by hand once and save each one.

**How:** Live data (oscilloscope icon) → choose PCM → tick the names below → press the **save icon under the list** → type the profile name. If a name appears twice (MAF, MAP, EGRP, IAT do), tick both.

| Profile name | Tick these (FORScan short names) | Used in |
|---|---|---|
| **A_EGR_Air** | RPM, ECT, VSS, MAF, MAP, EGRP, EGRP_ACT, EGR_C_BP, EGR_C_BP_ACT, ISV_DSD (°), ISV_ACT (°), PM_ACC | 2.1–2.4, 3.1, Session 4 |
| **B_DPF_Regen** | RPM, ECT, DP_DPF, EXHPRES1, EXHTEMP1, EXHTEMP2, PM_ACC, PM_ACC_DSD, PM_GEN, REG_REQ_A, REG_REQ_F, DPF_LMP | 2.5, Session 5 |
| **C_Boost_Fuel** | RPM, APP_D, LOAD, MAF_V, MAP, BP_A_CMD, IAT, WGV, REGV, FRP, FRP_DSD | 2.6 |
| **E_Brake_Clutch** | RPM, VSS, BOO, BPA, CLU_SW, CPP/PNP | 1.9 |
| **D_All** | your existing "profile PCM all" (all 182 values) — 60-second snapshots only | 1.10, 2.7 |

**To record:** press play (start) → do the test → stop → floppy-disk icon → file type **CSV** → save into the session folder. FORScan also keeps its own `.fsl` copy; keep both.

## 3.3 OBDwiz settings

- ☐ Settings → **PID Monitor**:
  - tick **Combine SAE PID Requests** — it asks for several standard values in one message, which is faster and read-only;
  - tick **Fast Polling** — if any values go blank, untick it again;
  - keep **Try Unsupported PIDs** off and dwell at **0 ms**.
- ☐ Logs → **Data Logging** → **Load Configuration** → browse to:
  `Y:\Desktop\Mazda_CK66JYB_Diagnostics_2026-12-07\Setup_Profiles\OBDwiz_Generic_Fast.logcfg`
  (In CrossOver, **Y:** is your Mac home folder.) Check that 31 items appear (list in Appendix B).
  - This file is **untested**. I built it in OBDwiz's own format, using the PID codes OBDwiz wrote in your files. If it fails to load, or items are missing, add them by hand from Appendix B (type part of each name into OBDwiz's search box) and press **Save Configuration**.
  - If Y: shows a permission error, copy the file in Finder into the bottle's C: drive (CrossOver → the OBDwiz bottle → Open C: Drive → `Mazda_check`) and load it from `C:\Mazda_check`.
- ☐ CSV Log File Path: `C:\Mazda_check\Session_N`. Type: **All**.

## 3.4 Kit list

Battery charger or maintainer (recommended) · multimeter · torch · phone camera · notebook · ruler · white printer paper or a coffee filter (blotter test) · kitchen roll · gloves · tyre pressure gauge · optional oil-analysis kit.

# 4. Session 1 — engine OFF, at home (≈ 60 min, no driving)

**Goal:** a clean baseline, the visual checks, and an inventory of what FORScan can do on your car.

- ☐ **1.1 Cold oil and coolant level.** Car parked overnight on level ground.
  - **Do:** pull the dipstick, wipe it, push it fully home, pull it again. Photograph it against a ruler and note the millimetres above MAX. Smell the oil. Check the coolant level in the expansion tank and photograph it.
  - **Means:** this is your baseline. Coolant below its mark, or dropping later, raises the "coolant in oil" question.
- ☐ **1.2 Blotter (paper spot) test.**
  - **Do:** put one drop from the dipstick onto white paper or a coffee filter, held only at its edges (for example over the rim of a glass). Leave it 24 hours, then photograph it.
  - **Look for and what it means:**
    - a clear, see-through outer ring, or several rings → **fuel in the oil**;
    - a black, pasty centre or a yellowish ring → possible **coolant**;
    - an even dark spot with no halo → normal soot.
  - This test is yes/no only. The lab test (2.9) gives a percentage.
- ☐ **1.3 Battery resting voltage.** Multimeter on the battery terminals in the morning, before unlocking the car.
  - **Means:** 12.4 V or more is good; 12.2–12.4 V is weak; under 12.2 V, charge it and have it load-tested. A weak i-stop battery can cause odd warning lights.
- ☐ **1.4 Recall check.** Ask any Mazda dealer to check outstanding recalls for your VIN (or use Mazda UK's website if it offers a recall check).
  - **Why:** two UK recalls exist on this engine family:
    - **R/2018/236:** the vacuum pump may wear prematurely.
    - **R/2018/289:** loose injector nuts.
  - Find out whether they apply to your car and whether they were done. On this engine a worn exhaust camshaft (which drives the vacuum pump) is a known cause of P0101.
- ☐ **1.5 Under-bonnet visual check** (engine cold). Photograph everything.
  - **EGR valve and EGR cooler bypass valve:** photograph the labels and part numbers. Are both connectors fully latched, and is each on the right valve? Both are unplugged at the same time during removal, so a swap is possible. Look for soot or oil leaking at the valve flanges.
  - **DPF pressure sensor and its two pipes:** cracks, splits, melted spots, loose ends, pipes swapped. This is Mazda's first check for P2458.
  - **Intake:**
    - air filter condition;
    - air-box clips;
    - MAF connector latched;
    - every hose and clamp from air box → turbo → intercooler → intake shutter → manifold. Oily residue at a joint marks a leak point.
  - **Injectors:** a black tar crust around an injector clamp means combustion gas is leaking past that injector's seal.
  - **Turbo:** wet oil on the pipes around it.
  - **Signs of recent work:** new parts, cable ties, cut or taped wires.
- ☐ **1.6 FORScan full code read.** Ignition ON, engine off (last time FORScan said "Unable to find PCM" when the ignition was not on). Connect → DTC → read all modules → **save** (txt). **Do not clear.**
  - **Means:** shows whether anything changed since 7 December.
- ☐ **1.7 Inventory of FORScan's tests and controls.** Screenshot all three and send them to me:
  - the **Tests** list (clipboard icon), with the PCM selected;
  - the **Service functions** list (wrench icon);
  - in Live data, change Type from **Read** to **Control** and screenshot which PCM items are offered.
  - **Means:** only a connected FORScan shows the exact names and which actuators it can command on your PCM. I will then give you the exact clicks for Sessions 3 and 5.
- ☐ **1.8 Create profiles A, B, C, E** (section 3.2).
- ☐ **1.9 Brake and clutch switch test.**
  - **Do:** profile E, record. Press and release the brake pedal 6 times slowly, then the clutch 6 times. Save.
  - **Look for:** BOO and BPA (both read High/Low; I believe they are the two brake-switch signals, so check FORScan's description column) each change cleanly on every press, with no flicker or missed press. CLU_SW changes with the clutch.
  - **Means:** a faulty brake switch has been reported as the fix for P0101 plus warning lights on one of these engines (a £20 part). Your first lights came on while braking.
- ☐ **1.10 All-values snapshot.** Profile D, 30 seconds, engine off. Save the CSV.
- ☐ **1.11 OBDwiz reports.** Close FORScan, open OBDwiz, connect. Save each of these:
  - Diagnostics → Trouble Codes → Refresh → Save;
  - Freeze Frame → Save;
  - Monitors → Monitor Tests → Refresh → Save;
  - On-Board Monitoring → Refresh → Save;
  - Vehicle Information → Save;
  - Diagnostics → Console → type `ATRV` → write down the voltage.
  - Close OBDwiz.
- ☐ **1.12 TPMS reset.** Set tyre pressures cold to the door-pillar label. Ignition ON, hold the TPMS set switch until the TPMS light flashes twice and a beep sounds.
  - **Means:** clears C1031 "missing calibration" and that warning light. Do this only after 1.6, so the code is recorded first.
- ☐ **1.13 Send Garage 1 the questions in Appendix D** (in writing).
- ☐ **1.14 Send me the Session_1 folder and photos.**

# 5. Session 2 — warm stationary test (outdoors, ≈ 75 min) — the most important session

**Goal:** answer Q1 and most of Q2 **without driving**.

- ☐ **2.1** FORScan, ignition ON, load profile **A_EGR_Air**. **Start recording, then start the engine.** Note the time.
- ☐ **2.2 Warm up at idle.** A/C, lights, fan and heated screens off. Note ECT every 5 minutes.
  - **Target:** coolant (ECT) **70 °C or more** (80 °C is better). EGR control and any regeneration need at least 70 °C.
  - **If still under 70 °C after 30 minutes:** hold about 1,500 rpm steady for 5–10 minutes. If that isn't enough, make one gentle 10-minute local drive at light throttle, then carry on.
  - **Look for:** from about 55 °C, EGRP (the EGR command) should start moving above 0 %.
- ☐ **2.3 Test sequence** (profile A still recording). Write down the clock time at the start of each part:
  a. 2 min idle
  b. 2 min steady **2,000 rpm**
  c. 1 min idle
  d. 2 min steady **2,500 rpm**
  e. 1 min idle
  f. **5 lift-offs:** rev to 3,000 rpm, hold 3 s, let go of the pedal completely, let it fall to idle, wait 10 s, repeat.

  Then stop and save as `S2_A_EGR_Air`.
  - **Why the lift-offs:** on release, fuel is cut and the EGR is commanded shut, which are the same conditions as Mazda's P0101 check. The drop is too short (under 5.2 s) to set the code stationary, but it gives me the numbers.
- ☐ **2.4 Key result: EGR position feedback** (look at the screen, and I'll check the file):

| What you see (warm) | What it means | Next |
|---|---|---|
| EGRP_ACT shows real numbers that follow EGRP, and EGR_C_BP_ACT follows EGR_C_BP | Feedback works; the cold readings were placeholders | Go to the MAF checks below |
| EGRP_ACT still "error", or EGR_C_BP_ACT stuck at 100 while the command moves | The PCM is not getting valid position feedback from that valve. Prime suspects: connector or wiring, wrong part number, or a faulty used valve | Steps 3.2 and 3.4, then repeat 2.3 |
| EGRP (the command) never leaves 0 %, even warm at 2,000 rpm | EGR is switched off: P0101's safety mode, or non-standard software. The main valve's feedback cannot be judged this way (bypass valve still can, if its command moves) | Step 3.1 output control (or IDS), and move the **dealer calibration check (section 9) up**, before Session 4 |

  - **Mazda's warm reference values (workshop manual):** EGR about 0 % at idle and about 60 % at 2,000 rpm.
  - **MAF** should fall clearly when the EGR opens and rise again when it shuts (on the lift-offs). If MAF hardly changes when the EGR command changes, the valve is not moving or the passage is blocked.
  - **On each lift-off (EGR commanded shut),** I compare MAF with the air the engine should breathe, worked out from rpm, MAP and IAT. MAF clearly **low** with the EGR shut means either exhaust is getting in (EGR not sealing) or air is getting in **after** the MAF (a leak). That is exactly what P0101 detects.
- ☐ **2.5 DPF pressure.** Load profile **B_DPF_Regen**. Record 2 min idle + 2 min 2,000 rpm + 1 min idle. Save `S2_B_DPF`.
  - **Look for:** DP_DPF at warm idle and at 2,000 rpm.
  - **Reference (a CX-5 2.2D at 122k km, FORScan forum):** right after a regeneration about 0.2–0.3 kPa at idle and 0.9 kPa at 2,000 rpm; just before one about 1.2 kPa and 9 kPa. FORScan staff say a clean DPF stays under about 5 kPa.
  - **Yours:** 6.2–6.5 kPa at **cold** idle. Cold gas gives *lower* readings than hot gas, so expect a higher number warm.
  - Also note: is PM_ACC rising? Are REG_REQ_A/F "On" (the PCM wants a regeneration but is blocked)?
- ☐ **2.6 Boost and fuel.** Profile **C_Boost_Fuel**: 2 min idle + 2 min 2,000 rpm + 3 quick revs. Save `S2_C_Boost_Fuel`.
  - **Look for:** MAP follows BP_A_CMD, and FRP (fuel rail pressure) follows FRP_DSD.
- ☐ **2.7 All-values snapshot.** Profile **D_All**, 60 s at warm idle. Save `S2_D_All`. This captures the warm learning values, counters and oil-dilution estimate.
- ☐ **2.8 Warm oil level.** Switch off, wait 10 min on level ground, check the dipstick, photograph it against the ruler and compare with 1.1.
- ☐ **2.9 Oil lab test (recommended — the only 100 % answer for the oil).**
  - **Do:** within 30 minutes of switching off, draw a sample through the dipstick tube with the kit's pump and post it.
  - **Choose a test that includes fuel dilution and glycol (coolant):**
    - The Oil Lab "Platinum", about £70, lists both;
    - Millers VISION, about £48;
    - ODJ Solutions, from about £33.
    - Confirm "fuel %" is included before you buy.
  - **Means:** the lab report gives its own warning limits for fuel %. As a rough forum rule, every 3–5 % of fuel thins the oil by about one viscosity grade. Any glycol is serious.
- ☐ **2.10 Code read.** FORScan DTC, all modules → save `S2_DTC`. Look for new codes, and the P0101 status (test complete / not complete).
- ☐ **2.11 Send me the Session_2 folder.** I work out the air-flow maths and tell you which branch you're on.

# 6. Session 3 — controls and service functions (stationary; only after I've seen Session 2)

- ☐ **3.1 Output control test** (only if step 1.7 showed EGR / bypass / intake-shutter controls).
  - **Do:** engine warm and idling, profile A recording. Command the EGR valve 0 % → 20 % → 50 % → back to automatic, 20 s at each step. Then the same for the bypass valve.
  - **Look for:** the actual position follows the command; MAF falls as the EGR opens and recovers when it shuts.
  - **Means:** proves the valve moves, flows and closes. If FORScan offers no controls, this test needs IDS (section 9).
- ☐ **3.2 EGR Initialization** (FORScan service function).
  - **When:** only if Garage 1 cannot confirm it was done after fitting the used valves, or if step 2.4 showed a feedback problem. Mazda's manual requires it after replacing the bypass valve.
  - **After it:** repeat step 2.3 with profile A.
- ☐ **3.3 Smoke test** (any garage with a smoke machine). Smoke is pumped into the intake with the engine off; leaks show as smoke. This settles the "air leak" branch.
- ☐ **3.4 Multimeter check of the valve sensors** (only if 2.4 showed a feedback fault). Mazda's manual gives these with ignition ON:
  - bypass valve position sensor: **0.65–1.30 V**;
  - main EGR valve: **1.05–1.35 V** (from a search snippet, less certain).
  - Use the workshop-manual page for the pin-out. Compare the used valve with the spec.
- **Don't:** unplug the MAF with the engine running (it only adds codes), or spray cleaners into the intake blindly.

# 7. Session 4 — road test for P0101 (only if Sessions 2–3 don't settle it)

Mazda's own confirmation drive is **10 lift-offs on engine braking from 60 km/h**.

- ☐ **4.1** A passenger runs the laptop. Engine warm. FORScan profile **A_EGR_Air** recording **before** you set off.
- ☐ **4.2 The lift-offs.** On a quiet 40 mph road: 3rd gear, accelerate to 60 km/h (37 mph), then lift off completely and coast in gear down to about 25 km/h (about 1,000 rpm). No clutch, no brake. The passenger notes the time of each one. Repeat 10 times.
- ☐ **4.3** Stop safely, save the log, then FORScan DTC read → save.
  - **Look for:** P0101 back (pending or confirmed), or its status now "test complete" without failing.
- ☐ **4.4 Optional second run with OBDwiz** (close FORScan first): logging profile `OBDwiz_Generic_Fast`. It samples MAF, MAP and commanded EGR faster than FORScan.
- ☐ **4.5** Note which warning lights came on. Send me the folder.

# 8. Session 5 — fix, then clean the DPF (always last)

**Start only when all of these are true:**

- ☐ the cause of P0101 is found and fixed;
- ☐ no stored codes except P2458 / P2463 (the PCM refuses a forced regeneration otherwise);
- ☐ the DPF sensor pipes are OK;
- ☐ the oil level is known and **below X**.

**Oil first or after?** A 34–60-minute stationary regeneration adds fuel to the oil. If the oil is at or near X, or the lab found high fuel, **change the oil and filter before the regeneration**. Otherwise change it right after.

**Soot question:** PM_GEN reads 22.9 g/L, which is above Mazda's 17 g/L "no regeneration" level, while PM_ACC reads 8.9 g/L. If FORScan refuses the static regeneration, **do not force it**. That means a DPF off-car clean or replacement by a specialist.

- ☐ **5.1** Clear codes with FORScan. Idle 5 min, read again. Only P2458 back? Then continue.
- ☐ **5.2 Injector calibration** (FORScan; Mazda calls it "injection amount correction"; it is step 2 of Mazda's P2458 procedure).
  - **Conditions:**
    - coolant 70–95 °C, intake air 0–65 °C, fuel 20–80 °C;
    - A/C and all electrical loads off, pedals released, neutral;
    - no codes other than P1200 / P167B.
  - It can sit at "2 %" for about 5 minutes; that is normal.
  - If it fails: ignition off for at least 15 s, then retry.
  - Mazda's injector page says "no codes other than P1200/P167B", yet Mazda's own P2458 procedure runs this step with P2458 stored. **If FORScan refuses because a code is stored, stop and send me the exact message.** Don't keep clearing codes to force it.
- ☐ **5.3 DPF Static Regeneration** (FORScan).
  - **Set-up:** outdoors, bonnet open, nothing flammable near the exhaust, no electrical loads, laptop on mains with sleep off, stay with the car. Record profile **B_DPF_Regen** the whole time.
  - **Duration:** about 34 min, or about 60 min in "long mode".
  - **Look for:** exhaust temperatures rising and staying high, PM_ACC falling below about 1 g/L, DPF_REG_CNT going up by 1, REG_DIS dropping back to about 0.
  - **If it aborts:** Mazda says hold 3,000 rpm for 1 minute, then stop.
- ☐ **5.4 Proof.** With profile B, warm, read DP_DPF at idle and 2,000 rpm.
  - **Pass:** close to the CX-5 reference (about 0.2–0.3 kPa at idle, about 1 kPa at 2,000 rpm).
  - **Still high:** ash or a damaged DPF → off-car clean or replacement.
- ☐ **5.5 Mazda's closing steps** (P2458 procedure, step 8 in the workshop manual), only after **all** of these:
  1. the regeneration succeeded and 5.4 passed;
  2. codes cleared;
  3. a fully warm drive;
  4. a re-read shows **no codes at all**.

  Then, exactly as Mazda lists it: **injector calibration again**, then **"Reset the Diesel Particulate Filter Learned Values"**. Never run the DPF reset on its own or while P2458 is stored: it would wipe the soot estimate without the soot actually being removed.
- ☐ **5.6 Oil change.** Oil and filter with the low-ash oil grade in your owner's handbook (ACEA C2/C3 class). Then FORScan "Reset Engine Oil Deterioration Learned Value". Photograph the dipstick afterwards.
- ☐ **5.7 Final check.** Clear codes, scan all modules, check the lights.
  - **Then watch** REG_DIS: normal is about 200–400 km between regenerations, with DPF_REG_CNT going up.

# 9. Only a Mazda dealer or specialist can do these

- ☐ **Calibration check (answers Q4).**
  - **Ask:** is **SHBM-188K2-G** the latest calibration for my VIN, and does CVN **E78B8308** match Mazda's record? Ask for a printout.
  - Update only to an official Mazda file, and only after our evidence is saved.
- ☐ **IDS active commands**, if FORScan offers no controls: EGR valve, bypass valve, intake shutter.
- ☐ **Smoke test; DPF off-car clean (thermal) or flow test; camshaft inspection** — the last only if the other tests point to it.

# 10. Decision table — results → meaning → next step

| Result | Most likely meaning | Next step |
|---|---|---|
| Warm: EGR actual does not follow command | Valve position feedback fault (connector, wiring, wrong or faulty used valve) | Check part numbers and connectors → EGR Initialization → retest; then a new correct valve |
| Warm: EGR command stays at 0 % even at 2,000 rpm | EGR switched off (P0101 safety mode or non-standard software) | Output control / IDS test of the valve; dealer calibration check before anything else |
| Feedback OK, but MAF clearly low on lift-off with EGR shut | EGR not sealing, or air leak after the MAF | Output-control test (3.1), smoke test (3.3) |
| MAF erratic, or MAF_V odd | MAF sensor, its connector, or the air filter | Inspect and clean the connector; filter; only then the sensor |
| All of the above OK, but P0101 returns on the road | Intake carbon, worn exhaust camshaft (check recalls), brake switch | Intake clean / camshaft inspection by a specialist |
| P0101 does not return in 10 lift-offs | The fault was probably the used-part fitting or initialisation | Session 5 |
| Regeneration refused, or DP_DPF still high after it | Ash, damage, or soot too high | DPF off-car clean or replacement |
| Blotter or lab shows fuel | Fuel dilution | Oil change. If the level keeps rising with no regenerations → injectors |
| Lab shows glycol, or coolant level dropping | Coolant into oil | Stop driving; garage (oil cooler / head gasket) |
| Dealer says a newer calibration exists | Old software | Official update, after the evidence is saved |

# Appendix A — what the FORScan values mean

Some of these meanings (the EXHTEMP positions, REG_REQ_A/F, BPA, WGV/REGV) are my reading of Mazda's short names. **FORScan's description column is the authority**; if it disagrees, trust FORScan and tell me.

| Name | Meaning |
|---|---|
| RPM, ECT, IAT, EOT, VSS | engine speed; coolant, intake-air and oil temperature; road speed |
| MAF (g/s), MAF_V | air flow measured by the MAF sensor; its raw voltage |
| MAP, BP_A_CMD | manifold (boost) pressure; boost the PCM wants |
| EGRP / EGRP_ACT | EGR valve: commanded / actual position |
| EGR_C_BP / EGR_C_BP_ACT | EGR cooler bypass valve: commanded / actual position (LPEGRP is the same value under another name) |
| ISV_DSD / ISV_ACT (°) | intake shutter (diesel throttle): wanted / actual angle |
| DP_DPF | pressure drop across the DPF: higher means more blocked |
| EXHPRES1, EXHTEMP1/2 | exhaust pressure; exhaust temperatures before and after the DPF |
| PM_ACC, PM_ACC_DSD, PM_GEN | soot estimates (g per litre of filter). Regeneration normally starts at about 5.5 and ends under 0.5 |
| REG_REQ_A / F, REG_DIS, DPF_REG_CNT | regeneration requested (auto / forced); km since the last regeneration; number of regenerations |
| DPF_LMP | DPF warning lamp (On/Off toggling = flashing) |
| OIL_DIL, OILCHG_DIS | PCM's estimate of fuel in the oil; km since the oil data reset |
| WGV, REGV | turbo control valves (wastegate, regulating valve) |
| FRP / FRP_DSD | fuel rail pressure actual / wanted |
| BOO, BPA, CLU_SW | brake switch 1 and 2, clutch switch |
| CC_DIFP_WOA, INJ_AL_DIS | **meaning unconfirmed** — recorded only (read the description FORScan shows) |

# Appendix B — the 31 items in `OBDwiz_Generic_Fast.logcfg`

The PID codes come from OBDwiz's own files. Some of the names below are from my earlier analysis, so OBDwiz may word them slightly differently; use its search box.

Engine RPM · Vehicle speed · Calculated load value · Accelerator pedal position D · Mass air flow rate · Mass air flow sensor A · Intake manifold absolute pressure · Barometric pressure · Commanded boost pressure A · Boost pressure sensor A · Commanded EGR A · Actual EGR A · EGR A error · Commanded EGR B · Actual EGR B · EGR B error · Commanded throttle actuator (intake shutter) · Absolute throttle position · Commanded wastegate A · Wastegate A position · Exhaust pressure bank 1 sensor 1 · DPF bank 1 delta pressure · Exhaust gas temperature sensors 1, 2, 3 · Engine coolant temperature · Intake air temperature · Engine oil temperature · Control module voltage · Adapter voltage · PID refresh rate.

# Appendix C — your cold baseline (6–7 Dec) to compare against

| Item | Value |
|---|---|
| Odometer / distance since codes cleared | 227,264 km / 2,017 km |
| DPF pressure drop | 6.2–6.5 kPa at cold idle; about 15 kPa at about 1,860 rpm (cold, no load) |
| Soot | PM_ACC 8.87–8.94 g/L · PM_ACC_DSD 8.93 · PM_GEN 22.9 g/L |
| Regeneration | 827 km since the last one · 105 regenerations in total · DPF lamp count 4 |
| Oil | OIL_DIL 0 g (not believable) · 6,512 km since the oil data reset |
| MAF (correct scale) | about 11.4 g/s at cold idle · about 19.8 g/s at 1,069 rpm in the P0101 freeze frame. FORScan's "5.08 g/s" in the freeze frame is a scaling error |
| EGR | commands 0 % (EGR) and 0 → 48 % (bypass); actual "error" / fixed 100 % |
| Learned values | EGR_LRN 0.95 V · ISV_LRN_C −0.77° · injector corrections −0.34 … +0.56 mm³ |
| Unconfirmed | CC_DIFP_WOA 1.92° · INJ_AL_DIS 65535 (probably "no value") |
| Battery | 75 % state of charge; charging 13.8–14.1 V |
| PCM software | SHBM-188K2-G · CVN E78B8308 · only 73 ignitions in the lifetime counters (suggests a recent reflash or reset) |
| EGR self-check counters | 0 of 0 in 26 drive cycles (the EGR monitor never ran) |

# Appendix D — questions for Garage 1 (send in writing)

1. Which fault codes did you read the first time? Please give the exact codes and module.
2. Which parts did you fit? Please give the part numbers on **both** the EGR valve and the EGR cooler bypass valve, and the car and mileage they came from. Do you still have my old valves?
3. Did you run the **EGR initialisation** after fitting them? With which tool?
4. Who did the "software" work, and what exactly was done: a reprogram (which calibration number), or only clearing codes / resetting values? With which tool?
5. Did you reset anything else (DPF learned values, oil data, adaptations)?

# Appendix E — sources

**Mazda official / workshop manual**

- Mazda owner's manual: DPF warning light, oil level and X mark, TPMS initialisation — owners-manual.mazda.com (Mazda3 BN).
- Workshop manual (unofficial mirror, mazda3.neocities.org): P0101 `id0102s4700800` · P2458 `id0102s4154100` · forced regeneration `id0140z7993400` · injector amount correction `id0140z7421700` · EGR cooler bypass valve inspection `id0140z7825000` · bypass valve replacement / initialisation `id0116e1299000` · active command modes `id0103g1803700`.
- UK recalls R/2018/236 and R/2018/289: check-vehicle-recalls.service.gov.uk.

**FORScan**

- Changelog (service-function names for SH): forscan.org/changes_history.html.
- Licence list: forum.forscan.org t=18697.
- Output control: t=844.
- Reading speed: t=1555.
- DPF pressure values: p=73103.
- Regeneration intervals: p=81240.
- Intake carbon and P0101: p=53207.

**OBDLink / OBDwiz**

- One app at a time: support.obdlink.com article 43000733076.
- OBDwiz release notes: obdsoftware.net.

**Owners and other sources**

- Mazda dealer tools: mazdaserviceinfo.com/ids-software; portal.mazdaeur.com; a reseller's MMP price.
- Owner reports:
  - mazdaforum.com, CX-5 P0101 thread;
  - mazdas247.com, oil-rise and warning-light threads;
  - mazda6club.com and go-parts.com (search snippets only; Reddit could not be opened directly).
- Oil labs: theoillab.co.uk, opieoils.co.uk (Millers), odjsolutions.co.uk.
- Blotter method: machinerylubrication.com.
- OBD standard: SAE J1979 EGR-error definition, as quoted on the FORScan forum, t=396.

# Garage brief — Mazda3 BN 2.2 SKYACTIV-D (SH-VPTS), manual, 227,264 km

Owner's own scans, 6–7 Dec 2026 (FORScan + OBDwiz). Raw files and checksums are available.
**Please preserve all codes and freeze frames. Ask before clearing codes, resetting anything or reprogramming.**

**Stored codes (PCM)**

- **P2458:00-2F, present.** DPF excess soot. The DPF lamp is flashing.
- **P0101:00-68, previously set.** It set on overrun at 63 km/h, 1,069 rpm. The real MAF reading was about 19.8 g/s; FORScan's freeze frame shows 5.08 because of a scaling difference.

**Other modules**

- ABS U0401 and C1031 (TPMS not calibrated).
- CMU U0100.
- FSC U0401 / U0415 / C1001.
- SSU P0830 (history only; the clutch switch tests OK).
- PSM B1B36 (right-front outer parking sensor).

**Key data (cold, stationary)**

| Item | Reading |
|---|---|
| DPF differential pressure | 6.2–6.5 kPa at idle; about 15 kPa at about 1,860 rpm |
| Distance since last regeneration | 827 km |
| Soot | PM_ACC 8.9 g/L; PM_GEN 22.9 g/L |
| OIL_DIL | 0 g (implausible) |
| Oil level | Owner reports it rising from MAX towards X |

**EGR position readings (cold)**

- The EGR valve and the EGR cooler bypass valve were both replaced with **used** parts by a previous garage. EGR initialisation status is unknown.
- In the cold log the bypass valve command ramped 0 → 48 %, but EGR_C_BP_ACT stayed fixed at 100 % and EGRP_ACT read "error".

**Software**

- PCM SHBM-188K2-G, CVN E78B8308.
- The lifetime counters show only 73 ignitions, which suggests a recent reflash or reset.
- The EGR in-use monitor counters read 0/0 over 26 drive cycles.

**What we are asking for (please quote each item separately)**

1. **Calibration check.** Is SHBM-188K2-G the latest for this VIN, and does CVN E78B8308 match Mazda's record? Please give us a printout. Update only to an official Mazda file, and only with our agreement.
2. **IDS active-command test of the EGR valve, bypass valve and intake shutter** at warm idle. We need to see that the actual position follows the command and that MAF responds. Then EGR initialisation if required.
3. **Smoke test** of the intake and EGR system.
4. **DPF assessment** once P0101 is resolved: pressure pipes and sensor, injector amount correction, forced regeneration, then hot ΔP at idle and 2,000 rpm, before and after. If ΔP stays high, quote for an off-car clean or replacement.
5. **Oil and filter change** with low-ash oil, then the oil data reset.

**Please do not** reflash blindly, delete or disable the DPF/EGR (illegal in the UK), or reset the DPF data except as the final step of Mazda's P2458 procedure (no DTCs present, after injector correction).

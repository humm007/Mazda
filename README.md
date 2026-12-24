# Mazda3 2.2 diesel — diagnostics folder

**24 December, before Bristol:** [P2458 cleared and stayed clear, automatic regen confirmed, TPMS reset](Report/Session_2026-12-24_Note.md).

**23 December handover:** [After-work checks, Windows laptop setup and Bristol decision](Report/Session_2026-12-22_Note.md#23-december-handover).

**Full diagnostic checklist:** [Mazda Test Checklist](Report/Mazda_Test_Checklist.pdf).

[Tyre sizes, pressures and replacement choices](Report/Tyre_Reference.md)

[DIY oil and filter change: kit, parts and Mazda specs](Report/DIY_Oil_Change_Kit.md)

| Folder | What is in it |
|---|---|
| `Raw_Data/FORScan`, `Raw_Data/OBDwiz` | The 32 original files saved by the apps on 6–7 Dec 2026. Byte-for-byte copies, never edited. |
| `Raw_Data/Extra_Sources` | Copies added on 7 Dec. FORScan: `FORScan.log`, `dump.bin`, vehicle profile. OBDwiz: report-cache and CSV-index databases. The dashboard video `IMG_1629.MOV`. |
| `Raw_Data/Session_2026-12-10` | 10 Dec: EGR plugs found off (engine off, unplugged → reconnected), then three drive recordings and photos. Own `MANIFEST.csv`. Write-up: `Report/Session_2026-12-10_Note.md`. |
| `Raw_Data/Session_2026-12-14` | 14 Dec, regeneration day: code reads R1–R6, DPF before/after (R2/R4), charge check, OBDwiz clear, injector calibration, static regeneration (DPF now clean; P2458 still set), oil change and oil reset, all 54 chat screenshots, 4 dashboard photos, logs, `6_Analysis/dpf_compare.py`. Own `MANIFEST.csv`. Write-up and next steps: `Report/Session_2026-12-14_Note.md`. |
| `Raw_Data/Session_2026-12-21` | 21 Dec, 2nd static regeneration (60 min): drive check (39 values), R7a/R7 before/after, injector calibration, R8/R9 code clears (P2458 returns at key-on), OBDwiz report. Own `MANIFEST.csv`. Write-up, PM_GEN analysis and the 22 Dec plan: `Report/Session_2026-12-21_Note.md`. |
| `Raw_Data/Session_2026-12-22` | 22 Dec, 3rd static regeneration: two drives (to the petrol station and home), R10 before, R11 after, R11 code read, dashboard video. **DPF light off, PM_GEN 10.15 → 1.65**; P2458 still stored (intermittent, MIL off); OIL_DIL 395 g. Own `MANIFEST.csv`. Write-up and next steps: `Report/Session_2026-12-22_Note.md`. |
| `Raw_Data/Session_2026-12-24` | 24 Dec, before the Bristol trip: R12 code reads before clearing (`P2458:00-28`, previously set and not present), after the clear and a key cycle (all clear), and with the engine running (all clear), plus a G_Regen2 idle log. **DPF_REG_CNT 105 → 106, REG_DIS reset: automatic regen done**; PM_GEN 0.94; OIL_DIL 389 g. Own `MANIFEST.csv`. Write-up: `Report/Session_2026-12-24_Note.md`. |
| `Car_Photos/` | All car photos (48 + 1 video), JPG, named by date taken: `1_Exterior`, `2_Front_Bumper_Closeups`, `3_Garage_and_Tyre_Shop`, `4_Interior` (incl. TPMS SET switch, 24 Dec), `5_Labels_VIN_Fuses` (tyres 215/45R18, "Mazda 3 Fastback 2.2 150PS Sport Nav", VIN, spare fuses — no paint code), `6_Video`, `Engine` (23 Dec, engine cover off, 9 photos), `Oil dipstick` (23 Dec, 2 photos). Duplicates removed. `MANIFEST.csv` has each file's original name and SHA-256. To add new iPhone photos, put the HEICs in a folder, list them in `add_new_photos.py`, and run `python3 Car_Photos/add_new_photos.py`. It converts them to JPG and appends to `MANIFEST.csv`. Delete the HEICs only after checking the JPGs. |
| `Styling_Ideas/` | `TypeR_Style/` (13 Dec): red + black options 0/A/B/C in front, rear and side views, made from the real photos by `make_typer_mockups.py`; start with `TypeR_Options_Sheet.jpg`. `Inspiration_Honda_Civic_Type_R/`: the reference car. Older first attempt (`make_mockups.py`, A–E JPGs) kept. |
| `Raw_Data/MANIFEST.csv` | Every raw file with its original location, size and SHA-256. All 32 originals were re-checked on 7 Dec and are unchanged. |
| `Report/` | `Mazda_Test_Checklist.pdf` (and its editable `.md` source); `Garage_Brief.md`, a one-page handover for a Mazda specialist; `DIY_Oil_Change_Kit.md`, tools, parts, prices and Mazda specs for doing the oil and filter change at home; `Previous_Detailed_Report.pdf`, the first analysis (superseded where the checklist differs). |
| `Setup_Profiles/` | FORScan PID profiles `F_Drive_Check.PCM` (drive, 39 values) and `G_Regen2.PCM` (before/after regen, 36 values), built by `make_forscan_profiles.py`; `B_DPF.PCM`. `OBDwiz_Generic_Fast.logcfg`: OBDwiz logging profile (load it in Logs → Data Logging → Load Configuration). Untested; Appendix B of the checklist lists its contents. |
| `Data/` | Five key tables from the first analysis: trouble codes, FORScan channel statistics, every OBDwiz reading, the P0101 freeze frame, Mode 06 self-test results. |
| `Charts/` | Two overview charts of the cold run. |
| `_archive/` | Everything else from the first analysis (scripts, HTML/TXT copies of the report, decoded samples, old manifests), plus copies of 3 earlier AI summary files found in the CrossOver folders. Kept, not needed day to day. |

Save new test sessions together on the diagnostic laptop, for example in `C:\Mazda_check\Session_2026-12-23`. Copy the original scans and logs into the matching `Raw_Data/Session_YYYY-MM-DD` folder and record their checksums when archiving them.

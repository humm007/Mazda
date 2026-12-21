from pathlib import Path
import json,csv,html,re,hashlib,sqlite3,shutil,datetime
import xml.etree.ElementTree as ET
import pandas as pd
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4

ROOT=Path('/Users/jabedhossain/Desktop/Mazda_CK66JYB_Diagnostics_2026-12-07');A=ROOT/'Analysis';R=ROOT/'Raw_Data'
M=json.loads((A/'raw_manifest.json').read_text());C=json.loads((A/'Case_Measurements.json').read_text())

# Extend the decoded index with explicitly identified metric units; support/capability fields remain encoded metadata.
extra={
'1F':('Time since engine start','s'),'21':('Distance with MIL active','km'),'23':('Fuel rail pressure','kPa'),'2F':('Fuel level','%'),'31':('Distance since DTCs cleared','km'),
'45':('Relative intake throttle position','%'),'46':('Ambient air temperature','C'),'4C':('Commanded intake throttle control','%'),'59':('Absolute fuel rail pressure','kPa'),'5A':('Relative accelerator pedal position','%'),
'66':('MAF support/capability field','encoded'),'67':('Coolant-temperature support/capability field','encoded'),'68':('Intake-temperature support/capability field','encoded'),
'68.2':('Intake air temperature, sensor 1','C'),'68.3':('Intake air temperature, sensor 2','C'),'69':('EGR support/capability field','encoded'),'69.2':('EGR A actual position alias','%'),'69.5':('EGR B actual position alias','%'),
'6C':('Throttle support/capability field','encoded'),'6C.1':('Commanded throttle A','%'),'6C.2':('Relative throttle A','%'),'6D':('Fuel-pressure support/capability field','encoded'),
'6D.2':('Actual fuel rail pressure A','kPa'),'6D.3':('Fuel rail temperature A','C'),'6F':('Compressor-inlet-pressure support/capability field','encoded'),'6F.1':('Turbo compressor inlet pressure A','kPa'),'6F.2':('Turbo compressor inlet pressure B','kPa'),
'70':('Boost control support/capability field','encoded'),'70.1':('Commanded boost pressure A','kPa'),'70.2':('Actual boost pressure A','kPa'),'70.5':('Boost control A status','encoded'),
'72':('Wastegate support/capability field','encoded'),'72.1':('Commanded wastegate A','%'),'72.2':('Wastegate A position','%'),'73':('Exhaust-pressure support/capability field','encoded'),'73.1':('Absolute exhaust pressure bank 1 sensor 1','kPa'),
'77':('Charge-air-temperature support/capability field','encoded'),'77.1':('Charge air cooler temperature sensor 1','C'),'77.2':('Charge air cooler temperature sensor 2','C'),
'78':('Exhaust-temperature support/capability field','encoded'),'78.1':('Exhaust gas temperature sensor 1','C'),'78.2':('Exhaust gas temperature sensor 2','C'),'78.3':('Exhaust gas temperature sensor 3','C'),'78.4':('Exhaust gas temperature sensor 4','C'),
'7A':('DPF support/capability field','encoded'),'4F':('External-equipment maximum-range configuration 1','packed configuration'),'50':('External-equipment airflow-range configuration 2','application-decoded configuration')}
x=pd.read_csv(A/'OBDwiz_XML_All_PID_Readings.csv',dtype=str,keep_default_na=False)
for uid,(desc,unit) in extra.items():
 mask=(x.pid_type=='1')&(x.pid_uid==uid);x.loc[mask,'description']=desc;x.loc[mask,'metric_unit']=unit
x.to_csv(A/'OBDwiz_XML_All_PID_Readings.csv',index=False)

snap=[];mode06=[]
for f in sorted((R/'OBDwiz').glob('*.dgf')):
 for row in ET.parse(f).getroot().findall('Row'):
  response=row.find('PIDResponse');pid=response.find('PID');uid=pid.attrib['uid'];z=x[(x.pid_type==pid.attrib['pt'])&(x.pid_uid==uid)]
  count=int(row.findtext('Mean/NumberOfSamples','0'));total=float(row.findtext('Mean/TotalSum','0'))
  snap.append({'file':f.name,'pid_uid':uid,'description':z.description.iloc[0] if len(z) else uid,'metric_unit':z.metric_unit.iloc[0] if len(z) else '', 'current_value_metric':response.findtext('ValueMetric'),'min_metric':row.findtext('MinMax/Min',''),'mean_metric':total/count if count else '', 'max_metric':row.findtext('MinMax/Max',''),'statistics_samples':count})
pd.DataFrame(snap).to_csv(A/'OBDwiz_Saved_Data_Grid_Statistics.csv',index=False)
root=ET.parse(next((R/'OBDwiz').glob('*.drt'))).getroot()
for r in root.findall('Service06Results/TestResult'):
 z={c.tag:c.text for c in r};z['interpretation']='Completion flag and encoded values preserved; no unsigned raw comparison used to declare a component failed. OEM test identity, scaling and signedness need verification.';mode06.append(z)
pd.DataFrame(mode06).to_csv(A/'OBDwiz_Mode06_Encoded_Tests.csv',index=False)

sources=[
 ('Mazda owner manual: flashing DPF indicator','https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/05160100.html'),
 ('Mazda owner manual: oil specification, dilution mark and reset after oil change','https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/07030402.html'),
 ('Mazda owner manual: oil-level measurement','https://owners-manual.mazda.com/gen/en/mazda3/mazda3_8fj4ee16e/contents/07030403.html'),
 ('Mazda workshop procedure, third-party mirror: P2458 SKYACTIV-D 2.2','https://mazda3.neocities.org/esicont/srvc/html/id0102s4154100'),
 ('Mazda workshop procedure, third-party mirror: P0101 SKYACTIV-D 2.2','https://mazda3.neocities.org/esicont/srvc/html/id0102s4700800'),
 ('Mazda workshop procedure, third-party mirror: exhaust-pressure sensor inspection','https://mazda3.neocities.org/esicont/srvc/html/id0140z7446000'),
 ('DashLogic diagnostic-equipment publisher: OBD PID definitions, including 4F/50 range metadata','https://www.dashlogic.com/docs/technical/obdii_pids')]

sections=[]
def section(title,*paras): sections.append((title,list(paras)))
section('Decision and immediate next step',
'Book a Mazda diesel specialist for diagnosis of the airflow fault and DPF pressure system, together with an oil/filter service and oil-condition assessment. Ask for DPF cleaning as a conditional repair after the pressure measurement and filter condition are verified. The evidence does not justify buying an EGR valve, MAF sensor, turbocharger, clutch or replacement DPF without further tests.',
'Leave the engine and ignition off now; the saved evidence is sufficient for the next decision. With a reported flashing DPF lamp, do not attempt another motorway clearing run or a home forced regeneration. Discuss recovery/collection with the garage. Mazda distinguishes a flashing lamp from the steady-lamp driving procedure and calls for immediate inspection [1].',
'This report separates measurements, plausible connections and unproven causes. No scan can make every mechanical condition certain. Both programs read the same vehicle sensors; their agreement checks software interpretation, not independent physical calibration.')
section('What has been preserved and what was actually analysed',
f'{len(M)} original diagnostic/configuration files, {sum(e["bytes"] for e in M):,} bytes, were copied to Raw_Data/FORScan and Raw_Data/OBDwiz. Original files were not edited, deleted, cleared, reset or renamed. Only archive copies received descriptive names. SHA-256 hashes identify every byte-for-byte copy in raw_manifest.csv and raw_manifest.json. The final integrity check verifies the copies and the source files against the capture hashes.',
'FORScan: the full multi-module DTC text; four associated CSV/FSL recording pairs; PCM and SSU PID profiles. Four additional automatic-save files (two FSLs and two profiles) are also copied; their hashes match files already preserved. Numerical analysis uses the exported CSVs. The proprietary FSL files are retained for native FORScan replay; their binary sample streams were not independently decoded. Profiles are configuration, not extra measurements.',
'OBDwiz: five automatically saved native .dlg recordings, two CSV recordings, ignition-off diagnostic report/data grid/readiness/code/freeze-frame/vehicle-ID files, later running-session data grid/codes/freeze frame, and logging configuration. Every SQLite native log was opened read-only and decoded using its own PID metadata. XML leaves, PID readings, grid statistics and Mode 06 encoded fields are exported separately in Analysis.',
'Automatic saving did occur for the OBDwiz .dlg logs. It does not establish that every selected screen or every possible vehicle module was recorded. The inventory describes the files actually found in the diagnostic save locations. The two saved freeze-frame files contain the same non-Time leaf values: saving again while running did not create a second fault event.')
section('Recording coverage and chronology',
'FORScan baseline 02: 52.555 seconds, 12 selected data channels, RPM always zero. FORScan expanded 03: 121.799 seconds, 181 selected channels, RPM always zero. These establish ignition-on/engine-off baselines and expose unsupported/invalid aliases.',
'FORScan SSU clutch 04: 68.019 seconds, 68 channels, six observed clutch press/release cycles. FORScan 05: 225.531 seconds, 181 channels, engine first exceeds 500 rpm at 33.089 seconds; recorded peak 1,914 rpm at about 122 seconds; coolant 9-23 C and oil 10-24 C. This is a cold-running capture, not a fully warm engine test.',
'The brief manoeuvre is visible: calculated gear changes Neutral -> Reverse at 191.118 seconds -> Neutral at 206.023 seconds. Reverse switch also toggles. Vehicle speed reaches 1 km/h at 196.849-198.959 seconds. Your reported first-gear return is plausible but first gear is not explicitly identified in the saved calculated-gear channel; very short/slow movement is insufficient to infer a gearbox fault.',
'OBDwiz automatic logs at 00:36:25, 00:36:55 and 00:37:05 last 12.952, 7.996 and 8.747 seconds and all show RPM zero. The 01:08:45 log lasts 369.491 seconds: it includes an engine-off section and first observes running at elapsed 258.658 seconds (about 01:13:04 app time), then reaches 1,865.25 rpm. It is not six continuous minutes of running.',
'The 01:19:55 native log lasts 56.022 seconds and shows 796.75-1,367.75 rpm; coolant 38-41 C and oil 39-41 C. The 01:19:27 and 01:19:57 CSV files also contain running samples. The saved running grid shows 802.5 rpm, coolant 34 C and oil 35 C. File labels use observed conditions rather than assuming that a later save means a new fault.',
'Important limits: no fully warm live log, no completed regeneration, no road-load boost test and no recreation of the motorway/deceleration fault. Historical freeze frames are warm, but are older events. The original all-module FORScan scan was not repeated after the last running capture in the files found. These are useful observations, not a completed factory diagnostic programme.')
section('Trouble codes: what is present and what is historical',
'PCM P2458:00-2F was PRESENT at the original FORScan request. The generic text says regeneration duration; the mirrored Mazda SKYACTIV-D procedure instead describes excessive DPF soot accumulation and includes pressure-pipe/filter checks. Confirm the current VIN/calibration-specific procedure at the garage [4]. This code is not shown in the generic OBDwiz stored-code list; that does not cancel the enhanced FORScan finding.',
'P0101 is confirmed/stored in generic OBD and in both OBDwiz code saves. The enhanced PCM status is P0101:00-68: previously set, not present at that request, test not complete, MIL off for this DTC. Stored and currently active are different states. A current lamp-off status cannot establish that the underlying cause is repaired.',
'SSU P0830:23-08 is historical clutch-switch-A signal-stuck-low, not present at the scan. It is relevant to the reported clutch/gear-change association, but does not by itself diagnose a clutch assembly or establish the cause of the DPF warning.',
'ABS C1031:54-68 is historical deflation-detection missing calibration. ABS U0401 and FSC U0401/U0415 are historical invalid-data messages from the PCM/ABS. CMU U0100 is historical lost PCM communication. Such messages can accompany a primary powertrain problem and disabled assistance functions; the saved timestamps do not prove that every warning arose together.',
'FSC C1001:92 and :97 are historical camera performance and obstruction faults. PSM B1B36:14-0A is PRESENT for the right-front outer parking sensor circuit (short to ground/open); B1B36:2A is historical stuck-in-range. Treat parking-sensor and camera findings separately rather than expecting a DPF clean to repair them.',
'HUD, amplifier, EPB, restraints, lighting/levelling, EPS, front/rear body modules, instrument cluster and climate module reported no DTCs in that scan. This means no codes were returned then; it is not a functional certification of those systems. A structured table of every saved DTC is supplied in DTC_Register.csv.')
section('DPF and exhaust pressure: strongest current evidence',
'FORScan ignition-off DP_DPF reports error, while OBDwiz measures approximately -0.08 kPa and the earlier mixed native log has an off-state median near -0.10 kPa. FORScan successfully reads DP_DPF after starting. The original error tile therefore does not prove that the pressure sensor is dead.',
'FORScan running DP_DPF ranges 2.6-14.9 kPa including startup/transients. An explicitly selected low-speed idle subset (750-900 rpm, speed zero, accelerator below 1%, elapsed above 60 s) has a held-row median 6.2 kPa and range 4.9-7.1 kPa. The final roughly 10.5 seconds, at 771-813 rpm, have median 5.8 kPa and range 5.1-6.5 kPa. The 14.9 kPa peak is sampled just after the 1,914 rpm peak.',
'OBDwiz supplies a separate recording with the same ECU pressure measurement: running-section fresh samples in the 01:08:45 log range 5.16-15.27 kPa, median 6.78 kPa. The later 56-second log gives 5.52-9.88 kPa, median 6.47 kPa; its running data-grid snapshot is 6.31 kPa. Around 6 kPa equals 60 mbar. Repeated nonzero idle pressure plus P2458 makes pressure-path/filter investigation a high priority; it is not a universal hot-engine pass/fail threshold.',
'EXHPRES1 is ABSOLUTE upstream exhaust pressure, a different quantity from the pressure drop across the DPF. Ignition-off EXHPRES1 about 105.0-105.2 kPa versus BARO 104 kPa is plausible and lies within the mirrored workshop table for that atmospheric pressure [6]. Running EXHPRES1 reaches 192 kPa, with idle-subset median 124.2 kPa. Do not subtract unrelated sensor locations and call that difference the DPF pressure.',
'EXHP_DIF_AVE reaches 24 kPa versus instantaneous DP_DPF maximum 14.9 kPa. These are different aliases/calculations sampled asynchronously; this difference needs OEM definition rather than selecting the larger number as proven filter pressure. A garage should inspect the pressure lines/ports for blockage, cracks, disconnection, heat damage or incorrect routing, verify zero and response, and compare with an independent pressure measurement before condemning the filter.',
'PM_ACC rises only 8.87 -> 8.94 g/L; PM_ACC_DSD ends at 8.93. PM_GEN is 22.90 -> 22.92 g/L. These are different PCM estimates, not weighed soot and not a direct ash measurement. The present P2458 and a live PM_ACC below a published trigger are not a basis for ignoring the code or forcing a reset; ask which calibrated model/status is responsible.',
'REG_DIS remains 826.7 km (about 514 miles); DPF_REG_CNT stays 105; lamp count stays 4. Neither recorded regeneration-request flag becomes On in FORScan 05, and the lamp PID toggles repeatedly. There is no recorded completed regeneration. The log cannot identify why the last successful regeneration did not occur or prove that there were no attempted/aborted ones.')
section('P0101, airflow, EGR and the reported gear-change trigger',
'The P0101 historical snapshot is warm: coolant 85 C, oil 89 C, approximately 1,069 rpm, 63 km/h, accelerator 0%, low calculated load, and supply 13.85 V. That is compatible with a deceleration/overrun situation and therefore relevant to your report that it happens while slowing or changing gear. Compatibility is not proof that pressing the clutch caused this airflow fault.',
'Mazda workshop information describes P0101 monitoring under particular overrun/air-control conditions and lists intake/MAF/EGR/turbo possibilities. Its fail-safe can inhibit EGR and DPF regeneration [5]. A plausible chain is airflow inconsistency -> regeneration inhibited -> soot/restriction warning. A second possibility is genuine restriction or another air-control fault contributing to the mismatch. The saved recordings do not establish which fault started first.',
'Important software disagreement: FORScan freeze-frame MAF is 5.08 g/s, while OBDwiz saves 19.7665 g/s for the same event: a factor of 3.89105. Engine-off aliases likewise differ: FORScan generic MAF 0.16 g/s versus OBDwiz generic 0.622568 g/s; the other FORScan MAF and OBDwiz MAF-A are both about 0.63 g/s. FORScan generic MAP is 10 kPa while OBDwiz generic MAP is 100 kPa, with enhanced FORScan MAP about 103.9 kPa.',
'The fixed factors are consistent with handling of external-equipment range metadata: OBD PIDs 4F/50 describe maximum MAP/MAF ranges [7]. The saved OBDwiz report contains configuration values, including a 3.89105 airflow scaling value. This is strong evidence of a decoding/range-basis issue between aliases, but no independent CAN-byte/physical airflow measurement was captured to settle every implementation detail. Do not buy a MAF or MAP sensor because one generic alias looks implausible. These aliases are not two separate physical MAF sensors.',
'FORScan running MAF alias 1 ranges 0.63-36.69 g/s including held startup values; alias 2 reaches 9.37 g/s. In the later OBDwiz running log, generic MAF is 9.53-23.77 g/s and MAF-A 7.06-25.63 g/s, sampled at different times. Enhanced MAP reaches 124.1 kPa in FORScan. These cold, unloaded readings cannot establish boost performance or a leak under road load.',
'EGR feedback is unresolved: FORScan EGRP_ACT is error throughout; generic actual-position aliases remain at 100% and error fields at 99.21875%. Those saturated/default-like values require support/scaling and OEM feedback validation. FORScan EGRP stays zero; cooler-bypass/low-pressure command aliases do change up to 47.84%. Earlier OBDwiz also briefly commands EGR-A up to 22.35% and EGR-B up to 47.84%; the later log commands both zero. Thus it would be wrong to claim that every EGR command is always zero or that a valve is proven stuck solely from these logs.',
'Garage tests should establish an authoritative MAF/MAP baseline, inspect the air filter/airbox and sensor connections, check intake/boost hoses and leaks/restrictions, then test EGR and intake-shutter response with valid feedback under the correct conditions. Check the cooler-bypass linkage/feedback where appropriate. The correct order depends on the latest full fault scan. Rewiring or valve replacement needs a demonstrated defect.')
section('Fuel system, intake shutter, oil pressure and temperatures',
'At the end of FORScan 05, actual fuel rail pressure is 52,150 kPa (521.5 bar), desired 52,070 kPa. Over the final idle selection, median actual-minus-desired is +30 kPa; 95% of held-row absolute differences are at or below 1,670 kPa. Startup and throttle transitions produce larger apparent discrepancies because channels update sequentially. This does not show a persistent large end-of-recording rail-pressure mismatch, but it cannot certify injector leak-off, delivery or pump performance at load.',
'Injector corrections across the cold run are: cylinder 1 -0.142 to +0.182; cylinder 2 -0.342 to +0.011; cylinder 3 -0.051 to +0.213; cylinder 4 -0.160 to +0.557 in the exported correction units. These small observed adjustments do not prove healthy nozzles or sealing washers and do not rule out fuel entering the sump. Several learning-history distance aliases are fixed at 65,535 km, a maximum-value pattern that should not be interpreted as a reliable last-service date.',
'The intake shutter moves: final actual 12.81 degrees, desired 12.72 degrees. In the final idle window the median residual is about +0.13 degrees, 95th-percentile absolute residual 0.72 degrees in held-row comparisons. It can follow commands in this capture. That does not exclude intermittent sticking under the warm overrun conditions that produced P0101. Do not equate diesel throttle opening with accelerator pedal position or compare percent directly with degrees.',
'EOP reports about 179-197 kPa in the selected cold idle rows, median 183 kPa. It is not an independent hot mechanical oil-pressure test and does not establish lubrication safety with potentially diluted oil. OIL_P_DUTY is a control duty, not a second pressure gauge.',
'The primary coolant/oil signals warm progressively and show that live testing stayed cold, reaching only 41 C in the later OBDwiz log. ECT2 is fixed at 135 C even with a cold primary coolant reading. Some charge-air and exhaust aliases remain at -40 C; two cold exhaust-temperature channels initially sit at 50 C. Treat these as suspect support/default/decoding patterns pending OEM validation, not proof that the engine overheated or that every displayed exhaust sensor needs replacing.',
'The running saved OBDwiz grid has exhaust temperatures approximately 123.5, 85.2 and 83.1 C for sensors 1-3, while sensor 4 remains -40 C. These and the cold coolant are not evidence that a DPF regeneration took place. Oxygen/heater/glow/fan and turbo actuator channels were recorded, but no controlled full-range or loaded component tests were performed.')
section('Oil and battery: what the scan cannot establish',
'OIL_DIL is fixed at 0.0 g. This is a PCM estimate/counter, not a chemical fuel-dilution measurement. It does not override the reported diesel smell/thin oil or a level reportedly between MAX and X. OILCHG_DIS is 6,512 km (about 4,046 miles), which is a distance since reset rather than proof of the actual maintenance date.',
'Arrange oil and filter replacement with the correct VIN-specific Mazda diesel specification, and ask the garage to document the drained quantity/condition and retain a sample if fuel contamination needs investigation. Refill to the correct level; perform the engine-oil data reset after the physical service. Mazda requires specified oil and an oil-data reset after replacement; exceeding the X mark requires oil replacement [2]. The normal range is MIN-MAX, so being below X alone is not a clean bill of health.',
'Mazda specifies checking on level ground after normal warm-up and at least five minutes after shutdown [3]. A cold dipstick observation is not exactly that standardised measurement. Do not start/warm this already flagged vehicle solely to repeat the measurement for this report; have the garage assess it. An oil service reduces an immediate concern but does not fix the cause of recurrent dilution. If the level rises again, investigate regeneration history and injector/combustion issues; choose leak-off, sealing or other tests based on actual findings.',
'Ignition-on supply is about 11.7-11.9 V under load. FORScan records a minimum 10.48 V near startup and charging voltage up to 13.99 V; selected cold idle is 13.72-13.91 V. Later OBDwiz running voltage is 13.678-14.031 V. This shows charging voltage present in these samples, not complete battery/alternator health. Recharge and test the battery before further prolonged ignition-only diagnostics.',
'The P0101 historical snapshot already had 13.85 V and the clutch-fault snapshot 14.0 V. Therefore the low voltage during this evening\'s engine-off session is not sufficient evidence that a weak battery caused all earlier driving faults. Battery SOC/resistance/age fields are estimates/metadata, not a measured capacity test.')
section('Clutch, reverse manoeuvre and secondary warnings',
'The SSU CLUTCH_SW changes Off -> On -> Off six times. On intervals are 11.976-21.218, 24.414-31.626, 32.825-39.220, 40.421-47.617, 48.815-55.626 and 56.826-63.221 seconds. INHIBIT_SW also changes on each cycle at different travel points. This proves electrical state changes were observed; it does not validate switch adjustment, contact quality at every pedal position or wiring under vibration.',
'During the running FORScan recording, the clutch state changes at startup and again during the manoeuvre. Reverse-switch/gear observations support your account of moving back and then returning. The logged historical P0830 plus your symptom warrants a garage check of both clutch-related switch inputs, adjustment, connector/harness and live agreement through slow/full travel and vibration. There is no evidence here that replacing the clutch friction assembly is required.',
'The historical invalid PCM/ABS data messages can help explain disabled DSC/SCBS/cruise features, but their event times/statuses are not identical. Resolve the main engine fault, repeat a full module scan, then check which warnings remain. Check actual tyre pressures/tyres before any deflation-system calibration. Clean/inspect the camera viewing area and diagnose persistent camera faults. Check the right-front outer parking sensor and wiring separately; its circuit fault was current.')
section('Readiness, monitor tests and ECU identification',
'The saved report shows the fuel-system, component, boost, exhaust-sensor, DPF and EGR readiness monitors completed; NMHC catalyst is incomplete; several others are unsupported. Completed means the monitor ran, not that the physical system is fault-free now. The software\'s generic emissions-readiness verdict is not a definitive UK MOT legal decision.',
'Mode 06 contains ten encoded records: six carry TestsComplete=True and four False. These are not six passed and four failed component tests. Raw values include signed/scaled representations; for example 62,621 can be negative when interpreted as signed 16-bit, so an unsigned comparison against a maximum would be misleading. All IDs, scaling IDs, raw values and limits are retained in OBDwiz_Mode06_Encoded_Tests.csv for correct OEM interpretation.',
'Vehicle identification is VIN JMZBN622601501999, calibration ID SHBMEG000SH06060 and CVN E78B8308 as saved. FORScan\'s 2015 model-year identification need not conflict with a 2016 registration. Calibration/CVN are identifiers, not proof that firmware is stock or modified; comparison with the authorised database is needed. These saved codes do not justify an ECU restore or reflash based on a claim that the vehicle has no faults.')
section('Garage plan and when cleaning is justified',
'1. Preserve this evidence and perform a new enhanced all-module scan, including current/pending/history/permanent codes and freeze frames. Check oil level/condition, service oil/filter as indicated, and support/test the battery. Establish safe conditions before any warm running or regeneration.',
'2. Verify the DPF pressure-sensing system physically and electronically: correct plumbing, clear ports/pipes, sensor zero/response, supply/ground and an independent pressure/flow comparison. Then compare pressure at the specified temperature, rpm and load using the correct workshop procedure. Both apps agreeing does not replace this test.',
'3. Investigate P0101 with trustworthy OEM MAF/MAP/EGR/shutter data and intake inspection. Determine whether a control fault is stopping regeneration. Do not clear evidence before recording it, and do not interpret unsupported aliases as failed components.',
'4. If genuine filter restriction is confirmed, assess soot versus non-combustible ash and substrate condition. At this recorded mileage (227,264 km, roughly 141,200 miles), ash is plausible but not measured by these logs. Discuss professional off-car cleaning with a before/after flow or pressure report if the filter is intact and suitable. A damaged/melted/cracked substrate may need replacement. A controlled regeneration is a different procedure and is only an option if the specialist verifies that loading, oil and fault conditions permit it.',
'5. Fix the reason for excess soot/failed regeneration alongside the filter work. An oil change alone or a clean alone can leave the initiating fault unresolved. Inspect clutch-switch operation separately and resolve the parking-sensor fault and any remaining tyre/camera warnings according to the re-scan.',
'6. Request documented before/after DPF pressures at comparable conditions, a completed regeneration if applicable, correct oil/DPF learning resets only for work actually performed, a new fault/readiness report and a technician-controlled warm verification drive when safe. Do not reset soot/ash estimates simply to hide the warning. Record the next regeneration distance and check that the oil level does not rise again.',
'Booking recommendation: ask for a diagnostic appointment with oil service and a conditional DPF-cleaning quote, not an unconditional clean/EGR replacement package. Send the garage the booking brief and evidence archive. This report identifies priorities but cannot determine the final repair bill or guarantee which component needs replacement.')
section('How to read the full channel annexes',
'FORScan_All_Channels_By_Condition.csv includes every exported channel, phase, numeric coverage, error/uninitialised counts, minimum, held-row median, maximum, final value, text states and a meaning/limit note. Duplicate names are retained with a .1 suffix added by the analysis parser; the raw CSV headers are unchanged. Rows are asynchronous updates with held values: 12,486 export rows do not mean 12,486 independent measurements of each sensor. Steady-idle selection is an explicit broad filter, not a laboratory steady-state test.',
'OBDwiz_Native_Log_All_Channels.csv reports fresh-sample counts and min/median/max using native metadata and metric units; each native log also has a full decoded sample export. OBDwiz_CSV_All_Channels_Running.csv retains imperial export units in the headers and excludes initial rows before RPM becomes positive enough to indicate running. Other channels can initialise later, so the native sample exports are the better authority for individual fresh readings.',
'OBDwiz_XML_All_PID_Readings.csv and OBDwiz_Saved_Data_Grid_Statistics.csv retain source PID identity and metric values, separating historical freeze frames from saved live snapshots. The per-file XML_Fields.csv files retain all leaf values and attributes, including fields without a diagnostic interpretation. Encoded capability/status fields are metadata, not extra physical sensors. The full original XML files remain in Raw_Data.',
'Unchanged body switches, air-conditioning, wipers, lighting, steering/locking and other SSU fields were not all exercised; a saved Off/On value is only the observed state. Fuel-economy/fuel-rate/CO2 statistics are software estimates; nonzero estimates with RPM zero are not proof of actual injected fuel. No component is declared healthy simply because its channel was selected.',
'The report and tables cover the saved evidence, not every possible vehicle test. Gaps are explicitly identified rather than filled with assumed readings. Workshop-manual pages on a third-party mirror are reference material and must be checked against current VIN-specific Mazda service information before repair.')

# DTC register extracted from the original text rather than a shortened recollection.
txt=(R/'FORScan/Ignition_ON_Engine_OFF__01_All_Module_DTCs.txt').read_text()
dtcs=[]
for header,body in re.findall(r'===([^=\n]+ DTC [^=\n]+)===\n(.*?)===END ',txt,re.S):
 if ' DTC None' in header:continue
 dtcs.append({'module_and_code':header,'description':next((z[6:] for z in body.splitlines() if z.startswith('Code: ')),''),'present_at_request':'DTC Present at Time of Request' in body,'previously_set':'Previously Set DTC' in body,'status_lines':' | '.join(z.strip(' -') for z in body.splitlines() if z.startswith(' - '))})
pd.DataFrame(dtcs).to_csv(A/'DTC_Register.csv',index=False)

booking='''Garage booking brief - Mazda CK66 JYB, 2.2 SKYACTIV-D manual
Prepared from recordings on 6-7 December 2026. Owner authorisation for repairs is still required.

Reported symptoms: flashing DPF warning; engine/DSC/SCBS/TPMS warnings and disabled cruise/gear indication, reported association with deceleration and gear/clutch changes. Owner reports diesel-smelling/thin oil and a cold level between MAX and X. Please verify these observations.

Recorded faults: FORScan PCM P2458:00-2F PRESENT; P0101:00-68 historical/not present at scan but confirmed/stored in generic OBD. SSU P0830:23-08 clutch switch A historical. Parking module B1B36:14-0A right-front outer sensor circuit PRESENT. See full original report for remaining historical ABS/FSC/communication codes.

Cold recordings: FORScan DPF differential pressure about 6.2 kPa median selected idle, peak 14.9 kPa near 1,914 rpm; later OBDwiz about 6.47 kPa median, max 9.88 at up to 1,367.75 rpm. Same ECU sensor, not independent gauge verification. Engine-off OBD differential about -0.1 kPa. REG_DIS 826.7 km; PM_ACC 8.87-8.94 g/L, PM_GEN 22.90-22.92 g/L. OIL_DIL zero is a PCM estimate and not proof of clean oil. Live coolant never reached normal warm operating temperature (max 41 C in OBDwiz).

Please quote diagnosis + suitable oil/filter service, with DPF cleaning conditional on actual verified restriction and substrate condition. Check pressure pipes/ports/sensor and independent pressure measurement before condemning DPF. Diagnose P0101/intake/MAF/EGR/shutter with valid OEM channels; generic MAF/MAP scaling differs across software. Check both clutch-related inputs, adjustment and harness for intermittent faults. Six press/release transitions worked in the SSU log.

Please preserve codes/freeze frames before resets. Avoid blind forced regeneration or DPF/oil counter resets. Confirm safe oil/pressure/loading conditions first. Provide before/after comparable pressures, actual repairs, correct post-service resets, complete module rescan and safe warm verification. Advise collection/recovery because lamp is flashing.

Full raw evidence, SHA-256 manifest and report are in the attached diagnostic folder. No source/raw data was edited during analysis.
'''
(A/'Garage_Booking_Brief.txt').write_text(booking)

title='Mazda CK66 JYB - diagnostic evidence review'
plain=[title,'Prepared 7 December 2026; measurements from saved files.']
for heading,paras in sections:
 plain.extend(['',heading.upper(),'']);plain.extend(p+'\n' for p in paras)
plain.extend(['','SOURCES (accessed 7 December 2026)'])
plain.extend(f'[{i}] {name}\n{url}' for i,(name,url) in enumerate(sources,1))
(A/'Detailed_Diagnostic_Report.txt').write_text('\n'.join(plain))

# Portable PDF with original-measurement figures and a concise file manifest.
styles=getSampleStyleSheet();styles['BodyText'].fontName='Helvetica';styles['BodyText'].fontSize=9;styles['BodyText'].leading=13;styles['BodyText'].spaceAfter=8
styles['Heading1'].fontSize=15;styles['Heading1'].spaceBefore=12;styles['Heading1'].spaceAfter=8
story=[Paragraph(title,styles['Title']),Paragraph('7 December 2026 | Saved evidence review | Cold engine-off/start/running captures',styles['BodyText'])]
for i,(heading,paras) in enumerate(sections):
 story.append(Paragraph(html.escape(heading),styles['Heading1']))
 for p in paras:story.append(Paragraph(html.escape(p),styles['BodyText']))
 if heading=='DPF and exhaust pressure: strongest current evidence':
  story.append(Image(str(A/'FORScan_Cold_Run_Overview.png'),width=480,height=513))
 if heading=='P0101, airflow, EGR and the reported gear-change trigger':
  story.append(Image(str(A/'OBDwiz_Cold_Run_Overview.png'),width=480,height=340))
story.append(Paragraph('Source references',styles['Heading1']))
for i,(name,url) in enumerate(sources,1):story.append(Paragraph(f'[{i}] {html.escape(name)}<br/><link href="{url}">{html.escape(url)}</link>',styles['BodyText']))
story.append(Paragraph('Raw file inventory',styles['Heading1']))
for e in M:story.append(Paragraph(html.escape(e['copy'])+'<br/>'+f"{e['bytes']:,} bytes; SHA-256 in raw_manifest.csv",styles['BodyText']))
def page(canvas,doc):
 canvas.saveState();canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#555555'));canvas.drawString(42,24,'Mazda CK66 JYB | Evidence review | Raw originals unchanged');canvas.drawRightString(A4[0]-42,24,f'Page {doc.page}');canvas.restoreState()
SimpleDocTemplate(str(A/'Detailed_Diagnostic_Report.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=42,bottomMargin=42,title=title,author='Diagnostic evidence review').build(story,onFirstPage=page,onLaterPages=page)

# Standalone HTML report with all per-channel tables for filtering/searching without spreadsheet software.
body=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title>',
 '<style>body{font:16px/1.55 system-ui,sans-serif;margin:2rem auto;max-width:1200px;padding:0 1.2rem;color:#172333}h1,h2{color:#17375e}p{max-width:1000px}table{border-collapse:collapse;font-size:12px;width:100%}td,th{border:1px solid #ccd3dc;padding:6px;text-align:left;vertical-align:top}th{background:#eef3f8;position:sticky;top:0}.scroll{max-height:600px;overflow:auto}summary{cursor:pointer;font-weight:600;padding:12px;background:#eef3f8}input{font:inherit;padding:8px;width:min(95%,650px);margin:8px 0}img{max-width:100%}a{color:#1355a2}code{overflow-wrap:anywhere}@media print{.scroll{max-height:none;overflow:visible}input{display:none}}</style>',
 '<h1>'+title+'</h1><p>Prepared 7 December 2026. Raw copies and source files are SHA-256 verified. Measurements distinguish cold running, engine off and historical fault snapshots.</p>']
for heading,paras in sections:
 body.append('<h2>'+html.escape(heading)+'</h2>');body.extend('<p>'+html.escape(p)+'</p>' for p in paras)
 if heading=='DPF and exhaust pressure: strongest current evidence':body.append('<img src="FORScan_Cold_Run_Overview.png" alt="FORScan cold run overview">')
 if heading=='P0101, airflow, EGR and the reported gear-change trigger':body.append('<img src="OBDwiz_Cold_Run_Overview.png" alt="OBDwiz fresh native sample overview">')
body.append('<h2>Sources</h2><ol>');body.extend('<li><a href="'+url+'">'+html.escape(name)+'</a></li>' for name,url in sources);body.append('</ol>')
body.append('<h2>Complete channel tables</h2><p>Expand a table and type a PID, filename or topic to filter its rows. All values retain their stated units; status/default fields are not physical pass/fail results.</p>')
for file in ['DTC_Register.csv','FORScan_All_Channels_By_Condition.csv','OBDwiz_Native_Log_All_Channels.csv','OBDwiz_CSV_All_Channels_Running.csv','OBDwiz_XML_All_PID_Readings.csv','OBDwiz_Saved_Data_Grid_Statistics.csv','OBDwiz_Mode06_Encoded_Tests.csv','raw_manifest.csv']:
 df=pd.read_csv(A/file,dtype=str,keep_default_na=False)
 body.append('<details><summary>'+html.escape(file)+f' ({len(df)} rows)</summary><input aria-label="Filter table" placeholder="Filter this table" oninput="filterRows(this)"><div class="scroll">'+df.to_html(index=False,escape=True,border=0)+'</div></details>')
body.append('<script>function filterRows(input){let q=input.value.toLowerCase();input.parentElement.querySelectorAll("tbody tr").forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q));}</script></html>')
(A/'Detailed_Diagnostic_Report.html').write_text('\n'.join(body))

readme='''START HERE - Mazda diagnostic evidence, 7 December 2026

Analysis/Detailed_Diagnostic_Report.pdf : readable full assessment and next steps.
Analysis/Detailed_Diagnostic_Report.html : same assessment plus searchable per-channel tables.
Analysis/Detailed_Diagnostic_Report.txt : plain-text assessment.
Analysis/Garage_Booking_Brief.txt : short handover for a Mazda diesel specialist.
Analysis/raw_manifest.csv and .json : every original path, renamed copy, size and SHA-256.
Analysis/Raw_Data_Final_Integrity_Check.json : copied and source files checked against capture hashes.

Raw_Data/FORScan : original-byte DTC text, CSVs, FSL native replays and PID configurations.
Raw_Data/OBDwiz : original-byte native SQLite logs, CSVs, XML reports/snapshots and configuration.

Ignition_ON_Engine_OFF = RPM zero in available live data; SSU condition also follows test context.
Engine_ON_Cold_Running = live running data, not fully warm.
Mixed_Engine_OFF... = engine-off section followed by running; do not treat whole file as running.
Historical_Freeze_Frame = older fault-event data, regardless of when the file was saved.
Configuration = selected channels/profile only, not extra measurements.

Copies were renamed only. Contents of original source files and raw copies were not changed.
All decoded tables, figures and interpretation live in Analysis, outside Raw_Data.
The proprietary FORScan FSL files are preserved for native replay; numeric review uses their associated CSV exports.
OBDwiz native logs were read as SQLite with mode=ro and decoded with their stored PID metadata.
No DTC clear, service reset, actuator command, programming or vehicle communication was performed by this preservation/analysis process.
'''
(ROOT/'START_HERE.txt').write_text(readme)
shutil.copy2('/private/tmp/mazda_case_analysis_20261207.py',A/'Analysis_Method.py')
shutil.copy2('/private/tmp/mazda_case_report_20261207.py',A/'Report_Method.py')
print(json.dumps({'report_pdf':str(A/'Detailed_Diagnostic_Report.pdf'),'report_html':str(A/'Detailed_Diagnostic_Report.html'),'dtc_rows':len(dtcs),'report_sections':len(sections),'report_words':len(' '.join(plain).split()),'html_bytes':(A/'Detailed_Diagnostic_Report.html').stat().st_size}))

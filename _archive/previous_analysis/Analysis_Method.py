from pathlib import Path
import csv, json, hashlib, sqlite3, re, collections, datetime
import xml.etree.ElementTree as ET
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path('/Users/jabedhossain/Desktop/Mazda_CK66JYB_Diagnostics_2026-12-07')
A=ROOT/'Analysis'; R=ROOT/'Raw_Data'
manifest=json.loads((A/'raw_manifest.json').read_text())
renames={
 'Condition_To_Verify__05_PCM_Start_Idle_Manoeuvre':'Mixed_Engine_OFF_Start_Cold_Idle_Manoeuvre__05_PCM',
 'Condition_To_Verify__Running_Session_Data_Grid':'Engine_ON_Cold_Running__Data_Grid',
 'Condition_To_Verify__CSVLog_20261207_011927':'Engine_ON_Cold_Running__CSVLog_20261207_011927',
 'Condition_To_Verify__CSVLog_20261207_011956':'Engine_ON_Cold_Running__CSVLog_20261207_011956',
 'Condition_To_Verify__Native_Log__20261207_003625':'Ignition_ON_Engine_OFF__Native_Log_20261207_003625',
 'Condition_To_Verify__Native_Log__20261207_003655':'Ignition_ON_Engine_OFF__Native_Log_20261207_003655',
 'Condition_To_Verify__Native_Log__20261207_003705':'Ignition_ON_Engine_OFF__Native_Log_20261207_003705',
 'Condition_To_Verify__Native_Log__20261207_010845':'Mixed_Engine_OFF_Cold_Running__Native_Log_20261207_010845',
 'Condition_To_Verify__Native_Log__20261207_011955':'Engine_ON_Cold_Running__Native_Log_20261207_011955',
}
for e in manifest:
 old=ROOT/e['copy']; new=old
 for before,after in renames.items():
  if old.stem==before:
   new=old.with_name(after+old.suffix)
   if old.exists(): old.rename(new)
   e['copy']=str(new.relative_to(ROOT))
   e['classification']='Mixed off/start/cold running' if after.startswith('Mixed') else ('Engine running, cold' if after.startswith('Engine_ON') else 'Ignition on, engine off')
 assert hashlib.sha256(new.read_bytes()).hexdigest()==e['sha256'],str(new)
(A/'raw_manifest.json').write_text(json.dumps(manifest,indent=2))
with (A/'raw_manifest.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(manifest[0]));w.writeheader();w.writerows(manifest)

def meaning(c):
 c=c.upper()
 if c.startswith('TIME('):return 'Export elapsed time; rows include held values, not fresh samples of every PID.'
 if c.startswith(('DP_DPF','EXHP_DIF')):return 'DPF pressure difference; validate sensor, zero, hoses and flow conditions before diagnosing restriction.'
 if c.startswith('EXHPRES'):return 'Absolute exhaust pressure; compare with atmospheric pressure engine off; not DPF differential pressure.'
 if c.startswith(('PM_ACC','PM_GEN')):return 'PCM soot estimate/model, not a direct ash measurement; models can disagree.'
 if c.startswith('REG_DIS'):return 'PCM distance since last recorded DPF regeneration; not a direct observation of every attempted regeneration.'
 if c.startswith(('REG_REQ','DPF_')):return 'DPF lamp, regeneration counter or request status; read-only observation, not a commanded regeneration.'
 if c.startswith(('OIL_DIL','OILCHG')):return 'PCM oil-dilution estimate or distance since reset; cannot measure actual fuel contamination or prove oil quality.'
 if c.startswith(('EOP','OIL_P')):return 'Oil pressure/control PID; scaling and sensor validity require OEM verification; not a mechanical gauge test.'
 if c.startswith(('ECT2','CACT11','IAT11','IAT13')):return 'Temperature channel with suspect/default readings in this case; validate support/scaling before declaring a sensor fault.'
 if c.startswith(('ECT','EOT','IAT','AMB_TEMP','BATT_TEMP','CACT','FRT','EXHTEMP')):return 'Temperature or temperature-related support/voltage; cold tests do not establish fully-warm performance. Some aliases may be unsupported.'
 if c.startswith(('MAF','MAP','BARO','TCA','TCB','BP_A','BBP','BFP','BOOST')):return 'Airflow/intake/boost/atmospheric PID; generic and enhanced aliases have scaling/support disagreements; retain identities.'
 if c.startswith(('EGR','LPEGR')):return 'EGR command/feedback/error/learning or cooler bypass; zeros during cold/fail-safe operation do not prove a stuck valve.'
 if c.startswith(('ISV','TAC','TP_')):return 'Intake shutter/throttle command/feedback/learning; percent and degrees are different scales. Diesel throttle is not accelerator position.'
 if c.startswith(('INJ1','INJ2','INJ3','INJ4')):return 'Cylinder fuel correction; cold unloaded balance only, not injector leak/seal/nozzle health proof.'
 if c.startswith(('FI_LRN','INJ_AL','INJ_WL')):return 'Stored injector learning/correction or learning history; no procedure commanded; compare at OEM specified conditions.'
 if c.startswith(('FRP','FIP','FP_','FIA','FUEL_TIMING')):return 'Fuel rail, fuel-pump or injection command/feedback; compare actual with desired at steady conditions; aliases not independent sensors.'
 if c.startswith(('FLI','FUEL_TYPE')):return 'Fuel level estimate or fuel identification; not a precision tank measurement.'
 if c.startswith(('CLU','CLUTCH','CPP','INHIBIT','PN_SW','INGEAR','M_GEAR','REV_SW','P_RANGE')):return 'Clutch/neutral/gear/start interlock state; transitions depend on switch travel and calculated gear. A working sample does not rule out an intermittent fault.'
 if c.startswith(('VPWR','BATT','ALT','GENVD','ALTT')):return 'Electrical supply, charging or battery management estimate; measured loaded voltage is not a rested battery capacity test.'
 if c.startswith(('RPM','RUNTM','TOTAL_TIME','ARPM')):return 'Engine speed/runtime/desired idle or accumulated time; distinguishes engine off from running.'
 if c.startswith(('VSS','TOTAL_DIST','CLR_DIST','MIL_DIST','WARM_UP')):return 'Vehicle speed/distance/history counter; brief low-speed motion may not update calculated gear reliably.'
 if c.startswith(('APP','LOAD')):return 'Accelerator signal or calculated load; pedal position is separate from diesel intake shutter position.'
 if c.startswith(('REGV','REGR','WGV','COMP_BPV','TB_LRN','CC_DIF')):return 'Turbocharger/regulating/bypass actuator command, feedback or learning; cold unloaded operation cannot establish boost performance under road load.'
 if c.startswith(('O2','HTR','GPC','GP_LMP','FANDC','EXH_FL','PCVHC')):return 'Combustion/exhaust/heater/glow/fan control feedback; support and operating conditions matter; not an independent pass/fail test.'
 if c.startswith(('MIL','DTC')):return 'Diagnostic indicator or snapshot identifier; a zero/current lamp-off state does not erase a stored trouble code.'
 if c.startswith(('CAP_SYS','ECT1_SUP','ECT2_SUP')):return 'Capability/support field; encoded metadata rather than a physical sensor measurement.'
 if c.startswith(('AC','I-STOP','BOO','SED','WT_')):return 'Ancillary engine/air-conditioning/start-stop/brake/water status or control; recorded states do not establish complete system health.'
 return 'Body/switch/status/configuration channel; recorded state only. Unchanged or unexercised channels are not functional tests; confirm exact meaning/support in VIN-specific OEM documentation.'

summaries=[];fs={};phases={};timeline={}
for f in sorted((R/'FORScan').glob('*.csv')):
 d=pd.read_csv(f,sep=';',dtype=str,keep_default_na=False);fs[f.name]=d
 n=d.apply(pd.to_numeric,errors='coerce');t=n.iloc[:,0]/1000
 rpm=n.get('RPM(1/min)',pd.Series(np.nan,index=d.index))
 masks={'all_rows':pd.Series(True,index=d.index)}
 if rpm.notna().any():
  masks['engine_off']=rpm.eq(0);masks['engine_running']=rpm.gt(500)
  masks['steady_idle_selection']=rpm.between(750,900)&n.get('VSS(km/h)',pd.Series(0,index=d.index)).eq(0)&n.get('APP_REL(%)',pd.Series(0,index=d.index)).lt(1)&t.gt(60)
 for phase,mask in masks.items():
  if not mask.any():continue
  for col in d.columns:
   s=d.loc[mask,col];v=n.loc[mask,col].dropna();cats=s[~s.isin(['','-','error'])].unique()
   row={'file':f.name,'phase':phase,'channel':col,'export_rows':len(s),'numeric_rows':len(v),'error_rows':int(s.str.lower().eq('error').sum()),'uninitialised_rows':int(s.isin(['','-']).sum()),'min':float(v.min()) if len(v) else '', 'median_held_rows':float(v.median()) if len(v) else '', 'max':float(v.max()) if len(v) else '', 'last':s.iloc[-1], 'distinct_values':len(cats),'text_states':'; '.join(cats[:30]) if not len(v) else '', 'meaning_and_limit':meaning(col)}
   summaries.append(row)
 timeline[f.name]={'rows':len(d),'channels_excluding_time':len(d.columns)-1,'duration_seconds':float(t.iloc[-1]-t.iloc[0]),'rpm_min':float(rpm.min()) if rpm.notna().any() else None,'rpm_max':float(rpm.max()) if rpm.notna().any() else None}
 if '05_PCM' in f.name:
  run=n;raw=d;times=t
  for phase,mask in masks.items():
   phases[phase]={c:{'min':float(n.loc[mask,c].min()),'median':float(n.loc[mask,c].median()),'max':float(n.loc[mask,c].max())} for c in d.columns if mask.any() and n.loc[mask,c].notna().any()}
  for c in ['RPM(1/min)','DP_DPF(kPa)','VPWR(V)','VSS(km/h)','APP_REL(%)']:
   v=n[c];timeline[f.name][c]={'min_time':float(t[v.idxmin()]),'max_time':float(t[v.idxmax()])}
  timeline[f.name]['first_rpm_over_500_seconds']=float(t[rpm.gt(500)].iloc[0])
  for c in ['M_GEAR','CLU_SW','REV_SW','DPF_LMP','REG_REQ_A','REG_REQ_F']:
   z=d[c];chg=z.ne(z.shift())&~z.isin(['','-']);timeline[f.name][c]=[{'seconds':float(t[i]),'state':str(z[i])} for i in z.index[chg]][:70]
  moving=n['VSS(km/h)'].gt(0)
  timeline[f.name]['movement']={'first_seconds':float(t[moving].iloc[0]),'last_seconds':float(t[moving].iloc[-1]),'max_kmh':float(n['VSS(km/h)'].max())} if moving.any() else None
 if '04_SSU' in f.name:
  for c in ['CLUTCH_SW','INHIBIT_SW']:
   z=d[c];chg=z.ne(z.shift())&~z.isin(['','-']);timeline[f.name][c]=[{'seconds':float(t[i]),'state':str(z[i])} for i in z.index[chg]]
pd.DataFrame(summaries).to_csv(A/'FORScan_All_Channels_By_Condition.csv',index=False)
(A/'FORScan_Phase_Statistics.json').write_text(json.dumps(phases,indent=2))

obds=[];native_series={};metadata_map={};native_timeline={}
for f in sorted((R/'OBDwiz').glob('*.dlg')):
 con=sqlite3.connect(f'file:{f}?mode=ro',uri=True)
 data=pd.read_sql_query('select * from PidDataEntry',con);meta=pd.read_sql_query('select * from PidMetadataEntry',con)
 start=int(data.Time.min());end=int(data.Time.max());data['elapsed_seconds']=(data.Time-start)/1e7
 metadata_map.update({(str(m.PidType),str(m.UniqueId)):(m.PidDescription,m.MetricUnitName) for m in meta.itertuples()})
 data=data.merge(meta,on=['PidType','UniqueId'],how='left')
 data.to_csv(A/(f.stem+'__Decoded_Samples.csv'),index=False)
 for (pt,uid),g in data.groupby(['PidType','UniqueId']):
  v=g.Value;obds.append({'file':f.name,'pid_type':pt,'pid_uid':uid,'name':g.PidDescription.iloc[0],'metric_unit':g.MetricUnitName.iloc[0],'fresh_samples':len(g),'min':float(v.min()),'median_fresh_samples':float(v.median()),'max':float(v.max()),'first_elapsed_seconds':float(g.elapsed_seconds.min()),'last_elapsed_seconds':float(g.elapsed_seconds.max())})
 r=data[(data.PidType==1)&(data.UniqueId=='0C')]
 native_timeline[f.name]={'duration_seconds':(end-start)/1e7,'entries':len(data),'channels':len(meta),'rpm_min':float(r.Value.min()),'rpm_max':float(r.Value.max()),'first_observed_running_seconds':float(r[r.Value>500].elapsed_seconds.min()) if (r.Value>500).any() else None,'app_local_start':str(datetime.datetime(1,1,1)+datetime.timedelta(microseconds=start//10))}
 native_series[f.name]=data
 con.close()
pd.DataFrame(obds).to_csv(A/'OBDwiz_Native_Log_All_Channels.csv',index=False)

xmlrows=[];structures={};s06=[]
for f in sorted((R/'OBDwiz').iterdir()):
 if f.suffix in ['.dlg','.csv']:continue
 try: tree=ET.parse(f);root=tree.getroot()
 except ET.ParseError:continue
 structures[f.name]={'root':root.tag,'nodes':len(list(root.iter())),'top_level_elements':collections.Counter(x.tag for x in root)}
 def walk(el,path):
  path=path+'/'+el.tag
  pid=el.find('PID')
  if pid is not None and el.find('ValueMetric') is not None:
   pt=pid.attrib.get('pt','');uid=pid.attrib.get('uid','');desc,unit=metadata_map.get((pt,uid),('Unmapped PID; use source identity/OEM reference','Metric field; exact unit requires PID definition'))
   xmlrows.append({'file':f.name,'xml_path':path,'pid_type':pt,'pid_uid':uid,'description':desc,'metric_unit':unit,'value_metric_text':el.findtext('ValueMetric')})
  for child in el:walk(child,path)
 walk(root,'')
 # Keep every XML leaf and attributes in a separate decoded index, including DTC and Mode06 information.
 leaves=[]
 def leafwalk(el,path):
  path=path+'/'+el.tag
  if el.attrib:leaves.append({'path':path,'kind':'attributes','value':json.dumps(el.attrib,sort_keys=True)})
  if len(el)==0:leaves.append({'path':path,'kind':'text','value':el.text or ''})
  for i,child in enumerate(el):leafwalk(child,path+f'[{i}]')
 leafwalk(root,'')
 pd.DataFrame(leaves).to_csv(A/(f.stem+'__XML_Fields.csv'),index=False)
pd.DataFrame(xmlrows).to_csv(A/'OBDwiz_XML_All_PID_Readings.csv',index=False)
(A/'OBDwiz_XML_Structure_Index.json').write_text(json.dumps(structures,indent=2))

csvstats=[]
for f in sorted((R/'OBDwiz').glob('*.csv')):
 lines=f.read_text().splitlines();skip=next(i for i,x in enumerate(lines) if x.startswith('Time'))
 d=pd.read_csv(f,skiprows=skip);n=d.apply(pd.to_numeric,errors='coerce')
 rpmcol=next(c for c in n.columns if 'Engine RPM' in c)
 mask=n[rpmcol].gt(500)
 for col in n.columns:
  v=n.loc[mask,col].dropna()
  csvstats.append({'file':f.name,'channel_and_export_unit':col,'populated_running_rows':len(v),'min':float(v.min()) if len(v) else None,'median':float(v.median()) if len(v) else None,'max':float(v.max()) if len(v) else None,'initialisation_note':'Statistics exclude rows before RPM>500. Other PIDs can still initialise asynchronously; use native logs for fresh sample validation.'})
pd.DataFrame(csvstats).to_csv(A/'OBDwiz_CSV_All_Channels_Running.csv',index=False)

# Plot retained CSV values without implying that every row is a fresh measurement.
fig,axs=plt.subplots(5,1,figsize=(11.7,12.5),sharex=True)
axs[0].plot(times,run['RPM(1/min)'],color='#17375e');axs[0].set_ylabel('Engine rpm')
axs[1].plot(times,run['DP_DPF(kPa)'],label='DPF differential kPa',color='#aa2020');axs[1].set_ylabel('DPF delta kPa')
axs[2].plot(times,run['MAF(g/s)'],label='MAF alias 1');axs[2].plot(times,run['MAF(g/s).1'],label='MAF alias 2');axs[2].set_ylabel('Exported g/s');axs[2].legend(loc='upper left',fontsize=8)
axs[3].plot(times,run['ECT(°C)'],label='Coolant');axs[3].plot(times,run['EOT(°C)'],label='Oil');axs[3].set_ylabel('Temperature C');axs[3].legend(fontsize=8)
axs[4].plot(times,run['VPWR(V)'],label='PCM supply V');axs[4].set_ylabel('Supply V');axs[4].set_xlabel('Seconds from FORScan recording start')
for ax in axs:
 ax.grid(alpha=.25);moving=run['VSS(km/h)'].gt(0)
 if moving.any():ax.axvspan(times[moving].min(),times[moving].max(),color='#ffd966',alpha=.35)
fig.suptitle('FORScan: engine off, start, cold running and brief manoeuvre\nYellow: interval containing observed 1 km/h motion; exported values are held between polls',fontsize=12)
fig.tight_layout(rect=[0,0,1,.95]);fig.savefig(A/'FORScan_Cold_Run_Overview.png',dpi=170);plt.close(fig)

fig,axs=plt.subplots(3,1,figsize=(11.7,8.3),sharex=True)
name=next(x for x in native_series if '010845' in x);data=native_series[name]
for ax,uid,label in zip(axs,['0C','7A.1','42'],['Engine rpm','DPF delta kPa','PCM supply V']):
 g=data[(data.PidType==1)&(data.UniqueId==uid)]
 ax.plot(g.elapsed_seconds,g.Value,'.-',markersize=2);ax.set_ylabel(label);ax.grid(alpha=.25)
axs[-1].set_xlabel('Seconds from native OBDwiz log start (01:08:45 app local time)')
fig.suptitle('OBDwiz independent cold-running recording: fresh native samples')
fig.tight_layout(rect=[0,0,1,.95]);fig.savefig(A/'OBDwiz_Cold_Run_Overview.png',dpi=170);plt.close(fig)

validation=[]
for e in manifest:
 copied=ROOT/e['copy'];source=Path(e['source']);ch=hashlib.sha256(copied.read_bytes()).hexdigest();sh=hashlib.sha256(source.read_bytes()).hexdigest() if source.exists() else None
 validation.append({'copy':e['copy'],'copy_matches_original_capture':ch==e['sha256'],'source_still_matches_original_capture':sh==e['sha256'],'sha256':ch})
(A/'Raw_Data_Final_Integrity_Check.json').write_text(json.dumps(validation,indent=2))
result={'forscan_recordings':timeline,'obdwiz_recordings':native_timeline,'all_copies_verified':all(x['copy_matches_original_capture'] for x in validation),'all_sources_still_identical':all(x['source_still_matches_original_capture'] for x in validation),'files':len(manifest),'bytes':sum(x['bytes'] for x in manifest)}
(A/'Case_Measurements.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))

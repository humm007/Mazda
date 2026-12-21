"""Build FORScan PCM PID profiles (.PCM) by name.

Run:  python3 -I make_forscan_profiles.py
Writes F_Drive_Check.PCM and G_Regen2.PCM next to this script.

How it works (FORScan 2.3.72):
- A .PCM profile is: 'FORScan PID profile' padded to 0x30, then <u16 2><u16 1><u16 count>,
  then one 12-byte entry per PID: 4-byte PID id + 8 bytes of flags/unit, in list order.
- Every .fsl live log ends with a copy of the profile it was recorded with. The 16:11
  drive log (14 Dec) holds all 181 PCM PIDs; FORScan's 181-column CSV (19:09, same
  profile) lists them in the same order, which gives the name -> entry map.
- Check: all 22 entries of FORScan's own B_DPF.PCM map back to B_DPF's CSV names.
Duplicate names (MAF, MAP, IAT, EGRP, EXHTEMP2) are addressed as NAME#1 / NAME#2.
"""
import os, struct, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S14 = os.path.join(ROOT, 'Raw_Data', 'Session_2026-12-14')
FSL = os.path.join(S14, '3_After_Regeneration', 'FORScan_PCM_All_181_Values__16-11_drive_to_garage.fsl')
CSV = os.path.join(S14, '4_After_Oil_Change', 'FORScan_PCM_All_181_Values__19-09_R6_after_oil_and_clear.csv')
BDPF_PCM = os.path.join(S14, '5_End_of_Day_Logs', 'FORScan_PID_List_B_DPF_default__19-22.PCM')
BDPF_CSV = os.path.join(S14, '1_Before_Clear', 'FORScan_B_DPF_22_Values__13-50_R2_DPF_before.csv')
MAGIC = b'FORScan PID profile'


def entries(blob):
    i = blob.rfind(MAGIC)
    n = struct.unpack_from('<H', blob, i + 0x34)[0]
    return [blob[i + 0x36 + 12 * k:i + 0x42 + 12 * k] for k in range(n)]


def names(csv_path):
    hdr = open(csv_path, encoding='utf-8-sig').readline().strip().split(';')[1:]
    seen, out = collections.Counter(), []
    for h in hdr:
        n = h.split('(')[0]
        seen[n] += 1
        out.append(n)
    dup = {n for n, c in seen.items() if c > 1}
    cnt, res = collections.Counter(), []
    for n in out:
        cnt[n] += 1
        res.append(f'{n}#{cnt[n]}' if n in dup else n)
    return res


ALL = dict(zip(names(CSV), entries(open(FSL, 'rb').read())))
assert len(ALL) == 181
_bd = [e[:4] for e in entries(open(BDPF_PCM, 'rb').read())]
_by_id = {e[:4]: n for n, e in ALL.items()}
assert [_by_id[i].split('#')[0] for i in _bd] == [n.split('#')[0] for n in names(BDPF_CSV)], 'map check failed'

PROFILES = {
    # Drive: P0101 (air mass / EGR / intake shutter / boost), DPF state, codes appearing live.
    'F_Drive_Check': [
        'RPM', 'VSS', 'M_GEAR', 'CLU_SW', 'APP_D', 'LOAD', 'ECT', 'IAT#1', 'IAT#2', 'BARO',
        'MAF#1', 'MAF#2', 'MAF_V', 'MAP#1', 'MAP#2', 'BP_A_CMD', 'WGV', 'REGV',
        'EGRP#1', 'EGRP#2', 'EGRP_ACT', 'EGR_ERR#1', 'EGR_C_BP', 'EGR_C_BP_ACT',
        'ISV_DSD(°)', 'ISV_ACT', 'FRP', 'FRP_DSD',
        'DP_DPF', 'EXHPRES1', 'EXHTEMP1', 'PM_ACC', 'PM_GEN', 'REG_REQ_A', 'REG_REQ_F',
        'DPF_LMP', 'DTC', 'MIL', 'BATT_V',
    ],
    # Before/after the 2nd regeneration: everything B_DPF had, plus counters, oil, loads, codes.
    'G_Regen2': [
        'RPM', 'VSS', 'ECT', 'EOT', 'IAT#1', 'BARO', 'MAF#1', 'MAF#2', 'MAP#1', 'MAP#2',
        'DP_DPF', 'EXHP_DIF_AVE', 'EXHPRES1', 'EXHTEMP1', 'EXHTEMP2#1', 'EXHTEMP2#2',
        'PM_ACC', 'PM_ACC_DSD', 'PM_GEN', 'REG_REQ_A', 'REG_REQ_F', 'REG_DIS', 'DPF_REG_CNT',
        'DPF_LMP', 'DPF_LMP_CNT', 'OIL_DIL', 'EGRP#1', 'ISV_DSD(°)', 'FANDC',
        'BATT_V', 'GENVDSD', 'ALT_CUR_DSD', 'DTC', 'MIL', 'CLR_DIST', 'WARM_UPS',
    ],
}

# 'ISV_DSD' exists twice with different units (% and °): pick by unit byte 0x18 (degrees).
_isv = [n for n in ALL if n.startswith('ISV_DSD#')]
ALL['ISV_DSD(°)'] = next(ALL[n] for n in _isv if ALL[n][5] == 0x18)

for name, pids in PROFILES.items():
    assert len(set(pids)) == len(pids), name
    body = b''.join(ALL[p] for p in pids)
    out = MAGIC.ljust(0x30, b' ') + struct.pack('<HHH', 2, 1, len(pids)) + body
    path = os.path.join(HERE, name + '.PCM')
    open(path, 'wb').write(out)
    print(f'{name}.PCM  {len(pids)} PIDs  {len(out)} bytes')

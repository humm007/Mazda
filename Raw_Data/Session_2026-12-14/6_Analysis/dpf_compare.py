"""14 Dec 2026 session: DPF before/after comparison and .fsl reader.

Run from anywhere:  python3 -I dpf_compare.py
Writes R2_vs_R4_DPF_comparison.csv next to this script and prints a summary.

.fsl layout (FORScan 2.3.72, format 3): see the memory note / Session_2026-12-10 write-up.
B_DPF scalings below were confirmed on 14 Dec against FORScan's own CSV of R2
(18,355 rows, only display rounding differs).
"""
import csv, os, struct
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(HERE)
NOVAL = 0xCDCDDCDC

B_DPF = ['RPM', 'ECT', 'MAF1', 'MAF2', 'MAP1', 'MAP2', 'DP_DPF', 'EXHPRES1', 'EXHTEMP1',
         'EXHTEMP2a', 'EXHTEMP2b', 'PM_ACC', 'PM_ACC_DSD', 'PM_GEN', 'REG_REQ_A', 'REG_REQ_F',
         'REG_DIS', 'DPF_REG_CNT', 'DPF_LMP', 'DPF_LMP_CNT', 'BATT_V', 'VSS']
SCALE = {'RPM': (0.25, 0), 'ECT': (1, -40), 'MAF1': (1 / 32, 0), 'MAF2': (0.01, 0), 'MAP1': (1, 0),
         'MAP2': (1 / 32, 0), 'DP_DPF': (0.01, 0), 'EXHPRES1': (0.01, 0), 'EXHTEMP1': (0.1, -40),
         'EXHTEMP2a': (0.1, -40), 'EXHTEMP2b': (0.1, -40), 'PM_ACC': (1 / 655.35, 0),
         'PM_ACC_DSD': (1 / 655.35, 0), 'PM_GEN': (1 / 655.35, 0), 'REG_DIS': (1 / 640, 0),
         'BATT_V': (0.05, 6)}


def read_bdpf_fsl(path):
    """Decode a B_DPF (22-value) .fsl into {name: array}; DPF_LMP -> 1 = On."""
    b = open(path, 'rb').read()
    _ver, _start, poff, _mm, nrows, nch = struct.unpack_from('<HI4xIIII', b, 0x30)
    rs = (nch + 1) * 4
    arr = np.frombuffer(b[poff - nrows * rs:poff], dtype='<u4').reshape(nrows, nch + 1)
    out = {'t': (arr[:, nch] - arr[0, nch]) / 1000.0}
    for c, n in enumerate(B_DPF):
        raw = arr[:, c].astype(float)
        bad = arr[:, c] == NOVAL
        if n == 'DP_DPF':
            bad |= arr[:, c] >= 65000
        if n == 'DPF_LMP':
            v = ((arr[:, c] & 0x100) > 0).astype(float)
        else:
            a, k = SCALE.get(n, (1, 0))
            v = raw * a + k
        v[bad] = np.nan
        out[n] = v
    return out


def read_bdpf_csv(path):
    rows = list(csv.reader(open(path, encoding='utf-8-sig', errors='replace'), delimiter=';'))
    data = rows[1:]
    out = {'t': np.array([float(r[0]) for r in data]) / 1000.0}
    for k, n in enumerate(B_DPF, 1):
        v = []
        for r in data:
            x = r[k] if k < len(r) else '-'
            try:
                v.append(float(x))
            except ValueError:
                v.append({'On': 1.0, 'Off': 0.0}.get(x, np.nan))
        out[n] = np.array(v)
    return out


def band(d, lo, hi):
    m = (d['RPM'] >= lo) & (d['RPM'] < hi)
    return {k: float(np.nanmean(d[k][m])) for k in ('RPM', 'MAF1', 'DP_DPF', 'EXHPRES1', 'EXHTEMP1', 'ECT')}


def last(d, k):
    v = d[k][~np.isnan(d[k])]
    return float(v[-1]) if len(v) else float('nan')


tests = {
    'R2 before (13:50)': read_bdpf_csv(f'{S}/1_Before_Clear/FORScan_B_DPF_22_Values__13-50_R2_DPF_before.csv'),
    'R4 after (15:56)': read_bdpf_csv(f'{S}/3_After_Regeneration/FORScan_B_DPF_22_Values__15-56_R4_DPF_after.csv'),
    '19:22 autosave': read_bdpf_fsl(f'{S}/4_After_Oil_Change/FORScan_B_DPF_22_Values__19-22_UNSAVED_autosave.fsl'),
}
rows = []
for name, d in tests.items():
    idle, mid = band(d, 650, 900), band(d, 1850, 2150)
    row = {'test': name, 'seconds': round(float(d['t'][-1])),
           'idle_DP_DPF_kPa': idle['DP_DPF'], 'idle_MAF_gs': idle['MAF1'], 'idle_EXHPRES1_kPa': idle['EXHPRES1'],
           '2000rpm_DP_DPF_kPa': mid['DP_DPF'], '2000rpm_MAF_gs': mid['MAF1'], '2000rpm_EXHPRES1_kPa': mid['EXHPRES1'],
           'ECT_C': idle['ECT'], 'PM_ACC_end': last(d, 'PM_ACC'), 'PM_GEN_end': last(d, 'PM_GEN'),
           'REG_DIS_km': last(d, 'REG_DIS'), 'DPF_REG_CNT': last(d, 'DPF_REG_CNT'),
           'DPF_LMP_on_fraction': float(np.nanmean(d['DPF_LMP'])), 'BATT_V_mean': float(np.nanmean(d['BATT_V']))}
    rows.append(row)
with open(f'{HERE}/R2_vs_R4_DPF_comparison.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    for r in rows:
        w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
for r in rows:
    print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})

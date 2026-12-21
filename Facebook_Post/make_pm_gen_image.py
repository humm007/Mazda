"""PM_GEN history image for the Facebook reply to "Show me the PM_GEN" (20 Dec 2026).

Values are the end-of-log readings from the FORScan logs (checked against the CSVs on 20 Dec):
  7 Dec  Raw_Data/FORScan/Ignition_ON_Engine_OFF__03_PCM_All_Read_PIDs.csv
  10 Dec Report/Session_2026-12-10_Note.md (decoded from the .fsl, no CSV; PM_ACC_DSD not noted)
  14 Dec R2 / R4 / R6 CSVs in Raw_Data/Session_2026-12-14/
No VIN, registration, name or file paths go on the image.
Run:  python3 make_pm_gen_image.py   (not -I: matplotlib needs `six` from user site-packages)
Output: PM_GEN_history.png (1440 x 1080) next to this script.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent / "PM_GEN_history.png"

SURFACE, PAGE = "#ffffff", "#f9f9f9"
INK, INK2 = "#191919", "#666666"
BORDER = "#e2e2e2"
BEFORE, AFTER = "#257de0", "#f47230"
CRITICAL = "#dc3c3d"
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial Unicode MS", "DejaVu Sans"]

# date, moment, PM_GEN, PM_ACC, PM_ACC_DSD, REG_DIS km, DPF_REG_CNT, after_regen
ROWS = [
    ("7 Dec", "First read (engine off)", 22.90, 8.87, 8.87, 826.7, 105, False),
    ("10 Dec", "Engine off, before drive", 23.47, 9.16, None, 849.4, 105, False),
    ("14 Dec 13:50", "Before static regen", 24.40, 9.92, 9.86, 879.0, 105, False),
    ("14 Dec 15:56", "After 60 min static regen", 16.43, 0.02, 0.02, 879.0, 105, True),
    ("14 Dec 19:09", "After oil change + clear", 16.57, 0.12, 0.05, 880.1, 105, True),
]

fig = plt.figure(figsize=(7.2, 5.4), dpi=200, facecolor=SURFACE)
L, R = 0.05, 0.95


def text(x, y, s, size=10, color=INK, weight="normal", **kw):
    return fig.text(x, y, s, fontsize=size, color=color, weight=weight, va="top", **kw)


def box(x, y, w, h, face=PAGE, edge=BORDER, lw=0.8):
    fig.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.01",
                                  transform=fig.transFigure, facecolor=face, edgecolor=edge, linewidth=lw))


text(L, 0.965, "Mazda3 2.2 SKYACTIV-D 150PS · FORScan PCM readings · last reading 14 Dec", size=8.5, color=INK2)
text(L, 0.925, "PM_GEN did not reset after the static regen", size=17, weight="bold")
text(L, 0.858, "PM_ACC (from DPF pressure) went to ~0. PM_GEN (calculated) only dropped 24.4 → 16.4.",
     size=9.5, color=INK2)

# table: (header, right edge x, align)
cols = [("Date", 0.05, "left"), ("Moment", 0.215, "left"), ("PM_GEN\ng/L", 0.585, "right"),
        ("PM_ACC\ng/L", 0.69, "right"), ("PM_ACC_DSD\ng/L", 0.815, "right"),
        ("REG_DIS\nkm", 0.905, "right"), ("REG\nCNT", 0.95, "right")]
hy = 0.80
box(0.500, 0.315, 0.100, 0.505, face="#eef5fd", edge="#bcd6f5")  # highlight the PM_GEN column
for h, x, al in cols:
    text(x, hy, h, size=8.5, color=INK2, weight="bold", ha=al, linespacing=1.1)

y = 0.715
for date, moment, gen, acc, dsd, dis, cnt, after in ROWS:
    if after:
        box(L - 0.01, y - 0.058, R - L + 0.02, 0.072, face="#fff4ee", edge="none", lw=0)
        box(0.500, y - 0.058, 0.100, 0.072, face="#fde6d8", edge="none", lw=0)
    vals = [date, moment, f"{gen:.2f}", f"{acc:.2f}", "–" if dsd is None else f"{dsd:.2f}",
            f"{dis:.1f}", f"{cnt}"]
    for (h, x, al), v in zip(cols, vals):
        bold = h.startswith("PM_GEN")
        text(x, y, v, size=11 if bold else 9.5, weight="bold" if bold else "normal",
             color=(AFTER if after else BEFORE) if bold else INK, ha=al)
    y -= 0.083

text(L, 0.285, "What it shows", size=11, weight="bold")
notes = [
    "Before the regen, PM_GEN ≈ 0.028 × REG_DIS at all three readings: it had been counting up for\n"
    "~880 km since the last regen the PCM logged (no completed regen in all that time).",
    "Static regen \"successful\": soot by pressure 9.9 → 0.02 g/L, DPF pressure −90 %. But PM_GEN only\n"
    "fell to 16.4, and REG_DIS and the regen count (105) never reset. It is creeping up again.",
    "DPF light still flashing, P2458 back at every key-on. About 10 miles driven since; new reading tomorrow.",
]
ny = 0.245
for n in notes:
    text(L, ny, "•", size=10, color=INK)
    text(L + 0.02, ny, n, size=8.8, color=INK, linespacing=1.3)
    ny -= 0.075 if "\n" in n else 0.045

fig.savefig(OUT, dpi=200, facecolor=SURFACE)
print("wrote", OUT)

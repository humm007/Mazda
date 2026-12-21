"""Make the one-image summary for the Facebook group post (20 Dec 2026).

Reads the before/after numbers from the Mazda UK send-pack CSV so nothing is retyped.
No VIN, registration or personal details go on the image.
Run:  python3 make_post_image.py   (not -I: matplotlib needs `six` from user site-packages)
Output: Mazda3_DPF_P2458_summary.png (1440 x 1920, 3:4 portrait) next to this script.
"""
import csv
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).resolve().parent
CSV = HERE.parent / "Mazda_UK_Send_Pack_CK66JYB" / "DPF_Before_After_CK66JYB.csv"
OUT = HERE / "Mazda3_DPF_P2458_summary.png"

# Reference palette (dataviz skill, light mode). Before = slot 1, After = slot 2.
SURFACE, PAGE = "#ffffff", "#f9f9f9"
INK, INK2 = "#191919", "#666666"
BASELINE, BORDER = "#c2c2c2", "#e2e2e2"
BEFORE, AFTER = "#257de0", "#f47230"
SERIOUS, CRITICAL = "#f18a59", "#dc3c3d"

plt.rcParams["font.family"] = ["Helvetica Neue", "Arial Unicode MS", "DejaVu Sans"]

# ---- data -------------------------------------------------------------------
with open(CSV, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
before = next(r for r in rows if r["Stage"] == "Before static regeneration")
after = next(r for r in rows if r["Stage"] == "After static regeneration")
oil = next(r for r in rows if r["Stage"].startswith("After oil change"))

def num(row, key):
    return float(row[key])

metrics = [
    ("DPF pressure at idle", "kPa",
     num(before, "Mean DPF differential pressure at idle (kPa)"),
     num(after, "Mean DPF differential pressure at idle (kPa)")),
    ("DPF pressure at ~2,000 rpm", "kPa",
     num(before, "Mean DPF differential pressure near 2000 rpm (kPa)"),
     num(after, "Mean DPF differential pressure near 2000 rpm (kPa)")),
    ("Soot load (PM_ACC)", "g/L",
     num(before, "PM_ACC at end of log (g/L)"),
     num(after, "PM_ACC at end of log (g/L)")),
]
cnt_b, cnt_a = int(num(before, "DPF_REG_CNT at end of log")), int(num(oil, "DPF_REG_CNT at end of log"))
dis_b, dis_a = num(before, "REG_DIS at end of log (km)"), num(oil, "REG_DIS at end of log (km)")

# ---- canvas -----------------------------------------------------------------
fig = plt.figure(figsize=(7.2, 9.6), dpi=200, facecolor=SURFACE)
L, R = 0.06, 0.94  # page margins (figure fraction)


def text(x, y, s, size=10, color=INK, weight="normal", **kw):
    return fig.text(x, y, s, fontsize=size, color=color, weight=weight, va="top", **kw)


def box(x, y, w, h, face=PAGE, edge=BORDER, lw=0.8):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                       transform=fig.transFigure, facecolor=face, edgecolor=edge, linewidth=lw)
    fig.add_artist(p)


def section(y, n, title):
    text(L, y, f"{n}", size=11, color=SURFACE, weight="bold",
         bbox=dict(boxstyle="circle,pad=0.25", facecolor=INK, edgecolor="none"))
    text(L + 0.045, y, title, size=12.5, weight="bold")


# header
text(L, 0.975, "Mazda3 2.2 SKYACTIV-D 150PS · 66 plate · manual · ~141,250 miles · FORScan data",
     size=9, color=INK2)
text(L, 0.950, "DPF is clean after a forced regen, but the DPF\nlight still flashes and P2458 keeps coming back",
     size=17.5, weight="bold", linespacing=1.15)

# ---- 1: before vs after bars --------------------------------------------------
section(0.862, 1, "Before vs after FORScan static regeneration (14 Dec)")
# legend (always present for 2 series)
lx = L + 0.045
for label, col in (("Before", BEFORE), ("After", AFTER)):
    fig.add_artist(FancyBboxPatch((lx, 0.818), 0.022, 0.012, boxstyle="round,pad=0,rounding_size=0.003",
                                  transform=fig.transFigure, facecolor=col, edgecolor="none"))
    text(lx + 0.03, 0.833, label, size=10, color=INK2)
    lx += 0.15

row_top = 0.805
for title, unit, b, a in metrics:
    drop = (b - a) / b * 100
    text(L, row_top, title, size=11, weight="bold")
    text(R, row_top, f"−{drop:.0f}%" if drop < 99.5 else f"−{drop:.1f}%", size=11,
         weight="bold", color=INK, ha="right")
    ax = fig.add_axes([L, row_top - 0.074, R - L, 0.052])
    ax.barh([1, 0], [b, a], height=0.72, color=[BEFORE, AFTER], edgecolor=SURFACE, linewidth=2)
    ax.set_xlim(0, b * 1.28)
    ax.set_ylim(-0.6, 1.6)
    ax.axvline(0, color=BASELINE, linewidth=1)
    for yv, v in ((1, b), (0, a)):
        ax.text(v + b * 0.015, yv, f"{v:.2f} {unit}", va="center", ha="left", fontsize=10.5, color=INK)
    ax.axis("off")
    row_top -= 0.088

text(L, row_top + 0.004,
     "Same test both times, warm engine: 2 min idle → 2 min at 2,000 rpm → 1 min idle.",
     size=9, color=INK2)

# ---- 2: what did NOT change -------------------------------------------------
section(0.505, 2, "…but the engine computer did not register it")
tiles = [
    ("Regen count (DPF_REG_CNT)", f"{cnt_b} → {cnt_a}", "did not go up"),
    ("Distance since regen (REG_DIS)", f"{dis_b:.0f} → {dis_a:.0f} km", "did not reset"),
    ("DPF warning light", "Flashing → flashing", "still on"),
    ("P2458 (DPF excess soot, mid)", "Back at every key-on", "even after clearing"),
]
tw, th, gap = (R - L - 0.025) / 2, 0.072, 0.012
tiles_top = 0.477  # top edge of the first tile row, below the section heading
for i, (t, v, note) in enumerate(tiles):
    x = L + (i % 2) * (tw + 0.025)
    y = tiles_top - th - (i // 2) * (th + gap)
    box(x, y, tw, th)
    text(x + 0.018, y + th - 0.010, t, size=9, color=INK2)
    text(x + 0.018, y + th - 0.028, v, size=13.5, weight="bold")
    text(x + 0.018, y + 0.020, "✕", size=9, color=CRITICAL, weight="bold")
    text(x + 0.045, y + 0.020, note, size=9, color=INK2)

# ---- 3: fault codes ---------------------------------------------------------
section(0.302, 3, "Fault codes (FORScan, all modules, last read 14 Dec)")
text(L, 0.270, "⚠", size=12, color=CRITICAL)
text(L + 0.035, 0.270, "P2458:00  DPF excess accumulation (mid)", size=11, weight="bold")
text(L + 0.035, 0.249, "ACTIVE. Set again at key-on, engine off, straight after every clear.", size=9.5, color=INK2)
text(L + 0.004, 0.222, "–", size=12, color=INK2, weight="bold")
text(L + 0.035, 0.222, "P0101:00  Mass air flow sensor range/performance", size=11, weight="bold")
text(L + 0.035, 0.201, "Cleared 14 Dec, not back at the 14 Dec reads. Not re-read since the 20 Dec drive.",
     size=9.5, color=INK2)
hist = ("History only, other modules: ABS C1031 (TPMS calibration), U0401 · Camera U0401, "
        "U0415, C1001 · Parking sensor B1B36 · SSU P0830 (clutch switch, seen once)")
text(L, 0.176, textwrap.fill(hist, 92), size=8.8, color=INK2, linespacing=1.3)

# ---- 4: the new symptom -----------------------------------------------------
box(L, 0.056, R - L, 0.074, face="#fff4ee", edge=SERIOUS, lw=1.2)
text(L + 0.018, 0.120, "⚠  NEW, 20 Dec", size=10, weight="bold", color=INK)
text(L + 0.018, 0.100,
     "Jerking / surging in 2nd, 3rd and 4th at steady light throttle\nunder 2,000 rpm. It never did this before.",
     size=11, weight="bold", linespacing=1.2)

# footer
text(L, 0.040,
     "Also done: EGR valve + cooler bypass plugs found unplugged and reconnected (10 Dec) · injector calibration OK\n"
     "· oil + filter changed (5W-30 C3) and oil reset (14 Dec). Codes cleared with OBDwiz (FORScan clear did nothing).",
     size=7.6, color=INK2, linespacing=1.35)

fig.savefig(OUT, dpi=200, facecolor=SURFACE)
print("wrote", OUT)

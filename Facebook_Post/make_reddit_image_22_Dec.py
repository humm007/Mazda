"""One-image summary for the Reddit / forum post of 22 Dec 2026 (after the 2nd static regen).

Every number below was read from the FORScan CSVs and checked on 22 Dec:
  7 Dec   Raw_Data/FORScan/Ignition_ON_Engine_OFF__03_PCM_All_Read_PIDs.csv
  10 Dec  Report/Session_2026-12-10_Note.md (decoded .fsl)
  14 Dec  Raw_Data/Session_2026-12-14/ R2 (before regen 1), R4 (after), R6 19:09
  21 Dec  Raw_Data/Session_2026-12-21/ R7a (before regen 2), R7 (after), 23:20 idle log
DP_DPF: 14 Dec = mean at warm idle (R2_vs_R4_DPF_comparison.csv), 21 Dec = median at warm idle.
EXHPRES1 idle spec (approx. 100 kPa) is from Mazda's PID table, id0140z7802500.
No VIN, registration or name goes on the image.
Run:  python3 make_reddit_image_22_Dec.py   (not -I: matplotlib needs `six` from user site-packages)
Output: Mazda3_P2458_two_regens_22_Dec.png (1440 x 2760) next to this script.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent / "Mazda3_P2458_two_regens_22_Dec.png"

# Reference palette (dataviz skill, light mode), validated: PM_GEN = slot 1, PM_ACC = slot 2.
SURFACE, PAGE = "#ffffff", "#f9f9f9"
INK, INK2 = "#191919", "#666666"
GRID, BASELINE, BORDER = "#e7e7e7", "#c2c2c2", "#e2e2e2"
GEN, ACC = "#257de0", "#f47230"
CRITICAL = "#dc3c3d"
TINT_GEN, TINT_ACC, TINT_BAD = "#eef5fd", "#fff4ee", "#fdecec"
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial Unicode MS", "DejaVu Sans"]

# ---- data: (REG_DIS km, PM_GEN g/L, PM_ACC g/L) in time order -------------------
POINTS = [
    (826.7, 22.90, 8.87),   # 7 Dec, engine off
    (849.4, 23.47, 9.16),   # 10 Dec, engine off
    (879.0, 24.40, 9.92),   # 14 Dec 13:50, before regen 1
    (879.0, 16.43, 0.02),   # 14 Dec 15:56, after regen 1
    (880.1, 16.57, 0.12),   # 14 Dec 19:09, after oil change
    (957.3, 18.28, 8.92),   # 21 Dec 21:12, before regen 2 (after 75 km of driving)
    (957.3, 9.41, 1.39),    # 21 Dec 22:22, after regen 2
    (957.3, 9.47, 0.07),    # 21 Dec 23:20, after full code clear
]

COLS = ["14 Dec\nbefore regen 1", "14 Dec\nafter regen 1", "21 Dec\nbefore regen 2",
        "21 Dec\nafter regen 2", "21 Dec 23:20\nafter full clear"]
ROWS = [
    # PID, what it is, values, row style
    ("PM_GEN", "g/L · PCM's soot model", ["24.40", "16.43", "18.28", "9.41", "9.47"], "gen"),
    ("PM_ACC", "g/L · soot from DPF pressure", ["9.92", "0.02", "8.92", "1.39", "0.07"], "acc"),
    ("PM_ACC_DSD", "g/L", ["9.86", "0.02", "8.88", "0.00", "0.02"], ""),
    ("DP_DPF", "kPa · DPF pressure at idle", ["2.48", "0.25", "2.4", "0.2", "0.1"], ""),
    ("EXHPRES1", "kPa · exhaust pressure, idle (Mazda: ≈100)", ["108.0", "105.6", "106.0", "103.4", "103.3"], ""),
    ("DPF_REG_CNT", "regen counter", ["105", "105", "105", "105", "105"], "stuck"),
    ("REG_DIS", "km since last counted regen", ["879.0", "879.0", "957.3", "957.3", "957.3"], "stuck"),
    ("OIL_DIL", "g · PCM fuel-in-oil estimate", ["0", "–", "0", "201", "198"], ""),
    ("REG_REQ_A / _F", "FORScan regen request flags", ["Off / Off"] * 5, ""),
    ("DPF lamp", "dashboard", ["Flashing"] * 5, ""),
    ("P2458 (PCM)", "MIL stays off", ["Present", "Present", "Present", "Present", "Back in 5 min"], "code"),
]

# ---- canvas: positions are inches from the top, converted to figure fractions -------
W, H = 7.2, 13.8
fig = plt.figure(figsize=(W, H), dpi=200, facecolor=SURFACE)
L, R = 0.055, 0.945


def Y(inches):
    return 1 - inches / H


def text(x, y_in, s, size=9.5, color=INK, weight="normal", **kw):
    return fig.text(x, Y(y_in), s, fontsize=size, color=color, weight=weight, va="top", **kw)


def band(y_top_in, h_in, face, x0=L - 0.008, x1=R + 0.008, edge="none", lw=0, r=0.004):
    fig.add_artist(FancyBboxPatch((x0, Y(y_top_in + h_in)), x1 - x0, h_in / H,
                                  boxstyle=f"round,pad=0,rounding_size={r}", transform=fig.transFigure,
                                  facecolor=face, edgecolor=edge, linewidth=lw))


def section(y_in, n, title):
    text(L, y_in, f"{n}", size=10, color=SURFACE, weight="bold",
         bbox=dict(boxstyle="circle,pad=0.25", facecolor=INK, edgecolor="none"))
    text(L + 0.042, y_in, title, size=12, weight="bold")


# ---- header -------------------------------------------------------------------------
text(L, 0.22, "2016 Mazda3 2.2 SKYACTIV-D 150PS · UK · manual · 227k km (141k mi) · "
              "FORScan 2.3.72 + OBDLink EX", size=8.2, color=INK2)
text(L, 0.42, "P2458 + flashing DPF light come back at every key-on,\n"
              "after two \"successful\" 60-min static regens", size=15.5, weight="bold", linespacing=1.15)
text(L, 1.02, "The DPF reads clean by pressure. But the PCM's own soot figure (PM_GEN) is still 9.5 g/L,\n"
              "the regen counter never moved, and the soot comes back about 5× faster than the PCM's model.",
     size=9, color=INK2, linespacing=1.4)

# ---- 1: chart -----------------------------------------------------------------------
section(1.58, 1, "PM_GEN vs PM_ACC across both static regens")
lx = L + 0.042
for label, col in (("PM_GEN: PCM's soot model", GEN), ("PM_ACC: soot from DPF pressure", ACC)):
    fig.add_artist(FancyBboxPatch((lx, Y(2.02)), 0.022, 0.06 / H, boxstyle="round,pad=0,rounding_size=0.002",
                                  transform=fig.transFigure, facecolor=col, edgecolor="none"))
    text(lx + 0.03, 1.94, label, size=8.5, color=INK2)
    lx += 0.33

ax_top, ax_h = 2.45, 2.35
ax_l, ax_w = L + 0.045, R - L - 0.175
ax = fig.add_axes([ax_l, Y(ax_top + ax_h), ax_w, ax_h / H])
xs = [p[0] for p in POINTS]
for idx, col in ((1, GEN), (2, ACC)):
    ax.plot(xs, [p[idx] for p in POINTS], color=col, lw=1.8, marker="o", ms=4.5,
            markeredgecolor=SURFACE, markeredgewidth=1.0, zorder=3, clip_on=False)
YMAX = 26
ax.set_xlim(815, 965)
ax.set_ylim(0, YMAX)
ax.set_yticks([0, 5, 10, 15, 20, 25])
ax.tick_params(colors=INK2, labelsize=8, length=0)
ax.grid(axis="y", color=GRID, linewidth=0.6)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(BASELINE)
ax.set_ylabel("g/L", color=INK2, fontsize=8)
ax.set_xlabel("REG_DIS: km since the PCM's last counted regen (it never reset)", color=INK2, fontsize=8)

# thresholds, labelled by source
ax.axhline(10, color=CRITICAL, lw=0.9, ls=(0, (4, 3)), zorder=1)
ax.text(817, 10.4, "10 g/L: P2458 sets above this (Mazda manual)", fontsize=7.4, color=INK, va="bottom")
ax.axhline(5.5, color=INK2, lw=0.8, ls=(0, (1, 2)), zorder=1)
ax.text(817, 5.0, "5.5: Mazda, DPF warning off\n5.6: auto-regen starts (forum)", fontsize=7.4,
        color=INK2, va="top", linespacing=1.25)

# regen labels sit above the plot area so they never touch the lines
for x, lab in ((879.0, "Regen 1 · 14 Dec"), (957.3, "Regen 2 · 21 Dec")):
    ax.text(x, YMAX + 0.6, lab, fontsize=7.6, color=INK, ha="center", va="bottom", weight="bold",
            clip_on=False)
ax.annotate("", xy=(954, 0.7), xytext=(883, 0.7), arrowprops=dict(arrowstyle="<->", color=INK2, lw=0.7))
ax.text(918, 1.1, "75 km of driving", fontsize=7.4, color=INK2, ha="center", va="bottom")
ax.text(903, 8.6, "PM_ACC +8.8", fontsize=7.8, color=INK, ha="center", va="top", weight="bold")
ax.text(918, 16.0, "PM_GEN +1.7", fontsize=7.8, color=INK, ha="center", va="top", weight="bold")

# direct end labels, right of the plot


def end_label(value_y, s):
    frac = Y(ax_top + ax_h) + (ax_h / H) * (value_y / YMAX)
    fig.text(ax_l + ax_w + 0.012, frac, s, fontsize=8.5, color=INK, weight="bold", va="center")


end_label(9.47, "PM_GEN 9.47")
end_label(0.9, "PM_ACC 0.07")

# ---- 2: table -----------------------------------------------------------------------
section(5.40, 2, "The numbers (FORScan, PCM live data, warm idle)")
col_x0 = 0.37
col_w = (R - col_x0) / len(COLS)
text(L, 5.84, "PID", size=7.6, color=INK2, weight="bold")
for j, c in enumerate(COLS):
    text(col_x0 + col_w * (j + 0.5), 5.84, c, size=7.6, color=INK2, weight="bold", ha="center",
         linespacing=1.1)
ty, rh = 6.20, 0.285
tints = {"gen": TINT_GEN, "acc": TINT_ACC, "stuck": TINT_BAD}
for label, unit, vals, style in ROWS:
    if style in tints:
        band(ty - 0.03, rh - 0.02, tints[style])
    text(L, ty, label, size=8.6, weight="bold")
    text(L, ty + 0.135, unit, size=6.6, color=INK2)
    for j, v in enumerate(vals):
        bold = style in ("gen", "acc", "stuck") or (style == "code" and j == 4)
        text(col_x0 + col_w * (j + 0.5), ty + 0.03, v, size=8.8, ha="center",
             weight="bold" if bold else "normal", color=CRITICAL if style == "code" else INK)
    ty += rh
fig.add_artist(plt.Line2D([L, R], [Y(ty - 0.03), Y(ty - 0.03)], transform=fig.transFigure, color=BORDER,
                          lw=0.8))
text(L, ty + 0.02, "Red rows never changed. OIL_DIL was reset with the oil change on 14 Dec, so there is no "
                   "reading after regen 1.\nIn the 23:20 log DP_DPF read \"error\" in 5 short bursts (~0.6 s each); "
                   "no other PID did.", size=7.2, color=INK2, linespacing=1.4)

# ---- 3: what doesn't add up ------------------------------------------------------------
section(ty + 0.42, 3, "What doesn't add up")
bullets = [
    ("The PCM never counted either regen.",
     " DPF_REG_CNT stayed 105 and REG_DIS 957 km. Each 60-min regen\n"
     "took only 8–9 g/L off PM_GEN. Forum logs say a normal regen runs until PM_GEN is about 0."),
    ("P2458 means soot above 10 g/L, yet PM_GEN is 9.47 and PM_ACC 0.07.",
     " A full FORScan clear\n"
     "works (all 17 modules clear), then the PCM sets P2458 again within 5 min, engine off."),
    ("The filter refills about 5× faster than the model.",
     " In 75 km after regen 1, PM_ACC went 0.15 → 8.92\n"
     "(about 12 g/L per 100 km) while PM_GEN rose about 2.2 per 100 km (forum normal: 2–3)."),
]
by, line = ty + 0.82, 0.165
for head, rest in bullets:
    text(L, by, "•", size=10)
    t = text(L + 0.02, by, head, size=8.6, weight="bold")
    fig.canvas.draw()  # measure the bold lead so the normal text continues right after it
    x_after = t.get_window_extent().transformed(fig.transFigure.inverted()).x1
    first, *more = rest.split("\n")
    text(x_after, by, first, size=8.6)
    if more:
        text(L + 0.02, by + line, "\n".join(more), size=8.6, linespacing=1.4)
    by += line * (1 + len(more)) + 0.11

# ---- 4: questions ----------------------------------------------------------------------
qs = [
    "1. Will a 3rd static regen finish it (PM_GEN to about 0, counter to 106)? Or does it need Mazda's\n"
    "    DPF data reset (IDS/MDARS)? Has FORScan's \"Reset DPF learned values\" fixed this for anyone?",
    "2. What makes PM_ACC climb 5× faster than PM_GEN? Injector washers, worn exhaust cam,\n"
    "    turbo flap, EGR (used valves), or the DPF pressure sensor / its pipes?",
    "3. Near Ilford / East London? A Mazda diesel specialist with Mazda IDS you'd recommend?",
]
q_top = by + 0.10
q_lines = sum(q.count("\n") + 1 for q in qs)
q_h = 0.50 + q_lines * line + len(qs) * 0.07
band(q_top, q_h, TINT_GEN, x0=L, x1=R, edge="#bcd6f5", lw=1.0, r=0.010)
text(L + 0.018, q_top + 0.14, "Questions", size=10.5, weight="bold")
qy = q_top + 0.45
for q in qs:
    text(L + 0.018, qy, q, size=8.4, linespacing=1.4)
    qy += line * (q.count("\n") + 1) + 0.07

# ---- footer -----------------------------------------------------------------------------
text(L, q_top + q_h + 0.14,
     "Already done: both EGR valve plugs found unplugged and reconnected (10 Dec; used valves, now follow command) · "
     "injector\ncalibration 14 + 21 Dec · oil + filter, 5W-30 C3 (14 Dec) · P0101 (MAF) cleared 14 Dec, not back · "
     "no other PCM codes.",
     size=7.0, color=INK2, linespacing=1.4)
print(f"footer ends at about {q_top + q_h + 0.14 + 0.3:.2f} in of {H} in")

fig.savefig(OUT, dpi=200, facecolor=SURFACE)
print("wrote", OUT)

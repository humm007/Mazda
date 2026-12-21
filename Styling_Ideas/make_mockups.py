"""Colour-placement mockups of the owner's Mazda3 (BN Fastback, red).

Recolours parts of ONE real front photo. It does not add body parts
(no arches, wing or bonnet vents), so it shows colour placement only.
Reads the photo from Raw_Data (never changes it), writes JPGs next to this script.
Run:  python3 -I make_mockups.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "Raw_Data/Car_Photos_2026-12-13/2025-09-22_Front_View_Red__8fb5d69e.JPG"

base = np.asarray(Image.open(SRC).convert("RGB")).astype(np.float32) / 255.0
H, W, _ = base.shape

# ---------- helpers ----------
def poly_mask(points, feather=2.0):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(points, fill=255)
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0

def line_mask(points, width, feather=1.5):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).line(points, fill=255, width=width, joint="curve")
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0

def ellipse_mask(cx, cy, rx, ry, feather=1.5):
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0

r, g, b = base[..., 0], base[..., 1], base[..., 2]
vmax = base.max(axis=2)
vmin = base.min(axis=2)
sat = np.where(vmax > 0, (vmax - vmin) / np.maximum(vmax, 1e-6), 0)
# hue in degrees
d = np.maximum(vmax - vmin, 1e-6)
hue = np.where(vmax == r, ((g - b) / d) % 6,
      np.where(vmax == g, (b - r) / d + 2, (r - g) / d + 4)) * 60.0
lum = 0.299 * r + 0.587 * g + 0.114 * b

is_red_paint = (((hue >= 320) | (hue <= 22)) & (sat > 0.12) & (vmax > 0.10)).astype(np.float32)
is_chrome = (sat < 0.35) & (vmax > 0.28)

def gloss_black(L):
    # keeps reflections, crushes the body colour
    x = np.clip((L - 0.25) / 0.75, 0, 1) ** 1.5
    v = 0.03 + 0.85 * x
    return np.stack([v * 0.97, v * 0.98, v * 1.03], axis=-1)

def satin_black(L):
    x = np.clip((L - 0.15) / 0.85, 0, 1)
    v = 0.05 + 0.22 * x ** 1.2
    return np.stack([v, v, v * 1.04], axis=-1)

def gunmetal(L):
    v = 0.10 + 0.30 * np.clip(L, 0, 1) ** 1.6
    return np.stack([v * 0.96, v * 0.99, v * 1.05], axis=-1)

def wheel_black(L):
    # silver spokes are bright, so crush harder than body paint
    x = np.clip((L - 0.55) / 0.45, 0, 1) ** 2
    v = 0.04 + 0.45 * x
    return np.stack([v, v, v * 1.04], axis=-1)

def apply(img, mask, new):
    m = mask[..., None]
    return img * (1 - m) + new * m

# ---------- regions (pixel coordinates in the 1200x1600 photo) ----------
PLATE = poly_mask([(281, 1013), (554, 1020), (554, 1090), (281, 1078)], feather=0)
keep_plate = 1 - PLATE

MIRROR_R = poly_mask([(985, 738), (1000, 734), (1030, 744), (1043, 760), (1041, 792),
                      (1027, 808), (1000, 812), (986, 800)])
MIRROR_L = poly_mask([(196, 735), (212, 722), (246, 716), (258, 728), (252, 762),
                      (232, 776), (204, 776), (196, 760)])

# whole grille opening + its chrome "wing" surround (non-red pixels only are recoloured)
GRILLE_CHROME = poly_mask([(185, 948), (420, 950), (640, 958), (700, 961), (722, 968),
                           (718, 981), (690, 991), (656, 993), (646, 1010), (633, 1042),
                           (617, 1070), (597, 1090), (552, 1110), (500, 1122), (450, 1129),
                           (400, 1126), (350, 1116), (300, 1106), (258, 1094), (234, 1078),
                           (216, 1053), (201, 1024), (189, 995), (178, 968)], feather=1.5) * keep_plate
FOG_CHROME = line_mask([(74, 1076), (180, 1086)], 9) + line_mask([(670, 1103), (740, 1104)], 9)
BADGE = ellipse_mask(420, 978, 40, 33)

WHEEL_F = poly_mask([(928, 995), (948, 993), (958, 1030), (962, 1130), (958, 1220),
                     (948, 1258), (930, 1258), (918, 1210), (914, 1120), (917, 1040)])
WHEEL_R = poly_mask([(1108, 1035), (1125, 1035), (1132, 1100), (1130, 1170),
                     (1115, 1175), (1106, 1100)])

ROOF = poly_mask([(352, 600), (395, 582), (450, 568), (560, 561), (720, 568), (870, 568),
                  (905, 575), (912, 596), (900, 606), (700, 603), (550, 601), (450, 597),
                  (400, 603), (365, 606)])
# pillar edges taken from sampled red pixels (e.g. left pillar y=650 -> x 324-329)
PILLAR_L = poly_mask([(394, 596), (340, 625), (321, 650), (298, 675), (276, 700), (254, 730),
                      (231, 762), (241, 762), (265, 730), (293, 700), (313, 675), (332, 650),
                      (354, 625), (418, 600)], feather=1.2)
PILLAR_R = poly_mask([(905, 590), (985, 592), (982, 612), (952, 640), (952, 700), (953, 790),
                      (925, 800), (912, 790), (908, 700), (906, 600)])

# bonnet runs down to the top of the grille and the tops of both headlights
BONNET = poly_mask([(228, 788), (905, 786), (898, 830), (888, 872), (880, 888), (800, 910),
                    (720, 935), (660, 955), (420, 948), (195, 942), (185, 900), (160, 865),
                    (175, 830), (200, 795)], feather=2.0)

CAR_BODY = poly_mask([(30, 1000), (32, 880), (70, 850), (190, 790), (250, 720), (300, 650),
                      (360, 595), (450, 563), (560, 555), (720, 568), (870, 568), (935, 578),
                      (960, 598), (1100, 610), (1100, 800), (1135, 800), (1135, 1200),
                      (960, 1215), (880, 1200), (40, 1200)], feather=2.0)
# bright parts inside the body outline that are NOT paint (kept as they are in option D)
NOT_PAINT = np.clip(
    poly_mask([(400, 612), (560, 603), (700, 606), (905, 610), (918, 700), (925, 790),
               (230, 790), (262, 770), (300, 690), (345, 630)], feather=1)            # windscreen
    + poly_mask([(952, 600), (1100, 610), (1100, 800), (954, 800)], feather=1)       # side window
    + poly_mask([(55, 870), (160, 868), (200, 940), (190, 965), (120, 965), (60, 940)], feather=1)  # L headlight
    + poly_mask([(650, 955), (700, 930), (800, 900), (890, 885), (895, 930), (860, 975),
                 (760, 990), (690, 990)], feather=1)                                  # R headlight
    + poly_mask([(92, 1072), (190, 1072), (190, 1100), (92, 1100)], feather=1)        # L indicator
    + poly_mask([(660, 1090), (765, 1090), (765, 1122), (660, 1122)], feather=1)     # R indicator
    + PLATE + WHEEL_F + WHEEL_R, 0, 1)

# ---------- building blocks ----------
def black_accents(img, wheels="gloss"):
    img = apply(img, np.clip(MIRROR_R + MIRROR_L, 0, 1), gloss_black(lum))
    img = apply(img, GRILLE_CHROME * (1 - is_red_paint), wheel_black(lum))   # chrome needs the harder crush
    img = apply(img, np.clip(FOG_CHROME, 0, 1) * is_chrome, wheel_black(lum))
    img = apply(img, BADGE * (vmax > 0.30), gloss_black(lum * 0.8))
    wheel_px = np.clip(WHEEL_F + WHEEL_R, 0, 1) * is_chrome
    img = apply(img, wheel_px, wheel_black(lum) if wheels == "gloss" else gunmetal(lum))
    return front_lip(img)

def front_lip(img):
    pil = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    dr = ImageDraw.Draw(pil)
    top = [(80, 1160), (150, 1172), (300, 1180), (500, 1184), (700, 1183), (820, 1178), (872, 1170)]
    bottom = [(882, 1181), (820, 1194), (700, 1199), (500, 1201), (300, 1197), (150, 1189), (70, 1173)]
    dr.polygon(top + bottom, fill=(14, 14, 17))
    dr.line(bottom[::-1], fill=(85, 87, 92), width=2)          # lit front edge of the lip
    dr.line([(p[0], p[1] + 3) for p in top], fill=(32, 32, 36), width=2)
    return np.asarray(pil).astype(np.float32) / 255.0

def black_roof(img):
    # the roof outline holds only paint, so recolour all of it (sky reflections included);
    # the thin pillar outlines can touch glass, so only their red/bright pixels
    pill = np.clip(PILLAR_L + PILLAR_R, 0, 1) * np.maximum(is_red_paint, (sat < 0.25) & (vmax > 0.6))
    return apply(img, np.clip(ROOF + pill, 0, 1), gloss_black(lum))

def black_bonnet(img):
    return apply(img, BONNET, gloss_black(lum))

def all_satin_black(img):
    # everything inside the body outline except glass, lights, plate and wheels
    # (red paint that pokes into the light/indicator boxes is still recoloured)
    m = CAR_BODY * (1 - NOT_PAINT * (1 - is_red_paint))
    # far-left strip touches the brick wall: only recolour real red paint there
    edge = poly_mask([(0, 830), (88, 830), (88, 1010), (0, 1010)], feather=0)
    m = m * (1 - edge * (1 - is_red_paint))
    img = apply(img, m, satin_black(lum))
    img = apply(img, np.clip(MIRROR_R + MIRROR_L, 0, 1), satin_black(lum))
    return img

# ---------- options ----------
original = base.copy()
opt_a = black_accents(base)
opt_b = black_roof(opt_a)
opt_c = black_bonnet(opt_b)
opt_d = black_accents(all_satin_black(base))
opt_e = black_accents(base, wheels="gunmetal")

options = [
    ("Today (original photo)", original, "0_Original.jpg"),
    ("A  Red + black accents, gloss black wheels", opt_a, "A_Black_Accents.jpg"),
    ("B  A + gloss black roof (two-tone)", opt_b, "B_Two_Tone_Roof.jpg"),
    ("C  B + gloss black bonnet", opt_c, "C_Black_Roof_and_Bonnet.jpg"),
    ("D  All satin black (like your photos)", opt_d, "D_All_Satin_Black.jpg"),
    ("E  Same as A, gunmetal wheels", opt_e, "E_Gunmetal_Wheels.jpg"),
]

def to_pil(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

for _, arr, name in options:
    to_pil(arr).save(HERE / name, quality=92)

# ---------- contact sheet ----------
CROP = (0, 420, 1200, 1300)
TW = 640
TH = int((CROP[3] - CROP[1]) * TW / (CROP[2] - CROP[0]))
LAB = 46
cols, rows = 2, 3
sheet = Image.new("RGB", (cols * TW + 30, rows * (TH + LAB) + 70), (245, 245, 245))
d = ImageDraw.Draw(sheet)

def font(size):
    for f in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/System/Library/Fonts/Helvetica.ttc"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default()

d.text((12, 12), "Mazda3 Fastback - colour changes + simple front lip only (no arches, wing or vents)",
       fill=(20, 20, 20), font=font(24))
# first five tiles: whole-car options; sixth tile: wheel colour close-up (the wheel is too thin at full view)
for i, (title, arr, _) in enumerate(options[:5]):
    cx, cy = i % cols, i // cols
    x = 10 + cx * (TW + 10)
    y = 60 + cy * (TH + LAB)
    tile = to_pil(arr).crop(CROP).resize((TW, TH), Image.LANCZOS)
    sheet.paste(tile, (x, y + LAB - 6))
    d.text((x + 2, y + 8), title, fill=(15, 15, 15), font=font(22))

x, y = 10 + 1 * (TW + 10), 60 + 2 * (TH + LAB)
d.text((x + 2, y + 8), "Wheels close-up: silver (now) / gloss black / gunmetal", fill=(15, 15, 15), font=font(22))
WBOX = (885, 985, 990, 1270)                     # front wheel, edge-on in this photo
cw = (TW - 20) // 3
ch = min(TH, int((WBOX[3] - WBOX[1]) * cw / (WBOX[2] - WBOX[0])))
for k, (lab, arr) in enumerate([("silver", original), ("gloss black", opt_a), ("gunmetal", opt_e)]):
    crop = to_pil(arr).crop(WBOX).resize((cw, int((WBOX[3] - WBOX[1]) * cw / (WBOX[2] - WBOX[0]))), Image.LANCZOS)
    crop = crop.crop((0, 0, cw, ch))
    sheet.paste(crop, (x + k * (cw + 10), y + LAB - 6))
    d.text((x + k * (cw + 10) + 6, y + LAB), lab, fill=(255, 255, 255), font=font(20))
sheet.save(HERE / "Options_Contact_Sheet.jpg", quality=90)
print("wrote", [o[2] for o in options] + ["Options_Contact_Sheet.jpg"])

"""Type R-style red + black mockups of the owner's Mazda3 Fastback, from three real photos.

What it does
- Recolours real parts black (wheels, mirrors, grille chrome, badges, window chrome, roof,
  boot lip) with a luminance mapping, so the photo's own reflections stay.
- Draws three add-on parts that exist for this car (front splitter, side skirts, rear
  diffuser lip) as simple gloss-black shapes that follow the car's own edges, with an
  optional red pinstripe like the Civic Type R.
- It does NOT draw wide arches, a big wing or bonnet vents.

Input : Car_Photos/1_Exterior (never changed).  Output: Styling_Ideas/TypeR_Style/
Run   : python3 -I make_typer_mockups.py
All coordinates are in the half-size image (1512 x 2016).
"""
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
EXT = HERE.parent / "Car_Photos" / "1_Exterior"
OUT = HERE / "TypeR_Style"
OUT.mkdir(exist_ok=True)
W, H = 1512, 2016


# ---------------------------------------------------------------- helpers
def load(name):
    im = ImageOps.exif_transpose(Image.open(EXT / name)).convert("RGB").resize((W, H), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0


def poly(points, feather=1.2):
    m = Image.new("L", (W * 2, H * 2), 0)                       # 2x supersampled edge
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in points], fill=255)
    m = m.resize((W, H), Image.LANCZOS)
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0


def line(points, width, feather=1.0):
    m = Image.new("L", (W * 2, H * 2), 0)
    ImageDraw.Draw(m).line([(x * 2, y * 2) for x, y in points], fill=255, width=int(width * 2), joint="curve")
    m = m.resize((W, H), Image.LANCZOS)
    if feather:
        m = m.filter(ImageFilter.GaussianBlur(feather))
    return np.asarray(m).astype(np.float32) / 255.0


def ellipse(center, axes, angle, feather=1.2):
    m = np.zeros((H * 2, W * 2), np.uint8)
    cv2.ellipse(m, (int(center[0] * 2), int(center[1] * 2)), (int(axes[0] * 2), int(axes[1] * 2)),
                angle, 0, 360, 255, -1, cv2.LINE_AA)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
    return cv2.GaussianBlur(m, (0, 0), feather) if feather else m


def redness(img, close=0):
    """Smooth 0..1 'this is red paint' map (no hard threshold => no speckle)."""
    u8 = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    hsv = cv2.cvtColor(u8, cv2.COLOR_RGB2HSV).astype(np.float32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    dh = np.minimum(h, 180 - h)
    r = np.clip(1 - (dh - 8) / 8, 0, 1) * np.clip((s - 55) / 55, 0, 1) * np.clip((v - 15) / 30, 0, 1)
    if close:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (close, close))
        r = cv2.morphologyEx(r, cv2.MORPH_CLOSE, k)
    return cv2.GaussianBlur(r, (0, 0), 1.0)


def lum(img):
    return 0.299 * img[..., 0] + 0.587 * img[..., 1] + 0.114 * img[..., 2]


def grey(v, tint=(0.97, 0.99, 1.04)):
    return np.stack([v * tint[0], v * tint[1], v * tint[2]], axis=-1)


def paint_black(L):        # red paint -> gloss black, keeps the reflections
    return grey(0.022 + 0.62 * np.clip((L - 0.24) / 0.56, 0, 1) ** 1.8)


def roof_black(L):         # roof reflects bright sky, so crush harder
    return grey(0.02 + 0.42 * np.clip((L - 0.28) / 0.72, 0, 1) ** 2.0)


def chrome_black(L):       # chrome / silver -> gloss black
    return grey(0.025 + 0.40 * np.clip((L - 0.30) / 0.70, 0, 1) ** 2.2)


def wheel_black(L):        # silver alloy -> gloss black alloy
    return grey(0.028 + 0.48 * np.clip((L - 0.32) / 0.68, 0, 1) ** 2.0)


def blend(img, mask, new):
    m = np.clip(mask, 0, 1)[..., None]
    return img * (1 - m) + new * m


def add_lip(img, pts, thick, pin=True, overlap=2.5, shadow=10, up=False):
    """Draw a gloss-black add-on part along the car's own edge.
    pts   : [(x, y_edge)] along the bumper / sill edge, x increasing
    thick : thickness in px at each point (taper at the ends)
    up    : True draws the part above the edge (boot spoiler) instead of below."""
    xs = np.array([p[0] for p in pts], np.float32)
    x0, x1 = int(np.floor(xs.min())), int(np.ceil(xs.max()))
    X = np.arange(x0, x1 + 1, dtype=np.float32)
    edge = np.interp(X, xs, [p[1] for p in pts])
    t = np.interp(X, xs, thick)
    edge = cv2.GaussianBlur(edge.reshape(1, -1), (0, 0), 3).ravel()
    if up:
        top, bot = edge - t, edge + overlap
    else:
        top, bot = edge - overlap, edge + t
    y0, y1 = int(top.min()) - 2, int(bot.max()) + shadow + 2
    Y = np.arange(y0, y1 + 1, dtype=np.float32)[:, None]
    T, B = top[None, :], bot[None, :]
    alpha = np.clip(Y - T + 0.5, 0, 1) * np.clip(B - Y + 0.5, 0, 1)       # anti-aliased coverage
    f = np.clip((Y - T) / np.maximum(B - T, 1), 0, 1)                     # 0 = top, 1 = bottom
    v = 0.035 + 0.06 * (1 - f) + 0.30 * np.exp(-((f - 0.10) / 0.07) ** 2)  # gloss face + top highlight
    v = v * (1 - 0.35 * np.clip((f - 0.92) / 0.08, 0, 1))                 # darker underside edge
    col = grey(v)
    if pin:                                                               # Type R red pinstripe
        w = np.exp(-((f - 0.80) / 0.07) ** 2)
        red = np.stack([0.80 + 0 * f, 0.04 + 0 * f, 0.09 + 0 * f], -1)
        col = col * (1 - w[..., None]) + red * w[..., None]
    region = img[y0:y1 + 1, x0:x1 + 1]
    if shadow and not up:                                                 # soft contact shadow
        d = Y - B
        sh = np.where(d > 0, 0.45 * np.exp(-d / (shadow / 2.5)), 0) * np.clip(t[None, :] / 6, 0, 1)
        region = region * (1 - sh[..., None])
    region = region * (1 - alpha[..., None]) + col * alpha[..., None]
    out = img.copy()
    out[y0:y1 + 1, x0:x1 + 1] = region
    return out


# ---------------------------------------------------------------- the three views
def front_view():
    img = load("2026-04-11_1435_Sunny_Front_Three_Quarter.jpg")
    L, R, Rc = lum(img), redness(img), redness(img, close=11)
    plate = poly([(150, 1290), (382, 1350), (380, 1455), (150, 1378)], feather=0.8)
    grille = poly([(110, 1198), (200, 1224), (300, 1252), (400, 1278), (466, 1298), (492, 1294),
                   (550, 1281), (566, 1286), (588, 1311), (572, 1318), (525, 1324), (503, 1327),
                   (497, 1336), (485, 1351),
                   (477, 1373), (463, 1411), (439, 1450), (408, 1467), (353, 1473), (297, 1469),
                   (244, 1463), (188, 1444), (149, 1417), (121, 1377), (110, 1330), (106, 1260)])
    fog = poly([(520, 1486), (640, 1486), (768, 1499), (770, 1520), (640, 1510), (520, 1505)])
    mirror = poly([(1219, 966), (1274, 958), (1304, 977), (1312, 1007), (1298, 1031), (1260, 1039),
                   (1230, 1031), (1218, 1000)])
    wheels = np.clip(ellipse((1061, 1460), (72, 163), 6) + ellipse((1461, 1202), (22, 89), 7), 0, 1)
    roof = np.clip(poly([(790, 834), (1000, 815), (1205, 811), (1290, 825), (1404, 878), (1420, 900),
                         (1406, 914), (1296, 861), (1274, 857), (1196, 847), (1000, 847), (800, 851)])
                   + poly([(1189, 840), (1282, 826), (1292, 846), (1274, 857), (1246, 888), (1217, 945),
                           (1199, 988), (1184, 1036), (1160, 1040), (1131, 1016), (1153, 980), (1174, 907)], 2.5)
                   + line([(556, 984), (660, 905), (740, 860), (798, 835)], 9), 0, 1)

    def accents(x):
        x = blend(x, grille * (1 - R) * (1 - plate), chrome_black(L))
        x = blend(x, fog * (1 - R), chrome_black(L))
        x = blend(x, mirror * Rc, paint_black(L))
        return blend(x, wheels, wheel_black(L))

    def kit(x):
        x = add_lip(x, [(104, 1460), (160, 1492), (210, 1520), (260, 1545), (310, 1566), (360, 1584),
                        (410, 1600), (460, 1612), (560, 1624), (660, 1632), (760, 1640), (840, 1638),
                        (890, 1627), (920, 1611), (938, 1594)],
                    [3, 7, 9, 10, 11, 12, 13, 14, 16, 17, 18, 18, 16, 11, 4])
        return add_lip(x, [(1146, 1450), (1170, 1433), (1210, 1401), (1250, 1371), (1290, 1344),
                           (1330, 1316), (1370, 1289), (1410, 1264), (1424, 1256)],
                       [4, 12, 12, 11, 11, 10, 9, 8, 3])

    def black_roof(x):
        return blend(x, roof * Rc, roof_black(L))
    return img, accents, kit, black_roof


def rear_view():
    img = load("2026-07-28_1908_Rear_Three_Quarter_Rear_Bumper_Scratches.jpg")
    L, R = lum(img), redness(img)
    badges = np.clip(ellipse((367, 797), (25, 35), 0) + poly([(576, 966), (648, 966), (648, 994), (576, 994)]), 0, 1)
    chrome = line([(1124, 650), (1135, 668), (1150, 686), (1172, 700), (1200, 710), (1275, 717),
                   (1380, 714), (1462, 708)], 7)
    wheel = ellipse((1168, 1218), (87, 150), 15)
    roof = poly([(654, 514), (676, 499), (761, 481), (869, 470), (1011, 463), (1154, 459), (1226, 463),
                 (1333, 470), (1333, 490), (1200, 512), (1111, 527), (1011, 508), (869, 504), (726, 508)], 1.5)

    def accents(x):
        x = blend(x, badges * (1 - R), chrome_black(L))
        x = blend(x, chrome * (1 - R), chrome_black(L))
        x = blend(x, wheel, wheel_black(L))
        # gloss black boot lip spoiler on the boot lid's trailing edge
        return add_lip(x, [(258, 712), (330, 724), (430, 747), (530, 772), (630, 795), (700, 807), (738, 813)],
                       [3, 9, 11, 12, 13, 13, 4], pin=False, up=True, shadow=0)

    def kit(x):
        return add_lip(x, [(255, 1098), (300, 1138), (360, 1179), (420, 1213), (480, 1242), (540, 1268),
                           (600, 1290), (660, 1308), (720, 1320), (780, 1333), (840, 1348), (900, 1357),
                           (960, 1347), (1000, 1336), (1012, 1322)],
                       [4, 10, 13, 15, 17, 18, 19, 20, 21, 22, 22, 22, 18, 12, 4])

    def black_roof(x):
        return blend(x, roof, roof_black(L))
    return img, accents, kit, black_roof


def side_view():
    img = load("2026-10-15_2340_Night_Side_Profile.jpg")
    L, Rc = lum(img), redness(img, close=9)
    R = redness(img)
    chrome = line([(495, 1030), (530, 1050), (570, 1065), (620, 1068), (850, 1070), (1050, 1068), (1100, 1066)], 6) \
        + line([(1160, 1056), (1215, 1050)], 5)
    mirror = poly([(1086, 1018), (1120, 1012), (1150, 1020), (1156, 1040), (1140, 1058), (1100, 1060), (1086, 1045)])
    wheels = np.clip(ellipse((518, 1410), (108, 111), 0) + ellipse((1414, 1251), (68, 87), 0), 0, 1)
    top = [(440, 972), (496, 949), (551, 936), (607, 927), (662, 922), (718, 919), (773, 918), (829, 919),
           (884, 921), (940, 924), (996, 933), (1051, 944), (1107, 963), (1151, 983)]
    bottom = [(1151, 1015), (1107, 995), (1051, 966), (996, 956), (940, 944), (884, 941), (829, 940),
              (773, 939), (718, 938), (662, 941), (607, 946), (551, 955), (496, 968), (440, 995)]
    roof = poly(top + bottom, 1.5)

    def accents(x):
        x = blend(x, chrome * (1 - R), chrome_black(L))
        x = blend(x, mirror * Rc, paint_black(L))
        return blend(x, wheels, wheel_black(L))

    def kit(x):
        # sill bottom = where the dark-red sill turns to the black under-car shadow (sampled per column)
        return add_lip(x, [(712, 1420), (730, 1414), (800, 1396), (900, 1376), (1000, 1358), (1100, 1338),
                           (1200, 1319), (1280, 1310), (1298, 1305)],
                       [4, 15, 17, 17, 16, 16, 15, 14, 4])

    def black_roof(x):
        return blend(x, roof, roof_black(L))
    return img, accents, kit, black_roof


# ---------------------------------------------------------------- build the options
VIEWS = {"Front": front_view(), "Rear": rear_view(), "Side": side_view()}
OPTIONS = [
    ("0  Today", "0_Today", lambda v: v[0]),
    ("A  Black Pack: black wheels, mirrors, grille, badges, chrome, boot lip",
     "A_Black_Pack", lambda v: v[1](v[0])),
    ("B  Type R style: A + black splitter, side skirts, diffuser, red pinstripe",
     "B_TypeR_Style", lambda v: v[2](v[1](v[0]))),
    ("C  Type R style + gloss black roof", "C_TypeR_Black_Roof", lambda v: v[3](v[2](v[1](v[0])))),
]
CROPS = {"Front": (0, 760, 1512, 1720), "Rear": (180, 420, 1512, 1430), "Side": (60, 860, 1512, 1560)}


def to_pil(a):
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


results = {}
for title, key, fn in OPTIONS:
    for vname, v in VIEWS.items():
        im = to_pil(fn(v)).crop(CROPS[vname])
        results[(key, vname)] = im
        im.save(OUT / f"{key}__{vname}.jpg", quality=93)


def font(size, bold=True):
    for f in (["/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if bold else []) + \
             ["/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Helvetica.ttc"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


# one big sheet: rows = options, columns = Front / Rear / Side (all tiles same height)
TH = 520
tiles = {k: im.resize((int(im.width * TH / im.height), TH), Image.LANCZOS) for k, im in results.items()}
widths = [tiles[("0_Today", v)].width for v in VIEWS]
GAP, LAB, HEAD = 12, 44, 70
SW = sum(widths) + GAP * (len(widths) + 1)
SH = HEAD + len(OPTIONS) * (TH + LAB + GAP) + 50
sheet = Image.new("RGB", (SW, SH), (246, 246, 246))
d = ImageDraw.Draw(sheet)
d.text((GAP, 14), "Mazda3 Fastback - red + black, Civic Type R style", fill=(15, 15, 15), font=font(34))
for r, (title, key, _) in enumerate(OPTIONS):
    y = HEAD + r * (TH + LAB + GAP)
    d.text((GAP, y + 8), title, fill=(160, 0, 20) if r else (15, 15, 15), font=font(28))
    x = GAP
    for v in VIEWS:
        sheet.paste(tiles[(key, v)], (x, y + LAB))
        x += tiles[(key, v)].width + GAP
d.text((GAP, SH - 40), "Mockup from your own photos. Colours are recoloured; splitter, skirts, diffuser and boot lip are "
       "drawn approximately. No wide arches, wing or bonnet vents.", fill=(70, 70, 70), font=font(20, False))
sheet.save(OUT / "TypeR_Options_Sheet.jpg", quality=90)
print("wrote", len(results), "images + TypeR_Options_Sheet.jpg to", OUT)

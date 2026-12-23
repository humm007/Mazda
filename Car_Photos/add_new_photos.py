"""Add new HEIC photos to the Car_Photos library the same way organise_photos.py did:
HEIC -> JPG with macOS sips (quality 95, full size), named YYYY-MM-DD_HHMM_<desc>.jpg by the time taken (UK),
checked (same pixel size as the HEIC, opens, upright size after EXIF rotation), then APPENDED to MANIFEST.csv.
Never deletes or edits the HEIC sources and never rewrites existing manifest rows.
Edit SPEC, then run:  python3 -I Car_Photos/add_new_photos.py"""
import csv, hashlib, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageOps

LIB = Path(__file__).resolve().parent
LON = ZoneInfo("Europe/London")

SPEC = [  # (folder inside Car_Photos, HEIC name, description, note)
    ("Oil dipstick", "IMG_1907.HEIC", "Oil_Dipstick_1", "held tip-up; oil edge about 46% of the way from F (MAX) to X, measured in pixels"),
    ("Oil dipstick", "IMG_1908.HEIC", "Oil_Dipstick_2", "held tip-up; oil edge about 49% of the way from F (MAX) to X, measured in pixels"),
    ("Engine", "IMG_1909.HEIC", "Engine_Bay_Driver_Side", "engine cover off; brake fluid reservoir side"),
    ("Engine", "IMG_1910.HEIC", "Engine_Top_Straight_On", "cam cover, fuel rail, injector pipes; foil insulator over turbo/exhaust manifold behind"),
    ("Engine", "IMG_1911.HEIC", "Engine_Bay_Passenger_Side_Battery", "battery, intake hose, passenger end of engine"),
    ("Engine", "IMG_1912.HEIC", "Engine_Passenger_End_Closeup", "grey 2-pin plug with orange seals looks seated"),
    ("Engine", "IMG_1913.HEIC", "Engine_Bay_Wide_1", "whole engine bay from the front"),
    ("Engine", "IMG_1914.HEIC", "Engine_Bay_Wide_2", "whole engine bay from the front"),
    ("Engine", "IMG_1915.HEIC", "Engine_Passenger_End_Intake_Hose", "passenger end, intake hose, black actuator and its plug"),
    ("Engine", "IMG_1916.HEIC", "Turbo_Exhaust_Manifold_Heat_Shield", "foil insulator edge frayed; DPF/catalytic converter is below this, not visible"),
    ("Engine", "IMG_1917.HEIC", "Engine_Driver_Side_Brake_Reservoir", "driver-side rear: brake fluid reservoir, looms, dipstick handle"),
]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def taken(p):
    out = subprocess.run(["mdls", "-raw", "-name", "kMDItemContentCreationDate", str(p)],
                         capture_output=True, text=True).stdout.strip()
    return datetime.strptime(out, "%Y-%m-%d %H:%M:%S %z").astimezone(LON)


def px(p):
    w = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(p)],
                       capture_output=True, text=True, check=True).stdout.split()
    return w[-3], w[-1]


rows = []
for folder, name, desc, note in SPEC:
    src = LIB / folder / name
    t = taken(src)
    dest = LIB / folder / f"{t:%Y-%m-%d_%H%M}_{desc}.jpg"
    if dest.exists():
        sys.exit(f"refusing to overwrite {dest}")
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "95", str(src), "--out", str(dest)],
                   check=True, capture_output=True)
    assert px(src) == px(dest), (src, px(src), px(dest))
    up = ImageOps.exif_transpose(Image.open(dest)).size
    rows.append([str(dest.relative_to(LIB)), dest.stat().st_size, sha(dest), f"{up[0]}x{up[1]}",
                 f"{t:%Y-%m-%d %H:%M} UK", name, sha(src), "HEIC->JPG q95", note])

with open(LIB / "MANIFEST.csv", "a", newline="") as f:
    csv.writer(f).writerows(rows)
print(len(rows), "files added to MANIFEST.csv")
for r in rows:
    print(f"{r[0]:<70} {r[3]:>10}  <- {r[5]}  sha {r[6][:12]}")

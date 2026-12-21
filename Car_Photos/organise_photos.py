"""Build the Car_Photos library: HEIC -> JPG (quality 95, full size), JPG/MP4 copied byte-for-byte.
Never touches the sources. Writes Car_Photos/MANIFEST.csv. Run with python3 -I."""
import csv, hashlib, shutil, subprocess, sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from PIL import Image, ImageOps

DL = Path("/Users/jabedhossain/Downloads")
OLD = Path("/Users/jabedhossain/Desktop/Mazda_CK66JYB_Diagnostics_2026-12-07/Raw_Data/Car_Photos_2026-12-13")
ROOT = Path("/Users/jabedhossain/Desktop/Mazda_CK66JYB_Diagnostics_2026-12-07")
LIB = ROOT / "Car_Photos"
INSP = ROOT / "Styling_Ideas" / "Inspiration_Honda_Civic_Type_R"
LON = ZoneInfo("Europe/London")

E, D, G, I, L, V = "1_Exterior", "2_Front_Bumper_Closeups", "3_Garage_and_Tyre_Shop", "4_Interior", "5_Labels_VIN_Fuses", "6_Video"
SPEC = [  # (source, folder, description, note)
    (DL/"9B968F5A-59F4-473E-AA03-4EF86FB6A0DC.JPG", E, "Night_Front_Interior_Lit", ""),
    (DL/"IMG_7846.HEIC", E, "Petrol_Station_Night_Headlights_1", ""),
    (DL/"IMG_7847.HEIC", E, "Petrol_Station_Night_Headlights_2", "90bda4dd-...JPG is an export of this photo (not kept)"),
    (OLD/"2025-09-22_Front_View_Red__8fb5d69e.JPG", E, "Street_Front_Cat_On_Roof", "date is the file date, not the camera date"),
    (DL/"IMG_8216.HEIC", E, "Dusk_Rear_Three_Quarter", ""),
    (DL/"IMG_8217.HEIC", E, "Dusk_Front_Three_Quarter_1", ""),
    (DL/"IMG_8218.HEIC", E, "Dusk_Front_Three_Quarter_2", ""),
    (DL/"IMG_8219.HEIC", E, "Dusk_Front_Low", ""),
    (DL/"BC6A6CE7-AE73-48C7-A7FA-951095C7B4A9.JPG", E, "Night_Rear_Car_Park", "confirms 4-door saloon (boot)"),
    (DL/"IMG_8756.HEIC", E, "Front_Straight_Daylight", ""),
    (DL/"IMG_9820.HEIC", E, "Sunny_Front_Three_Quarter", "best all-round photo; used for mockups"),
    (DL/"IMG_9821.HEIC", E, "Sunny_Front_Straight", ""),
    (DL/"IMG_9822.HEIC", E, "Sunny_Side_Front", ""),
    (DL/"IMG_9840.HEIC", E, "Rear_From_Above_Blossom", ""),
    (DL/"IMG_0668.HEIC", E, "Rear_Three_Quarter_Rear_Bumper_Scratches", "scuffs/scratches on right rear bumper corner"),
    (DL/"IMG_0669.HEIC", E, "Front_Three_Quarter_Door_Open", ""),
    (DL/"D1ADD9F7-6A6E-41C9-814B-6EB3C626C8CD.JPG", E, "Rain_Driveway_Side", ""),
    (DL/"IMG_1460.HEIC", E, "Night_Side_Profile", ""),
    (DL/"IMG_1473.HEIC", E, "Rear_Three_Quarter_Rear_Bumper_Scratches", "same scratches, closer"),
    (DL/"IMG_1474.HEIC", E, "Rear_Three_Quarter_Street", ""),
    (DL/"IMG_1475.HEIC", E, "Rear_Street_Far", ""),
    (DL/"IMG_8384.HEIC", D, "Front_Bumper_Closeup_1", ""),
    (DL/"IMG_8385.HEIC", D, "Front_Bumper_Closeup_2", ""),
    (DL/"IMG_8386.HEIC", D, "Front_Bumper_Closeup_3", ""),
    (DL/"IMG_8387.HEIC", D, "Front_Bumper_Closeup_4", ""),
    (DL/"IMG_9460.HEIC", G, "On_Lift_Underside_Rear", ""),
    (DL/"49A98A49-812C-41EE-AF5F-F0FDF8475DC8.JPG", G, "Tyre_Shop_Jacked_Front", ""),
    (DL/"F4806BB9-12CA-4A6A-A3C5-41CE2078ADCC.JPG", G, "Tyre_Shop_Wheel_Off", ""),
    (DL/"DB736419-394F-4C57-8596-6A894A74EF11.JPG", G, "Workshop_Bonnet_Open", ""),
    (DL/"934C60ED-8D47-49E6-9727-0FFACC2E1318 2.JPG", I, "Dashboard_Odometer_133308", "byte-identical twin 934C60ED-...JPG also in Downloads"),
    (OLD/"2025-10-23_Door_Pillar_Labels_Tyres_Model_Smoke__IMG_8229.HEIC", L, "Door_Pillar_Labels_Tyres_Model_Smoke", "no paint code on these labels"),
    (OLD/"2025-10-23_VIN_Security_Label__IMG_8231.HEIC", L, "VIN_Security_Label", ""),
    (OLD/"2026-10-24_Tyre_Pressure_Label__IMG_1501.HEIC", L, "Tyre_Pressure_Label", "F 2.4 / R 2.3 bar normal load"),
    (OLD/"2026-12-13_Spare_15A_Fuses_Standard_Size_1__IMG_1800.HEIC", L, "Spare_15A_Fuses_Standard_Size_1", "standard size, NOT mini"),
    (OLD/"2026-12-13_Spare_15A_Fuses_Standard_Size_2__IMG_1801.HEIC", L, "Spare_15A_Fuses_Standard_Size_2", ""),
    (OLD/"2026-12-13_Spare_15A_Fuses_Standard_Size_3__IMG_1802.HEIC", L, "Spare_15A_Fuses_Standard_Size_3", ""),
    (DL/"99F07C73-6E70-4546-B64B-8EF070015948.MP4", V, "Rain_Driveway_Walkaround_9s", "video kept as MP4"),
]
INSP_SPEC = [(DL/f"IMG_{n}.HEIC", f"Honda_Civic_Type_R_Rear_{i}") for i, n in enumerate((7902, 7903, 7904), 1)]
ORIG_NAME = {  # original Downloads names for files taken from the earlier Raw_Data copy
    "2025-09-22_Front_View_Red__8fb5d69e.JPG": "8fb5d69e-8cf1-4f84-8334-121fa12a8a7e.JPG",
}

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def taken(p):
    out = subprocess.run(["mdls", "-raw", "-name", "kMDItemContentCreationDate", str(p)], capture_output=True, text=True).stdout.strip()
    return datetime.strptime(out, "%Y-%m-%d %H:%M:%S %z").astimezone(LON)

def orig_name(p):
    n = p.name
    if n in ORIG_NAME:
        return ORIG_NAME[n]
    return n.split("__")[-1] if "__" in n else n

def make(src, dest_dir, desc):
    dest_dir.mkdir(parents=True, exist_ok=True)
    t = taken(src)
    ext = ".MP4" if src.suffix.upper() == ".MP4" else ".jpg"
    dest = dest_dir / f"{t:%Y-%m-%d_%H%M}_{desc}{ext}"
    if dest.exists():
        sys.exit(f"refusing to overwrite {dest}")
    if src.suffix.upper() == ".HEIC":
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "95", str(src), "--out", str(dest)],
                       check=True, capture_output=True)
        how = "HEIC->JPG q95"
    else:
        shutil.copy2(src, dest)
        how = "copied byte-for-byte"
    # checks: opens, same pixel size as source, upright size after EXIF rotation
    if ext == ".jpg":
        sw = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(src)], capture_output=True, text=True).stdout.split()
        dw = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(dest)], capture_output=True, text=True).stdout.split()
        assert sw[-3] == dw[-3] and sw[-1] == dw[-1], (src, sw, dw)
        up = ImageOps.exif_transpose(Image.open(dest)).size
        size = f"{up[0]}x{up[1]}"
    else:
        size = "video"
    return dest, t, how, size

rows = []
for src, folder, desc, note in SPEC:
    dest, t, how, size = make(src, LIB / folder, desc)
    rows.append([str(dest.relative_to(LIB)), dest.stat().st_size, sha(dest), size, f"{t:%Y-%m-%d %H:%M} UK",
                 orig_name(src), sha(src), how, note])
for src, desc in INSP_SPEC:
    dest, t, how, size = make(src, INSP, desc)
    rows.append([str(dest.relative_to(LIB.parent)), dest.stat().st_size, sha(dest), size, f"{t:%Y-%m-%d %H:%M} UK",
                 src.name, sha(src), how, "someone else's car - styling reference only"])

with open(LIB / "MANIFEST.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["file", "bytes", "sha256", "upright_px", "taken", "original_name", "original_sha256", "how", "note"])
    w.writerows(rows)
print(len(rows), "files written")
for r in rows:
    print(f"{r[0]:<95} {r[3]:>10}  <- {r[5]}")

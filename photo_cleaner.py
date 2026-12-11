"""Photo metadata cleaner.

Install:  pip install Pillow
Run:      python photo_cleaner.py              (opens a file picker)
          python photo_cleaner.py a.jpg b.png  (cleans the listed files)

Originals are never changed. Clean copies are saved as name_clean.ext.
"""
import sys
from pathlib import Path

from PIL import ExifTags, Image, ImageOps

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp"}


def report(img):
    """Print the private details found in the photo."""
    exif = img.getexif()
    tags = dict(exif)
    tags.update(exif.get_ifd(ExifTags.IFD.Exif))
    wanted = {"Make", "Model", "DateTime", "DateTimeOriginal", "Software",
              "Artist", "BodySerialNumber", "CameraOwnerName"}
    for tag, value in tags.items():
        name = ExifTags.TAGS.get(tag)
        if name in wanted:
            print(f"  {name}: {value}")

    gps = exif.get_ifd(ExifTags.IFD.GPSInfo)
    if 2 in gps and 4 in gps:  # 2 = latitude, 4 = longitude
        def degrees(dms, ref):
            d, m, s = (float(x) for x in dms)
            value = d + m / 60 + s / 3600
            return -value if ref in ("S", "W") else value
        try:
            lat = degrees(gps[2], gps.get(1))
            lon = degrees(gps[4], gps.get(3))
            print(f"  WARNING, GPS location: {lat:.5f}, {lon:.5f}")
        except (ValueError, TypeError, ZeroDivisionError):
            print("  WARNING: GPS data present")
    elif gps:
        print("  WARNING: GPS data present")
    if not exif:
        print("  No EXIF data found (other hidden data is still removed)")


def clean(path):
    path = Path(path)
    if path.suffix.lower() not in SUPPORTED:
        print(f"Skipped {path.name}: unsupported type")
        return
    with Image.open(path) as img:
        if path.suffix.lower() in (".png", ".webp") and getattr(img, "is_animated", False):
            print(f"Skipped {path.name}: animated images are not supported")
            return
        print(f"\n{path.name}")
        report(img)
        icc = img.info.get("icc_profile")  # kept so colours stay correct
        upright = ImageOps.exif_transpose(img)  # apply rotation before removing it
        if upright.mode == "P":
            upright = upright.convert("RGBA")
        # Rebuild from raw pixels so no metadata is carried over
        fresh = Image.frombytes(upright.mode, upright.size, upright.tobytes())

    out = path.with_name(f"{path.stem}_clean{path.suffix}")
    number = 2
    while out.exists():
        out = path.with_name(f"{path.stem}_clean{number}{path.suffix}")
        number += 1
    options = {"icc_profile": icc} if icc else {}
    if path.suffix.lower() != ".png":
        options["quality"] = 95
    fresh.save(out, **options)
    print(f"  Saved clean copy: {out.name}")


def pick_files():
    from tkinter import Tk, filedialog
    root = Tk()
    root.withdraw()
    files = filedialog.askopenfilenames(
        title="Choose photos to clean",
        filetypes=[("Photos", "*.jpg *.jpeg *.png *.webp")])
    root.destroy()
    return files


if __name__ == "__main__":
    for name in sys.argv[1:] or pick_files():
        try:
            clean(name)
        except Exception as error:  # one bad file should not stop the rest
            print(f"Could not clean {name}: {error}")
    if len(sys.argv) == 1:
        input("\nDone. Press Enter to close.")

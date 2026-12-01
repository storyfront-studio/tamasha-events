# Enhance + compress Tamasha photos/videos into assets/. Run: python tools/prep.py
import glob, os, subprocess, shutil
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import numpy as np

SRC = Path("C:/Users/USER/dev/tamasha-src")
OUT = Path(__file__).resolve().parent.parent / "assets"
(OUT / "img").mkdir(parents=True, exist_ok=True)
(OUT / "vid").mkdir(parents=True, exist_ok=True)

def by_mtime(pat):
    return sorted(glob.glob(str(SRC / pat)), key=lambda p: (os.path.getmtime(p), p))

IG = by_mtime("ig/*.jpg")
WA = by_mtime("wa/*.jpeg")
TT = sorted(glob.glob(str(SRC / "tt/*slide-*.jpg")))

def enhance(im):
    im = ImageOps.exif_transpose(im).convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=0.4, preserve_tone=True)
    im = ImageEnhance.Color(im).enhance(1.08)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=3))
    return im

def crop_bars(im):
    # trim black/flat letterbox bars (some IG posts are padded)
    a = np.asarray(im.convert("L")).astype(int)
    rows = np.where(a.std(1) > 8)[0]; cols = np.where(a.std(0) > 8)[0]
    if len(rows) and len(cols):
        im = im.crop((cols[0], rows[0], cols[-1] + 1, rows[-1] + 1))
    return im

def save(im, name, widths, q=78):
    im = crop_bars(enhance(im))
    for w in widths:
        x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        x.save(OUT / "img" / f"{name}-{w}.webp", "WEBP", quality=q, method=6)
    return im.size

# id -> (source, crop box fraction or None)
PICK = {}
def ig(n): return IG[n - 1]
def wa(n): return WA[n - 1]

GAL = {  # name: (path, category)
    "w01": (ig(9), "weddings"), "w02": (ig(8), "weddings"), "w03": (ig(10), "weddings"), "w04": (ig(7), "weddings"),
    "w05": (ig(13), "weddings"), "w06": (ig(16), "weddings"), "w07": (ig(17), "weddings"), "w08": (ig(11), "weddings"),
    "w09": (wa(1), "weddings"), "w10": (wa(2), "weddings"), "w11": (wa(3), "weddings"), "w12": (wa(5), "weddings"),
    "w13": (wa(8), "weddings"), "w14": (wa(15), "weddings"), "w15": (wa(16), "weddings"), "w16": (wa(17), "weddings"),
    "w17": (wa(6), "weddings"), "w18": (wa(11), "weddings"),
    "r01": (TT[1], "ruracio"), "r02": (TT[2], "ruracio"), "r03": (TT[3], "ruracio"), "r04": (ig(4), "ruracio"),
    "r05": (ig(29), "ruracio"), "r06": (ig(31), "ruracio"), "r07": (ig(38), "ruracio"), "r08": (ig(30), "ruracio"),
    "r09": (wa(18), "ruracio"), "r10": (ig(39), "ruracio"),
    "b01": (ig(1), "birthdays"), "b02": (ig(32), "birthdays"), "b03": (ig(3), "birthdays"), "b04": (ig(5), "birthdays"),
    "b05": (ig(35), "birthdays"), "b06": (ig(2), "birthdays"), "b07": (ig(6), "birthdays"), "b08": (wa(10), "birthdays"),
    "b09": (ig(33), "birthdays"),
    "c01": (ig(22), "catering"), "c02": (ig(20), "catering"), "c03": (ig(23), "catering"), "c04": (wa(9), "catering"),
    "c05": (ig(21), "catering"), "c06": (ig(27), "catering"), "c07": (ig(24), "catering"), "c08": (ig(28), "catering"),
}

if __name__ == "__main__":
    import json
    meta = {}
    for k, (p, cat) in GAL.items():
        size = save(Image.open(p), k, [480, 960])
        meta[k] = {"cat": cat, "w": size[0], "h": size[1]}
    # hero (big) + og source
    save(Image.open(ig(9)), "hero", [900, 1600, 2200], q=80)
    save(Image.open(TT[1]), "tent-wide", [960, 1600], q=80)
    json.dump(meta, open(OUT / "img" / "meta.json", "w"), indent=0)

    # logo
    L = Image.open(SRC / "logo_main.png").crop((0, 0, 1440, 570))
    L.thumbnail((900, 900)); L.save(OUT / "img" / "logo.png", optimize=True)
    L2 = L.copy(); L2.thumbnail((420, 420)); L2.save(OUT / "img" / "logo-sm.png", optimize=True)
    # favicon from the drape/flower crest
    crest = Image.open(SRC / "logo_main.png").crop((420, 0, 1040, 300))
    fav = Image.new("RGBA", (620, 620), (251, 246, 238, 255)); fav.alpha_composite(crest, (0, 160))
    for s in (32, 180, 512):
        fav.resize((s, s), Image.LANCZOS).save(OUT / "img" / f"favicon-{s}.png")

    # videos: (out name, source, start, dur)
    VIDS = [
        ("pax150", SRC / "tt/snaptik_7543449890811055416_v3.mp4", 0, None),
        ("ruracio", SRC / "tt/snaptik_7649376706532347156_v3.mp4", 0, None),
        ("garden", SRC / "tt/snaptik_7712929626707840274_v3.mp4", 0, None),
        ("tent", SRC / "tt/snaptik_7712548746315205906_v3.mp4", 0, None),
    ]
    ig_v = sorted(glob.glob(str(SRC / "vid/*.mp4")))
    for v in ig_v:
        if "AQOzwp" in v: VIDS.append(("catering", Path(v), 0, None))
        if "AQMBbA" in v: VIDS.append(("wedding", Path(v), 0, None))
    for name, src, ss, dur in VIDS:
        out = OUT / "vid" / f"{name}.mp4"
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "scale='min(720,iw)':-2",
               "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-profile:v", "high", "-pix_fmt", "yuv420p",
               "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(out)]
        subprocess.run(cmd, check=True)
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)]))
        tmp = OUT / "vid" / f"{name}-poster.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d * 0.35), "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
        save(Image.open(tmp), f"poster-{name}", [540], q=76); tmp.unlink()
    print("done", len(GAL), "photos,", len(VIDS), "videos")

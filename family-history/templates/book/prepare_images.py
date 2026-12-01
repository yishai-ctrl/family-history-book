# Copies the book's images into images/, resized for print, and writes images/local.json (credits).
# Run from the book folder:   python -I prepare_images.py          (or: python -I prepare_images.py --demo)
#
# data/images.json lists every image the book may use:
#   "key": {"src": "../sources/deep/img/records/birth-1901.jpg",   path relative to the book folder, or absolute
#           "credit": "State Archive X, fonds 12/3, unit 7, scan 23. Private family use.",
#           "url": "https://... (optional source page)",
#           "max": 1800}                                             longest side in pixels (optional)
# The book refers to images only by key (fig("key", "caption")), so you can swap files without touching the text.
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "images")
SPEC = os.path.join(HERE, "data", "images.json")

def prepare():
    spec = json.load(open(SPEC, encoding="utf-8")) if os.path.exists(SPEC) else {}
    os.makedirs(IMG, exist_ok=True)
    out, missing = {}, []
    for key, s in spec.items():
        src = s["src"] if os.path.isabs(s["src"]) else os.path.normpath(os.path.join(HERE, s["src"]))
        if not os.path.exists(src):
            missing.append((key, src)); continue
        ext = os.path.splitext(src)[1].lower()
        name = key + (".png" if ext == ".png" else ".jpg")
        dst = os.path.join(IMG, name)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            im = Image.open(src)
            if im.mode not in ("RGB", "L"):
                im = im.convert("RGB")
            m = s.get("max", 1800)
            if max(im.size) > m:
                im.thumbnail((m, m), Image.LANCZOS)
            if name.endswith(".png"): im.save(dst, optimize=True)
            else: im.convert("RGB").save(dst, quality=86, optimize=True)
        out[key] = {"file": name, "credit": s.get("credit", ""), "url": s.get("url", "")}
    json.dump(out, open(os.path.join(IMG, "local.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(out)} images ready in images/")
    for k, p in missing: print(f"  missing: {k} -> {p}")

# ---------- demo images (invented, for the sample book only) ----------
def _font(size):
    for f in ["georgia.ttf", "Georgia.ttf", "DejaVuSerif.ttf", "LiberationSerif-Regular.ttf", "times.ttf"]:
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default()

def _paper(w, h, tone=(233, 222, 199)):
    im = Image.new("RGB", (w, h), tone)
    d = ImageDraw.Draw(im)
    for y in range(0, h, 7):
        d.line([(0, y), (w, y)], fill=tuple(max(0, c - 6) for c in tone))
    return im.filter(ImageFilter.GaussianBlur(1.2))

def _postcard(path, label):
    im = _paper(1600, 1000, (214, 196, 160)); d = ImageDraw.Draw(im)
    d.rectangle([0, 620, 1600, 1000], fill=(160, 140, 110))           # square
    for i, x in enumerate(range(80, 1500, 210)):                        # houses
        h = 260 + (i % 3) * 60
        d.rectangle([x, 620 - h, x + 170, 620], fill=(196, 176, 140), outline=(110, 90, 70), width=3)
        d.polygon([(x - 10, 620 - h), (x + 85, 560 - h), (x + 180, 620 - h)], fill=(140, 96, 70))
        for wy in range(620 - h + 40, 600, 70):
            d.rectangle([x + 30, wy, x + 60, wy + 40], fill=(90, 80, 70)); d.rectangle([x + 110, wy, x + 140, wy + 40], fill=(90, 80, 70))
    d.text((60, 900), label, font=_font(46), fill=(60, 45, 30))
    d.text((1180, 40), "DEMO IMAGE", font=_font(40), fill=(120, 30, 20))
    im.save(path, quality=88)

def _document(path, title, lines):
    im = _paper(1200, 760, (236, 226, 204)); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, 1170, 730], outline=(110, 90, 70), width=3)
    d.text((60, 50), title, font=_font(40), fill=(50, 40, 30))
    y = 140
    for k, v in lines:
        d.text((60, y), k, font=_font(26), fill=(110, 90, 70))
        d.text((420, y), v, font=_font(30), fill=(30, 40, 90))
        d.line([(60, y + 40), (1140, y + 40)], fill=(170, 150, 120), width=1)
        y += 70
    d.text((840, 680), "DEMO DOCUMENT", font=_font(28), fill=(120, 30, 20))
    im.save(path, quality=88)

def _ship(path):
    im = _paper(1600, 900, (200, 210, 214)); d = ImageDraw.Draw(im)
    d.rectangle([0, 600, 1600, 900], fill=(120, 140, 150))
    d.polygon([(200, 600), (1400, 600), (1300, 700), (300, 700)], fill=(60, 60, 64))
    d.rectangle([500, 470, 1100, 600], fill=(225, 225, 220)); d.rectangle([700, 380, 800, 470], fill=(170, 40, 30))
    d.text((60, 820), "An invented ship for the demo book", font=_font(40), fill=(30, 30, 30))
    im.save(path, quality=88)

def make_demo():
    """Writes a few invented images into ../sources/demo-images and a matching data/images.json."""
    folder = os.path.normpath(os.path.join(HERE, "..", "sources", "demo-images"))
    os.makedirs(folder, exist_ok=True)
    _postcard(os.path.join(folder, "town-square.jpg"), "Greetings from Oldtown, about 1905")
    _postcard(os.path.join(folder, "town-today.jpg"), "Oldtown market square today")
    _ship(os.path.join(folder, "ship.jpg"))
    _document(os.path.join(folder, "birth-entry.jpg"), "Register of births, Oldtown, 1880",
              [("No.", "17"), ("Name", "Anna Example"), ("Born", "4 March 1880"), ("Father", "Josef Example, weaver"),
               ("Mother", "Maria née Sample"), ("House", "Oldtown no. 22")])
    _document(os.path.join(folder, "passenger-list.jpg"), "Passenger list, SS Demonstration, 1907",
              [("Line", "12"), ("Name", "Example, Anna"), ("Age", "27"), ("Occupation", "seamstress"),
               ("Going to", "brother Karl, New City"), ("Paid by", "self")])
    spec = {
        "demo-square": {"src": "../sources/demo-images/town-square.jpg", "credit": "Invented demo image. Replace with a real public-domain postcard."},
        "demo-today": {"src": "../sources/demo-images/town-today.jpg", "credit": "Invented demo image. Replace with a current photo or street view."},
        "demo-ship": {"src": "../sources/demo-images/ship.jpg", "credit": "Invented demo image. Replace with a public-domain photo of the real ship."},
        "demo-birth": {"src": "../sources/demo-images/birth-entry.jpg", "credit": "Invented demo document."},
        "demo-passenger": {"src": "../sources/demo-images/passenger-list.jpg", "credit": "Invented demo document."},
    }
    os.makedirs(os.path.dirname(SPEC), exist_ok=True)
    json.dump(spec, open(SPEC, "w", encoding="utf-8"), indent=1)
    print("demo images written to", folder)

if __name__ == "__main__":
    if "--demo" in sys.argv:
        make_demo()
    prepare()

# Builds the family history book (HTML + PDF) from local files, and saves a numbered version.
#
#   python -I build_book.py            build, version, phone copy
#   python -I build_book.py --sheets   also render contact sheets of every page into proof/ (to look at the layout)
#
# How the book is put together
#   data/book.json       title, cover, version number, introduction, footer
#   data/*.json          people (tree and profiles), timeline, places, gallery, evidence, questions, requests, images
#   prepare_images.py    copies images listed in data/images.json into images/ with credits
#   lib.py, trees.py     helpers and the automatic family tree
#   book.css             the design (US Letter; change @page size for A4)
#   parts/pNN_*.py       the pages, loaded in file-name order; each has build() returning a list of HTML strings
# The contents page numbers are filled in automatically (the PDF is rendered until they settle).
# Requirements: Python 3.9+, PyMuPDF (pip install pymupdf), Pillow (pip install pillow), Chrome or Edge.
import os, sys, re, json, glob, subprocess, importlib, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "parts"))
import lib
import fitz  # PyMuPDF

BOOK = lib.BOOK
TITLE = BOOK.get("title", "Family History")
VERSION = BOOK.get("version", "v1")
VERSION_DATE = BOOK.get("version_date", datetime.date.today().strftime("%d %B %Y"))
VERSION_NOTE = BOOK.get("version_note", "")
SLUG = re.sub(r"[^\w\- ]", "", BOOK.get("file_name", TITLE)).strip() or "Family History Book"

HTML = os.path.join(HERE, "book.html")
PDF = os.path.join(HERE, f"{SLUG} - draft.pdf")
PAGES = os.path.join(HERE, "pages.json")
PHONE_LIMIT_MB = 30

def find_browser():
    cands = [os.environ.get("CHROME_PATH", ""),
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
             "/Applications/Chromium.app/Contents/MacOS/Chromium"]
    for c in cands:
        if c and os.path.exists(c): return c
    for name in ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]:
        p = shutil.which(name)
        if p: return p
    sys.exit("Chrome or Edge not found. Install Google Chrome, or set CHROME_PATH to the browser's full path.")

def toc_html():
    out = []
    for level, title, aid, label in lib.toc:
        n = lib.pg(aid)
        if level == 0:
            out.append(f'<div class="t0"><span>{label + " · " if label else ""}{title}</span><span>{n}</span></div>')
        elif level == 1:
            out.append(f'<div class="t1"><span class="lab">{label}</span><span class="ttl">{title}</span><span class="dots"></span><span class="num">{n}</span></div>')
        else:
            out.append(f'<div class="t2"><span class="ttl">{title}</span><span class="dots"></span><span class="num">{n}</span></div>')
    html = "".join(out)
    return re.sub(r'((?:<div class="t2">.*?</div>)+)', r'<div class="t2grp">\1</div>', html)

def build_html():
    lib.credits.clear(); lib._seen.clear(); lib.toc.clear(); lib._ch[0] = 0; lib.pages.clear()
    if os.path.exists(PAGES):
        lib.pages.update(json.load(open(PAGES, encoding="utf-8")))
    body = []
    for path in sorted(glob.glob(os.path.join(HERE, "parts", "p[0-9]*.py"))):
        name = os.path.splitext(os.path.basename(path))[0]
        mod = importlib.import_module(name); importlib.reload(mod)
        body.extend(mod.build())
    html = "".join(body).replace("@@TOC@@", toc_html())
    html = html.replace("@@VERSION@@", VERSION).replace("@@VERSION_DATE@@", VERSION_DATE)
    if BOOK.get("style", {}).get("no_em_dash") and "—" in html:
        print("note: the text contains em dashes, which this book's style avoids")
    footer = lib.esc(BOOK.get("footer", TITLE)).replace('"', "'")
    css = open(os.path.join(HERE, "book.css"), encoding="utf-8").read()
    css += ('\n@page { @bottom-left { content: "%s"; } }\n@page profile { @bottom-left { content: "%s"; } }\n' % (footer, footer))
    doc = f'''<!doctype html><html lang="{BOOK.get("lang", "en")}"><head><meta charset="utf-8"><title>{lib.esc(TITLE)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Frank+Ruhl+Libre:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{html}</body></html>'''
    open(HTML, "w", encoding="utf-8").write(doc)
    return len(lib.credits)

def render_pdf(browser):
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=20000",
                    f"--print-to-pdf={PDF}", "file:///" + HTML.replace("\\", "/")], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def read_pages():
    """Find the page on which each @@anchor@@ marker landed."""
    found = {}
    d = fitz.open(PDF)
    for i, page in enumerate(d):
        for aid in re.findall(r"@@([\w-]+)@@", page.get_text()):
            found.setdefault(aid, i + 1)
    n = len(d); d.close()
    return found, n

def scale_check():
    """If one element is wider than the page, Chrome silently shrinks the WHOLE book. The Contents heading must be 27pt."""
    d = fitz.open(PDF)
    for page in list(d)[:4]:
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                for sp in l["spans"]:
                    if sp["text"].strip() == "Contents":
                        if abs(sp["size"] - 27) > 0.3:
                            print(f"WARNING: the book is scaled ({sp['size']:.1f}pt instead of 27pt). Some element is wider than the page: "
                                  "a long unbreakable line, a wide table or an image. Fix it before releasing.")
                        d.close(); return
    d.close()

def phone_copy(src, dst):
    for dpi, q in [(130, 72), (110, 65), (95, 60), (80, 55)]:
        d = fitz.open(src); d.rewrite_images(dpi_threshold=dpi + 30, dpi_target=dpi, quality=q)
        d.save(dst, garbage=4, deflate=True); d.close()
        if os.path.getsize(dst) < PHONE_LIMIT_MB * 1048576: break
    return os.path.getsize(dst) / 1048576

def log_version(npages, full, phone):
    vlog = os.path.join(HERE, "versions", "VERSIONS.md")
    if not os.path.exists(vlog):
        open(vlog, "w", encoding="utf-8").write(f"# {TITLE}: version history\n\n| Version | Date | Pages | What changed | Files |\n|---|---|---|---|---|\n")
    text = open(vlog, encoding="utf-8").read()
    row = f"| {VERSION} | {VERSION_DATE} | {npages} | {VERSION_NOTE} | `{os.path.basename(full)}`, `{os.path.basename(phone)}` |\n"
    lines = [l for l in text.splitlines(keepends=True) if not l.startswith(f"| {VERSION} |")]
    open(vlog, "w", encoding="utf-8").write("".join(lines) + row)

def sheets(per=24):
    out = os.path.join(HERE, "proof"); os.makedirs(out, exist_ok=True)
    from PIL import Image
    d = fitz.open(PDF); imgs = []
    for page in d:
        pix = page.get_pixmap(dpi=36)
        imgs.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    w, h = imgs[0].size
    for k in range(0, len(imgs), per):
        chunk = imgs[k:k + per]; cols = 8; rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (w + 8), rows * (h + 8)), (128, 128, 128))
        for i, im in enumerate(chunk):
            sheet.paste(im, ((i % cols) * (w + 8), (i // cols) * (h + 8)))
        sheet.save(os.path.join(out, f"sheet-{k // per + 1:02d}.png"))
    print(f"contact sheets in {out} ({len(imgs)} pages): look at every page")

if __name__ == "__main__":
    browser = find_browser()
    npages = 0
    for attempt in range(4):
        n = build_html(); render_pdf(browser)
        found, npages = read_pages()
        old = json.load(open(PAGES, encoding="utf-8")) if os.path.exists(PAGES) else {}
        json.dump(found, open(PAGES, "w", encoding="utf-8"), indent=1)
        print(f"pass {attempt + 1}: {n} figures, {npages} pages, {len(found)} contents entries")
        if found == old: break
    missing = [a for _, _, a, _ in lib.toc if a not in found]
    if missing: print("contents entries without a page:", missing)
    scale_check()
    vdir = os.path.join(HERE, "versions"); os.makedirs(vdir, exist_ok=True)
    stem = f"{SLUG} {VERSION} - {VERSION_DATE} - {npages}pp"
    full = os.path.join(vdir, stem + ".pdf"); shutil.copyfile(PDF, full)
    phone = os.path.join(vdir, stem + " - phone.pdf"); mb = phone_copy(PDF, phone)
    log_version(npages, full, phone)
    print("version:", full); print(f"phone copy: {phone} ({mb:.1f} MB)")
    if "--sheets" in sys.argv: sheets()

#!/usr/bin/env python3
"""
Build the Telugu wall calendar (290 x 440 mm, 6 pages, 2 months per page).

Usage
    python build_calendar.py config_2027.py                 # all 6 pages + combined PDF
    python build_calendar.py config_2027.py --pages 1,3     # only some pages
    python build_calendar.py config_2027.py --dpi 600,900   # also make flat 600/900 dpi PDFs

Output goes to  output/<YEAR>/
    Calendar_<YEAR>_Page1_Jan_Feb.pdf ... Page6     (print-ready vector PDFs)
    Calendar_<YEAR>_All_6_Pages.pdf                 (combined)
    preview/*.jpg                                   (150 dpi previews)
    dpi600/ dpi900/                                 (optional flattened PDFs)
"""
import argparse, importlib, importlib.util, os, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "engine"))
sys.path.insert(0, str(HERE / "themes"))

import pikepdf
from pikepdf import Pdf, Page
from playwright.sync_api import sync_playwright
import calpage

MM = 72 / 25.4
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
TOP_W, TOP_H = 250, 119.832        # design size of top section (mm) -> placed at 260 x 124
BOT_W, BOT_H = 250, 85             # design size of bottom section (mm) -> placed at 260 x 90
BOT_SCALE = 250 / 298.7            # bottom html is laid out 298.7 mm wide


def load_config(path):
    spec = importlib.util.spec_from_file_location("calconfig", path)
    cfg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cfg)
    return cfg


def fit(src, dst, w0, h0, w1, h1):
    """Scale a one-page PDF (w0 x h0 mm) to exactly w1 x h1 mm, keeping it vector."""
    s = Pdf.open(src)
    out = Pdf.new()
    out.add_blank_page(page_size=(w1 * MM, h1 * MM))
    fx = out.copy_foreign(Page(s.pages[0]).as_form_xobject())
    pg = out.pages[0]
    pg.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fx0=fx))
    sx = w1 * MM / float(Page(s.pages[0]).mediabox[2])
    sy = h1 * MM / float(Page(s.pages[0]).mediabox[3])
    pg.Contents = out.make_stream(f"q {sx:.6f} 0 0 {sy:.6f} 0 0 cm /Fx0 Do Q".encode())
    out.save(dst)


def render_html(browser, html_text, pdf_path, w, h, scale=None, workdir=None):
    tmp = pathlib.Path(workdir) / (pathlib.Path(pdf_path).stem + ".html")
    tmp.write_text(html_text, encoding="utf-8")
    pg = browser.new_page()
    pg.goto(tmp.as_uri())
    pg.wait_for_timeout(1200)
    kw = dict(width=f"{w}mm", height=f"{h}mm", print_background=True)
    if scale:
        kw["scale"] = scale
    pg.pdf(path=str(pdf_path), **kw)
    pg.close()


def build_page(cfg, p, outdir, work):
    year = cfg.YEAR
    theme = importlib.import_module(p["theme"]) if p.get("theme") else None
    recolor = theme.recolor if theme else (lambda s: s)
    n = p["n"]
    m1, m2 = p["months"]

    top_raw, bot_raw = work / f"top{n}.pdf", work / f"bot{n}.pdf"
    top_fit, bot_fit = work / f"top{n}_260.pdf", work / f"bot{n}_260.pdf"
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        render_html(b, recolor((HERE / p["top"]).read_text(encoding="utf-8")), top_raw, TOP_W, TOP_H, workdir=work)
        render_html(b, recolor((HERE / cfg.BOTTOM).read_text(encoding="utf-8")), bot_raw, BOT_W, BOT_H, BOT_SCALE, workdir=work)
        b.close()
    fit(top_raw, top_fit, TOP_W, TOP_H, 260, 124)
    fit(bot_raw, bot_fit, BOT_W, BOT_H, 260, 90)

    calpage.YEAR = year
    calpage.DATA_DIR = str(HERE / cfg.DATA_DIR)
    calpage.THEME = theme.theme if theme else None
    calpage.BADGE = p.get("badge", "oval")
    out = outdir / f"Calendar_{year}_Page{n}_{MON[m1-1]}_{MON[m2-1]}.pdf"
    calpage.build(n, [(year, m1), (year, m2)], p["infos"], str(top_fit), str(bot_fit),
                  str(out), p.get("sam", ""), p.get("extra", []))
    print(f"  page {n} -> {out.name}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--pages", default="1,2,3,4,5,6")
    ap.add_argument("--dpi", default="", help="e.g. 600,900 for flattened print PDFs")
    a = ap.parse_args()

    cfg = load_config(a.config)
    want = [int(x) for x in a.pages.split(",") if x]
    outdir = HERE / "output" / str(cfg.YEAR)
    (outdir / "preview").mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix="telcal_"))
    os.chdir(HERE)  # relative paths in config are relative to the kit folder

    built = {}
    for p in cfg.PAGES:
        if p["n"] in want:
            built[p["n"]] = build_page(cfg, p, outdir, work)
            subprocess.run(["pdftoppm", "-r", "150", "-jpeg", "-singlefile", str(built[p["n"]]),
                            str(outdir / "preview" / built[p["n"]].stem)], check=True)

    # combined PDF (uses whatever page PDFs exist in the output folder)
    pages = sorted(outdir.glob(f"Calendar_{cfg.YEAR}_Page?_*.pdf"))
    if pages:
        allpdf = Pdf.new()
        for f in pages:
            allpdf.pages.extend(Pdf.open(f).pages)
        allpdf.save(outdir / f"Calendar_{cfg.YEAR}_All_6_Pages.pdf")
        print(f"  combined -> Calendar_{cfg.YEAR}_All_6_Pages.pdf")

    # optional flattened high-dpi versions
    for dpi in [int(x) for x in a.dpi.split(",") if x]:
        import img2pdf
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        d = outdir / f"dpi{dpi}"
        d.mkdir(exist_ok=True)
        for f in built.values():
            jpg = work / "flat.jpg"
            subprocess.run(["pdftoppm", "-r", str(dpi), "-jpeg", "-jpegopt", "quality=95", "-singlefile",
                            str(f), str(jpg.with_suffix(""))], check=True)
            (d / f"{f.stem}_{dpi}dpi.pdf").write_bytes(
                img2pdf.convert(str(jpg), layout_fun=img2pdf.get_fixed_dpi_layout_fun((dpi, dpi))))
            print(f"  {dpi} dpi -> {f.stem}_{dpi}dpi.pdf")
    print("done:", outdir)


if __name__ == "__main__":
    main()

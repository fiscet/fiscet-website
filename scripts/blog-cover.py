#!/usr/bin/env python3
"""Genera la copertina di un articolo del blog (1672x941 JPEG).

Uso:
  python3 scripts/blog-cover.py --title "Titolo" --kicker "Intelligenza artificiale" \
      --figure "21 parole" --caption "la lunghezza media delle richieste più efficaci" \
      --out public/images/blog/<slug>.jpeg

--figure e --caption sono facoltativi: senza, la copertina mostra solo il titolo.
Richiede Playwright per Python (già installato nell'ambiente cloud).
"""
import argparse
import html
from playwright.sync_api import sync_playwright

W, H = 1672, 941

TEMPLATE = """<!doctype html><html lang="it"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}px;height:{h}px}}
body{{font-family:'Inter','Inter Display','DejaVu Sans',sans-serif;color:#fff;
 background:radial-gradient(120% 140% at 100% 0%,#3b2f8f 0%,#1d1650 45%,#0f0b2e 100%);
 position:relative;overflow:hidden}}
.grid{{position:absolute;inset:0;opacity:.07;
 background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);
 background-size:56px 56px}}
.wrap{{position:absolute;inset:0;padding:88px 104px;display:flex;flex-direction:column}}
.kicker{{display:inline-flex;align-self:flex-start;align-items:center;gap:14px;font-size:28px;
 font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#c9c3ff}}
.kicker:before{{content:"";width:44px;height:6px;border-radius:3px;background:#f5c542}}
h1{{margin-top:auto;margin-bottom:auto;font-size:{fs}px;line-height:1.08;font-weight:800;letter-spacing:-.02em;max-width:1400px}}
.fig{{display:flex;align-items:baseline;gap:28px}}
.num{{font-size:104px;font-weight:800;color:#f5c542;letter-spacing:-.02em;white-space:nowrap}}
.cap{{font-size:34px;line-height:1.25;color:#e4e1ff;max-width:900px}}
.brand{{position:absolute;right:104px;top:84px;font-size:28px;font-weight:600;color:#a9a2ef}}
</style></head><body><div class="grid"></div><div class="wrap">
<div class="kicker">{kicker}</div><h1>{title}</h1>{fig}</div>
<div class="brand">fiscet.it/blog</div></body></html>"""


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--title", required=True)
    p.add_argument("--kicker", default="Piccole imprese")
    p.add_argument("--figure", default="")
    p.add_argument("--caption", default="")
    p.add_argument("--out", required=True)
    a = p.parse_args()

    n = len(a.title)
    fs = 96 if n <= 40 else 84 if n <= 52 else 74
    fig = ""
    if a.figure:
        fig = '<div class="fig"><div class="num">{}</div><div class="cap">{}</div></div>'.format(
            html.escape(a.figure), html.escape(a.caption))
    page = TEMPLATE.format(w=W, h=H, fs=fs, kicker=html.escape(a.kicker),
                           title=html.escape(a.title), fig=fig)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.set_content(page)
        pg.wait_for_timeout(200)
        pg.screenshot(path=a.out, type="jpeg", quality=88)
        b.close()
    print(a.out)


if __name__ == "__main__":
    main()

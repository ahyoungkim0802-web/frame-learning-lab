#!/usr/bin/env python3
"""Frame Learning Lab 사이트 빌드 보조 — QR 주입, OG 이미지, 파비콘, 명함 이미지 복사."""
import asyncio, pathlib, shutil
import segno
from PIL import Image
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent
SITE = ROOT.parent
CARD = SITE.parent / "downloads" / "frame_learning_lab"


def qr_path(n_border=2, ecc="q"):
    qr = segno.make("https://litt.ly/eplenglish", error=ecc)
    m = [row for row in qr.matrix_iter(border=n_border)]
    n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return n, d


def qr_svg(size=132, dark="#1A2237", light="#EEE8DC"):
    n, d = qr_path()
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}' viewBox='0 0 {n} {n}' "
            f"shape-rendering='crispEdges' role='img' aria-label='litt.ly/eplenglish QR 코드'>"
            f"<rect width='{n}' height='{n}' fill='{light}'/><path d='{d}' fill='{dark}'/></svg>")


def make_favicon():
    n, d = qr_path()  # not used; icon is the double-frame mark
    svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 24">
<rect width="34" height="24" fill="#EEE8DC"/>
<rect x="5.5" y="4.5" width="19" height="13" fill="none" stroke="#1A2237" stroke-width="1.4"/>
<rect x="11.5" y="8.5" width="19" height="13" fill="none" stroke="#1A2237" stroke-width="1.4" opacity="0.55"/>
</svg>"""
    (SITE / "favicon.svg").write_text(svg, encoding="utf-8")


OG_HTML = """<!doctype html><html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Inter:wght@400;500&family=Noto+Sans+KR:wght@300;400&display=swap">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#EEE8DC;color:#1A2237;
     font-family:"Noto Sans KR",sans-serif;font-weight:300;position:relative;overflow:hidden}
.frame{position:absolute;inset:34px;border:1px solid rgba(26,34,55,.22)}
.top{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:12px;
     font-family:Inter;font-weight:500;font-size:12px;letter-spacing:.34em;color:#1A2237}
.mark{display:block}
.word{position:absolute;left:66px;top:150px}
.word .w1{font-family:"Cormorant Garamond",Georgia,serif;font-style:italic;font-weight:300;
          font-size:150px;line-height:.82;letter-spacing:.002em}
.word .rule{width:110px;height:1px;background:rgba(26,34,55,.45);margin:26px 0 20px 6px}
.word .w2{font-family:Inter;font-weight:400;font-size:22px;letter-spacing:13px;margin-left:6px}
.line{position:absolute;left:72px;bottom:78px;font-size:25px;line-height:1.6;color:rgba(26,34,55,.86);
      letter-spacing:-.01em}
.url{position:absolute;right:72px;bottom:74px;font-family:Inter;font-size:12px;letter-spacing:.24em;
     color:rgba(26,34,55,.5)}
</style></head><body>
<div class="frame"></div>
<div class="top">
  <svg class="mark" width="26" height="19" viewBox="0 0 34 24" fill="none">
    <rect x="0.5" y="0.5" width="26" height="18" stroke="#1A2237"/>
    <rect x="7.5" y="5.5" width="26" height="18" stroke="#1A2237" opacity="0.45"/>
  </svg>
  FRAME LEARNING LAB
</div>
<div class="word">
  <div class="w1">Frame</div>
  <div class="rule"></div>
  <div class="w2">LEARNING LAB</div>
</div>
<div class="line">원장의 감이 아니라,<br>시스템으로 굴러가는 학원을 설계합니다.</div>
<div class="url">AHYOUNGKIM0802.GITHUB.IO/FRAME-LEARNING-LAB</div>
</body></html>"""


async def main():
    # 1) 카드 앞면 → 웹용 이미지
    (SITE / "assets").mkdir(exist_ok=True)
    src = CARD / "card_A_front_final.png"
    im = Image.open(src).convert("RGB")
    im = im.resize((1080, 600), Image.LANCZOS)
    im.save(SITE / "assets" / "card-front.png", optimize=True)
    print("card image", (SITE / "assets" / "card-front.png").stat().st_size)

    # 2) QR 주입
    idx = SITE / "index.html"
    html = idx.read_text(encoding="utf-8")
    if "<!--QR_SVG-->" in html:
        html = html.replace("<!--QR_SVG-->", qr_svg())
        idx.write_text(html, encoding="utf-8")
        print("qr injected")
    else:
        print("qr marker absent (already injected?)")

    # 3) 파비콘
    make_favicon()

    # 4) OG 이미지
    (ROOT / "_og.html").write_text(OG_HTML, encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        pg = await ctx.new_page()
        await pg.goto((ROOT / "_og.html").as_uri(), wait_until="load")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(700)
        await pg.screenshot(path=str(SITE / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
        await b.close()
    print("og", (SITE / "og.png").stat().st_size)


asyncio.run(main())

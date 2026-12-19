#!/usr/bin/env python3
"""
Render all SVGs in scripts/svg_art/out/ into 512x512 WebP drawables using
Playwright Chromium (crisp anti-aliased vector rendering matching the Android UI).
"""
import io
import os
import sys
from PIL import Image
from playwright.sync_api import sync_playwright

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SVG_OUT_DIR = os.path.join(SCRIPT_DIR, "svg_art", "out")
NODPI_DIR = "/home/antigravity/SarPeKya/app/src/main/res/drawable-nodpi"


def main() -> None:
    os.makedirs(NODPI_DIR, exist_ok=True)
    svgs = sorted(f for f in os.listdir(SVG_OUT_DIR) if f.endswith(".svg"))
    if not svgs:
        print("No SVG files found in", SVG_OUT_DIR)
        sys.exit(1)

    only_names = set(sys.argv[1:])
    if only_names:
        svgs = [f for f in svgs if f[:-4] in only_names]

    print(f"Rendering {len(svgs)} SVGs with Playwright Chromium -> {NODPI_DIR} ...")
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 512, "height": 512}, device_scale_factor=1)
        for idx, fn in enumerate(svgs, start=1):
            name = fn[:-4]
            svg_path = os.path.join(SVG_OUT_DIR, fn)
            svg_text = open(svg_path, "r", encoding="utf-8").read()
            html = (
                "<!doctype html><html><head><style>"
                "html,body{margin:0;padding:0;width:512px;height:512px;overflow:hidden;background:#FFF9ED;}"
                "svg{display:block;width:512px;height:512px;}"
                "</style></head><body>"
                + svg_text
                + "</body></html>"
            )
            page.set_content(html, wait_until="load")
            png_bytes = page.screenshot(type="png", omit_background=False)
            im = Image.open(io.BytesIO(png_bytes)).convert("RGB")
            if im.size != (512, 512):
                im = im.resize((512, 512), Image.Resampling.LANCZOS)
            out_path = os.path.join(NODPI_DIR, f"{name}.webp")
            im.save(out_path, "WEBP", quality=86, method=4)
            kb = os.path.getsize(out_path) / 1024.0
            print(f"  [{idx:02d}/{len(svgs)}] {name}.webp ({kb:.1f} KB)")
        browser.close()
    print("Done rendering SVGs!")


if __name__ == "__main__":
    main()

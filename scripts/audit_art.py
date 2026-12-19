#!/usr/bin/env python3
"""Audit all generated Android artwork assets and build a visual QA contact sheet."""
import os
import re
import sys
from PIL import Image, ImageDraw

PROJECT_ROOT = "/home/antigravity/SarPeKya"
NODPI_DIR = os.path.join(PROJECT_ROOT, "app", "src", "main", "res", "drawable-nodpi")
ARTIFACT_SCRATCH = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/3cd25e56-b7e7-48e3-8df3-a3ed5fa088f1/scratch"


def collect_referenced_drawables() -> set[str]:
    refs = set()
    src_root = os.path.join(PROJECT_ROOT, "app", "src", "main")
    for root, _, files in os.walk(src_root):
        for fn in files:
            if fn.endswith((".kt", ".xml")):
                txt = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
                refs.update(re.findall(r"R\.drawable\.([a-z0-9_]+)", txt))
                refs.update(re.findall(r"@drawable/([a-z0-9_]+)", txt))
    return refs


def main() -> None:
    refs = collect_referenced_drawables()
    missing = []
    bad = []
    files = sorted(f for f in os.listdir(NODPI_DIR) if f.endswith(".webp"))
    present = {f[:-5] for f in files}

    for r in sorted(refs):
        if r not in present:
            missing.append(r)

    total_bytes = 0
    for f in files:
        path = os.path.join(NODPI_DIR, f)
        total_bytes += os.path.getsize(path)
        try:
            im = Image.open(path)
            w, h = im.size
            name = f[:-5]
            if name.startswith("cover_") and (w, h) != (600, 800):
                bad.append(f"{f}: expected 600x800, got {w}x{h}")
            elif not name.startswith("cover_") and (w, h) != (512, 512):
                bad.append(f"{f}: expected 512x512, got {w}x{h}")
        except Exception as e:
            bad.append(f"{f}: invalid image ({e})")

    print(f"WebP files in drawable-nodpi: {len(files)} ({total_bytes / (1024*1024):.2f} MB)")
    print(f"Unique R.drawable/@drawable refs: {len(refs)}")
    print(f"Missing referenced drawables: {len(missing)}")
    if missing:
        print("  MISSING:", missing)
    print(f"Bad images/dimensions: {len(bad)}")
    if bad:
        print("  BAD:", bad)

    # Check legacy mipmaps
    mipmap_count = 0
    for d in ["mipmap-mdpi", "mipmap-hdpi", "mipmap-xhdpi", "mipmap-xxhdpi", "mipmap-xxxhdpi"]:
        p = os.path.join(PROJECT_ROOT, "app", "src", "main", "res", d)
        if os.path.isdir(p):
            for fn in os.listdir(p):
                if fn.endswith(".png"):
                    mipmap_count += 1
    print(f"Legacy mipmap PNGs: {mipmap_count}")

    # Build QA contact sheets (covers+mascots+branding + sample cards)
    os.makedirs(ARTIFACT_SCRATCH, exist_ok=True)
    sheet_items = (
        sorted(n for n in present if n.startswith("cover_"))
        + sorted(n for n in present if n.startswith("mascot_"))
        + [n for n in ["splash_emblem", "ic_launcher_foreground_art"] if n in present]
    )
    cols = 5
    cell_w, cell_h = 220, 260
    rows = (len(sheet_items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (27, 20, 69))
    draw = ImageDraw.Draw(sheet)
    for i, name in enumerate(sheet_items):
        r, c = divmod(i, cols)
        x0, y0 = c * cell_w, r * cell_h
        im = Image.open(os.path.join(NODPI_DIR, f"{name}.webp")).convert("RGBA")
        im.thumbnail((cell_w - 16, cell_h - 36), Image.Resampling.LANCZOS)
        tile = Image.new("RGBA", (cell_w - 16, cell_h - 36), (27, 20, 69, 255))
        tx = (tile.width - im.width) // 2
        ty = (tile.height - im.height) // 2
        tile.paste(im, (tx, ty), im)
        sheet.paste(tile.convert("RGB"), (x0 + 8, y0 + 8))
        draw.text((x0 + 10, y0 + cell_h - 22), name, fill=(255, 220, 120))
    out1 = os.path.join(ARTIFACT_SCRATCH, "qa_sheet_covers_mascots.jpg")
    sheet.save(out1, "JPEG", quality=88)
    print(f"Saved {out1}")

    # Sample cards contact sheet (6 per toddler deck + sample themed cards)
    card_samples = (
        sorted(n for n in present if n.startswith("card_sounds_"))[::4][:7]
        + sorted(n for n in present if n.startswith("card_actions_"))[::5][:7]
        + sorted(n for n in present if n.startswith("card_home_"))[::5][:7]
        + sorted(n for n in present if n.startswith(("card_food_", "card_india_", "card_games_", "card_toons_", "card_school_", "card_ghar_", "card_songs_", "card_jobs_", "card_family_")))[::3][:14]
    )
    cols2 = 7
    cw, ch = 180, 206
    rows2 = (len(card_samples) + cols2 - 1) // cols2
    sheet2 = Image.new("RGB", (cols2 * cw, rows2 * ch), (255, 249, 237))
    draw2 = ImageDraw.Draw(sheet2)
    for i, name in enumerate(card_samples):
        r, c = divmod(i, cols2)
        x0, y0 = c * cw, r * ch
        im = Image.open(os.path.join(NODPI_DIR, f"{name}.webp")).convert("RGB")
        im.thumbnail((cw - 12, ch - 30), Image.Resampling.LANCZOS)
        sheet2.paste(im, (x0 + (cw - im.width) // 2, y0 + 6))
        draw2.text((x0 + 6, y0 + ch - 20), name[:22], fill=(30, 24, 62))
    out2 = os.path.join(ARTIFACT_SCRATCH, "qa_sheet_cards.jpg")
    sheet2.save(out2, "JPEG", quality=88)
    print(f"Saved {out2}")

    # Dedicated contact sheet for ALL 74 SVG-rendered cards
    svg_out_dir = os.path.join(PROJECT_ROOT, "scripts", "svg_art", "out")
    if os.path.isdir(svg_out_dir):
        svg_names = sorted(f[:-4] for f in os.listdir(svg_out_dir) if f.endswith(".svg") and f[:-4] in present)
        if svg_names:
            cols3 = 8
            w3, h3 = 160, 184
            rows3 = (len(svg_names) + cols3 - 1) // cols3
            sheet3 = Image.new("RGB", (cols3 * w3, rows3 * h3), (255, 249, 237))
            draw3 = ImageDraw.Draw(sheet3)
            for i, name in enumerate(svg_names):
                r, c = divmod(i, cols3)
                x0, y0 = c * w3, r * h3
                im = Image.open(os.path.join(NODPI_DIR, f"{name}.webp")).convert("RGB")
                im.thumbnail((w3 - 10, h3 - 26), Image.Resampling.LANCZOS)
                sheet3.paste(im, (x0 + (w3 - im.width) // 2, y0 + 4))
                short = name.replace("card_", "")
                draw3.text((x0 + 4, y0 + h3 - 18), short[:20], fill=(30, 24, 62))
            out3 = os.path.join(ARTIFACT_SCRATCH, "qa_sheet_svg_cards.jpg")
            sheet3.save(out3, "JPEG", quality=88)
            print(f"Saved {out3} ({len(svg_names)} SVG cards)")

    if missing or bad:
        sys.exit(1)


if __name__ == "__main__":
    main()

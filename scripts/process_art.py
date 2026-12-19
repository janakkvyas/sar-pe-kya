#!/usr/bin/env python3
"""
Process generated artwork into optimized Android resources for Sar Pe Kya?.

Usage:
  python3 scripts/process_art.py --input <src> --name <resource_name> --mode <cover|card|mascot|icon|splash>
"""
import argparse
import math
import os
from PIL import Image, ImageDraw

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
RES_DIR = os.path.join(PROJECT_ROOT, "app", "src", "main", "res")
NODPI_DIR = os.path.join(RES_DIR, "drawable-nodpi")

INDIGO_BG = (27, 20, 69)  # #1B1445


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def center_crop_to_ratio(im: Image.Image, target_w: int, target_h: int) -> Image.Image:
    src_w, src_h = im.size
    target_ratio = target_w / target_h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(round(src_h * target_ratio))
        left = (src_w - new_w) // 2
        im = im.crop((left, 0, left + new_w, src_h))
    elif src_ratio < target_ratio:
        new_h = int(round(src_w / target_ratio))
        top = (src_h - new_h) // 2
        im = im.crop((0, top, src_w, top + new_h))
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)


def sample_corner_color(im: Image.Image) -> tuple[int, int, int]:
    rgb = im.convert("RGB")
    w, h = rgb.size
    pts = [
        (4, 4), (w - 5, 4), (4, h - 5), (w - 5, h - 5),
        (w // 2, 4), (4, h // 2), (w - 5, h // 2), (w // 2, h - 5)
    ]
    rs, gs, bs = zip(*[rgb.getpixel(p) for p in pts])
    return (
        int(sorted(rs)[len(rs) // 2]),
        int(sorted(gs)[len(gs) // 2]),
        int(sorted(bs)[len(bs) // 2]),
    )


def remove_outer_indigo_background(im: Image.Image, feather: bool = True) -> Image.Image:
    """
    Flood-fill from image borders matching the sampled deep-indigo background color,
    leaving dark interior outlines untouched.
    """
    rgba = im.convert("RGBA")
    w, h = rgba.size
    px = rgba.load()
    bg_r, bg_g, bg_b = sample_corner_color(rgba)

    def color_dist(r: int, g: int, b: int) -> float:
        return math.sqrt((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2)

    visited = bytearray(w * h)
    bg_mask = bytearray(w * h)
    stack: list[tuple[int, int]] = []

    def try_seed(x: int, y: int) -> None:
        idx = y * w + x
        if not visited[idx]:
            r, g, b, _ = px[x, y]
            if color_dist(r, g, b) < 38.0:
                visited[idx] = 1
                stack.append((x, y))

    for x in range(w):
        try_seed(x, 0)
        try_seed(x, h - 1)
    for y in range(h):
        try_seed(0, y)
        try_seed(w - 1, y)

    while stack:
        cx, cy = stack.pop()
        bg_mask[cy * w + cx] = 1
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny * w + nx
                if not visited[idx]:
                    r, g, b, _ = px[nx, ny]
                    # Keep indigo outlines intact (tighter threshold avoids eating dark strokes)
                    if color_dist(r, g, b) < 30.0:
                        visited[idx] = 1
                        stack.append((nx, ny))

    # Apply mask with 1-px edge feathering on border of removed background
    for y in range(h):
        for x in range(w):
            idx = y * w + x
            r, g, b, a = px[x, y]
            if bg_mask[idx]:
                px[x, y] = (r, g, b, 0)
            elif feather:
                # Check if adjacent to background
                near_bg = False
                for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if 0 <= nx < w and 0 <= ny < h and bg_mask[ny * w + nx]:
                        near_bg = True
                        break
                if near_bg:
                    d = color_dist(r, g, b)
                    if d < 46.0:
                        alpha = int(max(0, min(255, ((d - 22.0) / 24.0) * 255)))
                        px[x, y] = (r, g, b, alpha)
    return rgba


def make_soft_emblem(im: Image.Image) -> Image.Image:
    rgba = im.convert("RGBA")
    rgba = remove_outer_indigo_background(rgba, feather=True)
    return rgba


def make_launcher_icons(src_path: str) -> None:
    ensure_dir(NODPI_DIR)
    im = Image.open(src_path).convert("RGB")
    sq = center_crop_to_ratio(im, 512, 512)

    # Adaptive icon foreground (108dp canvas; safe zone is inner ~66dp => ~61%)
    fg = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    inner = sq.resize((356, 356), Image.Resampling.LANCZOS)
    inner_rgba = remove_outer_indigo_background(inner, feather=True)
    offset = (512 - 356) // 2
    fg.paste(inner_rgba, (offset, offset), inner_rgba)
    fg_path = os.path.join(NODPI_DIR, "ic_launcher_foreground_art.webp")
    fg.save(fg_path, "WEBP", quality=92, method=4)
    print(f"Saved {fg_path}")

    # Legacy launcher icons for Android 7 (API 24-25) and fallback
    densities = {
        "mipmap-mdpi": 48,
        "mipmap-hdpi": 72,
        "mipmap-xhdpi": 96,
        "mipmap-xxhdpi": 144,
        "mipmap-xxxhdpi": 192,
    }
    base_full = sq.resize((512, 512), Image.Resampling.LANCZOS)
    for folder, size in densities.items():
        out_dir = os.path.join(RES_DIR, folder)
        ensure_dir(out_dir)

        # Rounded-square launcher icon
        icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        mask = Image.new("L", (size, size), 0)
        draw = ImageDraw.Draw(mask)
        radius = int(round(size * 0.22))
        draw.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
        canvas = Image.new("RGBA", (size, size), (*INDIGO_BG, 255))
        scaled = base_full.resize((size, size), Image.Resampling.LANCZOS).convert("RGBA")
        canvas.paste(scaled, (0, 0), scaled)
        icon.paste(canvas, (0, 0), mask)
        icon.save(os.path.join(out_dir, "ic_launcher.png"), "PNG", optimize=True)

        # Round launcher icon
        ricon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        rmask = Image.new("L", (size, size), 0)
        rdraw = ImageDraw.Draw(rmask)
        rdraw.ellipse([0, 0, size - 1, size - 1], fill=255)
        ricon.paste(canvas, (0, 0), rmask)
        ricon.save(os.path.join(out_dir, "ic_launcher_round.png"), "PNG", optimize=True)
        print(f"Saved mipmap icons in {out_dir} ({size}x{size})")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Source image path")
    parser.add_argument("--name", required=True, help="Output drawable name (without extension)")
    parser.add_argument(
        "--mode",
        required=True,
        choices=["cover", "card", "mascot", "icon", "splash"],
    )
    args = parser.parse_args()

    ensure_dir(NODPI_DIR)
    if args.mode == "icon":
        make_launcher_icons(args.input)
        return

    im = Image.open(args.input)
    out_path = os.path.join(NODPI_DIR, f"{args.name}.webp")

    if args.mode == "cover":
        out = center_crop_to_ratio(im.convert("RGB"), 600, 800)
        out.save(out_path, "WEBP", quality=86, method=4)
    elif args.mode == "card":
        out = center_crop_to_ratio(im.convert("RGB"), 512, 512)
        out.save(out_path, "WEBP", quality=84, method=4)
    elif args.mode == "mascot":
        sq = center_crop_to_ratio(im.convert("RGB"), 512, 512)
        out = remove_outer_indigo_background(sq, feather=True)
        out.save(out_path, "WEBP", quality=92, method=4)
    elif args.mode == "splash":
        sq = center_crop_to_ratio(im.convert("RGB"), 512, 512)
        out = make_soft_emblem(sq)
        out.save(out_path, "WEBP", quality=92, method=4)

    size_kb = os.path.getsize(out_path) / 1024.0
    print(f"Processed {args.mode}: {out_path} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()

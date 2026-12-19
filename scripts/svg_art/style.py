"""
Shared Indian children's picture-book flat-vector SVG style system for Sar Pe Kya?.
Matches the approved visual identity:
- Solid warm cream ivory background (#FFF9ED)
- Thick rounded Deep Ink outlines (#1E183E)
- Plump rounded shapes with soft linear/radial gradients
- Bright festive palette: marigold, rani magenta, peacock blue, leaf green, sunset orange
- Strictly NO text, NO letters, NO numbers, NO watermarks
"""
import math
import os

OUT_DIR = "/home/antigravity/SarPeKya/scripts/svg_art/out"

INK = "#1E183E"
CREAM = "#FFF9ED"
GROUND = "#EFE3CC"

MARIGOLD = "#FFAE1A"
MARIGOLD_LT = "#FFD86B"
MARIGOLD_DK = "#DE8200"

MAGENTA = "#E82E7B"
MAGENTA_LT = "#FF7AB1"
MAGENTA_DK = "#B3195A"

PEACOCK = "#00A7C4"
PEACOCK_LT = "#5BDDF2"
PEACOCK_DK = "#007388"

GREEN = "#24B45E"
GREEN_LT = "#69DF95"
GREEN_DK = "#157C3E"

ORANGE = "#F26A1B"
ORANGE_LT = "#FF9F5A"
ORANGE_DK = "#B84305"

RED = "#E53946"
RED_LT = "#FF7A85"
RED_DK = "#A91D2A"

PURPLE = "#7851D9"
PURPLE_LT = "#A98CFA"

BROWN = "#A0643B"
BROWN_LT = "#C88A5E"
BROWN_DK = "#6D3E1F"

SKIN = "#D9925D"
SKIN_LT = "#ECB080"
SKIN_DK = "#B87240"

BLUSH = "#F28C8C"
HAIR = "#2C2040"
STEEL = "#CBD6E2"
STEEL_LT = "#EDF3F9"
STEEL_DK = "#8C9CB0"
SKY = "#82D4F5"
SKY_LT = "#C8EEFC"
GOLD = "#FFC933"

SHARED_DEFS = f"""
<defs>
  <linearGradient id="gMarigold" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{MARIGOLD_LT}"/>
    <stop offset="55%" stop-color="{MARIGOLD}"/>
    <stop offset="100%" stop-color="{MARIGOLD_DK}"/>
  </linearGradient>
  <linearGradient id="gMagenta" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{MAGENTA_LT}"/>
    <stop offset="50%" stop-color="{MAGENTA}"/>
    <stop offset="100%" stop-color="{MAGENTA_DK}"/>
  </linearGradient>
  <linearGradient id="gPeacock" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{PEACOCK_LT}"/>
    <stop offset="55%" stop-color="{PEACOCK}"/>
    <stop offset="100%" stop-color="{PEACOCK_DK}"/>
  </linearGradient>
  <linearGradient id="gGreen" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{GREEN_LT}"/>
    <stop offset="55%" stop-color="{GREEN}"/>
    <stop offset="100%" stop-color="{GREEN_DK}"/>
  </linearGradient>
  <linearGradient id="gOrange" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{ORANGE_LT}"/>
    <stop offset="55%" stop-color="{ORANGE}"/>
    <stop offset="100%" stop-color="{ORANGE_DK}"/>
  </linearGradient>
  <linearGradient id="gRed" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{RED_LT}"/>
    <stop offset="55%" stop-color="{RED}"/>
    <stop offset="100%" stop-color="{RED_DK}"/>
  </linearGradient>
  <linearGradient id="gPurple" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{PURPLE_LT}"/>
    <stop offset="100%" stop-color="{PURPLE}"/>
  </linearGradient>
  <linearGradient id="gBrown" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{BROWN_LT}"/>
    <stop offset="60%" stop-color="{BROWN}"/>
    <stop offset="100%" stop-color="{BROWN_DK}"/>
  </linearGradient>
  <linearGradient id="gSkin" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{SKIN_LT}"/>
    <stop offset="100%" stop-color="{SKIN}"/>
  </linearGradient>
  <linearGradient id="gSteel" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{STEEL_LT}"/>
    <stop offset="50%" stop-color="{STEEL}"/>
    <stop offset="100%" stop-color="{STEEL_DK}"/>
  </linearGradient>
  <linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="{SKY_LT}"/>
    <stop offset="100%" stop-color="{SKY}"/>
  </linearGradient>
  <linearGradient id="gCream" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF"/>
    <stop offset="100%" stop-color="#F7EAD2"/>
  </linearGradient>
  <linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#F2C88B"/>
    <stop offset="100%" stop-color="#C98A42"/>
  </linearGradient>
  <linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFF099"/>
    <stop offset="50%" stop-color="#FFC933"/>
    <stop offset="100%" stop-color="#DE8A00"/>
  </linearGradient>
  <radialGradient id="gGlow" cx="50%" cy="50%" r="50%">
    <stop offset="0%" stop-color="#FFE680" stop-opacity="0.85"/>
    <stop offset="65%" stop-color="#FFAE1A" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="#FFAE1A" stop-opacity="0"/>
  </radialGradient>
</defs>
"""


def wrap_svg(body: str, extra_defs: str = "", shadow_y: int = 418, shadow_rx: int = 148, shadow_ry: int = 18) -> str:
    shadow = (
        f'<ellipse cx="256" cy="{shadow_y}" rx="{shadow_rx}" ry="{shadow_ry}" fill="{GROUND}"/>'
        if shadow_rx > 0 else ""
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
        f'{SHARED_DEFS}{extra_defs}'
        f'<rect width="512" height="512" fill="{CREAM}"/>'
        f'{shadow}'
        f'<g stroke-linecap="round" stroke-linejoin="round">{body}</g>'
        f'</svg>'
    )


def save_svg(name: str, svg_content: str) -> str:
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, f"{name}.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    return path


def cute_eyes(lx: float, rx: float, y: float, r: float = 9.0, happy: bool = False) -> str:
    if happy:
        return (
            f'<path d="M{lx - r:.1f},{y + 2:.1f} Q{lx:.1f},{y - r * 1.1:.1f} {lx + r:.1f},{y + 2:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
            f'<path d="M{rx - r:.1f},{y + 2:.1f} Q{rx:.1f},{y - r * 1.1:.1f} {rx + r:.1f},{y + 2:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="6.5" stroke-linecap="round"/>'
        )
    return (
        f'<circle cx="{lx:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{INK}"/>'
        f'<circle cx="{lx - r * 0.3:.1f}" cy="{y - r * 0.32:.1f}" r="{r * 0.36:.1f}" fill="#FFFFFF"/>'
        f'<circle cx="{lx + r * 0.25:.1f}" cy="{y + r * 0.25:.1f}" r="{r * 0.16:.1f}" fill="#FFFFFF"/>'
        f'<circle cx="{rx:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{INK}"/>'
        f'<circle cx="{rx - r * 0.3:.1f}" cy="{y - r * 0.32:.1f}" r="{r * 0.36:.1f}" fill="#FFFFFF"/>'
        f'<circle cx="{rx + r * 0.25:.1f}" cy="{y + r * 0.25:.1f}" r="{r * 0.16:.1f}" fill="#FFFFFF"/>'
    )


def blush(lx: float, rx: float, y: float, rx_rad: float = 13, ry_rad: float = 8) -> str:
    return (
        f'<ellipse cx="{lx:.1f}" cy="{y:.1f}" rx="{rx_rad}" ry="{ry_rad}" fill="{BLUSH}" opacity="0.58"/>'
        f'<ellipse cx="{rx:.1f}" cy="{y:.1f}" rx="{rx_rad}" ry="{ry_rad}" fill="{BLUSH}" opacity="0.58"/>'
    )


def sparkle(cx: float, cy: float, s: float = 14, color: str = MARIGOLD) -> str:
    return (
        f'<path d="M{cx:.1f},{cy - s:.1f} Q{cx:.1f},{cy:.1f} {cx + s:.1f},{cy:.1f} '
        f'Q{cx:.1f},{cy:.1f} {cx:.1f},{cy + s:.1f} Q{cx:.1f},{cy:.1f} {cx - s:.1f},{cy:.1f} '
        f'Q{cx:.1f},{cy:.1f} {cx:.1f},{cy - s:.1f} Z" fill="{color}" stroke="{INK}" stroke-width="3.5"/>'
    )


def heart(cx: float, cy: float, s: float = 18, color: str = MAGENTA) -> str:
    return (
        f'<path d="M{cx:.1f},{cy + s * 0.72:.1f} '
        f'C{cx - s * 1.15:.1f},{cy + s * 0.05:.1f} {cx - s * 1.0:.1f},{cy - s * 0.85:.1f} {cx:.1f},{cy - s * 0.25:.1f} '
        f'C{cx + s * 1.0:.1f},{cy - s * 0.85:.1f} {cx + s * 1.15:.1f},{cy + s * 0.05:.1f} {cx:.1f},{cy + s * 0.72:.1f} Z" '
        f'fill="{color}" stroke="{INK}" stroke-width="4.5"/>'
    )


def music_note(cx: float, cy: float, s: float = 20, color: str = MAGENTA) -> str:
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        f'<path d="M0,{s * 0.5:.1f} L0,{-s * 1.1:.1f} L{s * 0.75:.1f},{-s * 1.35:.1f} L{s * 0.75:.1f},{-s * 0.85:.1f} L0,{-s * 0.6:.1f}" '
        f'fill="{color}" stroke="{INK}" stroke-width="4.5"/>'
        f'<ellipse cx="{-s * 0.22:.1f}" cy="{s * 0.55:.1f}" rx="{s * 0.42:.1f}" ry="{s * 0.30:.1f}" '
        f'transform="rotate(-18 {-s * 0.22:.1f} {s * 0.55:.1f})" fill="{color}" stroke="{INK}" stroke-width="4.5"/>'
        f'</g>'
    )


def marigold_flower(cx: float, cy: float, r: float = 20, color: str = MARIGOLD, center: str = ORANGE) -> str:
    petals = []
    for i in range(8):
        ang = i * math.pi / 4.0
        px = cx + math.cos(ang) * r * 0.62
        py = cy + math.sin(ang) * r * 0.62
        petals.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r * 0.42:.1f}" fill="{color}" stroke="{INK}" stroke-width="3.5"/>'
        )
    petals.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.46:.1f}" fill="{center}" stroke="{INK}" stroke-width="3.5"/>')
    return "".join(petals)


def grass_tuft(cx: float = 256, cy: float = 412, w: int = 210) -> str:
    rx = w / 2
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx:.1f}" ry="22" fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>'
        f'<path d="M{cx - rx * 0.55:.1f},{cy - 8} Q{cx - rx * 0.65:.1f},{cy - 34} {cx - rx * 0.48:.1f},{cy - 22}" '
        f'fill="none" stroke="{GREEN_DK}" stroke-width="5.5"/>'
        f'<path d="M{cx + rx * 0.5:.1f},{cy - 8} Q{cx + rx * 0.62:.1f},{cy - 32} {cx + rx * 0.42:.1f},{cy - 20}" '
        f'fill="none" stroke="{GREEN_DK}" stroke-width="5.5"/>'
    )


def kid_head(
    cx: float,
    cy: float,
    r: float = 54,
    smile: str = "big",
    hair: str = "boy_tuft",
    eyes: str = "open",
) -> str:
    """Adorable expressive Indian kid head matching Do the Action cards 01-18."""
    parts = [
        # Ears
        f'<circle cx="{cx - r * 0.96:.1f}" cy="{cy + r * 0.08:.1f}" r="{r * 0.22:.1f}" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="{cx + r * 0.96:.1f}" cy="{cy + r * 0.08:.1f}" r="{r * 0.22:.1f}" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>',
    ]
    if hair == "girl_puffs":
        parts.append(f'<circle cx="{cx - r * 0.85:.1f}" cy="{cy - r * 0.72:.1f}" r="{r * 0.36:.1f}" fill="{HAIR}" stroke="{INK}" stroke-width="7"/>')
        parts.append(f'<circle cx="{cx + r * 0.85:.1f}" cy="{cy - r * 0.72:.1f}" r="{r * 0.36:.1f}" fill="{HAIR}" stroke="{INK}" stroke-width="7"/>')
        parts.append(f'<circle cx="{cx - r * 0.58:.1f}" cy="{cy - r * 0.58:.1f}" r="{r * 0.14:.1f}" fill="{MAGENTA}" stroke="{INK}" stroke-width="4.5"/>')
        parts.append(f'<circle cx="{cx + r * 0.58:.1f}" cy="{cy - r * 0.58:.1f}" r="{r * 0.14:.1f}" fill="{MAGENTA}" stroke="{INK}" stroke-width="4.5"/>')
    elif hair == "girl_braids":
        parts.append(f'<path d="M{cx - r * 0.88:.1f},{cy + r * 0.1:.1f} Q{cx - r * 1.18:.1f},{cy + r * 0.9:.1f} {cx - r * 0.95:.1f},{cy + r * 1.35:.1f}" fill="none" stroke="{HAIR}" stroke-width="20"/>')
        parts.append(f'<path d="M{cx + r * 0.88:.1f},{cy + r * 0.1:.1f} Q{cx + r * 1.18:.1f},{cy + r * 0.9:.1f} {cx + r * 0.95:.1f},{cy + r * 1.35:.1f}" fill="none" stroke="{HAIR}" stroke-width="20"/>')
        parts.append(f'<circle cx="{cx - r * 0.95:.1f}" cy="{cy + r * 1.28:.1f}" r="9" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4"/>')
        parts.append(f'<circle cx="{cx + r * 0.95:.1f}" cy="{cy + r * 1.28:.1f}" r="9" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4"/>')

    # Face circle
    parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#gSkin)" stroke="{INK}" stroke-width="8"/>')

    # Hair cap
    if hair == "boy_tuft":
        parts.append(
            f'<path d="M{cx - r * 0.95:.1f},{cy - r * 0.15:.1f} '
            f'C{cx - r * 0.95:.1f},{cy - r * 1.15:.1f} {cx + r * 0.95:.1f},{cy - r * 1.15:.1f} {cx + r * 0.95:.1f},{cy - r * 0.15:.1f} '
            f'Q{cx + r * 0.55:.1f},{cy - r * 0.55:.1f} {cx + r * 0.1:.1f},{cy - r * 0.42:.1f} '
            f'Q{cx - r * 0.25:.1f},{cy - r * 0.72:.1f} {cx - r * 0.95:.1f},{cy - r * 0.15:.1f} Z" '
            f'fill="{HAIR}" stroke="{INK}" stroke-width="7"/>'
        )
        parts.append(
            f'<path d="M{cx - 6:.1f},{cy - r * 0.92:.1f} Q{cx + 12:.1f},{cy - r * 1.28:.1f} {cx + 24:.1f},{cy - r * 0.88:.1f}" '
            f'fill="{HAIR}" stroke="{INK}" stroke-width="6"/>'
        )
    else:
        parts.append(
            f'<path d="M{cx - r * 0.96:.1f},{cy - r * 0.08:.1f} '
            f'C{cx - r * 0.98:.1f},{cy - r * 1.16:.1f} {cx + r * 0.98:.1f},{cy - r * 1.16:.1f} {cx + r * 0.96:.1f},{cy - r * 0.08:.1f} '
            f'Q{cx + r * 0.4:.1f},{cy - r * 0.62:.1f} {cx:.1f},{cy - r * 0.50:.1f} '
            f'Q{cx - r * 0.4:.1f},{cy - r * 0.62:.1f} {cx - r * 0.96:.1f},{cy - r * 0.08:.1f} Z" '
            f'fill="{HAIR}" stroke="{INK}" stroke-width="7"/>'
        )

    # Blush
    parts.append(blush(cx - r * 0.54, cx + r * 0.54, cy + r * 0.24, r * 0.22, r * 0.13))

    # Eyes
    if eyes == "happy":
        parts.append(cute_eyes(cx - r * 0.34, cx + r * 0.34, cy + r * 0.02, r * 0.16, happy=True))
    elif eyes == "wink":
        parts.append(
            f'<circle cx="{cx - r * 0.34:.1f}" cy="{cy + r * 0.02:.1f}" r="{r * 0.13:.1f}" fill="{INK}"/>'
            f'<circle cx="{cx - r * 0.38:.1f}" cy="{cy - r * 0.02:.1f}" r="{r * 0.05:.1f}" fill="#FFFFFF"/>'
            f'<path d="M{cx + r * 0.18:.1f},{cy + r * 0.04:.1f} Q{cx + r * 0.34:.1f},{cy - r * 0.12:.1f} {cx + r * 0.50:.1f},{cy + r * 0.04:.1f}" '
            f'fill="none" stroke="{INK}" stroke-width="6.5"/>'
        )
    else:
        parts.append(cute_eyes(cx - r * 0.34, cx + r * 0.34, cy + r * 0.02, r * 0.135, happy=False))

    # Brows
    parts.append(f'<path d="M{cx - r * 0.48:.1f},{cy - r * 0.24:.1f} Q{cx - r * 0.34:.1f},{cy - r * 0.32:.1f} {cx - r * 0.20:.1f},{cy - r * 0.24:.1f}" fill="none" stroke="{INK}" stroke-width="4.5"/>')
    parts.append(f'<path d="M{cx + r * 0.20:.1f},{cy - r * 0.24:.1f} Q{cx + r * 0.34:.1f},{cy - r * 0.32:.1f} {cx + r * 0.48:.1f},{cy - r * 0.24:.1f}" fill="none" stroke="{INK}" stroke-width="4.5"/>')

    # Mouth
    if smile == "big":
        parts.append(
            f'<path d="M{cx - r * 0.28:.1f},{cy + r * 0.34:.1f} Q{cx:.1f},{cy + r * 0.72:.1f} {cx + r * 0.28:.1f},{cy + r * 0.34:.1f} Z" '
            f'fill="{RED_DK}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{cx - r * 0.14:.1f},{cy + r * 0.52:.1f} Q{cx:.1f},{cy + r * 0.44:.1f} {cx + r * 0.14:.1f},{cy + r * 0.52:.1f} '
            f'Q{cx:.1f},{cy + r * 0.65:.1f} {cx - r * 0.14:.1f},{cy + r * 0.52:.1f} Z" fill="#FF8AA0"/>'
        )
    elif smile == "blow":
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy + r * 0.44:.1f}" r="{r * 0.14:.1f}" fill="{RED_DK}" stroke="{INK}" stroke-width="5"/>')
    elif smile == "kiss":
        parts.append(
            f'<path d="M{cx - r * 0.12:.1f},{cy + r * 0.40:.1f} Q{cx:.1f},{cy + r * 0.32:.1f} {cx + r * 0.10:.1f},{cy + r * 0.42:.1f} '
            f'Q{cx:.1f},{cy + r * 0.54:.1f} {cx - r * 0.12:.1f},{cy + r * 0.48:.1f}" fill="none" stroke="{INK}" stroke-width="5.5"/>'
        )
    else:
        parts.append(f'<path d="M{cx - r * 0.24:.1f},{cy + r * 0.36:.1f} Q{cx:.1f},{cy + r * 0.58:.1f} {cx + r * 0.24:.1f},{cy + r * 0.36:.1f}" fill="none" stroke="{INK}" stroke-width="5.5"/>')

    # Small cute bindi for girl styles
    if hair.startswith("girl"):
        parts.append(f'<circle cx="{cx:.1f}" cy="{cy - r * 0.26:.1f}" r="{r * 0.065:.1f}" fill="{MAGENTA}"/>')

    return "".join(parts)

"""
Generate 28 cohesive festive Indian children's picture-book flat-vector SVGs
for School, Songs, Games, Ghar, Jobs, and Our Family stickers.

Outputs into /home/antigravity/SarPeKya/scripts/svg_art/out/<name>.svg
Strictly NO <text>, NO letters, NO numbers, NO watermarks inside any SVG.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from style import (  # noqa: E402
    BLUSH,
    BROWN,
    BROWN_DK,
    BROWN_LT,
    CREAM,
    GOLD,
    GREEN,
    GREEN_DK,
    GREEN_LT,
    GROUND,
    HAIR,
    INK,
    MAGENTA,
    MAGENTA_DK,
    MAGENTA_LT,
    MARIGOLD,
    MARIGOLD_DK,
    MARIGOLD_LT,
    ORANGE,
    ORANGE_DK,
    ORANGE_LT,
    PEACOCK,
    PEACOCK_DK,
    PEACOCK_LT,
    PURPLE,
    PURPLE_LT,
    RED,
    RED_DK,
    RED_LT,
    SKY,
    SKY_LT,
    STEEL,
    STEEL_DK,
    STEEL_LT,
    blush,
    cute_eyes,
    grass_tuft,
    heart,
    marigold_flower,
    music_note,
    save_svg,
    sparkle,
    wrap_svg,
)

# Extra harmonious accents matching the palette
INDIGO = "#243B8A"
SAFFRON = "#FF9933"
WHITE = "#FFFFFF"
TENNIS_YELLOW = "#E6E93A"
TENNIS_LT = "#F7F990"
VELVET_LT = "#FF6BA8"


# ---------------------------------------------------------------------------
# Small reusable visual helpers (no text, rounded picture-book geometry)
# ---------------------------------------------------------------------------

def shine_path(d: str, width: float = 6.0, opacity: float = 0.72, color: str = WHITE) -> str:
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width:.1f}" '
        f'stroke-linecap="round" opacity="{opacity:.2f}"/>'
    )


def double_note(cx: float, cy: float, s: float = 16.0, color: str = PEACOCK) -> str:
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        f'<path d="M{-s * 0.45:.1f},{s * 0.55:.1f} L{-s * 0.45:.1f},{-s * 0.95:.1f} '
        f'L{s * 0.65:.1f},{-s * 1.2:.1f} L{s * 0.65:.1f},{s * 0.3:.1f}" '
        f'fill="none" stroke="{INK}" stroke-width="5.2"/>'
        f'<path d="M{-s * 0.45:.1f},{-s * 0.95:.1f} L{s * 0.65:.1f},{-s * 1.2:.1f} '
        f'L{s * 0.65:.1f},{-s * 0.72:.1f} L{-s * 0.45:.1f},{-s * 0.47:.1f} Z" '
        f'fill="{color}" stroke="{INK}" stroke-width="4.2"/>'
        f'<ellipse cx="{-s * 0.65:.1f}" cy="{s * 0.62:.1f}" rx="{s * 0.38:.1f}" ry="{s * 0.27:.1f}" '
        f'transform="rotate(-18 {-s * 0.65:.1f} {s * 0.62:.1f})" fill="{color}" stroke="{INK}" stroke-width="4.2"/>'
        f'<ellipse cx="{s * 0.45:.1f}" cy="{s * 0.38:.1f}" rx="{s * 0.38:.1f}" ry="{s * 0.27:.1f}" '
        f'transform="rotate(-18 {s * 0.45:.1f} {s * 0.38:.1f})" fill="{color}" stroke="{INK}" stroke-width="4.2"/>'
        f'</g>'
    )


def five_point_star(
    cx: float,
    cy: float,
    outer_r: float,
    inner_r: float,
    fill: str = "url(#gGold)",
    stroke_w: float = 5.0,
    rot_deg: float = -90.0,
) -> str:
    """Rounded smooth 5-pointed star using quadratic Bezier corners."""
    pts = []
    for i in range(10):
        ang = math.radians(rot_deg + i * 36.0)
        r = outer_r if i % 2 == 0 else inner_r
        pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    # Build smooth rounded path between midpoints
    n = len(pts)
    mids = [
        ((pts[i][0] + pts[(i + 1) % n][0]) / 2.0, (pts[i][1] + pts[(i + 1) % n][1]) / 2.0)
        for i in range(n)
    ]
    d = [f"M{mids[0][0]:.1f},{mids[0][1]:.1f}"]
    for i in range(1, n + 1):
        p = pts[i % n]
        m = mids[i % n]
        d.append(f"Q{p[0]:.1f},{p[1]:.1f} {m[0]:.1f},{m[1]:.1f}")
    d.append("Z")
    return f'<path d="{" ".join(d)}" fill="{fill}" stroke="{INK}" stroke-width="{stroke_w:.1f}"/>'


def mini_candle(cx: float, bottom_y: float, h: float = 52.0, w: float = 16.0, fill: str = "url(#gPeacock)") -> str:
    x = cx - w / 2.0
    y = bottom_y - h
    return (
        # Soft glow halo
        f'<circle cx="{cx:.1f}" cy="{y - 22:.1f}" r="32" fill="url(#gGlow)"/>'
        # Wick
        f'<line x1="{cx:.1f}" y1="{y:.1f}" x2="{cx:.1f}" y2="{y - 9:.1f}" stroke="{INK}" stroke-width="3.5"/>'
        # Candle body
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w * 0.35:.1f}" '
        f'fill="{fill}" stroke="{INK}" stroke-width="5"/>'
        # Diagonal cream stripe
        f'<path d="M{x + 2:.1f},{y + h * 0.32:.1f} L{x + w - 2:.1f},{y + h * 0.16:.1f}" stroke="{CREAM}" stroke-width="4.5"/>'
        f'<path d="M{x + 2:.1f},{y + h * 0.68:.1f} L{x + w - 2:.1f},{y + h * 0.52:.1f}" stroke="{CREAM}" stroke-width="4.5"/>'
        # Outer warm flame
        f'<path d="M{cx:.1f},{y - 36:.1f} C{cx + 12:.1f},{y - 20:.1f} {cx + 11:.1f},{y - 8:.1f} {cx:.1f},{y - 8:.1f} '
        f'C{cx - 11:.1f},{y - 8:.1f} {cx - 12:.1f},{y - 20:.1f} {cx:.1f},{y - 36:.1f} Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="4"/>'
        # Inner bright flame
        f'<path d="M{cx:.1f},{y - 26:.1f} C{cx + 6:.1f},{y - 16:.1f} {cx + 5:.1f},{y - 10:.1f} {cx:.1f},{y - 10:.1f} '
        f'C{cx - 5:.1f},{y - 10:.1f} {cx - 6:.1f},{y - 16:.1f} {cx:.1f},{y - 26:.1f} Z" fill="#FFF3A8"/>'
    )


def ribbon_bow(cx: float, cy: float, s: float = 1.0, fill: str = "url(#gMagenta)", sw: float = 5.5) -> str:
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.2f})">'
        f'<path d="M0,0 C-18,-26 -46,-22 -42,2 C-39,20 -18,16 0,4 Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        f'<path d="M0,0 C18,-26 46,-22 42,2 C39,20 18,16 0,4 Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        f'<path d="M-8,8 Q-18,28 -26,42 L-10,36 L-2,12 Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        f'<path d="M8,8 Q18,28 26,42 L10,36 L2,12 Z" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        f'<circle cx="0" cy="2" r="10.5" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
        f'<circle cx="-3" cy="-2" r="3" fill="{WHITE}" opacity="0.65"/>'
        f'</g>'
    )


def fluffy_cloud(cx: float, cy: float, s: float = 1.0, sw: float = 8.0) -> str:
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s:.2f})">'
        f'<path d="M-98,36 C-122,36 -134,8 -114,-14 C-108,-22 -96,-24 -86,-20 '
        f'C-82,-54 -44,-70 -16,-50 C4,-76 54,-72 68,-38 C98,-44 128,-22 120,12 '
        f'C128,28 112,38 92,38 Z" fill="url(#gCream)" stroke="{INK}" stroke-width="{sw}"/>'
        f'<path d="M-96,26 Q-50,36 0,30 Q50,36 96,26" fill="none" stroke="#E4D7C3" stroke-width="8" opacity="0.8"/>'
        f'{shine_path("M-64,-42 Q-46,-54 -28,-46", 5.5, 0.9)}'
        f'{shine_path("M12,-52 Q32,-60 48,-44", 5.5, 0.9)}'
        f'</g>'
    )


def confetti_dot(cx: float, cy: float, r: float = 5.5, color: str = MARIGOLD) -> str:
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}" stroke="{INK}" stroke-width="2.5"/>'


def confetti_pill(cx: float, cy: float, rot: float, color: str = PEACOCK) -> str:
    return (
        f'<rect x="{cx - 9:.1f}" y="{cy - 4:.1f}" width="18" height="8" rx="4" '
        f'transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})" fill="{color}" stroke="{INK}" stroke-width="2.6"/>'
    )


def mini_sparkle_group() -> str:
    return sparkle(108, 128, 12, MARIGOLD) + sparkle(406, 134, 10, MAGENTA_LT)


# ---------------------------------------------------------------------------
# 1. SCHOOL (1)
# ---------------------------------------------------------------------------

def make_card_school_art() -> str:
    parts = [
        # Two chunky crayons peeking behind top-left / top-right
        '<g transform="rotate(-24 166 170)">',
        f'<rect x="148" y="88" width="34" height="170" rx="8" fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>',
        f'<path d="M148,108 L165,58 L182,108 Z" fill="{PEACOCK_LT}" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="148" y="128" width="34" height="16" fill="{PEACOCK_DK}" stroke="{INK}" stroke-width="5"/>',
        f'<rect x="148" y="160" width="34" height="44" fill="{PEACOCK_LT}" opacity="0.5"/>',
        shine_path("M158,136 L158,210", 4.5, 0.6),
        "</g>",
        '<g transform="rotate(-6 226 150)">',
        f'<rect x="208" y="82" width="34" height="170" rx="8" fill="url(#gOrange)" stroke="{INK}" stroke-width="7.5"/>',
        f'<path d="M208,102 L225,52 L242,102 Z" fill="{ORANGE_LT}" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="208" y="122" width="34" height="16" fill="{ORANGE_DK}" stroke="{INK}" stroke-width="5"/>',
        shine_path("M218,130 L218,200", 4.5, 0.6),
        "</g>",
        # Wooden curved artist painter's palette with thumb hole
        f'<path d="M250,152 C142,148 70,224 76,304 C82,380 156,412 222,386 '
        f'C254,374 268,342 302,350 C342,360 358,390 398,376 '
        f'C444,360 458,286 424,228 C392,172 326,154 250,152 Z" '
        f'fill="url(#gWood)" stroke="{INK}" stroke-width="9"/>',
        # Inner warm wood contour highlight
        f'<path d="M248,166 C158,164 96,226 98,296" fill="none" stroke="#F8DFAF" stroke-width="9" opacity="0.65"/>',
        # Soft wood grain arc
        f'<path d="M168,358 Q250,336 336,342" fill="none" stroke="{BROWN_DK}" stroke-width="4" opacity="0.32"/>',
        # Thumb hole showing cream background
        f'<ellipse cx="364" cy="316" rx="28" ry="22" transform="rotate(-14 364 316)" '
        f'fill="{CREAM}" stroke="{INK}" stroke-width="7.5"/>',
        # 5 plump glossy blobs of paint
        # 1. Marigold
        f'<path d="M138,248 C134,218 176,204 190,228 C202,248 184,274 156,270 C142,268 140,258 138,248 Z" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>',
        shine_path("M150,234 Q162,224 176,232", 4.5, 0.85),
        # 2. Magenta
        f'<path d="M204,198 C206,170 250,166 258,194 C264,218 238,236 216,226 C206,220 202,210 204,198 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>',
        shine_path("M216,188 Q228,180 240,188", 4.5, 0.85),
        # 3. Peacock blue
        f'<path d="M294,194 C298,170 342,172 346,198 C350,222 322,238 302,224 C294,218 292,206 294,194 Z" '
        f'fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>',
        shine_path("M306,188 Q318,180 330,188", 4.5, 0.85),
        # 4. Leaf green
        f'<path d="M360,236 C366,214 406,214 410,240 C414,264 388,278 368,266 C360,260 356,248 360,236 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="5.5"/>',
        shine_path("M372,230 Q384,224 394,234", 4.2, 0.85),
        # 5. Sunset orange
        f'<path d="M126,314 C124,290 162,282 178,302 C192,320 176,350 148,348 C132,346 128,330 126,314 Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="5.5"/>',
        shine_path("M138,304 Q150,296 162,304", 4.5, 0.85),
        # Diagonal paintbrush loaded with magenta tip (angled across open center)
        '<g transform="rotate(44 268 312)">',
        # Wooden handle
        f'<path d="M256,316 C252,366 254,432 268,442 C282,432 284,366 280,316 Z" '
        f'fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M263,338 L263,400", 4.0, 0.45),
        # Steel ferrule
        f'<rect x="252" y="278" width="32" height="42" rx="5" fill="url(#gSteel)" stroke="{INK}" stroke-width="6.5"/>',
        f'<line x1="252" y1="294" x2="284" y2="294" stroke="{INK}" stroke-width="4.5"/>',
        f'<line x1="252" y1="306" x2="284" y2="306" stroke="{INK}" stroke-width="4.5"/>',
        # Bristle belly
        f'<path d="M250,278 C242,248 256,226 268,212 C280,226 294,248 286,278 Z" '
        f'fill="{BROWN_DK}" stroke="{INK}" stroke-width="6.5"/>',
        # Magenta loaded paint tip
        f'<path d="M249,254 C252,234 260,220 268,208 C276,220 284,234 287,254 '
        f'Q276,262 268,254 Q260,264 249,254 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M260,236 Q266,226 272,230", 4.0, 0.85),
        "</g>",
        # Celebratory sparkles
        sparkle(414, 152, 16, MARIGOLD),
        sparkle(96, 174, 12, MAGENTA_LT),
        sparkle(428, 344, 11, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=422, shadow_rx=155, shadow_ry=18)


# ---------------------------------------------------------------------------
# 2-7. SONGS (6)
# ---------------------------------------------------------------------------

def make_card_songs_lullaby() -> str:
    parts = [
        # Soft moonlight aura
        '<circle cx="242" cy="222" r="145" fill="url(#gGlow)" opacity="0.65"/>',
        # Back golden twinkling stars (4 total)
        five_point_star(122, 126, 26, 12, "url(#gGold)", 5.0, -90),
        five_point_star(386, 118, 22, 10, "url(#gMarigold)", 4.8, -75),
        five_point_star(396, 232, 19, 9, "url(#gGold)", 4.5, -100),
        five_point_star(102, 264, 17, 8, "url(#gMarigold)", 4.5, -80),
        # Peaceful smiling golden crescent moon
        f'<path d="M270,96 C174,88 106,164 114,254 C122,340 202,386 286,368 '
        f'C328,358 358,334 374,302 C318,320 248,296 226,236 '
        f'C206,182 226,126 270,96 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="9"/>',
        # Inner crescent rim highlight
        shine_path("M192,130 C148,162 134,218 148,266", 7.0, 0.72),
        # Cute peaceful closed sleeping smile face on moon
        f'<path d="M162,226 Q176,240 190,226" fill="none" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M204,226 Q218,240 232,226" fill="none" stroke="{INK}" stroke-width="6"/>',
        # Tiny rosy cheek blush
        f'<ellipse cx="158" cy="248" rx="11" ry="6.5" fill="{BLUSH}" opacity="0.65"/>',
        f'<ellipse cx="236" cy="248" rx="11" ry="6.5" fill="{BLUSH}" opacity="0.65"/>',
        # Gentle smile
        f'<path d="M184,256 Q198,270 212,256" fill="none" stroke="{INK}" stroke-width="5.5"/>',
        # Fluffy soft white cloud tucking the bottom of the moon
        fluffy_cloud(278, 344, 1.05, 8.5),
        # Two playful floating music notes
        music_note(362, 174, 19, MAGENTA),
        music_note(102, 198, 16, PEACOCK),
        # Extra tiny sky sparkles
        sparkle(312, 128, 12, MARIGOLD_LT),
        sparkle(114, 342, 10, SKY),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=136, shadow_ry=16)


def make_card_songs_animals() -> str:
    parts = [
        # Cute leafy twig perch for the singing bird
        f'<path d="M74,368 C134,344 218,334 304,352" fill="none" stroke="{BROWN_DK}" stroke-width="18"/>',
        f'<path d="M74,368 C134,344 218,334 304,352" fill="none" stroke="url(#gBrown)" stroke-width="9"/>',
        # Leaves on twig
        f'<path d="M116,352 C92,324 88,298 118,302 C136,306 136,334 116,352 Z" fill="url(#gGreen)" stroke="{INK}" stroke-width="5.5"/>',
        f'<path d="M274,346 C294,322 320,322 318,348 C316,368 292,366 274,346 Z" fill="url(#gGreen)" stroke="{INK}" stroke-width="5.5"/>',
        # Bird tail feathers
        f'<path d="M156,288 C114,274 84,254 88,236 C96,220 132,238 158,258 Z" fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M148,298 C108,302 82,294 86,276 C92,262 126,268 154,278 Z" fill="{PEACOCK_DK}" stroke="{INK}" stroke-width="6.5"/>',
        # Bird legs / toes gripping twig
        f'<path d="M188,324 L184,348 M180,348 L194,346" fill="none" stroke="{ORANGE_DK}" stroke-width="6.5"/>',
        f'<path d="M224,324 L222,348 M214,348 L230,346" fill="none" stroke="{ORANGE_DK}" stroke-width="6.5"/>',
        # Cute plump peacock-blue singing bird body
        f'<path d="M150,282 C136,232 162,168 214,170 C252,172 272,202 270,238 '
        f'C284,278 260,328 208,332 C172,334 156,310 150,282 Z" '
        f'fill="url(#gPeacock)" stroke="{INK}" stroke-width="8.5"/>',
        # Little tuft crest feathers
        f'<path d="M196,174 C188,144 202,130 212,148" fill="none" stroke="{PEACOCK_DK}" stroke-width="7.5"/>',
        f'<path d="M210,172 C212,138 228,132 230,152" fill="none" stroke="{MAGENTA}" stroke-width="7"/>',
        # Cream-aqua plump belly patch
        f'<path d="M194,324 C236,326 266,292 260,248 C236,246 200,262 194,324 Z" fill="{SKY_LT}" opacity="0.9"/>',
        # Raised joyful wing
        f'<path d="M172,260 C158,242 164,218 188,224 C208,230 220,256 212,280 C200,296 180,284 172,260 Z" '
        f'fill="{PEACOCK_DK}" stroke="{INK}" stroke-width="6.5"/>',
        shine_path("M178,240 Q190,234 202,244", 4.5, 0.7),
        # Open joyful singing orange beak
        f'<path d="M262,206 L300,192 L272,220 Z" fill="url(#gOrange)" stroke="{INK}" stroke-width="5.5"/>',
        f'<path d="M266,216 L296,226 L266,232 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>',
        # Cute bird eye + blush
        f'<circle cx="240" cy="208" r="9.5" fill="{INK}"/>',
        f'<circle cx="237" cy="205" r="3.4" fill="{WHITE}"/>',
        f'<ellipse cx="230" cy="228" rx="10" ry="6" fill="{BLUSH}" opacity="0.65"/>',
        # Cheerful mini orange fish bubble (right side)
        # Rising mini bubbles
        f'<circle cx="332" cy="340" r="10" fill="{SKY_LT}" stroke="{INK}" stroke-width="4.5" opacity="0.9"/>',
        f'<circle cx="318" cy="310" r="7" fill="{SKY_LT}" stroke="{INK}" stroke-width="4" opacity="0.9"/>',
        # Main soap/water bubble
        f'<circle cx="384" cy="284" r="64" fill="url(#gSky)" opacity="0.45" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="384" cy="284" r="64" fill="none" stroke="{PEACOCK_LT}" stroke-width="4" opacity="0.7"/>',
        # Cute mini orange fish inside bubble
        f'<g transform="translate(382,286)">',
        f'<path d="M18,0 L40,-18 Q44,0 40,18 Z" fill="url(#gOrange)" stroke="{INK}" stroke-width="5"/>',
        f'<ellipse cx="0" cy="0" rx="28" ry="20" fill="url(#gOrange)" stroke="{INK}" stroke-width="5.5"/>',
        f'<path d="M-2,-18 Q6,-34 18,-18 Z" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>',
        f'<path d="M4,4 Q-6,12 -14,6" fill="none" stroke="{MARIGOLD_LT}" stroke-width="4"/>',
        f'<circle cx="-12" cy="-4" r="4.5" fill="{INK}"/>',
        f'<circle cx="-13.5" cy="-5.5" r="1.6" fill="{WHITE}"/>',
        f'<path d="M-22,6 Q-18,12 -12,8" fill="none" stroke="{INK}" stroke-width="3.5"/>',
        "</g>",
        # Glossy bubble shine arcs
        shine_path("M342,248 C348,236 364,228 378,230", 7.0, 0.85),
        f'<circle cx="334" cy="264" r="5" fill="{WHITE}" opacity="0.85"/>',
        # Floating colorful music notes
        music_note(318, 128, 21, MAGENTA),
        double_note(392, 162, 16, MARIGOLD),
        music_note(136, 134, 16, GREEN),
        sparkle(292, 152, 11, MARIGOLD_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=414, shadow_rx=146, shadow_ry=18)


def make_card_songs_festive() -> str:
    # Dholak barrel center slightly left, jingle bell with magenta bow upper-right
    parts = [
        # Festive dholak wooden barrel (tilted gently)
        '<g transform="rotate(-14 218 286)">',
        # Barrel body
        f'<path d="M96,216 C172,188 264,188 338,218 L338,354 C264,386 172,386 96,356 Z" '
        f'fill="url(#gBrown)" stroke="{INK}" stroke-width="9"/>',
        # Lighter central barrel sheen
        f'<path d="M126,226 C188,206 248,206 308,228 L308,264 C248,244 188,244 126,264 Z" '
        f'fill="{BROWN_LT}" opacity="0.45"/>',
        # Decorative marigold center stripe on drum wood
        f'<path d="M196,196 Q216,286 196,376" fill="none" stroke="{MARIGOLD}" stroke-width="10" opacity="0.85"/>',
        f'<path d="M236,196 Q256,286 236,376" fill="none" stroke="{MAGENTA}" stroke-width="8" opacity="0.8"/>',
        # Cream rope lacing zig-zag across barrel
        f'<path d="M116,222 L152,358 L194,210 L236,360 L278,210 L318,356" '
        f'fill="none" stroke="{CREAM}" stroke-width="9.5"/>',
        f'<path d="M116,222 L152,358 L194,210 L236,360 L278,210 L318,356" '
        f'fill="none" stroke="{INK}" stroke-width="3.2"/>',
        f'<path d="M116,352 L152,216 L194,362 L236,212 L278,362 L318,216" '
        f'fill="none" stroke="{CREAM}" stroke-width="9.5"/>',
        f'<path d="M116,352 L152,216 L194,362 L236,212 L278,362 L318,216" '
        f'fill="none" stroke="{INK}" stroke-width="3.2"/>',
        # Brass tuning rings along middle
        f'<circle cx="173" cy="286" r="10" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="257" cy="286" r="10" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>',
        # Left drum hoop
        f'<ellipse cx="96" cy="286" rx="28" ry="70" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>',
        f'<ellipse cx="92" cy="286" rx="18" ry="54" fill="url(#gCream)" stroke="{INK}" stroke-width="5"/>',
        # Right drum hoop & parchment head with syahi circle
        f'<ellipse cx="338" cy="286" rx="36" ry="70" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>',
        f'<ellipse cx="342" cy="286" rx="26" ry="58" fill="url(#gCream)" stroke="{INK}" stroke-width="5.5"/>',
        f'<ellipse cx="344" cy="286" rx="14" ry="26" fill="{HAIR}" opacity="0.88"/>',
        shine_path("M334,250 Q338,266 336,282", 4.0, 0.75),
        "</g>",
        # Golden ringing jingle bell with magenta bow (upper-right)
        '<g transform="translate(8,-12) rotate(16 378 168)">',
        # Motion ring arcs
        f'<path d="M432,140 Q446,162 436,184" fill="none" stroke="{MARIGOLD_DK}" stroke-width="5"/>',
        f'<path d="M446,130 Q464,162 452,194" fill="none" stroke="{MARIGOLD}" stroke-width="4.5"/>',
        # Bell clapper bead
        f'<circle cx="378" cy="222" r="13" fill="url(#gOrange)" stroke="{INK}" stroke-width="6"/>',
        # Golden bell dome
        f'<path d="M332,202 C332,142 350,118 378,118 C406,118 424,142 424,202 '
        f'C434,210 434,222 420,222 L336,222 C322,222 322,210 332,202 Z" '
        f'fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>',
        # Bell rim line
        f'<path d="M334,204 Q378,214 422,204" fill="none" stroke="{INK}" stroke-width="4.5"/>',
        # Gloss highlight
        shine_path("M350,146 C348,162 346,178 346,192", 7.0, 0.8),
        # Magenta bow perched on top of bell
        ribbon_bow(378, 114, 0.92, "url(#gMagenta)", 5.5),
        "</g>",
        # 2 cheerful floating music notes
        music_note(118, 134, 21, PEACOCK),
        double_note(226, 118, 16, MAGENTA),
        sparkle(420, 314, 14, MARIGOLD),
        sparkle(82, 188, 11, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=416, shadow_rx=150, shadow_ry=18)


def make_card_songs_party() -> str:
    parts = [
        # Two plump floating festive balloons rising behind
        # Left peacock-blue balloon
        f'<path d="M138,248 Q128,286 146,320 Q158,342 150,364" fill="none" stroke="{INK}" stroke-width="4"/>',
        f'<path d="M138,242 L130,254 L146,254 Z" fill="{PEACOCK_DK}" stroke="{INK}" stroke-width="4.5"/>',
        f'<ellipse cx="138" cy="176" rx="54" ry="66" transform="rotate(-10 138 176)" '
        f'fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M108,144 C104,158 104,174 110,186", 7.5, 0.78),
        f'<circle cx="116" cy="132" r="5.5" fill="{WHITE}" opacity="0.85"/>',
        # Right marigold balloon
        f'<path d="M378,248 Q390,286 372,320 Q360,340 368,364" fill="none" stroke="{INK}" stroke-width="4"/>',
        f'<path d="M378,242 L370,254 L386,254 Z" fill="{MARIGOLD_DK}" stroke="{INK}" stroke-width="4.5"/>',
        f'<ellipse cx="378" cy="176" rx="54" ry="66" transform="rotate(10 378 176)" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M350,144 C346,158 346,174 352,186", 7.5, 0.8),
        f'<circle cx="358" cy="132" r="5.5" fill="{WHITE}" opacity="0.85"/>',
        # Confetti sparks around party scene
        confetti_pill(218, 92, -24, GREEN),
        confetti_pill(302, 102, 28, MAGENTA),
        confetti_pill(80, 260, 42, ORANGE),
        confetti_pill(436, 264, -36, PEACOCK),
        confetti_dot(198, 128, 6, MARIGOLD),
        confetti_dot(322, 146, 5.5, PEACOCK_LT),
        confetti_dot(94, 108, 6, MAGENTA_LT),
        confetti_dot(420, 114, 6, GREEN_LT),
        # Cheerful frosted cream-and-magenta birthday cake
        # Plate
        f'<ellipse cx="256" cy="396" rx="132" ry="24" fill="url(#gSteel)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="256" cy="390" rx="112" ry="16" fill="{WHITE}" opacity="0.65"/>',
        # Cake base tier (magenta sponge body)
        f'<rect x="150" y="270" width="212" height="122" rx="22" fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>',
        # Cream decorative belt across middle
        f'<rect x="154" y="340" width="204" height="20" fill="url(#gCream)" stroke="{INK}" stroke-width="5"/>',
        # Cute marigold pearl dots at bottom edge
        "".join(
            f'<circle cx="{168 + i * 29}" cy="382" r="8.5" fill="url(#gGold)" stroke="{INK}" stroke-width="4"/>'
            for i in range(7)
        ),
        # Thick scalloped cream frosting top cap dripping down
        f'<path d="M146,276 C146,246 366,246 366,276 L366,294 '
        f'C356,314 334,314 328,292 C318,324 290,324 282,294 '
        f'C272,318 242,318 232,294 C222,324 192,324 184,292 '
        f'C176,312 154,312 146,292 Z" fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M178,266 Q256,252 334,266", 6.5, 0.85),
        # Sprinkles on frosting
        confetti_pill(200, 274, 18, MARIGOLD),
        confetti_pill(260, 272, -22, PEACOCK),
        confetti_pill(314, 276, 30, GREEN),
        # 3 glowing lit candles
        mini_candle(204, 256, 56, 17, "url(#gPeacock)"),
        mini_candle(256, 252, 66, 18, "url(#gOrange)"),
        mini_candle(308, 256, 56, 17, "url(#gGreen)"),
        # Music notes floating cheerfully
        music_note(86, 326, 17, MAGENTA),
        music_note(426, 324, 17, PEACOCK),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=146, shadow_ry=17)


def make_card_songs_travel() -> str:
    parts = [
        # Soft puffy steam clouds chugging from train funnel
        f'<circle cx="132" cy="116" r="22" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="166" cy="94" r="26" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="106" cy="148" r="16" fill="url(#gCream)" stroke="{INK}" stroke-width="5.5"/>',
        # Cute plump toy red/peacock-blue steam train engine (upper-left / center)
        # Chimney stack
        f'<path d="M116,174 L148,174 L144,218 L120,218 Z" fill="{HAIR}" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="110" y="164" width="44" height="14" rx="6" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>',
        # Steam dome
        f'<path d="M168,214 C168,188 202,188 202,214 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        # Red rounded boiler
        f'<rect x="92" y="214" width="144" height="72" rx="26" fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>',
        f'<rect x="148" y="216" width="16" height="68" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M108,228 L208,228", 5.5, 0.72),
        # Headlight nose
        f'<circle cx="90" cy="250" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        # Peacock-blue cab
        f'<rect x="206" y="156" width="98" height="130" rx="18" fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>',
        # Curved cab roof
        f'<rect x="194" y="142" width="122" height="22" rx="11" fill="url(#gRed)" stroke="{INK}" stroke-width="7.5"/>',
        # Cab window
        f'<rect x="228" y="176" width="54" height="44" rx="10" fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>',
        shine_path("M238,186 L252,186", 4.5, 0.8),
        # Cowcatcher bumper
        f'<path d="M98,284 L68,306 L112,306 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        # Chassis frame
        f'<rect x="90" y="280" width="218" height="18" rx="8" fill="{HAIR}" stroke="{INK}" stroke-width="6"/>',
        # Chunky spoked wheels
        f'<circle cx="132" cy="304" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="132" cy="304" r="9" fill="{RED}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="192" cy="304" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="192" cy="304" r="9" fill="{RED}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="264" cy="298" r="30" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>',
        f'<circle cx="264" cy="298" r="11" fill="{RED}" stroke="{INK}" stroke-width="4.5"/>',
        # Coupling rod
        f'<rect x="128" y="299" width="140" height="10" rx="5" fill="url(#gSteel)" stroke="{INK}" stroke-width="4.5"/>',
        # Little curved wooden rowboat floating on soft aqua wave ripples (front-right)
        # Water bed behind boat
        f'<path d="M198,378 Q232,360 266,378 T334,378 T402,378 T456,378 '
        f'L456,408 C456,418 446,422 430,422 L222,422 C204,422 198,414 198,402 Z" '
        f'fill="url(#gSky)" stroke="{INK}" stroke-width="7"/>',
        # Cute wooden oar peeking from rowboat
        f'<line x1="336" y1="354" x2="394" y2="306" stroke="{BROWN_DK}" stroke-width="11"/>',
        f'<line x1="336" y1="354" x2="394" y2="306" stroke="{BROWN_LT}" stroke-width="4.5"/>',
        f'<ellipse cx="398" cy="304" rx="16" ry="9" transform="rotate(-38 398 304)" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>',
        # Wooden rowboat hull
        f'<path d="M234,344 Q332,356 428,338 C422,382 384,398 332,398 C278,398 242,382 234,344 Z" '
        f'fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>',
        # Accent stripe along boat hull
        f'<path d="M244,362 Q332,374 418,358" fill="none" stroke="{MAGENTA}" stroke-width="7.5"/>',
        f'<path d="M236,344 Q332,356 426,338" fill="none" stroke="{CREAM}" stroke-width="5"/>',
        # Front foreground aqua wave crest overlapping boat bottom
        f'<path d="M188,396 Q220,378 254,396 T322,396 T390,396 T462,396 '
        f'C462,418 448,426 422,426 L214,426 C194,426 188,414 188,396 Z" '
        f'fill="{PEACOCK_LT}" stroke="{INK}" stroke-width="7"/>',
        shine_path("M214,404 Q236,396 254,404", 4.5, 0.75),
        shine_path("M350,404 Q372,396 390,404", 4.5, 0.75),
        # Cheerful floating music notes
        music_note(362, 128, 22, MAGENTA),
        double_note(426, 178, 16, PEACOCK),
        sparkle(312, 108, 13, MARIGOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=160, shadow_ry=16)


def make_card_songs_patriotic() -> str:
    # 12 tiny indigo chakra spokes/dots inside the wheel ring
    wheel_dots = "".join(
        f'<circle cx="{210 + math.cos(i * math.pi / 6) * 20:.1f}" '
        f'cy="{256 + math.sin(i * math.pi / 6) * 20:.1f}" r="2.7" fill="{INDIGO}"/>'
        for i in range(12)
    )
    parts = [
        # Soft radiant sun glow behind peacock feather & ribbon
        '<circle cx="290" cy="212" r="145" fill="url(#gGlow)" opacity="0.65"/>',
        # Flowing tricolour ribbon wave (graceful S-curve left-to-right)
        # Green bottom band
        f'<path d="M58,318 C132,268 232,336 334,274 L334,334 C232,396 132,328 58,378 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>',
        # Crisp white/cream middle band
        f'<path d="M58,258 C132,208 232,276 334,214 L334,274 C232,336 132,268 58,318 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>',
        # Saffron-orange top band
        f'<path d="M58,198 C132,148 232,216 334,154 L334,214 C232,276 132,208 58,258 Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="8"/>',
        # Gloss highlights on ribbon curve
        shine_path("M76,204 C132,172 192,206 250,196", 5.5, 0.7),
        shine_path("M76,326 C132,294 192,328 250,318", 5.0, 0.45),
        # Small indigo wheel ring of dots in white middle band
        f'<circle cx="210" cy="256" r="24" fill="none" stroke="{INDIGO}" stroke-width="5"/>',
        f'<circle cx="210" cy="256" r="6" fill="{INDIGO}"/>',
        wheel_dots,
        # Vibrant curved peacock feather beside ribbon (right side)
        '<g transform="rotate(18 358 240)">',
        # Outer green feathery plume fan
        f'<path d="M358,90 C422,94 452,162 436,228 C422,282 380,318 358,322 '
        f'C334,318 292,282 278,228 C262,162 294,94 358,90 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>',
        # Subtle feather barb notches inside
        f'<path d="M300,152 L322,168 M290,198 L314,208 M304,244 L328,248" stroke="{GREEN_DK}" stroke-width="4.5"/>',
        f'<path d="M416,152 L394,168 M426,198 L402,208 M412,244 L388,248" stroke="{GREEN_DK}" stroke-width="4.5"/>',
        # Golden inner eye ring
        f'<ellipse cx="358" cy="186" rx="48" ry="60" fill="url(#gGold)" stroke="{INK}" stroke-width="5.5"/>',
        # Peacock-blue oval vane
        f'<ellipse cx="358" cy="188" rx="34" ry="44" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        # Deep indigo heart-shaped core eye
        f'<path d="M358,216 C332,200 330,168 358,176 C386,168 384,200 358,216 Z" '
        f'fill="{INDIGO}" stroke="{INK}" stroke-width="4.5"/>',
        shine_path("M342,164 Q352,154 366,158", 4.5, 0.8),
        # Graceful curved shaft stem extending down
        f'<path d="M358,218 C356,288 354,366 346,408" fill="none" stroke="{CREAM}" stroke-width="11"/>',
        f'<path d="M358,218 C356,288 354,366 346,408" fill="none" stroke="{INK}" stroke-width="5"/>',
        "</g>",
        # Glowing sun sparkles
        sparkle(116, 128, 17, MARIGOLD),
        sparkle(254, 114, 13, GOLD),
        sparkle(428, 108, 15, ORANGE_LT),
        sparkle(136, 390, 12, GREEN_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=150, shadow_ry=16)


# ---------------------------------------------------------------------------
# 8-13. GAMES (6)
# ---------------------------------------------------------------------------

def make_card_games_cricket() -> str:
    parts = [
        # Neat green pitch tuft
        grass_tuft(256, 408, 250),
        # Three upright wooden cricket stumps + 2 bails
        f'<rect x="272" y="136" width="22" height="270" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="312" y="136" width="22" height="270" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="352" y="136" width="22" height="270" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        # Soft wood highlights on stumps
        shine_path("M280,158 L280,360", 3.5, 0.55),
        shine_path("M320,158 L320,360", 3.5, 0.55),
        shine_path("M360,158 L360,360", 3.5, 0.55),
        # Two wooden bails resting neatly atop stumps
        f'<rect x="276" y="118" width="44" height="16" rx="8" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        f'<rect x="326" y="118" width="44" height="16" rx="8" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        # Classic sturdy golden-wood cricket bat angled diagonally
        '<g transform="rotate(-24 176 286)">',
        # Bat handle rubber grip
        f'<rect x="158" y="68" width="32" height="118" rx="12" fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>',
        f'<path d="M160,94 L188,94 M160,114 L188,114 M160,134 L188,134 M160,154 L188,154" '
        f'stroke="{CREAM}" stroke-width="4.5" opacity="0.85"/>',
        # Handle cap knob
        f'<rect x="155" y="64" width="38" height="16" rx="8" fill="{MAGENTA}" stroke="{INK}" stroke-width="6"/>',
        # Shoulders + blade
        f'<path d="M158,180 L132,208 L132,394 C132,412 146,422 174,422 '
        f'C202,422 216,412 216,394 L216,208 L190,180 Z" '
        f'fill="url(#gWood)" stroke="{INK}" stroke-width="8.5"/>',
        # Center blade bevel spine ridge
        f'<path d="M174,188 L174,414" stroke="{BROWN_DK}" stroke-width="4" opacity="0.35"/>',
        # Bright festive sticker chevron band across bat (no text!)
        f'<path d="M136,246 L174,264 L212,246 L212,270 L174,288 L136,270 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M148,208 L148,376", 5.5, 0.55),
        "</g>",
        # Shiny red leather seam cricket ball
        f'<circle cx="332" cy="360" r="54" fill="url(#gRed)" stroke="{INK}" stroke-width="8.5"/>',
        # Cream double-stitched curved seam
        f'<path d="M286,336 C318,342 356,374 374,394" fill="none" stroke="{CREAM}" stroke-width="6"/>',
        f'<path d="M292,326 C324,332 362,364 380,384" fill="none" stroke="{CREAM}" stroke-width="3.5" stroke-dasharray="6,6"/>',
        f'<path d="M282,346 C314,352 352,384 370,404" fill="none" stroke="{CREAM}" stroke-width="3.5" stroke-dasharray="6,6"/>',
        shine_path("M302,326 Q318,314 338,318", 6.5, 0.78),
        # Subtle motion sparkle
        sparkle(418, 224, 15, MARIGOLD),
        sparkle(96, 178, 12, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=148, shadow_ry=14)


def make_card_games_board() -> str:
    parts = [
        # Tilted wooden carrom board corner showing pockets, coins, and striker
        '<g transform="rotate(-14 232 238)">',
        # Thick wooden outer frame
        f'<rect x="78" y="96" width="292" height="292" rx="28" fill="url(#gBrown)" stroke="{INK}" stroke-width="9"/>',
        # Cream smooth playing board surface
        f'<rect x="108" y="126" width="232" height="232" rx="14" fill="url(#gCream)" stroke="{INK}" stroke-width="6.5"/>',
        # 4 dark round corner pockets
        f'<circle cx="122" cy="140" r="19" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="326" cy="140" r="19" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="122" cy="344" r="19" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="326" cy="344" r="19" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        # Traditional carrom inner baseline borders (geometric, no text)
        f'<rect x="148" y="166" width="152" height="152" rx="12" fill="none" stroke="{RED}" stroke-width="4.5"/>',
        f'<circle cx="224" cy="242" r="44" fill="none" stroke="{INK}" stroke-width="4"/>',
        f'<circle cx="224" cy="242" r="22" fill="{RED}" opacity="0.22" stroke="{RED}" stroke-width="3.5"/>',
        # Diagonal pocket arrows
        f'<line x1="154" y1="172" x2="188" y2="206" stroke="{INK}" stroke-width="3.5"/>',
        f'<line x1="294" y1="172" x2="260" y2="206" stroke="{INK}" stroke-width="3.5"/>',
        f'<line x1="154" y1="312" x2="188" y2="278" stroke="{INK}" stroke-width="3.5"/>',
        # Black, cream-white & red queen carrom coins
        f'<circle cx="224" cy="242" r="15" fill="url(#gMagenta)" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="196" cy="232" r="15" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="252" cy="228" r="15" fill="url(#gMarigold)" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="238" cy="268" r="15" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="196" cy="262" r="15" fill="{WHITE}" stroke="{INK}" stroke-width="4.5"/>',
        # Large glossy peacock-blue striker coin at baseline
        f'<circle cx="224" cy="318" r="21" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="224" cy="318" r="11" fill="none" stroke="{CREAM}" stroke-width="3.5"/>',
        shine_path("M212,306 Q222,300 234,306", 3.5, 0.8),
        "</g>",
        # Cheerful tilted red/white rounded dice cube (foreground-right)
        '<g transform="rotate(14 378 338)">',
        f'<rect x="334" y="294" width="88" height="88" rx="18" fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M348,308 L404,308", 5.5, 0.55),
        # 5 crisp white pip dots
        f'<circle cx="356" cy="316" r="7.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>',
        f'<circle cx="400" cy="316" r="7.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>',
        f'<circle cx="378" cy="338" r="7.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>',
        f'<circle cx="356" cy="360" r="7.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>',
        f'<circle cx="400" cy="360" r="7.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>',
        "</g>",
        # Cute wooden chess pawn (foreground-left)
        f'<g transform="translate(116,326)">',
        f'<rect x="-32" y="54" width="64" height="22" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M-24,54 Q-12,18 -14,-6 L14,-6 Q12,18 24,54 Z" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="-20" y="-16" width="40" height="12" rx="6" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="0" cy="-36" r="24" fill="url(#gWood)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M-12,-46 Q-6,-54 4,-50", 4.5, 0.8),
        "</g>",
        sparkle(418, 128, 14, MARIGOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=156, shadow_ry=18)


def make_card_games_outdoor() -> str:
    parts = [
        # Wavy kite tail string adorned with 3 colorful ribbon bows
        f'<path d="M180,276 C144,314 198,354 148,390 C122,408 98,402 84,412" '
        f'fill="none" stroke="{INK}" stroke-width="5.5"/>',
        ribbon_bow(166, 314, 0.56, "url(#gPeacock)", 4.8),
        ribbon_bow(166, 366, 0.56, "url(#gGreen)", 4.8),
        ribbon_bow(112, 402, 0.52, "url(#gOrange)", 4.8),
        # Soaring marigold-and-magenta diamond kite (upper-left)
        '<g transform="rotate(-14 184 182)">',
        # Outer diamond body (4 alternating quadrants)
        f'<path d="M184,78 L272,182 L184,182 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M184,78 L96,182 L184,182 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M184,286 L272,182 L184,182 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M184,286 L96,182 L184,182 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>',
        # Bold outer diamond outline
        f'<path d="M184,78 L272,182 L184,286 L96,182 Z" fill="none" stroke="{INK}" stroke-width="8.5"/>',
        # Curved bamboo cross spar arc
        f'<path d="M98,182 Q184,142 270,182" fill="none" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="184" cy="182" r="9" fill="url(#gCream)" stroke="{INK}" stroke-width="4.5"/>',
        shine_path("M146,144 Q162,126 172,118", 5.5, 0.65),
        "</g>",
        # Bright peacock-blue badminton racket angled across right side
        '<g transform="rotate(32 346 250)">',
        # Racket strings grid inside oval head
        f'<ellipse cx="346" cy="182" rx="64" ry="82" fill="{CREAM}" opacity="0.65"/>',
        "".join(
            f'<line x1="{304 + i * 21}" y1="112" x2="{304 + i * 21}" y2="252" stroke="{STEEL_DK}" stroke-width="3.2"/>'
            for i in range(5)
        ),
        "".join(
            f'<line x1="288" y1="{132 + i * 24}" x2="404" y2="{132 + i * 24}" stroke="{STEEL_DK}" stroke-width="3.2"/>'
            for i in range(5)
        ),
        # Thick peacock-blue oval rim
        f'<ellipse cx="346" cy="182" rx="64" ry="82" fill="none" stroke="{PEACOCK}" stroke-width="15"/>',
        f'<ellipse cx="346" cy="182" rx="71" ry="89" fill="none" stroke="{INK}" stroke-width="6.5"/>',
        f'<ellipse cx="346" cy="182" rx="57" ry="75" fill="none" stroke="{INK}" stroke-width="5"/>',
        # T-joint + shaft
        f'<rect x="339" y="264" width="14" height="72" rx="5" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6"/>',
        # Magenta wrapped grip handle
        f'<rect x="330" y="330" width="32" height="84" rx="10" fill="url(#gMagenta)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M332,350 L360,342 M332,370 L360,362 M332,390 L360,382" stroke="{CREAM}" stroke-width="4" opacity="0.75"/>',
        "</g>",
        # Feathered white shuttlecock (lower-center clear of racket grip)
        '<g transform="translate(-52,18) rotate(-26 338 354)">',
        # Fanned white feathers
        f'<path d="M318,348 L292,282 Q314,274 338,284 Q362,274 384,282 L358,348 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="7"/>',
        f'<line x1="322" y1="342" x2="314" y2="282" stroke="{INK}" stroke-width="4"/>',
        f'<line x1="338" y1="342" x2="338" y2="284" stroke="{INK}" stroke-width="4"/>',
        f'<line x1="354" y1="342" x2="362" y2="282" stroke="{INK}" stroke-width="4"/>',
        # Ribbon collar band across feathers
        f'<path d="M308,322 L368,322" stroke="{MAGENTA}" stroke-width="8"/>',
        # Rounded red cork base
        f'<path d="M316,346 C314,378 362,378 360,346 Z" fill="url(#gRed)" stroke="{INK}" stroke-width="7"/>',
        shine_path("M326,356 Q336,364 348,358", 4.0, 0.7),
        "</g>",
        sparkle(420, 108, 14, MARIGOLD),
        sparkle(82, 232, 12, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=426, shadow_rx=144, shadow_ry=15)


def make_card_games_ball() -> str:
    parts = [
        # Soft back sparkle glow
        '<circle cx="256" cy="240" r="145" fill="url(#gGlow)" opacity="0.45"/>',
        # 1. Classic black-and-white paneled soccer football (top-left)
        f'<circle cx="176" cy="186" r="88" fill="url(#gCream)" stroke="{INK}" stroke-width="9"/>',
        # Connecting seam lines
        f'<line x1="176" y1="158" x2="176" y2="98" stroke="{INK}" stroke-width="5.5"/>',
        f'<line x1="146" y1="178" x2="96" y2="154" stroke="{INK}" stroke-width="5.5"/>',
        f'<line x1="206" y1="178" x2="256" y2="154" stroke="{INK}" stroke-width="5.5"/>',
        f'<line x1="156" y1="210" x2="120" y2="256" stroke="{INK}" stroke-width="5.5"/>',
        f'<line x1="196" y1="210" x2="232" y2="256" stroke="{INK}" stroke-width="5.5"/>',
        # Central dark pentagon
        f'<polygon points="176,154 206,176 194,210 158,210 146,176" fill="{HAIR}" stroke="{INK}" stroke-width="5"/>',
        # Outer partial dark pentagon edge patches
        f'<path d="M150,104 L176,118 L202,104 Q176,94 150,104 Z" fill="{HAIR}"/>',
        f'<path d="M90,178 L112,158 L102,134 Q86,154 90,178 Z" fill="{HAIR}"/>',
        f'<path d="M262,178 L240,158 L250,134 Q266,154 262,178 Z" fill="{HAIR}"/>',
        f'<path d="M114,248 L142,248 L138,266 Q122,262 114,248 Z" fill="{HAIR}"/>',
        shine_path("M126,136 Q142,118 164,114", 6.5, 0.78),
        # 2. Bright orange curved-seam basketball (right-middle)
        f'<circle cx="332" cy="242" r="94" fill="url(#gOrange)" stroke="{INK}" stroke-width="9"/>',
        f'<path d="M238,242 L426,242" fill="none" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M332,148 L332,336" fill="none" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M266,176 Q312,242 266,308" fill="none" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M398,176 Q352,242 398,308" fill="none" stroke="{INK}" stroke-width="6"/>',
        shine_path("M282,178 Q304,162 328,162", 7.0, 0.7),
        # 3. Sunny yellow curved-seam tennis ball (front-left/bottom)
        f'<circle cx="196" cy="336" r="66" fill="{TENNIS_YELLOW}" stroke="{INK}" stroke-width="8.5"/>',
        f'<circle cx="182" cy="322" r="46" fill="{TENNIS_LT}" opacity="0.5"/>',
        f'<path d="M138,304 C172,306 184,364 148,378" fill="none" stroke="{WHITE}" stroke-width="8.5"/>',
        f'<path d="M138,304 C172,306 184,364 148,378" fill="none" stroke="{INK}" stroke-width="3.2"/>',
        f'<path d="M254,304 C220,306 208,364 244,378" fill="none" stroke="{WHITE}" stroke-width="8.5"/>',
        f'<path d="M254,304 C220,306 208,364 244,378" fill="none" stroke="{INK}" stroke-width="3.2"/>',
        shine_path("M158,298 Q174,284 198,284", 5.5, 0.8),
        # Playful sparkles
        sparkle(386, 114, 15, MARIGOLD),
        sparkle(88, 304, 13, PEACOCK_LT),
        sparkle(354, 378, 12, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=414, shadow_rx=162, shadow_ry=18)


def make_card_games_race() -> str:
    # Crisp waving 4x3 checkered flag polygons
    flag_cells = []
    cols, rows = 4, 3
    x0, y0, cw, ch = 266, 98, 34, 29
    for r in range(rows):
        for c in range(cols):
            fill = HAIR if (r + c) % 2 == 0 else WHITE
            # Subtle sine wave lift
            dy_l = math.sin(c * 0.9) * 8.0
            dy_r = math.sin((c + 1) * 0.9) * 8.0
            x1, x2 = x0 + c * cw, x0 + (c + 1) * cw
            y_tl, y_tr = y0 + r * ch + dy_l, y0 + r * ch + dy_r
            y_bl, y_br = y_tl + ch, y_tr + ch
            flag_cells.append(
                f'<polygon points="{x1:.1f},{y_tl:.1f} {x2:.1f},{y_tr:.1f} {x2:.1f},{y_br:.1f} {x1:.1f},{y_bl:.1f}" '
                f'fill="{fill}" stroke="{INK}" stroke-width="2.5"/>'
            )

    parts = [
        # Fluttering checkered finish flag on wooden pole (right-back)
        f'<line x1="264" y1="78" x2="264" y2="394" stroke="{BROWN_DK}" stroke-width="18"/>',
        f'<line x1="264" y1="78" x2="264" y2="394" stroke="url(#gWood)" stroke-width="9"/>',
        "".join(flag_cells),
        f'<path d="M266,98 Q300,114 334,98 T402,94 L402,182 Q368,196 334,182 T266,186 Z" '
        f'fill="none" stroke="{INK}" stroke-width="7.5"/>',
        # Gold ball finial
        f'<circle cx="264" cy="76" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        # Cute tied golden burlap sack (left)
        # Ruffled sack top
        f'<path d="M126,188 Q106,158 134,148 Q154,162 162,142 Q182,162 204,148 Q226,162 204,190 Z" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>',
        # Plump rounded sack belly
        f'<path d="M128,194 C86,232 68,320 94,376 C112,408 218,408 236,376 '
        f'C262,320 244,232 202,194 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>',
        # Cute stitched burlap patch
        f'<rect x="116" y="294" width="46" height="40" rx="8" transform="rotate(-10 139 314)" '
        f'fill="{BROWN_LT}" stroke="{INK}" stroke-width="4.5"/>',
        f'<path d="M114,296 L122,302 M162,288 L156,296" stroke="{CREAM}" stroke-width="3.5"/>',
        # Rope tie hugging gathered neck
        f'<path d="M120,192 Q165,212 210,192" fill="none" stroke="{RED}" stroke-width="14"/>',
        f'<path d="M120,192 Q165,212 210,192" fill="none" stroke="{INK}" stroke-width="4.5"/>',
        f'<path d="M196,196 Q220,218 228,236" fill="none" stroke="{RED}" stroke-width="7"/>',
        shine_path("M108,266 C100,296 102,334 114,358", 6.5, 0.55),
        # Playful tilted wooden race spoon balancing glossy yellow lemon (front-right)
        '<g transform="rotate(-12 346 320)">',
        # Spoon handle
        f'<path d="M240,342 L352,326 L352,348 L242,362 C230,362 228,342 240,342 Z" '
        f'fill="url(#gWood)" stroke="{INK}" stroke-width="7.5"/>',
        # Spoon bowl cradling lemon
        f'<ellipse cx="386" cy="336" rx="52" ry="26" fill="url(#gWood)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="386" cy="332" rx="38" ry="15" fill="{BROWN_DK}" opacity="0.28"/>',
        # Glossy plump yellow lemon sitting inside spoon bowl
        f'<path d="M342,306 C348,268 418,264 428,302 C434,306 440,310 434,316 '
        f'C424,338 352,342 340,318 C332,312 336,308 342,306 Z" '
        f'fill="url(#gGold)" stroke="{INK}" stroke-width="7.5"/>',
        # Tiny green lemon leaf
        f'<path d="M402,272 C412,248 438,248 432,270 C424,282 410,280 402,272 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M362,286 Q386,274 406,284", 5.5, 0.85),
        "</g>",
        sparkle(96, 128, 13, PEACOCK_LT),
        sparkle(424, 214, 14, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=414, shadow_rx=162, shadow_ry=18)


def make_card_games_traditional() -> str:
    # 5 stacked flat rounded lagori stones (graduated pyramid)
    stones = [
        (366, 376, 56, 18, "url(#gOrange)"),
        (364, 344, 48, 17, "url(#gPeacock)"),
        (368, 314, 42, 16, "url(#gMarigold)"),
        (365, 286, 35, 15, "url(#gMagenta)"),
        (367, 260, 28, 14, "url(#gGreen)"),
    ]
    stone_svg = "".join(
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" stroke="{INK}" stroke-width="7"/>'
        f'<path d="M{cx - rx * 0.55:.1f},{cy - ry * 0.35:.1f} Q{cx:.1f},{cy - ry * 0.65:.1f} {cx + rx * 0.35:.1f},{cy - ry * 0.35:.1f}" '
        f'fill="none" stroke="{WHITE}" stroke-width="4" opacity="0.55"/>'
        for cx, cy, rx, ry, col in stones
    )

    parts = [
        # Curled cream string wrapping playfully beside lattoo spinning top
        f'<path d="M174,348 C218,378 272,336 254,284 C236,232 292,208 264,160" '
        f'fill="none" stroke="{INK}" stroke-width="11"/>',
        f'<path d="M174,348 C218,378 272,336 254,284 C236,232 292,208 264,160" '
        f'fill="none" stroke="{CREAM}" stroke-width="5.5"/>',
        # Vibrant Indian wooden spinning top (lattoo) tilted joyfully
        '<g transform="rotate(-14 166 232)">',
        # Steel bottom spinning peg
        f'<path d="M154,316 L166,356 L178,316 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="6.5"/>',
        # Wooden pear-shaped spinning body
        f'<path d="M98,196 C98,144 234,144 234,196 C234,254 198,304 166,320 C134,304 98,254 98,196 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>',
        # Colorful painted stripes wrapping around body
        f'<path d="M100,192 Q166,220 232,192 L228,220 Q166,248 104,220 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>',
        f'<path d="M110,242 Q166,268 222,242 L212,268 Q166,290 120,268 Z" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        f'<path d="M128,284 Q166,302 204,284 L190,304 Q166,314 142,304 Z" fill="url(#gGreen)" stroke="{INK}" stroke-width="4.5"/>',
        # Top cap & knob
        f'<ellipse cx="166" cy="176" rx="48" ry="18" fill="url(#gOrange)" stroke="{INK}" stroke-width="6"/>',
        f'<rect x="150" y="132" width="32" height="32" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="6.5"/>',
        f'<circle cx="166" cy="126" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        shine_path("M120,178 C116,204 122,238 134,264", 6.0, 0.7),
        "</g>",
        # Stacked lagori stones (right side)
        stone_svg,
        # 4 glossy glass marbles (kanche) grouped near front-bottom
        # Marble 1 (Peacock)
        f'<circle cx="102" cy="368" r="24" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M88,374 Q104,352 118,370" fill="none" stroke="{CREAM}" stroke-width="5" opacity="0.8"/>',
        f'<circle cx="94" cy="358" r="5" fill="{WHITE}" opacity="0.9"/>',
        # Marble 2 (Green)
        f'<circle cx="148" cy="390" r="23" fill="url(#gGreen)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M134,394 Q150,374 162,394" fill="none" stroke="{MARIGOLD_LT}" stroke-width="5" opacity="0.85"/>',
        f'<circle cx="140" cy="380" r="4.5" fill="{WHITE}" opacity="0.9"/>',
        # Marble 3 (Orange)
        f'<circle cx="228" cy="382" r="24" fill="url(#gOrange)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M214,388 Q228,366 242,386" fill="none" stroke="{WHITE}" stroke-width="5" opacity="0.8"/>',
        f'<circle cx="220" cy="372" r="5" fill="{WHITE}" opacity="0.9"/>',
        # Marble 4 (Magenta)
        f'<circle cx="276" cy="394" r="22" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M262,398 Q276,380 290,398" fill="none" stroke="{SKY_LT}" stroke-width="5" opacity="0.85"/>',
        f'<circle cx="268" cy="384" r="4.5" fill="{WHITE}" opacity="0.9"/>',
        sparkle(366, 178, 15, MARIGOLD),
        sparkle(292, 118, 12, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=420, shadow_rx=162, shadow_ry=17)


# ---------------------------------------------------------------------------
# 14-16. GHAR / FAMILY MOMENTS (3)
# ---------------------------------------------------------------------------

def make_card_ghar_family() -> str:
    parts = [
        # Two dangling festive marigold buds hanging from top curve
        f'<path d="M72,58 Q74,122 82,168" fill="none" stroke="{GREEN_DK}" stroke-width="6"/>',
        f'<path d="M440,58 Q438,120 430,166" fill="none" stroke="{GREEN_DK}" stroke-width="6"/>',
        f'<path d="M76,94 C56,86 52,104 72,108" fill="url(#gGreen)" stroke="{INK}" stroke-width="4.5"/>',
        f'<path d="M436,92 C456,84 460,102 440,106" fill="url(#gGreen)" stroke="{INK}" stroke-width="4.5"/>',
        marigold_flower(82, 168, 22, MARIGOLD, ORANGE),
        marigold_flower(430, 166, 22, ORANGE, MARIGOLD),
        # Warm cozy smiling pair of rounded spectacles (upper center)
        '<g transform="rotate(-6 256 152)">',
        # Temple arms tucked softly behind
        f'<path d="M138,142 L116,118 M374,142 L396,118" fill="none" stroke="{BROWN_DK}" stroke-width="8"/>',
        # Nose bridge
        f'<path d="M234,154 Q256,136 278,154" fill="none" stroke="{INK}" stroke-width="9"/>',
        # Left & right lenses
        f'<circle cx="188" cy="154" r="46" fill="url(#gSky)" stroke="{BROWN_DK}" stroke-width="14"/>',
        f'<circle cx="188" cy="154" r="46" fill="none" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="324" cy="154" r="46" fill="url(#gSky)" stroke="{BROWN_DK}" stroke-width="14"/>',
        f'<circle cx="324" cy="154" r="46" fill="none" stroke="{INK}" stroke-width="6"/>',
        # Cute joyful lens sparkle reflections
        shine_path("M162,134 Q174,122 192,124", 6.0, 0.85),
        shine_path("M298,134 Q310,122 328,124", 6.0, 0.85),
        # Little warm smile under bridge
        f'<path d="M236,192 Q256,210 276,192" fill="none" stroke="{INK}" stroke-width="5.5"/>',
        "</g>",
        # Cute baby milk feeding bottle (left-bottom)
        '<g transform="rotate(-14 146 318)">',
        # Soft golden nipple
        f'<path d="M130,224 C130,196 162,196 162,224 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>',
        # Bottle teal screw cap ring
        f'<rect x="116" y="220" width="60" height="24" rx="9" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>',
        # Plump rounded glass body
        f'<rect x="108" y="242" width="76" height="148" rx="28" fill="{SKY_LT}" stroke="{INK}" stroke-width="8"/>',
        # Warm milk level inside
        f'<path d="M112,298 Q132,290 146,298 T180,298 L180,362 C180,378 168,386 146,386 C124,386 112,378 112,362 Z" '
        f'fill="url(#gCream)"/>',
        # Measurement ticks (no numbers!)
        f'<line x1="120" y1="274" x2="136" y2="274" stroke="{PEACOCK_DK}" stroke-width="4.5"/>',
        f'<line x1="120" y1="294" x2="132" y2="294" stroke="{PEACOCK_DK}" stroke-width="4.5"/>',
        f'<line x1="120" y1="314" x2="136" y2="314" stroke="{PEACOCK_DK}" stroke-width="4.5"/>',
        f'<line x1="120" y1="334" x2="132" y2="334" stroke="{PEACOCK_DK}" stroke-width="4.5"/>',
        shine_path("M166,262 L166,356", 6.0, 0.85),
        "</g>",
        # Charming vintage selfie camera with magenta strap (right-bottom)
        # Loopy magenta neck strap
        f'<path d="M236,304 C202,258 242,216 292,238 C326,252 380,234 402,286" '
        f'fill="none" stroke="{INK}" stroke-width="17"/>',
        f'<path d="M236,304 C202,258 242,216 292,238 C326,252 380,234 402,286" '
        f'fill="none" stroke="url(#gMagenta)" stroke-width="9"/>',
        '<g transform="rotate(8 326 332)">',
        # Shutter button + flash hump
        f'<rect x="260" y="262" width="30" height="18" rx="6" fill="url(#gRed)" stroke="{INK}" stroke-width="6"/>',
        f'<rect x="330" y="256" width="52" height="24" rx="8" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        # Plump rounded vintage camera body
        f'<rect x="234" y="274" width="184" height="118" rx="26" fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>',
        # Bright marigold accent band across middle
        f'<rect x="238" y="308" width="176" height="52" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>',
        # Glossy camera glass lens
        f'<circle cx="326" cy="334" r="40" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="326" cy="334" r="27" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="326" cy="334" r="13" fill="{HAIR}"/>',
        f'<circle cx="316" cy="322" r="6" fill="{WHITE}" opacity="0.9"/>',
        # Flash jewel dot
        f'<circle cx="386" cy="294" r="8" fill="{SKY_LT}" stroke="{INK}" stroke-width="4"/>',
        "</g>",
        heart(256, 260, 14, MAGENTA),
        sparkle(426, 232, 13, MARIGOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=420, shadow_rx=160, shadow_ry=18)


def _snowflake(cx: float, cy: float, r: float = 42.0) -> str:
    arms = []
    for i in range(6):
        ang = math.radians(i * 60.0)
        ex, ey = cx + math.cos(ang) * r, cy + math.sin(ang) * r
        mx, my = cx + math.cos(ang) * r * 0.62, cy + math.sin(ang) * r * 0.62
        b1x, b1y = mx + math.cos(ang + 0.85) * r * 0.28, my + math.sin(ang + 0.85) * r * 0.28
        b2x, b2y = mx + math.cos(ang - 0.85) * r * 0.28, my + math.sin(ang - 0.85) * r * 0.28
        arms.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="11"/>')
        arms.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{b1x:.1f}" y2="{b1y:.1f}" stroke="{INK}" stroke-width="8"/>')
        arms.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{b2x:.1f}" y2="{b2y:.1f}" stroke="{INK}" stroke-width="8"/>')
    for i in range(6):
        ang = math.radians(i * 60.0)
        ex, ey = cx + math.cos(ang) * r, cy + math.sin(ang) * r
        mx, my = cx + math.cos(ang) * r * 0.62, cy + math.sin(ang) * r * 0.62
        b1x, b1y = mx + math.cos(ang + 0.85) * r * 0.28, my + math.sin(ang + 0.85) * r * 0.28
        b2x, b2y = mx + math.cos(ang - 0.85) * r * 0.28, my + math.sin(ang - 0.85) * r * 0.28
        arms.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{SKY}" stroke-width="5.5"/>')
        arms.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{b1x:.1f}" y2="{b1y:.1f}" stroke="{SKY_LT}" stroke-width="3.8"/>')
        arms.append(f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{b2x:.1f}" y2="{b2y:.1f}" stroke="{SKY_LT}" stroke-width="3.8"/>')
    arms.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="{SKY_LT}" stroke="{INK}" stroke-width="4.5"/>')
    return "".join(arms)


def make_card_ghar_drama() -> str:
    parts = [
        # Warm glowing halo puff around candle flame
        '<circle cx="242" cy="148" r="112" fill="url(#gGlow)"/>',
        # Brass saucer candle holder base
        f'<ellipse cx="242" cy="392" rx="68" ry="18" fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>',
        # Cream candle pillar body with melted wax drips
        f'<rect x="206" y="216" width="72" height="174" rx="16" fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>',
        f'<path d="M206,230 C216,258 228,256 232,238 C238,274 256,274 260,240 C266,256 276,248 278,228" '
        f'fill="#FFFDF5" stroke="{INK}" stroke-width="5"/>',
        shine_path("M222,268 L222,360", 6.0, 0.7),
        # Wick & big bright warm flame puff
        f'<line x1="242" y1="216" x2="242" y2="196" stroke="{INK}" stroke-width="5"/>',
        f'<path d="M242,84 C276,128 280,174 242,196 C204,174 208,128 242,84 Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="7.5"/>',
        f'<path d="M242,118 C260,144 262,172 242,186 C222,172 224,144 242,118 Z" fill="url(#gGold)"/>',
        f'<path d="M242,148 C252,162 252,176 242,182 C232,176 232,162 242,148 Z" fill="#FFF7C4"/>',
        # Bright plump red chili pepper (left side)
        '<g transform="rotate(-18 118 282)">',
        # Curly green chili stem
        f'<path d="M118,214 C118,186 102,174 88,182" fill="none" stroke="{GREEN_DK}" stroke-width="9"/>',
        # Plump curved red chili body
        f'<path d="M104,222 C134,210 158,236 146,288 C134,340 100,378 72,374 '
        f'C84,352 94,322 92,282 C90,250 86,230 104,222 Z" '
        f'fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>',
        # Green calyx cap
        f'<path d="M88,224 Q118,202 146,222 Q126,238 114,228 Q102,240 88,224 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="6"/>',
        shine_path("M126,246 C128,274 118,308 104,332", 6.0, 0.72),
        "</g>",
        # Crisp sky-blue snowflake icon (upper-right)
        _snowflake(390, 146, 46.0),
        # Playful tiny shy leaf-green gecko/lizard peeking playfully (right-bottom)
        '<g transform="translate(342,330)">',
        # Curled tail swooping happily
        f'<path d="M52,32 C84,38 96,10 78,-12 C66,-26 52,-14 60,-2" '
        f'fill="none" stroke="{GREEN_DK}" stroke-width="18"/>',
        f'<path d="M52,32 C84,38 96,10 78,-12 C66,-26 52,-14 60,-2" '
        f'fill="none" stroke="url(#gGreen)" stroke-width="10"/>',
        # Tiny gecko feet
        f'<path d="M10,36 L4,54 M-4,52 L8,58 M12,52 L16,58" stroke="{GREEN_DK}" stroke-width="6"/>',
        f'<path d="M40,36 L42,54 M34,54 L46,56 M48,50 L54,54" stroke="{GREEN_DK}" stroke-width="6"/>',
        # Plump rounded gecko body
        f'<path d="M-28,6 C-6,-18 46,-14 62,16 C70,34 46,48 16,44 C-6,42 -22,30 -28,6 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="7.5"/>',
        # Lighter playful spots
        f'<circle cx="18" cy="14" r="6" fill="{GREEN_LT}"/>',
        f'<circle cx="38" cy="20" r="5" fill="{GREEN_LT}"/>',
        # Cute rounded peeking head
        f'<circle cx="-26" cy="-4" r="28" fill="url(#gGreen)" stroke="{INK}" stroke-width="7.5"/>',
        # Shy big eyes looking toward candle
        f'<circle cx="-36" cy="-10" r="6.5" fill="{INK}"/>',
        f'<circle cx="-38" cy="-12" r="2.2" fill="{WHITE}"/>',
        f'<circle cx="-18" cy="-10" r="6.5" fill="{INK}"/>',
        f'<circle cx="-20" cy="-12" r="2.2" fill="{WHITE}"/>',
        f'<ellipse cx="-42" cy="4" rx="7" ry="4.5" fill="{BLUSH}" opacity="0.65"/>',
        f'<ellipse cx="-12" cy="4" rx="7" ry="4.5" fill="{BLUSH}" opacity="0.65"/>',
        f'<path d="M-32,6 Q-26,12 -20,6" fill="none" stroke="{INK}" stroke-width="4"/>',
        "</g>",
        sparkle(136, 134, 14, MARIGOLD),
        sparkle(312, 198, 11, SKY),
    ]
    return wrap_svg("".join(parts), shadow_y=414, shadow_rx=158, shadow_ry=18)


def make_card_ghar_outing() -> str:
    parts = [
        # Neatly wrapped rani-magenta gift box tied with golden bow (right side)
        '<g transform="translate(12,0)">',
        f'<rect x="330" y="294" width="118" height="106" rx="16" fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>',
        # Vertical gold ribbon band
        f'<rect x="376" y="294" width="26" height="106" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>',
        # Gift box lid
        f'<rect x="318" y="274" width="142" height="32" rx="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>',
        f'<rect x="376" y="274" width="26" height="32" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M334,284 L362,284", 4.5, 0.7),
        # Golden bow on gift box
        ribbon_bow(389, 266, 0.88, "url(#gGold)", 5.5),
        "</g>",
        # Cheerful plump peacock-blue retro Indian scooter (facing right)
        # Cute side mirror peeking above handlebars
        f'<line x1="254" y1="176" x2="246" y2="144" stroke="{INK}" stroke-width="6.5"/>',
        f'<ellipse cx="244" cy="138" rx="14" ry="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="5.5"/>',
        # Handlebars stem + grip
        f'<rect x="248" y="168" width="28" height="28" rx="8" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>',
        f'<path d="M232,176 L266,176" stroke="{HAIR}" stroke-width="14"/>',
        # Headlight round housing
        f'<circle cx="282" cy="186" r="22" fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>',
        f'<ellipse cx="290" cy="186" rx="12" ry="17" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>',
        # Soft yellow headlight beam puff
        f'<path d="M304,174 L334,162 L334,210 L304,198 Z" fill="{MARIGOLD_LT}" opacity="0.4"/>',
        # Chunky rear wheel
        f'<circle cx="132" cy="368" r="40" fill="{HAIR}" stroke="{INK}" stroke-width="7.5"/>',
        f'<circle cx="132" cy="368" r="21" fill="url(#gSteel)" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="132" cy="368" r="8" fill="url(#gGold)"/>',
        # Chunky front wheel
        f'<circle cx="294" cy="368" r="40" fill="{HAIR}" stroke="{INK}" stroke-width="7.5"/>',
        f'<circle cx="294" cy="368" r="21" fill="url(#gSteel)" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="294" cy="368" r="8" fill="url(#gGold)"/>',
        # Scooter chassis: rear curved cowling + footboard + curved front apron
        f'<path d="M74,316 C74,254 148,244 198,274 L214,344 L256,344 '
        f'C244,290 250,224 274,202 L298,202 C314,258 314,306 310,334 '
        f'L264,334 C258,360 248,370 226,370 L176,370 C172,324 102,324 98,370 '
        f'L80,362 C70,352 74,332 74,316 Z" fill="url(#gPeacock)" stroke="{INK}" stroke-width="8.5"/>',
        # Front wheel mudguard fender
        f'<path d="M254,346 C258,308 318,302 332,340 C320,354 278,358 254,346 Z" '
        f'fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>',
        # Classic retro white/cream trim stripe on side cowling
        f'<path d="M98,298 Q144,282 182,298" fill="none" stroke="{MARIGOLD}" stroke-width="9"/>',
        shine_path("M264,226 C260,256 260,280 264,298", 5.5, 0.72),
        # Cushioned brown retro seat
        f'<path d="M98,252 C98,230 198,226 204,250 C208,266 196,272 150,272 C108,272 98,264 98,252 Z" '
        f'fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M116,240 Q150,234 182,240", 4.5, 0.55),
        # Little rear tail light & playful breeze lines
        f'<circle cx="74" cy="296" r="10" fill="url(#gRed)" stroke="{INK}" stroke-width="5"/>',
        f'<line x1="48" y1="296" x2="62" y2="296" stroke="{PEACOCK_LT}" stroke-width="5.5"/>',
        f'<line x1="44" y1="320" x2="60" y2="320" stroke="{MARIGOLD}" stroke-width="5.5"/>',
        sparkle(136, 152, 14, MARIGOLD),
        sparkle(412, 180, 12, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=412, shadow_rx=168, shadow_ry=17)


# ---------------------------------------------------------------------------
# 17-22. JOBS / WHO AM I? (6)
# ---------------------------------------------------------------------------

def make_card_jobs_helpers() -> str:
    parts = [
        # Golden builder hard hat (upper-right)
        '<g transform="translate(0,-12) rotate(10 342 184)">',
        f'<path d="M262,216 C262,130 422,130 422,216 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="8.5"/>',
        # Central reinforcing dome ridge
        f'<path d="M326,136 C322,162 322,190 326,216 M358,136 C362,162 362,190 358,216" '
        f'fill="none" stroke="{MARIGOLD_DK}" stroke-width="6"/>',
        f'<path d="M328,136 C334,126 350,126 356,136" fill="none" stroke="{INK}" stroke-width="6"/>',
        # Hard hat curved brim
        f'<path d="M244,218 Q342,202 440,218 C444,232 426,238 342,232 C258,238 240,232 244,218 Z" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M282,184 Q298,158 318,156", 6.5, 0.8),
        "</g>",
        # Shiny red firefighter helmet with golden shield crest (upper-left)
        '<g transform="translate(0,-12) rotate(-10 176 206)">',
        # Sweeping rear protective brim
        f'<path d="M74,230 C92,204 252,198 282,226 C296,240 278,258 246,248 C184,230 120,256 84,248 C68,244 68,236 74,230 Z" '
        f'fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>',
        # Helmet dome
        f'<path d="M100,224 C100,128 252,128 252,224 Z" fill="url(#gRed)" stroke="{INK}" stroke-width="8.5"/>',
        # Central ridge crest
        f'<path d="M164,132 C164,120 188,120 188,132 L188,162 L164,162 Z" fill="{RED_DK}" stroke="{INK}" stroke-width="6"/>',
        # Golden front shield crest (no text/numbers!)
        f'<path d="M176,154 L204,166 L196,204 L176,216 L156,204 L148,166 Z" '
        f'fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="176" cy="184" r="9" fill="{RED}" stroke="{INK}" stroke-width="3.5"/>',
        shine_path("M118,190 Q128,166 146,162", 6.0, 0.78),
        "</g>",
        # Friendly rounded doctor's stethoscope coiled neatly across foreground
        # Coiled tubing
        f'<path d="M174,284 C118,284 96,368 168,392 C232,414 298,386 300,324 '
        f'C302,272 252,258 214,268 C178,278 176,348 242,364 C298,378 362,364 388,334" '
        f'fill="none" stroke="{INK}" stroke-width="20"/>',
        f'<path d="M174,284 C118,284 96,368 168,392 C232,414 298,386 300,324 '
        f'C302,272 252,258 214,268 C178,278 176,348 242,364 C298,378 362,364 388,334" '
        f'fill="none" stroke="url(#gPeacock)" stroke-width="10.5"/>',
        # Shiny steel headset arms & dark ear tips
        f'<path d="M174,284 C174,252 156,246 156,246 M174,284 C194,252 212,246 212,246" '
        f'fill="none" stroke="{INK}" stroke-width="13"/>',
        f'<path d="M174,284 C174,252 156,246 156,246 M174,284 C194,252 212,246 212,246" '
        f'fill="none" stroke="{STEEL}" stroke-width="6"/>',
        f'<circle cx="154" cy="244" r="9.5" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="214" cy="244" r="9.5" fill="{HAIR}" stroke="{INK}" stroke-width="4.5"/>',
        # Circular steel chest piece bell with inner teal ring
        f'<circle cx="394" cy="322" r="34" fill="url(#gSteel)" stroke="{INK}" stroke-width="7.5"/>',
        f'<circle cx="394" cy="322" r="20" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="394" cy="322" r="7" fill="{WHITE}" opacity="0.85"/>',
        # Tiny sparkles
        sparkle(424, 126, 16, MARIGOLD),
        sparkle(98, 124, 13, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=156, shadow_ry=17)


def make_card_jobs_street() -> str:
    parts = [
        # Classic shiny steel Indian milkman can (doodh) (back-right)
        # Twin side curved handles
        f'<path d="M294,200 C272,200 272,238 294,238" fill="none" stroke="{INK}" stroke-width="11"/>',
        f'<path d="M294,200 C272,200 272,238 294,238" fill="none" stroke="{STEEL}" stroke-width="5"/>',
        f'<path d="M398,200 C420,200 420,238 398,238" fill="none" stroke="{INK}" stroke-width="11"/>',
        f'<path d="M398,200 C420,200 420,238 398,238" fill="none" stroke="{STEEL}" stroke-width="5"/>',
        # Milk can tall cylindrical body + shoulder
        f'<path d="M290,224 L310,162 L382,162 L402,224 L402,380 C402,396 388,404 346,404 '
        f'C304,404 290,396 290,380 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="8"/>',
        # Neck collar + snug dome lid + top handle
        f'<rect x="304" y="144" width="84" height="22" rx="8" fill="{STEEL_LT}" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M312,144 C312,118 380,118 380,144 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M332,124 C332,102 360,102 360,124" fill="none" stroke="{INK}" stroke-width="6.5"/>',
        # Horizontal raised stainless steel rings
        f'<line x1="292" y1="226" x2="400" y2="226" stroke="{INK}" stroke-width="5.5"/>',
        f'<line x1="292" y1="364" x2="400" y2="364" stroke="{INK}" stroke-width="5"/>',
        shine_path("M314,242 L314,352", 9.0, 0.8),
        # Cute striped ice-cream scoop cone (far-right front)
        '<g transform="translate(12,6) rotate(14 402 316)">',
        f'<path d="M372,296 L432,296 L402,406 Z" fill="url(#gWood)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M380,322 L424,322 M388,348 L416,348 M395,374 L409,374" stroke="{BROWN_DK}" stroke-width="4"/>',
        # Two plump glossy scoops
        f'<circle cx="402" cy="280" r="32" fill="url(#gCream)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="402" cy="242" r="28" fill="url(#gMagenta)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="402" cy="212" r="9" fill="url(#gRed)" stroke="{INK}" stroke-width="4.5"/>',
        shine_path("M388,236 Q394,224 406,226", 4.5, 0.78),
        "</g>",
        # Colorful woven wicker basket overflowing with plump veggies (left)
        # Leafy greens behind
        f'<path d="M124,256 C96,214 114,168 156,198 C166,162 214,168 206,212 C232,188 258,218 232,256 Z" '
        f'fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>',
        # Orange carrot poking diagonally out top-left
        '<g transform="rotate(-24 128 228)">',
        f'<path d="M104,218 C104,196 146,196 146,218 L128,284 Z" fill="url(#gOrange)" stroke="{INK}" stroke-width="6.5"/>',
        f'<path d="M116,204 L106,178 M126,200 L126,170 M136,204 L148,178" stroke="{GREEN_DK}" stroke-width="6.5"/>',
        "</g>",
        # Bright glossy red tomato
        f'<circle cx="206" cy="252" r="36" fill="url(#gRed)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M196,222 L206,232 L218,220 L214,234 L224,238 L208,240 L200,248 L200,236 L188,234 Z" '
        f'fill="{GREEN_DK}" stroke="{INK}" stroke-width="3.5"/>',
        shine_path("M186,240 Q196,230 210,234", 5.0, 0.8),
        # Woven wicker basket front belly
        f'<path d="M74,274 L274,274 L244,394 C240,404 108,404 104,394 Z" '
        f'fill="url(#gWood)" stroke="{INK}" stroke-width="8.5"/>',
        # Diagonal crosshatch weave lines
        f'<line x1="94" y1="294" x2="254" y2="378" stroke="{BROWN_DK}" stroke-width="4.5" opacity="0.6"/>',
        f'<line x1="138" y1="286" x2="254" y2="346" stroke="{BROWN_DK}" stroke-width="4.5" opacity="0.6"/>',
        f'<line x1="96" y1="336" x2="206" y2="396" stroke="{BROWN_DK}" stroke-width="4.5" opacity="0.6"/>',
        f'<line x1="252" y1="294" x2="96" y2="376" stroke="{BROWN_DK}" stroke-width="4.5" opacity="0.6"/>',
        f'<line x1="206" y1="286" x2="94" y2="348" stroke="{BROWN_DK}" stroke-width="4.5" opacity="0.6"/>',
        # Chunky braided rim
        f'<rect x="64" y="262" width="220" height="26" rx="13" fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M84,272 L242,272", 4.5, 0.45),
        sparkle(272, 128, 13, MARIGOLD),
        sparkle(96, 146, 11, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=418, shadow_rx=166, shadow_ry=18)


def make_card_jobs_creative() -> str:
    parts = [
        # Magic sparkle aura above top hat
        '<circle cx="242" cy="144" r="96" fill="url(#gGlow)" opacity="0.55"/>',
        # Golden magic sparkle wand peeking diagonally out of top hat
        '<g transform="rotate(34 268 188)">',
        f'<rect x="260" y="76" width="18" height="176" rx="8" fill="{HAIR}" stroke="{INK}" stroke-width="6.5"/>',
        f'<rect x="260" y="74" width="18" height="36" rx="6" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>',
        "</g>",
        five_point_star(326, 108, 22, 10, "url(#gGold)", 5.0, -82),
        # Classic black magician's top hat with magenta ribbon band
        f'<path d="M168,140 C168,118 308,118 308,140 L294,264 L182,264 Z" '
        f'fill="{HAIR}" stroke="{INK}" stroke-width="8.5"/>',
        # Glossy curved top hat rim highlight
        shine_path("M192,162 L200,242", 7.0, 0.4, STEEL_LT),
        # Magenta band
        f'<path d="M179,232 Q238,248 297,232 L294,264 Q238,280 182,264 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>',
        # Curved brim
        f'<ellipse cx="238" cy="264" rx="108" ry="26" fill="{HAIR}" stroke="{INK}" stroke-width="8.5"/>',
        f'<ellipse cx="238" cy="258" rx="64" ry="11" fill="none" stroke="{MAGENTA_LT}" stroke-width="4" opacity="0.4"/>',
        # Glossy stage handheld microphone (left foreground)
        '<g transform="rotate(-24 128 318)">',
        # Tapered handle
        f'<path d="M114,296 L142,296 L136,412 C136,422 120,422 120,412 Z" '
        f'fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>',
        f'<rect x="115" y="340" width="26" height="14" rx="4" fill="url(#gMagenta)" stroke="{INK}" stroke-width="4.5"/>',
        # Steel mesh grille ball head
        f'<circle cx="128" cy="264" r="36" fill="url(#gSteel)" stroke="{INK}" stroke-width="7.5"/>',
        f'<path d="M98,252 Q128,240 158,252 M96,268 Q128,256 160,268" stroke="{INK}" stroke-width="3.8"/>',
        f'<path d="M114,232 L114,296 M142,232 L142,296" stroke="{INK}" stroke-width="3.8"/>',
        f'<ellipse cx="128" cy="264" rx="36" ry="10" fill="none" stroke="{INK}" stroke-width="5"/>',
        shine_path("M106,244 Q116,236 128,236", 5.0, 0.85),
        "</g>",
        # Chunky camera with bright glass lens (right foreground)
        '<g transform="rotate(8 340 344)">',
        f'<rect x="282" y="278" width="28" height="18" rx="6" fill="url(#gRed)" stroke="{INK}" stroke-width="5.5"/>',
        f'<rect x="352" y="274" width="44" height="22" rx="7" fill="url(#gGold)" stroke="{INK}" stroke-width="5.5"/>',
        f'<rect x="248" y="292" width="176" height="110" rx="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>',
        f'<rect x="252" y="324" width="168" height="44" fill="url(#gCream)" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="336" cy="346" r="38" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="336" cy="346" r="24" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="336" cy="346" r="11" fill="{HAIR}"/>',
        f'<circle cx="326" cy="336" r="5.5" fill="{WHITE}" opacity="0.9"/>',
        "</g>",
        # Celebratory sparkles
        sparkle(136, 124, 15, MARIGOLD),
        sparkle(398, 174, 14, MAGENTA_LT),
        sparkle(192, 392, 11, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=156, shadow_ry=17)


def make_card_jobs_adventure() -> str:
    parts = [
        # Cute toy rocket ship blasting off diagonally (upper-right)
        '<g transform="translate(10,-16) rotate(34 364 176)">',
        # Warm flame puff
        f'<path d="M342,248 C342,292 364,316 364,316 C364,316 386,292 386,248 Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="6.5"/>',
        f'<path d="M352,248 C352,276 364,292 364,292 C364,292 376,276 376,248 Z" fill="url(#gGold)"/>',
        # Swept red rocket fins
        f'<path d="M332,204 L298,252 L336,242 Z" fill="url(#gRed)" stroke="{INK}" stroke-width="6.5"/>',
        f'<path d="M396,204 L430,252 L392,242 Z" fill="url(#gRed)" stroke="{INK}" stroke-width="6.5"/>',
        # Fuselage body
        f'<path d="M364,84 C324,132 324,200 332,248 L396,248 C404,200 404,132 364,84 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>',
        # Red nose cone
        f'<path d="M364,84 C346,106 338,128 334,148 L394,148 C390,128 382,106 364,84 Z" '
        f'fill="url(#gRed)" stroke="{INK}" stroke-width="7"/>',
        # Circular porthole window
        f'<circle cx="364" cy="186" r="20" fill="url(#gSteel)" stroke="{INK}" stroke-width="5.5"/>',
        f'<circle cx="364" cy="186" r="12" fill="url(#gSky)"/>',
        f'<circle cx="359" cy="181" r="3.5" fill="{WHITE}" opacity="0.9"/>',
        "</g>",
        # Plump friendly white astronaut space helmet with glossy visor reflecting a star (left-center)
        # Side comms ear pods
        f'<rect x="78" y="218" width="28" height="60" rx="12" fill="url(#gOrange)" stroke="{INK}" stroke-width="7"/>',
        f'<rect x="278" y="218" width="28" height="60" rx="12" fill="url(#gOrange)" stroke="{INK}" stroke-width="7"/>',
        # Little cute antenna on left pod
        f'<line x1="92" y1="218" x2="92" y2="162" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="92" cy="156" r="10" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>',
        # Plump white helmet dome
        f'<circle cx="192" cy="248" r="102" fill="url(#gCream)" stroke="{INK}" stroke-width="9"/>',
        # Glossy sky-blue curved visor
        f'<rect x="114" y="190" width="156" height="108" rx="48" fill="url(#gSky)" stroke="{INK}" stroke-width="8"/>',
        # Deep sky reflection band across visor
        f'<path d="M128,266 Q192,294 256,266 C250,288 228,294 192,294 C156,294 134,288 128,266 Z" '
        f'fill="{PEACOCK}" opacity="0.45"/>',
        # Tiny reflected golden star inside visor
        five_point_star(224, 224, 15, 7, "url(#gGold)", 3.5, -80),
        shine_path("M134,224 Q152,204 182,204", 7.5, 0.85),
        # Thick rounded neck collar ring with teal/orange stripe
        f'<rect x="116" y="330" width="152" height="36" rx="18" fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>',
        f'<path d="M144,332 L144,364 M240,332 L240,364" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="192" cy="348" r="8" fill="url(#gGold)" stroke="{INK}" stroke-width="3.5"/>',
        # Pilot aviator goggles (bottom-right foreground)
        '<g transform="translate(0,12) rotate(-12 356 356)">',
        # Brown leather strap sides
        f'<path d="M276,348 C258,348 258,366 276,366 M436,348 C454,348 454,366 436,366" '
        f'fill="none" stroke="{BROWN_DK}" stroke-width="14"/>',
        # Goggle bridge
        f'<rect x="342" y="346" width="28" height="18" rx="6" fill="url(#gBrown)" stroke="{INK}" stroke-width="6"/>',
        # Left & right leather frames with glossy blue lenses
        f'<ellipse cx="312" cy="356" rx="40" ry="30" fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="312" cy="356" rx="28" ry="20" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M296,346 Q308,338 324,344", 4.5, 0.85),
        f'<ellipse cx="400" cy="356" rx="40" ry="30" fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="400" cy="356" rx="28" ry="20" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>',
        shine_path("M384,346 Q396,338 412,344", 4.5, 0.85),
        "</g>",
        # Starry space sparkles
        sparkle(136, 106, 15, MARIGOLD),
        sparkle(272, 114, 12, GOLD),
        sparkle(428, 286, 13, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=156, shadow_ry=17)


def make_card_jobs_royal() -> str:
    parts = [
        # Radiant royal golden glow behind crown
        '<circle cx="256" cy="204" r="148" fill="url(#gGlow)" opacity="0.72"/>',
        # Four plump golden corner tassels dangling from cushion
        f'<path d="M98,274 L68,284 L74,306 L104,292 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M414,274 L444,284 L438,306 L408,292 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M84,380 L58,396 L72,414 L98,396 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M428,380 L454,396 L440,414 L414,396 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        # Plush curved rani-magenta velvet cushion with subtle central dip
        f'<path d="M98,266 Q256,296 414,266 C446,312 446,360 426,388 '
        f'Q256,426 86,388 C66,360 66,312 98,266 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="9"/>',
        # Soft velvet upper highlight sheen
        f'<path d="M114,288 Q256,314 398,288" fill="none" stroke="{VELVET_LT}" stroke-width="9" opacity="0.5"/>',
        # Golden decorative stitched piping cord across cushion
        f'<path d="M96,356 Q256,388 416,356" fill="none" stroke="{GOLD}" stroke-width="6.5" stroke-dasharray="10,8"/>',
        # Ornate plump gleaming golden royal crown resting neatly atop cushion
        f'<path d="M138,272 L106,154 L178,200 L216,118 L256,192 L296,118 L334,200 L406,154 L374,272 '
        f'Q256,304 138,272 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="9"/>',
        # Subtle inner velvet crown cap peeking between peaks
        f'<path d="M168,242 C188,184 324,184 344,242" fill="{MAGENTA_DK}" opacity="0.45"/>',
        # Round golden pearl finials atop all 5 crown peaks
        f'<circle cx="104" cy="146" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="216" cy="110" r="15" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="296" cy="110" r="15" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="408" cy="146" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="256" cy="186" r="13" fill="url(#gGold)" stroke="{INK}" stroke-width="5.5"/>',
        # Crown thick jeweled bottom headband
        f'<path d="M136,248 Q256,278 376,248 L374,278 Q256,308 138,278 Z" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>',
        # Prominent center rani-magenta diamond jewel + peacock-blue & green jewels
        f'<polygon points="256,242 276,268 256,294 236,268" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="186" cy="262" r="14" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="326" cy="262" r="14" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="150" cy="254" r="9" fill="url(#gGreen)" stroke="{INK}" stroke-width="4"/>',
        f'<circle cx="362" cy="254" r="9" fill="url(#gGreen)" stroke="{INK}" stroke-width="4"/>',
        # Glossy crown sparkles & shine
        shine_path("M200,152 L192,208", 5.5, 0.72),
        f'<circle cx="252" cy="258" r="4" fill="{WHITE}" opacity="0.85"/>',
        sparkle(114, 96, 16, MARIGOLD),
        sparkle(398, 96, 16, MARIGOLD),
        sparkle(256, 74, 15, GOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=162, shadow_ry=17)


def make_card_jobs_daily() -> str:
    parts = [
        # Tall puffy crisp white chef toque hat (upper-left/center)
        '<g transform="rotate(-8 206 168)">',
        # Puffy cloud pleats
        f'<path d="M128,184 C92,184 82,126 126,112 C128,74 176,60 206,82 '
        f'C236,60 284,74 286,112 C330,126 320,184 284,184 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>',
        # Inner pleat lines
        f'<path d="M158,128 C154,148 156,166 162,182" fill="none" stroke="#E0D3BF" stroke-width="6"/>',
        f'<path d="M206,118 C206,142 206,162 206,182" fill="none" stroke="#E0D3BF" stroke-width="6"/>',
        f'<path d="M254,128 C258,148 256,166 250,182" fill="none" stroke="#E0D3BF" stroke-width="6"/>',
        shine_path("M148,96 Q172,78 198,90", 5.5, 0.9),
        # Chef toque headband
        f'<rect x="128" y="178" width="156" height="58" rx="12" fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>',
        f'<line x1="132" y1="216" x2="280" y2="216" stroke="{PEACOCK}" stroke-width="7"/>',
        "</g>",
        # Cute red postman envelope sealed with golden heart wax seal (right)
        '<g transform="rotate(10 342 252)">',
        f'<rect x="242" y="198" width="194" height="126" rx="18" fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>',
        # Crisp cream front letter card insert slightly peeking? Let's do clean classic triangular envelope flaps!
        f'<path d="M248,204 L339,274 L430,204 Z" fill="url(#gCream)" stroke="{INK}" stroke-width="7"/>',
        f'<path d="M246,318 L322,258 M432,318 L356,258" stroke="{INK}" stroke-width="5.5"/>',
        # Golden heart wax seal in center
        f'<circle cx="339" cy="268" r="24" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>',
        heart(339, 267, 11, MAGENTA),
        "</g>",
        # Trailing magenta sewing thread curl
        f'<path d="M180,388 C218,412 246,374 226,348 C210,326 244,306 278,334" '
        f'fill="none" stroke="{MAGENTA}" stroke-width="6"/>',
        # Wooden sewing thread spool in magenta (bottom-left)
        '<g transform="rotate(-12 146 338)">',
        # Magenta thread wrapped cylinder
        f'<rect x="112" y="294" width="68" height="86" rx="6" fill="url(#gMagenta)" stroke="{INK}" stroke-width="7.5"/>',
        # Horizontal thread groove lines
        "".join(
            f'<line x1="114" y1="{308 + i * 14}" x2="178" y2="{308 + i * 14}" stroke="{MAGENTA_LT}" stroke-width="4" opacity="0.8"/>'
            for i in range(5)
        ),
        # Flared wooden spool top & bottom flanges
        f'<rect x="96" y="274" width="100" height="24" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7.5"/>',
        f'<rect x="96" y="376" width="100" height="24" rx="10" fill="url(#gWood)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M126,304 L126,368", 4.5, 0.55),
        "</g>",
        # Shiny silver scissors peeking behind/right-bottom
        '<g transform="rotate(24 342 362)">',
        # Two gleaming silver blades
        f'<path d="M276,344 L366,356 L360,372 L276,354 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>',
        f'<path d="M276,376 L366,364 L360,348 L276,366 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="348" cy="360" r="6" fill="{GOLD}" stroke="{INK}" stroke-width="3.5"/>',
        # Peacock-blue rounded finger loop handles
        f'<circle cx="394" cy="340" r="22" fill="none" stroke="{INK}" stroke-width="14"/>',
        f'<circle cx="394" cy="340" r="22" fill="none" stroke="{PEACOCK}" stroke-width="6.5"/>',
        f'<circle cx="394" cy="382" r="22" fill="none" stroke="{INK}" stroke-width="14"/>',
        f'<circle cx="394" cy="382" r="22" fill="none" stroke="{PEACOCK}" stroke-width="6.5"/>',
        "</g>",
        sparkle(414, 148, 15, MARIGOLD),
        sparkle(88, 224, 12, PEACOCK_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=162, shadow_ry=17)


# ---------------------------------------------------------------------------
# 23-28. OUR FAMILY STICKERS (6)
# ---------------------------------------------------------------------------

def make_card_family_star() -> str:
    parts = [
        # Soft warm radiant glow aura
        '<circle cx="256" cy="252" r="184" fill="url(#gGlow)" opacity="0.88"/>',
        # Radiant chunky golden five-pointed lucky star
        five_point_star(256, 248, 162, 82, "url(#gGold)", 9.5, -90),
        # Subtle warm inner glossy star highlight
        five_point_star(256, 244, 128, 66, "none", 0.0, -90),
        shine_path("M200,192 L240,126", 8.5, 0.72),
        shine_path("M142,216 L186,216", 7.0, 0.65),
        # Cute joyful face on the star!
        blush(198, 314, 268, 15, 9),
        cute_eyes(222, 290, 240, 12.5, happy=False),
        # Big happy open smile
        f'<path d="M234,270 Q256,306 278,270 Z" fill="{RED_DK}" stroke="{INK}" stroke-width="5.5"/>',
        f'<path d="M244,284 Q256,278 268,284 Q256,298 244,284 Z" fill="#FF8AA0"/>',
        # Tiny magenta hearts & sparkles surrounding star
        heart(108, 140, 20, MAGENTA),
        heart(404, 148, 17, MAGENTA_LT),
        heart(392, 356, 18, MAGENTA),
        sparkle(114, 344, 18, PEACOCK_LT),
        sparkle(256, 62, 16, MARIGOLD),
        sparkle(426, 250, 14, GOLD),
        sparkle(82, 248, 13, MARIGOLD_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=118, shadow_ry=15)


def make_card_family_home() -> str:
    parts = [
        # Cozy lush green grass mound base
        grass_tuft(256, 404, 336),
        # Little cloud puff drifting gently from chimney
        f'<circle cx="348" cy="112" r="14" fill="url(#gCream)" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="368" cy="88" r="18" fill="url(#gCream)" stroke="{INK}" stroke-width="5"/>',
        # Tiny chimney on roof
        f'<rect x="316" y="130" width="42" height="58" rx="8" fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        f'<rect x="310" y="122" width="54" height="16" rx="6" fill="{ORANGE_DK}" stroke="{INK}" stroke-width="6"/>',
        # Tiny plump leafy tree tucked beside cottage (right)
        f'<rect x="394" y="308" width="22" height="90" rx="8" fill="url(#gBrown)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="406" cy="276" r="46" fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>',
        f'<circle cx="380" cy="296" r="30" fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="430" cy="298" r="28" fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>',
        f'<circle cx="406" cy="284" r="32" fill="{GREEN}" opacity="0.9"/>',
        shine_path("M386,250 Q402,238 422,248", 5.5, 0.65),
        # Cute little terracotta fruit dots on tree
        f'<circle cx="390" cy="278" r="6" fill="{ORANGE}"/>',
        f'<circle cx="424" cy="286" r="6" fill="{MARIGOLD}"/>',
        # Cozy cream cottage house walls
        f'<rect x="108" y="232" width="256" height="168" rx="22" fill="url(#gCream)" stroke="{INK}" stroke-width="9"/>',
        # Base warm plinth stripe
        f'<rect x="112" y="378" width="248" height="20" rx="6" fill="{GROUND}" stroke="{INK}" stroke-width="5"/>',
        # Smiling wooden arched front door
        f'<path d="M202,398 L202,324 C202,286 270,286 270,324 L270,398 Z" '
        f'fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>',
        f'<circle cx="256" cy="354" r="6.5" fill="url(#gGold)" stroke="{INK}" stroke-width="3.5"/>',
        # Tiny happy smiling face curve on door
        f'<path d="M222,340 Q236,354 250,340" fill="none" stroke="{CREAM}" stroke-width="4.5" opacity="0.7"/>',
        # Marigold flower garland (toran) above door!
        f'<path d="M188,280 Q236,304 284,280" fill="none" stroke="{GREEN_DK}" stroke-width="6"/>',
        marigold_flower(196, 286, 13, MARIGOLD, ORANGE),
        marigold_flower(222, 294, 14, ORANGE, MARIGOLD),
        marigold_flower(250, 294, 14, MARIGOLD, ORANGE),
        marigold_flower(276, 286, 13, ORANGE, MARIGOLD),
        # Two round warm glowing windows
        f'<circle cx="156" cy="316" r="28" fill="url(#gGold)" stroke="{INK}" stroke-width="7"/>',
        f'<line x1="156" y1="288" x2="156" y2="344" stroke="{INK}" stroke-width="5"/>',
        f'<line x1="128" y1="316" x2="184" y2="316" stroke="{INK}" stroke-width="5"/>',
        f'<circle cx="316" cy="316" r="28" fill="url(#gGold)" stroke="{INK}" stroke-width="7"/>',
        f'<line x1="316" y1="288" x2="316" y2="344" stroke="{INK}" stroke-width="5"/>',
        f'<line x1="288" y1="316" x2="344" y2="316" stroke="{INK}" stroke-width="5"/>',
        # Curved cozy terracotta-orange roof
        f'<path d="M74,242 C110,164 176,120 236,120 C296,120 362,164 398,242 '
        f'C388,256 362,254 342,248 Q236,232 130,248 C110,254 84,256 74,242 Z" '
        f'fill="url(#gOrange)" stroke="{INK}" stroke-width="9"/>',
        # Soft shingled scalloped roof detail arcs
        f'<path d="M138,200 Q176,214 204,196 Q236,216 268,196 Q296,214 334,200" '
        f'fill="none" stroke="{ORANGE_DK}" stroke-width="5.5" opacity="0.65"/>',
        shine_path("M146,172 Q192,138 242,136", 7.0, 0.65),
        # Cute little attic round window on roof
        f'<circle cx="236" cy="176" r="20" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>',
        shine_path("M226,166 Q234,158 244,164", 4.0, 0.8),
        # Joyful sparkle & heart above home
        heart(96, 134, 17, MAGENTA),
        sparkle(418, 176, 14, MARIGOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=420, shadow_rx=164, shadow_ry=15)


def make_card_family_cake() -> str:
    parts = [
        # Soft warm celebratory halo
        '<circle cx="256" cy="190" r="145" fill="url(#gGlow)" opacity="0.5"/>',
        # Scalloped wide cream/gold cake stand pedestal
        f'<path d="M214,394 L298,394 L318,414 L194,414 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="256" cy="390" rx="154" ry="24" fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>',
        f'<ellipse cx="256" cy="384" rx="134" ry="15" fill="{CREAM}" opacity="0.75"/>',
        # Bottom wide tier (cream cake frosted with rani-magenta scallops!)
        f'<rect x="122" y="266" width="268" height="118" rx="22" fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>',
        # Marigold pearl dots along bottom base
        "".join(
            f'<circle cx="{142 + i * 32.5}" cy="376" r="9.5" fill="url(#gMarigold)" stroke="{INK}" stroke-width="4.2"/>'
            for i in range(8)
        ),
        # Glossy rani-magenta scalloped icing drips on bottom tier
        f'<path d="M118,272 C118,246 394,246 394,272 L394,296 '
        f'C382,320 356,320 348,296 C336,332 304,332 294,296 '
        f'C282,324 252,324 242,296 C230,334 198,334 188,296 '
        f'C176,322 146,322 136,296 C128,312 118,308 118,292 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>',
        shine_path("M148,266 Q256,252 364,266", 6.0, 0.55),
        # Upper smaller tier (marigold frosted cake with cream scallops & cherry dots)
        f'<rect x="166" y="182" width="180" height="84" rx="18" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>',
        # Cherry dots resting around top shoulder
        "".join(
            f'<circle cx="{168 + i * 44}" cy="260" r="10.5" fill="url(#gRed)" stroke="{INK}" stroke-width="4.2"/>'
            for i in range(5)
        ),
        # Thick scalloped cream top icing on upper tier
        f'<path d="M162,188 C162,164 350,164 350,188 L350,206 '
        f'C338,228 314,228 306,204 C294,234 268,234 256,206 '
        f'C244,234 218,234 206,204 C196,226 172,226 162,206 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="7.5"/>',
        shine_path("M188,180 Q256,168 324,180", 5.5, 0.85),
        # 3 lit glowing candles
        mini_candle(210, 174, 48, 16, "url(#gPeacock)"),
        mini_candle(256, 168, 56, 17, "url(#gMagenta)"),
        mini_candle(302, 174, 48, 16, "url(#gGreen)"),
        # Floating golden stars & festive confetti sparkles
        five_point_star(102, 148, 22, 10, "url(#gGold)", 4.8, -80),
        five_point_star(414, 152, 20, 9, "url(#gGold)", 4.8, -100),
        confetti_dot(88, 226, 6.5, PEACOCK),
        confetti_dot(428, 232, 6.5, MAGENTA),
        sparkle(136, 108, 13, MARIGOLD_LT),
        sparkle(382, 104, 13, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=138, shadow_ry=14)


def make_card_family_heart() -> str:
    # 6 tiny marigold buds encircling the glossy heart cleanly
    bud_positions = [
        (114, 168, MARIGOLD, ORANGE),
        (398, 168, ORANGE, MARIGOLD),
        (94, 286, ORANGE, MARIGOLD),
        (418, 286, MARIGOLD, ORANGE),
        (162, 384, MARIGOLD, ORANGE),
        (350, 384, ORANGE, MARIGOLD),
    ]
    leaves = "".join(
        f'<ellipse cx="{bx:.1f}" cy="{by + 16:.1f}" rx="12" ry="6" '
        f'transform="rotate({-22 if bx < 256 else 22} {bx:.1f} {by + 16:.1f})" '
        f'fill="{GREEN}" stroke="{INK}" stroke-width="4"/>'
        for bx, by, _, _ in bud_positions
    )
    buds = "".join(
        marigold_flower(bx, by, 27, c1, c2)
        for bx, by, c1, c2 in bud_positions
    )

    parts = [
        # Soft warm glowing halo aura
        '<circle cx="256" cy="248" r="186" fill="url(#gGlow)" opacity="0.72"/>',
        # Decorative ring arc connecting marigold garland subtly behind heart
        f'<circle cx="256" cy="256" r="154" fill="none" stroke="{GREEN_DK}" stroke-width="5.5" opacity="0.45"/>',
        leaves,
        buds,
        # Big glossy plump rani-magenta heart
        f'<path d="M256,368 C118,286 92,166 172,130 C216,110 246,138 256,162 '
        f'C266,138 296,110 340,130 C420,166 394,286 256,368 Z" '
        f'fill="url(#gMagenta)" stroke="{INK}" stroke-width="9.5"/>',
        # Soft glossy inner curve shading on upper lobes
        f'<path d="M168,148 C134,166 132,216 154,252" fill="none" stroke="{WHITE}" stroke-width="11" stroke-linecap="round" opacity="0.72"/>',
        f'<circle cx="174" cy="272" r="7.5" fill="{WHITE}" opacity="0.7"/>',
        f'<path d="M332,146 C362,158 370,188 362,212" fill="none" stroke="{MAGENTA_LT}" stroke-width="7" opacity="0.6"/>',
        # 2 floating golden sparkles + tiny pearl dots
        sparkle(256, 86, 20, GOLD),
        sparkle(256, 412, 16, MARIGOLD),
        f'<circle cx="186" cy="84" r="6" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>',
        f'<circle cx="326" cy="84" r="6" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>',
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=112, shadow_ry=14)


def make_card_family_car() -> str:
    parts = [
        # Cute roof-rack carrying a tied brown & peacock-blue vintage suitcase!
        # Rack bars
        f'<line x1="192" y1="168" x2="342" y2="168" stroke="{INK}" stroke-width="8"/>',
        f'<line x1="214" y1="168" x2="214" y2="188" stroke="{INK}" stroke-width="7"/>',
        f'<line x1="320" y1="168" x2="320" y2="188" stroke="{INK}" stroke-width="7"/>',
        # Vintage suitcase handle
        f'<path d="M248,108 C248,90 286,90 286,108" fill="none" stroke="{BROWN_DK}" stroke-width="8.5"/>',
        # Rounded peacock-blue & brown suitcase body
        f'<rect x="204" y="106" width="126" height="62" rx="14" fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>',
        # Vertical leather buckle straps
        f'<rect x="228" y="106" width="18" height="62" fill="url(#gBrown)" stroke="{INK}" stroke-width="4.5"/>',
        f'<rect x="288" y="106" width="18" height="62" fill="url(#gBrown)" stroke="{INK}" stroke-width="4.5"/>',
        f'<rect x="226" y="128" width="22" height="14" rx="3" fill="url(#gGold)" stroke="{INK}" stroke-width="3.5"/>',
        f'<rect x="286" y="128" width="22" height="14" rx="3" fill="url(#gGold)" stroke="{INK}" stroke-width="3.5"/>',
        # Friendly road-trip red-and-marigold SUV/hatchback body (facing left)
        # Spare wheel peeking softly on rear right
        f'<rect x="406" y="256" width="24" height="64" rx="10" fill="{HAIR}" stroke="{INK}" stroke-width="7"/>',
        # Marigold upper greenhouse cabin
        f'<path d="M150,248 L194,186 C202,174 220,174 252,174 L352,174 C382,174 398,194 404,248 Z" '
        f'fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>',
        # Teal/sky rounded passenger windows
        f'<path d="M174,244 L206,196 L270,196 L270,244 Z" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>',
        f'<rect x="284" y="196" width="88" height="48" rx="10" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>',
        shine_path("M196,232 L214,206", 5.0, 0.8),
        shine_path("M300,208 L322,208", 5.0, 0.8),
        # Red plump lower car body
        f'<path d="M74,316 C70,268 106,246 154,244 L406,244 C422,248 430,264 428,318 '
        f'C428,342 414,352 388,352 L106,352 C82,352 76,340 74,316 Z" '
        f'fill="url(#gRed)" stroke="{INK}" stroke-width="9"/>',
        # Bright golden waist stripe
        f'<path d="M84,296 L418,296" stroke="{MARIGOLD}" stroke-width="10"/>',
        shine_path("M106,262 L148,256", 6.0, 0.7),
        # Headlight (left) & taillight (right)
        f'<ellipse cx="86" cy="288" rx="11" ry="16" fill="url(#gGold)" stroke="{INK}" stroke-width="5.5"/>',
        f'<rect x="408" y="274" width="16" height="28" rx="6" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>',
        # Cute front bumper & door handle
        f'<rect x="64" y="330" width="46" height="20" rx="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>',
        f'<rect x="394" y="330" width="40" height="20" rx="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>',
        f'<rect x="242" y="274" width="24" height="9" rx="4.5" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>',
        # Chunky dark wheels with cream/peacock hubcaps
        f'<circle cx="164" cy="356" r="46" fill="{HAIR}" stroke="{INK}" stroke-width="8"/>',
        f'<circle cx="164" cy="356" r="24" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="164" cy="356" r="10" fill="url(#gPeacock)" stroke="{INK}" stroke-width="3.5"/>',
        f'<circle cx="348" cy="356" r="46" fill="{HAIR}" stroke="{INK}" stroke-width="8"/>',
        f'<circle cx="348" cy="356" r="24" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>',
        f'<circle cx="348" cy="356" r="10" fill="url(#gPeacock)" stroke="{INK}" stroke-width="3.5"/>',
        # Little playful exhaust puffs behind right side + sparkles
        f'<circle cx="452" cy="336" r="11" fill="url(#gCream)" stroke="{INK}" stroke-width="4.5"/>',
        f'<circle cx="468" cy="316" r="8" fill="url(#gCream)" stroke="{INK}" stroke-width="4"/>',
        sparkle(118, 174, 15, MARIGOLD),
        sparkle(418, 148, 13, MAGENTA_LT),
    ]
    return wrap_svg("".join(parts), shadow_y=408, shadow_rx=168, shadow_ry=17)


def make_card_family_trophy() -> str:
    parts = [
        # Soft radiant golden halo aura behind winner's cup
        '<circle cx="256" cy="204" r="168" fill="url(#gGlow)" opacity="0.82"/>',
        # Ornate curved hollow side handles (behind cup edge)
        f'<path d="M168,144 C98,136 98,238 176,248" fill="none" stroke="{INK}" stroke-width="24"/>',
        f'<path d="M168,144 C98,136 98,238 176,248" fill="none" stroke="url(#gGold)" stroke-width="11"/>',
        f'<path d="M344,144 C414,136 414,238 336,248" fill="none" stroke="{INK}" stroke-width="24"/>',
        f'<path d="M344,144 C414,136 414,238 336,248" fill="none" stroke="url(#gGold)" stroke-width="11"/>',
        # Tapered golden stem neck
        f'<path d="M236,282 L276,282 L272,336 L240,336 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>',
        f'<ellipse cx="256" cy="336" rx="46" ry="15" fill="url(#gGold)" stroke="{INK}" stroke-width="7"/>',
        # Sturdy dark-wood tiered pedestal base
        f'<rect x="180" y="348" width="152" height="44" rx="10" fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>',
        f'<rect x="158" y="384" width="196" height="30" rx="10" fill="{BROWN_DK}" stroke="{INK}" stroke-width="8"/>',
        # Tiny blank golden nameplate rectangle (strictly zero text!)
        f'<rect x="214" y="360" width="84" height="20" rx="6" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>',
        # Gleaming plump golden winner's trophy cup bowl
        f'<path d="M158,118 L354,118 C354,218 320,286 256,286 C192,286 158,218 158,118 Z" '
        f'fill="url(#gGold)" stroke="{INK}" stroke-width="9"/>',
        # Wide rim ellipse top
        f'<ellipse cx="256" cy="118" rx="98" ry="22" fill="{MARIGOLD_LT}" stroke="{INK}" stroke-width="8"/>',
        f'<ellipse cx="256" cy="118" rx="82" ry="12" fill="{MARIGOLD_DK}" opacity="0.5"/>',
        # Vertical glossy shine streak on cup
        shine_path("M188,154 C192,196 202,232 218,256", 11.0, 0.72),
        # Cute embossed star emblem in center of cup
        five_point_star(256, 200, 36, 17, "url(#gCream)", 5.5, -90),
        # Tied festive rani-magenta ribbon bow hugging the narrow stem neck
        ribbon_bow(256, 306, 0.96, "url(#gMagenta)", 5.8),
        # Radiant twinkling golden stars & sparkles surrounding trophy
        five_point_star(106, 98, 22, 10, "url(#gGold)", 4.8, -80),
        five_point_star(406, 102, 22, 10, "url(#gGold)", 4.8, -100),
        sparkle(424, 246, 16, MARIGOLD),
        sparkle(88, 250, 15, PEACOCK_LT),
        sparkle(256, 62, 16, GOLD),
    ]
    return wrap_svg("".join(parts), shadow_y=424, shadow_rx=138, shadow_ry=14)


# ---------------------------------------------------------------------------
# Registry & generator runner
# ---------------------------------------------------------------------------

CARDS = {
    # School (1)
    "card_school_art": make_card_school_art,
    # Songs (6)
    "card_songs_lullaby": make_card_songs_lullaby,
    "card_songs_animals": make_card_songs_animals,
    "card_songs_festive": make_card_songs_festive,
    "card_songs_party": make_card_songs_party,
    "card_songs_travel": make_card_songs_travel,
    "card_songs_patriotic": make_card_songs_patriotic,
    # Games (6)
    "card_games_cricket": make_card_games_cricket,
    "card_games_board": make_card_games_board,
    "card_games_outdoor": make_card_games_outdoor,
    "card_games_ball": make_card_games_ball,
    "card_games_race": make_card_games_race,
    "card_games_traditional": make_card_games_traditional,
    # Ghar / Family Moments (3)
    "card_ghar_family": make_card_ghar_family,
    "card_ghar_drama": make_card_ghar_drama,
    "card_ghar_outing": make_card_ghar_outing,
    # Jobs / Who Am I? (6)
    "card_jobs_helpers": make_card_jobs_helpers,
    "card_jobs_street": make_card_jobs_street,
    "card_jobs_creative": make_card_jobs_creative,
    "card_jobs_adventure": make_card_jobs_adventure,
    "card_jobs_royal": make_card_jobs_royal,
    "card_jobs_daily": make_card_jobs_daily,
    # Our Family Stickers (6)
    "card_family_star": make_card_family_star,
    "card_family_home": make_card_family_home,
    "card_family_cake": make_card_family_cake,
    "card_family_heart": make_card_family_heart,
    "card_family_car": make_card_family_car,
    "card_family_trophy": make_card_family_trophy,
}


def main() -> None:
    assert len(CARDS) == 28, f"Expected 28 cards, got {len(CARDS)}"
    for name, fn in CARDS.items():
        svg = fn()
        path = save_svg(name, svg)
        print(f"wrote {path} ({len(svg)} bytes)")
    print(f"Done: {len(CARDS)} SVGs generated.")


if __name__ == "__main__":
    main()

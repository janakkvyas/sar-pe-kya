"""
Batch generator for 25 Things I Know (card_home_12..36) flat-vector SVGs.
Matches Sar Pe Kya? Indian children's picture-book style defined in style.py:
- Solid warm cream ivory background (#FFF9ED) with soft ground oval (#EFE3CC)
- Thick rounded Deep Ink outlines (#1E183E): 8-9px outer, 5-6px inner
- Smooth cubic Bezier curves, plump rounded silhouettes, glossy highlights
- Generous ~50px padding on 512x512 canvas
- Strictly NO text, NO letters, NO numbers, NO watermarks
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
    save_svg,
    sparkle,
    wrap_svg,
)


def _rounded_star_path(cx: float, cy: float, r_outer: float, r_inner: float, points: int = 5, start_deg: float = -90.0) -> str:
    """Create a smooth plump rounded star using quadratic curves at vertices."""
    verts = []
    total = points * 2
    for i in range(total):
        ang = math.radians(start_deg + i * 360.0 / total)
        r = r_outer if i % 2 == 0 else r_inner
        verts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))

    def lerp(a, b, t):
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    d = []
    for i in range(total):
        prev_v = verts[i - 1]
        cur_v = verts[i]
        next_v = verts[(i + 1) % total]
        t_in = 0.28 if i % 2 == 0 else 0.22
        t_out = 0.28 if i % 2 == 0 else 0.22
        p_in = lerp(cur_v, prev_v, t_in)
        p_out = lerp(cur_v, next_v, t_out)
        if i == 0:
            d.append(f"M{p_in[0]:.1f},{p_in[1]:.1f}")
        else:
            d.append(f"L{p_in[0]:.1f},{p_in[1]:.1f}")
        d.append(f"Q{cur_v[0]:.1f},{cur_v[1]:.1f} {p_out[0]:.1f},{p_out[1]:.1f}")
    d.append("Z")
    return " ".join(d)


def _scalloped_circle_path(cx: float, cy: float, r_base: float, bump: float, lobes: int) -> str:
    """Create a smooth continuous scalloped circle (for biscuits/cookies)."""
    pts = []
    step = 2.0 * math.pi / lobes
    for i in range(lobes):
        a0 = i * step
        am = a0 + step * 0.5
        a1 = (i + 1) * step
        x0 = cx + math.cos(a0) * (r_base - bump * 0.35)
        y0 = cy + math.sin(a0) * (r_base - bump * 0.35)
        xm = cx + math.cos(am) * (r_base + bump)
        ym = cy + math.sin(am) * (r_base + bump)
        x1 = cx + math.cos(a1) * (r_base - bump * 0.35)
        y1 = cy + math.sin(a1) * (r_base - bump * 0.35)
        if i == 0:
            pts.append(f"M{x0:.1f},{y0:.1f}")
        pts.append(f"Q{xm:.1f},{ym:.1f} {x1:.1f},{y1:.1f}")
    pts.append("Z")
    return " ".join(pts)


def _teardrop_path(cx: float, cy: float, w: float, h: float) -> str:
    """Glossy plump teardrop centered around (cx, cy), point up."""
    top_y = cy - h * 0.55
    bot_y = cy + h * 0.45
    return (
        f"M{cx:.1f},{top_y:.1f} "
        f"C{cx + w * 0.55:.1f},{cy - h * 0.12:.1f} {cx + w * 0.65:.1f},{cy + h * 0.32:.1f} {cx:.1f},{bot_y:.1f} "
        f"C{cx - w * 0.65:.1f},{cy + h * 0.32:.1f} {cx - w * 0.55:.1f},{cy - h * 0.12:.1f} {cx:.1f},{top_y:.1f} Z"
    )


def _wheel(cx: float, cy: float, r_outer: float, r_rim: float, hub_fill: str = "url(#gMarigold)", sw: float = 8.0) -> str:
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_outer:.1f}" fill="#353147" stroke="{INK}" stroke-width="{sw}"/>'
        f'<path d="M{cx - r_outer * 0.62:.1f},{cy - r_outer * 0.42:.1f} A{r_outer * 0.78:.1f},{r_outer * 0.78:.1f} 0 0 1 {cx - r_outer * 0.1:.1f},{cy - r_outer * 0.76:.1f}" '
        f'fill="none" stroke="#666080" stroke-width="5"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_rim:.1f}" fill="{hub_fill}" stroke="{INK}" stroke-width="5.5"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_rim * 0.36:.1f}" fill="{CREAM}" stroke="{INK}" stroke-width="4.5"/>'
    )


def card_home_12_bus() -> str:
    """Cheerful plump marigold school/city bus in 3/4 side view."""
    body = f"""
    <!-- Exhaust puff behind -->
    <g>
      <circle cx="88" cy="340" r="14" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <circle cx="67" cy="326" r="19" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>
      <circle cx="72" cy="324" r="10" fill="#F2F7FC"/>
    </g>

    <!-- Rear far wheel shadow peek -->
    <circle cx="386" cy="358" r="30" fill="#2A253A" stroke="{INK}" stroke-width="7"/>

    <!-- Roof orange signal light -->
    <rect x="275" y="138" width="44" height="22" rx="11" fill="url(#gOrange)" stroke="{INK}" stroke-width="7"/>
    <path d="M286,146 L306,146" fill="none" stroke="#FFE3C2" stroke-width="4"/>

    <!-- Side body (3/4 rounded plump bus box) -->
    <path d="M126,162
             Q126,148 148,148
             L356,148
             Q404,148 416,192
             L428,256
             Q434,274 434,298
             L434,334
             Q434,352 414,352
             L132,352
             Q112,352 112,332
             L112,188
             Q112,162 126,162 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft top highlight on roof -->
    <path d="M144,160 L348,160 Q374,160 384,174" fill="none" stroke="#FFF0B3" stroke-width="8" opacity="0.8"/>

    <!-- Lower accent waist stripe -->
    <path d="M115,286 L364,286 L364,310 L115,310 Z" fill="url(#gOrange)" stroke="{INK}" stroke-width="5.5"/>
    <path d="M115,274 L364,274" fill="none" stroke="#FFF2B8" stroke-width="5"/>

    <!-- Front face divider (3/4 side edge) -->
    <path d="M364,151 Q368,200 368,258 L368,350" fill="none" stroke="{INK}" stroke-width="6"/>

    <!-- Front windshield (right face) -->
    <path d="M376,184 Q376,174 388,174 L402,174 Q414,174 419,192 L426,240 Q428,252 416,252 L382,252 Q374,252 374,240 Z"
          fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>
    <path d="M385,232 L408,186" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.85"/>

    <!-- 3 big sky-blue side windows -->
    <g>
      <rect x="132" y="182" width="60" height="68" rx="14" fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>
      <path d="M144,234 L172,194" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.85"/>
      <path d="M158,238 L178,208" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.75"/>

      <rect x="208" y="182" width="60" height="68" rx="14" fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>
      <path d="M220,234 L248,194" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.85"/>
      <path d="M234,238 L254,208" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.75"/>

      <rect x="284" y="182" width="64" height="68" rx="14" fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>
      <path d="M296,234 L326,194" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.85"/>
      <path d="M312,238 L334,208" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.75"/>
    </g>

    <!-- Cute side door seam hint on front window side -->
    <path d="M348,256 L348,348" fill="none" stroke="{INK}" stroke-width="4.5" opacity="0.35"/>

    <!-- Rounded headlights & smile bumper -->
    <circle cx="388" cy="296" r="14" fill="#FFF7C2" stroke="{INK}" stroke-width="5.5"/>
    <circle cx="384" cy="292" r="4.5" fill="#FFFFFF"/>
    <circle cx="422" cy="296" r="11" fill="#FFF7C2" stroke="{INK}" stroke-width="5.5"/>

    <!-- Tail light on left rear -->
    <rect x="108" y="294" width="14" height="24" rx="6" fill="url(#gRed)" stroke="{INK}" stroke-width="5"/>

    <!-- Happy front bumper grill lines -->
    <rect x="378" y="330" width="64" height="24" rx="12" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>
    <path d="M104,332 L134,332 Q142,332 142,340 Q142,348 134,348 L104,348 Q96,348 96,340 Q96,332 104,332 Z"
          fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>

    <!-- Cute side mirror -->
    <path d="M412,198 Q442,194 442,216" fill="none" stroke="{INK}" stroke-width="6"/>
    <rect x="430" y="206" width="22" height="36" rx="10" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6"/>
    <path d="M437,214 L437,232" fill="none" stroke="#B5F5FF" stroke-width="3.5"/>

    <!-- Wheel arches -->
    <path d="M148,352 A44,44 0 0 1 236,352 Z" fill="{INK}"/>
    <path d="M276,352 A44,44 0 0 1 364,352 Z" fill="{INK}"/>

    <!-- Main big chunky wheels -->
    {_wheel(192, 356, 38, 17, "url(#gMarigold)")}
    {_wheel(320, 356, 38, 17, "url(#gMarigold)")}

    <!-- Subtle cheerful sparkle -->
    {sparkle(426, 134, 12, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=404, shadow_rx=168, shadow_ry=20)


def card_home_13_train() -> str:
    """Adorable plump toy steam locomotive engine."""
    body = f"""
    <!-- 3 fluffy white smoke clouds puffing upward -->
    <g>
      <circle cx="348" cy="158" r="19" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <circle cx="308" cy="126" r="27" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <circle cx="252" cy="96" r="34" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <!-- Soft inner shading arcs for plushness -->
      <path d="M236,114 Q254,122 274,108" fill="none" stroke="#E4EEF7" stroke-width="6"/>
      <path d="M296,140 Q310,145 322,135" fill="none" stroke="#E4EEF7" stroke-width="5"/>
    </g>

    <!-- Front marigold cowcatcher -->
    <path d="M382,314 L444,368 Q448,376 436,378 L374,378 Q364,378 366,368 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <path d="M386,330 L422,372" fill="none" stroke="{INK}" stroke-width="5.5"/>
    <path d="M376,348 L402,374" fill="none" stroke="{INK}" stroke-width="5.5"/>

    <!-- Under-chassis dark bar -->
    <rect x="92" y="318" width="298" height="36" rx="14" fill="#3D3659" stroke="{INK}" stroke-width="8"/>

    <!-- Small rear bumper -->
    <rect x="74" y="324" width="26" height="24" rx="10" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Flared marigold smokestack -->
    <path d="M332,216 L326,184 Q324,174 334,174 L366,174 Q376,174 374,184 L368,216 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <rect x="318" y="166" width="64" height="18" rx="9" fill="url(#gOrange)" stroke="{INK}" stroke-width="7"/>

    <!-- Cute steam dome on boiler -->
    <path d="M250,218 A28,28 0 0 1 306,218 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
    <path d="M262,202 A18,18 0 0 1 280,196" fill="none" stroke="#FFF2B8" stroke-width="5"/>

    <!-- Peacock-blue plump boiler barrel -->
    <path d="M214,212 L374,212 Q402,212 402,265 Q402,318 374,318 L214,318 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="9"/>
    <!-- Highlight on boiler -->
    <path d="M228,230 L368,230" fill="none" stroke="#B6F4FF" stroke-width="8" opacity="0.8"/>

    <!-- Brass decorative bands around boiler -->
    <rect x="260" y="212" width="16" height="106" rx="4" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>
    <rect x="330" y="212" width="16" height="106" rx="4" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>

    <!-- Front boiler face & warm round headlight -->
    <path d="M386,214 Q414,214 414,265 Q414,316 386,316 Z" fill="#007D94" stroke="{INK}" stroke-width="7"/>
    <circle cx="408" cy="264" r="19" fill="#FFF7B8" stroke="{INK}" stroke-width="6.5"/>
    <circle cx="404" cy="259" r="6" fill="#FFFFFF"/>

    <!-- Red plump locomotive cab -->
    <path d="M104,174 L224,174 L224,322 L104,322 Q94,322 94,312 L94,186 Q94,174 104,174 Z"
          fill="url(#gRed)" stroke="{INK}" stroke-width="9"/>
    <!-- Rounded roof overhang -->
    <path d="M84,174 Q84,154 110,154 L222,154 Q244,154 244,174 Q244,186 226,186 L98,186 Q84,186 84,174 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <path d="M106,164 L216,164" fill="none" stroke="#FFF2BA" stroke-width="5"/>

    <!-- Cute cab window -->
    <rect x="122" y="204" width="76" height="68" rx="16" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>
    <path d="M138,256 L176,216" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.85"/>
    <!-- Window sill accent -->
    <rect x="114" y="268" width="92" height="12" rx="6" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>

    <!-- Connected big red wheels + front wheel -->
    {_wheel(148, 358, 42, 18, "url(#gGold)")}
    {_wheel(250, 358, 42, 18, "url(#gGold)")}
    {_wheel(344, 368, 30, 13, "url(#gGold)", 7.5)}

    <!-- Steel coupling rod connecting the two big wheels -->
    <rect x="138" y="349" width="122" height="18" rx="9" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>
    <circle cx="148" cy="358" r="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>
    <circle cx="250" cy="358" r="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>
    <!-- Red wheel rim rings for bright festive pop -->
    <circle cx="148" cy="358" r="31" fill="none" stroke="{RED}" stroke-width="9"/>
    <circle cx="250" cy="358" r="31" fill="none" stroke="{RED}" stroke-width="9"/>
    <circle cx="344" cy="368" r="21" fill="none" stroke="{RED}" stroke-width="7"/>
    <!-- Re-overlay outer inner stroke clarity -->
    <circle cx="148" cy="358" r="18" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>
    <circle cx="250" cy="358" r="18" fill="url(#gGold)" stroke="{INK}" stroke-width="5"/>
    <circle cx="148" cy="358" r="6" fill="{INK}"/>
    <circle cx="250" cy="358" r="6" fill="{INK}"/>
    <rect x="142" y="351" width="114" height="14" rx="7" fill="url(#gSteel)" stroke="{INK}" stroke-width="5"/>
    <circle cx="148" cy="358" r="5.5" fill="{RED}" stroke="{INK}" stroke-width="3.5"/>
    <circle cx="250" cy="358" r="5.5" fill="{RED}" stroke="{INK}" stroke-width="3.5"/>
    """
    return wrap_svg(body, shadow_y=408, shadow_rx=182, shadow_ry=18)


def card_home_14_aeroplane() -> str:
    """Friendly chunky white-and-peacock-blue passenger aeroplane soaring upward."""
    body = f"""
    <!-- Fluffy soft clouds behind & below -->
    <g>
      <path d="M62,338 C62,318 82,306 98,314 C104,294 134,292 146,310 C166,308 180,324 176,340 C174,348 164,352 152,352 L82,352 C68,352 62,346 62,338 Z"
            fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <path d="M312,356 C312,338 330,326 346,334 C354,316 382,314 394,330 C414,328 426,344 422,358 C420,366 410,368 398,368 L330,368 C318,368 312,364 312,356 Z"
            fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <path d="M120,148 C120,136 132,128 144,132 C152,118 172,120 178,134 C192,132 200,144 196,154 L132,154 C124,154 120,152 120,148 Z"
            fill="#FFFFFF" stroke="{INK}" stroke-width="5.5"/>
    </g>

    <!-- Soft air speed lines behind tail -->
    <path d="M66,274 L112,256" fill="none" stroke="{PEACOCK_LT}" stroke-width="6"/>
    <path d="M84,296 L122,281" fill="none" stroke="{PEACOCK_LT}" stroke-width="5"/>

    <!-- Plane rotated gently upward at -20 degrees -->
    <g transform="translate(260,244) rotate(-20)">
      <!-- Far rear wing -->
      <path d="M-20,-24 L26,-92 Q36,-106 52,-102 Q62,-100 58,-84 L32,-22 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>

      <!-- Tail horizontal stabilizer (back) -->
      <path d="M-158,-8 L-188,-32 Q-196,-38 -182,-42 L-132,-18 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>

      <!-- Big tail vertical fin with magenta stripe -->
      <path d="M-148,-16 L-178,-98 Q-184,-114 -164,-114 L-138,-114 Q-126,-114 -116,-94 L-88,-16 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M-166,-68 L-108,-68 L-120,-96 Q-128,-112 -140,-112 L-164,-112 Q-178,-112 -174,-96 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="6"/>
      <path d="M-158,-46 L-98,-46 L-106,-68 L-166,-68 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>

      <!-- Plump main fuselage -->
      <path d="M-158,10
               C-164,-24 -128,-36 -60,-38
               L84,-38
               C138,-38 174,-16 174,8
               C174,30 144,44 92,44
               L-76,44
               C-132,44 -154,32 -158,10 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="9"/>

      <!-- Peacock-blue belly stripe -->
      <path d="M-152,18
               L164,18
               C152,36 124,44 88,44
               L-76,44
               C-126,44 -146,34 -152,18 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="6"/>

      <!-- Thin magenta cheatline stripe -->
      <path d="M-148,14 L158,14" fill="none" stroke="{MAGENTA}" stroke-width="6"/>

      <!-- Soft white top gloss -->
      <path d="M-92,-24 L72,-24" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.9"/>

      <!-- Rounded cockpit windshield -->
      <path d="M110,-28 L138,-22 Q156,-18 158,-4 L118,-4 Q106,-4 106,-16 Z"
            fill="url(#gSky)" stroke="{INK}" stroke-width="6"/>
      <path d="M122,-22 L144,-14" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>

      <!-- 4 tiny oval sky-blue passenger windows -->
      <ellipse cx="-66" cy="-6" rx="11" ry="13" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="-30" cy="-6" rx="11" ry="13" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="6" cy="-6" rx="11" ry="13" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="42" cy="-6" rx="11" ry="13" fill="url(#gSky)" stroke="{INK}" stroke-width="5"/>
      <!-- Window shine dots -->
      <circle cx="-69" cy="-11" r="3" fill="#FFFFFF"/>
      <circle cx="-33" cy="-11" r="3" fill="#FFFFFF"/>
      <circle cx="3" cy="-11" r="3" fill="#FFFFFF"/>
      <circle cx="39" cy="-11" r="3" fill="#FFFFFF"/>

      <!-- Near swept wing -->
      <path d="M-32,12 L48,104 Q60,118 42,122 Q28,124 14,110 L-80,18 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M-56,16 L24,104 Q32,114 42,114 Q48,114 44,106 L-34,16 Z"
            fill="url(#gPeacock)" opacity="0.25"/>
      <path d="M-40,26 L28,106" fill="none" stroke="{MAGENTA}" stroke-width="5"/>

      <!-- Chunky turbine engine pod beneath near wing -->
      <rect x="-12" y="42" width="56" height="32" rx="16" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>
      <ellipse cx="38" cy="58" rx="9" ry="15" fill="#3D3659" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="38" cy="58" rx="4" ry="6" fill="{STEEL_LT}"/>
      <path d="M-2,52 L24,52" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>
    </g>

    {sparkle(424, 134, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=416, shadow_rx=122, shadow_ry=14)


def card_home_15_auto_rickshaw() -> str:
    """Iconic Indian auto rickshaw (tuk-tuk) in 3/4 view."""
    body = f"""
    <!-- Subtle far rear wheel peek -->
    <circle cx="192" cy="364" r="34" fill="#2A253A" stroke="{INK}" stroke-width="7"/>

    <!-- Interior dark cabin shadow -->
    <path d="M126,184 L320,184 L320,308 L126,308 Z" fill="#3A3154" stroke="{INK}" stroke-width="6"/>
    <!-- Cute passenger seat back & cushion -->
    <rect x="134" y="220" width="44" height="62" rx="12" fill="url(#gBrown)" stroke="{INK}" stroke-width="5.5"/>
    <rect x="134" y="274" width="84" height="26" rx="10" fill="url(#gBrown)" stroke="{INK}" stroke-width="5.5"/>
    <!-- Driver seat + handlebar silhouette -->
    <path d="M274,264 L318,242" fill="none" stroke="{STEEL}" stroke-width="7"/>
    <circle cx="274" cy="264" r="7" fill="{INK}"/>
    <rect x="234" y="258" width="28" height="36" rx="10" fill="url(#gBrown)" stroke="{INK}" stroke-width="5"/>

    <!-- Lower leaf-green iconic rounded body -->
    <path d="M108,260
             L216,260
             Q228,260 232,276
             L244,310
             L292,310
             L308,256
             Q316,238 336,238
             L382,238
             Q408,240 416,272
             L420,318
             Q420,342 394,346
             L122,346
             Q96,346 96,320
             L96,282
             Q96,260 108,260 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="9"/>

    <!-- Classic bright marigold horizontal belt trim -->
    <path d="M100,290 L238,290" fill="none" stroke="{MARIGOLD}" stroke-width="14"/>
    <path d="M300,290 L412,290" fill="none" stroke="{MARIGOLD}" stroke-width="14"/>
    <path d="M100,283 L236,283" fill="none" stroke="{INK}" stroke-width="4.5"/>
    <path d="M100,297 L240,297" fill="none" stroke="{INK}" stroke-width="4.5"/>
    <path d="M300,283 L410,283" fill="none" stroke="{INK}" stroke-width="4.5"/>
    <path d="M298,297 L414,297" fill="none" stroke="{INK}" stroke-width="4.5"/>

    <!-- Marigold canopy support pillars -->
    <line x1="126" y1="262" x2="132" y2="184" stroke="{INK}" stroke-width="11"/>
    <line x1="126" y1="262" x2="132" y2="184" stroke="{MARIGOLD}" stroke-width="4"/>
    <line x1="216" y1="260" x2="220" y2="174" stroke="{INK}" stroke-width="10"/>
    <line x1="216" y1="260" x2="220" y2="174" stroke="{STEEL_LT}" stroke-width="3.5"/>

    <!-- Clear sky-blue curved front windshield with wiper -->
    <path d="M312,174 L378,174 Q394,174 398,194 L406,242 L308,242 Z"
          fill="url(#gSky)" stroke="{INK}" stroke-width="7.5"/>
    <path d="M326,228 L358,186" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.85"/>
    <!-- Tiny windshield wiper -->
    <line x1="364" y1="242" x2="342" y2="206" stroke="{INK}" stroke-width="5"/>
    <circle cx="364" cy="242" r="5" fill="{INK}"/>

    <!-- Bright marigold curved canopy top -->
    <path d="M104,186
             C108,136 168,118 258,118
             C346,118 394,138 400,180
             Q402,192 386,192
             L114,192
             Q102,192 104,186 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>
    <!-- Fabric seam ridges across canopy -->
    <path d="M174,190 Q176,136 206,124" fill="none" stroke="{INK}" stroke-width="5"/>
    <path d="M266,190 Q268,136 286,124" fill="none" stroke="{INK}" stroke-width="5"/>
    <path d="M336,190 Q338,144 352,132" fill="none" stroke="{INK}" stroke-width="5"/>
    <!-- Soft curved highlight on canopy -->
    <path d="M148,142 Q220,126 300,130" fill="none" stroke="#FFF4C2" stroke-width="7" opacity="0.85"/>

    <!-- Curved front steel bumper -->
    <rect x="372" y="330" width="60" height="18" rx="9" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>
    <!-- Side orange reflector lights -->
    <circle cx="348" cy="316" r="8" fill="url(#gOrange)" stroke="{INK}" stroke-width="4.5"/>

    <!-- Classic big round headlight perched on nose -->
    <circle cx="408" cy="264" r="22" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>
    <circle cx="412" cy="264" r="14" fill="#FFF8BE" stroke="{INK}" stroke-width="5"/>
    <circle cx="408" cy="259" r="4.5" fill="#FFFFFF"/>

    <!-- Curved green front mudguard over front wheel -->
    <path d="M318,354 A48,48 0 0 1 406,338 L398,354 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>

    <!-- Rear wheel arch cutout -->
    <path d="M114,346 A42,42 0 0 1 198,346 Z" fill="{INK}"/>

    <!-- Chunky black tires with marigold hubcaps -->
    {_wheel(156, 360, 40, 17, "url(#gMarigold)")}
    {_wheel(362, 364, 38, 16, "url(#gMarigold)")}

    <!-- Tail light on rear -->
    <rect x="92" y="302" width="14" height="22" rx="6" fill="url(#gRed)" stroke="{INK}" stroke-width="5"/>

    {sparkle(426, 134, 12, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=408, shadow_rx=162, shadow_ry=18)


def _bicycle_wheel(cx: float, cy: float, r: float = 76) -> str:
    spokes = []
    for i in range(8):
        ang = i * math.pi / 4.0
        x2 = cx + math.cos(ang) * (r - 14)
        y2 = cy + math.sin(ang) * (r - 14)
        spokes.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{STEEL_DK}" stroke-width="4"/>')
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="20"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="#3D3852" stroke-width="10"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 11:.1f}" fill="none" stroke="{STEEL_LT}" stroke-width="7"/>'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 11:.1f}" fill="none" stroke="{INK}" stroke-width="3.5"/>'
        + "".join(spokes)
        + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>'
        + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{CREAM}" stroke="{INK}" stroke-width="3.5"/>'
    )


def card_home_16_cycle() -> str:
    """Cute plump bright rani-magenta & marigold kid bicycle."""
    body = f"""
    <!-- Rear & Front cute marigold mudguards -->
    <path d="M98,274 A84,84 0 0 1 198,256" fill="none" stroke="{INK}" stroke-width="16"/>
    <path d="M98,274 A84,84 0 0 1 198,256" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
    <path d="M318,252 A84,84 0 0 1 404,258" fill="none" stroke="{INK}" stroke-width="16"/>
    <path d="M318,252 A84,84 0 0 1 404,258" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>

    <!-- Spoked plump wheels -->
    {_bicycle_wheel(144, 326, 74)}
    {_bicycle_wheel(368, 326, 74)}

    <!-- Rear chainstay & seatstay + diamond frame in chunky rani magenta -->
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <!-- Outer ink outlines -->
      <path d="M144,326 L248,326 L196,214 Z" stroke="{INK}" stroke-width="26"/>
      <path d="M248,326 L326,212 L196,214" stroke="{INK}" stroke-width="26"/>
      <path d="M368,326 L316,178" stroke="{INK}" stroke-width="24"/>
      <!-- Magenta inner frame fill -->
      <path d="M144,326 L248,326 L196,214 Z" stroke="{MAGENTA}" stroke-width="12"/>
      <path d="M248,326 L326,212 L196,214" stroke="{MAGENTA}" stroke-width="12"/>
      <!-- Marigold front fork -->
      <path d="M368,326 L316,178" stroke="{MARIGOLD}" stroke-width="11"/>
      <!-- Small top frame sheen -->
      <path d="M208,214 L310,212" stroke="{MAGENTA_LT}" stroke-width="4"/>
    </g>

    <!-- Seat post -->
    <line x1="196" y1="214" x2="184" y2="178" stroke="{INK}" stroke-width="18"/>
    <line x1="196" y1="214" x2="184" y2="178" stroke="{STEEL_LT}" stroke-width="8"/>

    <!-- Plump peacock-blue/teal seat cushion -->
    <path d="M146,166 Q180,160 218,166 Q226,168 224,178 Q220,188 198,188 L156,184 Q140,182 140,174 Q140,168 146,166 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>
    <path d="M156,172 L204,172" fill="none" stroke="#B6F5FF" stroke-width="4"/>

    <!-- Curved handlebars + cute golden bell -->
    <path d="M316,180 L308,148 Q302,130 278,136" fill="none" stroke="{INK}" stroke-width="20"/>
    <path d="M316,180 L308,148 Q302,130 278,136" fill="none" stroke="{STEEL_LT}" stroke-width="9"/>
    <!-- Teal grip -->
    <path d="M286,134 L256,142" stroke="{INK}" stroke-width="22"/>
    <path d="M286,134 L256,142" stroke="{PEACOCK}" stroke-width="10"/>
    <!-- Cute golden bell -->
    <circle cx="304" cy="126" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>
    <circle cx="300" cy="122" r="4" fill="#FFFFFF"/>

    <!-- Marigold chain guard oval -->
    <path d="M144,310 L248,298 A28,28 0 0 1 248,354 L144,342 A16,16 0 0 1 144,310 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>
    <path d="M158,318 L234,310" fill="none" stroke="#FFF2B8" stroke-width="4.5"/>

    <!-- Center crank & chunky pedal -->
    <circle cx="248" cy="326" r="18" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6"/>
    <line x1="248" y1="326" x2="266" y2="366" stroke="{INK}" stroke-width="12"/>
    <line x1="248" y1="326" x2="266" y2="366" stroke="{STEEL_LT}" stroke-width="5"/>
    <rect x="248" y="362" width="38" height="14" rx="7" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>

    <!-- Re-draw wheel axle hubs cleanly on top of stays -->
    <circle cx="144" cy="326" r="13" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>
    <circle cx="368" cy="326" r="13" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>

    {sparkle(386, 152, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=168, shadow_ry=17)


def card_home_17_moon() -> str:
    """Plump joyful smiling golden crescent moon with lavender cloud & 3 stars."""
    extra_defs = """
    <defs>
      <linearGradient id="gLavCloud" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#F6F2FF"/>
        <stop offset="65%" stop-color="#DFD4FA"/>
        <stop offset="100%" stop-color="#C2B0F0"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Soft warm glow halo behind moon -->
    <circle cx="248" cy="222" r="168" fill="url(#gGlow)" opacity="0.65"/>

    <!-- Plump golden crescent moon -->
    <path d="M294,96
             C188,80 104,162 118,266
             C130,352 214,398 302,366
             C338,353 364,328 380,298
             C320,318 248,296 222,238
             C198,182 228,122 294,96 Z"
          fill="url(#gGold)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft inner crescent highlight arc -->
    <path d="M236,118 C172,140 138,200 150,262" fill="none" stroke="#FFF6C4" stroke-width="10" opacity="0.8"/>

    <!-- Peaceful cute closed smiling eye & tiny lashes -->
    <path d="M168,246 Q186,264 206,248" fill="none" stroke="{INK}" stroke-width="7"/>
    <path d="M174,254 L168,263" fill="none" stroke="{INK}" stroke-width="5"/>
    <path d="M188,258 L186,268" fill="none" stroke="{INK}" stroke-width="5"/>

    <!-- Soft rosy cheek -->
    <ellipse cx="198" cy="284" rx="18" ry="11" fill="{BLUSH}" opacity="0.68"/>

    <!-- Happy serene smile curve -->
    <path d="M214,298 Q232,312 248,294" fill="none" stroke="{INK}" stroke-width="6.5"/>

    <!-- Soft pale lavender cloud puff cradling moon bottom -->
    <path d="M118,376
             C96,376 82,360 88,340
             C92,324 108,314 126,318
             C138,290 176,282 198,304
             C218,284 260,288 274,316
             C294,306 320,316 326,336
             C346,336 360,352 356,368
             C352,380 338,386 320,386
             L132,386
             C126,386 122,382 118,376 Z"
          fill="url(#gLavCloud)" stroke="{INK}" stroke-width="8.5"/>
    <!-- Puff highlight curves -->
    <path d="M150,312 Q168,298 188,308" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.85"/>
    <path d="M218,308 Q238,296 258,314" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.8"/>

    <!-- 3 twinkling little stars floating nearby -->
    <path d="{_rounded_star_path(348, 136, 30, 14, 5, -90)}" fill="url(#gGold)" stroke="{INK}" stroke-width="6.5"/>
    <circle cx="342" cy="128" r="4.5" fill="#FFFFFF" opacity="0.85"/>

    <path d="{_rounded_star_path(404, 214, 22, 10, 5, -72)}" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>
    <path d="{_rounded_star_path(114, 152, 20, 9, 5, -108)}" fill="url(#gGold)" stroke="{INK}" stroke-width="5.5"/>
    {sparkle(398, 114, 10, MAGENTA_LT)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=418, shadow_rx=128, shadow_ry=15)


def card_home_18_sun() -> str:
    """Radiant joyful marigold sun with 10 plump alternating teardrop rays."""
    rays = []
    cx, cy = 256, 250
    for i in range(10):
        ang_deg = i * 36.0 - 90.0
        grad = "url(#gGold)" if i % 2 == 0 else "url(#gOrange)"
        rays.append(
            f'<g transform="translate({cx},{cy}) rotate({ang_deg})">'
            f'<path d="M126,0 C126,-24 166,-26 184,0 C166,26 126,24 126,0 Z" '
            f'fill="{grad}" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M140,-7 Q156,-12 168,-4" fill="none" stroke="#FFF4C2" stroke-width="4" opacity="0.8"/>'
            f'</g>'
        )

    body = f"""
    <!-- Soft radial glow halo -->
    <circle cx="{cx}" cy="{cy}" r="208" fill="url(#gGlow)"/>

    <!-- 10 plump alternating rounded teardrop rays -->
    {''.join(rays)}

    <!-- Main radiant plump sun face -->
    <circle cx="{cx}" cy="{cy}" r="110" fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>
    <circle cx="{cx}" cy="{cy}" r="94" fill="url(#gGold)" opacity="0.45"/>

    <!-- Glossy upper-left highlight arc -->
    <path d="M188,200 A84,84 0 0 1 268,162" fill="none" stroke="#FFF7C8" stroke-width="11" opacity="0.85"/>

    <!-- Rosy blush cheeks -->
    {blush(200, 312, 268, 19, 12)}

    <!-- Cute joyful sparkling eyes -->
    {cute_eyes(218, 294, 238, 12.5, happy=False)}

    <!-- Gentle playful brows -->
    <path d="M204,212 Q218,202 232,212" fill="none" stroke="{INK}" stroke-width="5"/>
    <path d="M280,212 Q294,202 308,212" fill="none" stroke="{INK}" stroke-width="5"/>

    <!-- Big happy curved smile -->
    <path d="M226,274 Q256,312 286,274" fill="none" stroke="{INK}" stroke-width="7.5"/>
    """
    return wrap_svg(body, shadow_y=438, shadow_rx=104, shadow_ry=12)


def card_home_19_star() -> str:
    """Chunky puffy rounded golden five-pointed star with joyful face & sparkles."""
    outer = _rounded_star_path(256, 250, 166, 86, 5, -90)
    inner = _rounded_star_path(256, 250, 134, 70, 5, -90)
    body = f"""
    <!-- Soft golden glow halo -->
    <circle cx="256" cy="248" r="196" fill="url(#gGlow)" opacity="0.75"/>

    <!-- Chunky puffy rounded star body -->
    <path d="{outer}" fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>

    <!-- Inner bright golden puffy face bevel -->
    <path d="{inner}" fill="url(#gGold)" opacity="0.68"/>

    <!-- Glossy highlight facet arcs on upper arms -->
    <path d="M242,130 Q254,108 264,132" fill="none" stroke="#FFF9D2" stroke-width="9" opacity="0.85"/>
    <path d="M138,208 Q128,208 158,206" fill="none" stroke="#FFF9D2" stroke-width="8" opacity="0.8"/>

    <!-- Rosy blush cheeks -->
    {blush(206, 306, 272, 17, 11)}

    <!-- Joyful smiling happy eyes -->
    {cute_eyes(222, 290, 246, 13, happy=True)}

    <!-- Cute joyful big smile -->
    <path d="M236,276 Q256,304 276,276 Z" fill="{RED_DK}" stroke="{INK}" stroke-width="5.5"/>
    <path d="M246,288 Q256,283 266,288 Q256,298 246,288 Z" fill="#FF8CA3"/>

    <!-- 3 surrounding twinkle sparkles -->
    {sparkle(114, 118, 17, MARIGOLD)}
    {sparkle(406, 128, 14, PEACOCK_LT)}
    {sparkle(412, 346, 16, MAGENTA_LT)}
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=114, shadow_ry=14)


def card_home_20_rain() -> str:
    """Fluffy periwinkle/sky rain cloud dropping 7 glossy peacock-blue raindrops onto a ripple."""
    extra_defs = """
    <defs>
      <linearGradient id="gRainCloud" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#EBF7FF"/>
        <stop offset="55%" stop-color="#A8DAFA"/>
        <stop offset="100%" stop-color="#6EAEE6"/>
      </linearGradient>
    </defs>
    """
    drops = [
        (146, 292, 24, 38),
        (206, 326, 26, 42),
        (256, 296, 24, 38),
        (308, 330, 26, 42),
        (364, 294, 24, 38),
        (168, 366, 22, 34),
        (344, 370, 22, 34),
    ]
    drop_svg = []
    for dx, dy, w, h in drops:
        drop_svg.append(
            f'<path d="{_teardrop_path(dx, dy, w, h)}" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>'
            f'<ellipse cx="{dx - w * 0.16:.1f}" cy="{dy + h * 0.06:.1f}" rx="{w * 0.12:.1f}" ry="{h * 0.14:.1f}" '
            f'transform="rotate(-14 {dx - w * 0.16:.1f} {dy + h * 0.06:.1f})" fill="#D2FAFF"/>'
        )

    body = f"""
    <!-- Cheerful tiny leaf-green puddle ripple at bottom -->
    <ellipse cx="256" cy="404" rx="116" ry="20" fill="url(#gGreen)" stroke="{INK}" stroke-width="7"/>
    <ellipse cx="256" cy="403" rx="72" ry="11" fill="none" stroke="{GREEN_LT}" stroke-width="5"/>
    <ellipse cx="256" cy="402" rx="34" ry="5.5" fill="none" stroke="#E4FFF0" stroke-width="4"/>

    <!-- 7 glossy peacock-blue raindrops -->
    {''.join(drop_svg)}

    <!-- Fluffy plump sky-blue/periwinkle rain cloud -->
    <path d="M126,252
             C86,252 68,220 82,188
             C90,168 112,158 134,162
             C144,114 196,94 238,118
             C260,82 326,84 348,128
             C372,118 402,134 406,162
             C434,166 446,196 436,222
             C428,244 406,252 384,252
             Z"
          fill="url(#gRainCloud)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft top cloud highlights -->
    <path d="M158,150 C170,122 206,112 230,128" fill="none" stroke="#FFFFFF" stroke-width="9" opacity="0.88"/>
    <path d="M262,120 C282,98 320,104 334,132" fill="none" stroke="#FFFFFF" stroke-width="8" opacity="0.85"/>
    <path d="M104,196 C106,178 120,170 132,172" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.8"/>

    <!-- Subtle belly shade -->
    <path d="M128,238 L382,238" fill="none" stroke="#5393CE" stroke-width="8" opacity="0.4"/>

    <!-- Cute calm cloud face -->
    {blush(198, 314, 212, 16, 10)}
    {cute_eyes(218, 294, 190, 10.5, happy=False)}
    <path d="M238,214 Q256,228 274,214" fill="none" stroke="{INK}" stroke-width="6.5"/>
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=424, shadow_rx=122, shadow_ry=12)


def card_home_21_tree() -> str:
    """Lush big round leaf-green Indian mango tree with 3 golden-orange mangoes."""
    def mango_badge(mx: float, my: float, rot: float) -> str:
        return (
            f'<g transform="translate({mx:.1f},{my:.1f}) rotate({rot})">'
            f'<path d="M0,-18 C16,-16 20,6 10,18 C2,26 -10,20 -12,10 C-16,-4 -12,-18 0,-18 Z" '
            f'fill="url(#gOrange)" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-2,-14 C6,-14 10,-4 8,6 C2,2 -6,-4 -2,-14 Z" fill="{MARIGOLD_LT}" opacity="0.85"/>'
            f'<circle cx="-5" cy="-6" r="3" fill="#FFF7C8"/>'
            f'</g>'
        )

    body = f"""
    <!-- Lush ground grass tuft -->
    {grass_tuft(256, 408, 196)}

    <!-- Sturdy curved warm-brown trunk with little roots -->
    <path d="M214,406
             Q226,356 226,282
             L286,282
             Q286,356 302,406
             Q278,398 264,408
             Q252,398 238,408
             Q226,400 214,406 Z"
          fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
    <!-- Root & bark curves -->
    <path d="M242,306 Q236,342 246,368" fill="none" stroke="{BROWN_DK}" stroke-width="5.5"/>
    <path d="M270,322 Q278,354 268,382" fill="none" stroke="{BROWN_DK}" stroke-width="5.5"/>
    <path d="M236,294 L232,272" stroke="{BROWN_DK}" stroke-width="6"/>
    <path d="M276,296 L284,274" stroke="{BROWN_DK}" stroke-width="6"/>

    <!-- Back darker foliage shadow puffs -->
    <circle cx="152" cy="240" r="64" fill="{GREEN_DK}" stroke="{INK}" stroke-width="8.5"/>
    <circle cx="360" cy="240" r="64" fill="{GREEN_DK}" stroke="{INK}" stroke-width="8.5"/>
    <circle cx="256" cy="260" r="76" fill="{GREEN_DK}" stroke="{INK}" stroke-width="8.5"/>

    <!-- Main lush scalloped leaf-green canopy silhouette -->
    <path d="M138,266
             C96,262 84,218 106,190
             C96,154 128,124 164,132
             C176,94 218,78 256,94
             C294,76 340,94 348,132
             C386,126 416,156 406,192
             C428,220 414,264 374,266
             C358,292 322,302 296,286
             C276,304 236,304 216,286
             C190,302 152,292 138,266 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="9"/>

    <!-- Layered brighter foliage highlight clouds -->
    <path d="M134,174 C144,138 182,126 206,144" fill="none" stroke="{GREEN_LT}" stroke-width="14" opacity="0.8"/>
    <path d="M214,116 C236,96 278,96 298,118" fill="none" stroke="{GREEN_LT}" stroke-width="14" opacity="0.85"/>
    <path d="M316,144 C346,136 376,152 380,176" fill="none" stroke="{GREEN_LT}" stroke-width="12" opacity="0.72"/>
    <!-- Decorative foliage scallop arcs -->
    <path d="M168,236 Q186,252 206,238" fill="none" stroke="{GREEN_DK}" stroke-width="5.5"/>
    <path d="M292,248 Q312,262 332,248" fill="none" stroke="{GREEN_DK}" stroke-width="5.5"/>
    <path d="M242,172 Q262,188 282,174" fill="none" stroke="{GREEN_DK}" stroke-width="5.5"/>

    <!-- 3 golden-orange ripe mangoes peeking in the leaves -->
    {mango_badge(186, 206, -18)}
    {mango_badge(326, 204, 20)}
    {mango_badge(256, 134, -8)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=148, shadow_ry=18)


def card_home_22_flower() -> str:
    """Gorgeous plump blooming rani-magenta Indian hibiscus/lotus flower."""
    def lotus_petal(cx: float, cy: float, angle_deg: float, length: float, width: float, grad: str, sw: float = 8.0) -> str:
        return (
            f'<g transform="translate({cx},{cy}) rotate({angle_deg})">'
            f'<path d="M0,0 C{-width:.1f},{-length * 0.35:.1f} {-width * 0.9:.1f},{-length * 0.92:.1f} 0,{-length:.1f} '
            f'C{width * 0.9:.1f},{-length * 0.92:.1f} {width:.1f},{-length * 0.35:.1f} 0,0 Z" '
            f'fill="{grad}" stroke="{INK}" stroke-width="{sw}"/>'
            f'<path d="M0,{-length * 0.22:.1f} L0,{-length * 0.72:.1f}" fill="none" stroke="#FFBCD8" stroke-width="4.5" opacity="0.72"/>'
            f'</g>'
        )

    stamens = []
    for i in range(8):
        ang = i * math.pi / 4.0
        sx = 256 + math.cos(ang) * 28
        sy = 198 + math.sin(ang) * 28
        stamens.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="7.5" fill="url(#gOrange)" stroke="{INK}" stroke-width="3.5"/>')

    body = f"""
    <!-- Curved lush green stem -->
    <path d="M256,246 Q244,334 256,406" fill="none" stroke="{INK}" stroke-width="24"/>
    <path d="M256,246 Q244,334 256,406" fill="none" stroke="{GREEN}" stroke-width="11"/>

    <!-- Two big veined leaf-green leaves flanking stem -->
    <g transform="translate(248,354) rotate(-52)">
      <path d="M0,0 C-38,-22 -46,-82 0,-112 C46,-82 38,-22 0,0 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>
      <path d="M0,-10 L0,-86" fill="none" stroke="{GREEN_DK}" stroke-width="5"/>
      <path d="M0,-38 L-18,-56 M0,-54 L18,-72" fill="none" stroke="{GREEN_DK}" stroke-width="4.5"/>
      <path d="M-16,-62 C-14,-78 -6,-88 0,-94" fill="none" stroke="{GREEN_LT}" stroke-width="5" opacity="0.8"/>
    </g>
    <g transform="translate(254,344) rotate(56)">
      <path d="M0,0 C-38,-22 -46,-82 0,-112 C46,-82 38,-22 0,0 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>
      <path d="M0,-10 L0,-86" fill="none" stroke="{GREEN_DK}" stroke-width="5"/>
      <path d="M0,-38 L-18,-56 M0,-54 L18,-72" fill="none" stroke="{GREEN_DK}" stroke-width="4.5"/>
      <path d="M16,-62 C14,-78 6,-88 0,-94" fill="none" stroke="{GREEN_LT}" stroke-width="5" opacity="0.8"/>
    </g>

    <!-- Back layer of 5 plump deeper-magenta petals -->
    {lotus_petal(256, 198, 36, 114, 52, MAGENTA_DK, 8)}
    {lotus_petal(256, 198, 108, 114, 52, MAGENTA_DK, 8)}
    {lotus_petal(256, 198, 180, 104, 48, MAGENTA_DK, 8)}
    {lotus_petal(256, 198, 252, 114, 52, MAGENTA_DK, 8)}
    {lotus_petal(256, 198, 324, 114, 52, MAGENTA_DK, 8)}

    <!-- Front layer of 5 bright blooming rani-magenta petals -->
    {lotus_petal(256, 198, 0, 118, 56, "url(#gMagenta)", 8.5)}
    {lotus_petal(256, 198, 72, 116, 54, "url(#gMagenta)", 8.5)}
    {lotus_petal(256, 198, 144, 110, 50, "url(#gMagenta)", 8.5)}
    {lotus_petal(256, 198, 216, 110, 50, "url(#gMagenta)", 8.5)}
    {lotus_petal(256, 198, 288, 116, 54, "url(#gMagenta)", 8.5)}

    <!-- Bright golden center dome + stamen dots -->
    <circle cx="256" cy="198" r="42" fill="url(#gGold)" stroke="{INK}" stroke-width="7.5"/>
    {''.join(stamens)}
    <circle cx="256" cy="198" r="16" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>
    <circle cx="250" cy="192" r="5" fill="#FFF7C8"/>

    {sparkle(384, 120, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=112, shadow_ry=15)


def card_home_23_umbrella() -> str:
    """Cheerful wide-open scalloped dome umbrella with wood J-handle & bouncing raindrops."""
    body = f"""
    <!-- Umbrella tilted very slightly for playful storybook charm -->
    <g transform="translate(256,246) rotate(-7)">
      <!-- Rounded golden top finial tip -->
      <path d="M-9,-128 L-9,-152 Q-9,-164 0,-164 Q9,-164 9,-152 L9,-128 Z"
            fill="url(#gGold)" stroke="{INK}" stroke-width="7"/>

      <!-- Sturdy shaft descending to curved warm-wood J-handle -->
      <line x1="0" y1="20" x2="0" y2="132" stroke="{INK}" stroke-width="18"/>
      <line x1="0" y1="20" x2="0" y2="132" stroke="{STEEL_LT}" stroke-width="6.5"/>
      <!-- Warm wood J-handle -->
      <path d="M0,126 L0,142 C0,174 -46,174 -46,144 L-46,134"
            fill="none" stroke="{INK}" stroke-width="26"/>
      <path d="M0,126 L0,142 C0,174 -46,174 -46,144 L-46,134"
            fill="none" stroke="url(#gWood)" stroke-width="12"/>

      <!-- Panel 1 (leftmost): Peacock -->
      <path d="M0,-130 C-102,-130 -164,-52 -166,22 Q-130,0 -96,22 C-96,-48 -58,-118 0,-130 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="7.5"/>
      <!-- Panel 2: Marigold -->
      <path d="M0,-130 C-58,-118 -96,-48 -96,22 Q-64,0 -32,22 C-32,-48 -18,-118 0,-130 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>
      <!-- Panel 3 (center): Rani Magenta -->
      <path d="M0,-130 C-18,-118 -32,-48 -32,22 Q0,0 32,22 C32,-48 18,-118 0,-130 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="7"/>
      <!-- Panel 4: Peacock -->
      <path d="M0,-130 C18,-118 32,-48 32,22 Q64,0 96,22 C96,-48 58,-118 0,-130 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>
      <!-- Panel 5 (rightmost): Marigold -->
      <path d="M0,-130 C58,-118 96,-48 96,22 Q130,0 166,22 C164,-52 102,-130 0,-130 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>

      <!-- Re-draw unified thick outer dome silhouette border -->
      <path d="M-166,22 C-164,-52 -102,-130 0,-130 C102,-130 164,-52 166,22"
            fill="none" stroke="{INK}" stroke-width="9"/>

      <!-- Glossy curved canopy highlight -->
      <path d="M-120,-42 C-104,-82 -66,-108 -34,-114" fill="none" stroke="#FFFFFF" stroke-width="8" opacity="0.65"/>

      <!-- Rounded brass rib tip beads -->
      <circle cx="-166" cy="22" r="7" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>
      <circle cx="-96" cy="22" r="6" fill="url(#gGold)" stroke="{INK}" stroke-width="4"/>
      <circle cx="-32" cy="22" r="6" fill="url(#gGold)" stroke="{INK}" stroke-width="4"/>
      <circle cx="32" cy="22" r="6" fill="url(#gGold)" stroke="{INK}" stroke-width="4"/>
      <circle cx="96" cy="22" r="6" fill="url(#gGold)" stroke="{INK}" stroke-width="4"/>
      <circle cx="166" cy="22" r="7" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>
    </g>

    <!-- 3 playful raindrops bouncing off top -->
    <g>
      <path d="{_teardrop_path(132, 118, 18, 28)}" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M148,144 Q158,136 164,148" fill="none" stroke="{PEACOCK}" stroke-width="4.5"/>

      <path d="{_teardrop_path(346, 98, 20, 30)}" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M332,126 Q324,116 318,128" fill="none" stroke="{PEACOCK}" stroke-width="4.5"/>

      <path d="{_teardrop_path(404, 152, 17, 26)}" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
    </g>
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=112, shadow_ry=14)


def card_home_24_glasses() -> str:
    """Cute chunky rounded eyeglasses with marigold/deep-indigo thick frames."""
    body = f"""
    <!-- Tilted playfully -->
    <g transform="translate(256,260) rotate(-6)">
      <!-- Curved side temples tucked neatly behind -->
      <path d="M-158,-8 L-126,-92 Q-116,-116 -92,-106 L-78,-98"
            fill="none" stroke="{INK}" stroke-width="22"/>
      <path d="M-158,-8 L-126,-92 Q-116,-116 -92,-106 L-78,-98"
            fill="none" stroke="{MARIGOLD}" stroke-width="10"/>

      <path d="M158,-8 L126,-92 Q116,-116 92,-106 L78,-98"
            fill="none" stroke="{INK}" stroke-width="22"/>
      <path d="M158,-8 L126,-92 Q116,-116 92,-106 L78,-98"
            fill="none" stroke="{MARIGOLD}" stroke-width="10"/>

      <!-- Outer end-piece hinges -->
      <rect x="-176" y="-22" width="28" height="26" rx="10" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>
      <rect x="148" y="-22" width="28" height="26" rx="10" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>

      <!-- Arched nose bridge -->
      <path d="M-26,-4 Q0,-30 26,-4" fill="none" stroke="{INK}" stroke-width="24"/>
      <path d="M-26,-4 Q0,-30 26,-4" fill="none" stroke="{MARIGOLD}" stroke-width="11"/>

      <!-- Left thick marigold & deep-indigo frame -->
      <circle cx="-88" cy="14" r="76" fill="{INK}"/>
      <circle cx="-88" cy="14" r="68" fill="url(#gMarigold)" stroke="{INK}" stroke-width="3"/>
      <!-- Left glossy sky-blue lens -->
      <circle cx="-88" cy="14" r="52" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Diagonal white shine reflections -->
      <path d="M-120,38 L-72,-24" fill="none" stroke="#FFFFFF" stroke-width="12" opacity="0.82"/>
      <path d="M-98,46 L-56,-8" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.72"/>

      <!-- Right thick marigold & deep-indigo frame -->
      <circle cx="88" cy="14" r="76" fill="{INK}"/>
      <circle cx="88" cy="14" r="68" fill="url(#gMarigold)" stroke="{INK}" stroke-width="3"/>
      <!-- Right glossy sky-blue lens -->
      <circle cx="88" cy="14" r="52" fill="url(#gSky)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Diagonal white shine reflections -->
      <path d="M56,38 L104,-24" fill="none" stroke="#FFFFFF" stroke-width="12" opacity="0.82"/>
      <path d="M78,46 L120,-8" fill="none" stroke="#FFFFFF" stroke-width="6" opacity="0.72"/>

      <!-- Tiny rivet dots on hinge corners -->
      <circle cx="-164" cy="-9" r="3.5" fill="{CREAM}"/>
      <circle cx="164" cy="-9" r="3.5" fill="{CREAM}"/>
    </g>

    {sparkle(414, 152, 13, MARIGOLD)}
    {sparkle(98, 178, 10, PEACOCK_LT)}
    """
    return wrap_svg(body, shadow_y=396, shadow_rx=148, shadow_ry=16)


def card_home_25_cap() -> str:
    """Sporty bright peacock-blue and marigold baseball sun cap in 3/4 view."""
    body = f"""
    <g transform="translate(248,258) rotate(-4)">
      <!-- Dark inner underside of curved visor brim -->
      <path d="M12,48 C78,48 164,46 196,64 C180,82 104,88 30,66 Z"
            fill="{MARIGOLD_DK}" stroke="{INK}" stroke-width="7"/>

      <!-- Plump rounded main crown (peacock-blue) -->
      <path d="M-158,38
               C-158,-68 -86,-126 12,-126
               C98,-126 146,-68 148,36
               Q84,56 -20,58
               Q-114,58 -158,38 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="9"/>

      <!-- Marigold side/front sporty accent panel -->
      <path d="M-16,-125
               C58,-124 114,-74 128,38
               L38,54
               C30,-48 10,-110 -16,-125 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>

      <!-- Panel seam stitch curves -->
      <path d="M-16,-125 C-68,-94 -94,-32 -98,48" fill="none" stroke="{INK}" stroke-width="5.5"/>
      <path d="M-16,-125 C-52,-94 -76,-30 -80,48" fill="none" stroke="#B6F4FF" stroke-width="4" stroke-dasharray="9 9"/>
      <path d="M-16,-125 C12,-112 36,-48 44,50" fill="none" stroke="#FFF2BA" stroke-width="4" stroke-dasharray="9 9"/>

      <!-- Soft glossy highlight arc on crown -->
      <path d="M-118,-26 C-108,-74 -74,-100 -42,-106" fill="none" stroke="#D2FAFF" stroke-width="10" opacity="0.72"/>

      <!-- Tiny embroidered ventilation eyelet dot -->
      <circle cx="-46" cy="-58" r="6" fill="{PEACOCK_DK}" stroke="{INK}" stroke-width="4"/>
      <circle cx="58" cy="-58" r="6" fill="{MARIGOLD_DK}" stroke="{INK}" stroke-width="4"/>

      <!-- Rounded top marigold button -->
      <ellipse cx="-16" cy="-128" rx="22" ry="12" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
      <path d="M-24,-130 L-10,-130" fill="none" stroke="#FFF5C4" stroke-width="4"/>

      <!-- Chunky curved marigold visor brim sweeping front-right -->
      <path d="M-22,42
               C48,18 148,18 198,46
               C210,53 206,68 186,70
               C116,74 36,68 -24,58
               Q-32,48 -22,42 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>

      <!-- Decorative stitch lines along brim -->
      <path d="M2,48 C68,32 140,34 182,52" fill="none" stroke="{ORANGE_DK}" stroke-width="4.5" stroke-dasharray="10 9"/>
      <path d="M10,58 C68,46 138,48 176,60" fill="none" stroke="#FFF2BA" stroke-width="4.5" opacity="0.8"/>

      <!-- Lower band trim at back -->
      <path d="M-156,28 Q-92,48 -24,46" fill="none" stroke="{INK}" stroke-width="6"/>
    </g>

    {sparkle(414, 148, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=396, shadow_rx=148, shadow_ry=17)


def card_home_26_milk() -> str:
    """Tall plump clear glass brimming with creamy white milk on a tiny saucer."""
    extra_defs = """
    <defs>
      <linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#DDF6FF" stop-opacity="0.95"/>
        <stop offset="25%" stop-color="#FFFFFF" stop-opacity="0.9"/>
        <stop offset="78%" stop-color="#C9EEFC" stop-opacity="0.85"/>
        <stop offset="100%" stop-color="#9BDDF6" stop-opacity="0.95"/>
      </linearGradient>
      <linearGradient id="gMilk" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#FFFFFF"/>
        <stop offset="68%" stop-color="#FFFDF7"/>
        <stop offset="100%" stop-color="#EFE7D5"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Cute little saucer plate underneath -->
    <ellipse cx="256" cy="390" rx="134" ry="26" fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>
    <ellipse cx="256" cy="384" rx="110" ry="18" fill="url(#gCream)" stroke="{INK}" stroke-width="5.5"/>

    <!-- Plump clear glass outer body -->
    <path d="M168,122
             L344,122
             L322,364
             Q320,384 256,384
             Q192,384 190,364 Z"
          fill="url(#gGlass)" stroke="{INK}" stroke-width="9"/>

    <!-- Heavy clear glass bottom thickness -->
    <path d="M192,348 Q256,368 320,348 L319,362 Q316,380 256,380 Q196,380 193,362 Z"
          fill="#B6E6F9" opacity="0.8"/>

    <!-- Creamy pure white milk fill -->
    <path d="M180,174
             L332,174
             L316,342
             Q314,358 256,358
             Q198,358 196,342 Z"
          fill="url(#gMilk)" stroke="{INK}" stroke-width="5.5"/>

    <!-- Curved creamy meniscus top surface -->
    <ellipse cx="256" cy="174" rx="76" ry="20" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
    <path d="M202,174 Q238,162 276,164" fill="none" stroke="#EAE2D2" stroke-width="4" opacity="0.8"/>

    <!-- Glass top rim ellipse (clear open brim) -->
    <ellipse cx="256" cy="122" rx="88" ry="22" fill="url(#gSky)" fill-opacity="0.38" stroke="{INK}" stroke-width="8.5"/>
    <path d="M188,118 Q256,102 324,118" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.8"/>

    <!-- Glossy vertical glass reflection streaks -->
    <path d="M202,188 L216,336" fill="none" stroke="#FFFFFF" stroke-width="14" opacity="0.92"/>
    <path d="M226,204 L236,322" fill="none" stroke="#FFFFFF" stroke-width="5.5" opacity="0.82"/>
    <!-- Subtle right edge blue glass reflection -->
    <path d="M318,186 L304,332" fill="none" stroke="{SKY}" stroke-width="8" opacity="0.45"/>

    <!-- Soft sparkles showing fresh clean milk -->
    {sparkle(386, 152, 18, MARIGOLD)}
    {sparkle(128, 224, 14, PEACOCK_LT)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=416, shadow_rx=122, shadow_ry=14)


def card_home_27_banana() -> str:
    """Adorable ripe plump marigold-yellow banana partially peeled back with 3 curved petals."""
    body = f"""
    <!-- Tilted playfully -->
    <g transform="translate(256,262) rotate(-6)">
      <!-- Back peel petal peaking up behind fruit -->
      <path d="M-34,-22 C-52,-70 -20,-108 16,-94 C42,-84 44,-36 32,-12 Z"
            fill="{MARIGOLD_DK}" stroke="{INK}" stroke-width="7"/>

      <!-- Exposed plump creamy ivory banana fruit -->
      <path d="M-34,12
               C-36,-48 -28,-112 -14,-138
               Q0,-158 18,-146
               C36,-132 42,-68 38,14 Z"
            fill="#FFF7DE" stroke="{INK}" stroke-width="8.5"/>
      <!-- Soft creamy fruit shade + highlight ridge -->
      <path d="M14,-140 C26,-110 30,-48 26,8" fill="none" stroke="#EAD5A2" stroke-width="10" opacity="0.65"/>
      <path d="M-12,-122 C-16,-78 -16,-32 -14,2" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.9"/>
      <!-- Tiny brown blossom tip dot at top -->
      <ellipse cx="4" cy="-148" rx="9" ry="6" fill="{BROWN_DK}" stroke="{INK}" stroke-width="4"/>

      <!-- Lower unpeeled marigold banana body -->
      <path d="M-40,10 L44,10 Q46,96 28,136 Q16,156 0,156 Q-18,156 -28,134 Q-42,96 -40,10 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M-18,36 Q-20,88 -12,126" fill="none" stroke="#FFF2B8" stroke-width="7" opacity="0.8"/>

      <!-- Left drooping curved peel petal -->
      <path d="M-36,12
               C-68,-44 -116,-50 -142,-8
               C-150,6 -140,26 -124,22
               C-102,16 -84,2 -60,26
               Q-44,44 -28,46 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
      <!-- Inner pale-cream peel underside on left -->
      <path d="M-36,12 C-66,-38 -108,-42 -128,-10 C-102,-22 -72,-6 -36,24 Z"
            fill="#FFF2CC" stroke="{INK}" stroke-width="5"/>

      <!-- Right drooping curved peel petal -->
      <path d="M36,12
               C74,-42 126,-38 148,8
               C156,24 144,40 128,34
               C108,26 88,10 62,32
               Q46,46 30,46 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
      <!-- Inner pale-cream peel underside on right -->
      <path d="M36,12 C70,-34 112,-30 132,6 C106,-10 74,0 38,26 Z"
            fill="#FFF2CC" stroke="{INK}" stroke-width="5"/>

      <!-- Center front drooping curl petal -->
      <path d="M-34,12
               Q0,-2 34,12
               C42,50 28,88 0,104
               C-28,88 -42,50 -34,12 Z"
            fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>
      <!-- Inner cream curl edge showing rolled-over peel top -->
      <path d="M-30,14 Q0,-2 30,14 Q0,24 -30,14 Z" fill="#FFF4D2" stroke="{INK}" stroke-width="4.5"/>
      <!-- Soft front petal shine -->
      <path d="M-16,38 Q-14,68 -6,84" fill="none" stroke="#FFF9D2" stroke-width="6" opacity="0.85"/>

      <!-- Cute chunky brown stem base -->
      <path d="M-16,144 L16,144 L20,164 Q20,174 0,174 Q-20,174 -20,164 Z"
            fill="url(#gBrown)" stroke="{INK}" stroke-width="7"/>
      <!-- Cute tiny brown peel tips -->
      <circle cx="-134" cy="10" r="6.5" fill="{BROWN_DK}"/>
      <circle cx="138" cy="24" r="6.5" fill="{BROWN_DK}"/>
    </g>

    {sparkle(382, 118, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=106, shadow_ry=15)


def card_home_28_apple() -> str:
    """Plump shiny juicy red apple with smooth heart-like contour, stem & 2 crisp leaves."""
    extra_defs = """
    <defs>
      <radialGradient id="gApple" cx="35%" cy="32%" r="68%">
        <stop offset="0%" stop-color="#FF7F88"/>
        <stop offset="45%" stop-color="#E53946"/>
        <stop offset="100%" stop-color="#A61926"/>
      </radialGradient>
    </defs>
    """
    body = f"""
    <!-- Sturdy curved brown stem -->
    <path d="M254,164 C252,126 266,94 282,84" fill="none" stroke="{INK}" stroke-width="24"/>
    <path d="M254,164 C252,126 266,94 282,84" fill="none" stroke="url(#gBrown)" stroke-width="11"/>

    <!-- Two crisp veined leaf-green leaves flanking stem -->
    <g transform="translate(268,128) rotate(56)">
      <path d="M0,0 C-34,-20 -42,-78 0,-106 C42,-78 34,-20 0,0 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>
      <path d="M0,-8 L0,-82" fill="none" stroke="{GREEN_DK}" stroke-width="5"/>
      <path d="M0,-34 L-16,-50 M0,-50 L16,-66" fill="none" stroke="{GREEN_DK}" stroke-width="4.5"/>
      <path d="M-15,-54 C-14,-70 -6,-82 0,-88" fill="none" stroke="{GREEN_LT}" stroke-width="5" opacity="0.82"/>
    </g>
    <g transform="translate(248,136) rotate(-58)">
      <path d="M0,0 C-24,-14 -30,-54 0,-74 C30,-54 24,-14 0,0 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="7.5"/>
      <path d="M0,-6 L0,-56" fill="none" stroke="{GREEN_DK}" stroke-width="4.5"/>
      <path d="M10,-36 C9,-48 4,-56 0,-60" fill="none" stroke="{GREEN_LT}" stroke-width="4" opacity="0.8"/>
    </g>

    <!-- Plump juicy heart-contoured red apple -->
    <path d="M256,164
             C212,136 118,144 108,240
             C98,326 154,394 216,404
             C236,408 248,396 256,396
             C264,396 276,408 296,404
             C358,394 414,326 404,240
             C394,144 300,136 256,164 Z"
          fill="url(#gApple)" stroke="{INK}" stroke-width="9"/>

    <!-- Dimple smile line at stem hollow -->
    <path d="M222,166 Q256,184 290,166" fill="none" stroke="{INK}" stroke-width="6.5"/>

    <!-- Soft darker shading arc along lower right contour -->
    <path d="M356,312 C340,350 308,378 274,386" fill="none" stroke="{RED_DK}" stroke-width="12" opacity="0.45"/>

    <!-- Glossy white curved highlight crescent + dot -->
    <path d="M168,200 C142,226 138,266 150,294" fill="none" stroke="#FFFFFF" stroke-width="15" opacity="0.88"/>
    <circle cx="164" cy="322" r="8" fill="#FFFFFF" opacity="0.86"/>

    {sparkle(408, 152, 14, MARIGOLD)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=414, shadow_rx=118, shadow_ry=15)


def card_home_29_mango() -> str:
    """Classic plump curved Indian Alphonso mango blending marigold to sunset-orange cheek blush."""
    extra_defs = """
    <defs>
      <linearGradient id="gMango" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#FFE46B"/>
        <stop offset="48%" stop-color="#FFAE1A"/>
        <stop offset="82%" stop-color="#F26A1B"/>
        <stop offset="100%" stop-color="#E54D3E"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Fresh long graceful green mango leaf arching right -->
    <g transform="translate(274,132) rotate(56)">
      <path d="M0,0 C-30,-30 -34,-128 0,-168 C34,-128 30,-30 0,0 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>
      <path d="M0,-10 L0,-142" fill="none" stroke="{GREEN_DK}" stroke-width="5"/>
      <path d="M0,-44 L-16,-64 M0,-74 L16,-94 M0,-104 L-14,-122" fill="none" stroke="{GREEN_DK}" stroke-width="4.5"/>
      <path d="M-12,-96 C-12,-120 -6,-136 0,-146" fill="none" stroke="{GREEN_LT}" stroke-width="5" opacity="0.85"/>
    </g>

    <!-- Sturdy curved woody brown stem -->
    <path d="M262,148 C264,116 254,94 238,84" fill="none" stroke="{INK}" stroke-width="22"/>
    <path d="M262,148 C264,116 254,94 238,84" fill="none" stroke="url(#gBrown)" stroke-width="10"/>

    <!-- Plump curved Indian Alphonso mango silhouette with joyful beak tip -->
    <path d="M276,138
             C188,128 112,216 118,308
             C124,380 184,412 248,402
             C304,394 342,374 364,344
             C372,332 362,320 348,324
             C318,332 316,294 344,264
             C382,222 366,146 276,138 Z"
          fill="url(#gMango)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft sunset rosy blush highlight on upper belly -->
    <ellipse cx="304" cy="212" rx="44" ry="52" fill="{ORANGE}" opacity="0.28"/>

    <!-- Glossy white curved highlight crescent -->
    <path d="M180,206 C152,238 148,284 162,318" fill="none" stroke="#FFFFFF" stroke-width="15" opacity="0.85"/>
    <circle cx="176" cy="342" r="7.5" fill="#FFFFFF" opacity="0.82"/>

    <!-- Cute stem dimple arc -->
    <path d="M242,148 Q264,158 286,146" fill="none" stroke="{INK}" stroke-width="5.5"/>

    {sparkle(114, 152, 14, MARIGOLD)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=414, shadow_rx=122, shadow_ry=15)


def card_home_30_biscuit() -> str:
    """Yummy chunky round golden-brown baked biscuit/cookie with scalloped rim & choc-chips."""
    extra_defs = """
    <defs>
      <radialGradient id="gCookie" cx="38%" cy="34%" r="70%">
        <stop offset="0%" stop-color="#FFE196"/>
        <stop offset="58%" stop-color="#EDA84C"/>
        <stop offset="100%" stop-color="#B96F24"/>
      </radialGradient>
    </defs>
    """
    rim_path = _scalloped_circle_path(0, 0, 142, 13, 14)
    chips = [
        (-56, -48, 16, 12, -20),
        (16, -68, 15, 11, 24),
        (72, -16, 16, 12, 12),
        (-74, 28, 15, 12, -32),
        (-8, -4, 18, 13, 8),
        (46, 48, 16, 12, -16),
        (-24, 72, 15, 11, 28),
    ]
    chip_svg = []
    for cx, cy, rx, ry, rot in chips:
        chip_svg.append(
            f'<g transform="translate({cx},{cy}) rotate({rot})">'
            f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{BROWN_DK}" stroke="{INK}" stroke-width="5"/>'
            f'<ellipse cx="-4" cy="-3" rx="{rx * 0.35:.1f}" ry="{ry * 0.28:.1f}" fill="#A6744E"/>'
            f'</g>'
        )

    dimples = [(-32, -84), (58, -56), (92, 34), (-96, -24), (-64, 78), (18, 92)]
    dimple_svg = "".join(
        f'<circle cx="{dx}" cy="{dy}" r="4.5" fill="#9E5B1C" opacity="0.72"/>' for dx, dy in dimples
    )

    body = f"""
    <g transform="translate(256,252) rotate(-10)">
      <!-- Thick 3D biscuit underside crust -->
      <g transform="translate(8,18)">
        <path d="{rim_path}" fill="{BROWN_DK}" stroke="{INK}" stroke-width="9"/>
      </g>

      <!-- Main golden-brown scalloped cookie top -->
      <path d="{rim_path}" fill="url(#gCookie)" stroke="{INK}" stroke-width="9"/>

      <!-- Warm inner baked ring groove -->
      <circle cx="0" cy="0" r="110" fill="none" stroke="{BROWN}" stroke-width="5" opacity="0.45" stroke-dasharray="14 14"/>

      <!-- Warm upper-left crust highlight -->
      <path d="M-92,-56 A106,106 0 0 1 -16,-106" fill="none" stroke="#FFF4C8" stroke-width="11" opacity="0.78"/>

      <!-- Cute neat dimple dots -->
      {dimple_svg}

      <!-- Yummy chunky chocolate chips -->
      {''.join(chip_svg)}
    </g>

    {sparkle(414, 134, 13, MARIGOLD)}
    {sparkle(96, 346, 11, ORANGE_LT)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=424, shadow_rx=128, shadow_ry=15)


def card_home_31_balloon() -> str:
    """Big glossy plump rani-magenta balloon paired with smaller marigold balloon & curly ribbons."""
    body = f"""
    <!-- Playful curly ribbon strings curving down to meet and dangle softly -->
    <path d="M210,280 C186,320 264,334 252,374 C244,398 224,410 236,422"
          fill="none" stroke="{INK}" stroke-width="6.5"/>
    <path d="M316,294 C334,330 272,340 260,378 C252,400 280,410 274,424"
          fill="none" stroke="{INK}" stroke-width="6.5"/>

    <!-- Smaller plump marigold balloon (right, slightly behind/lower) -->
    <g transform="translate(328,216) rotate(11)">
      <path d="M-12,72 L12,72 L6,86 L-6,86 Z" fill="{MARIGOLD_DK}" stroke="{INK}" stroke-width="6"/>
      <path d="M0,-82
               C48,-82 78,-42 74,4
               C70,48 34,76 0,76
               C-34,76 -70,48 -74,4
               C-78,-42 -48,-82 0,-82 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
      <!-- Glossy curved white reflection -->
      <path d="M-40,-24 C-38,-46 -22,-58 -8,-60" fill="none" stroke="#FFFFFF" stroke-width="11" opacity="0.88"/>
      <circle cx="-42" cy="0" r="6" fill="#FFFFFF" opacity="0.85"/>
    </g>

    <!-- Big glossy plump rani-magenta balloon (left, main hero) -->
    <g transform="translate(202,174) rotate(-8)">
      <path d="M-15,96 L15,96 L8,112 L-8,112 Z" fill="{MAGENTA_DK}" stroke="{INK}" stroke-width="6.5"/>
      <path d="M0,-108
               C64,-108 102,-56 96,6
               C90,64 44,98 0,98
               C-44,98 -90,64 -96,6
               C-102,-56 -64,-108 0,-108 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="9"/>
      <!-- Soft rosy upper highlight wash -->
      <ellipse cx="-24" cy="-34" rx="28" ry="44" transform="rotate(14 -24 -34)" fill="{MAGENTA_LT}" opacity="0.45"/>
      <!-- Crisp glossy white curved reflection -->
      <path d="M-52,-32 C-50,-62 -28,-78 -10,-80" fill="none" stroke="#FFFFFF" stroke-width="14" opacity="0.9"/>
      <circle cx="-54" cy="0" r="7.5" fill="#FFFFFF" opacity="0.88"/>
    </g>

    {sparkle(388, 108, 14, MARIGOLD)}
    {sparkle(96, 260, 12, PEACOCK_LT)}
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=110, shadow_ry=14)


def card_home_32_keys() -> str:
    """Chunky bright keyring holding 3 cute rounded keys (gold, peacock, magenta) + star charm."""
    def cute_key(cx: float, cy: float, angle: float, grad: str, teeth: int = 2, bow_style: str = "round") -> str:
        if teeth == 3:
            tooth_svg = (
                f'<rect x="12" y="106" width="24" height="16" rx="6" fill="{grad}" stroke="{INK}" stroke-width="6"/>'
                f'<rect x="12" y="130" width="32" height="18" rx="6" fill="{grad}" stroke="{INK}" stroke-width="6"/>'
                f'<rect x="12" y="156" width="26" height="16" rx="6" fill="{grad}" stroke="{INK}" stroke-width="6"/>'
            )
        else:
            tooth_svg = (
                f'<rect x="12" y="114" width="28" height="18" rx="6" fill="{grad}" stroke="{INK}" stroke-width="6"/>'
                f'<rect x="12" y="142" width="22" height="18" rx="6" fill="{grad}" stroke="{INK}" stroke-width="6"/>'
            )
        if bow_style == "clover":
            bow = (
                f'<circle cx="-18" cy="36" r="24" fill="{grad}" stroke="{INK}" stroke-width="7"/>'
                f'<circle cx="18" cy="36" r="24" fill="{grad}" stroke="{INK}" stroke-width="7"/>'
                f'<circle cx="0" cy="18" r="24" fill="{grad}" stroke="{INK}" stroke-width="7"/>'
                f'<circle cx="0" cy="34" r="30" fill="{grad}"/>'
            )
        else:
            bow = f'<ellipse cx="0" cy="34" rx="38" ry="42" fill="{grad}" stroke="{INK}" stroke-width="7.5"/>'

        return (
            f'<g transform="translate({cx},{cy}) rotate({angle})">'
            f'{tooth_svg}'
            f'<rect x="-14" y="66" width="28" height="118" rx="14" fill="{grad}" stroke="{INK}" stroke-width="7.5"/>'
            f'{bow}'
            f'<circle cx="0" cy="24" r="11" fill="{CREAM}" stroke="{INK}" stroke-width="5.5"/>'
            f'<path d="M-20,30 A22,22 0 0 1 -6,12" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.72"/>'
            f'</g>'
        )

    body = f"""
    <!-- 3 fanning rounded keys (left gold, right magenta, center peacock) -->
    {cute_key(226, 174, 42, "url(#gMarigold)", teeth=2, bow_style="clover")}
    {cute_key(286, 174, -42, "url(#gMagenta)", teeth=2, bow_style="round")}
    {cute_key(256, 184, 0, "url(#gPeacock)", teeth=3, bow_style="round")}

    <!-- Chunky metallic keyring loop (thick ring torus) -->
    <circle cx="256" cy="146" r="46" fill="none" stroke="{INK}" stroke-width="26"/>
    <circle cx="256" cy="146" r="46" fill="none" stroke="url(#gSteel)" stroke-width="11"/>
    <path d="M222,124 A44,44 0 0 1 268,102" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.8"/>

    <!-- Tiny dangling golden star charm hanging off the front -->
    <line x1="256" y1="186" x2="256" y2="210" stroke="{INK}" stroke-width="6"/>
    <path d="{_rounded_star_path(256, 234, 30, 14, 5, -90)}" fill="url(#gGold)" stroke="{INK}" stroke-width="6.5"/>
    <circle cx="250" cy="226" r="4" fill="#FFFFFF" opacity="0.85"/>

    {sparkle(386, 138, 13, MARIGOLD)}
    {sparkle(120, 152, 11, PEACOCK_LT)}
    """
    return wrap_svg(body, shadow_y=404, shadow_rx=138, shadow_ry=16)


def card_home_33_clock() -> str:
    """Adorable plump peacock-blue vintage twin-bell alarm clock with 12 round dots (NO NUMBERS!)."""
    dots = []
    for i in range(12):
        ang = math.radians(i * 30.0 - 90.0)
        dx = 256 + math.cos(ang) * 86
        dy = 266 + math.sin(ang) * 86
        r = 9.0 if i % 3 == 0 else 5.5
        col = MAGENTA if i % 3 == 0 else INK
        dots.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{r:.1f}" fill="{col}"/>')

    body = f"""
    <!-- Top tiny carrying ring handle -->
    <path d="M220,126 A36,36 0 0 1 292,126" fill="none" stroke="{INK}" stroke-width="18"/>
    <path d="M220,126 A36,36 0 0 1 292,126" fill="none" stroke="url(#gGold)" stroke-width="7"/>

    <!-- Bell stems -->
    <line x1="182" y1="168" x2="152" y2="128" stroke="{INK}" stroke-width="18"/>
    <line x1="182" y1="168" x2="152" y2="128" stroke="url(#gGold)" stroke-width="7"/>
    <line x1="330" y1="168" x2="360" y2="128" stroke="{INK}" stroke-width="18"/>
    <line x1="330" y1="168" x2="360" y2="128" stroke="url(#gGold)" stroke-width="7"/>

    <!-- Cute little hammer perched right between bells -->
    <line x1="256" y1="146" x2="256" y2="112" stroke="{INK}" stroke-width="14"/>
    <line x1="256" y1="146" x2="256" y2="112" stroke="url(#gSteel)" stroke-width="5"/>
    <circle cx="256" cy="108" r="14" fill="url(#gGold)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Twin plump brass/marigold bells -->
    <g transform="translate(154,132) rotate(-36)">
      <path d="M-50,18 A50,48 0 0 1 50,18 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>
      <path d="M-30,-4 A32,30 0 0 1 6,-22" fill="none" stroke="#FFF9D2" stroke-width="6" opacity="0.85"/>
    </g>
    <g transform="translate(358,132) rotate(36)">
      <path d="M-50,18 A50,48 0 0 1 50,18 Z" fill="url(#gGold)" stroke="{INK}" stroke-width="8"/>
      <path d="M-12,-22 A32,30 0 0 1 26,-4" fill="none" stroke="#FFF9D2" stroke-width="6" opacity="0.85"/>
    </g>

    <!-- Chunky little angled marigold feet -->
    <g transform="translate(182,382) rotate(24)">
      <rect x="-15" y="-18" width="30" height="44" rx="14" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
    </g>
    <g transform="translate(330,382) rotate(-24)">
      <rect x="-15" y="-18" width="30" height="44" rx="14" fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
    </g>

    <!-- Plump peacock-blue outer clock body -->
    <circle cx="256" cy="266" r="134" fill="url(#gPeacock)" stroke="{INK}" stroke-width="9"/>
    <path d="M150,210 A118,118 0 0 1 236,144" fill="none" stroke="#B6F4FF" stroke-width="8" opacity="0.8"/>

    <!-- Gold inner bezel ring -->
    <circle cx="256" cy="266" r="112" fill="url(#gGold)" stroke="{INK}" stroke-width="6"/>

    <!-- Cream circular clock face -->
    <circle cx="256" cy="266" r="102" fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>

    <!-- 12 neat dot hour markers (strictly NO numbers!) -->
    {''.join(dots)}

    <!-- Bold rounded hands at cheerful ~10:10 -->
    <line x1="256" y1="266" x2="212" y2="232" stroke="{INK}" stroke-width="14"/>
    <line x1="256" y1="266" x2="310" y2="216" stroke="{INK}" stroke-width="11"/>
    <!-- Center pin cap -->
    <circle cx="256" cy="266" r="13" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>
    <circle cx="252" cy="262" r="3.5" fill="#FFFFFF"/>

    <!-- Subtle curved glass shine streak -->
    <path d="M188,224 A82,82 0 0 1 240,186" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.78"/>
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=122, shadow_ry=15)


def card_home_34_light() -> str:
    """Glowing cheerful rounded incandescent lightbulb with soft gGlow halo & 7 rays."""
    extra_defs = """
    <defs>
      <radialGradient id="gBulb" cx="44%" cy="38%" r="60%">
        <stop offset="0%" stop-color="#FFFFFF"/>
        <stop offset="45%" stop-color="#FFF29C"/>
        <stop offset="85%" stop-color="#FFC933"/>
        <stop offset="100%" stop-color="#F59E0B"/>
      </radialGradient>
    </defs>
    """
    rays = []
    cx, cy = 256, 206
    for ang_deg in [-165, -130, -90, -50, -15, 18, -198]:
        ang = math.radians(ang_deg)
        x1 = cx + math.cos(ang) * 126
        y1 = cy + math.sin(ang) * 126
        x2 = cx + math.cos(ang) * 158
        y2 = cy + math.sin(ang) * 158
        rays.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="18"/>')
        rays.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GOLD}" stroke-width="9"/>')

    body = f"""
    <!-- Soft warm glowing radial halo -->
    <circle cx="256" cy="206" r="196" fill="url(#gGlow)" opacity="0.88"/>

    <!-- 7 playful golden sun-ray dashes around dome -->
    {''.join(rays)}

    <!-- Bottom dark screw contact nub -->
    <path d="M226,384 Q256,418 286,384 Z" fill="#3D3659" stroke="{INK}" stroke-width="8"/>

    <!-- Plump glowing pear-shaped lightbulb dome -->
    <path d="M256,100
             C192,100 148,148 148,208
             C148,252 178,280 198,308
             Q206,322 208,336
             L304,336
             Q306,322 314,308
             C334,280 364,252 364,208
             C364,148 320,100 256,100 Z"
          fill="url(#gBulb)" stroke="{INK}" stroke-width="9"/>

    <!-- Cute warm filament curl inside -->
    <path d="M236,334 L236,246" fill="none" stroke="{ORANGE_DK}" stroke-width="5.5"/>
    <path d="M276,334 L276,246" fill="none" stroke="{ORANGE_DK}" stroke-width="5.5"/>
    <path d="M236,246 C236,222 252,222 252,240 C252,256 260,256 260,240 C260,222 276,222 276,246"
          fill="none" stroke="{ORANGE}" stroke-width="6.5"/>

    <!-- Glossy white curved highlight crescent -->
    <path d="M188,164 C174,186 172,216 180,238" fill="none" stroke="#FFFFFF" stroke-width="14" opacity="0.92"/>
    <circle cx="192" cy="260" r="7" fill="#FFFFFF" opacity="0.88"/>

    <!-- Shiny metallic screw base with 3 plump curved ridge bands -->
    <rect x="206" y="330" width="100" height="22" rx="11" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>
    <rect x="208" y="350" width="96" height="22" rx="11" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>
    <rect x="212" y="370" width="88" height="20" rx="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="7"/>
    <path d="M222,338 L244,338 M222,358 L244,358" fill="none" stroke="#FFFFFF" stroke-width="4.5" opacity="0.85"/>
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=424, shadow_rx=94, shadow_ry=12)


def _plump_sock(cx: float, cy: float, angle: float, cuff_grad: str, heel_grad: str, toe_grad: str, stripes: list[str], clip_id: str) -> str:
    """Single cozy striped plump sock pointing right in local coords."""
    sock_d = (
        "M-42,-112 L42,-112 L42,26 "
        "C42,58 76,68 106,82 "
        "C138,98 136,144 96,154 "
        "C58,162 -2,158 -36,140 "
        "C-62,126 -64,84 -52,48 "
        "L-42,-112 Z"
    )
    stripe_rects = []
    sy = -78
    for idx, col in enumerate(stripes):
        stripe_rects.append(f'<rect x="-70" y="{sy}" width="210" height="26" fill="{col}"/>')
        sy += 26
    return (
        f'<g transform="translate({cx},{cy}) rotate({angle})">'
        f'<defs><clipPath id="{clip_id}"><path d="{sock_d}"/></clipPath></defs>'
        f'<g clip-path="url(#{clip_id})">'
        f'<path d="{sock_d}" fill="#FFFFFF"/>'
        + "".join(stripe_rects)
        # Heel patch
        + f'<circle cx="-48" cy="108" r="38" fill="{heel_grad}" stroke="{INK}" stroke-width="6"/>'
        # Toe patch
        + f'<circle cx="110" cy="116" r="42" fill="{toe_grad}" stroke="{INK}" stroke-width="6"/>'
        # Soft side highlight
        + f'<path d="M-24,-60 L-24,80" fill="none" stroke="#FFFFFF" stroke-width="10" opacity="0.35"/>'
        + f'</g>'
        # Outer thick outline
        + f'<path d="{sock_d}" fill="none" stroke="{INK}" stroke-width="9"/>'
        # Cozy thick ribbed cuff
        + f'<rect x="-52" y="-128" width="104" height="46" rx="14" fill="{cuff_grad}" stroke="{INK}" stroke-width="8"/>'
        + f'<line x1="-26" y1="-122" x2="-26" y2="-88" stroke="{INK}" stroke-width="4.5" opacity="0.5"/>'
        + f'<line x1="0" y1="-122" x2="0" y2="-88" stroke="{INK}" stroke-width="4.5" opacity="0.5"/>'
        + f'<line x1="26" y1="-122" x2="26" y2="-88" stroke="{INK}" stroke-width="4.5" opacity="0.5"/>'
        + f'</g>'
    )


def card_home_35_socks() -> str:
    """Pair of cozy plump striped kid socks angled playfully side-by-side."""
    # Left sock mirrored so toe points clearly left
    s1 = (
        f'<g transform="translate(198,256) scale(-1,1)">'
        + _plump_sock(
            0, 0, -10,
            cuff_grad="url(#gPeacock)",
            heel_grad=MARIGOLD,
            toe_grad=MAGENTA,
            stripes=[MAGENTA, CREAM, MARIGOLD, CREAM, PEACOCK, CREAM, MAGENTA, MARIGOLD, PEACOCK],
            clip_id="sockClipL",
        )
        + '</g>'
    )
    # Right sock pointing clearly right
    s2 = _plump_sock(
        318, 256, -10,
        cuff_grad="url(#gMarigold)",
        heel_grad=PEACOCK,
        toe_grad=MARIGOLD,
        stripes=[PEACOCK, CREAM, MAGENTA, CREAM, MARIGOLD, CREAM, PEACOCK, MAGENTA, MARIGOLD],
        clip_id="sockClipR",
    )
    body = f"""
    {s1}
    {s2}
    {sparkle(256, 108, 15, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=182, shadow_ry=16)


def card_home_36_toothbrush() -> str:
    """Chunky angled peacock-blue toothbrush with soft white bristles & minty toothpaste swirl."""
    extra_defs = """
    <defs>
      <linearGradient id="gMintPaste" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#FFFFFF"/>
        <stop offset="55%" stop-color="#E6FFF8"/>
        <stop offset="100%" stop-color="#69E6C9"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Sweeping angled toothbrush (~ -36 deg) -->
    <g transform="translate(262,256) rotate(-36)">
      <!-- Soft white plump bristle block -->
      <path d="M56,-14
               L56,-56
               Q64,-68 76,-56
               Q86,-68 98,-56
               Q110,-68 122,-56
               Q134,-68 146,-56
               Q158,-68 168,-54
               L168,-14 Z"
            fill="#FFFFFF" stroke="{INK}" stroke-width="7"/>
      <!-- Vertical bristle tuft dividers -->
      <line x1="76" y1="-50" x2="76" y2="-16" stroke="{STEEL_DK}" stroke-width="4.5"/>
      <line x1="98" y1="-50" x2="98" y2="-16" stroke="{STEEL_DK}" stroke-width="4.5"/>
      <line x1="122" y1="-50" x2="122" y2="-16" stroke="{STEEL_DK}" stroke-width="4.5"/>
      <line x1="146" y1="-50" x2="146" y2="-16" stroke="{STEEL_DK}" stroke-width="4.5"/>

      <!-- Glossy minty white toothpaste swirl ribbon along top -->
      <path d="M52,-54
               C64,-90 102,-96 132,-88
               C156,-82 174,-96 186,-106
               C182,-80 170,-54 150,-52
               L62,-52 Z"
            fill="url(#gMintPaste)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Swirl aqua stripe inside toothpaste -->
      <path d="M74,-68 C102,-82 134,-76 164,-84" fill="none" stroke="{PEACOCK_LT}" stroke-width="7" opacity="0.88"/>
      <path d="M84,-76 C106,-86 126,-84 142,-80" fill="none" stroke="#FFFFFF" stroke-width="4.5" opacity="0.95"/>

      <!-- Ergonomic plump peacock-blue handle & neck & rounded head backing -->
      <path d="M-196,0
               C-196,-20 -174,-28 -144,-26
               L-40,-18
               Q0,-16 42,-16
               L166,-16
               C182,-16 188,-4 188,6
               C188,18 178,24 162,24
               L46,24
               Q0,24 -42,26
               L-144,32
               C-174,34 -196,22 -196,0 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="9"/>

      <!-- Marigold rubberized thumb grip patch along handle -->
      <path d="M-158,4 C-158,-8 -134,-12 -104,-10 L-46,-6 Q-34,-5 -34,4 Q-34,14 -46,14 L-104,16 C-134,18 -158,14 -158,4 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>

      <!-- 4 cute raised grip dots -->
      <circle cx="-134" cy="4" r="4.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>
      <circle cx="-112" cy="4" r="4.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>
      <circle cx="-90" cy="4" r="4.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>
      <circle cx="-68" cy="4" r="4.5" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>

      <!-- Subtle glossy handle edge highlight -->
      <path d="M-12,-6 L154,-6" fill="none" stroke="#B6F4FF" stroke-width="5.5" opacity="0.82"/>
    </g>

    <!-- 2 clean bright shine sparkles near brush head -->
    {sparkle(366, 98, 19, MARIGOLD)}
    {sparkle(422, 168, 13, PEACOCK_LT)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=406, shadow_rx=148, shadow_ry=15)


CARDS = [
    ("card_home_12_bus", card_home_12_bus),
    ("card_home_13_train", card_home_13_train),
    ("card_home_14_aeroplane", card_home_14_aeroplane),
    ("card_home_15_auto_rickshaw", card_home_15_auto_rickshaw),
    ("card_home_16_cycle", card_home_16_cycle),
    ("card_home_17_moon", card_home_17_moon),
    ("card_home_18_sun", card_home_18_sun),
    ("card_home_19_star", card_home_19_star),
    ("card_home_20_rain", card_home_20_rain),
    ("card_home_21_tree", card_home_21_tree),
    ("card_home_22_flower", card_home_22_flower),
    ("card_home_23_umbrella", card_home_23_umbrella),
    ("card_home_24_glasses", card_home_24_glasses),
    ("card_home_25_cap", card_home_25_cap),
    ("card_home_26_milk", card_home_26_milk),
    ("card_home_27_banana", card_home_27_banana),
    ("card_home_28_apple", card_home_28_apple),
    ("card_home_29_mango", card_home_29_mango),
    ("card_home_30_biscuit", card_home_30_biscuit),
    ("card_home_31_balloon", card_home_31_balloon),
    ("card_home_32_keys", card_home_32_keys),
    ("card_home_33_clock", card_home_33_clock),
    ("card_home_34_light", card_home_34_light),
    ("card_home_35_socks", card_home_35_socks),
    ("card_home_36_toothbrush", card_home_36_toothbrush),
]


def main() -> None:
    for name, fn in CARDS:
        svg = fn()
        assert "<text" not in svg.lower(), f"Forbidden <text> tag found in {name}"
        path = save_svg(name, svg)
        print(f"Wrote {path} ({len(svg)} bytes)")
    print(f"Done: generated {len(CARDS)} SVGs with zero <text> tags.")


if __name__ == "__main__":
    main()

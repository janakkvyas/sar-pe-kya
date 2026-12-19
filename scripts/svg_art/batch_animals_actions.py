"""
Generate 21 rich, adorable, organic flat-vector Indian children's picture-book SVGs
for Sar Pe Kya?:
- 7 Animal Sounds (card_sounds_22_fish .. card_sounds_28_butterfly)
- 14 Do the Action (card_actions_19_driving_a_car .. card_actions_32_combing_hair)

Imports shared helpers and palette from style.py in the same directory.
Strictly NO <text>, NO letters, NO numbers, NO watermarks inside ANY SVG.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from style import (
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
    SKIN,
    SKIN_DK,
    SKIN_LT,
    SKY,
    SKY_LT,
    STEEL,
    STEEL_DK,
    STEEL_LT,
    blush,
    cute_eyes,
    grass_tuft,
    heart,
    kid_head,
    marigold_flower,
    music_note,
    save_svg,
    sparkle,
    wrap_svg,
)


def _bubble(cx: float, cy: float, r: float, stroke_w: float = 4.5, opacity: float = 0.9) -> str:
    """Glossy translucent sky-blue soap/water bubble."""
    return (
        f'<g opacity="{opacity:.2f}">'
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#gSky)" fill-opacity="0.55" '
        f'stroke="{INK}" stroke-width="{stroke_w:.1f}"/>'
        f'<path d="M{cx - r * 0.56:.1f},{cy - r * 0.1:.1f} A{r * 0.58:.1f},{r * 0.58:.1f} 0 0,1 {cx - r * 0.08:.1f},{cy - r * 0.58:.1f}" '
        f'fill="none" stroke="#FFFFFF" stroke-width="{max(2.5, r * 0.19):.1f}" stroke-linecap="round"/>'
        f'<circle cx="{cx + r * 0.36:.1f}" cy="{cy + r * 0.34:.1f}" r="{max(1.8, r * 0.12):.1f}" fill="#FFFFFF"/>'
        f'</g>'
    )


def _leaf(cx: float, cy: float, angle: float, length: float = 34, width: float = 16, fill: str = "url(#gGreen)") -> str:
    """Rounded plump leaf rotated around its base (cx, cy)."""
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({angle:.1f})">'
        f'<path d="M0,0 C{width:.1f},{-length * 0.25:.1f} {width:.1f},{-length * 0.78:.1f} 0,{-length:.1f} '
        f'C{-width:.1f},{-length * 0.78:.1f} {-width:.1f},{-length * 0.25:.1f} 0,0 Z" '
        f'fill="{fill}" stroke="{INK}" stroke-width="5.5"/>'
        f'<path d="M0,{-length * 0.15:.1f} L0,{-length * 0.76:.1f}" fill="none" stroke="{GREEN_DK}" stroke-width="3.5"/>'
        f'</g>'
    )


def _sneaker(cx: float, cy: float, scale: float = 1.0, angle: float = 0.0, flip: bool = False) -> str:
    """Cute plump red-and-marigold kid sneaker with white sole & bow laces."""
    sx = -scale if flip else scale
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({angle:.1f}) scale({sx:.2f},{scale:.2f})">'
        # Shoe body
        f'<path d="M-34,10 C-36,-10 -24,-22 -8,-22 L2,-8 C14,-6 32,-2 38,8 C40,14 38,18 32,20 L-28,20 C-34,20 -35,15 -34,10 Z" '
        f'fill="url(#gRed)" stroke="{INK}" stroke-width="6.5"/>'
        # Marigold side stripe
        f'<path d="M-20,6 Q0,-2 24,6" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>'
        # White toe cap
        f'<path d="M22,2 C30,3 37,7 38,12 C38,15 34,18 28,18 L20,18 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/>'
        # Thick white rubber sole
        f'<path d="M-34,14 L38,14 C39,21 35,24 28,24 L-28,24 C-35,24 -36,19 -34,14 Z" '
        f'fill="url(#gCream)" stroke="{INK}" stroke-width="6"/>'
        # Cute bow laces
        f'<path d="M4,-10 C-6,-22 4,-26 8,-12" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>'
        f'<path d="M8,-10 C18,-22 24,-12 10,-6" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>'
        f'</g>'
    )


def _sleeve_arm(x1: float, y1: float, x2: float, y2: float, sleeve_color: str, width: float = 26, skin_end: bool = True) -> str:
    """Rounded chunky kid arm with short sleeve cap and plump hand."""
    mx = x1 + (x2 - x1) * 0.48
    my = y1 + (y2 - y1) * 0.48
    parts = [
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="{width + 13:.1f}"/>',
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{SKIN}" stroke-width="{width:.1f}"/>',
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{INK}" stroke-width="{width + 15:.1f}"/>',
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{sleeve_color}" stroke-width="{width + 2:.1f}"/>',
    ]
    if skin_end:
        parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{width * 0.56:.1f}" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>')
    return "".join(parts)


def _curved_arm(path_d: str, width: float = 24, sleeve_d: str = "", sleeve_color: str = MARIGOLD, hand_xy: tuple = None) -> str:
    """Bent chunky kid arm along a cubic/quadratic SVG path."""
    parts = [
        f'<path d="{path_d}" fill="none" stroke="{INK}" stroke-width="{width + 14:.1f}"/>',
        f'<path d="{path_d}" fill="none" stroke="{SKIN}" stroke-width="{width:.1f}"/>',
    ]
    if sleeve_d:
        parts.append(f'<path d="{sleeve_d}" fill="none" stroke="{INK}" stroke-width="{width + 16:.1f}"/>')
        parts.append(f'<path d="{sleeve_d}" fill="none" stroke="{sleeve_color}" stroke-width="{width + 3:.1f}"/>')
    if hand_xy:
        hx, hy = hand_xy
        parts.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{width * 0.58:.1f}" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>')
    return "".join(parts)


def _puffed_cheek_overlays(cx: float, cy: float, r: float = 54) -> str:
    """Soft seamless rosy puffed cheek highlights for blowing actions (no ring outlines)."""
    return (
        f'<ellipse cx="{cx - r * 0.58:.1f}" cy="{cy + r * 0.25:.1f}" rx="{r * 0.25:.1f}" ry="{r * 0.19:.1f}" fill="{BLUSH}" opacity="0.55"/>'
        f'<ellipse cx="{cx + r * 0.58:.1f}" cy="{cy + r * 0.25:.1f}" rx="{r * 0.25:.1f}" ry="{r * 0.19:.1f}" fill="{BLUSH}" opacity="0.55"/>'
        f'<path d="M{cx - r * 0.72:.1f},{cy + r * 0.14:.1f} Q{cx - r * 0.86:.1f},{cy + r * 0.26:.1f} {cx - r * 0.70:.1f},{cy + r * 0.36:.1f}" '
        f'fill="none" stroke="{INK}" stroke-width="4.5"/>'
        f'<path d="M{cx + r * 0.72:.1f},{cy + r * 0.14:.1f} Q{cx + r * 0.86:.1f},{cy + r * 0.26:.1f} {cx + r * 0.70:.1f},{cy + r * 0.36:.1f}" '
        f'fill="none" stroke="{INK}" stroke-width="4.5"/>'
    )


# ==============================================================================
# 7 ANIMAL SOUNDS
# ==============================================================================

def card_sounds_22_fish() -> str:
    body = f"""
    <!-- Soft aqua water ripple underneath -->
    <ellipse cx="256" cy="404" rx="138" ry="18" fill="{SKY_LT}" opacity="0.75"/>
    <ellipse cx="256" cy="404" rx="92" ry="9" fill="{SKY}" opacity="0.45"/>
    <path d="M138,392 Q178,382 218,392" fill="none" stroke="{PEACOCK_LT}" stroke-width="4.5" opacity="0.7"/>
    <path d="M294,414 Q332,406 368,414" fill="none" stroke="{PEACOCK_LT}" stroke-width="4.5" opacity="0.7"/>

    <!-- Swimming playful goldfish group -->
    <g transform="rotate(-7 250 268)">
      <!-- Far pelvic fin -->
      <path d="M236,336 C248,368 274,380 288,366 C296,356 286,338 268,332 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
      <path d="M254,338 Q266,354 274,364" fill="none" stroke="{ORANGE_DK}" stroke-width="4"/>

      <!-- Cute scalloped dorsal fin -->
      <path d="M174,202 C182,150 222,126 248,144 C258,150 262,142 274,148 C294,158 304,178 308,198 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
      <path d="M214,190 Q222,162 238,150" fill="none" stroke="{ORANGE}" stroke-width="5"/>
      <path d="M248,190 Q258,166 270,156" fill="none" stroke="{ORANGE}" stroke-width="5"/>
      <path d="M278,194 Q286,178 292,168" fill="none" stroke="{ORANGE}" stroke-width="4.5"/>

      <!-- Sweeping scalloped tail fin -->
      <path d="M164,254 C132,202 82,184 72,216 C64,238 92,258 98,270 C90,284 62,306 74,332 C88,360 138,340 166,290 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M150,264 C126,238 102,226 86,220" fill="none" stroke="{ORANGE}" stroke-width="5"/>
      <path d="M148,272 C122,272 108,270 98,270" fill="none" stroke="{ORANGE}" stroke-width="4.5"/>
      <path d="M150,280 C126,304 104,316 88,324" fill="none" stroke="{ORANGE}" stroke-width="5"/>

      <!-- Plump goldfish body -->
      <path d="M150,272 C154,202 222,166 296,178 C352,188 394,226 398,270 C394,316 352,354 292,360 C218,366 154,330 150,272 Z"
            fill="url(#gOrange)" stroke="{INK}" stroke-width="9"/>

      <!-- Warm marigold belly shading -->
      <path d="M174,306 C214,344 292,358 352,326 C370,316 382,302 388,286 C350,314 276,326 174,306 Z"
            fill="{MARIGOLD_LT}" opacity="0.72"/>

      <!-- Upper glossy shine -->
      <path d="M220,204 C258,186 306,188 338,206" fill="none" stroke="#FFFFFF" stroke-width="11" opacity="0.48"/>
      <circle cx="354" cy="216" r="5.5" fill="#FFFFFF" opacity="0.58"/>

      <!-- Wavy scale highlights -->
      <path d="M228,236 Q244,248 228,262" fill="none" stroke="{MARIGOLD_LT}" stroke-width="5.5"/>
      <path d="M228,268 Q244,280 228,294" fill="none" stroke="{MARIGOLD_LT}" stroke-width="5.5"/>
      <path d="M198,252 Q214,264 198,278" fill="none" stroke="{MARIGOLD_LT}" stroke-width="5"/>
      <path d="M254,254 Q268,266 254,280" fill="none" stroke="{MARIGOLD_LT}" stroke-width="5"/>

      <!-- Cute wavy gill line -->
      <path d="M298,224 C276,252 276,294 298,322" fill="none" stroke="{INK}" stroke-width="6.5"/>

      <!-- Plump side pectoral fin -->
      <path d="M266,282 C240,294 218,322 232,340 C246,356 278,332 288,302 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>
      <path d="M270,296 Q254,312 242,326" fill="none" stroke="{ORANGE}" stroke-width="4"/>

      <!-- Rosy cheek & glossy eye -->
      <ellipse cx="344" cy="292" rx="14" ry="9" fill="{BLUSH}" opacity="0.65"/>
      <circle cx="340" cy="252" r="20" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
      <circle cx="345" cy="252" r="12" fill="{INK}"/>
      <circle cx="341" cy="247" r="4.8" fill="#FFFFFF"/>
      <circle cx="349" cy="256" r="2.2" fill="#FFFFFF"/>

      <!-- Cute plump smiling fish lips -->
      <path d="M398,266 C408,260 412,268 404,274 C411,280 406,290 395,284" fill="{ORANGE_LT}" stroke="{INK}" stroke-width="6.5"/>
    </g>

    <!-- 3 floating shiny sky-blue bubbles -->
    {_bubble(418, 210, 15, 4.5)}
    {_bubble(436, 156, 22, 5.0)}
    {_bubble(402, 106, 12, 4.0)}
    """
    return wrap_svg(body, shadow_rx=0)


def card_sounds_23_bear() -> str:
    extra_defs = """
    <defs>
      <linearGradient id="gTan" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#F7DFBC"/>
        <stop offset="100%" stop-color="#DFB17E"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    {grass_tuft(256, 412, 270)}
    {marigold_flower(122, 396, 14)}
    {marigold_flower(392, 400, 12, color=MAGENTA_LT, center=MARIGOLD)}

    <!-- Back leg & front far leg -->
    <path d="M164,342 C156,374 156,404 176,410 C196,414 210,398 208,364 Z"
          fill="{BROWN_DK}" stroke="{INK}" stroke-width="8"/>
    <path d="M292,340 C288,376 286,404 308,408 C328,412 338,392 334,358 Z"
          fill="{BROWN_DK}" stroke="{INK}" stroke-width="8"/>

    <!-- Cute plump round tail puff -->
    <circle cx="114" cy="306" r="22" fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>
    <path d="M106,294 Q114,288 122,294" fill="none" stroke="{BROWN_LT}" stroke-width="4.5"/>

    <!-- Chubby warm-brown walking bear body -->
    <path d="M126,286 C126,218 190,196 276,204 C338,210 368,252 362,306 C356,356 312,374 244,372 C172,370 126,342 126,286 Z"
          fill="url(#gBrown)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft tan belly patch -->
    <path d="M206,338 C228,364 294,366 322,334 C332,322 332,304 316,296 C278,312 226,314 206,338 Z"
          fill="url(#gTan)" opacity="0.92"/>

    <!-- Soft highlight on back -->
    <path d="M158,236 C194,214 238,212 272,222" fill="none" stroke="{BROWN_LT}" stroke-width="10" opacity="0.65"/>

    <!-- Near legs with cute rounded paws -->
    <path d="M138,308 C126,346 128,396 144,412 C164,424 196,420 198,396 C200,374 192,354 188,334"
          fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M148,408 C164,412 184,412 192,402" fill="none" stroke="{BROWN_LT}" stroke-width="5" opacity="0.6"/>
    <path d="M174,404 L176,414 M186,401 L188,411" fill="none" stroke="{INK}" stroke-width="4.5"/>

    <path d="M266,310 C258,348 258,394 274,412 C294,424 326,420 328,396 C330,372 320,348 318,322"
          fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M300,404 L302,414 M313,401 L315,411" fill="none" stroke="{INK}" stroke-width="4.5"/>

    <!-- Big lovable bear head -->
    <g transform="translate(322, 186)">
      <!-- Round ears with inner tan -->
      <circle cx="-54" cy="-58" r="28" fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
      <circle cx="-54" cy="-56" r="14" fill="url(#gTan)"/>
      <circle cx="54" cy="-56" r="28" fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
      <circle cx="54" cy="-54" r="14" fill="url(#gTan)"/>

      <!-- Rounded plump head silhouette -->
      <ellipse cx="0" cy="0" rx="82" ry="74" fill="url(#gBrown)" stroke="{INK}" stroke-width="9"/>
      <!-- Soft top fur highlight -->
      <path d="M-36,-54 Q0,-66 36,-54" fill="none" stroke="{BROWN_LT}" stroke-width="8" opacity="0.55"/>

      <!-- Cute eyes & rosy blush -->
      {blush(-44, 44, 16, 14, 9)}
      {cute_eyes(-30, 30, -8, 10.5)}

      <!-- Happy eyebrows -->
      <path d="M-42,-30 Q-30,-38 -18,-30" fill="none" stroke="{INK}" stroke-width="5"/>
      <path d="M18,-30 Q30,-38 42,-30" fill="none" stroke="{INK}" stroke-width="5"/>

      <!-- Plump cream-tan snout -->
      <ellipse cx="0" cy="22" rx="34" ry="26" fill="url(#gTan)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Button nose -->
      <path d="M-14,10 C-14,2 14,2 14,10 C14,18 6,24 0,24 C-6,24 -14,18 -14,10 Z" fill="{INK}"/>
      <ellipse cx="-4" cy="9" rx="5" ry="2.8" fill="#FFFFFF" opacity="0.75"/>
      <!-- Smiling mouth -->
      <path d="M0,24 L0,30" fill="none" stroke="{INK}" stroke-width="5"/>
      <path d="M-15,28 Q-6,40 0,30 Q6,40 15,28" fill="none" stroke="{INK}" stroke-width="5.5"/>
    </g>

    {sparkle(414, 114, 12, MARIGOLD)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=418, shadow_rx=142, shadow_ry=18)


def card_sounds_24_crow() -> str:
    extra_defs = """
    <defs>
      <linearGradient id="gCrow" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#4A5182"/>
        <stop offset="50%" stop-color="#29274A"/>
        <stop offset="100%" stop-color="#17162C"/>
      </linearGradient>
      <linearGradient id="gCrowNeck" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#6A7094"/>
        <stop offset="100%" stop-color="#414466"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Leafy brown branch -->
    <path d="M62,382 C164,344 316,326 452,324" fill="none" stroke="{INK}" stroke-width="30"/>
    <path d="M62,382 C164,344 316,326 452,324" fill="none" stroke="url(#gBrown)" stroke-width="18"/>
    <path d="M84,368 C176,338 308,322 438,319" fill="none" stroke="{BROWN_LT}" stroke-width="5" opacity="0.7"/>
    <!-- Twig fork & leaves -->
    <path d="M356,328 Q386,294 416,276" fill="none" stroke="{INK}" stroke-width="16"/>
    <path d="M356,328 Q386,294 416,276" fill="none" stroke="url(#gBrown)" stroke-width="9"/>
    {_leaf(410, 280, 38, 46, 20)}
    {_leaf(406, 286, 98, 40, 17)}
    {_leaf(106, 368, -42, 42, 18)}
    {_leaf(122, 368, 128, 36, 15)}

    <!-- Layered tail feathers going down-left -->
    <path d="M196,290 C148,334 98,376 74,404 C88,414 114,408 134,394 C118,418 130,432 156,416 C188,396 226,350 238,312 Z"
          fill="url(#gCrow)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M198,310 C162,348 130,378 106,396" fill="none" stroke="#6273B8" stroke-width="5" opacity="0.75"/>
    <path d="M214,322 C186,356 160,384 142,404" fill="none" stroke="#6273B8" stroke-width="4.5" opacity="0.65"/>

    <!-- Gripping legs & claws behind/on branch -->
    <path d="M242,304 L236,342 M278,302 L274,338" fill="none" stroke="{INK}" stroke-width="11"/>
    <path d="M222,342 C230,334 246,336 250,348 M260,338 C268,330 284,332 288,344"
          fill="none" stroke="{INK}" stroke-width="9"/>

    <!-- Plump Indian crow body -->
    <path d="M196,250 C196,188 248,162 294,180 C328,194 342,244 322,286 C298,330 234,338 206,304 C194,290 194,270 196,250 Z"
          fill="url(#gCrow)" stroke="{INK}" stroke-width="9"/>

    <!-- Classic subtle charcoal-grey Indian house crow neck/chest collar -->
    <path d="M240,180 C282,174 322,202 326,248 C302,258 264,252 246,232 C230,214 228,196 240,180 Z"
          fill="url(#gCrowNeck)" opacity="0.92"/>

    <!-- Layered scalloped wing with soft blue sheen -->
    <path d="M174,234 C194,198 250,206 276,242 C288,260 278,282 260,290 C244,298 232,292 222,304 C204,322 170,320 154,306 C174,284 158,264 174,234 Z"
          fill="url(#gCrow)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M194,238 C222,228 246,238 258,256" fill="none" stroke="#6E84D4" stroke-width="6.5" opacity="0.8"/>
    <path d="M188,262 C214,258 236,264 248,278" fill="none" stroke="#6E84D4" stroke-width="5.5" opacity="0.72"/>
    <path d="M178,288 C196,284 214,286 226,294" fill="none" stroke="#6E84D4" stroke-width="4.5" opacity="0.65"/>

    <!-- Cute claw tips wrapped over front of branch -->
    <circle cx="228" cy="341" r="6" fill="#464463" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="242" cy="340" r="6" fill="#464463" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="266" cy="336" r="6" fill="#464463" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="280" cy="335" r="6" fill="#464463" stroke="{INK}" stroke-width="4.5"/>

    <!-- Big cute tilted head -->
    <g transform="translate(292, 162) rotate(-8)">
      <!-- Open chirping bright yellow-orange beak -->
      <path d="M46,-6 C76,-28 112,-22 122,-8 C98,2 72,8 46,6 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="7.5"/>
      <path d="M46,8 C74,26 102,28 114,16 C92,8 70,4 46,4 Z"
            fill="url(#gOrange)" stroke="{INK}" stroke-width="7.5"/>
      <!-- Tiny happy red-pink tongue -->
      <path d="M54,4 Q72,10 82,4 Q66,-2 54,4 Z" fill="{MAGENTA_LT}"/>

      <!-- Head dome -->
      <ellipse cx="0" cy="0" rx="62" ry="56" fill="url(#gCrow)" stroke="{INK}" stroke-width="9"/>
      <!-- Soft indigo sheen highlight -->
      <path d="M-36,-28 C-14,-48 18,-48 36,-32" fill="none" stroke="#6F86D8" stroke-width="8.5" opacity="0.72"/>
      <!-- Cute tuft feather -->
      <path d="M-24,-50 Q-34,-72 -12,-58 Q-12,-76 6,-56" fill="url(#gCrow)" stroke="{INK}" stroke-width="7"/>

      <!-- Cheerful bright smiling eye -->
      <ellipse cx="22" cy="-6" rx="18" ry="18" fill="#FFFFFF" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="26" cy="-7" r="10.5" fill="{INK}"/>
      <circle cx="22" cy="-12" r="4.2" fill="#FFFFFF"/>
      <circle cx="30" cy="-2" r="2" fill="#FFFFFF"/>
      <ellipse cx="22" cy="18" rx="11" ry="6.5" fill="{BLUSH}" opacity="0.55"/>
    </g>

    <!-- Playful caw/chirp sound arcs -->
    <path d="M424,116 Q442,130 434,152" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
    <path d="M442,100 Q468,124 456,158" fill="none" stroke="{ORANGE}" stroke-width="7"/>
    {sparkle(136, 134, 13, MARIGOLD)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=432, shadow_rx=110, shadow_ry=14)


def card_sounds_25_camel() -> str:
    extra_defs = """
    <defs>
      <linearGradient id="gCamel" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#F7D399"/>
        <stop offset="55%" stop-color="#E4AC62"/>
        <stop offset="100%" stop-color="#C4833D"/>
      </linearGradient>
      <linearGradient id="gSand" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#F8DC9F"/>
        <stop offset="100%" stop-color="#E3B361"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    <!-- Warm sand patch -->
    <ellipse cx="256" cy="408" rx="176" ry="26" fill="url(#gSand)" stroke="{INK}" stroke-width="7"/>
    <path d="M132,408 Q166,400 202,408" fill="none" stroke="#C99242" stroke-width="4.5" opacity="0.65"/>
    <path d="M294,414 Q332,406 364,414" fill="none" stroke="#C99242" stroke-width="4.5" opacity="0.65"/>

    <!-- Far legs -->
    <path d="M148,298 L142,396" fill="none" stroke="{INK}" stroke-width="28"/>
    <path d="M148,298 L142,396" fill="none" stroke="#B57532" stroke-width="14"/>
    <path d="M276,298 L280,396" fill="none" stroke="{INK}" stroke-width="28"/>
    <path d="M276,298 L280,396" fill="none" stroke="#B57532" stroke-width="14"/>

    <!-- Little tufted tail -->
    <path d="M108,256 Q80,280 86,322" fill="none" stroke="{INK}" stroke-width="13"/>
    <path d="M108,256 Q80,280 86,322" fill="none" stroke="url(#gCamel)" stroke-width="6"/>
    <ellipse cx="86" cy="328" rx="11" ry="15" fill="{BROWN}" stroke="{INK}" stroke-width="6"/>

    <!-- Plump body with rounded dromedary hump & graceful curved neck -->
    <path d="M104,254 C104,200 138,188 164,174 C186,120 246,120 264,176 C284,218 314,220 330,190 C340,168 338,136 336,118
             L372,126 C380,174 378,242 340,284 C312,316 266,322 208,322 C142,322 104,296 104,254 Z"
          fill="url(#gCamel)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft belly & neck highlight -->
    <path d="M126,288 C164,316 248,318 294,298" fill="none" stroke="#FCE5BA" stroke-width="9" opacity="0.65"/>

    <!-- Near legs with cute padded hooves -->
    <path d="M126,286 C122,322 120,356 122,396" fill="none" stroke="{INK}" stroke-width="31"/>
    <path d="M126,286 C122,322 120,356 122,396" fill="none" stroke="url(#gCamel)" stroke-width="16"/>
    <path d="M108,392 C108,382 138,382 138,394 L138,402 C138,406 108,406 108,402 Z" fill="{BROWN_DK}" stroke="{INK}" stroke-width="6"/>

    <path d="M298,284 C304,322 304,356 306,396" fill="none" stroke="{INK}" stroke-width="31"/>
    <path d="M298,284 C304,322 304,356 306,396" fill="none" stroke="url(#gCamel)" stroke-width="16"/>
    <path d="M292,392 C292,382 322,382 322,394 L322,402 C322,406 292,406 292,402 Z" fill="{BROWN_DK}" stroke="{INK}" stroke-width="6"/>

    <!-- Festive magenta-and-marigold hump blanket cloth -->
    <path d="M150,206 C158,150 202,130 226,136 C254,142 276,174 282,216 C284,242 274,264 260,268 L160,268 C148,262 146,232 150,206 Z"
          fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>
    <!-- Decorative marigold border & diamond motifs -->
    <path d="M156,248 L272,248" fill="none" stroke="{MARIGOLD}" stroke-width="10"/>
    <path d="M168,200 L186,184 L204,200 L186,216 Z" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>
    <path d="M216,200 L234,184 L252,200 L234,216 Z" fill="{PEACOCK_LT}" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="186" cy="200" r="4.5" fill="{MAGENTA_DK}"/>
    <circle cx="234" cy="200" r="4.5" fill="{MAGENTA_DK}"/>
    <!-- Scalloped trim & cute hanging pom-pom tassels -->
    <path d="M162,268 L162,282 M194,268 L194,284 M226,268 L226,284 M258,268 L258,282"
          fill="none" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="162" cy="286" r="8" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="194" cy="288" r="8" fill="{PEACOCK}" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="226" cy="288" r="8" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="258" cy="286" r="8" fill="{PEACOCK}" stroke="{INK}" stroke-width="4.5"/>

    <!-- Cheerful cute baby camel head -->
    <g transform="translate(362, 118) rotate(-4)">
      <!-- Cute tiny rounded ears -->
      <ellipse cx="-24" cy="-32" rx="11" ry="18" transform="rotate(-24 -24 -32)" fill="url(#gCamel)" stroke="{INK}" stroke-width="6.5"/>
      <ellipse cx="-2" cy="-34" rx="10" ry="16" transform="rotate(8 -2 -34)" fill="url(#gCamel)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Soft mane tuft -->
      <path d="M-28,-22 Q-14,-44 4,-26" fill="{BROWN_LT}" stroke="{INK}" stroke-width="5.5"/>

      <!-- Plump friendly muzzle & head -->
      <path d="M-38,-6 C-38,-30 -12,-34 14,-24 C32,-16 56,-14 68,2 C76,14 70,32 52,36 C30,40 -10,38 -28,24 C-38,16 -38,6 -38,-6 Z"
            fill="url(#gCamel)" stroke="{INK}" stroke-width="8.5"/>
      <!-- Soft light muzzle pad -->
      <path d="M36,4 C54,2 68,8 66,22 C64,30 50,34 36,30 Z" fill="#FBE3B8" opacity="0.85"/>
      <!-- Nostril dot -->
      <ellipse cx="55" cy="10" rx="4.5" ry="3.2" transform="rotate(-20 55 10)" fill="{INK}"/>
      <!-- Happy smile -->
      <path d="M30,22 Q44,32 60,22" fill="none" stroke="{INK}" stroke-width="5"/>
      <!-- Rosy cheek & glossy eye -->
      <ellipse cx="14" cy="16" rx="11" ry="7" fill="{BLUSH}" opacity="0.62"/>
      <circle cx="8" cy="-4" r="9.5" fill="{INK}"/>
      <circle cx="5" cy="-7" r="3.6" fill="#FFFFFF"/>
      <circle cx="11" cy="-1" r="1.6" fill="#FFFFFF"/>
      <!-- Sweet little eyelashes -->
      <path d="M2,-12 L-3,-18 M10,-14 L9,-20" fill="none" stroke="{INK}" stroke-width="3.5"/>
    </g>

    {sparkle(102, 146, 13, MARIGOLD)}
    {sparkle(426, 214, 10, ORANGE)}
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_rx=0)


def card_sounds_26_parrot() -> str:
    body = f"""
    <!-- Leafy brown branch -->
    <path d="M76,322 C176,302 318,298 438,314" fill="none" stroke="{INK}" stroke-width="28"/>
    <path d="M76,322 C176,302 318,298 438,314" fill="none" stroke="url(#gBrown)" stroke-width="16"/>
    <path d="M98,308 C186,294 306,292 422,306" fill="none" stroke="{BROWN_LT}" stroke-width="4.5" opacity="0.7"/>
    {_leaf(98, 314, -42, 46, 20)}
    {_leaf(118, 318, -126, 36, 16)}
    {_leaf(396, 306, 36, 44, 19)}
    {_leaf(398, 312, 112, 34, 15)}

    <!-- Long graceful green & peacock-blue tail feathers -->
    <path d="M204,284 C166,348 134,404 102,446 C118,452 142,438 168,404 C156,436 168,450 186,428 C216,392 238,334 248,294 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="8"/>
    <path d="M188,336 C164,380 144,414 126,434" fill="none" stroke="{PEACOCK}" stroke-width="7"/>
    <path d="M214,324 C198,368 182,400 172,422" fill="none" stroke="{GREEN_LT}" stroke-width="5.5"/>

    <!-- Plump pear-shaped vibrant green mitthu body -->
    <path d="M202,240 C206,162 246,120 296,136 C334,148 340,214 316,262 C292,308 232,320 206,288 C198,278 198,258 202,240 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="9"/>

    <!-- Soft lime-green belly highlight -->
    <path d="M284,180 C316,192 324,234 304,268 C294,284 276,294 260,296 C284,270 296,226 284,180 Z"
          fill="{GREEN_LT}" opacity="0.68"/>

    <!-- Rosy Indian mitthu neck ring accent -->
    <path d="M222,188 C252,204 294,204 322,184" fill="none" stroke="{INK}" stroke-width="14"/>
    <path d="M222,188 C252,204 294,204 322,184" fill="none" stroke="{MAGENTA}" stroke-width="8.5"/>
    <path d="M224,181 C250,194 282,194 308,180" fill="none" stroke="{PEACOCK_LT}" stroke-width="3.5"/>

    <!-- Layered emerald & peacock-blue wing -->
    <path d="M202,208 C222,188 262,196 276,232 C288,266 266,304 226,336 C206,352 184,352 178,338 C194,306 184,254 202,208 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="8.5"/>
    <!-- Wing shoulder shimmer -->
    <path d="M208,224 C228,214 252,222 260,242" fill="none" stroke="{GREEN_LT}" stroke-width="7"/>
    <!-- Peacock-blue scalloped wing tips -->
    <path d="M196,274 C216,262 246,266 254,288 C242,312 216,334 190,342 C196,320 190,296 196,274 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>
    <path d="M206,298 Q226,292 242,302" fill="none" stroke="{PEACOCK_LT}" stroke-width="4.5"/>

    <!-- Cute gripping claws on branch -->
    <circle cx="248" cy="296" r="7" fill="#E89D72" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="262" cy="295" r="7" fill="#E89D72" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="288" cy="295" r="7" fill="#E89D72" stroke="{INK}" stroke-width="4.5"/>
    <circle cx="302" cy="296" r="7" fill="#E89D72" stroke="{INK}" stroke-width="4.5"/>

    <!-- Cute rounded parrot head with iconic curved red-orange beak -->
    <g transform="translate(278, 134)">
      <!-- Curved lower beak -->
      <path d="M36,2 C54,10 60,28 46,34 C38,32 32,20 30,8 Z"
            fill="url(#gOrange)" stroke="{INK}" stroke-width="7"/>
      <!-- Iconic hooked upper red-orange beak -->
      <path d="M34,-24 C66,-28 90,-4 84,26 C72,18 62,10 46,12 C34,14 26,-2 34,-24 Z"
            fill="url(#gRed)" stroke="{INK}" stroke-width="8"/>
      <path d="M48,-16 C64,-16 74,-6 76,6" fill="none" stroke="{RED_LT}" stroke-width="5"/>

      <!-- Head circle -->
      <ellipse cx="0" cy="0" rx="54" ry="50" fill="url(#gGreen)" stroke="{INK}" stroke-width="9"/>
      <!-- Crown shine -->
      <path d="M-28,-30 C-10,-42 16,-40 30,-28" fill="none" stroke="{GREEN_LT}" stroke-width="8"/>

      <!-- Cheerful glossy eye & rosy cheek -->
      <circle cx="16" cy="-6" r="16" fill="#FFF8DD" stroke="{INK}" stroke-width="5"/>
      <circle cx="19" cy="-6" r="9.5" fill="{INK}"/>
      <circle cx="16" cy="-10" r="3.8" fill="#FFFFFF"/>
      <circle cx="22" cy="-2" r="1.8" fill="#FFFFFF"/>
      <ellipse cx="14" cy="18" rx="11" ry="6.5" fill="{BLUSH}" opacity="0.65"/>
    </g>

    {marigold_flower(416, 294, 13, color=MAGENTA, center=MARIGOLD)}
    {sparkle(164, 128, 13, MARIGOLD)}
    {sparkle(392, 138, 10, PEACOCK)}
    """
    return wrap_svg(body, shadow_y=436, shadow_rx=106, shadow_ry=13)


def card_sounds_27_tortoise() -> str:
    extra_defs = """
    <defs>
      <linearGradient id="gTurtleSkin" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#9BE083"/>
        <stop offset="100%" stop-color="#53A44B"/>
      </linearGradient>
    </defs>
    """
    body = f"""
    {grass_tuft(256, 404, 296)}
    {marigold_flower(96, 392, 13)}
    {marigold_flower(418, 390, 11, color=MARIGOLD_LT, center=ORANGE)}

    <!-- Far stubby legs -->
    <path d="M188,338 C184,366 184,388 198,392 C214,394 222,374 222,344 Z"
          fill="{GREEN_DK}" stroke="{INK}" stroke-width="8"/>
    <path d="M306,338 C306,368 310,388 326,390 C342,390 348,370 342,340 Z"
          fill="{GREEN_DK}" stroke="{INK}" stroke-width="8"/>

    <!-- Little stubby wagging tail -->
    <path d="M118,322 C96,320 82,310 86,330 C92,346 112,348 128,342 Z"
          fill="url(#gTurtleSkin)" stroke="{INK}" stroke-width="7.5"/>

    <!-- Happy extended neck & head -->
    <path d="M332,304 C364,296 382,272 388,248 L412,268 C406,306 382,334 334,340 Z"
          fill="url(#gTurtleSkin)" stroke="{INK}" stroke-width="8.5"/>

    <!-- Cream-tan rounded underbelly -->
    <path d="M126,332 C164,358 310,358 348,332 L344,316 L130,316 Z"
          fill="url(#gWood)" stroke="{INK}" stroke-width="8"/>

    <!-- High plump domed tortoise shell -->
    <path d="M114,316 C114,198 182,158 242,158 C302,158 366,198 366,316 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="9"/>

    <!-- Neat hexagonal marigold & emerald patterned shell plates -->
    <!-- Center top hex plate -->
    <polygon points="240,180 282,202 282,248 240,268 198,248 198,202"
             fill="url(#gMarigold)" stroke="{INK}" stroke-width="7"/>
    <polygon points="240,196 266,210 266,240 240,252 214,240 214,210"
             fill="{GREEN_LT}" opacity="0.45"/>

    <!-- Left side hex plate -->
    <polygon points="150,236 184,212 198,248 186,292 146,292 132,264"
             fill="{GREEN}" stroke="{INK}" stroke-width="7"/>
    <polygon points="156,246 178,232 186,252 178,278 154,278 146,262"
             fill="{MARIGOLD}" opacity="0.88"/>

    <!-- Right side hex plate -->
    <polygon points="330,236 296,212 282,248 294,292 334,292 348,264"
             fill="{GREEN}" stroke="{INK}" stroke-width="7"/>
    <polygon points="324,246 302,232 294,252 302,278 326,278 334,262"
             fill="{MARIGOLD}" opacity="0.88"/>

    <!-- Lower connecting plates -->
    <path d="M198,248 L240,268 L282,248 L294,294 L186,294 Z"
          fill="{PEACOCK}" stroke="{INK}" stroke-width="7"/>
    <circle cx="240" cy="278" r="10" fill="{MARIGOLD_LT}"/>

    <!-- Shell dome glossy highlight -->
    <path d="M168,202 C194,174 226,166 254,168" fill="none" stroke="#FFFFFF" stroke-width="9" opacity="0.45"/>

    <!-- Thick scalloped marigold bottom rim skirt -->
    <path d="M104,312 C104,298 122,294 142,298 C166,292 186,298 206,294 C228,298 250,294 274,298 C298,294 318,298 340,294 C362,294 374,300 374,314 C374,328 358,334 342,334 L132,334 C114,334 104,324 104,312 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>

    <!-- Near stubby cute legs with tiny toenails -->
    <path d="M142,326 C134,358 138,390 154,398 C172,406 196,400 198,378 C200,358 196,342 192,328 Z"
          fill="url(#gTurtleSkin)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M174,392 C178,386 184,386 186,394 M186,388 C190,382 195,382 196,390"
          fill="none" stroke="#FFFFFF" stroke-width="4.5"/>

    <path d="M276,328 C272,360 278,392 296,398 C316,404 338,396 338,374 C338,354 332,340 326,326 Z"
          fill="url(#gTurtleSkin)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M314,392 C318,386 324,386 326,394 M326,388 C330,382 335,382 336,390"
          fill="none" stroke="#FFFFFF" stroke-width="4.5"/>

    <!-- Adorable tortoise head -->
    <g transform="translate(404, 240)">
      <ellipse cx="0" cy="0" rx="44" ry="38" fill="url(#gTurtleSkin)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M-22,-22 Q0,-32 22,-22" fill="none" stroke="#C5F5A8" stroke-width="6" opacity="0.7"/>
      <circle cx="14" cy="-6" r="8.5" fill="{INK}"/>
      <circle cx="11" cy="-9" r="3.4" fill="#FFFFFF"/>
      <ellipse cx="18" cy="12" rx="10" ry="6" fill="{BLUSH}" opacity="0.65"/>
      <circle cx="32" cy="2" r="2.6" fill="{INK}"/>
      <path d="M14,18 Q28,28 40,14" fill="none" stroke="{INK}" stroke-width="5"/>
    </g>
    """
    return wrap_svg(body, extra_defs=extra_defs, shadow_y=414, shadow_rx=154, shadow_ry=18)


def card_sounds_28_butterfly() -> str:
    body = f"""
    <!-- Left & Right symmetrical festive wings -->
    <g>
      <!-- Lower Left Wing -->
      <path d="M242,276 C198,278 134,300 120,350 C110,388 140,420 178,412 C198,408 206,392 218,396 C236,400 248,376 248,322 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>
      <circle cx="166" cy="356" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="166" cy="356" r="10" fill="{PEACOCK}"/>
      <circle cx="206" cy="336" r="11" fill="{PEACOCK_LT}" stroke="{INK}" stroke-width="4.5"/>
      <circle cx="196" cy="382" r="7" fill="#FFFFFF" opacity="0.85"/>

      <!-- Lower Right Wing -->
      <path d="M270,276 C314,278 378,300 392,350 C402,388 372,420 334,412 C314,408 306,392 294,396 C276,400 264,376 264,322 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>
      <circle cx="346" cy="356" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="346" cy="356" r="10" fill="{PEACOCK}"/>
      <circle cx="306" cy="336" r="11" fill="{PEACOCK_LT}" stroke="{INK}" stroke-width="4.5"/>
      <circle cx="316" cy="382" r="7" fill="#FFFFFF" opacity="0.85"/>

      <!-- Upper Left Wing -->
      <path d="M244,244 C216,160 124,104 82,146 C48,180 62,232 94,250 C88,266 104,296 144,294 C188,292 232,276 244,264 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>
      <!-- Rich peacock outer scallop accent -->
      <path d="M236,240 C206,180 144,132 104,162 C78,182 88,224 118,242 C152,262 204,256 236,240 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="136" cy="196" r="22" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="136" cy="196" r="8.5" fill="#FFF0B0"/>
      <circle cx="186" cy="222" r="12" fill="{MARIGOLD_LT}" stroke="{INK}" stroke-width="4.5"/>
      <path d="M100,148 C114,134 134,132 152,140" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.6"/>
      <circle cx="116" cy="264" r="9" fill="#FFFFFF" opacity="0.82"/>

      <!-- Upper Right Wing -->
      <path d="M268,244 C296,160 388,104 430,146 C464,180 450,232 418,250 C424,266 408,296 368,294 C324,292 280,276 268,264 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>
      <path d="M276,240 C306,180 368,132 408,162 C434,182 424,224 394,242 C360,262 308,256 276,240 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="376" cy="196" r="22" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>
      <circle cx="376" cy="196" r="8.5" fill="#FFF0B0"/>
      <circle cx="326" cy="222" r="12" fill="{MARIGOLD_LT}" stroke="{INK}" stroke-width="4.5"/>
      <path d="M412,148 C398,134 378,132 360,140" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.6"/>
      <circle cx="396" cy="264" r="9" fill="#FFFFFF" opacity="0.82"/>
    </g>

    <!-- Curled antennae with marigold tips -->
    <path d="M242,188 C230,136 202,110 184,122 C172,130 182,146 192,138" fill="none" stroke="{INK}" stroke-width="6.5"/>
    <circle cx="192" cy="136" r="9" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>
    <path d="M270,188 C282,136 310,110 328,122 C340,130 330,146 320,138" fill="none" stroke="{INK}" stroke-width="6.5"/>
    <circle cx="320" cy="136" r="9" fill="{MARIGOLD}" stroke="{INK}" stroke-width="4.5"/>

    <!-- Cute plump segmented caterpillar body -->
    <ellipse cx="256" cy="306" rx="22" ry="72" fill="#46335A" stroke="{INK}" stroke-width="8.5"/>
    <path d="M238,274 Q256,284 274,274" fill="none" stroke="{MARIGOLD}" stroke-width="6"/>
    <path d="M236,306 Q256,316 276,306" fill="none" stroke="{MARIGOLD}" stroke-width="6"/>
    <path d="M240,338 Q256,348 272,338" fill="none" stroke="{MARIGOLD}" stroke-width="6"/>

    <!-- Round cute smiling head -->
    <circle cx="256" cy="212" r="34" fill="#594173" stroke="{INK}" stroke-width="8.5"/>
    <ellipse cx="238" cy="218" rx="7" ry="4.5" fill="{BLUSH}" opacity="0.72"/>
    <ellipse cx="274" cy="218" rx="7" ry="4.5" fill="{BLUSH}" opacity="0.72"/>
    {cute_eyes(244, 268, 206, 6.2)}
    <path d="M248,224 Q256,232 264,224" fill="none" stroke="#FFFFFF" stroke-width="4.5"/>

    <!-- Two tiny golden sparkles -->
    {sparkle(146, 98, 14, MARIGOLD)}
    {sparkle(386, 102, 12, GOLD)}
    """
    return wrap_svg(body, shadow_y=434, shadow_rx=74, shadow_ry=12)


# ==============================================================================
# 14 DO THE ACTION
# ==============================================================================

def card_actions_19_driving_a_car() -> str:
    body = f"""
    <!-- Cute motion puffs behind the car -->
    <circle cx="72" cy="364" r="18" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
    <circle cx="96" cy="350" r="24" fill="#FFFFFF" stroke="{INK}" stroke-width="6"/>
    <path d="M62,324 L102,324" fill="none" stroke="{PEACOCK_LT}" stroke-width="6"/>
    <path d="M48,342 L78,342" fill="none" stroke="{MARIGOLD}" stroke-width="5.5"/>

    <!-- Boy sitting joyfully inside open toy car -->
    <!-- Shirt torso -->
    <path d="M192,268 C192,226 270,226 274,268 L274,300 L192,300 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>
    <!-- Boy head -->
    <g transform="rotate(5 228 190)">
      {kid_head(228, 188, r=52, smile="big", hair="boy_tuft", eyes="open")}
    </g>

    <!-- Steering column & wheel -->
    <path d="M312,290 L292,248" fill="none" stroke="{INK}" stroke-width="14"/>
    <path d="M312,290 L292,248" fill="none" stroke="url(#gSteel)" stroke-width="6"/>
    <ellipse cx="290" cy="248" rx="12" ry="26" transform="rotate(-24 290 248)" fill="none" stroke="{INK}" stroke-width="12"/>
    <ellipse cx="290" cy="248" rx="12" ry="26" transform="rotate(-24 290 248)" fill="none" stroke="{BROWN}" stroke-width="5"/>

    <!-- Both arms gripping steering wheel -->
    {_curved_arm("M244,262 Q266,262 288,248", width=20, sleeve_d="M244,262 Q256,262 264,258", sleeve_color=PEACOCK, hand_xy=(288, 248))}
    {_curved_arm("M212,266 Q246,274 282,260", width=18, sleeve_d="M212,266 Q226,270 236,270", sleeve_color=PEACOCK_DK, hand_xy=(284, 260))}

    <!-- Curved sky-blue windshield -->
    <path d="M294,282 C298,230 318,204 334,204 C338,204 342,216 334,244 L322,286 Z"
          fill="url(#gSky)" stroke="{INK}" stroke-width="7.5"/>
    <path d="M308,266 L326,220" fill="none" stroke="#FFFFFF" stroke-width="6.5" opacity="0.78"/>

    <!-- Little rear tail light -->
    <rect x="114" y="302" width="18" height="26" rx="8" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>

    <!-- Plump bright red-and-marigold side-view open toy car -->
    <path d="M126,304 C128,274 162,272 184,274 L196,294 L296,294 C314,276 346,272 390,278 C428,284 446,308 446,338 C446,360 434,368 416,368 L142,368 C122,368 118,342 126,304 Z"
          fill="url(#gRed)" stroke="{INK}" stroke-width="9"/>

    <!-- Bright marigold decorative side stripe -->
    <path d="M126,326 L438,326" fill="none" stroke="{INK}" stroke-width="14"/>
    <path d="M126,326 L438,326" fill="none" stroke="{MARIGOLD}" stroke-width="8"/>
    <!-- Body shine highlight -->
    <path d="M332,290 C366,288 398,292 414,302" fill="none" stroke="{RED_LT}" stroke-width="8"/>
    <!-- Door curve detail -->
    <path d="M210,294 L210,354 M294,294 L294,354" fill="none" stroke="{INK}" stroke-width="5"/>
    <circle cx="232" cy="312" r="5" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>

    <!-- Smiling glowing headlight -->
    <ellipse cx="440" cy="316" rx="14" ry="18" fill="url(#gGold)" stroke="{INK}" stroke-width="7"/>
    <circle cx="436" cy="310" r="4" fill="#FFFFFF"/>

    <!-- Front & rear marigold bumpers -->
    <rect x="424" y="346" width="32" height="18" rx="9" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>
    <rect x="106" y="346" width="32" height="18" rx="9" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Chunky wheels with marigold/steel hubcaps -->
    <circle cx="192" cy="370" r="42" fill="#2C2040" stroke="{INK}" stroke-width="8.5"/>
    <circle cx="192" cy="370" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>
    <circle cx="192" cy="370" r="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="4.5"/>

    <circle cx="364" cy="370" r="42" fill="#2C2040" stroke="{INK}" stroke-width="8.5"/>
    <circle cx="364" cy="370" r="24" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6"/>
    <circle cx="364" cy="370" r="10" fill="url(#gSteel)" stroke="{INK}" stroke-width="4.5"/>

    {sparkle(446, 250, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=416, shadow_rx=168, shadow_ry=18)


def card_actions_20_sweeping_the_floor() -> str:
    body = f"""
    <!-- Cute sweeping motion swoosh & dust puff on right -->
    <path d="M294,408 Q348,418 394,404" fill="none" stroke="{SKY}" stroke-width="7"/>
    <path d="M312,388 Q352,396 386,384" fill="none" stroke="{MARIGOLD}" stroke-width="6"/>
    <circle cx="404" cy="390" r="15" fill="#EFE0C6" stroke="{INK}" stroke-width="5"/>
    <circle cx="422" cy="378" r="10" fill="#EFE0C6" stroke="{INK}" stroke-width="4.5"/>
    {sparkle(412, 342, 12, MARIGOLD)}

    <!-- Legs & shoes -->
    <path d="M168,318 L156,396" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M168,318 L156,396" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <path d="M208,316 L220,396" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M208,316 L220,396" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <ellipse cx="164" cy="402" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="228" cy="402" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Helpful Indian girl leaning slightly forward -->
    <g transform="rotate(8 192 260)">
      <!-- Far arm reaching higher on broom handle -->
      {_curved_arm("M212,216 Q244,218 264,226", width=21, sleeve_d="M212,216 Q226,216 234,218", sleeve_color=MARIGOLD_DK, hand_xy=(264, 226))}

      <!-- Peacock-blue flared skirt -->
      <path d="M150,280 L234,280 L256,342 Q192,356 128,342 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>
      <path d="M138,326 Q192,338 246,326" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>

      <!-- Marigold top -->
      <path d="M148,208 C148,190 236,190 236,208 L234,288 L150,288 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
      <path d="M174,204 Q192,222 210,204" fill="none" stroke="{MAGENTA}" stroke-width="6"/>

      <!-- Girl head (puffs) -->
      {kid_head(196, 146, r=50, smile="big", hair="girl_puffs", eyes="open")}
    </g>

    <!-- Classic Indian bamboo/grass broom (jhadu) -->
    <g transform="rotate(-34 278 292)">
      <!-- Fan of golden grass bristles -->
      <path d="M262,250 L294,250 L338,410 C306,422 250,422 218,410 Z"
            fill="url(#gWood)" stroke="{INK}" stroke-width="8"/>
      <!-- Bristle separation strokes -->
      <path d="M272,292 L248,408 M278,292 L278,414 M284,292 L308,408"
            fill="none" stroke="{BROWN_DK}" stroke-width="4.5"/>
      <!-- Bound handle section & twine rings -->
      <path d="M260,164 C260,148 296,148 296,164 L294,274 L262,274 Z"
            fill="#DCAB66" stroke="{INK}" stroke-width="7.5"/>
      <path d="M258,218 L298,218 M258,236 L298,236 M258,256 L298,256"
            fill="none" stroke="{MAGENTA}" stroke-width="7.5"/>
      <path d="M258,218 L298,218 M258,236 L298,236 M258,256 L298,256"
            fill="none" stroke="{INK}" stroke-width="2.5"/>
    </g>

    <!-- Near arm gripping lower part of jhadu clearly -->
    {_curved_arm("M174,218 Q198,266 252,258", width=22, sleeve_d="M174,218 Q182,238 192,248", sleeve_color=MARIGOLD, hand_xy=(252, 258))}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=148, shadow_ry=18)


def card_actions_21_giving_a_hug() -> str:
    body = f"""
    <!-- 3 floating joyful magenta/pink hearts -->
    {heart(184, 96, 17, MAGENTA)}
    {heart(256, 78, 22, MAGENTA_LT)}
    {heart(328, 102, 16, "#FF9BC3")}

    <!-- Kid's legs & cozy shoes -->
    <path d="M176,346 L172,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M176,346 L172,404" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <path d="M216,346 L220,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M216,346 L220,404" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <ellipse cx="168" cy="408" rx="22" ry="12" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="226" cy="408" rx="22" ry="12" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Kid's torso & head on left leaning snugly in -->
    <g transform="rotate(8 196 250)">
      <path d="M146,244 C146,220 240,220 242,244 L240,356 L148,356 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M150,334 L238,334" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
      {kid_head(196, 182, r=52, smile="big", hair="girl_braids", eyes="happy")}
    </g>

    <!-- Plump warm-brown teddy bear hugged tightly on right -->
    <g transform="translate(306, 300) rotate(-6)">
      <!-- Far teddy ears -->
      <circle cx="-38" cy="-82" r="18" fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>
      <circle cx="-38" cy="-82" r="8.5" fill="#F0CCA2"/>
      <circle cx="38" cy="-82" r="18" fill="url(#gBrown)" stroke="{INK}" stroke-width="7.5"/>
      <circle cx="38" cy="-82" r="8.5" fill="#F0CCA2"/>

      <!-- Teddy stubby sitting legs -->
      <ellipse cx="-32" cy="92" rx="24" ry="20" fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>
      <ellipse cx="-32" cy="92" rx="11" ry="9" fill="#F0CCA2"/>
      <ellipse cx="34" cy="92" rx="24" ry="20" fill="url(#gBrown)" stroke="{INK}" stroke-width="8"/>
      <ellipse cx="34" cy="92" rx="11" ry="9" fill="#F0CCA2"/>

      <!-- Plump teddy torso -->
      <ellipse cx="0" cy="26" rx="62" ry="68" fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
      <ellipse cx="0" cy="32" rx="36" ry="40" fill="#F3D6B1"/>

      <!-- Cute teddy paw reaching affectionately around kid's waist -->
      <path d="M-46,4 C-74,10 -90,4 -90,-12" fill="none" stroke="{INK}" stroke-width="29"/>
      <path d="M-46,4 C-74,10 -90,4 -90,-12" fill="none" stroke="{BROWN}" stroke-width="15"/>
      <!-- Other teddy arm hugging outward -->
      <path d="M44,2 C72,12 80,36 60,48" fill="none" stroke="{INK}" stroke-width="29"/>
      <path d="M44,2 C72,12 80,36 60,48" fill="none" stroke="{BROWN}" stroke-width="15"/>

      <!-- Teddy head -->
      <ellipse cx="0" cy="-42" rx="50" ry="45" fill="url(#gBrown)" stroke="{INK}" stroke-width="8.5"/>
      <ellipse cx="0" cy="-26" rx="22" ry="17" fill="#F3D6B1" stroke="{INK}" stroke-width="5.5"/>
      <ellipse cx="0" cy="-32" rx="8" ry="5.5" fill="{INK}"/>
      <path d="M-10,-22 Q0,-12 10,-22" fill="none" stroke="{INK}" stroke-width="4.5"/>
      {cute_eyes(-18, 18, -46, 7.5, happy=True)}
      {blush(-30, 30, -32, 9, 5.5)}
    </g>

    <!-- Kid's hugging arm wrapping tightly across teddy's plump back & side -->
    {_curved_arm("M176,266 C204,316 290,336 338,306", width=23, sleeve_d="M176,266 C186,284 200,298 212,306", sleeve_color=MAGENTA, hand_xy=(340, 304))}
    <!-- Second little hugging hand peeking from far side of teddy -->
    <circle cx="358" cy="248" r="14" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>
    """
    return wrap_svg(body, shadow_y=418, shadow_rx=148, shadow_ry=18)


def card_actions_22_flying_kiss() -> str:
    body = f"""
    <!-- Girl's legs & shoes -->
    <path d="M188,334 L184,402" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M188,334 L184,402" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <path d="M236,334 L240,402" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M236,334 L240,402" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <ellipse cx="182" cy="408" rx="22" ry="12" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="246" cy="408" rx="22" ry="12" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Left arm cheerfully relaxed on hip -->
    {_curved_arm("M164,254 C122,272 124,310 162,320", width=22, sleeve_d="M164,254 C146,262 134,274 134,286", sleeve_color=MARIGOLD, hand_xy=(162, 318))}

    <!-- Festive marigold-and-peacock outfit -->
    <path d="M162,286 L262,286 L284,352 Q212,366 140,352 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>
    <path d="M150,336 Q212,348 274,336" fill="none" stroke="{MAGENTA}" stroke-width="6.5"/>
    <path d="M162,240 C162,220 262,220 262,240 L262,292 L162,292 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <circle cx="212" cy="260" r="8" fill="{MAGENTA}" stroke="{INK}" stroke-width="3.5"/>

    <!-- Joyful Indian girl head tilted adorably right with wink & kiss -->
    <g transform="rotate(8 212 172)">
      {kid_head(212, 172, r=58, smile="kiss", hair="girl_puffs", eyes="wink")}
    </g>

    <!-- Right arm raised with open palm held just outside lips -->
    {_curved_arm("M256,248 C306,258 312,230 286,216", width=22, sleeve_d="M256,248 C278,254 292,248 298,238", sleeve_color=MARIGOLD, hand_xy=None)}
    <!-- Open flat blowing palm extending toward right -->
    <g transform="translate(284, 214) rotate(-18)">
      <path d="M-12,6 C-6,-10 16,-12 30,-4 C36,0 34,12 22,14 C12,16 -4,18 -12,6 Z"
            fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>
      <path d="M-4,-6 C0,-16 8,-18 12,-6" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>
    </g>

    <!-- Subtle dotted breeze line & two floating rani-magenta hearts -->
    <path d="M320,192 Q346,178 370,166" fill="none" stroke="{MAGENTA_LT}" stroke-width="5" stroke-dasharray="6 10"/>
    {heart(348, 174, 18, MAGENTA)}
    {heart(408, 128, 28, MAGENTA)}
    {sparkle(388, 206, 13, MARIGOLD)}
    {sparkle(438, 180, 10, GOLD)}
    {sparkle(350, 108, 11, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=418, shadow_rx=118, shadow_ry=17)


def card_actions_23_peek_a_boo() -> str:
    body = f"""
    <!-- Playful joy sparkles & wiggle marks -->
    {sparkle(96, 144, 15, MARIGOLD)}
    {sparkle(418, 140, 14, MAGENTA_LT)}
    <path d="M94,206 L72,194 M98,238 L74,244" fill="none" stroke="{PEACOCK}" stroke-width="6.5"/>
    <path d="M418,206 L440,194 M414,238 L438,244" fill="none" stroke="{PEACOCK}" stroke-width="6.5"/>

    <!-- Cute toddler marigold shoulders peeking at bottom -->
    <path d="M148,396 C152,324 360,324 364,396 L364,418 L148,418 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="9"/>
    <path d="M214,344 Q256,374 298,344" fill="none" stroke="{PEACOCK}" stroke-width="8"/>

    <!-- Big close-up giggling toddler head -->
    {kid_head(256, 218, r=96, smile="big", hair="boy_tuft", eyes="open")}

    <!-- Left chunky arm rising from marigold sleeve to hold wide-open hand along left cheek -->
    <path d="M164,396 C132,374 114,332 132,292" fill="none" stroke="{INK}" stroke-width="46"/>
    <path d="M164,396 C132,374 114,332 132,292" fill="none" stroke="{SKIN}" stroke-width="30"/>
    <path d="M164,396 C146,384 132,366 126,348" fill="none" stroke="{INK}" stroke-width="50"/>
    <path d="M164,396 C146,384 132,366 126,348" fill="none" stroke="{MARIGOLD}" stroke-width="34"/>

    <!-- Left open hand framing cheek cleanly OUTSIDE eyes (eyes shine clearly!) -->
    <g transform="translate(144, 286) rotate(12)">
      <rect x="-32" y="-56" width="15" height="44" rx="7.5" transform="rotate(-32 -24 -28)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="-12" y="-66" width="15" height="48" rx="7.5" transform="rotate(-14 -4 -30)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="8" y="-64" width="15" height="46" rx="7.5" transform="rotate(6 16 -30)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="26" y="-48" width="15" height="40" rx="7.5" transform="rotate(30 34 -24)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M-26,6 C-28,-22 34,-22 34,6 C34,30 16,38 4,38 C-12,38 -24,28 -26,6 Z"
            fill="{SKIN}" stroke="{INK}" stroke-width="7"/>
      <path d="M-12,12 Q4,2 16,10" fill="none" stroke="{SKIN_DK}" stroke-width="4"/>
    </g>

    <!-- Right chunky arm rising symmetrically from marigold sleeve -->
    <path d="M348,396 C380,374 398,332 380,292" fill="none" stroke="{INK}" stroke-width="46"/>
    <path d="M348,396 C380,374 398,332 380,292" fill="none" stroke="{SKIN}" stroke-width="30"/>
    <path d="M348,396 C366,384 380,366 386,348" fill="none" stroke="{INK}" stroke-width="50"/>
    <path d="M348,396 C366,384 380,366 386,348" fill="none" stroke="{MARIGOLD}" stroke-width="34"/>

    <!-- Right open hand mirrored cleanly OUTSIDE right eye -->
    <g transform="translate(368, 286) rotate(-12) scale(-1, 1)">
      <rect x="-32" y="-56" width="15" height="44" rx="7.5" transform="rotate(-32 -24 -28)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="-12" y="-66" width="15" height="48" rx="7.5" transform="rotate(-14 -4 -30)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="8" y="-64" width="15" height="46" rx="7.5" transform="rotate(6 16 -30)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="26" y="-48" width="15" height="40" rx="7.5" transform="rotate(30 34 -24)" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M-26,6 C-28,-22 34,-22 34,6 C34,30 16,38 4,38 C-12,38 -24,28 -26,6 Z"
            fill="{SKIN}" stroke="{INK}" stroke-width="7"/>
      <path d="M-12,12 Q4,2 16,10" fill="none" stroke="{SKIN_DK}" stroke-width="4"/>
    </g>
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=136, shadow_ry=14)


def card_actions_24_washing_hands() -> str:
    body = f"""
    <!-- Smiling Indian kid standing behind sink -->
    <path d="M186,256 C186,226 326,226 326,256 L326,312 L186,312 Z"
          fill="url(#gGreen)" stroke="{INK}" stroke-width="8.5"/>
    {kid_head(256, 168, r=58, smile="big", hair="boy_tuft", eyes="open")}

    <!-- Curved steel faucet gooseneck rising cleanly from sink back -->
    <path d="M362,318 L362,250 C362,208 296,204 282,240" fill="none" stroke="{INK}" stroke-width="26"/>
    <path d="M362,318 L362,250 C362,208 296,204 282,240" fill="none" stroke="url(#gSteel)" stroke-width="14"/>
    <!-- Tap cross handle -->
    <path d="M380,296 L402,296 M391,284 L391,306" fill="none" stroke="{INK}" stroke-width="13"/>
    <path d="M380,296 L402,296 M391,284 L391,306" fill="none" stroke="{PEACOCK}" stroke-width="6.5"/>

    <!-- Running sparkling water stream -->
    <path d="M276,248 L266,318 L294,318 L286,248 Z" fill="url(#gSky)" opacity="0.88"/>
    <path d="M279,254 L274,310" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.82"/>
    <path d="M285,264 L288,302" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.72"/>

    <!-- Arms reaching inward rubbing soapy hands under stream -->
    {_curved_arm("M192,258 C180,290 204,312 246,304", width=22, sleeve_d="M192,258 C188,272 188,282 196,292", sleeve_color=GREEN, hand_xy=None)}
    {_curved_arm("M320,258 C332,290 308,312 266,304", width=22, sleeve_d="M320,258 C324,272 324,282 316,292", sleeve_color=GREEN, hand_xy=None)}

    <!-- Rubbing soapy hands -->
    <ellipse cx="248" cy="302" rx="22" ry="15" transform="rotate(-18 248 302)" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="268" cy="302" rx="22" ry="15" transform="rotate(18 268 302)" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>

    <!-- Bright foamy lather mound around hands -->
    <circle cx="242" cy="294" r="13" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
    <circle cx="260" cy="288" r="15" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
    <circle cx="278" cy="294" r="13" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
    <circle cx="252" cy="312" r="11" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>
    <circle cx="270" cy="312" r="11" fill="#FFFFFF" stroke="{INK}" stroke-width="4"/>

    <!-- Glossy rounded white-and-sky-blue sink basin -->
    <rect x="234" y="376" width="44" height="44" rx="8" fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>
    <path d="M116,320 L396,320 C396,380 342,404 256,404 C170,404 116,380 116,320 Z"
          fill="url(#gCream)" stroke="{INK}" stroke-width="9"/>
    <path d="M148,348 C176,384 298,392 356,360" fill="none" stroke="{SKY_LT}" stroke-width="10"/>
    <!-- Rounded rim lip -->
    <rect x="102" y="308" width="308" height="24" rx="12" fill="url(#gSky)" stroke="{INK}" stroke-width="8"/>
    <path d="M124,316 L388,316" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.65"/>

    <!-- Plenty of plump glossy soap bubbles -->
    {_bubble(158, 266, 18, 4.5)}
    {_bubble(134, 224, 13, 4.0)}
    {_bubble(190, 230, 11, 3.8)}
    {_bubble(324, 236, 14, 4.0)}
    {_bubble(340, 284, 11, 3.8)}
    {_bubble(222, 272, 10, 3.6)}
    {_bubble(174, 294, 9, 3.5)}
    {_bubble(298, 274, 10, 3.6)}

    {sparkle(142, 168, 13, MARIGOLD)}
    {sparkle(362, 174, 12, PEACOCK)}
    """
    return wrap_svg(body, shadow_y=424, shadow_rx=112, shadow_ry=15)


def card_actions_25_wearing_shoes() -> str:
    body = f"""
    <!-- Small wooden stool -->
    <path d="M132,316 L118,410 M228,316 L242,410" fill="none" stroke="{INK}" stroke-width="24"/>
    <path d="M132,316 L118,410 M228,316 L242,410" fill="none" stroke="{BROWN_LT}" stroke-width="12"/>
    <rect x="104" y="294" width="152" height="28" rx="12" fill="url(#gWood)" stroke="{INK}" stroke-width="8"/>
    <path d="M120,304 L240,304" fill="none" stroke="#F8E2BA" stroke-width="5"/>

    <!-- Waiting red-and-marigold sneaker on floor -->
    {_sneaker(388, 388, scale=0.95, angle=0)}

    <!-- Floor leg going down cleanly -->
    <path d="M214,296 L276,316 L282,382" fill="none" stroke="{INK}" stroke-width="34"/>
    <path d="M214,296 L276,316 L282,382" fill="none" stroke="{SKIN}" stroke-width="20"/>
    <!-- Clean rounded filled white sock planted neatly on floor -->
    <path d="M268,366 L296,366 L296,386 C312,386 324,392 324,402 C324,410 314,414 300,414 L276,414 C268,414 266,406 268,396 Z"
          fill="#FFFFFF" stroke="{INK}" stroke-width="7"/>
    <path d="M270,376 L294,376" fill="none" stroke="{PEACOCK}" stroke-width="4.5"/>

    <!-- Cheerful seated Indian boy -->
    <!-- Shorts -->
    <path d="M148,262 L238,262 L248,310 L144,310 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <!-- Peacock-blue shirt -->
    <path d="M148,196 C148,176 232,176 234,196 L236,272 L146,272 Z"
          fill="url(#gPeacock)" stroke="{INK}" stroke-width="8"/>
    <!-- Boy head looking happily down at his shoe -->
    <g transform="rotate(14 196 132)">
      {kid_head(196, 132, r=50, smile="big", hair="boy_tuft", eyes="open")}
    </g>

    <!-- Lifted leg reaching up toward hands -->
    <path d="M188,284 C232,272 268,262 292,302" fill="none" stroke="{INK}" stroke-width="34"/>
    <path d="M188,284 C232,272 268,262 292,302" fill="none" stroke="{SKIN}" stroke-width="20"/>
    <!-- Bright red-and-marigold sneaker being tied on lifted foot -->
    {_sneaker(310, 310, scale=0.98, angle=-14)}

    <!-- Both arms reaching down neatly onto the sneaker bow laces -->
    {_curved_arm("M222,208 C264,218 286,252 308,288", width=21, sleeve_d="M222,208 C242,212 256,220 264,230", sleeve_color=PEACOCK_DK, hand_xy=(310, 288))}
    {_curved_arm("M164,212 C188,248 236,268 286,288", width=22, sleeve_d="M164,212 C172,226 184,238 196,244", sleeve_color=PEACOCK, hand_xy=(288, 288))}

    {sparkle(374, 268, 13, MARIGOLD)}
    {sparkle(400, 294, 10, PEACOCK)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=166, shadow_ry=18)


def card_actions_26_reading_a_book() -> str:
    body = f"""
    <!-- Cozy cross-legged knees/pants -->
    <ellipse cx="164" cy="382" rx="68" ry="30" transform="rotate(-12 164 382)" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
    <ellipse cx="348" cy="382" rx="68" ry="30" transform="rotate(12 348 382)" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
    <!-- Cute tucked feet -->
    <ellipse cx="222" cy="402" rx="22" ry="13" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="290" cy="402" rx="22" ry="13" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>

    <!-- Curious smiling girl's torso & braids head raised nicely above book -->
    <path d="M196,212 C196,188 316,188 316,212 L326,348 L186,348 Z"
          fill="url(#gOrange)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M234,202 Q256,222 278,202" fill="none" stroke="{MARIGOLD}" stroke-width="6"/>
    {kid_head(256, 142, r=56, smile="big", hair="girl_braids", eyes="open")}

    <!-- Big open colorful picture book angled toward viewer -->
    <g transform="translate(256, 306)">
      <!-- Thick magenta outer hard cover -->
      <path d="M-136,-50 Q-68,-64 0,-44 Q68,-64 136,-50 L124,78 Q64,62 0,80 Q-64,62 -124,78 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="9"/>
      <!-- Left curved cream page -->
      <path d="M-122,-42 Q-62,-56 0,-36 L0,68 Q-60,52 -112,68 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="6.5"/>
      <!-- Right curved cream page -->
      <path d="M0,-36 Q62,-56 122,-42 L112,68 Q60,52 0,68 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="6.5"/>

      <!-- Pure blank colorful illustrations on pages (ZERO text/lines!) -->
      <rect x="-102" y="-26" width="84" height="72" rx="10" fill="{SKY_LT}" stroke="{INK}" stroke-width="4"/>
      <circle cx="-78" cy="-4" r="14" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3.5"/>
      <path d="M-100,40 Q-72,14 -42,30 Q-26,18 -20,28 L-20,44 L-100,44 Z" fill="{GREEN}" stroke="{INK}" stroke-width="3.5"/>

      <rect x="18" y="-26" width="84" height="72" rx="10" fill="#FFF2DC" stroke="{INK}" stroke-width="4"/>
      <path d="M30,36 A30,30 0 0,1 90,36" fill="none" stroke="{MAGENTA}" stroke-width="8"/>
      <path d="M40,36 A20,20 0 0,1 80,36" fill="none" stroke="{MARIGOLD}" stroke-width="8"/>
      <path d="M50,36 A10,10 0 0,1 70,36" fill="none" stroke="{PEACOCK}" stroke-width="7"/>
      <circle cx="84" cy="-6" r="7" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>

      <!-- Center spine fold highlight -->
      <path d="M0,-34 L0,68" fill="none" stroke="{INK}" stroke-width="5.5"/>
    </g>

    <!-- Both hands holding outer book edges securely -->
    <circle cx="128" cy="314" r="18" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>
    <circle cx="384" cy="314" r="18" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>

    {sparkle(132, 126, 13, MARIGOLD)}
    {sparkle(382, 128, 12, PEACOCK)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=162, shadow_ry=18)


def card_actions_27_blowing_a_balloon() -> str:
    body = f"""
    <!-- Boy's legs & sneakers -->
    <path d="M138,340 L132,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M138,340 L132,404" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <path d="M188,340 L194,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M188,340 L194,404" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <ellipse cx="132" cy="408" rx="22" ry="12" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="198" cy="408" rx="22" ry="12" fill="url(#gMarigold)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Boy leaning eagerly toward balloon -->
    <g transform="rotate(8 168 250)">
      <path d="M114,244 C114,218 214,218 216,244 L214,352 L116,352 Z"
            fill="url(#gGreen)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M118,328 L212,328" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
      {kid_head(168, 178, r=56, smile="blow", hair="boy_tuft", eyes="happy")}
      {_puffed_cheek_overlays(168, 178, r=56)}
    </g>

    <!-- Curly dangling balloon ribbon string -->
    <path d="M236,216 C228,256 268,266 254,306 C244,334 278,346 272,380"
          fill="none" stroke="{MARIGOLD_DK}" stroke-width="5.5"/>

    <!-- Big plump glossy rani-magenta balloon -->
    <path d="M226,204 C216,192 228,184 236,196 Z" fill="{MAGENTA_DK}" stroke="{INK}" stroke-width="6"/>
    <path d="M234,200 C252,118 320,86 382,114 C442,140 448,224 404,268 C362,310 278,284 234,200 Z"
          fill="url(#gMagenta)" stroke="{INK}" stroke-width="9"/>
    <!-- Curved glossy white shine highlights -->
    <path d="M294,140 C318,118 354,116 378,132" fill="none" stroke="#FFFFFF" stroke-width="11" opacity="0.62"/>
    <circle cx="282" cy="158" r="7" fill="#FFFFFF" opacity="0.68"/>

    <!-- Expansion motion arcs showing it puffing bigger! -->
    <path d="M446,162 Q458,188 446,216" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>
    <path d="M358,84 Q388,82 414,102" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>

    <!-- Both arms holding balloon neck right near lips -->
    {_curved_arm("M196,246 C222,250 232,226 232,208", width=21, sleeve_d="M196,246 C208,248 218,242 224,234", sleeve_color=GREEN, hand_xy=(230, 206))}
    {_curved_arm("M132,248 C154,282 198,274 222,222", width=21, sleeve_d="M132,248 C142,262 154,270 166,268", sleeve_color=GREEN_DK, hand_xy=(222, 222))}

    {sparkle(424, 276, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=416, shadow_rx=118, shadow_ry=17)


def card_actions_28_flying_a_kite() -> str:
    body = f"""
    <!-- Sweeping sky cloud puff separated clearly from kite -->
    <path d="M242,88 C242,72 266,66 278,78 C290,62 320,66 322,86 C332,88 332,104 318,104 L248,104 C236,104 236,90 242,88 Z"
          fill="{SKY_LT}" stroke="{INK}" stroke-width="5"/>

    <!-- Sweeping curved string from charkhi to kite -->
    <path d="M224,264 C288,246 318,200 364,162" fill="none" stroke="{INK}" stroke-width="4"/>

    <!-- Festive marigold-and-magenta diamond kite (patang) with bow tail -->
    <g transform="translate(370, 144) rotate(22)">
      <!-- Fluttering wavy ribbon tail & bows -->
      <path d="M0,62 C18,88 -24,116 4,148 C18,164 -6,184 6,204"
            fill="none" stroke="{MAGENTA}" stroke-width="5.5"/>
      <!-- Little bow knots on tail -->
      <path d="M-12,112 L10,104 L-8,98 L12,118 Z" fill="{PEACOCK}" stroke="{INK}" stroke-width="3"/>
      <path d="M-14,158 L10,150 L-10,144 L12,164 Z" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>

      <!-- Traditional triangular tail fin -->
      <path d="M0,48 L-24,72 L24,72 Z" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>

      <!-- Diamond kite body split marigold & magenta -->
      <path d="M0,-64 L54,0 L0,56 L-54,0 Z" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
      <path d="M0,-64 L54,0 L0,0 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5"/>
      <path d="M-54,0 L0,0 L0,56 Z" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5"/>

      <!-- Curved bamboo cross-spar & center spine -->
      <path d="M-52,0 Q0,-24 52,0" fill="none" stroke="{INK}" stroke-width="5"/>
      <path d="M0,-62 L0,56" fill="none" stroke="{INK}" stroke-width="5"/>
      <circle cx="0" cy="-12" r="7" fill="#FFFFFF" stroke="{INK}" stroke-width="3.5"/>
    </g>

    <!-- Joyful Indian kid looking up smiling -->
    <path d="M134,334 L122,402" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M134,334 L122,402" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <path d="M178,334 L190,402" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M178,334 L190,402" fill="none" stroke="{PEACOCK_DK}" stroke-width="18"/>
    <ellipse cx="122" cy="408" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="196" cy="408" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Marigold kurta -->
    <path d="M110,248 C110,224 202,224 204,248 L208,348 L106,348 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
    <path d="M110,328 L204,328" fill="none" stroke="{MAGENTA}" stroke-width="7"/>

    <!-- Head tilted joyfully upward toward kite -->
    <g transform="rotate(-14 156 184)">
      {kid_head(156, 184, r=52, smile="big", hair="boy_tuft", eyes="open")}
    </g>

    <!-- Wooden kite spool (charkhi) held with both hands -->
    <g transform="translate(230, 266) rotate(-18)">
      <!-- Handles sticking out top/bottom -->
      <line x1="0" y1="-44" x2="0" y2="44" stroke="{INK}" stroke-width="14"/>
      <line x1="0" y1="-44" x2="0" y2="44" stroke="{BROWN_LT}" stroke-width="7"/>
      <!-- Flanges -->
      <ellipse cx="0" cy="-24" rx="24" ry="8" fill="url(#gWood)" stroke="{INK}" stroke-width="5.5"/>
      <ellipse cx="0" cy="24" rx="24" ry="8" fill="url(#gWood)" stroke="{INK}" stroke-width="5.5"/>
      <!-- Thread drum wound in bright magenta -->
      <rect x="-18" y="-22" width="36" height="44" rx="6" fill="url(#gMagenta)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M-16,-8 L16,-8 M-16,6 L16,6" fill="none" stroke="{MARIGOLD_LT}" stroke-width="3.5"/>
    </g>

    <!-- Both arms holding charkhi -->
    {_curved_arm("M192,250 Q210,250 222,248", width=20, sleeve_d="M192,250 L204,250", sleeve_color=MARIGOLD_DK, hand_xy=(224, 246))}
    {_curved_arm("M126,256 Q168,296 226,286", width=21, sleeve_d="M126,256 Q142,272 158,280", sleeve_color=MARIGOLD, hand_xy=(226, 286))}

    {sparkle(442, 98, 12, MARIGOLD)}
    {sparkle(258, 148, 11, GOLD)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=114, shadow_ry=16)


def card_actions_29_riding_a_cycle() -> str:
    def wheel(cx: float, cy: float, r: float = 64) -> str:
        spokes = "".join(
            f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + math.cos(a) * (r - 12):.1f}" y2="{cy + math.sin(a) * (r - 12):.1f}" stroke="{STEEL_DK}" stroke-width="4.5"/>'
            for a in [i * math.pi / 4 for i in range(8)]
        )
        return (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="20"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="#362C4A" stroke-width="9"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 11:.1f}" fill="none" stroke="{STEEL_LT}" stroke-width="4"/>'
            f'{spokes}'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5"/>'
        )

    body = f"""
    <!-- Playful speed motion arcs behind -->
    <path d="M56,314 L92,314 M46,342 L84,342 M62,370 L98,370" fill="none" stroke="{SKY}" stroke-width="6.5"/>

    <!-- Back leg behind bike frame -->
    <path d="M214,254 L232,306 L220,342" fill="none" stroke="{INK}" stroke-width="28"/>
    <path d="M214,254 L232,306 L220,342" fill="none" stroke="{SKIN_DK}" stroke-width="15"/>
    <ellipse cx="228" cy="346" rx="18" ry="10" fill="url(#gRed)" stroke="{INK}" stroke-width="5.5"/>

    <!-- Both spoked bicycle wheels -->
    {wheel(154, 348, 60)}
    {wheel(364, 348, 60)}

    <!-- Plump peacock-blue bicycle frame -->
    <path d="M154,348 L244,348 L322,262 L212,262 Z" fill="none" stroke="{INK}" stroke-width="22"/>
    <path d="M154,348 L244,348 L322,262 L212,262 Z" fill="none" stroke="{PEACOCK}" stroke-width="11"/>
    <!-- Seat post & front fork -->
    <path d="M244,348 L206,242" fill="none" stroke="{INK}" stroke-width="22"/>
    <path d="M244,348 L206,242" fill="none" stroke="{PEACOCK}" stroke-width="11"/>
    <path d="M364,348 L314,226" fill="none" stroke="{INK}" stroke-width="22"/>
    <path d="M364,348 L314,226" fill="none" stroke="{PEACOCK}" stroke-width="11"/>

    <!-- Crank & pedal -->
    <circle cx="244" cy="348" r="19" fill="url(#gSteel)" stroke="{INK}" stroke-width="6"/>
    <line x1="244" y1="348" x2="262" y2="372" stroke="{INK}" stroke-width="9"/>
    <rect x="250" y="366" width="26" height="10" rx="5" fill="{BROWN_DK}" stroke="{INK}" stroke-width="4"/>

    <!-- Rounded brown saddle seat -->
    <ellipse cx="204" cy="238" rx="28" ry="12" fill="url(#gBrown)" stroke="{INK}" stroke-width="7"/>

    <!-- Sweeping handlebars & tiny brass bell -->
    <path d="M314,226 L310,206 Q304,196 286,204" fill="none" stroke="{INK}" stroke-width="18"/>
    <path d="M314,226 L310,206 Q304,196 286,204" fill="none" stroke="{STEEL}" stroke-width="8"/>
    <circle cx="320" cy="198" r="9" fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>

    <!-- Excited Indian kid leaning forward happily -->
    <g transform="rotate(10 220 196)">
      <!-- Orange/marigold shirt -->
      <path d="M182,184 C182,162 246,162 246,184 L244,244 L182,244 Z"
            fill="url(#gOrange)" stroke="{INK}" stroke-width="8"/>
      <!-- Kid head -->
      {kid_head(228, 134, r=48, smile="big", hair="boy_tuft", eyes="open")}
      <!-- Helmet chin strap hugging neatly along jaw & under chin (NOT across face!) -->
      <path d="M184,126 C184,166 206,182 228,182" fill="none" stroke="{INK}" stroke-width="5"/>
      <!-- Bright marigold safety helmet sitting cleanly above eyebrows -->
      <path d="M172,114 C176,60 280,60 284,114 Z"
            fill="url(#gMarigold)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M168,114 L288,114" fill="none" stroke="{INK}" stroke-width="10"/>
      <path d="M196,86 C216,72 242,72 258,86" fill="none" stroke="#FFFFFF" stroke-width="7" opacity="0.65"/>
    </g>

    <!-- Near bent leg on front pedal -->
    <path d="M210,244 C252,262 268,286 254,358" fill="none" stroke="{INK}" stroke-width="30"/>
    <path d="M210,244 C252,262 268,286 254,358" fill="none" stroke="{SKIN}" stroke-width="16"/>
    <ellipse cx="264" cy="362" rx="20" ry="11" fill="url(#gRed)" stroke="{INK}" stroke-width="6"/>

    <!-- Arms gripping handlebars -->
    {_curved_arm("M224,186 Q256,192 288,204", width=20, sleeve_d="M224,186 Q240,188 250,192", sleeve_color=ORANGE, hand_xy=(288, 204))}

    {sparkle(362, 118, 13, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=166, shadow_ry=17)


def card_actions_30_playing_the_drum() -> str:
    body = f"""
    <!-- Floating joyful music notes -->
    {music_note(110, 148, 22, MAGENTA)}
    {music_note(384, 128, 24, PEACOCK)}
    {music_note(432, 204, 17, MARIGOLD_DK)}

    <!-- Joyful Indian kid sitting cross-legged behind dholak -->
    <ellipse cx="176" cy="382" rx="56" ry="26" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <ellipse cx="336" cy="382" rx="56" ry="26" fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <path d="M198,214 C198,186 314,186 314,214 L322,320 L190,320 Z"
          fill="url(#gMagenta)" stroke="{INK}" stroke-width="8.5"/>
    {kid_head(256, 152, r=56, smile="big", hair="boy_tuft", eyes="happy")}

    <!-- Classic plump festive Indian dholak drum resting horizontally -->
    <g transform="translate(256, 338) rotate(-4)">
      <!-- Barrel wooden body -->
      <path d="M-112,-46 C-56,-76 56,-76 112,-46 L112,46 C56,76 -56,76 -112,46 Z"
            fill="url(#gBrown)" stroke="{INK}" stroke-width="9"/>
      <!-- Warm wooden highlight band -->
      <path d="M-74,-34 C-26,-52 26,-52 74,-34" fill="none" stroke="{BROWN_LT}" stroke-width="10" opacity="0.58"/>

      <!-- Crisscrossing marigold/magenta taut rope lacing -->
      <path d="M-98,-46 L-62,48 L-26,-58 L12,56 L50,-56 L86,46"
            fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
      <path d="M-98,46 L-62,-54 L-26,56 L12,-58 L50,56 L86,-48"
            fill="none" stroke="{MARIGOLD_LT}" stroke-width="5.5"/>
      <!-- Cute tuning rings -->
      <circle cx="-62" cy="-2" r="7" fill="{MAGENTA}" stroke="{INK}" stroke-width="3.5"/>
      <circle cx="12" cy="0" r="7" fill="{MAGENTA}" stroke="{INK}" stroke-width="3.5"/>

      <!-- Left & right cream drumheads -->
      <ellipse cx="-112" cy="0" rx="28" ry="54" fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>
      <ellipse cx="-112" cy="0" rx="18" ry="38" fill="none" stroke="{MARIGOLD}" stroke-width="4.5"/>

      <ellipse cx="112" cy="0" rx="26" ry="50" fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>
      <ellipse cx="112" cy="0" rx="16" ry="34" fill="none" stroke="{MAGENTA}" stroke-width="4"/>
      <!-- Iconic dark syahi tuning spot on treble head -->
      <ellipse cx="116" cy="0" rx="9" ry="18" fill="#2C2040"/>
    </g>

    <!-- Both arms raised drumming right onto the left & right cream drumheads -->
    {_curved_arm("M200,224 C150,214 128,256 142,306", width=22, sleeve_d="M200,224 C180,220 164,226 154,238", sleeve_color=MAGENTA, hand_xy=None)}
    <ellipse cx="142" cy="312" rx="18" ry="13" transform="rotate(-24 142 312)" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>

    {_curved_arm("M312,224 C368,208 388,244 374,290", width=22, sleeve_d="M312,224 C334,218 350,224 360,236", sleeve_color=MAGENTA, hand_xy=None)}
    <ellipse cx="372" cy="294" rx="18" ry="13" transform="rotate(24 372 294)" fill="{SKIN}" stroke="{INK}" stroke-width="6.5"/>

    <!-- Joyful golden drumbeat arcs -->
    <path d="M104,296 Q90,316 102,338" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>
    <path d="M408,284 Q424,302 414,324" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>
    <path d="M114,274 L132,268 M396,264 L378,258" fill="none" stroke="{ORANGE}" stroke-width="6"/>
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=160, shadow_ry=18)


def card_actions_31_blowing_birthday_candles() -> str:
    body = f"""
    <!-- Girl's legs & cozy shoes planted solidly on floor (solid SKIN avoids zero-width gradient bug) -->
    <path d="M104,334 L94,404" fill="none" stroke="{INK}" stroke-width="30"/>
    <path d="M104,334 L94,404" fill="none" stroke="{SKIN}" stroke-width="17"/>
    <path d="M150,334 L148,404" fill="none" stroke="{INK}" stroke-width="30"/>
    <path d="M150,334 L148,404" fill="none" stroke="{SKIN}" stroke-width="17"/>
    <ellipse cx="102" cy="408" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="156" cy="408" rx="22" ry="12" fill="url(#gMagenta)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Happy Indian girl on left leaning cheerfully toward cake -->
    <g transform="rotate(9 144 256)">
      <!-- Peacock top -->
      <path d="M88,246 C88,220 184,220 184,246 L192,344 L80,344 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="8.5"/>
      <path d="M88,324 L186,324" fill="none" stroke="{MARIGOLD}" stroke-width="7"/>
      <!-- Arms held cheerfully forward near waist -->
      {_curved_arm("M170,264 Q198,284 218,288", width=19, sleeve_d="M170,264 Q184,274 192,278", sleeve_color=PEACOCK_DK, hand_xy=(218, 288))}
      {kid_head(144, 180, r=54, smile="blow", hair="girl_puffs", eyes="happy")}
      {_puffed_cheek_overlays(144, 180, r=54)}
    </g>

    <!-- Gentle swirling air puffs streaming toward candles -->
    <path d="M196,198 Q232,186 262,200" fill="none" stroke="{SKY}" stroke-width="6"/>
    <path d="M210,214 Q250,208 278,222 Q290,228 282,238" fill="none" stroke="{SKY_LT}" stroke-width="6"/>
    <circle cx="234" cy="182" r="6" fill="#FFFFFF" stroke="{SKY}" stroke-width="3"/>

    <!-- Festive glowing frosted birthday cake on pedestal stand -->
    <g transform="translate(348, 306)">
      <!-- Soft glow halo around candles -->
      <circle cx="0" cy="-98" r="96" fill="url(#gGlow)"/>

      <!-- Pedestal stand -->
      <path d="M-40,104 L40,104 L18,68 L-18,68 Z" fill="url(#gSteel)" stroke="{INK}" stroke-width="7.5"/>
      <ellipse cx="0" cy="64" rx="108" ry="18" fill="url(#gCream)" stroke="{INK}" stroke-width="8"/>

      <!-- Tall plump cream-and-magenta frosted cake -->
      <path d="M-84,-24 L84,-24 L84,56 C84,72 -84,72 -84,56 Z"
            fill="url(#gCream)" stroke="{INK}" stroke-width="8.5"/>
      <!-- Mid magenta jam ribbon -->
      <path d="M-82,22 Q-42,32 0,22 Q42,12 82,22" fill="none" stroke="{MAGENTA}" stroke-width="9"/>
      <!-- Festive marigold base dots -->
      <circle cx="-58" cy="56" r="7" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>
      <circle cx="-28" cy="60" r="7" fill="{PEACOCK}" stroke="{INK}" stroke-width="3"/>
      <circle cx="2" cy="62" r="7" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>
      <circle cx="32" cy="60" r="7" fill="{PEACOCK}" stroke="{INK}" stroke-width="3"/>
      <circle cx="62" cy="56" r="7" fill="{MARIGOLD}" stroke="{INK}" stroke-width="3"/>

      <!-- Scalloped dripping magenta frosting top -->
      <path d="M-86,-22 C-86,-42 86,-42 86,-22 L86,-2 C74,10 62,10 54,-6 C46,16 26,18 18,-4 C8,18 -14,18 -22,-4 C-32,14 -50,12 -58,-6 C-68,10 -78,8 -86,-4 Z"
            fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>
      <!-- Cute sprinkles -->
      <circle cx="-44" cy="-22" r="4.5" fill="{MARIGOLD_LT}"/>
      <circle cx="4" cy="-26" r="4.5" fill="{SKY_LT}"/>
      <circle cx="46" cy="-22" r="4.5" fill="{MARIGOLD_LT}"/>

      <!-- 3 glowing striped candles with flames bending right from breeze -->
      <rect x="-50" y="-82" width="16" height="50" rx="6" fill="url(#gMarigold)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M-48,-66 L-36,-58 M-48,-50 L-36,-42" stroke="#FFFFFF" stroke-width="4.5"/>
      <path d="M-42,-88 C-48,-102 -36,-116 -24,-120 C-22,-104 -32,-88 -42,-88 Z"
            fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>

      <rect x="-8" y="-92" width="16" height="58" rx="6" fill="url(#gPeacock)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M-6,-76 L6,-68 M-6,-58 L6,-50" stroke="#FFFFFF" stroke-width="4.5"/>
      <path d="M0,-98 C-6,-112 6,-126 18,-130 C20,-114 10,-98 0,-98 Z"
            fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>

      <rect x="34" y="-82" width="16" height="50" rx="6" fill="url(#gGreen)" stroke="{INK}" stroke-width="5.5"/>
      <path d="M36,-66 L48,-58 M36,-50 L48,-42" stroke="#FFFFFF" stroke-width="4.5"/>
      <path d="M42,-88 C36,-102 48,-116 60,-120 C62,-104 52,-88 42,-88 Z"
            fill="url(#gGold)" stroke="{INK}" stroke-width="4.5"/>
    </g>

    {sparkle(426, 138, 12, MARIGOLD)}
    """
    return wrap_svg(body, shadow_y=414, shadow_rx=168, shadow_ry=17)


def card_actions_32_combing_hair() -> str:
    body = f"""
    <!-- Girl standing proudly brushing her hair -->
    <path d="M214,344 L210,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M214,344 L210,404" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <path d="M276,344 L280,404" fill="none" stroke="{INK}" stroke-width="32"/>
    <path d="M276,344 L280,404" fill="none" stroke="{SKIN}" stroke-width="18"/>
    <ellipse cx="206" cy="408" rx="22" ry="12" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>
    <ellipse cx="284" cy="408" rx="22" ry="12" fill="url(#gPeacock)" stroke="{INK}" stroke-width="6.5"/>

    <!-- Left arm gently resting near braid/hip -->
    {_curved_arm("M192,262 C148,274 146,312 184,322", width=22, sleeve_d="M192,262 C172,266 162,276 160,286", sleeve_color=MARIGOLD, hand_xy=(184, 322))}

    <!-- Festive marigold & magenta outfit -->
    <path d="M188,292 L302,292 L324,358 Q245,374 166,358 Z"
          fill="url(#gMagenta)" stroke="{INK}" stroke-width="8"/>
    <path d="M178,342 Q245,356 312,342" fill="none" stroke="{MARIGOLD}" stroke-width="6.5"/>
    <path d="M188,246 C188,224 302,224 302,246 L302,298 L188,298 Z"
          fill="url(#gMarigold)" stroke="{INK}" stroke-width="8"/>
    <path d="M220,236 Q245,256 270,236" fill="none" stroke="{MAGENTA}" stroke-width="6.5"/>

    <!-- Big adorable girl head with long flowing hair/braids -->
    {kid_head(245, 178, r=64, smile="big", hair="girl_braids", eyes="open")}

    <!-- Glossy shine highlight curves on combed hair -->
    <path d="M206,130 C226,118 258,118 278,128" fill="none" stroke="#6F6088" stroke-width="7" opacity="0.72"/>

    <!-- Raised arm holding chunky peacock-blue wide-tooth comb up near hair -->
    {_curved_arm("M296,252 C356,238 364,192 338,154", width=23, sleeve_d="M296,252 C320,248 334,238 342,224", sleeve_color=MARIGOLD, hand_xy=None)}

    <!-- Chunky peacock-blue wide-tooth comb brushing smoothly down side of hair -->
    <g transform="translate(302, 144) rotate(-22)">
      <!-- Wide-tooth prongs -->
      <path d="M-24,-10 L-24,18 M-14,-10 L-14,18 M-4,-10 L-4,18 M6,-10 L6,18 M16,-10 L16,18"
            fill="none" stroke="{INK}" stroke-width="9"/>
      <path d="M-24,-10 L-24,18 M-14,-10 L-14,18 M-4,-10 L-4,18 M6,-10 L6,18 M16,-10 L16,18"
            fill="none" stroke="{PEACOCK_LT}" stroke-width="4.5"/>
      <!-- Plump rounded comb spine & handle -->
      <path d="M-32,-20 C-32,-30 24,-30 24,-20 L24,-6 L-32,-6 Z"
            fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>
      <rect x="20" y="-22" width="52" height="16" rx="8" fill="url(#gPeacock)" stroke="{INK}" stroke-width="7"/>
      <path d="M-18,-18 L12,-18" fill="none" stroke="#FFFFFF" stroke-width="4" opacity="0.65"/>
    </g>

    <!-- Hand gripping comb handle -->
    <circle cx="344" cy="138" r="16" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>

    <!-- Two tiny golden shine sparkles near freshly combed hair -->
    {sparkle(162, 114, 15, MARIGOLD)}
    {sparkle(292, 92, 13, GOLD)}
    """
    return wrap_svg(body, shadow_y=416, shadow_rx=118, shadow_ry=17)


CARDS = [
    ("card_sounds_22_fish", card_sounds_22_fish),
    ("card_sounds_23_bear", card_sounds_23_bear),
    ("card_sounds_24_crow", card_sounds_24_crow),
    ("card_sounds_25_camel", card_sounds_25_camel),
    ("card_sounds_26_parrot", card_sounds_26_parrot),
    ("card_sounds_27_tortoise", card_sounds_27_tortoise),
    ("card_sounds_28_butterfly", card_sounds_28_butterfly),
    ("card_actions_19_driving_a_car", card_actions_19_driving_a_car),
    ("card_actions_20_sweeping_the_floor", card_actions_20_sweeping_the_floor),
    ("card_actions_21_giving_a_hug", card_actions_21_giving_a_hug),
    ("card_actions_22_flying_kiss", card_actions_22_flying_kiss),
    ("card_actions_23_peek_a_boo", card_actions_23_peek_a_boo),
    ("card_actions_24_washing_hands", card_actions_24_washing_hands),
    ("card_actions_25_wearing_shoes", card_actions_25_wearing_shoes),
    ("card_actions_26_reading_a_book", card_actions_26_reading_a_book),
    ("card_actions_27_blowing_a_balloon", card_actions_27_blowing_a_balloon),
    ("card_actions_28_flying_a_kite", card_actions_28_flying_a_kite),
    ("card_actions_29_riding_a_cycle", card_actions_29_riding_a_cycle),
    ("card_actions_30_playing_the_drum", card_actions_30_playing_the_drum),
    ("card_actions_31_blowing_birthday_candles", card_actions_31_blowing_birthday_candles),
    ("card_actions_32_combing_hair", card_actions_32_combing_hair),
]


def main() -> None:
    generated = []
    for name, fn in CARDS:
        svg = fn()
        if "<text" in svg.lower():
            raise ValueError(f"{name} contains forbidden <text> tag!")
        path = save_svg(name, svg)
        generated.append((name, path, len(svg)))
        print(f"Wrote {name}.svg ({len(svg)} bytes)")
    print(f"Generated {len(generated)} SVGs cleanly.")


if __name__ == "__main__":
    main()

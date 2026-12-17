#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — one-frame visual gag.

Draws a bold, thumbnail-readable cartoon with Pillow at 2x and downscales
to 1024x1024: a huge orange cat sitting on an oversized keyboard, one paw
still planted on glowing keys, the other raised in denial, tilted halo,
wide innocent eyes looking sideways, while the monitor behind shows the
gibberish it just typed — already SENT to the boss.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample
W = H = 1024 * S

NAVY = (24, 28, 58)
NAVY2 = (38, 44, 86)
DESK = (96, 62, 44)
DESK2 = (122, 82, 56)
ORANGE = (245, 146, 44)
ORANGE_D = (214, 108, 24)
CREAM = (255, 236, 205)
PINK = (255, 150, 165)
INK = (28, 24, 40)
WHITE = (255, 255, 255)
SCREEN = (16, 42, 38)
GREEN = (94, 255, 170)
YELLOW = (255, 214, 64)
KEY = (238, 240, 248)
KEY_D = (178, 186, 210)
RED = (238, 64, 64)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in names:
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    return ImageFont.load_default(size=size * S)


def rr(d, box, r, **kw):
    d.rounded_rectangle([c * S for c in box], radius=r * S, **kw)


def ell(d, box, **kw):
    d.ellipse([c * S for c in box], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(d, pts, fill, w):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint="curve")


def text(d, xy, s, size, fill, anchor="mm", bold=True):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size, bold), fill=fill, anchor=anchor)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- room: wall glow + desk ----
    for i in range(28):
        t = i / 28
        d.rectangle([0, i * H / 28, W, (i + 1) * H / 28 + 1],
                    fill=tuple(int(NAVY[j] + (NAVY2[j] - NAVY[j]) * t) for j in range(3)))
    ell(d, (180, 40, 900, 640), fill=(90, 110, 200, 60))          # screen glow halo
    d.rectangle([0, 760 * S, W, H], fill=DESK)
    d.rectangle([0, 760 * S, W, 782 * S], fill=DESK2)

    # ---- monitor (behind, top-right) with gibberish ----
    rr(d, (468, 58, 992, 470), 26, fill=INK)
    rr(d, (492, 82, 968, 418), 14, fill=SCREEN)
    rr(d, (492, 82, 968, 140), 14, fill=(28, 70, 62))
    d.rectangle([492 * S, 122 * S, 968 * S, 140 * S], fill=(28, 70, 62))
    for i, c in enumerate([RED, YELLOW, GREEN]):
        ell(d, (516 + i * 40, 98, 544 + i * 40, 126), fill=c)
    text(d, (640, 112), "MAIL", 30, WHITE, anchor="lm")
    text(d, (648, 172), "TO: BOSS", 42, WHITE, anchor="lm")
    text(d, (648, 234), "asdfghjkl;;", 46, GREEN, anchor="lm")
    text(d, (648, 298), "qwertyuiop!", 46, GREEN, anchor="lm")
    text(d, (648, 362), "zzzzzz;;;;", 46, GREEN, anchor="lm")
    # SENT stamp, rotated
    stamp = Image.new("RGBA", (340 * S, 110 * S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([6 * S, 6 * S, 334 * S, 104 * S], radius=16 * S,
                         outline=RED, width=9 * S)
    sd.text((170 * S, 55 * S), "SENT!", font=font(62), fill=RED, anchor="mm")
    stamp = stamp.rotate(12, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (668 * S, 322 * S), stamp)
    d = ImageDraw.Draw(img, "RGBA")
    # monitor stand
    poly(d, [(690, 470), (780, 470), (810, 560), (660, 560)], fill=INK)
    rr(d, (620, 548, 850, 578), 12, fill=INK)

    # ---- oversized keyboard (foreground, perspective) ----
    poly(d, [(40, 700), (984, 700), (1024, 1024), (0, 1024)], fill=(52, 56, 84))
    poly(d, [(40, 700), (984, 700), (1000, 760), (24, 760)], fill=(74, 80, 116))
    rows = [
        (726, 58, "QWERTYUIOP"),
        (796, 66, "ASDFGHJKL;"),
        (876, 76, "ZXCVBNM,."),
    ]
    glow_keys = {(1, 0), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1)}
    for ri, (y, kh, letters) in enumerate(rows):
        n = len(letters)
        kw = 880 / n
        x0 = 72 + ri * 26
        for ci, ch in enumerate(letters):
            x = x0 + ci * kw
            pressed = (ri, ci) in glow_keys
            fill = YELLOW if pressed else KEY
            rr(d, (x, y + (8 if pressed else 0), x + kw - 12, y + kh), 12,
               fill=fill, outline=KEY_D, width=3 * S)
            text(d, (x + (kw - 12) / 2, y + kh / 2 + (8 if pressed else 0)),
                 ch, 40, INK)
    # spacebar
    rr(d, (300, 962, 724, 1012), 14, fill=KEY, outline=KEY_D, width=3 * S)

    # flying typed letters near the planted paw
    for (x, y, ch, sz, ang) in [(150, 640, "a", 64, -18), (96, 566, "s", 54, 14),
                                (212, 566, "d", 58, -8), (70, 478, "f", 48, 20),
                                (262, 492, ";", 60, 0)]:
        t = Image.new("RGBA", (110 * S, 110 * S), (0, 0, 0, 0))
        td = ImageDraw.Draw(t)
        td.text((55 * S, 55 * S), ch, font=font(sz), fill=YELLOW, anchor="mm",
                stroke_width=3 * S, stroke_fill=INK)
        t = t.rotate(ang, expand=True, resample=Image.BICUBIC)
        img.paste(t, ((x - 55) * S, (y - 55) * S), t)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- THE CAT (huge, centre-left, sitting on the keyboard) ----
    # tail curling round the right side, tip flicking
    line(d, [(560, 800), (690, 850), (760, 790), (748, 700)], ORANGE, 64)
    line(d, [(560, 800), (690, 850), (760, 790), (748, 700)], ORANGE_D, 64)
    line(d, [(560, 800), (690, 850), (760, 790), (748, 700)], ORANGE, 44)
    for (x, y) in [(716, 826), (752, 762)]:
        line(d, [(x - 26, y), (x + 26, y - 18)], ORANGE_D, 16)
    ell(d, (700, 642, 798, 740), fill=CREAM, outline=INK, width=7 * S)  # tail tip

    # body: big sitting pear
    ell(d, (196, 430, 612, 920), fill=ORANGE, outline=INK, width=9 * S)
    ell(d, (292, 600, 516, 900), fill=CREAM)                            # belly
    # haunches / back feet splayed on keys
    ell(d, (150, 800, 330, 930), fill=ORANGE, outline=INK, width=8 * S)
    ell(d, (478, 800, 658, 930), fill=ORANGE, outline=INK, width=8 * S)
    for fx in (196, 240, 284):
        line(d, [(fx, 884), (fx, 916)], INK, 7)
    for fx in (524, 568, 612):
        line(d, [(fx, 884), (fx, 916)], INK, 7)
    # body stripes
    for (x, y, a) in [(240, 540, -30), (232, 620, -20), (566, 540, 30), (574, 620, 20)]:
        line(d, [(x, y), (x + a, y + 44)], ORANGE_D, 18)

    # raised denying paw (right, palm out toward viewer)
    line(d, [(540, 600), (668, 500)], ORANGE, 92)
    line(d, [(540, 600), (668, 500)], INK, 104)
    line(d, [(540, 600), (668, 500)], ORANGE, 84)
    ell(d, (596, 392, 744, 540), fill=ORANGE, outline=INK, width=9 * S)
    ell(d, (632, 452, 708, 528), fill=PINK)                             # main pad
    for (x, y) in [(618, 420), (664, 402), (710, 420)]:
        ell(d, (x - 24, y - 24, x + 24, y + 24), fill=PINK, outline=INK, width=5 * S)

    # planted paw (left) pressing glowing A-S-D-F keys, clear of the back foot
    line(d, [(262, 600), (182, 756)], INK, 104)
    line(d, [(262, 600), (182, 756)], ORANGE, 84)
    ell(d, (96, 726, 274, 846), fill=ORANGE, outline=INK, width=9 * S)
    for fx in (136, 182, 228):
        line(d, [(fx, 788), (fx, 830)], INK, 8)
    # impact starbursts where paw hits keys
    for (cx, cy) in [(128, 762), (300, 748)]:
        for ang in range(0, 360, 45):
            import math
            x2 = cx + 44 * math.cos(math.radians(ang))
            y2 = cy + 44 * math.sin(math.radians(ang))
            line(d, [(cx, cy), (x2, y2)], YELLOW, 10)

    # head
    ell(d, (178, 150, 630, 560), fill=ORANGE, outline=INK, width=10 * S)
    # ears
    poly(d, [(226, 248), (196, 84), (360, 168)], fill=ORANGE, outline=INK, width=9 * S)
    poly(d, [(582, 248), (612, 84), (448, 168)], fill=ORANGE, outline=INK, width=9 * S)
    poly(d, [(240, 216), (226, 130), (322, 180)], fill=PINK)
    poly(d, [(568, 216), (582, 130), (486, 180)], fill=PINK)
    # forehead stripes
    for x in (348, 404, 460):
        line(d, [(x, 176), (x, 232)], ORANGE_D, 20)
    # muzzle
    ell(d, (292, 396, 516, 544), fill=CREAM)
    # HUGE innocent eyes, pupils slid sideways (caught!)
    for cx in (322, 486):
        ell(d, (cx - 74, 252, cx + 74, 420), fill=WHITE, outline=INK, width=8 * S)
    for cx in (322, 486):
        ell(d, (cx + 6, 296, cx + 70, 388), fill=INK)                  # pupils right
        ell(d, (cx + 40, 308, cx + 64, 340), fill=WHITE)               # sparkle
        ell(d, (cx + 18, 352, cx + 36, 372), fill=WHITE)
    # raised worried brows
    line(d, [(258, 248), (372, 222)], INK, 16)
    line(d, [(550, 248), (436, 222)], INK, 16)
    # nose + tiny "o" mouth of denial
    poly(d, [(376, 428), (432, 428), (404, 460)], fill=PINK, outline=INK, width=5 * S)
    ell(d, (382, 470, 426, 522), fill=(120, 40, 40), outline=INK, width=6 * S)
    ell(d, (394, 494, 414, 518), fill=PINK)
    # whiskers, splayed
    for (x1, y1, x2, y2) in [(300, 440, 140, 410), (300, 472, 138, 486),
                             (508, 440, 612, 418), (508, 472, 614, 482)]:
        line(d, [(x1, y1), (x2, y2)], WHITE, 7)
    # sweat drop of guilt (left of the head, clear of the screen text)
    poly(d, [(152, 250), (120, 318), (184, 318)], fill=(120, 210, 255), outline=INK, width=5 * S)
    ell(d, (118, 288, 186, 356), fill=(120, 210, 255), outline=INK, width=5 * S)
    ell(d, (134, 308, 156, 336), fill=WHITE)

    # tilted halo of innocence
    halo = Image.new("RGBA", (340 * S, 130 * S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([14 * S, 30 * S, 326 * S, 100 * S], outline=YELLOW, width=20 * S)
    halo = halo.rotate(-14, expand=True, resample=Image.BICUBIC)
    img.paste(halo, (286 * S, 2 * S), halo)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- speech bubble: the denial ----
    rr(d, (24, 28, 430, 168), 44, fill=WHITE, outline=INK, width=8 * S)
    poly(d, [(300, 160), (392, 160), (330, 238)], fill=WHITE)
    line(d, [(300, 162), (330, 238)], INK, 8)
    line(d, [(392, 162), (330, 238)], INK, 8)
    text(d, (227, 78), "IT WASN'T", 56, INK)
    text(d, (227, 134), "ME!", 56, RED)

    img = img.resize((1024, 1024), Image.LANCZOS)
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()

"""Ep. 002 thumbnails, drawn in code with the episode's own characters (kit02).
Writes thumbnails/ep002/ep002_thumb_{A,B,C}.png (1280x720) + previews (desktop + phone size)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (INK, WHITE, AMBER, CORAL, MINT, SKYB, ROSE, CREAM, hexc, mix, line, circle, fillstroke, rgba,
                   grad, glowc, heart, bubble, card, label, phone)
import scenes_ep002 as S

OUT = os.path.join(os.path.dirname(__file__), "ep002")
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
T = 1.7


def canvas():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1280, 720)
    c = cairo.Context(s)
    c.scale(1280 / W, 1280 / W)
    return s, c


def stroke_text(c, s, x, y, size, col, align="center", ink=14, face="Bebas Neue"):
    for k in range(16):
        a = k * math.pi / 8
        text(c, s, x + ink * math.cos(a), y + ink * math.sin(a), INK, align=align, face=face, size=size, bold=False)
    text(c, s, x, y, col, align=align, face=face, size=size, bold=False)


def big_char(c, ch, x, y, s, **kw):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ch.draw(c, T, 0, 0, **kw)
    c.restore()


def save(s, name):
    p = os.path.join(OUT, name)
    s.write_to_png(p)
    print("wrote", p)
    return p


paths = []

def main():
    # A: both too scared. Dan and Maya, big, a measured 3 m gap, each thinking "you first..."
    s, c = canvas()
    grad(c, hexc("FFD9A0"), hexc("F2A07A"))
    glowc(c, 960, 560, 700, hexc("FFE9B8"), 0.5)
    c.rectangle(0, 930, W, 200); rgba(c, hexc("B5713F")); c.fill()
    line(c, [(0, 930), (W, 930)], 10, INK)
    big_char(c, S.DAN, 380, 1290, 1.45, facing=1, action="phone", look=(1, -0.2), mouth="grit", fear=0.6, prop="phone", blush=0.8)
    big_char(c, S.MAYA, 1540, 1290, 1.45, facing=-1, action="phone", look=(1, -0.2), mouth="grit", fear=0.6, prop="phone", blush=0.8)
    y = 640
    line(c, [(700, y), (1220, y)], 12, WHITE)
    for x in (700, 1220):
        line(c, [(x, y - 40), (x, y + 40)], 12, WHITE)
    card(c, 960, y, 250, 120, INK, 24)
    text(c, "3 m", 960, y + 42, AMBER, align="center", face="Bebas Neue", size=120, bold=False)
    stroke_text(c, "BOTH TOO SCARED", 960, 200, 190, WHITE)
    paths.append(save(s, "ep002_thumb_A.png"))

    # B: still want love. A huge glowing heart, both reaching for it from opposite sides, a phone wall between
    s, c = canvas()
    grad(c, hexc("2E2A5C"), hexc("14122A"))
    glowc(c, 960, 560, 760, CORAL, 0.55)
    heart(c, 960, 640, 6.0, CORAL, 1.0, 10)
    big_char(c, S.DAN, 300, 1310, 1.4, facing=1, action="reach", look=(1, -0.4), mouth="oh", brow="up")
    big_char(c, S.MAYA, 1620, 1310, 1.4, facing=-1, action="reach", look=(1, -0.4), mouth="oh", brow="up")
    stroke_text(c, "86% STILL WANT IT", 960, 190, 180, AMBER)
    paths.append(save(s, "ep002_thumb_B.png"))

    # C: the court in his head. A jury of judges raise "NO" signs ABOVE their heads; Dan, small, in front
    s, c = canvas()
    grad(c, hexc("1A1730"), hexc("2E2A5C"))
    glowc(c, 960, 700, 520, AMBER, 0.35)
    for k, x in enumerate((170, 420, 670, 1250, 1500, 1750)):
        f = 1 if x < 960 else -1
        big_char(c, S.JUDGE, x, 880, 0.78, facing=f, action="arms_up", look=(f, 0.3), mouth="flat", brow="down")
        rot = 0.08 * math.sin(k * 2.3)
        card(c, x, 300, 190, 110, CORAL, 16, 1, 7, rot)
        text(c, "NO", x, 340, WHITE, align="center", face="Bebas Neue", size=106, bold=False)
    c.rectangle(0, 880, W, 300); rgba(c, hexc("5A3A2A")); c.fill()
    line(c, [(0, 880), (W, 880)], 10, INK)
    big_char(c, S.DAN, 960, 1220, 1.25, facing=1, action="cower", look=(0, -1), mouth="grit", fear=1.0, blush=1.0)
    stroke_text(c, "HE NEVER ASKED", 960, 170, 170, WHITE)
    paths.append(save(s, "ep002_thumb_C.png"))

    # previews: desktop size + phone-feed size
    prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 640 + 40, 360 + 230)
    pc = cairo.Context(prev)
    pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
    for i, p in enumerate(paths):
        im = cairo.ImageSurface.create_from_png(p)
        pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
        pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview.png"))


if __name__ == "__main__":
    main()

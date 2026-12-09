"""Ep. 002 thumbnails, round 2: D = mugshot ("$205 FOR A HELLO?"), E = citation ticket ("$205", OFFENSE: SAID HI)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, AMBER, CORAL, hexc, mix, line, circle, fillstroke, rgba, grad, glowc, card
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H

paths = []

# D: the mugshot. Height chart behind, Dan holds the inmate board that only says "HI"
s, c = canvas()
grad(c, hexc("C9CFD8"), hexc("9AA4B4"))
for k in range(9):
    y = 1010 - k * 115
    line(c, [(0, y), (W, y)], 5 if k % 2 == 0 else 3, INK, 0.55)
    if k % 2 == 0:
        text(c, f"{4 + k // 2}'", 40, y - 14, INK, a=0.6, face="Bebas Neue", size=60, bold=False)
glowc(c, 560, 420, 520, WHITE, 0.35)
big_char(c, S.DAN, 560, 1330, 1.6, facing=1, action="slump", look=(0.6, 0), mouth="grit", fear=0.9, blush=1.0, brow="up")
# the board, held at chest height (hands drawn on top so it is clearly gripped)
bx, by = 600, 890
rrect(c, bx - 230, by - 120, 460, 240, 16)
fillstroke(c, INK, 10)
text(c, "HI", bx, by + 70, WHITE, align="center", face="Bebas Neue", size=200, bold=False)
for hx in (bx - 200, bx + 200):
    circle(c, hx, by - 112, 24)
    fillstroke(c, S.DAN.skin, 8)
# flash
glowc(c, 1840, 60, 260, WHITE, 0.8)
stroke_text(c, "$205", 1420, 470, 330, AMBER, ink=18)
stroke_text(c, "FOR A HELLO?", 1420, 660, 150, WHITE)
paths.append(save(s, "ep002_thumb_D_mugshot.png"))

# E: the citation. A huge ticket, Dan shocked beside it
s, c = canvas()
grad(c, hexc("2E2A5C"), hexc("14122A"))
glowc(c, 1220, 540, 700, AMBER, 0.35)
big_char(c, S.DAN, 380, 1330, 1.6, facing=1, action="head_hands", look=(1, -0.2), mouth="open", fear=1.0, blush=0.8, brow="up")
c.save()
c.translate(1260, 560)
c.rotate(0.05)
rrect(c, -480, -470, 960, 940, 22)
fillstroke(c, hexc("FFF6D6"), 12)
rrect(c, -480, -470, 960, 150, 22)
fillstroke(c, CORAL, 12)
text(c, "CITATION", 0, -355, WHITE, align="center", face="Bebas Neue", size=120, bold=False)
for yy, a_, b_ in ((-200, "NAME", "DAN, 24"), (-60, "OFFENSE", "SAID HI")):
    text(c, a_, -420, yy, mix(INK, WHITE, 0.4), face="Bebas Neue", size=56, bold=False)
    text(c, b_, -180, yy, INK, face="Bebas Neue", size=110, bold=False)
    line(c, [(-420, yy + 26), (420, yy + 26)], 4, INK, 0.4)
text(c, "FINE", -420, 120, mix(INK, WHITE, 0.4), face="Bebas Neue", size=56, bold=False)
text(c, "$205", 0, 380, CORAL, align="center", face="Bebas Neue", size=330, bold=False)
c.restore()
paths.append(save(s, "ep002_thumb_E_citation.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_DE.png"))

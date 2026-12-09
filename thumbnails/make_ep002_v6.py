"""Ep. 002 thumbnails, round 6: only "$205".
L = the date: a receipt unrolling off the table to the floor, "$205" huge.
M = the empty chair across from Dan wears a $205 price tag."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, AMBER, CORAL, GOLD, CREAM, WOOD, WOOD2, hexc, mix, line, circle, fillstroke, rgba, grad, glowc
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H

paths = []

# L: the receipt runs off the table
s, c = canvas()
grad(c, hexc("5A2E4A"), hexc("2A1838"))
for k in range(5):
    glowc(c, 200 + k * 400, 90, 200, AMBER, 0.35)
c.rectangle(0, 930, W, 200); rgba(c, hexc("3A2238")); c.fill()
line(c, [(0, 930), (W, 930)], 8, INK)
for x_, f_ in ((380, 1), (1540, -1)):
    c.save(); c.translate(x_, 1220); c.scale(1.35, 1.35); c.translate(-x_, -1220); S.chair(c, x_, 1220, f_); c.restore()
big_char(c, S.DAN, 420, 1220, 1.35, facing=1, action="head_hands", look=(1, 0.5), mouth="open", fear=1.0, seat=True)
big_char(c, S.MAYA, 1500, 1220, 1.35, facing=-1, action="cower", look=(1, 0.5), mouth="grit", fear=0.8, seat=True)
# table
rrect(c, 640, 690, 640, 34, 10); fillstroke(c, WHITE, 8)
c.new_path(); c.move_to(640, 722); c.line_to(1280, 722); c.line_to(1230, 930); c.line_to(690, 930); c.close_path(); fillstroke(c, CREAM, 8)
# receipt: off the table edge, down to the floor, then a long tail along the floor (torn end)
c.new_path()
c.move_to(890, 690); c.line_to(1050, 690); c.line_to(1050, 980)
c.curve_to(1050, 1030, 1080, 1040, 1130, 1040); c.line_to(1700, 1040)
for k in range(8):
    c.line_to(1700 - k * 3 + (12 if k % 2 else 0), 1040 + (k + 1) * 9)
c.line_to(1130, 1112); c.curve_to(1000, 1112, 890, 1060, 890, 980); c.close_path()
fillstroke(c, hexc("FFFDF5"), 7)
for k in range(6):
    line(c, [(915, 730 + k * 42), (1025, 730 + k * 42)], 5, INK, 0.35)
for k in range(9):
    line(c, [(1160 + k * 58, 1058), (1160 + k * 58, 1095)], 5, INK, 0.3)
stroke_text(c, "$205", 960, 470, 400, AMBER, ink=20)
paths.append(save(s, "ep002_thumb_L_receipt.png"))

# M: the chair he never asked anyone to sit in has a price tag
s, c = canvas()
grad(c, hexc("FFD9A0"), hexc("F2A07A"))
c.rectangle(0, 930, W, 200); rgba(c, hexc("B5713F")); c.fill()
line(c, [(0, 930), (W, 930)], 10, INK)
c.save(); c.translate(400, 1240); c.scale(1.4, 1.4); c.translate(-400, -1240); S.chair(c, 400, 1240, 1); c.restore()
big_char(c, S.DAN, 430, 1240, 1.4, facing=1, action="think", look=(1, 0.3), mouth="grit", fear=0.7, blush=0.8, seat=True)
rrect(c, 660, 700, 460, 30, 10); fillstroke(c, WHITE, 8)
line(c, [(890, 730), (890, 930)], 16, INK)
rrect(c, 820, 910, 140, 22, 8); fillstroke(c, INK, 4)
# the empty chair
cx = 1360
rrect(c, cx + 40, 440, 34, 470, 10); fillstroke(c, WOOD, 7)
rrect(c, cx - 120, 690, 200, 34, 8); fillstroke(c, WOOD, 7)
for lx in (cx - 105, cx + 50):
    rrect(c, lx, 724, 24, 206, 6); fillstroke(c, WOOD2, 6)
# price tag on a string from the chair back
line(c, [(cx + 57, 470), (cx + 150, 560)], 6, INK)
c.save(); c.translate(cx + 250, 660); c.rotate(0.42); c.scale(1.3, 1.3)
c.new_path(); c.move_to(-170, -75); c.line_to(130, -75); c.line_to(180, 0); c.line_to(130, 75); c.line_to(-170, 75); c.close_path()
fillstroke(c, AMBER, 9)
text(c, "$205", -25, 52, INK, align="center", face="Bebas Neue", size=150, bold=False)
c.restore()
paths.append(save(s, "ep002_thumb_M_chair.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_LM.png"))

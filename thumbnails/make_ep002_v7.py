"""Ep. 002 thumbnails, round 7: text "$205 FOR A HELLO?".
N = Dan waves "hi"; a price tag hangs from his waving hand; Maya at her table with headphones.
O = the date scene (L) with the full line."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, AMBER, CORAL, CREAM, hexc, mix, line, circle, fillstroke, rgba, grad, glowc
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H

paths = []


def headline(c, y=250):
    stroke_text(c, "$205", 1330, y, 300, AMBER, ink=18)
    stroke_text(c, "FOR A HELLO?", 1330, y + 170, 140, WHITE)


# N: the wave, with the price tag hanging off his hand
s, c = canvas()
grad(c, hexc("FFE1B5"), hexc("F2A97A"))
c.rectangle(0, 960, W, 140); rgba(c, hexc("B5713F")); c.fill()
line(c, [(0, 960), (W, 960)], 10, INK)
# Maya far right, small, reading with headphones
c.save(); c.translate(1600, 960); c.scale(0.9, 0.9); c.translate(-1600, -960); S.chair(c, 1600, 960, -1); c.restore()
big_char(c, S.MAYA, 1580, 960, 0.9, facing=-1, action="read", look=(1, 1), mouth="flat", prop="book", seat=True, hp=True)
# Dan big, waving
big_char(c, S.DAN, 420, 1400, 1.75, facing=1, action="wave", look=(1, 0), mouth="grit", fear=0.8, blush=1.0, brow="up")
# tag on a string from his raised hand
hx, hy = 470, 300
line(c, [(hx, hy), (hx + 170, hy + 170)], 6, INK)
c.save(); c.translate(hx + 300, hy + 230); c.rotate(0.5); c.scale(1.0, 1.0)
c.new_path(); c.move_to(-150, -65); c.line_to(110, -65); c.line_to(160, 0); c.line_to(110, 65); c.line_to(-150, 65); c.close_path()
fillstroke(c, AMBER, 9)
text(c, "$205", -20, 45, INK, align="center", face="Bebas Neue", size=125, bold=False)
c.restore()
headline(c, 260)
paths.append(save(s, "ep002_thumb_N_wave.png"))

# O: the date and the receipt, with the full line
s, c = canvas()
grad(c, hexc("5A2E4A"), hexc("2A1838"))
for k in range(5):
    glowc(c, 200 + k * 400, 90, 200, AMBER, 0.35)
c.rectangle(0, 930, W, 200); rgba(c, hexc("3A2238")); c.fill()
line(c, [(0, 930), (W, 930)], 8, INK)
for x_, f_ in ((260, 1), (1000, -1)):
    c.save(); c.translate(x_, 1220); c.scale(1.2, 1.2); c.translate(-x_, -1220); S.chair(c, x_, 1220, f_); c.restore()
big_char(c, S.DAN, 300, 1220, 1.2, facing=1, action="head_hands", look=(1, 0.5), mouth="open", fear=1.0, seat=True)
big_char(c, S.MAYA, 960, 1220, 1.2, facing=-1, action="cower", look=(1, 0.5), mouth="grit", fear=0.8, seat=True)
rrect(c, 440, 720, 400, 30, 10); fillstroke(c, WHITE, 8)
c.new_path(); c.move_to(440, 748); c.line_to(840, 748); c.line_to(805, 930); c.line_to(475, 930); c.close_path(); fillstroke(c, CREAM, 8)
c.new_path()
c.move_to(580, 720); c.line_to(700, 720); c.line_to(700, 990)
c.curve_to(700, 1030, 730, 1040, 770, 1040); c.line_to(1880, 1040); c.line_to(1880, 1110); c.line_to(770, 1110)
c.curve_to(650, 1110, 580, 1060, 580, 990); c.close_path()
fillstroke(c, hexc("FFFDF5"), 7)
for k in range(5):
    line(c, [(600, 760 + k * 40), (680, 760 + k * 40)], 5, INK, 0.35)
headline(c, 300)
paths.append(save(s, "ep002_thumb_O_date.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_NO.png"))

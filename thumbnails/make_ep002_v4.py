"""Ep. 002 thumbnails, round 4: "GUILTY OF TRYING" + "$205 FOR A HELLO?" together.
H = the receipt for one hello ($205), stamped GUILTY OF TRYING, Dan holding it.
I = the verdict: GUILTY OF TRYING, the fine: $205 FOR A HELLO."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, AMBER, CORAL, hexc, mix, line, circle, fillstroke, rgba, grad, glowc
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H

paths = []


def stamp(c, lines_, x, y, size, rot, col=CORAL):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    w = max(len(s) for s in lines_) * size * 0.47 + 90
    h = size * 1.05 * len(lines_) + 40
    rrect(c, -w / 2, -h / 2, w, h, 20)
    c.set_line_width(18)
    rgba(c, col, 0.95)
    c.stroke()
    for i, s in enumerate(lines_):
        text(c, s, 0, -h / 2 + 20 + size * 0.9 + i * size * 1.02, col, a=0.95, align="center", face="Bebas Neue", size=size, bold=False)
    c.restore()


# H: the receipt for one hello, stamped
s, c = canvas()
grad(c, hexc("2E2A5C"), hexc("14122A"))
glowc(c, 1180, 520, 760, AMBER, 0.4)
big_char(c, S.DAN, 470, 1330, 1.55, facing=1, action="reach", look=(1, -0.2), mouth="open", fear=1.0, blush=1.0, brow="up")
c.save(); c.translate(1180, 560); c.rotate(0.04)
# zig-zag receipt
w, h = 760, 980
c.new_path()
c.move_to(-w / 2, -h / 2)
for k in range(13):
    c.line_to(-w / 2 + (k + 0.5) * w / 13, -h / 2 + (18 if k % 2 == 0 else 0))
c.line_to(w / 2, -h / 2)
c.line_to(w / 2, h / 2)
for k in range(13):
    c.line_to(w / 2 - (k + 0.5) * w / 13, h / 2 - (18 if k % 2 == 0 else 0))
c.line_to(-w / 2, h / 2)
c.close_path()
fillstroke(c, hexc("FFFDF5"), 10)
text(c, "RECEIPT", 0, -330, INK, align="center", face="Bebas Neue", size=110, bold=False)
line(c, [(-300, -290), (300, -290)], 5, INK, 0.5)
text(c, "1x HELLO", -300, -170, INK, face="Bebas Neue", size=120, bold=False)
text(c, "$205", 300, -170, INK, align="right", face="Bebas Neue", size=120, bold=False)
for k in range(3):
    line(c, [(-300, -100 + k * 50), (300, -100 + k * 50)], 4, INK, 0.15)
c.restore()
# his hand holds the receipt's corner
stamp(c, ["GUILTY", "OF TRYING"], 1190, 790, 150, -0.13)
paths.append(save(s, "ep002_thumb_H_receipt.png"))

# I: the verdict with the fine
s, c = canvas()
grad(c, hexc("1A1730"), hexc("3A2E5C"))
for k in range(9):
    rrect(c, -40 + k * 230, 120, 200, 620, 8); rgba(c, hexc("2B2550")); c.fill()
c.rectangle(0, 740, W, 340); rgba(c, hexc("6B4423")); c.fill()
line(c, [(0, 740), (W, 740)], 10, INK)
big_char(c, S.JUDGE, 1600, 1180, 1.4, facing=-1, action="point", look=(1, 0), mouth="open", brow="down", prop="gavel")
big_char(c, S.DAN, 300, 1330, 1.45, facing=1, action="cower", look=(1, -0.3), mouth="grit", fear=1.0, blush=1.0)
stroke_text(c, "GUILTY", 930, 250, 250, CORAL, ink=18)
stroke_text(c, "OF TRYING", 930, 420, 160, WHITE)
c.save(); c.translate(930, 790); c.rotate(-0.06)
rrect(c, -330, -130, 660, 260, 14); fillstroke(c, hexc("A7D9A0"), 10)
rrect(c, -298, -100, 596, 200, 10); c.set_line_width(5); rgba(c, hexc("3E7A45")); c.stroke()
text(c, "$205", 0, 30, hexc("1F4D27"), align="center", face="Bebas Neue", size=170, bold=False)
text(c, "FOR A HELLO", 0, 88, hexc("1F4D27"), align="center", face="Bebas Neue", size=56, bold=False)
c.restore()
paths.append(save(s, "ep002_thumb_I_verdict.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_HI.png"))

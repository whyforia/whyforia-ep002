"""Ep. 002 thumbnails, round 3: the price AND the verdict in one picture.
F = Dan's speech bubble "HI" with a $205 price tag, stamped GUILTY.
G = the judge's verdict: "GUILTY OF SAYING HI" with the $205 bill as the sentence."""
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


def stamp(c, s, x, y, size, rot, col=CORAL):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    w = len(s) * size * 0.5 + 80
    rrect(c, -w / 2, -size * 0.62, w, size * 1.08, 18)
    c.set_line_width(16)
    rgba(c, col)
    c.stroke()
    text(c, s, 0, size * 0.33, col, align="center", face="Bebas Neue", size=size, bold=False)
    c.restore()


# F: the "HI" is the evidence: priced and convicted
s, c = canvas()
grad(c, hexc("2E2A5C"), hexc("14122A"))
glowc(c, 1150, 430, 760, AMBER, 0.45)
big_char(c, S.DAN, 330, 1330, 1.55, facing=1, action="cower", look=(1, -0.5), mouth="grit", fear=1.0, blush=1.0, brow="up")
# the speech bubble coming from Dan
bx, by, bw, bh = 1120, 430, 760, 460
rrect(c, bx - bw / 2, by - bh / 2, bw, bh, 70)
fillstroke(c, WHITE, 14)
c.new_path(); c.move_to(bx - bw / 2 + 40, by + 120); c.line_to(470, 520); c.line_to(bx - bw / 2 + 40, by + 210); c.close_path()
fillstroke(c, WHITE, 14)
rrect(c, bx - bw / 2 + 4, by + 110, 60, 110, 0); rgba(c, WHITE); c.fill()
text(c, "HI", bx - 40, by + 120, INK, align="center", face="Bebas Neue", size=330, bold=False)
# price tag on a string from the bubble's corner
line(c, [(bx + bw / 2 - 90, by - bh / 2 + 60), (1660, 700)], 7, WHITE)
c.save(); c.translate(1640, 820); c.rotate(-0.18); c.scale(1.45, 1.45)
c.new_path(); c.move_to(-150, -70); c.line_to(120, -70); c.line_to(170, 0); c.line_to(120, 70); c.line_to(-150, 70); c.close_path()
fillstroke(c, AMBER, 10)
circle(c, 120, 0, 14); fillstroke(c, hexc("14122A"), 6)
text(c, "$205", -20, 48, INK, align="center", face="Bebas Neue", size=140, bold=False)
c.restore()
stamp(c, "GUILTY", 1100, 720, 200, -0.12)
paths.append(save(s, "ep002_thumb_F_bubble.png"))

# G: the verdict, read out by the judge
s, c = canvas()
grad(c, hexc("1A1730"), hexc("3A2E5C"))
for k in range(9):
    rrect(c, -40 + k * 230, 120, 200, 620, 8); rgba(c, hexc("2B2550")); c.fill()
c.rectangle(0, 740, W, 340); rgba(c, hexc("6B4423")); c.fill()
line(c, [(0, 740), (W, 740)], 10, INK)
big_char(c, S.JUDGE, 1560, 1180, 1.45, facing=-1, action="point", look=(1, 0), mouth="open", brow="down", prop="gavel")
big_char(c, S.DAN, 330, 1330, 1.45, facing=1, action="cower", look=(1, -0.3), mouth="grit", fear=1.0, blush=1.0)
stroke_text(c, "GUILTY", 900, 260, 260, CORAL, ink=18)
stroke_text(c, "OF SAYING HI", 900, 420, 140, WHITE)
# the sentence: a $205 bill sliding in
c.save(); c.translate(930, 760); c.rotate(-0.06)
rrect(c, -260, -110, 520, 220, 14); fillstroke(c, hexc("A7D9A0"), 10)
rrect(c, -228, -80, 456, 160, 10); c.set_line_width(5); rgba(c, hexc("3E7A45")); c.stroke()
text(c, "$205", 0, 62, hexc("1F4D27"), align="center", face="Bebas Neue", size=190, bold=False)
c.restore()
paths.append(save(s, "ep002_thumb_G_verdict.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_FG.png"))

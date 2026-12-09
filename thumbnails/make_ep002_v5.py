"""Ep. 002 thumbnails, round 5: only "GUILTY OF TRYING".
J = the verdict in the courtroom (judge + Dan).  K = Dan with flowers under a spotlight, stamped."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import INK, WHITE, AMBER, CORAL, ROSE, GOLD, CREAM, hexc, mix, line, circle, fillstroke, rgba, grad, glowc
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H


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


paths = []

# J: the verdict
s, c = canvas()
grad(c, hexc("1A1730"), hexc("3A2E5C"))
for k in range(9):
    rrect(c, -40 + k * 230, 120, 200, 620, 8); rgba(c, hexc("2B2550")); c.fill()
c.rectangle(0, 740, W, 340); rgba(c, hexc("6B4423")); c.fill()
line(c, [(0, 740), (W, 740)], 10, INK)
glowc(c, 420, 600, 420, CREAM, 0.25)
big_char(c, S.JUDGE, 1720, 1200, 1.5, facing=-1, action="point", look=(1, 0), mouth="open", brow="down", prop="gavel")
big_char(c, S.DAN, 380, 1360, 1.6, facing=1, action="cower", look=(1, -0.3), mouth="grit", fear=1.0, blush=1.0)
stroke_text(c, "GUILTY", 900, 330, 330, CORAL, ink=20)
stroke_text(c, "OF TRYING", 900, 560, 210, WHITE, ink=16)
paths.append(save(s, "ep002_thumb_J_verdict.png"))

# K: he brought flowers. Spotlight, stamp across the scene
s, c = canvas()
grad(c, hexc("2E2A5C"), hexc("14122A"))
c.save()
c.new_path(); c.move_to(560, -40); c.line_to(820, -40); c.line_to(1060, 1080); c.line_to(320, 1080); c.close_path()
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 1, 0.96, 0.85, 0.35); g.add_color_stop_rgba(1, 1, 0.96, 0.85, 0.08)
c.set_source(g); c.fill()
c.restore()
big_char(c, S.DAN, 620, 1300, 1.55, facing=1, action="hold", look=(1, -0.2), mouth="sad", fear=0.7, blush=1.0, brow="sad")
for k, col in enumerate((CORAL, GOLD, ROSE)):
    fx, fy = 880 + k * 62, 560 - (30 if k == 1 else 0)
    line(c, [(950, 780), (fx, fy)], 10, hexc("5FA777"))
    circle(c, fx, fy, 46); fillstroke(c, col, 7)
    circle(c, fx, fy, 15); fillstroke(c, GOLD if col != GOLD else CREAM, 4)
stamp(c, ["GUILTY", "OF TRYING"], 1440, 560, 170, -0.12)
paths.append(save(s, "ep002_thumb_K_flowers.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_JK.png"))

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
# top left, small: only the judge's head shows above the bench; the gavel hits the bench top
big_char(c, S.JUDGE, 170, 780, 0.75, facing=1, action="idle", look=(1, 0.3), mouth="open", brow="down")
rrect(c, 20, 425, 380, 420, 10); fillstroke(c, hexc("6B4423"), 7)
rrect(c, 0, 400, 420, 38, 8); fillstroke(c, hexc("8A5632"), 7)
gx, gy = 360, 400                                   # where the gavel lands
line(c, [(215, 404), (345, 300)], 26, INK)          # sleeve over the bench edge
line(c, [(215, 404), (345, 300)], 16, hexc("1E1B2E"))
line(c, [(gx, gy - 40), (352, 300)], 11, hexc("8A5632"))   # handle
circle(c, 349, 300, 16); fillstroke(c, S.JUDGE.skin, 6)    # hand
rrect(c, gx - 48, gy - 48, 96, 46, 9); fillstroke(c, hexc("B77B4B"), 6)  # head, flat on the bench
for an in (math.pi * 0.98, math.pi * 1.22, math.pi * 1.78, math.pi * 0.02):
    line(c, [(gx + 70 * math.cos(an), gy - 22 + 55 * math.sin(an)), (gx + 105 * math.cos(an), gy - 22 + 85 * math.sin(an))], 7, AMBER)
# a woman to his right, looking him up and down like he's embarrassing himself
W_ = S.Char("woman", seed=231, skin=hexc("C68B5E"), body=hexc("C9B6FF"), hair=hexc("A0522D"), hair_style="pony")
big_char(c, W_, 1500, 1300, 1.5, facing=-1, action="idle", look=(1, 0.35), mouth="smirk", blush=0.6)
# her face: heavy-lidded, one eyebrow up, a one-sided smirk (the "really?" look)
SK = hexc("C68B5E")
for ex, ey in ((1443, 451), (1508, 451)):
    c.save(); c.new_path(); c.rectangle(ex - 26, ey - 40, 52, 40); c.clip()
    c.new_path(); c.arc(ex, ey + 2, 24, 0, 2 * math.pi); rgba(c, SK); c.fill()
    c.restore()
    line(c, [(ex - 20, ey + 1), (ex + 20, ey - 1)], 6, INK)
line(c, [(1426, 412), (1446, 400), (1466, 408)], 7, INK)      # raised brow
line(c, [(1494, 416), (1524, 418)], 7, INK)                   # flat brow
c.new_path(); c.arc(1470, 492, 26, 0, 2 * math.pi); rgba(c, SK); c.fill()
c.new_path(); c.move_to(1452, 494); c.curve_to(1466, 500, 1482, 496, 1496, 480)
c.set_line_width(7); rgba(c, INK); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
stamp(c, ["GUILTY", "OF TRYING"], 1110, 200, 130, -0.1)
paths.append(save(s, "ep002_thumb_K_flowers.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_JK.png"))

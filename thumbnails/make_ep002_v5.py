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
# the bouquet, held low on the stems, tilted toward her
HX, HY = 915, 642                       # his hand
tilt = 0.45                             # lean toward the woman (radians from vertical)
base = (HX - 40 * math.sin(tilt), HY + 70)
heads = []
for k, (col, spread, ln) in enumerate(((CORAL, -0.22, 210), (GOLD, 0.0, 240), (ROSE, 0.22, 205))):
    a_ = tilt + spread
    tip = (HX + ln * math.sin(a_), HY - ln * math.cos(a_))
    line(c, [base, (HX, HY), tip], 12, INK)
    line(c, [base, (HX, HY), tip], 7, hexc("5FA777"))
    heads.append((tip, col))
for (fx, fy), col in heads:
    circle(c, fx, fy, 44); fillstroke(c, col, 7)
    circle(c, fx, fy, 14); fillstroke(c, GOLD if col != GOLD else CREAM, 4)
# leaves
for sgn in (-1, 1):
    c.save(); c.translate(HX + 50 * math.sin(tilt), HY - 70); c.rotate(tilt + sgn * 0.9)
    c.new_path(); c.save(); c.scale(1, 0.4); c.arc(0, -40, 34, 0, 2 * math.pi); c.restore()
    fillstroke(c, hexc("5FA777"), 5); c.restore()
circle(c, HX, HY, 20); fillstroke(c, S.DAN.skin, 7)          # fist around the stems
# top left: the judge behind his bench (chest up), mid-strike: gavel head on the sound block
c.save(); c.translate(0, -160)          # the whole judge group sits high, in the top-left corner
glowc(c, 200, 320, 300, AMBER, 0.25)
big_char(c, S.JUDGE, 190, 825, 0.85, facing=1, action="idle", look=(1, 0.4), mouth="open", brow="down")
ROBE = S.JUDGE.L["body"]
sh, el, hd = (205, 412), (285, 445), (345, 392)          # shoulder, elbow, hand
line(c, [sh, el, hd], 30, INK); line(c, [sh, el, hd], 20, ROBE)
rrect(c, 0, 470, 450, 420, 10); fillstroke(c, hexc("6B4423"), 7)          # bench front
rrect(c, -20, 452, 490, 36, 8); fillstroke(c, hexc("8A5632"), 7)          # bench top
# sound block on the bench
c.new_path(); c.save(); c.translate(418, 452); c.scale(1, 0.32); c.arc(0, 0, 52, 0, 2 * math.pi); c.restore()
fillstroke(c, hexc("B77B4B"), 6)
rrect(c, 366, 430, 104, 22, 4); fillstroke(c, hexc("A06A3F"), 6)
# gavel: handle from the hand down to the head, head square on the block
ang = math.atan2(425 - 392, 418 - 345)
line(c, [hd, (418 - 8, 418)], 12, INK); line(c, [hd, (418 - 8, 418)], 6, hexc("8A5632"))
c.save(); c.translate(418, 410); c.rotate(ang)
rrect(c, -22, -48, 44, 96, 9); fillstroke(c, hexc("B77B4B"), 6)
c.restore()
circle(c, hd[0], hd[1], 17); fillstroke(c, S.JUDGE.skin, 6)
# impact: a burst where wood meets wood
for an in (-0.75, -1.25, -1.9, -2.45, -2.95):
    line(c, [(418 + 66 * math.cos(an), 432 + 50 * math.sin(an)), (418 + 92 * math.cos(an), 432 + 78 * math.sin(an))], 8, AMBER)
c.restore()
# the audience: cinema rows on the right edge, faces above the seat backs, all watching him
rows = [(1660, 330, 0.40), (1690, 560, 0.48), (1720, 820, 0.56)]      # x start, feet y, scale
for r, (x0, fy, sc) in enumerate(rows):
    xs = [x0 + k * (285 * sc) for k in range(5) if x0 + k * (285 * sc) < 2000]
    for k, x in enumerate(xs):
        p_ = S.Char(["man", "woman"][(k + r) % 2], seed=300 + r * 10 + k, skin=S.SKINS[(k * 2 + r) % 5],
                    body=[hexc("8E8AA3"), hexc("C9B6FF"), hexc("9BB7D4"), hexc("E8D3A8")][(k + r) % 4],
                    hair_style=["short", "bob", "side", "pony", "short"][(k + 2 * r) % 5])
        big_char(c, p_, x, fy, sc, facing=-1, action="idle", look=(1, 0.1),
                 mouth=["oh", "sad", "open", "sad"][(k + r) % 4], brow=["up", "sad", "up", "sad"][(k + r) % 4],
                 fear=0.6 if (k + r) % 2 == 0 else 0.2)
    top = fy - 360 * sc                                   # seat backs start at chest height...
    bot = (rows[r + 1][1] - 360 * rows[r + 1][2] + 40) if r + 1 < len(rows) else 1100   # ...and run down to the next row
    for x in xs:
        rrect(c, x - 140 * sc, top, 280 * sc, bot - top, 40 * sc)
        fillstroke(c, mix(hexc("9B2C3B"), hexc("14122A"), 0.15 * (2 - r)), 6)
# a woman to his right, looking him up and down like he's embarrassing himself
W_ = S.Char("woman", seed=231, skin=hexc("C68B5E"), body=hexc("C9B6FF"), hair=hexc("A0522D"), hair_style="pony")
big_char(c, W_, 1430, 1300, 1.5, facing=-1, action="idle", look=(1, 0.35), mouth="smirk", blush=0.6)
# her face: heavy-lidded, one eyebrow up, a one-sided smirk (the "really?" look)
SK = hexc("C68B5E")
for ex, ey in ((1373, 451), (1438, 451)):
    c.save(); c.new_path(); c.rectangle(ex - 26, ey - 40, 52, 40); c.clip()
    c.new_path(); c.arc(ex, ey + 2, 24, 0, 2 * math.pi); rgba(c, SK); c.fill()
    c.restore()
    line(c, [(ex - 20, ey + 1), (ex + 20, ey - 1)], 6, INK)
line(c, [(1356, 412), (1376, 400), (1396, 408)], 7, INK)      # raised brow
line(c, [(1424, 416), (1454, 418)], 7, INK)                   # flat brow
c.new_path(); c.arc(1400, 492, 26, 0, 2 * math.pi); rgba(c, SK); c.fill()
c.new_path(); c.move_to(1382, 494); c.curve_to(1396, 500, 1412, 496, 1426, 480)
c.set_line_width(7); rgba(c, INK); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
# the verdict comes out of the judge's mouth
bx, by, bw, bh = 1060, 170, 680, 270
c.new_path(); c.move_to(bx - bw / 2 + 30, by - 70); c.line_to(285, 180); c.line_to(bx - bw / 2 + 30, by - 10); c.close_path()
fillstroke(c, WHITE, 9)
rrect(c, bx - bw / 2, by - bh / 2, bw, bh, 60); fillstroke(c, WHITE, 9)
c.new_path(); c.move_to(bx - bw / 2 + 4, by - 66); c.line_to(bx - bw / 2 + 4, by - 14); c.line_to(bx - bw / 2 + 40, by - 14); c.line_to(bx - bw / 2 + 40, by - 66); c.close_path()
rgba(c, WHITE); c.fill()
text(c, "GUILTY", bx, by - 8, CORAL, align="center", face="Bebas Neue", size=135, bold=False)
text(c, "OF TRYING!", bx, by + 105, CORAL, align="center", face="Bebas Neue", size=110, bold=False)
paths.append(save(s, "ep002_thumb_K_flowers.png"))

prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 2 * 640 + 30, 360 + 230)
pc = cairo.Context(prev)
pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(paths):
    im = cairo.ImageSurface.create_from_png(p)
    pc.save(); pc.translate(10 + i * 650, 10); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.save(); pc.translate(10 + i * 650, 380); pc.scale(320 / 1280, 320 / 1280); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_JK.png"))

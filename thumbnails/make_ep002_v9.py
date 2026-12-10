"""Ep. 002 thumbnails, round 9 (10 Dec 2026): stronger click pull, still true to the video.
T = then vs now (S17), U = 0.6% (S4), V = rejection mindset (S7), W = dating crash (S1)."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (INK, WHITE, AMBER, CORAL, ROSE, GOLD, CREAM, MINT, SKYB, hexc, mix, line, circle, fillstroke, rgba,
                   grad, glowc, heart, phone, confetti)
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H
RED = hexc("E5383B")
paths = []

def arrow(c, x0, y0, x1, y1, col=RED, w=34):
    a = math.atan2(y1 - y0, x1 - x0)
    for lw, cc in ((w + 16, INK), (w, col)):
        line(c, [(x0, y0), (x1 - 40 * math.cos(a), y1 - 40 * math.sin(a))], lw, cc)
    c.new_path()
    for k, (r, da) in enumerate(((0, 0), (90, 2.6), (90, -2.6))):
        px, py = x1 + r * math.cos(a + da), y1 + r * math.sin(a + da)
        (c.move_to if k == 0 else c.line_to)(px, py)
    c.close_path(); fillstroke(c, col, 8)

# T: THEN vs NOW, split screen
s, c = canvas()
c.rectangle(0, 0, W / 2, H); rgba(c, hexc("FFB347")); c.fill()
c.rectangle(W / 2, 0, W / 2, H); rgba(c, hexc("1E1B3A")); c.fill()
c.save(); c.rectangle(0, 0, W / 2, H); c.clip(); confetti(c, 1.7, n=40, seed=3); c.restore()
glowc(c, 480, 520, 500, CREAM, 0.4)
A = S.Char("man", seed=71, skin=hexc("E8B88F"), body=CORAL, hair=hexc("3A2414"), hair_style="side")
B = S.Char("woman", seed=72, skin=hexc("C68B5E"), body=hexc("7FD8BE"), hair=hexc("6B3A1F"), hair_style="long")
big_char(c, A, 330, 1500, 1.9, facing=1, action="cheer", look=(1, 0), mouth="grin", blush=0.8)
big_char(c, B, 650, 1500, 1.9, facing=-1, action="cheer", look=(-1, 0), mouth="grin", blush=0.8)
heart(c, 490, 420, s=1.3, col=RED, lw=8)
glowc(c, 1440, 640, 420, hexc("8FD3FF"), 0.35)
big_char(c, S.DAN, 1440, 2050, 2.6, facing=-1, action="phone", look=(-1, 0.5), mouth="sad", prop="phone",
         brow="sad", glow=hexc("8FD3FF"))
line(c, [(W / 2, 0), (W / 2, H)], 16, INK)
stroke_text(c, "THEN", 480, 1030, 170, WHITE, ink=14)
stroke_text(c, "NOW", 1440, 1030, 170, WHITE, ink=14)
stroke_text(c, "WHAT HAPPENED?", W / 2, 190, 170, GOLD, ink=16)
paths.append(save(s, "ep002_thumb_T_then_now.png"))

# U: 0.6% - Dan, huge, devastated, the number on his phone
s, c = canvas()
grad(c, hexc("2A1F4D"), hexc("0F0D20"))
glowc(c, 1350, 520, 600, RED, 0.25)
big_char(c, S.DAN, 620, 2350, 3.1, facing=1, action="slump", look=(1, 0.3), mouth="open", fear=1.0, brow="sad", blush=0.6)
phone(c, 1400, 560, s=1.05, rot=0.08, screen=hexc("FFF3F0"))
c.save(); c.translate(1400, 560); c.rotate(0.08)
heart(c, 0, -170, s=1.5, col=RED, lw=8, broken=True)
text(c, "0.6%", 0, 80, RED, align="center", face="Bebas Neue", size=190, bold=False)
text(c, "match rate", 0, 170, INK, align="center", face="Fredoka", size=54, bold=True)
c.restore()
c.new_path(); c.save(); c.translate(1400, 640); c.scale(1.0, 0.55); c.arc(0, 30, 260, 0, 2 * math.pi); c.restore()
c.set_line_width(16); rgba(c, RED); c.stroke()
stroke_text(c, "FOR GUYS.", 1400, 1040, 160, WHITE, ink=14)
paths.append(save(s, "ep002_thumb_U_06.png"))

# V: NEXT. NEXT. NEXT. - Maya, huge, swiping away a stack of men
s, c = canvas()
grad(c, hexc("FF7AA2"), hexc("8E2D6B"))
for k in range(5):
    x, y, r = 240 + k * 150, 640 - k * 60, -0.5 + k * 0.18
    c.save(); c.translate(x, y); c.rotate(r)
    rrect(c, -150, -210, 300, 420, 26); fillstroke(c, WHITE, 8)
    m = S.Char("man", seed=500 + k, skin=S.SKINS[k % 5], body=[SKYB, MINT, GOLD, CORAL, hexc("C9B6FF")][k],
               hair_style=["short", "side", "short", "side", "short"][k])
    c.save(); rrect(c, -142, -202, 284, 404, 20); c.clip()
    rgba(c, [hexc("DDEBFF"), hexc("E2F7EE"), hexc("FFF2CC"), hexc("FFE1DA"), hexc("EEE6FF")][k]); c.paint()
    c.save(); c.translate(0, 560); c.scale(0.95, 0.95); m.draw(c, 1.7, 0, 0, facing=1, action="wave", mouth="grin"); c.restore()
    c.restore()
    rrect(c, -150, -210, 300, 420, 26); c.set_line_width(8); rgba(c, INK); c.stroke()
    c.save(); c.rotate(-0.35); rrect(c, -120, 90, 240, 100, 14); c.set_line_width(10); rgba(c, RED); c.stroke(); text(c, "NOPE", 0, 172, RED, align="center", face="Bebas Neue", size=96, bold=False); c.restore()
    c.restore()
big_char(c, S.MAYA, 1420, 2350, 3.1, facing=-1, action="point", look=(-1, 0.4), mouth="smirk", brow="down", blush=0.3)
stroke_text(c, "NEXT.", 1430, 200, 210, WHITE, ink=16)
stroke_text(c, "NEXT. NEXT.", 600, 1020, 150, GOLD, ink=14)
paths.append(save(s, "ep002_thumb_V_next.png"))

# W: DATING IS CRASHING - market-crash chart, Dan riding it down
s, c = canvas()
grad(c, hexc("14182B"), hexc("0A0C16"))
for k in range(9):
    line(c, [(0, 120 * k), (W, 120 * k)], 2, hexc("2A3050"))
pts = [(80, 260), (300, 230), (460, 300), (620, 260), (800, 420), (960, 380), (1160, 640), (1300, 600), (1520, 900), (1860, 1000)]
line(c, pts, 30, INK); line(c, pts, 18, RED)
c.new_path(); c.move_to(*pts[0])
for p in pts[1:]: c.line_to(*p)
c.line_to(1860, H); c.line_to(80, H); c.close_path(); rgba(c, RED, 0.18); c.fill()
arrow(c, 1250, 560, 1600, 900)
big_char(c, S.DAN, 760, 1900, 2.3, facing=1, action="arms_up", look=(1, 0.5), mouth="open", fear=1.0, brow="up", blush=0.7)
stroke_text(c, "DATING", 1420, 210, 200, WHITE, ink=16)
stroke_text(c, "CRASHED.", 1420, 410, 200, RED, ink=16)
paths.append(save(s, "ep002_thumb_W_crash.png"))

allp = [os.path.join(OUT, "ep002_thumb_P_scared.png")] + paths
labels = ["P", "T", "U", "V", "W"]
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, 3 * 650 + 10, 2 * 400 + 10)
pc = cairo.Context(prev); pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    x = 10 + (i % 3) * 650; y = 10 + (i // 3) * 400
    pc.save(); pc.translate(x, y); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.set_source_rgb(1, 0.85, 0.2); pc.select_font_face("Sans", 0, 1); pc.set_font_size(26); pc.move_to(x + 4, y + 385); pc.show_text(labels[i])
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_TUVW.png"))
ph = cairo.ImageSurface(cairo.FORMAT_RGB24, 5 * 260 + 10, 160)
q = cairo.Context(ph); q.set_source_rgb(0.96, 0.96, 0.96); q.paint()
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    q.save(); q.translate(10 + i * 260, 10); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
ph.write_to_png(os.path.join(OUT, "ep002_thumbs_phone_TUVW.png"))

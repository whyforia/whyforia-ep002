"""Ep. 002 thumbnails, round 8 (10 Dec 2026): after 9 h public the K thumbnail had CTR 1.8%.
New rule set: ONE big face, 2-4 words, readable at phone size. P/Q/R/S."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "graphics", "motion"))
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault("WHY_SCALE", "1")
import cairo
from engine import text, rrect
from kit02 import (INK, WHITE, AMBER, CORAL, ROSE, GOLD, CREAM, MINT, hexc, mix, line, circle, fillstroke, rgba,
                   grad, glowc, heart, bubble, phone, bill_note, coin, chair, table)
import scenes_ep002 as S
from make_ep002 import canvas, stroke_text, big_char, save, OUT, W, H

paths = []

def sweat(c, x, y, s=1.0):
    c.new_path(); c.move_to(x, y - 30 * s); c.curve_to(x + 22 * s, y, x + 18 * s, y + 26 * s, x, y + 26 * s)
    c.curve_to(x - 18 * s, y + 26 * s, x - 22 * s, y, x, y - 30 * s); fillstroke(c, hexc("8FD3FF"), 6)

# P: "TOO SCARED TO ASK" - Dan, huge, sweating over an unsent text
s, c = canvas()
grad(c, hexc("3B2F73"), hexc("17142E"))
glowc(c, 620, 560, 650, hexc("8FD3FF"), 0.30)
big_char(c, S.DAN, 640, 2350, 3.1, facing=1, action="phone", look=(1, 0.35), mouth="grit", fear=1.0,
         prop="phone", blush=1.0, brow="sad", glow=hexc("8FD3FF"))
sweat(c, 380, 380, 1.4); sweat(c, 900, 300, 1.1)
# the unsent message, big
bubble(c, 1440, 300, 620, 200, col=WHITE, tail=-1, lw=9)
text(c, "hey... are you", 1440, 290, INK, align="center", face="Fredoka", size=72, bold=True)
text(c, "free friday?", 1440, 370, INK, align="center", face="Fredoka", size=72, bold=True)
rrect(c, 1250, 440, 380, 86, 43); fillstroke(c, hexc("9A9AA8"), 7)
text(c, "DELETE?", 1440, 505, WHITE, align="center", face="Bebas Neue", size=70, bold=False)
stroke_text(c, "TOO SCARED", 1440, 790, 220, CORAL, ink=16)
stroke_text(c, "TO ASK", 1440, 990, 200, WHITE, ink=16)
paths.append(save(s, "ep002_thumb_P_scared.png"))

# Q: "WHY BOTHER?" - Maya, huge, unimpressed, phone full of hearts
s, c = canvas()
grad(c, hexc("FF9E7A"), hexc("D9466A"))
glowc(c, 1300, 500, 700, hexc("FFE0C2"), 0.45)
for k, (hx, hy, sc) in enumerate(((300, 260, 1.6), (520, 120, 1.0), (180, 560, 1.2), (620, 420, 0.8), (420, 760, 1.4))):
    heart(c, hx + 980 * (k % 2), hy * 0.5 + 40, s=sc * 0.9, col=WHITE if k % 2 else ROSE, lw=7, broken=(k == 2))
big_char(c, S.MAYA, 1320, 2350, 3.1, facing=-1, action="phone", look=(-1, 0.4), mouth="flat", blush=0.4,
         prop="phone", brow="down")
stroke_text(c, "WHY", 400, 560, 300, WHITE, ink=18)
stroke_text(c, "BOTHER?", 430, 860, 280, GOLD, ink=18)
paths.append(save(s, "ep002_thumb_Q_bother.png"))

# R: "$150 TO SAY HI" - Dan, huge, shocked at the bill
s, c = canvas()
grad(c, hexc("2E6B5A"), hexc("12302A"))
glowc(c, 1300, 520, 650, GOLD, 0.30)
for k in range(9):
    bill_note(c, 200 + (k * 193) % 1500, 120 + (k * 137) % 400, s=1.3, rot=-0.6 + k * 0.17)
big_char(c, S.DAN, 1350, 2350, 3.1, facing=-1, action="hold", look=(-1, 0.4), mouth="oh", fear=1.0, blush=0.6, brow="up")
# the receipt, held up
for k in range(4):
    line(c, [(820 + k * 30, 260 + k * 60), (900 + k * 30, 300 + k * 60)], 7, WHITE, 0.7)
c.save(); c.translate(520, 560); c.rotate(-0.08)
rrect(c, -230, -330, 460, 660, 10); fillstroke(c, WHITE, 8)
for i, (a, b) in enumerate((("DRINKS", "$38"), ("DINNER", "$74"), ("UBER x2", "$31"), ("TIP", "$22"))):
    text(c, a, -190, -230 + i * 80, INK, align="left", face="Space Mono", size=46, bold=True)
    text(c, b, 190, -230 + i * 80, INK, align="right", face="Space Mono", size=46, bold=True)
line(c, [(-190, 110), (190, 110)], 6, INK)
text(c, "TOTAL", -190, 190, INK, align="left", face="Bebas Neue", size=90, bold=False)
text(c, "$165", 190, 190, CORAL, align="right", face="Bebas Neue", size=110, bold=False)
c.restore()
stroke_text(c, "ONE DATE.", 520, 1040, 200, GOLD, ink=16)
paths.append(save(s, "ep002_thumb_R_bill.png"))

# S: "NOBODY SHOWS UP" -> "TABLE FOR ONE" - Dan alone, huge, the empty chair
s, c = canvas()
grad(c, hexc("FFB86B"), hexc("C8553D"))
glowc(c, 1450, 420, 500, CREAM, 0.5)
table(c, 1300, 900, w=520)
chair(c, 1500, 980, facing=-1)
rrect(c, 1220, 760, 50, 90, 10); fillstroke(c, hexc("FFF3E0"), 6)          # cup
heart(c, 1520, 520, s=1.6, col=WHITE, lw=8, broken=True)
big_char(c, S.DAN, 560, 2350, 3.1, facing=1, action="chin", look=(1, 0.2), mouth="sad", fear=0.3, brow="sad", blush=0.3)
stroke_text(c, "TABLE", 1430, 300 - 140, 0, WHITE, ink=0) if False else None
stroke_text(c, "TABLE FOR", 1440, 220, 190, WHITE, ink=16)
stroke_text(c, "ONE.", 1440, 420, 220, INK if False else CREAM, ink=16)
paths.append(save(s, "ep002_thumb_S_alone.png"))

# preview: desktop size + phone size, with the current K for comparison
allp = [os.path.join(OUT, "ep002_thumb_K_flowers.png")] + paths
labels = ["K (acum)", "P", "Q", "R", "S"]
PW = 3 * 650 + 10
prev = cairo.ImageSurface(cairo.FORMAT_RGB24, PW, 2 * 400 + 10)
pc = cairo.Context(prev); pc.set_source_rgb(0.1, 0.1, 0.12); pc.paint()
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    x = 10 + (i % 3) * 650; y = 10 + (i // 3) * 400
    pc.save(); pc.translate(x, y); pc.scale(0.5, 0.5); pc.set_source_surface(im, 0, 0); pc.paint(); pc.restore()
    pc.set_source_rgb(1, 0.85, 0.2); pc.select_font_face("Sans", 0, 1); pc.set_font_size(26)
    pc.move_to(x + 4, y + 385); pc.show_text(labels[i])
# phone-size strip
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    x = 10 + 650 + 5 + (i % 3) * 0
prev.write_to_png(os.path.join(OUT, "ep002_thumbs_preview_PQRS.png"))
phone_ = cairo.ImageSurface(cairo.FORMAT_RGB24, 5 * 250 + 60, 160)
q = cairo.Context(phone_); q.set_source_rgb(0.96, 0.96, 0.96); q.paint()
for i, p in enumerate(allp):
    im = cairo.ImageSurface.create_from_png(p)
    q.save(); q.translate(10 + i * 260, 10); q.scale(250 / 1280, 250 / 1280); q.set_source_surface(im, 0, 0); q.paint(); q.restore()
phone_.write_to_png(os.path.join(OUT, "ep002_thumbs_phone_PQRS.png"))

# SPDX-License-Identifier: MIT
"""Render entry.png: sleepy owl barista pouring a crooked latte heart (PIL, build-time only)."""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 1024
random.seed(7)
img = Image.new("RGB", (W, H), (246, 220, 180))
d = ImageDraw.Draw(img, "RGBA")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(p, s): return ImageFont.truetype(p, s)
def ell(box, **k): d.ellipse(box, **k)
def rr(box, r, **k): d.rounded_rectangle(box, r, **k)

# --- cafe wall: warm vertical gradient + wainscot ---
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(250-38*t), int(226-52*t), int(186-62*t)))
for x in range(0, W, 128):
    d.line([(x, 640), (x, 1024)], fill=(196, 140, 96, 90), width=3)
d.rectangle([0, 632, W, 648], fill=(170, 112, 70))

# window with morning sun (right back)
rr([688, 70, 968, 470], 90, fill=(255, 243, 205), outline=(146, 94, 58), width=14)
d.line([(828, 78), (828, 462)], fill=(146, 94, 58), width=10)
d.line([(696, 270), (960, 270)], fill=(146, 94, 58), width=10)
ell([864, 118, 944, 198], fill=(255, 205, 84))
for a in range(0, 360, 30):
    x1, y1 = 904+52*math.cos(math.radians(a)), 158+52*math.sin(math.radians(a))
    x2, y2 = 904+68*math.cos(math.radians(a)), 158+68*math.sin(math.radians(a))
    d.line([(x1, y1), (x2, y2)], fill=(240, 170, 60), width=6)
for cx, cy, s in [(750, 380, 1.0), (900, 410, 0.8)]:
    for dx, dy, r in [(-40, 0, 34), (0, -18, 44), (42, 0, 34)]:
        ell([cx+dx*s-r*s, cy+dy*s-r*s*0.7, cx+dx*s+r*s, cy+dy*s+r*s*0.7], fill=(255, 252, 240, 235))

# menu board (left back)
rr([48, 64, 330, 330], 18, fill=(58, 74, 66), outline=(122, 78, 46), width=12)
d.text((189, 108), "MENU", font=font(FB, 44), fill=(255, 238, 200), anchor="mm")
d.line([(90, 142), (288, 142)], fill=(255, 238, 200, 160), width=3)
for i, (item, price) in enumerate([("latte", "3"), ("cocoa", "3"), ("croissant", "2")]):
    y = 186 + i*48
    d.text((84, y), item, font=font(FB, 30), fill=(240, 246, 238), anchor="lm")
    d.text((296, y), price, font=font(FB, 30), fill=(255, 214, 130), anchor="rm")
# tiny chalk heart, crooked
d.polygon([(189, 322), (166, 296), (178, 284), (192, 296), (208, 282), (216, 298)], fill=(255, 238, 200))

# hanging lamps
for lx in (430, 610):
    d.line([(lx, 0), (lx, 92)], fill=(90, 60, 40), width=6)
    d.polygon([(lx-58, 150), (lx+58, 150), (lx+26, 92), (lx-26, 92)], fill=(196, 96, 64), outline=(130, 62, 40))
    ell([lx-20, 140, lx+20, 176], fill=(255, 226, 140))
    ell([lx-95, 130, lx+95, 300], fill=(255, 220, 130, 42))

# shelf with jars (left)
d.rectangle([40, 452, 360, 472], fill=(150, 98, 60))
for i, col in enumerate([(214, 150, 90), (170, 120, 80), (226, 180, 110)]):
    x = 70 + i*100
    rr([x, 382, x+72, 452], 12, fill=col, outline=(120, 78, 46), width=4)
    d.rectangle([x+8, 368, x+64, 384], fill=(120, 78, 46))
    for _ in range(14):
        bx, by = x+12+random.random()*48, 398+random.random()*42
        ell([bx, by, bx+11, by+8], fill=(96, 58, 34))

# --- counter ---
d.rectangle([0, 800, W, H], fill=(150, 98, 60))
d.rectangle([0, 800, W, 830], fill=(186, 130, 80))
for x in range(20, W, 92):
    d.line([(x, 845), (x+60, 845)], fill=(128, 82, 48, 120), width=4)
ell([90, 920, 940, 1010], fill=(90, 52, 30, 70))

# ================= OWL (left-centre, big & clear) =================
ox, oy = 400, 560  # body centre
# tail feathers peeking
for dx, ang in [(-150, 30), (-120, 55), (150, -30)]:
    d.polygon([(ox+dx, oy+210), (ox+dx*1.25, oy+300), (ox+dx*0.7, oy+265)], fill=(128, 88, 58), outline=(96, 62, 38))
# body
ell([ox-205, oy-235, ox+205, oy+270], fill=(166, 116, 76), outline=(110, 72, 42), width=7)
# belly
ell([ox-135, oy-40, ox+135, oy+255], fill=(248, 226, 190))
# feather scallops on belly sides
for row in range(4):
    for col in range(-2, 3):
        cx, cy = ox+col*52, oy+40+row*52
        d.arc([cx-26, cy-16, cx+26, cy+22], 15, 165, fill=(214, 178, 132), width=5)
# ruffled head tufts (messy, sleepy): short fat feather spikes, uneven heights
for bx, tipx, tipy, wdt in [(-160,-212,-298,40),(-70,-84,-272,30),(0,14,-262,30),
                            (70,92,-276,30),(160,214,-290,40)]:
    d.polygon([(ox+bx-wdt, oy-205), (ox+tipx, oy+tipy), (ox+bx+wdt, oy-205)],
              fill=(150, 102, 66), outline=(110, 72, 42))
    d.line([(ox+bx, oy-212), (ox+tipx, oy+tipy+16)], fill=(110, 72, 42), width=4)
# stray ruffled side feathers
for sx, sy, ex, ey in [(-198,-60,-262,-95),(-205,10,-268,-8),(198,-60,260,-100)]:
    d.line([(ox+sx, oy+sy), (ox+ex, oy+ey)], fill=(140, 96, 60), width=15)

# face discs
ell([ox-168, oy-205, ox-8, oy-35], fill=(252, 236, 204), outline=(190, 150, 104), width=5)
ell([ox+8, oy-205, ox+168, oy-35], fill=(252, 236, 204), outline=(190, 150, 104), width=5)
# LEFT eye: half-shut (heavy lid, sliver of eye) -- the sleepy tell
ell([ox-140, oy-168, ox-38, oy-66], fill=(255, 255, 255), outline=(110, 72, 42), width=5)
ell([ox-112, oy-140, ox-66, oy-94], fill=(52, 36, 26))
ell([ox-100, oy-134, ox-84, oy-118], fill=(255, 255, 255))
d.pieslice([ox-142, oy-172, ox-36, oy-62], 180, 360, fill=(166, 116, 76))
d.arc([ox-142, oy-172, ox-36, oy-62], 180, 360, fill=(110, 72, 42), width=6)
d.line([(ox-140, oy-118), (ox-38, oy-112)], fill=(110, 72, 42), width=7)  # lid line
for i in range(3):  # lashes drooping
    d.line([(ox-122+i*32, oy-114), (ox-130+i*32, oy-96)], fill=(80, 52, 32), width=5)
# RIGHT eye: open but droopy, looking down at mug
ell([ox+38, oy-168, ox+140, oy-66], fill=(255, 255, 255), outline=(110, 72, 42), width=5)
ell([ox+78, oy-128, ox+128, oy-78], fill=(52, 36, 26))  # pupil low-right toward mug
ell([ox+92, oy-122, ox+108, oy-106], fill=(255, 255, 255))
d.pieslice([ox+36, oy-172, ox+142, oy-62], 180, 335, fill=(166, 116, 76))
d.line([(ox+40, oy-132), (ox+138, oy-146)], fill=(110, 72, 42), width=7)
# sleepy brows + blush + beak (small yawn-ish)
d.arc([ox-150, oy-215, ox-30, oy-150], 200, 320, fill=(110, 72, 42), width=8)
d.arc([ox+30, oy-215, ox+150, oy-150], 220, 340, fill=(110, 72, 42), width=8)
ell([ox-185, oy-78, ox-118, oy-38], fill=(246, 164, 140, 190))
ell([ox+118, oy-78, ox+185, oy-38], fill=(246, 164, 140, 190))
d.polygon([(ox-26, oy-62), (ox+26, oy-62), (ox+4, oy-18)], fill=(240, 160, 60), outline=(190, 116, 36))
d.line([(ox-24, oy-52), (ox+24, oy-52)], fill=(190, 116, 36), width=4)

# Zzz floating up-left
for i, (zx, zy, s) in enumerate([(612, 318, 38), (652, 252, 54), (700, 172, 72)]):
    d.text((zx, zy), "Z", font=font(FB, s), fill=(110, 130, 190), anchor="mm",
           stroke_width=2, stroke_fill=(255, 248, 230))

# --- apron (cafe, sage with pocket + heart pin) ---
d.polygon([(ox-118, oy+38), (ox+118, oy+38), (ox+150, oy+258), (ox-150, oy+258)],
          fill=(122, 160, 128), outline=(84, 118, 92))
d.line([(ox-118, oy+38), (ox-58, oy-58)], fill=(84, 118, 92), width=16)   # straps
d.line([(ox+118, oy+38), (ox+58, oy-58)], fill=(84, 118, 92), width=16)
d.rectangle([ox-150, oy+118, ox+150, oy+140], fill=(96, 134, 104))       # waistband
rr([ox-62, oy+168, ox+62, oy+248], 14, fill=(104, 144, 112), outline=(84, 118, 92), width=5)  # pocket
d.polygon([(ox, oy+222), (ox-24, oy+196), (ox-10, oy+184), (ox, oy+196), (ox+12, oy+182), (ox+24, oy+198)],
          fill=(252, 240, 210))  # pocket heart
# name tag
rr([ox+52, oy+58, ox+138, oy+98], 9, fill=(255, 248, 228), outline=(84, 118, 92), width=4)
d.text((ox+95, oy+78), "OWL", font=font(FB, 26), fill=(84, 118, 92), anchor="mm")

# left wing resting, droopy
d.polygon([(ox-190, oy+30), (ox-272, oy+170), (ox-215, oy+250), (ox-140, oy+150)],
          fill=(140, 96, 60), outline=(110, 72, 42))
for i in range(3):
    d.line([(ox-205+i*22, oy+90+i*8), (ox-238+i*20, oy+205)], fill=(110, 72, 42), width=5)
# feet on counter edge
for fx in (ox-95, ox+55):
    for t in (-26, 0, 26):
        d.line([(fx, 838), (fx+t, 872)], fill=(240, 160, 60), width=13)

# ================= MUG + POUR (foreground right, hero) =================
mx, my = 745, 735  # mug centre; latte surface ellipse centre (mx, my-95)
# saucer
ell([mx-215, my+118, mx+215, my+185], fill=(238, 226, 208), outline=(170, 140, 110), width=5)
ell([mx-150, my+132, mx+150, my+172], fill=(224, 206, 182))
# mug body (ceramic teal)
d.polygon([(mx-175, my-95), (mx+175, my-95), (mx+148, my+135), (mx-148, my+135)],
          fill=(64, 148, 152), outline=(40, 104, 110))
d.polygon([(mx-175, my-95), (mx-95, my-95), (mx-82, my+135), (mx-148, my+135)], fill=(92, 176, 178))  # highlight
# handle
d.arc([mx+128, my-62, mx+268, my+92], -78, 82, fill=(40, 104, 110), width=34)
d.arc([mx+128, my-62, mx+268, my+92], -78, 82, fill=(64, 148, 152), width=22)
# little white heart on mug front (neat -- contrast with latte!)
hx, hy = mx-8, my+38
d.polygon([(hx, hy+52), (hx-46, hy+2), (hx-24, hy-26), (hx, hy-4), (hx+26, hy-28), (hx+46, hy+4)],
          fill=(255, 250, 238))
# latte surface
ell([mx-175, my-158, mx+175, my-32], fill=(146, 92, 52), outline=(255, 250, 238), width=10)
ell([mx-150, my-146, mx+150, my-44], fill=(168, 108, 62))
for _ in range(90):  # crema speckle
    a, r = random.random()*6.283, math.sqrt(random.random())
    px, py = mx+140*r*math.cos(a), (my-95)+46*r*math.sin(a)
    ell([px-3, py-2, px+3, py+2], fill=(196, 140, 88, 160))
# THE crooked heart: left lobe big & high, right lobe small & low, tip bent right.
# Built from two lobes + a tapering body so it reads as a heart at a glance,
# but hilariously lopsided (perspective-squashed to sit in the latte ellipse).
MILK = (255, 246, 226)
d.polygon([(mx-108, my-112), (mx-18, my-126), (mx+62, my-104), (mx+34, my-50), (mx-58, my-58)],
          fill=MILK)  # body tapering to a right-bent tip at (mx+34, my-50)
ell([mx-118, my-142, mx-16, my-92], fill=MILK)   # big high left lobe
ell([mx+2, my-122, mx+74, my-88], fill=MILK)     # small low right lobe
d.polygon([(mx-26, my-134), (mx+10, my-120), (mx-10, my-92)], fill=(168, 108, 62))  # deep notch
d.arc([mx-118, my-142, mx-16, my-92], 150, 330, fill=(226, 196, 156), width=4)
d.arc([mx+2, my-122, mx+74, my-88], 190, 350, fill=(226, 196, 156), width=4)
# wobbly extra milk drip escaping the heart (comedy)
d.line([(mx+62, my-100), (mx+118, my-80)], fill=MILK, width=13)
ell([mx+108, my-92, mx+134, my-72], fill=MILK)
ell([mx-140, my-84, mx-118, my-68], fill=MILK)

# right wing reaching over, holding pitcher above mug
d.polygon([(ox+150, oy+40), (596, 408), (646, 482), (ox+178, oy+95)],
          fill=(140, 96, 60), outline=(110, 72, 42))
for i in range(3):
    d.line([(ox+175+i*18, oy+80+i*22), (602+i*16, 462+i*10)], fill=(110, 72, 42), width=5)
# milk pitcher (stainless, tilted toward mug)
px, py = 642, 448
pitcher = [(px-72, py-88), (px+58, py-108), (px+86, py+52), (px+30, py+96), (px-58, py+78), (px-84, py-10)]
d.polygon(pitcher, fill=(206, 214, 220), outline=(130, 142, 152))
d.polygon([(px-72, py-88), (px-18, py-98), (px-6, py+86), (px-58, py+78), (px-84, py-10)], fill=(232, 238, 242))
ell([px-74, py-112, px+60, py-72], fill=(255, 252, 244), outline=(130, 142, 152), width=5)  # milk surface
d.polygon([(px+52, py-104), (px+112, py-78), (px+58, py-64)], fill=(190, 200, 208), outline=(130, 142, 152))  # spout
d.arc([px-128, py-70, px-58, py+40], 95, 275, fill=(130, 142, 152), width=15)  # handle
# wing tip gripping pitcher
ell([px-96, py-38, px-38, py+26], fill=(140, 96, 60), outline=(110, 72, 42), width=5)
for i in range(3):
    d.arc([px-92+i*6, py-30+i*16, px-44, py+6+i*16], 300, 80, fill=(110, 72, 42), width=4)
# milk stream: spout -> latte, slight wobble (sleepy hand)
stream = [(px+104, py-76), (mx+48, my-240), (mx+40, my-170), (mx+32, my-116)]
d.line(stream, fill=(255, 252, 244), width=15)
d.line(stream, fill=(255, 255, 255), width=7)
for sx, sy, r in [(mx+58, my-210, 7), (mx+20, my-172, 5), (mx+66, my-140, 6)]:
    ell([sx-r, sy-r, sx+r, sy+r], fill=(255, 252, 244))
# steam curls from mug (thin, translucent so they don't read as clouds)
for sx in (mx-118, mx+128):
    pts = [(sx+14*math.sin(i/9*3.14), my-185-i*9) for i in range(10)]
    d.line(pts, fill=(255, 255, 255, 150), width=7)

# croissant + beans on counter (left foreground)
cx, cy = 150, 905
for dx, r in [(-78, 34), (-38, 46), (8, 52), (54, 44), (90, 32)]:
    ell([cx+dx-r, cy-r*0.72, cx+dx+r, cy+r*0.72], fill=(216, 150, 76), outline=(168, 106, 46), width=4)
for dx in (-38, 8, 54):
    d.arc([cx+dx-30, cy-36, cx+dx+30, cy+36], 250, 110, fill=(168, 106, 46), width=5)
for _ in range(16):
    bx, by = 330+random.random()*180, 880+random.random()*70
    ell([bx, by, bx+20, by+14], fill=(96, 58, 34))
    d.line([(bx+3, by+7), (bx+17, by+7)], fill=(64, 38, 22), width=3)
# spoon
d.line([(520, 945), (640, 905)], fill=(170, 178, 186), width=10)
ell([632, 884, 682, 922], fill=(206, 214, 220), outline=(150, 160, 170), width=3)

# soft vignette
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-260, -260, W+260, H+260], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160))
img = Image.composite(img, Image.new("RGB", (W, H), (120, 76, 44)), vig)
img.save("entry.png", optimize=True)
print("entry.png", img.size)

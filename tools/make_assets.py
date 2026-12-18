#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).
Reflects the real dark UI: sensor cone overlap, accent #fb923c."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#fb923c"; ACCENT2 = "#facc15"
CARDS = [('FUSED RANGE', '106.41 m'), ('COVERAGE', '51.33 %'), ('BLIND SPOTS', '48.67 %')]
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (7, 11, 20)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(7+int(8*y/H), 11+int(10*y/H), 20+int(16*y/H)))
    d.ellipse([-180, -220, 420, 320], fill=hx(ACCENT)+(52,))
    d.ellipse([820, 420, 1360, 900], fill=hx(ACCENT2)+(42,))
    d.rounded_rectangle([48, 36, 640, 92], 28, fill=(255,255,255,18), outline=(255,255,255,45))
    d.text((72, 50), "ARA 2006 · Self-Driving Sensor Lab"[:46], font=font(25, True), fill=(238,244,255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i*72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,20))
        d.text((x+16, 52), lab, font=font(20, True), fill=(10,15,28) if i == 0 else (220,240,250))
    d.text((52, 118), "Sensor cone overlap", font=font(30, True), fill=(240,250,255))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255,255,255,14), outline=(255,255,255,48), width=2)
    import math
    cx,cy=365,640
    for r,col in [(430,ACCENT),(320,ACCENT2),(215,"#38bdf8")]:
        d.pieslice([cx-r,cy-r,cx+r,cy+r],205,335,fill=hx(col)+(52,))
        d.arc([cx-r,cy-r,cx+r,cy+r],205,335,fill=hx(col)+(255,),width=4)
    d.rounded_rectangle([315,600,415,662],16,fill=(255,255,255,30),outline=(255,255,255,255),width=3)
    d.ellipse([355,622,375,642],fill=(255,255,255,255))
    for x,y in [(250,420),(480,360),(370,500)]:
        d.ellipse([x-9,y-9,x+9,y+9],fill=(255,255,255,255))
    d.text((95,240),"RADAR",font=font(20,True),fill=hx(ACCENT)+(255,)); d.text((545,300),"LIDAR",font=font(20,True),fill=hx(ACCENT2)+(255,)); d.text((445,455),"CAMERA",font=font(20,True),fill=(186,230,253,255))
    for i, (lab, val) in enumerate(CARDS):
        y = 180 + i*132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255,255,255,18), outline=(255,255,255,45))
        d.text((762, y+18), lab, font=font(18, True), fill=hx(ACCENT))
        d.text((762, y+48), val, font=font(36, True), fill=(255,255,255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT)+(60,), outline=hx(ACCENT)+(200,), width=2)
    d.text((762, 596), "VERDICT", font=font(18, True), fill=hx(ACCENT))
    d.text((762, 626), "degraded", font=font(34, True), fill=(255,255,255))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()

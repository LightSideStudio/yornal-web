#!/usr/bin/env python3
"""La imagen que sale al compartir la web: assets/og.jpg y assets/og-en.jpg.
Uso: python3 tools/og.py es|en captura.png foto-del-local.jpg"""
import sys
from PIL import Image, ImageDraw, ImageFont
idioma, captura, local = sys.argv[1:4]
TITULO = {"es": "Tu negocio al día,\nsin líos", "en": "Your day’s sales,\nno fuss"}[idioma]
W, H = 1200, 630
bg = Image.new("RGB", (W, H), "#151515")
f = Image.open(local).convert("RGB").resize((760, 760)).crop((0, 65, 760, 695))
m = Image.new("L", (760, 630)); d = ImageDraw.Draw(m)
for x in range(760): d.line([(x, 0), (x, 630)], fill=int(min(1, x / 360) * 200))
bg.paste(f, (440, 0), m)
s = Image.open(captura).convert("RGB").resize((300, 652), Image.LANCZOS)
ph = Image.new("RGB", (316, 668), "#050505"); ph.paste(s, (8, 8))
rm = Image.new("L", (948, 2004)); ImageDraw.Draw(rm).rounded_rectangle((0, 0, 947, 2003), 135, fill=255)
bg.paste(ph, (800, 60), rm.resize((316, 668), Image.LANCZOS))
d = ImageDraw.Draw(bg); d.polygon([(0, 600), (1200, 440), (1200, 630), (0, 630)], fill="#C0392B")
ic = Image.open("assets/icon.png").convert("RGB").resize((84, 84), Image.LANCZOS)
im = Image.new("L", (252, 252)); ImageDraw.Draw(im).rounded_rectangle((0, 0, 251, 251), 56, fill=255); bg.paste(ic, (70, 66), im.resize((84, 84)))
def font(z):
    t = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", z)
    t.set_variation_by_axes([700 if a["name"] in (b"Weight", "Weight") else a["default"] for a in t.get_variation_axes()])
    return t
d.text((176, 80), "Yornal", font=font(46), fill="#F4F3EF")
d.multiline_text((68, 200), TITULO, font=font(88), fill="#F4F3EF", spacing=6)
bg.save("assets/og.jpg" if idioma == "es" else f"assets/og-{idioma}.jpg", quality=86)

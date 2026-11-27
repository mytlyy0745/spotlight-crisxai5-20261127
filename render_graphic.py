#!/usr/bin/env python3
"""Render the @crisxai5 spotlight graphic (1080x1350, phone-readable)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1080, 1350
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "spotlight.png")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# --- background: vertical dark gradient with subtle dot grid ---
top = (10, 16, 38)
bot = (16, 42, 92)
img = Image.new("RGB", (W, H))
px = img.load()
for y in range(H):
    t = y / (H - 1)
    r = int(top[0] + (bot[0] - top[0]) * t)
    g = int(top[1] + (bot[1] - top[1]) * t)
    b = int(top[2] + (bot[2] - top[2]) * t)
    for x in range(W):
        px[x, y] = (r, g, b)
d = ImageDraw.Draw(img, "RGBA")

# dot grid
for gy in range(60, H, 54):
    for gx in range(40, W, 54):
        d.ellipse([gx, gy, gx + 3, gy + 3], fill=(120, 160, 255, 26))

def center(y, text, fnt, fill):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return w

# badge: pill sized to the text
badge_text = "S P O T L I G H T   •   M U S T - F O L L O W"
badge_font = font(FONT_BOLD, 34)
badge_w = d.textlength(badge_text, font=badge_font) + 72
d.rounded_rectangle([(W - badge_w) / 2, 118, (W + badge_w) / 2, 118 + 64], radius=32, fill=(56, 189, 248, 255))
center(132, badge_text, badge_font, (6, 24, 48))

# title
center(240, "AI  ×  Crypto", font(FONT_BOLD, 118), (255, 255, 255))
center(380, "in one timeline.", font(FONT_REG, 58), (186, 214, 255))

# handle card
d.rounded_rectangle([84, 500, W - 84, 500 + 200], radius=36, fill=(255, 255, 255, 255))
center(528, "@crisxai5", font(FONT_BOLD, 104), (10, 16, 38))
center(640, "AI & Crypto Expert on X", font(FONT_REG, 40), (70, 90, 130))

# punch line
center(760, "The feed that keeps you ahead", font(FONT_BOLD, 52), (255, 255, 255))
center(830, "of the agents — and the market.", font(FONT_BOLD, 52), (255, 255, 255))

# four topic chips, 2x2 (font sized so the longest label fits)
topics = ["AI Agents", "Crypto Insights", "Web3 Tooling", "On-chain Automation"]
chip_font = font(FONT_BOLD, 33)
chip_w, chip_h, gap = 430, 96, 24
x0 = (W - (chip_w * 2 + gap)) // 2
y0 = 950
for i, t in enumerate(topics):
    cx = x0 + (i % 2) * (chip_w + gap)
    cy = y0 + (i // 2) * (chip_h + gap)
    d.rounded_rectangle([cx, cy, cx + chip_w, cy + chip_h], radius=48,
                        outline=(56, 189, 248, 255), width=3, fill=(56, 189, 248, 36))
    tw = d.textlength(t, font=chip_font)
    d.text((cx + (chip_w - tw) / 2, cy + 30), t, font=chip_font, fill=(224, 240, 255))

# footer
center(1210, "Follow  @crisxai5  ·  x.com/crisxai5", font(FONT_REG, 38), (150, 180, 220))

img.save(OUT, "PNG")
print("saved", OUT, img.size)

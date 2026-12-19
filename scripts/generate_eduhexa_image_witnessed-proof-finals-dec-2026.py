#!/usr/bin/env python3
"""Generate EduHexa eduhexa-message WhatsApp image 1080x1080 — Witnessed Proof Finals."""
from PIL import Image, ImageDraw, ImageFont
import math
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZE = 1080
BLACK = (0, 0, 0)
BLUE = (0, 102, 255)
WHITE = (255, 255, 255)
GRAY = (120, 120, 120)
LIGHT_BLUE = (80, 160, 255)
DARK_BLUE = (0, 40, 100)
PANEL = (12, 16, 28)

OUT = os.path.join(
    REPO,
    "clients/assets/eduhexa/eduhexa-message-witnessed-proof-finals-dec-2026.png",
)
LOGO = os.path.join(REPO, "clients/eduhexa logo.png")

img = Image.new("RGB", (SIZE, SIZE), BLACK)
draw = ImageDraw.Draw(img)

for cx, cy in [(90, 120), (990, 120), (90, 960), (990, 960)]:
    for i in range(6):
        angle = i * math.pi / 3
        r = 10 + i * 5
        x = cx + int(r * math.cos(angle))
        y = cy + int(r * math.sin(angle))
        draw.ellipse([x - 2, y - 2, x + 2, y + 2], fill=DARK_BLUE)


def load_font(size):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


font_head = load_font(52)
font_sub = load_font(26)
font_small = load_font(20)
font_label = load_font(18)

line1 = "Finals Week Lesson:"
tw1 = draw.textbbox((0, 0), line1, font=font_head)[2]
draw.text(((SIZE - tw1) // 2, 68), line1, fill=WHITE, font=font_head)

line2 = "Proof Beats Detection"
tw2 = draw.textbbox((0, 0), line2, font=font_head)[2]
draw.text(((SIZE - tw2) // 2, 132), line2, fill=BLUE, font=font_head)

sub = "Witnessed drafts · oral checkpoints · in-room weight"
tw3 = draw.textbbox((0, 0), sub, font=font_sub)[2]
draw.text(((SIZE - tw3) // 2, 208), sub, fill=GRAY, font=font_sub)

mid_x = SIZE // 2
draw.line([(mid_x, 270), (mid_x, 820)], fill=DARK_BLUE, width=4)

# Left: fading detector scan
lx = 100
draw.text((lx, 290), "DETECTION", fill=GRAY, font=font_label)
draw.rounded_rectangle([lx - 8, 322, mid_x - 50, 560], radius=12, outline=GRAY, width=2)
for y in range(340, 540, 28):
    draw.line([(lx + 20, y), (mid_x - 70, y)], fill=(50, 50, 55), width=2)
draw.text((lx + 16, 420), "Too late at the desk", fill=GRAY, font=font_small)
draw.text((lx + 16, 460), "Flags honest work", fill=GRAY, font=font_small)
draw.text((lx + 16, 500), "Redo loops exhaust staff", fill=GRAY, font=font_small)

# Right: proof chain steps
rx = mid_x + 48
draw.text((rx, 290), "PROOF CHAIN", fill=BLUE, font=font_label)
draw.rounded_rectangle([rx - 8, 322, SIZE - 90, 780], radius=12, outline=BLUE, width=2, fill=PANEL)

steps = [
    ("01", "Draft in class"),
    ("02", "Peer + reflection"),
    ("03", "Final ≤ 25% weight"),
]
for i, (num, label) in enumerate(steps):
    y = 360 + i * 120
    draw.rounded_rectangle([rx + 18, y, rx + 58, y + 40], radius=8, fill=BLUE)
    draw.text((rx + 28, y + 8), num, fill=WHITE, font=font_label)
    draw.text((rx + 78, y + 10), label, fill=WHITE, font=font_small)
    if i < 2:
        draw.line([(rx + 38, y + 48), (rx + 38, y + 108)], fill=LIGHT_BLUE, width=2)

# Central hex badge
cx = SIZE // 2
hex_r = 88
hy = 640
hex_pts = []
for i in range(6):
    angle = math.pi / 6 + i * math.pi / 3
    hex_pts.append((cx + hex_r * math.cos(angle), hy + hex_r * math.sin(angle)))
draw.polygon(hex_pts, outline=BLUE, width=3)
draw.text((cx - 58, hy - 28), "IN-ROOM", fill=WHITE, font=font_label)
draw.text((cx - 42, hy + 4), "PROOF", fill=BLUE, font=font_label)

small = "EduHexa — eduhexa-message"
tw4 = draw.textbbox((0, 0), small, font=font_small)[2]
draw.text(((SIZE - tw4) // 2, 918), small, fill=GRAY, font=font_small)

logo = Image.open(LOGO).convert("RGBA")
logo_w = int(SIZE * 0.20)
logo_h = int(logo_w * logo.height / logo.width)
logo = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
img.paste(logo, (SIZE - logo_w - 40, SIZE - logo_h - 48), logo)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG")
print(f"Saved {OUT}")
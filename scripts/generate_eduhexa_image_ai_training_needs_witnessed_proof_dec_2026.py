#!/usr/bin/env python3
"""Generate EduHexa eduhexa-message WhatsApp image 1080x1080 - AI Training, Witnessed Proof."""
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
    "clients/assets/eduhexa/eduhexa-message-ai-training-needs-witnessed-proof-dec-2026.png",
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


font_head = load_font(56)
font_sub = load_font(26)
font_small = load_font(20)
font_label = load_font(18)

line1 = "Train AI."
bbox1 = draw.textbbox((0, 0), line1, font=font_head)
tw1 = bbox1[2] - bbox1[0]
draw.text(((SIZE - tw1) // 2, 72), line1, fill=WHITE, font=font_head)

line2 = "Prove Thinking."
bbox2 = draw.textbbox((0, 0), line2, font=font_head)
tw2 = bbox2[2] - bbox2[0]
draw.text(((SIZE - tw2) // 2, 138), line2, fill=BLUE, font=font_head)

sub = "Scale tools only where learning is visible"
bbox3 = draw.textbbox((0, 0), sub, font=font_sub)
tw3 = bbox3[2] - bbox3[0]
draw.text(((SIZE - tw3) // 2, 210), sub, fill=GRAY, font=font_sub)

cy = SIZE // 2 + 40
mid_x = SIZE // 2
draw.line([(mid_x, 280), (mid_x, 820)], fill=DARK_BLUE, width=4)

# Left: rising bars (AI training)
lx = 120
by_base = 760
heights = [80, 130, 175, 220, 280]
labels = ["'23", "'24", "'25", "PD", "NOW"]
bar_w = 56
gap = 28
for i, h in enumerate(heights):
    x0 = lx + i * (bar_w + gap)
    y0 = by_base - h
    draw.rounded_rectangle([x0, y0, x0 + bar_w, by_base], radius=6, fill=BLUE if i >= 3 else DARK_BLUE)
    draw.text((x0 + 8, by_base + 12), labels[i], fill=GRAY, font=font_label)

draw.text((lx, 300), "AI TRAINING", fill=LIGHT_BLUE, font=font_label)
draw.rounded_rectangle([lx - 10, 330, mid_x - 40, 520], radius=12, outline=BLUE, width=2)
draw.text((lx + 16, 360), "50% staff touched", fill=WHITE, font=font_small)
draw.text((lx + 16, 400), "Often one session", fill=GRAY, font=font_small)
draw.text((lx + 16, 440), "Features > proof", fill=GRAY, font=font_small)

# Right: checklist (witnessed proof)
rx = mid_x + 50
draw.text((rx, 300), "WITNESSED PROOF", fill=BLUE, font=font_label)
draw.rounded_rectangle([rx - 10, 330, SIZE - 100, 720], radius=12, outline=BLUE, width=2, fill=PANEL)

items = [
    "In-class explanation",
    "Process before upload",
    "Pilot data before scale",
]
for i, item in enumerate(items):
    y = 380 + i * 90
    draw.ellipse([rx + 20, y, rx + 50, y + 30], outline=BLUE, width=2)
    draw.line([(rx + 26, y + 15), (rx + 38, y + 24)], fill=BLUE, width=3)
    draw.line([(rx + 38, y + 24), (rx + 48, y + 8)], fill=BLUE, width=3)
    draw.text((rx + 70, y + 2), item, fill=WHITE, font=font_small)

# Hex frame center-bottom
cx = SIZE // 2
hex_r = 95
hex_pts = []
hy = 610
for i in range(6):
    angle = math.pi / 6 + i * math.pi / 3
    hex_pts.append((cx + hex_r * math.cos(angle), hy + hex_r * math.sin(angle)))
draw.polygon(hex_pts, outline=BLUE, width=2)
draw.text((cx - 62, hy - 12), "PROOF", fill=WHITE, font=font_label)
draw.text((cx - 48, hy + 14), "PATH", fill=BLUE, font=font_label)

small = "EduHexa — eduhexa-message"
bbox4 = draw.textbbox((0, 0), small, font=font_small)
tw4 = bbox4[2] - bbox4[0]
draw.text(((SIZE - tw4) // 2, 920), small, fill=GRAY, font=font_small)

logo = Image.open(LOGO).convert("RGBA")
logo_w = int(SIZE * 0.20)
logo_h = int(logo_w * logo.height / logo.width)
logo = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
img.paste(logo, (SIZE - logo_w - 40, SIZE - logo_h - 50), logo)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG")
print(f"Saved {OUT}")
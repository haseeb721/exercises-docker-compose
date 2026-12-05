#!/usr/bin/env python3
"""Render a terminal transcript (plain text file) as a PNG that looks
like a terminal window. The text is the REAL output of commands run
on the server; this only turns it into an image.

Usage:
    python3 render_terminal.py transcript.txt screenshot.png
"""
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

FONT_PATH = "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"
FONT_SIZE = 19
MAX_COLS = 104
BG = (30, 30, 30)
FG = (232, 232, 232)
TITLE_BG = (60, 60, 60)
PAD_X = 18
PAD_Y = 14
TITLE_H = 34


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw_lines = open(src).read().splitlines()
    lines = []
    for raw in raw_lines:
        if not raw.strip():
            lines.append("")
        else:
            lines.extend(textwrap.wrap(raw, width=MAX_COLS) or [""])
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    # Measure a monospace character cell.
    bbox = font.getbbox("M")
    char_w = bbox[2] - bbox[0]
    line_h = font.getbbox("Ay")[3] - font.getbbox("Ay")[1] + 8
    width = max((len(line) for line in lines), default=10) * char_w + PAD_X * 2
    width = max(width, 700)
    height = TITLE_H + len(lines) * line_h + PAD_Y * 2
    img = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, width, TITLE_H], fill=TITLE_BG)
    draw.ellipse([14, 12, 26, 24], fill=(255, 95, 86))
    draw.ellipse([34, 12, 46, 24], fill=(255, 189, 46))
    draw.ellipse([54, 12, 66, 24], fill=(39, 201, 63))
    draw.text((80, 8), "Terminal — hsb-platform", fill=(220, 220, 220), font=font)
    y = TITLE_H + PAD_Y
    for line in lines:
        draw.text((PAD_X, y), line, fill=FG, font=font)
        y += line_h
    img.save(dst)
    print(f"saved {dst} ({width}x{height}, {len(lines)} lines)")


if __name__ == "__main__":
    main()

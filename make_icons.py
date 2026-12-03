#!/usr/bin/env python3
"""PWA icons for 夜色缝隙: dark street, warm hand lantern, teal goal spark."""
from PIL import Image, ImageDraw, ImageFilter

S = 1024
BG = (6, 10, 13, 255)
AMBER = (240, 184, 92, 255)
AMBER_HI = (255, 224, 160, 255)
AMBER_DK = (176, 120, 52, 255)
TEAL = (63, 214, 192, 255)


def symbol(scale=1.0):
    img = Image.new('RGBA', (S, S), BG)
    cx, cy = S // 2, int(S * 0.56)

    # warm pool of light behind the lantern
    glow = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gr = int(300 * scale)
    gd.ellipse((cx - gr, cy - gr, cx + gr, cy + gr), fill=(255, 196, 110, 85))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    img = Image.alpha_composite(img, glow)

    # light cone sweeping up-right
    cone = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    x0, y0 = cx - 10 * scale, cy - 150 * scale
    cd.polygon([(x0, y0), (x0 + 330 * scale, y0 - 300 * scale), (x0 + 470 * scale, y0 - 150 * scale)],
               fill=(255, 205, 125, 46))
    cone = cone.filter(ImageFilter.GaussianBlur(40))
    img = Image.alpha_composite(img, cone)

    d = ImageDraw.Draw(img)

    # handle (arc)
    hw = max(4, int(22 * scale))
    d.arc((cx - 92 * scale, cy - 262 * scale, cx + 92 * scale, cy - 74 * scale), 180, 360, fill=AMBER_DK, width=hw)

    # top cap
    capw = 108 * scale
    d.polygon([(cx - capw, cy - 96 * scale), (cx + capw, cy - 96 * scale),
               (cx + capw * 0.76, cy - 130 * scale), (cx - capw * 0.76, cy - 130 * scale)], fill=AMBER_DK)

    # lantern body
    bw = 130 * scale
    top, bot = cy - 96 * scale, cy + 190 * scale
    d.rounded_rectangle((cx - bw, top, cx + bw, bot), radius=int(34 * scale), fill=AMBER)
    # window
    m = 26 * scale
    d.rounded_rectangle((cx - bw + m, top + m, cx + bw - m, bot - m), radius=int(20 * scale), fill=AMBER_HI)
    # frame bars
    bar = max(3, int(14 * scale))
    d.line([(cx, top + m), (cx, bot - m)], fill=AMBER_DK, width=bar)
    d.line([(cx, cy + 46 * scale), (cx, bot - m)], fill=AMBER_DK, width=bar)
    d.line([(cx - bw + m, cy - 6 * scale), (cx + bw - m, cy - 6 * scale)], fill=AMBER_DK, width=bar)

    # base
    d.rounded_rectangle((cx - bw * 0.8, bot - 6 * scale, cx + bw * 0.8, bot + 34 * scale),
                        radius=int(14 * scale), fill=AMBER_DK)

    # teal goal spark, upper right
    sx, sy = cx + 250 * scale, cy - 250 * scale
    sg = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sg)
    sr = 64 * scale
    sd.ellipse((sx - sr, sy - sr, sx + sr, sy + sr), fill=(63, 214, 192, 90))
    sg = sg.filter(ImageFilter.GaussianBlur(26))
    img = Image.alpha_composite(img, sg)
    d = ImageDraw.Draw(img)
    r = 30 * scale
    d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=TEAL)
    return img


def save(img, size, path):
    img.resize((size, size), Image.LANCZOS).convert('RGB').save(path, 'PNG', optimize=True)
    print(path)


base = symbol(1.0)
save(base, 512, 'icons/icon-512.png')
save(base, 192, 'icons/icon-192.png')
save(base, 180, 'icons/apple-touch-icon-180.png')

inner = symbol(0.64)
canvas = Image.new('RGBA', (S, S), BG)
canvas.paste(inner, (0, int(S * 0.02)), inner)
save(canvas, 512, 'icons/icon-512-maskable.png')
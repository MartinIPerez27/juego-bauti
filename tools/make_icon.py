#!/usr/bin/env python3
"""Arma los íconos de la APK (apk/app/src/main/res/mipmap-*/ic_launcher.png).

  python3 tools/make_icon.py            usa apk/icon.png si existe; si no, dibuja el ícono de CHOQUE DE HÉROES y lo guarda ahí
  python3 tools/make_icon.py --redraw   vuelve a dibujar el ícono por defecto (pisa apk/icon.png)

Para poner tu propio ícono: copiá una imagen cuadrada (mejor 1024x1024) a apk/icon.png y corré apk/build.sh.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'apk', 'icon.png')
RES = os.path.join(ROOT, 'apk', 'app', 'src', 'main', 'res')
SIZES = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
INK, YELLOW, RED, BLUE, PAPER = (11, 14, 51), (255, 210, 63), (255, 61, 82), (47, 168, 255), (255, 244, 214)


def card(photo, band, w=430, h=645):
    """Una carta del juego: foto arriba, franja de color abajo y borde de tinta."""
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 44, fill=INK)
    ph = Image.open(photo).convert('RGB'); ph = ImageOps.fit(ph, (w - 30, int(h * .74) - 15), centering=(.5, .15))
    m = Image.new('L', ph.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, ph.size[0] - 1, ph.size[1] + 40), 32, fill=255)
    c.paste(ph, (15, 15), m)
    d.rounded_rectangle((15, int(h * .74), w - 16, h - 16), 30, fill=band)
    d.ellipse((38, int(h * .79), 38 + 100, int(h * .79) + 100), fill=PAPER, outline=INK, width=9)
    d.rounded_rectangle((165, int(h * .835), w - 50, int(h * .835) + 34), 12, fill=(255, 255, 255, 200))
    return c


def bolt(size, fill):
    pts = [(.62, .0), (.18, .56), (.46, .56), (.34, 1.0), (.84, .38), (.55, .38), (.78, .0)]
    return [(x * size, y * size) for x, y in pts]


def draw_default():
    N = 1024; im = Image.new('RGB', (N, N), (20, 26, 82)); d = ImageDraw.Draw(im)
    for i in range(24):  # rayos de cómic
        a0, a1 = i * 15, i * 15 + 7.5
        d.pieslice((-N, -N, 2 * N, 2 * N), a0, a1, fill=(34, 43, 138))
    d.ellipse((N / 2 - 330, N / 2 - 330, N / 2 + 330, N / 2 + 330), fill=(255, 210, 63))   # destello central
    img = os.path.join(ROOT, 'prototipo2', 'img')
    L = card(os.path.join(img, 'spider-man.webp'), BLUE).rotate(14, expand=True, resample=Image.BICUBIC)
    R = card(os.path.join(img, 'joker.webp'), RED).rotate(-14, expand=True, resample=Image.BICUBIC)
    for lay, pos in ((L, (40, 200)), (R, (N - R.width - 40, 200))):
        sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sh.putalpha(lay.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v: v // 2))
        im.paste((0, 0, 0), (pos[0] + 10, pos[1] + 16), sh.getchannel('A')); im.paste(lay, pos, lay)
    b = bolt(560, YELLOW); ox, oy = N / 2 - 280, N / 2 - 300
    bolt_pts = [(x + ox, y + oy) for x, y in b]
    d.polygon([(x + 12, y + 14) for x, y in bolt_pts], fill=(0, 0, 0))
    d.polygon(bolt_pts, fill=YELLOW, outline=INK, width=1)
    d.line(bolt_pts + [bolt_pts[0]], fill=INK, width=26, joint='curve')
    d.polygon([(x, y) for x, y in bolt_pts], fill=YELLOW)
    return im


def main():
    if '--redraw' in sys.argv or not os.path.exists(SRC):
        draw_default().save(SRC); print('ícono dibujado en', os.path.relpath(SRC, ROOT))
    im = Image.open(SRC).convert('RGB'); s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    for k, px in SIZES.items():
        out = os.path.join(RES, 'mipmap-' + k); os.makedirs(out, exist_ok=True)
        im.resize((px, px), Image.LANCZOS).save(os.path.join(out, 'ic_launcher.png'))
    print('íconos listos')


if __name__ == '__main__':
    main()

"""See the drawing library: a contact sheet of the drawings by name, each with its zero point (a red dot).

    python3 06-tools/sketch/library.py out.png car bridge "tower(190, 380)" …     (no names: every drawing there is)
"""
import inspect
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageDraw

import artist
import drawings as D

CELL, PAD = 300, 26


def one(name):
    art = eval(name if '(' in name else name + '()', {**vars(D)})
    pts = [q for l in art.lines for q in l['p']] + [q for v in art.washes if not v['soft'] for g in v['shape'] for q in g]
    x0, y0, x1, y1 = min(q[0] for q in pts), min(q[1] for q in pts), max(q[0] for q in pts), max(q[1] for q in pts)
    ox, oy, k = int(x0 - 40), int(y0 - 40), artist.K
    w, h = int((x1 - ox + 40) * k), int((y1 - oy + 40) * k)
    im = Image.new('RGBA', (w, h), (*artist.PAPER, 255))
    for i, v in enumerate(art.washes):
        pic, wx, wy = artist.paint(v, 40 + i)
        im.alpha_composite(Image.fromarray(pic, 'RGBA').crop((max(0, int((ox - wx) * k)), max(0, int((oy - wy) * k)), pic.shape[1], pic.shape[0])), (max(0, int((wx - ox) * k)), max(0, int((wy - oy) * k))))
    if art.lines:
        im.alpha_composite(Image.fromarray(artist.pencil(art.lines, 7, ox, oy, w, h), 'RGBA'))
    ImageDraw.Draw(im).ellipse([(-ox) * k - 7, (-oy) * k - 7, (-ox) * k + 7, (-oy) * k + 7], fill=(230, 30, 30, 255))
    im.thumbnail((CELL - PAD, CELL - PAD - 20))
    return name, f'{x1 - x0:.0f} x {y1 - y0:.0f}', im.convert('RGB')


if __name__ == '__main__':
    out, names = sys.argv[1], sys.argv[2:]
    if not names:
        names = [n for n, f in vars(D).items() if inspect.isfunction(f) and f.__module__ == 'drawings' and all(p.default is not p.empty for p in inspect.signature(f).parameters.values())]
    with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
        cells = list(pool.map(one, names))
    cols = 7
    page = Image.new('RGB', (cols * CELL, -(-len(cells) // cols) * CELL), artist.PAPER)
    d = ImageDraw.Draw(page)
    for i, (name, size, im) in enumerate(cells):
        x, y = i % cols * CELL, i // cols * CELL
        page.paste(im, (x + (CELL - im.width) // 2, y + 8))
        d.text((x + 8, y + CELL - 20), f'{name}  {size}', fill=(60, 50, 44))
    page.save(out)
    print(out, len(cells), 'drawings')

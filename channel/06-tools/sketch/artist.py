"""The artist of the «sketchbook» look (EP006 on): draws graphite lines and watercolour, and writes a page the studio plays.

A storyboard (03-episodes/<EP>/storyboard.py) says what is drawn, where, and on which spoken word:

    from artist import Page
    p = Page('hook', seed=1)
    p.shot('طيب', 900, 500, 1.4)                 # where the camera is from this word (x, y, zoom, turn)
    p.draw(car(), 400, 300, cue='وقفنا', d=2.0)   # a drawing: its lines in order, then its washes
    p.text('كريس جاردنر', 700, 200, 72, cue='كريس')
    p.save(out)

The four styles the owner chose, blended (their guides were read, not copied): pencil lines first and colour second, a
little off the line (tablet sketch); translucent washes with pooled edges and paper showing through (watercolour brush);
plain stick people without faces (stick-figure explainer); banners, hand lettering, fat arrows and one yellow marker for
the thing that matters (sketchnote). Everything is our own drawing.

Units are world pixels (at zoom 1 the screen is 1920 x 1080 of them). Pictures are saved at 1.5 x.
"""
import hashlib
import json
import math
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import skia
from PIL import Image
from scipy import ndimage as nd

K = 1.5                      # picture pixels per world unit
INK = (63, 52, 45)           # graphite
LIGHT = (150, 136, 122)      # construction lines
CORAL = (214, 98, 70)        # the explaining colour: arrows, underlines, crosses
YELLOW = (246, 194, 58)      # one marker: the thing that matters
PAPER = (246, 238, 223)
# watercolour pigments
RED = (204, 58, 44)
ROSE = (222, 142, 122)
OCHRE = (226, 178, 96)
SAND = (214, 190, 150)
GREEN = (128, 164, 112)
OLIVE = (146, 156, 96)
BLUE = (112, 154, 196)
NAVY = (64, 88, 130)
TEAL = (98, 164, 160)
GREY = (150, 150, 158)
DUSK = (150, 132, 172)

T = 1536
_rng = np.random.default_rng(7)


def _tile(sigma):
    a = nd.gaussian_filter(_rng.standard_normal((T, T)), sigma, mode='wrap')
    return ((a - a.mean()) / a.std()).astype(np.float32)


_TILES = {}


def noise(h, w, size, seed):
    """Smooth noise of about `size` picture pixels, mean 0 and deviation 1, cut from a repeating tile."""
    if size not in _TILES:
        _TILES[size] = _tile(size / 2.4)
    r = np.random.default_rng(seed)
    y, x = r.integers(0, T, 2)
    t = _TILES[size]
    return np.take(np.take(t, np.arange(y, y + h) % T, 0), np.arange(x, x + w) % T, 1)


def grain(h, w, y0=0, x0=0):
    """The paper's tooth, 0..1: the same everywhere on the page, so every drawing sits on one sheet."""
    if 'grain' not in _TILES:
        g = 0.72 * _tile(0.9) + 0.45 * _tile(2.2)
        lo, hi = np.percentile(g, [2, 98])
        _TILES['grain'] = np.clip((g - lo) / (hi - lo), 0, 1)
    return np.take(np.take(_TILES['grain'], np.arange(y0, y0 + h) % T, 0), np.arange(x0, x0 + w) % T, 1)


# ---------------------------------------------------------------- shapes (lists of points)
def spline(pts, step=5.0, close=False):
    """A smooth curve through the points (Catmull-Rom), as a dense line."""
    p = [tuple(map(float, q)) for q in pts]
    if len(p) < 3 and not close:
        return dense(p, step)
    q = [p[-1]] + p + p[:2] if close else [p[0]] + p + [p[-1]]
    out = []
    for i in range(1, len(q) - 2):
        a, b, c, d = (np.array(v) for v in q[i - 1:i + 3])
        n = max(2, int(math.dist(b, c) / step))
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    out.append(p[0] if close else p[-1])
    return out


def dense(pts, step=5.0, close=False):
    p = list(pts) + ([pts[0]] if close else [])
    out = []
    for a, b in zip(p, p[1:]):
        n = max(1, int(math.dist(a, b) / step))
        out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
    return out + [tuple(p[-1])]


def ellipse(cx, cy, rx, ry=None, a0=0, a1=360, step=6.0):
    ry = rx if ry is None else ry
    n = max(8, int(abs(a1 - a0) / 360 * math.pi * (rx + ry) / step))
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * t / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * t / n))) for t in range(n + 1)]


def rect(x, y, w, h):
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]


def rounded(x, y, w, h, r=18):
    c = [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)]
    out = []
    for cx, cy, a in c:
        out += ellipse(cx, cy, r, r, a, a + 90, 4)
    return out


class Art:
    """A drawing in its own coordinates: lines in the order they are drawn, and washes under them."""

    def __init__(self):
        self.lines, self.washes, self.texts = [], [], []

    def line(self, pts, w=5.0, c=INK, a=1.0, curve=False, close=False, wob=1.5, twice=True, tail=0):
        p = spline(pts, close=close) if curve else dense(pts, close=close)
        if close and tail:  # a hand closes a shape a little past its start
            p += p[1:1 + int(tail / 5)]
        self.lines.append(dict(p=p, w=w, c=c, a=a, wob=wob, twice=twice))
        return self

    def light(self, pts, w=3.0, **k):
        return self.line(pts, w=w, c=LIGHT, a=0.75, twice=False, **k)

    def coral(self, pts, w=7.0, **k):
        return self.line(pts, w=w, c=CORAL, **k)

    def wash(self, shape, c, a=0.62, dx=7, dy=6, edge=0.34, holes=(), rag=1.0, flow=(0.3, 1.0), dry=0.0, soft=False, late=False, clean=False):
        """`clean`: plain paper laid on the page (a bubble, a banner): no stains in it. `soft`: no edge, a mist of colour."""
        self.washes.append(dict(shape=[shape] if isinstance(shape[0][0], (int, float)) else shape, c=c, a=a, dx=dx, dy=dy, edge=edge, holes=list(holes), rag=rag, flow=flow, dry=dry, soft=soft, late=late, clean=clean))
        return self

    def add(self, other, x=0, y=0, s=1.0, flip=False):
        """Another drawing inside this one."""
        m = lambda q: ((-q[0] if flip else q[0]) * s + x, q[1] * s + y)
        for l in other.lines:
            self.lines.append({**l, 'p': [m(q) for q in l['p']], 'w': l['w'] * (0.55 + 0.45 * s)})
        for v in other.washes:
            self.washes.append({**v, 'shape': [[m(q) for q in g] for g in v['shape']], 'holes': [[m(q) for q in g] for g in v['holes']]})
        return self


# ---------------------------------------------------------------- pigments and pencil
def _mask(shapes, holes, h, w, ox, oy):
    s = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.kGray_8_ColorType, skia.kOpaque_AlphaType))
    c = s.getCanvas()
    c.clear(skia.ColorBLACK)
    for group, col in ((shapes, skia.ColorWHITE), (holes, skia.ColorBLACK)):
        for g in group:
            path = skia.Path()
            path.addPoly([skia.Point((x - ox) * K, (y - oy) * K) for x, y in g], True)
            c.drawPath(path, skia.Paint(Color=col, AntiAlias=True))
    return np.array(s.makeImageSnapshot().toarray(colorType=skia.kGray_8_ColorType)).reshape(h, w).astype(np.float32) / 255


def paint(v, seed):
    """One wash → (picture RGBA, x, y): a ragged edge, pigment pooled along it, blooms, and the paper's tooth in it."""
    xs = [q[0] for g in v['shape'] for q in g]
    ys = [q[1] for g in v['shape'] for q in g]
    pad = 34
    ox, oy = math.floor(min(xs) - pad), math.floor(min(ys) - pad)
    w, h = int((max(xs) - ox + pad) * K), int((max(ys) - oy + pad) * K)
    m = _mask(v['shape'], v['holes'], h, w, ox, oy)
    inside = m > 0.5
    sd = (nd.distance_transform_edt(inside) - nd.distance_transform_edt(~inside)) / K
    rag = v['rag']
    sd = sd + rag * (5.2 * noise(h, w, 90, seed) + 2.4 * noise(h, w, 26, seed + 1) + 0.8 * noise(h, w, 7, seed + 2))
    shape = np.clip((sd + (6 if v['soft'] else 0.8)) / (26 if v['soft'] else 2.2), 0, 1)
    shape = shape * shape * (3 - 2 * shape)
    pool = np.exp(-np.clip(sd, 0, None) / 6.5) * v['edge'] * (0.62 + 0.38 * np.clip(noise(h, w, 120, seed + 3), -1, 1.4)) * (0 if v['soft'] else 1)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    fx, fy = v['flow']
    n = math.hypot(fx, fy) or 1
    along = ((xx / max(w, 1) - 0.5) * fx + (yy / max(h, 1) - 0.5) * fy) / n
    tooth = grain(h, w, int(oy * K) % T, int(ox * K) % T)
    dens = v['a'] * (1 + 0.20 * np.clip(noise(h, w, 260, seed + 4), -1.6, 1.6) + 0.10 * noise(h, w, 60, seed + 5) + 0.42 * along)
    r = np.random.default_rng(seed + 6)
    if v['clean']:
        dens = v['a'] * (1 + 0.03 * noise(h, w, 260, seed + 4))
    for _ in range(0 if v['clean'] else max(0, int(w * h / 260000)) + (1 if w * h > 90000 else 0)):   # back-runs: a drop spread while it dried
        cx, cy, rad = r.uniform(0.15, 0.85) * w, r.uniform(0.15, 0.85) * h, r.uniform(0.10, 0.22) * min(w, h) + 20
        d = np.hypot(xx - cx, yy - cy) + 0.16 * rad * noise(h, w, 60, seed + 7)
        dens += v['a'] * (0.26 * np.exp(-((d - rad) / (0.07 * rad + 3)) ** 2) - 0.24 * np.clip(1 - d / rad, 0, 1) ** 0.6)
    dens = dens + pool - 0.16 * v['a'] * (tooth - 0.45)
    if v['dry']:  # flying white: the brush runs dry and skips over the paper
        ang = r.uniform(-0.12, 0.12)
        streak = nd.gaussian_filter1d(np.random.default_rng(seed + 8).standard_normal((h, w)).astype(np.float32), 90 * K, axis=1, mode='wrap')
        streak = nd.rotate(streak / streak.std(), math.degrees(ang), reshape=False, mode='wrap', order=1)
        edge_x = np.clip(np.abs(xx / w - 0.5) * 2, 0, 1)
        gone = np.clip((streak + 1.7 * tooth - 2.6 + 2.4 * v['dry'] * edge_x ** 2.2) * 1.4, 0, 1)
        shape = shape * (1 - gone * 0.92)
    a = np.clip(shape * np.clip(dens, 0, 0.96), 0, 1)
    c = np.array(v['c'], np.float32)
    deep = np.clip(dens - v['a'], -0.3, 0.6)[..., None]
    rgb = np.clip(c * (1 - 0.42 * deep) + 6 * noise(h, w, 260, seed + 9)[..., None], 0, 255)
    return np.dstack([rgb, a * 255]).astype(np.uint8), ox + v['dx'], oy + v['dy']


def pencil(lines, seed, ox, oy, w, h):
    """The lines of a drawing in graphite: pressure, a small wobble, a lighter second pass, broken by the paper's tooth."""
    layers = {}
    r = np.random.default_rng(seed)
    for l in lines:
        for go in range(2 if l['twice'] else 1):
            p = np.array(l['p'], np.float32)
            n = len(p)
            if n < 2:
                continue
            t = np.gradient(p, axis=0)
            nrm = np.stack([-t[:, 1], t[:, 0]], 1) / np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-4)[:, None]
            slow = np.convolve(r.standard_normal(n + 60), np.hanning(41) / np.sqrt((np.hanning(41) ** 2).sum()), 'same')[30:30 + n]
            fast = np.convolve(r.standard_normal(n + 20), np.hanning(9) / np.sqrt((np.hanning(9) ** 2).sum()), 'same')[10:10 + n]
            amp = l['wob'] * (1.5 if go else 1.0)
            off = amp * (slow + 0.25 * fast) + (r.uniform(-1.6, 1.6) if go else 0)
            p = p + nrm * off[:, None]
            ends = np.minimum(np.arange(n), np.arange(n)[::-1]) * 5 / 26.0
            press = (0.62 + 0.38 * np.clip(ends, 0, 1)) * (0.90 + 0.10 * np.convolve(r.standard_normal(n + 40), np.hanning(27) / 3.6, 'same')[20:20 + n])
            key = (l['c'], round(l['a'] * (0.55 if go else 1.0), 2))
            if key not in layers:
                s = skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.kGray_8_ColorType, skia.kOpaque_AlphaType))
                s.getCanvas().clear(skia.ColorBLACK)
                layers[key] = s
            c = layers[key].getCanvas()
            width = l['w'] * (0.6 if go else 1.0) * K
            for i in range(n - 1):
                g = int(255 * min(1, max(0.35, press[i])))
                c.drawLine((p[i, 0] - ox) * K, (p[i, 1] - oy) * K, (p[i + 1, 0] - ox) * K, (p[i + 1, 1] - oy) * K,
                           skia.Paint(Color=skia.Color(g, g, g), AntiAlias=True, StrokeWidth=max(1.2, width * float(np.clip(press[i], 0.5, 1.15))), StrokeCap=skia.Paint.kRound_Cap, Style=skia.Paint.kStroke_Style, BlendMode=skia.BlendMode.kLighten))
    tooth = grain(h, w, int(oy * K) % T, int(ox * K) % T)
    rgb, alpha = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
    for (col, a), s in layers.items():
        cov = np.array(s.makeImageSnapshot().toarray(colorType=skia.kGray_8_ColorType)).reshape(h, w).astype(np.float32) / 255
        o = np.clip((cov * 0.95 - tooth * 0.62 + 0.24) * 1.9, 0, 1) * np.clip(cov * 3, 0, 1) * a * 0.94
        out = o + alpha * (1 - o)
        rgb = (np.array(col, np.float32) * o[..., None] + rgb * (alpha * (1 - o))[..., None]) / np.maximum(out, 1e-4)[..., None]
        alpha = out
    return np.dstack([rgb, alpha * 255]).astype(np.uint8)


def path_d(p, every=4):
    q = p[::every] + ([p[-1]] if (len(p) - 1) % every else [])
    return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in q)


class Page:
    """One page of the notebook = one scene: drawings, words, people and the camera's stops, each on a spoken word."""

    def __init__(self, scene, seed=1):
        self.scene, self.seed, self.items, self.shots, self.pics, self.hands = scene, seed * 1000, [], [], {}, {}
        self.night, self.note = None, None  # the lamp for a dark teaser; the scrap of paper in the corner (SketchPage.tsx)

    def shot(self, cue, x, y, z=1.0, r=0.0, d=1.0, dt=0.0, drift=1.0):
        """From this word the camera moves (in d seconds) to look at (x, y), zoom z, turned r degrees."""
        self.shots.append(dict(cue=cue, x=x, y=y, z=z, r=r, d=d, dt=dt, drift=drift))
        return self

    def draw(self, art, x, y, cue=None, d=0.8, s=1.0, dt=0.0, flip=False, until=None, wash_cue=None, wash_dt=None, wash_d=0.9, frm=(0.2, 0.9), z=2, name=None, **fx):
        """A drawing at (x, y): its lines appear in d seconds from the word `cue`, then its washes spread."""
        a = Art().add(art, 0, 0, s, flip) if (s != 1 or flip) else art
        item = dict(k='art', x=x, y=y, cue=cue, dt=dt, d=d, until=until, z=z, name=name or f'{self.scene}-{len(self.items)}', **fx)
        # a drawing is named after what is in it, so it is painted once and kept; the same one again gets one of three hands
        what = hashlib.sha1(repr((a.lines, a.washes)).encode()).hexdigest()[:12]
        hand = self.hands[what] = (self.hands.get(what, -1) + 1) % 3
        seed = self.seed + int(what[:5], 16) % 90000 + 1000 * hand
        what = f'{self.scene}-{what}{"abc"[hand]}'
        if a.lines:
            pts = [q for l in a.lines for q in l['p']]
            pad = 14
            ox, oy = math.floor(min(q[0] for q in pts) - pad), math.floor(min(q[1] for q in pts) - pad)
            w, h = int((max(q[0] for q in pts) - ox + pad) * K), int((max(q[1] for q in pts) - oy + pad) * K)
            self.pics[f'{what}-l.png'] = ('pencil', (a.lines, seed, ox, oy, w, h))
            item['line'] = dict(f=f'{what}-l.png', x=ox, y=oy, w=w / K, h=h / K)
            total = sum(math.sqrt(sum(math.dist(p, q) for p, q in zip(l['p'], l['p'][1:])) + 20) for l in a.lines)
            at = 0
            item['strokes'] = []
            for l in a.lines:
                span = math.sqrt(sum(math.dist(p, q) for p, q in zip(l['p'], l['p'][1:])) + 20) / total
                item['strokes'].append(dict(d=path_d([(px - ox, py - oy) for px, py in l['p']]), w=round(l['w'] * 2.6 + 10), a=round(at, 4), b=round(min(1, at + span * 1.25), 4)))
                at += span
        item['washes'] = []
        for i, v in enumerate(a.washes):
            self.pics[f'{what}-{i}.webp'] = ('paint', (v, seed + 3 + i))
            item['washes'].append(dict(f=f'{what}-{i}.webp', i=i, late=v['late']))
        item.update(washCue=wash_cue, washDt=wash_dt, washD=wash_d, frm=list(frm))
        self.items.append(item)
        return item

    def text(self, text, x, y, size=64, cue=None, d=None, font='hand', w=700, c=INK, mark=None, under=False, until=None, align='center', width=None, dt=0.0, rot=0.0, en=False, z=5, halo=True, lh=1.35, **fx):
        """Hand lettering, written on its word. `mark`: the words under the yellow marker."""
        self.items.append(dict(k='text', text=text, x=x, y=y, size=size, cue=cue, d=d or max(0.35, len(text) * 0.045), font=font, weight=w, c='rgb(%d,%d,%d)' % c, mark=mark, under=under, until=until, align=align, width=width, dt=dt, rot=rot, en=en, z=z, halo=halo, lh=lh, **fx))
        return self

    def person(self, x, y, h=300, cue=None, poses=(), c=None, until=None, z=3, d=0.45, flip=False, tone=None, dt=0.0, name=None, cloak=None, **fx):
        """A stick person standing at (x, y), h tall. poses = [(cue, pose, dx) …]: what the body does from each word.
        `cloak`: a woman or a girl, in a long dress (colour c) and a scarf (this colour)."""
        self.items.append(dict(k='person', x=x, y=y, h=h, cue=cue, poses=[dict(cue=q[0], pose=q[1], dx=q[2] if len(q) > 2 else 0, dt=q[3] if len(q) > 3 else 0) for q in poses], c=('rgb(%d,%d,%d)' % c) if c else None, until=until, z=z, d=d, flip=flip, tone=tone, dt=dt, name=name, cloak=('rgb(%d,%d,%d)' % cloak) if cloak else None, **fx))
        return self

    def item(self, k, **o):
        self.items.append(dict(k=k, **o))
        return self

    def save(self, out):
        save_all([self], out)


def _picture(job):
    """Paint one picture into its file: (file, where its corner is on the page, its size)."""
    out, name, (kind, data) = job
    if kind == 'pencil':
        im = Image.fromarray(pencil(*data), 'RGBA')
        im.quantize(96, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(os.path.join(out, name), optimize=True)
        return name, [data[2], data[3], im.width / K, im.height / K]
    arr, x, y = paint(*data)
    Image.fromarray(arr, 'RGBA').save(os.path.join(out, name), quality=88, method=4)
    return name, [x, y, arr.shape[1] / K, arr.shape[0] / K]


def save_all(pages, out):
    """Write the pages: only pictures that are new since the last time are painted, four at a time."""
    os.makedirs(out, exist_ok=True)
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    engine = hashlib.sha1((src[:src.index('class Page:')]).encode()).hexdigest()[:12]
    kept, jobs = {}, []
    for p in pages:
        f = os.path.join(out, f'{p.scene}.pics.json')
        old = json.load(open(f)) if os.path.exists(f) else {}
        old = old.get('at', {}) if old.get('engine') == engine else {}
        kept[p.scene] = {n: old[n] for n in p.pics if n in old and os.path.exists(os.path.join(out, n))}
        jobs += [(out, n, job) for n, job in p.pics.items() if n not in kept[p.scene]]
    jobs.sort(key=lambda j: -len(repr(j[2])[:200000]))
    if len(jobs) > 6:
        with ProcessPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
            new = dict(pool.map(_picture, jobs, chunksize=2))
    else:
        new = dict(map(_picture, jobs))
    for p in pages:
        at = {**kept[p.scene], **{n: new[n] for n in p.pics if n in new}}
        json.dump(dict(engine=engine, at=at), open(os.path.join(out, f'{p.scene}.pics.json'), 'w'))
        for it in p.items:
            for w in it.get('washes', []):
                w.update(zip('xywh', at[w['f']]))
            if 'until_dt' in it:
                it['untilDt'] = it.pop('until_dt')
        if p.note and 'until_dt' in p.note:
            p.note['untilDt'] = p.note.pop('until_dt')
        json.dump(dict(scene=p.scene, items=p.items, shots=p.shots, night=p.night, note=p.note), open(os.path.join(out, f'{p.scene}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        for n in os.listdir(out):  # pictures of this page that nothing uses any more
            if n.startswith(f'{p.scene}-') and n.endswith(('.png', '.webp')) and n not in p.pics:
                os.remove(os.path.join(out, n))
        print(f'  {p.scene}: {len(p.items)} drawings and words, {len(p.shots)} camera stops, {len(p.pics)} pictures, {sum(n in new for n in p.pics)} of them new')


# ---------------------------------------------------------------- the sheet of paper, once for the channel
def paper(out):
    """paper.jpg: warm cream cotton paper that repeats without a seam; tooth.png: the grain that breaks every mark."""
    os.makedirs(out, exist_ok=True)
    n = 1536
    base = np.ones((n, n, 3), np.float32) * np.array(PAPER, np.float32)
    big = nd.gaussian_filter(np.random.default_rng(3).standard_normal((n, n)), 170, mode='wrap')
    mid = nd.gaussian_filter(np.random.default_rng(4).standard_normal((n, n)), 38, mode='wrap')
    v = 2.6 * big / big.std() + 1.5 * mid / mid.std() + 5.0 * (0.5 - grain(n, n))
    base += v[..., None] * np.array([1.0, 1.02, 1.15])
    s = skia.Surface(n, n)
    c = s.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    r = np.random.default_rng(5)
    for _ in range(420):  # short curved fibres
        x, y, a, l, b = r.uniform(0, n), r.uniform(0, n), r.uniform(0, 2 * math.pi), r.uniform(14, 46), r.uniform(-9, 9)
        for sx in (-n, 0, n):
            for sy in (-n, 0, n):
                p = skia.Path()
                p.moveTo(x + sx, y + sy)
                p.quadTo(x + sx + math.cos(a) * l / 2 - math.sin(a) * b, y + sy + math.sin(a) * l / 2 + math.cos(a) * b, x + sx + math.cos(a) * l, y + sy + math.sin(a) * l)
                c.drawPath(p, skia.Paint(Color=skia.Color(140, 116, 84, int(r.uniform(14, 42))), AntiAlias=True, StrokeWidth=float(r.uniform(0.7, 1.4)), Style=skia.Paint.kStroke_Style))
    f = np.array(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32)
    al = f[..., 3:] / 255
    base = base * (1 - al) + np.array([140, 116, 84], np.float32) * al
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(os.path.join(out, 'paper.jpg'), quality=90)
    g = grain(n, n)
    a = np.clip((g - 0.56) * 1.5, 0, 0.42)
    Image.fromarray(np.dstack([np.full((n, n), PAPER[i], np.uint8) for i in range(3)] + [(a * 255).astype(np.uint8)]), 'RGBA').save(os.path.join(out, 'tooth.png'), optimize=True)
    for name, col in (('marker', YELLOW), ('marker-coral', CORAL)):  # one swipe of a broad marker, stretched under a word
        w, h = 900, 170
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        streak = nd.gaussian_filter1d(np.random.default_rng(9).standard_normal((h, w)).astype(np.float32), 140, axis=1, mode='wrap')
        streak /= streak.std()
        d = np.minimum(np.minimum(yy - 16 - 7 * np.sin(xx / 210 + 1), h - 16 - yy + 6 * np.sin(xx / 170)), np.minimum(xx - 14, w - 14 - xx) * 0.8 + 6 * noise(h, w, 26, 5))
        o = np.clip((d + 3 * noise(h, w, 26, 6)) / 3.0, 0, 1) * np.clip(0.80 + 0.10 * streak + 0.16 * np.exp(-np.clip(d, 0, None) / 5), 0, 1)
        Image.fromarray(np.dstack([np.full((h, w), col[i], np.uint8) for i in range(3)] + [(o * 235).astype(np.uint8)]), 'RGBA').save(os.path.join(out, f'{name}.webp'), quality=90)


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    paper(os.path.join(here, '..', '..', '03-episodes', '_assets', 'sketch'))
    print('paper, tooth and markers written')

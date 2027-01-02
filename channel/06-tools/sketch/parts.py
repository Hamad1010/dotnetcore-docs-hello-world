"""The parts that come back in every «sketchbook» episode, on top of artist.py and drawings.py: a page cut into cells (one
beat of the story each, in screen coordinates), doors that open, people who say a line, evidence cards, names in two
languages, the «وش لو…؟» fork. Used by 03-episodes/<EP>/storyboard.py (EP006 is the example)."""
from artist import BLUE, CORAL, DUSK, GREEN, INK, NAVY, OCHRE, PAPER, ROSE, SAND, TEAL, YELLOW, Page
import drawings as D

PALE = 'rgb(158,146,133)'   # people in the background
ASK = (255, 222, 122)       # the question: the one yellow thread of the season's first episode
CREAM = (252, 247, 236)
WHITE = (250, 246, 236)     # chalk


class Cell:
    """One beat: its own coordinates, (0, 0) in the middle of the screen; at zoom 1 it is 1920 x 1080. The channel's name
    covers the top right corner (x > 300, y < -390), captions the last 90 px: keep words out of both."""

    def __init__(self, page, x, y):
        self.p, self.x, self.y = page, x, y

    def shot(self, cue, x=0, y=0, z=1.0, r=0.0, **k):
        self.p.shot(cue, self.x + x, self.y + y, z, r, **k)
        return self

    def draw(self, art, x, y, cue=None, **k):
        return self.p.draw(art, self.x + x, self.y + y, cue, **k)

    def text(self, text, x, y, size=64, cue=None, **k):
        self.p.text(text, self.x + x, self.y + y, size, cue, **k)
        return self

    def person(self, x, y, h=300, cue=None, **k):
        self.p.person(self.x + x, self.y + y, h, cue, **k)
        return self

    # ------------------------------------------------------------ small things, placed by their centre
    def cross(self, x, y, w=200, h=150, cue=None, d=0.35, z=8, **k):
        return self.draw(D.cross(w, h), x - w / 2, y - h / 2, cue, d=d, z=z, **k)

    def ring(self, x, y, w=300, h=180, cue=None, d=0.45, z=8, **k):
        return self.draw(D.ring(w, h), x - w / 2, y - h / 2, cue, d=d, z=z, **k)

    def ticks(self, x, y, cue=None, r=70, n=7, d=0.3, a0=-150, a1=-30, l=34, c=CORAL, **k):
        return self.draw(D.ticks(r, n, a0, a1, l, c), x, y, cue, d=d, z=k.pop('z', 6), sound='none', **k)

    def ground(self, x0, x1, y, cue=None, c=SAND, h=26, **k):
        return self.draw(D.ground(x1 - x0, c, h), x0, y + 4, cue, d=k.pop('d', 0.35), wash_d=0.6, z=k.pop('z', 1), **k)

    def blob(self, x, y, w, h, c=OCHRE, a=0.26, cue=None, **k):
        """A soft wash behind the beat."""
        return self.draw(D.blob(w, h, c, a), x - w / 2, y - h / 2, cue, d=0, wash_d=k.pop('wash_d', 0.9), z=0, sound='none', **k)

    def bubble(self, x, y, w=300, h=150, cue=None, tail='left', c=None, dash=False, d=0.35, z=4, **k):
        return self.draw(D.bubble(w, h, tail, c, dash), x - w / 2, y - h / 2, cue, d=d, wash_d=0.3, z=z, **k)

    def says(self, text, x, y, w, h, cue, size=56, tail='left', c=None, dt=0.0, word=None, d=None, until=None, until_dt=0.0, mark=None, font='hand', ink=INK, z=4, lh=1.3, pop=False, moves=None, rot=0.0):
        """A line in a speech bubble: the bubble a moment before its words. `word`: the cue of the words, when it is later."""
        fx = dict(until=until, until_dt=until_dt) if until else {}
        if moves:
            fx['moves'] = moves
        self.bubble(x, y, w, h, cue, tail, c, dt=dt - 0.12, z=z, pop=pop, **fx)
        self.text(text, x, y - size * 0.06, size, word or cue, dt=0.0 if word else dt + 0.05, d=d or max(0.3, len(text) * 0.04), z=z + 1, halo=False, mark=mark, font=font, c=ink, lh=lh, rot=rot, **fx)
        return self

    def line(self, text, sx, head, cue, size=64, side='left', w=None, h=None, c=None, **k):
        """Someone at sx whose head tops out at y = head says a line; the bubble goes to their left or right."""
        rows = text.split('\n')
        w = w or max(len(r) for r in rows) * size * 0.54 + 100
        h = h or len(rows) * size * 1.32 + 76
        return self.says(text, sx - w * 0.34 if side == 'left' else sx + w * 0.34, head - h / 2 - 34, w, h, cue, size, 'right' if side == 'left' else 'left', c, **k)

    def q(self, x, y, cue, s=1.0, dt=0.0, tail='left', until=None, until_dt=0.0, z=5, **k):
        """The yellow question bubble."""
        fx = dict(until=until, until_dt=until_dt) if until else {}
        self.bubble(x, y, 210 * s, 156 * s, cue, tail, ASK, dt=dt, pop=True, z=z, **fx, **k)
        self.text('؟', x, y - 6 * s, 118 * s, cue, dt=dt + 0.18, d=0.2, halo=False, z=z + 1, **fx, **k)
        return self

    def names(self, ar, en, x, y, cue, en_cue=None, size=84, en_size=None, dt=0.0, en_dt=0.35, mark=None, until=None, gap=1.16, **k):
        """A name in Arabic and, under it, in its own letters."""
        fx = dict(until=until) if until else {}
        self.text(ar, x, y, size, cue, dt=dt, mark=mark, **fx, **k)
        self.text(en, x, y + size * gap, en_size or size * 0.68, en_cue or cue, dt=en_dt if en_cue is None else 0.0, font='latin', en=True, **fx, **k)
        return self

    def card(self, x, y, w, h, cue=None, c=CREAM, d=0.4, z=3, **k):
        return self.draw(D.box(w, h, c), x - w / 2, y - h / 2, cue, d=d, wash_d=0.35, z=z, **k)

    def label(self, text, x, y, cue, size=58, c=INK, w=None, **k):
        """Words on a small paper banner."""
        ww = w or len(text) * size * 0.50 + 90
        self.draw(D.ribbon(ww, size * 1.75), x - ww / 2, y - size * 0.87, cue, d=0.4, wash_d=0.3, z=4, **{q: v for q, v in k.items() if q in ('dt', 'until', 'until_dt')})
        self.text(text, x, y - 2, size, cue, d=0.45, halo=False, c=c, z=5, **{**k, 'dt': k.get('dt', 0) + 0.12})
        return self

    def crowd(self, xs, y, h, cue, dt=0.0, step=0.08, tone=PALE, poses=None, **k):
        for i, x in enumerate(xs):
            self.person(x, y + 10 * (i % 2), h * (1 - 0.03 * (i % 2)), cue, dt=dt + step * i, tone=tone, poses=(poses(i) if callable(poses) else poses) or [(None, 'stand')], **k)
        return self

    def door(self, x, y, w, h, c, steps, number=None, cue=None, dt=0.0, d=0.7, glow=True, hinge='right', z=2, until=None, until_dt=0.0, nsize=64):
        """A door that can open: (x, y) is the middle of its top. steps = [dict(cue, to, dt, d)…], 1 open, 0 shut."""
        x0 = x - w / 2
        fx = dict(until=until, until_dt=until_dt) if until else {}
        if glow and steps:
            self.draw(D.light(w, h), x0, y, steps[0].get('cue'), dt=steps[0].get('dt', 0) + 0.05, d=0, wash_d=0.7, z=z - 1, frm=(0.5, 0.7), sound='none', **fx)
        self.draw(D.doorframe(w, h), x0, y, cue, dt=dt, d=d * 0.6, wash_d=0.5, z=z, **fx)
        self.draw(D.door(w, h, c), x0, y, cue, dt=dt + d * 0.3, d=d * 0.8, wash_d=0.5, z=z + 1, sound='none', swing=dict(hinge=hinge, w=w, h=h, angle=74, steps=steps or [dict(cue=cue, dt=600, to=0)]), **fx)
        if number:
            self.text(str(number), x, y - nsize * 1.15, nsize, cue, dt=dt + d * 0.6, d=0.2, **fx)
        return self

    def spinning(self, x, y, r, cue, end, turns=2, face=True, dt=0.0, until=None, c=CORAL):
        """A clock whose hand turns between two words."""
        fx = dict(until=until) if until else {}
        if face:
            self.draw(D.clockface(r), x, y, cue, dt=dt - 0.3, d=0.35, wash_d=0.3, z=4, **fx)
        self.draw(D.hand(r * 0.62, max(6, r * 0.09), c), x, y, cue, dt=dt, d=0.1, z=5, spin=dict(cue=cue, end=end, turns=turns), sound='none', **fx)
        return self

    def study(self, x, y, year, uni, en, cue, uni_cue, n=None, n_cue=None, w=620, h=330):
        """The evidence: an index card with the year, the university in two languages and how many people."""
        self.card(x, y, w, h, cue, d=0.5)
        self.draw(D.magnifier(46), x - w / 2 + 8, y + h / 2 - 26, uni_cue, dt=0.3, d=0.4, wash_d=0.3, z=6)
        self.text(year, x + w / 2 - 118, y - h / 2 + 62, 76, cue, dt=0.15, d=0.35, c=CORAL, halo=False, en=True)
        self.draw(D.underline(w - 90), x - w / 2 + 45, y - h / 2 + 112, cue, dt=0.3, d=0.3, z=4)
        self.text(uni, x, y + 18, 62, uni_cue, d=0.6, halo=False)
        self.text(en, x, y + 96, 46, uni_cue, dt=0.45, d=0.5, font='latin', en=True, halo=False)
        if n:
            self.text(n, x - w / 2 + 160, y - h / 2 + 62, 46, n_cue or uni_cue, dt=0.0, d=0.4, font='note', halo=False)
        return self


def cells(page, n, per_row=6, w=2300, h=1560, x0=0, y0=0):
    """n cells laid like a path through the notebook: right to left, down a row, back to the right, down…"""
    out = []
    for i in range(n):
        row, k = divmod(i, per_row)
        col = k if row % 2 == 0 else per_row - 1 - k
        out.append(Cell(page, x0 - col * w, y0 + row * h))
    return out

"""The drawings of the «sketchbook» look, each in its own coordinates (its ground line or centre is easy to place).
Lines come in the order a hand would draw them. All of them are ours: no brand's logo, no traced picture."""
import math

from artist import (Art, BLUE, CORAL, DUSK, GREEN, GREY, INK, LIGHT, NAVY, OCHRE, OLIVE, RED, ROSE, SAND, TEAL, YELLOW,
                    dense, ellipse, rect, rounded, spline)

DARK = (70, 74, 92)


def car(driver_door=False):
    """A low red sports car of the early 1980s seen from the side, nose to the left: 900 wide, wheels on y = 290."""
    top = spline([(40, 232), (20, 208), (34, 184), (120, 160), (232, 140), (300, 130), (346, 98), (398, 68), (452, 56), (524, 56),
                  (590, 80), (668, 112), (770, 122), (866, 128), (886, 146), (888, 204), (874, 232)])
    rear, front = ellipse(706, 238, 72, 72, 0, -180), ellipse(196, 238, 68, 68, 0, -180)
    under = [(874, 234), (778, 240)] + rear + [(634, 242), (264, 246)] + front + [(128, 240), (40, 232)]
    a = Art()
    a.line(top, w=6)
    a.line(under, w=6)
    glass = spline([(322, 131), (396, 84), (452, 72), (516, 73), (586, 108), (566, 130)]) + [(322, 131)]
    a.line(glass, w=4)
    a.line([(498, 73), (508, 131)], w=4)
    a.line([(330, 134), (324, 228)], w=3.5).line([(510, 132), (520, 230)], w=3.5)
    a.line(spline([(52, 196), (320, 176), (640, 170), (884, 172)]), w=3, a=0.75)
    for i in range(4):
        a.line([(536 + 5 * i, 184 + 11 * i), (628 - 6 * i, 184 + 11 * i)], w=3, a=0.8, twice=False)
    a.line([(462, 152), (490, 152)], w=4, twice=False)
    a.line(spline([(50, 178), (84, 168), (112, 166)]), w=3.5, twice=False)
    a.line([(868, 148), (886, 149)], w=4, twice=False)
    for cx in (196, 706):
        a.line(ellipse(cx, 240, 52), w=6)
        a.line(ellipse(cx, 240, 33), w=3.5, twice=False)
        for k in range(5):
            t = math.radians(72 * k - 90)
            a.line([(cx + 8 * math.cos(t), 240 + 8 * math.sin(t)), (cx + 31 * math.cos(t), 240 + 31 * math.sin(t))], w=3, twice=False, a=0.8)
    body = top + under[1:]
    shine = spline([(150, 164), (250, 146), (300, 140), (300, 146), (240, 156), (160, 172)])
    a.wash([ellipse(456, 296, 450, 13)], GREY, a=0.42, dx=0, dy=0, edge=0.1)
    a.wash([body], RED, a=0.80, holes=[glass, shine, ellipse(196, 240, 56), ellipse(706, 240, 56)], edge=0.30, flow=(0.2, 1))
    a.wash([spline([(60, 206), (320, 192), (880, 190), (874, 232), (640, 236), (268, 240), (60, 230)], close=True)], (150, 34, 34), a=0.34, edge=0.1, holes=[ellipse(196, 240, 58), ellipse(706, 240, 58)])
    a.wash([glass], (110, 140, 168), a=0.46, dx=4, dy=3, edge=0.25)
    for cx in (196, 706):
        a.wash([ellipse(cx, 240, 51)], DARK, a=0.72, dx=3, dy=3, holes=[ellipse(cx, 240, 32)], edge=0.2)
    return a


def bridge():
    """A long red-orange suspension bridge over a bay, with hills: 1500 wide, the water line at y = 560."""
    a = Art()
    hills = spline([(-60, 470), (60, 400), (190, 350), (330, 390), (470, 430), (640, 452)])
    far = spline([(860, 455), (1010, 400), (1160, 372), (1310, 338), (1440, 380), (1580, 440)])
    a.light(hills, w=3.5).light(far, w=3.5)
    deck = [(40, 430), (1480, 430)]
    a.line(deck, w=6).line([(40, 446), (1480, 446)], w=4)
    for x in (430, 1090):
        a.line([(x - 26, 566), (x - 18, 96), (x - 18, 84), (x + 18, 84), (x + 18, 96), (x + 26, 566)], w=6)
        for y in (128, 200, 280, 362):
            a.line([(x - 19, y), (x + 19, y)], w=4, twice=False)
        a.line([(x - 40, 566), (x + 40, 566)], w=5)
    cable = lambda x0, y0, x1, y1, sag: [(x0 + (x1 - x0) * t / 40, y0 + (y1 - y0) * t / 40 + sag * 4 * (t / 40) * (1 - t / 40)) for t in range(41)]
    main = cable(448, 88, 1072, 88, 300)
    left, right = cable(40, 418, 412, 88, 60), cable(1108, 88, 1480, 418, 60)
    for c in (left, main, right):
        a.line(c, w=4.5)
    for c in (left, main, right):
        for x, y in c[2:-2:3]:
            if y < 424:
                a.line([(x, y), (x, 430)], w=2.4, a=0.65, twice=False)
    for y, x0, x1 in ((610, 180, 420), (634, 560, 820), (604, 900, 1040), (650, 1120, 1390)):
        a.line(spline([(x0, y), ((2 * x0 + x1) / 3, y - 8), ((x0 + 2 * x1) / 3, y + 6), (x1, y)]), w=3, a=0.6, twice=False)
    sky = spline([(120, 330), (300, 150), (620, 70), (980, 60), (1300, 150), (1450, 300), (1200, 390), (700, 400), (300, 400)], close=True)
    a.wash([sky], (188, 206, 220), a=0.42, dx=0, dy=0, soft=True, edge=0)
    a.wash([[*spline([(300, 300), (620, 250), (1000, 252), (1320, 320)]), (1320, 380), (300, 380)]], (240, 200, 160), a=0.36, dx=0, dy=0, soft=True, edge=0)
    a.wash([[*hills, (640, 500), (-60, 500)]], OLIVE, a=0.62, dry=0.3)
    a.wash([[*far, (1580, 500), (860, 500)]], (132, 158, 150), a=0.55, dry=0.3)
    a.wash([[(-40, 506), (1560, 500), (1500, 690), (900, 706), (300, 694), (30, 664)]], BLUE, a=0.60, dx=0, dy=4, dry=0.75, flow=(0, -1))
    a.wash([rect(x - 24, 84, 48, 482) for x in (430, 1090)] + [rect(40, 424, 1440, 24)], (208, 112, 84), a=0.62, dx=6, dy=4)
    return a


def hospital():
    """A hospital front, 760 wide, on y = 560; the sign's words are lettering, added by the page."""
    a = Art()
    a.line(rect(60, 120, 640, 440), w=6, close=True)
    a.line([(40, 120), (720, 120), (700, 92), (60, 92), (40, 120)], w=5)
    a.line(rect(250, 20, 260, 84), w=5, close=True)
    for y in (170, 290):
        for x in (104, 214, 466, 576):
            a.line(rect(x, y, 78, 76), w=4, close=True, twice=False)
            a.line([(x + 39, y), (x + 39, y + 76)], w=2.6, twice=False, a=0.7)
    a.line(rect(318, 372, 124, 188), w=5, close=True).line([(380, 374), (380, 560)], w=4)
    a.line([(286, 372), (474, 372), (456, 344), (304, 344), (286, 372)], w=4.5)
    a.line([(366, 470), (366, 492)], w=4, twice=False).line([(394, 470), (394, 492)], w=4, twice=False)
    a.line([(-10, 562), (780, 562)], w=5)
    plus = [(364, 178), (396, 178), (396, 206), (424, 206), (424, 238), (396, 238), (396, 266), (364, 266), (364, 238), (336, 238), (336, 206), (364, 206)]
    a.line(plus, w=4.5, close=True)
    a.wash([rect(60, 120, 640, 440)], (232, 214, 184), a=0.60, holes=[rect(x, y, 78, 76) for y in (170, 290) for x in (104, 214, 466, 576)] + [plus, rect(318, 372, 124, 188)])
    a.wash([rect(520, 120, 180, 440)], (170, 150, 130), a=0.22, edge=0.1)
    a.wash([rect(x, y, 78, 76) for y in (170, 290) for x in (104, 214, 466, 576)], BLUE, a=0.48, dx=4, dy=4, edge=0.2)
    a.wash([plus], TEAL, a=0.85, dx=3, dy=3, edge=0.2)
    a.wash([rect(318, 372, 124, 188)], NAVY, a=0.42, dx=4, dy=4)
    a.wash([[(286, 372), (474, 372), (456, 344), (304, 344)]], TEAL, a=0.6, dx=4, dy=4)
    a.wash([ellipse(380, 580, 440, 20)], GREEN, a=0.45, dx=0, dy=0, dry=0.7)
    return a


def device():
    """A portable medical machine with a trace on its screen: 330 x 250."""
    a = Art()
    a.line(rounded(10, 50, 310, 200, 22), w=6, close=True)
    a.line([(110, 50), (116, 16), (214, 16), (220, 50)], w=5)
    a.line(rounded(38, 78, 186, 116, 10), w=4.5, close=True)
    a.coral([(48, 142), (84, 142), (96, 122), (108, 168), (122, 100), (136, 152), (146, 142), (214, 142)], w=5)
    for y in (96, 134):
        a.line(ellipse(272, y, 15), w=4, close=True, twice=False)
    a.line([(250, 172), (296, 172)], w=4, twice=False).line([(250, 190), (284, 190)], w=4, twice=False)
    a.line([(40, 250), (40, 262)], w=6, twice=False).line([(290, 250), (290, 262)], w=6, twice=False)
    a.wash([rounded(10, 50, 310, 200, 22)], (206, 212, 214), a=0.66, holes=[rounded(38, 78, 186, 116, 10)])
    a.wash([rounded(38, 78, 186, 116, 10)], (196, 222, 208), a=0.6, dx=3, dy=3, edge=0.2)
    a.wash([ellipse(272, 96, 14), ellipse(272, 134, 14)], OCHRE, a=0.8, dx=3, dy=3)
    return a


def diploma():
    """A certificate with a ribbon seal: 330 x 240."""
    a = Art()
    a.line(rect(0, 0, 330, 232), w=5.5, close=True).line(rect(16, 16, 298, 200), w=3, close=True, twice=False, a=0.7)
    a.line([(90, 56), (240, 56)], w=5, twice=False)
    for y, x0, x1 in ((94, 52, 278), (120, 52, 278), (146, 52, 200)):
        a.line([(x0, y), (x1, y)], w=3, twice=False, a=0.6)
    a.line(ellipse(252, 176, 28), w=4.5, close=True).line([(236, 198), (226, 246), (248, 232), (262, 248), (268, 200)], w=4)
    a.wash([rect(0, 0, 330, 232)], (240, 224, 188), a=0.55)
    a.wash([ellipse(252, 176, 27)], OCHRE, a=0.9, dx=4, dy=3)
    a.wash([[(236, 198), (226, 246), (248, 232), (262, 248), (268, 200)]], ROSE, a=0.8, dx=3, dy=3)
    return a


def house():
    """A small house, 340 wide, on y = 300."""
    a = Art()
    a.line([(20, 140), (170, 14), (320, 140)], w=6).line([(48, 122), (48, 300), (292, 300), (292, 122)], w=6)
    a.line([(238, 66), (238, 28), (270, 28), (270, 96)], w=4.5)
    a.line(rect(140, 190, 64, 110), w=4.5, close=True).line([(190, 246), (190, 252)], w=6, twice=False)
    a.line(rect(76, 168, 44, 44), w=4, close=True, twice=False).line(rect(224, 168, 44, 44), w=4, close=True, twice=False)
    a.wash([[(20, 140), (170, 14), (320, 140), (292, 140), (48, 140)]], ROSE, a=0.66)
    a.wash([rect(48, 140, 244, 160)], (240, 214, 168), a=0.58, holes=[rect(140, 190, 64, 110)])
    a.wash([rect(140, 190, 64, 110)], (150, 108, 84), a=0.6, dx=4, dy=3)
    a.wash([rect(76, 168, 44, 44), rect(224, 168, 44, 44)], YELLOW, a=0.6, dx=3, dy=3)
    return a


def note(w=250, h=124):
    """A banknote."""
    a = Art()
    a.line(rounded(0, 0, w, h, 8), w=5, close=True).line(rounded(13, 13, w - 26, h - 26, 5), w=2.8, close=True, twice=False, a=0.7)
    a.line(ellipse(w / 2, h / 2, h * 0.25), w=4, close=True)
    a.line([(34, h / 2), (54, h / 2)], w=4, twice=False).line([(w - 54, h / 2), (w - 34, h / 2)], w=4, twice=False)
    a.wash([rounded(0, 0, w, h, 8)], GREEN, a=0.62, holes=[ellipse(w / 2, h / 2, h * 0.24)])
    return a


def coin(r=40):
    a = Art()
    a.line(ellipse(0, 0, r), w=5, close=True).line(ellipse(0, 0, r * 0.68), w=2.8, close=True, twice=False, a=0.75)
    a.wash([ellipse(0, 0, r)], OCHRE, a=0.86, dx=4, dy=4)
    return a


def briefcase():
    """A briefcase, 270 x 200."""
    a = Art()
    a.line(rounded(0, 46, 270, 154, 16), w=6, close=True).line([(94, 46), (98, 10), (172, 10), (176, 46)], w=5.5)
    a.line([(4, 112), (266, 112)], w=4).line(rect(116, 100, 38, 26), w=4, close=True, twice=False)
    a.wash([rounded(0, 46, 270, 154, 16)], (176, 124, 82), a=0.72, holes=[rect(116, 100, 38, 26)])
    a.wash([rect(0, 116, 270, 84)], (120, 78, 54), a=0.26, edge=0.1)
    return a


def cross(w=200, h=160):
    """A coral cross-out, drawn fast."""
    return Art().coral(spline([(0, h * 0.06), (w * 0.45, h * 0.5), (w, h * 0.96)]), w=11).coral(spline([(w * 0.98, 0), (w * 0.5, h * 0.52), (w * 0.03, h)]), w=11)


def underline(w=300, c=CORAL):
    return Art().line(spline([(0, 6), (w * 0.4, 0), (w, 5)]), w=8, c=c).line(spline([(w * 0.94, 16), (w * 0.5, 12), (w * 0.18, 18)]), w=5, c=c, twice=False)


def ring(w=320, h=170):
    """A loop drawn round something, not quite closed."""
    p = [(w / 2 + (w / 2 + 6 * math.sin(k / 9)) * math.cos(math.radians(-70 + k * 8.4)), h / 2 + (h / 2 + 4 * math.cos(k / 7)) * math.sin(math.radians(-70 + k * 8.4))) for k in range(47)]
    return Art().coral(spline(p), w=7.5)


def arrow(pts, w=30, c=YELLOW):
    """A fat arrow along the points: ink outline, marker inside."""
    p = spline(pts, 8)
    (x1, y1), (x2, y2) = p[-1], p[-6]
    t = math.atan2(y1 - y2, x1 - x2)
    cut = p[:-max(2, int(w * 1.3 / 8))]
    left, right = [], []
    for i, (x, y) in enumerate(cut):
        q = cut[min(i + 1, len(cut) - 1)]
        o = cut[max(i - 1, 0)]
        u = math.atan2(q[1] - o[1], q[0] - o[0])
        k = w / 2 * (0.72 + 0.28 * i / len(cut))
        left.append((x - k * math.sin(u), y + k * math.cos(u)))
        right.append((x + k * math.sin(u), y - k * math.cos(u)))
    bx, by = cut[-1]
    head = [(bx - w * 1.05 * math.sin(t), by + w * 1.05 * math.cos(t)), (x1, y1), (bx + w * 1.05 * math.sin(t), by - w * 1.05 * math.cos(t))]
    shape = left + head + right[::-1]
    return Art().line(shape, w=4.5, close=True).wash([shape], c, a=0.92, dx=4, dy=4, edge=0.12)


def thin_arrow(pts, c=CORAL, w=7):
    p = spline(pts, 6)
    (x1, y1), (x2, y2) = p[-1], p[-5]
    t = math.atan2(y1 - y2, x1 - x2)
    a = Art().line(p, w=w, c=c)
    for s in (2.6, -2.6):
        a.line([(x1, y1), (x1 + 34 * math.cos(t + s), y1 + 34 * math.sin(t + s))], w=w, c=c, twice=False)
    return a


def bubble(w=360, h=170, tail='left', c=None, dash=False):
    """A speech bubble; its tail comes down on the left or the right. Its words are lettering, added by the page."""
    r = min(h / 2, 58)
    tx = w * 0.24 if tail == 'left' else w * 0.76
    dx = -30 if tail == 'left' else 30
    top = ellipse(r, r, r, r, 180, 270, 5) + ellipse(w - r, r, r, r, -90, 0, 5) + ellipse(w - r, h - r, r, r, 0, 90, 5)
    end = ellipse(r, h - r, r, r, 90, 180, 5)
    shape = top + [(tx + 24, h), (tx + dx, h + 48), (tx - 14, h)] + end
    a = Art()
    if dash:
        p = dense(shape, 6, True)
        for i in range(0, len(p) - 5, 9):
            a.line(p[i:i + 5], w=4.5, twice=False)
    else:
        a.line(shape, w=5.5, close=True)
    a.wash([shape], c or (252, 247, 236), a=0.86 if c is None else 0.62, dx=5, dy=5, edge=0.10 if c is None else 0.25, rag=0.6, clean=c is None)
    return a


def ribbon(w=640, h=112, c=(252, 247, 236)):
    """A banner with folded tails; its words are lettering, added by the page."""
    t = h * 0.52
    a = Art()
    main = rect(0, 0, w, h)
    lt = [(-t * 0.1, h * 0.26), (-t * 1.35, h * 0.26), (-t * 0.92, h * 0.72), (-t * 1.35, h * 1.18), (t * 0.55, h * 1.18), (t * 0.55, h)]
    rt = [(w + t * 0.1, h * 0.26), (w + t * 1.35, h * 0.26), (w + t * 0.92, h * 0.72), (w + t * 1.35, h * 1.18), (w - t * 0.55, h * 1.18), (w - t * 0.55, h)]
    a.line(main, w=5.5, close=True).line(lt, w=4.5).line(rt, w=4.5)
    a.line([(0, h), (t * 0.55, h * 1.18)], w=4, twice=False).line([(w, h), (w - t * 0.55, h * 1.18)], w=4, twice=False)
    a.wash([lt, rt], (160, 156, 160), a=0.46, dx=3, dy=3, edge=0.15)
    a.wash([main], c, a=0.92, dx=4, dy=4, edge=0.10, rag=0.6, clean=True)
    return a


def box(w=420, h=260, c=(252, 247, 236), r=20):
    a = Art().line(rounded(0, 0, w, h, r), w=5.5, close=True)
    a.wash([rounded(10, 12, w, h, r)], (150, 146, 150), a=0.32, dx=0, dy=0, edge=0.05, rag=0.6)
    a.wash([rounded(0, 0, w, h, r)], c, a=0.94, dx=3, dy=3, edge=0.10, rag=0.6, clean=True)
    return a


def folder(w=330, h=230, c=OCHRE):
    """A case file with its tab."""
    a = Art()
    shape = [(0, 30), (0, h), (w, h), (w, 30), (w * 0.52, 30), (w * 0.46, 0), (w * 0.10, 0), (w * 0.04, 30)]
    a.line(shape, w=5.5, close=True).line([(4, 58), (w - 4, 58)], w=3, twice=False, a=0.7)
    a.wash([shape], c, a=0.74)
    return a


def stopwatch():
    """A stopwatch, centre at (0, 0), radius 120; its hand is drawn by the page."""
    a = Art().line(ellipse(0, 0, 120), w=6.5, close=True).line(ellipse(0, 0, 100), w=3, close=True, twice=False, a=0.7)
    a.line([(-16, -122), (-16, -150), (16, -150), (16, -122)], w=5).line([(-28, -152), (28, -152)], w=7, twice=False)
    a.line([(84, -90), (102, -108)], w=9, twice=False)
    for k in range(12):
        t = math.radians(30 * k)
        a.line([(math.cos(t) * (76 if k % 3 == 0 else 84), math.sin(t) * (76 if k % 3 == 0 else 84)), (math.cos(t) * 94, math.sin(t) * 94)], w=4.5 if k % 3 == 0 else 3, twice=False)
    a.wash([ellipse(0, 0, 118)], (250, 240, 214), a=0.8, edge=0.2)
    a.wash([ellipse(0, 0, 120)], TEAL, a=0.6, holes=[ellipse(0, 0, 101)], edge=0.1, dx=4, dy=4)
    return a


def book():
    a = Art().line([(0, 14), (60, 0), (118, 16), (176, 0), (236, 14), (236, 150), (176, 136), (118, 152), (60, 136), (0, 150)], w=5.5, close=True).line([(118, 16), (118, 152)], w=4)
    for y in (46, 70, 94):
        a.line([(22, y), (94, y + 4)], w=2.8, twice=False, a=0.6).line([(142, y + 4), (214, y)], w=2.8, twice=False, a=0.6)
    return a.wash([[(0, 14), (60, 0), (118, 16), (176, 0), (236, 14), (236, 150), (176, 136), (118, 152), (60, 136), (0, 150)]], BLUE, a=0.52)


def camera():
    a = Art().line(rounded(0, 34, 210, 130, 16), w=5.5, close=True).line([(58, 34), (72, 6), (132, 6), (146, 34)], w=5)
    a.line(ellipse(104, 98, 44), w=5, close=True).line(ellipse(104, 98, 26), w=3.5, close=True, twice=False).line(ellipse(176, 58, 8), w=4, close=True, twice=False)
    return a.wash([rounded(0, 34, 210, 130, 16)], DUSK, a=0.6, holes=[ellipse(104, 98, 43)]).wash([ellipse(104, 98, 42)], NAVY, a=0.6, dx=4, dy=4)


def wrench():
    p = spline([(18, 40), (6, 18), (24, 0), (34, 22), (54, 20), (56, 0), (76, 14), (72, 42), (56, 56), (120, 140), (124, 160), (106, 168), (92, 156), (34, 66), (18, 52)], close=True)
    return Art().line(p, w=5.5).wash([p], GREY, a=0.72)


def pen():
    p = [(0, 150), (14, 108), (104, 8), (134, 34), (42, 136)]
    return Art().line(p, w=5.5, close=True).line([(14, 108), (42, 136)], w=4).line([(88, 26), (118, 52)], w=4).wash([p], OCHRE, a=0.74).wash([[(0, 150), (14, 108), (42, 136)]], (150, 110, 80), a=0.5, dx=3, dy=3)


def clipboard():
    a = Art().line(rounded(0, 16, 160, 200, 10), w=5.5, close=True).line(rounded(48, 0, 64, 32, 8), w=5, close=True)
    for y in (70, 112, 154):
        a.line(rect(24, y - 10, 20, 20), w=3.5, close=True, twice=False).line([(60, y), (136, y)], w=3.5, twice=False, a=0.7)
    a.coral([(26, 70), (34, 80), (50, 56)], w=5).coral([(26, 112), (34, 122), (50, 98)], w=5)
    return a.wash([rounded(0, 16, 160, 200, 10)], (246, 232, 200), a=0.7).wash([rounded(48, 0, 64, 32, 8)], GREY, a=0.7, dx=3, dy=3)


def sprout():
    """A seedling in a small mound of earth, on y = 0, about 150 tall."""
    a = Art().line(spline([(-90, 4), (-50, -22), (0, -30), (50, -22), (90, 4)]), w=5).line(spline([(0, -30), (4, -80), (-2, -124)]), w=5)
    l1 = spline([(-1, -100), (-30, -138), (-76, -140), (-58, -104), (-1, -98)], close=True)
    l2 = spline([(0, -122), (24, -164), (74, -172), (60, -130), (2, -120)], close=True)
    a.line(l1, w=4.5).line(l2, w=4.5)
    return a.wash([l1, l2], GREEN, a=0.86, dx=4, dy=4).wash([spline([(-90, 4), (-50, -22), (0, -30), (50, -22), (90, 4)], close=True)], (140, 100, 72), a=0.66)


def letter():
    """An envelope with a stamp: 300 x 200."""
    a = Art().line(rect(0, 0, 300, 200), w=5.5, close=True).line([(0, 4), (150, 112), (300, 4)], w=5)
    a.line(rect(236, 18, 44, 52), w=3.5, close=True, twice=False).line([(40, 150), (130, 150)], w=3.5, twice=False, a=0.7).line([(40, 170), (104, 170)], w=3.5, twice=False, a=0.7)
    return a.wash([rect(0, 0, 300, 200)], (250, 234, 204), a=0.8).wash([rect(236, 18, 44, 52)], CORAL, a=0.7, dx=3, dy=3)


def bicycle():
    """A bicycle of 1899, wheels on y = 0, 440 wide."""
    a = Art()
    for cx in (92, 348):
        a.line(ellipse(cx, -92, 90), w=5.5, close=True)
        for k in range(8):
            t = math.radians(45 * k + 12)
            a.line([(cx, -92), (cx + 86 * math.cos(t), -92 + 86 * math.sin(t))], w=2.2, twice=False, a=0.5)
        a.line(ellipse(cx, -92, 8), w=4, close=True, twice=False)
    a.line([(92, -92), (158, -204), (306, -204), (206, -92), (92, -92)], w=6).line([(158, -204), (206, -92)], w=6)
    a.line([(296, -236), (306, -204), (348, -92)], w=6).line(spline([(262, -236), (296, -240), (326, -232), (330, -208)]), w=5.5)
    a.line([(150, -224), (158, -204)], w=5).line(spline([(118, -226), (150, -232), (184, -224)]), w=8, twice=False)
    a.line(ellipse(206, -92, 22), w=4, close=True, twice=False).line([(206, -92), (222, -58), (240, -58)], w=5, twice=False)
    a.wash([ellipse(92, -92, 92), ellipse(348, -92, 92)], DARK, a=0.5, holes=[ellipse(92, -92, 80), ellipse(348, -92, 80)], dx=3, dy=3, edge=0.1)
    return a.wash([ellipse(220, 4, 240, 9)], GREY, a=0.35, dx=0, dy=0, edge=0.05)


def institute():
    """A learned institution: dome, columns, steps; 680 wide, on y = 480."""
    a = Art()
    a.line(spline([(230, 150), (238, 84), (290, 44), (340, 34), (390, 44), (442, 84), (450, 150)]), w=6).line([(340, 34), (340, 4)], w=5)
    a.line([(214, 152), (466, 152), (466, 182), (214, 182)], w=5, close=True)
    a.line([(90, 252), (340, 182), (590, 252), (90, 252)], w=6)
    a.line([(110, 252), (110, 282), (570, 282), (570, 252)], w=5)
    for x in (134, 222, 310, 398, 486):
        a.line([(x, 284), (x + 4, 424)], w=4.5).line([(x + 44, 284), (x + 40, 424)], w=4.5).line([(x - 6, 426), (x + 50, 426)], w=4, twice=False)
    for i, y in enumerate((432, 448, 464)):
        a.line([(96 - 18 * i, y), (584 + 18 * i, y)], w=4.5)
    a.line([(40, 482), (640, 482)], w=5)
    a.wash([spline([(230, 150), (238, 84), (290, 44), (340, 34), (390, 44), (442, 84), (450, 150)], close=True)], TEAL, a=0.6)
    a.wash([[(90, 252), (340, 182), (590, 252)], rect(110, 252, 460, 30), rect(214, 152, 252, 30)], (236, 218, 184), a=0.66)
    a.wash([rect(x, 284, 44, 140) for x in (134, 222, 310, 398, 486)], (240, 226, 198), a=0.62, dx=4, dy=3)
    a.wash([rect(x + 44, 284, 44, 140) for x in (134, 222, 310, 398)], NAVY, a=0.40, dx=2, dy=2, edge=0.1)
    return a.wash([[(96, 432), (584, 432), (640, 480), (40, 480)]], (190, 176, 160), a=0.46, dx=2, dy=2)


def lock():
    a = Art().line(rounded(0, 74, 130, 104, 14), w=6, close=True).line([(26, 74), (26, 40), (40, 12), (66, 2), (92, 12), (104, 40), (104, 74)], w=8)
    a.line(ellipse(65, 116, 12), w=4, close=True, twice=False).line([(65, 128), (65, 152)], w=6, twice=False)
    return a.wash([rounded(0, 74, 130, 104, 14)], OCHRE, a=0.86)


def calendar(w=260, h=250):
    a = Art().line(rounded(0, 0, w, h, 12), w=5.5, close=True).line([(2, 58), (w - 2, 58)], w=5)
    for x in (w * 0.26, w * 0.74):
        a.line([(x, -16), (x, 18)], w=8, twice=False)
    for i in range(1, 5):
        a.line([(14, 58 + i * (h - 70) / 5), (w - 14, 58 + i * (h - 70) / 5)], w=2.4, twice=False, a=0.55)
    for i in range(1, 7):
        a.line([(w * i / 7, 66), (w * i / 7, h - 10)], w=2.4, twice=False, a=0.55)
    return a.wash([rounded(0, 0, w, h, 12)], (252, 246, 232), a=0.86, edge=0.12).wash([rect(2, 2, w - 4, 56)], CORAL, a=0.66, dx=3, dy=3)


def table():
    """A dinner table with its cloth, 980 wide; people sit behind it. The top edge is y = 0."""
    a = Art()
    a.line([(0, 0), (980, 0)], w=6)
    hem = [(980, 0), (962, 40), (966, 150)] + spline([(966, 150), (880, 162), (800, 148), (710, 164), (610, 150), (500, 164), (400, 150), (290, 164), (190, 150), (90, 162), (16, 150)]) + [(18, 40), (0, 0)]
    a.line(hem, w=5)
    a.line([(120, 160), (120, 270)], w=6).line([(860, 160), (860, 270)], w=6)
    for x in (170, 490, 810):
        a.line(ellipse(x, -8, 62, 11), w=4.5, close=True).line(ellipse(x, -10, 36, 6), w=3, close=True, twice=False, a=0.7)
    for x in (330, 650):
        a.line([(x - 5, -4), (x - 5, -66), (x + 5, -66), (x + 5, -4)], w=4, twice=False).line(spline([(x, -68), (x - 9, -84), (x, -104), (x + 9, -84), (x, -68)]), w=3.5, twice=False)
    a.wash([[(0, 0), *hem]], (249, 243, 231), a=0.99, edge=0.0, dx=0, dy=0, clean=True, rag=0.5)
    a.wash([[(18, 60), *spline([(18, 60), (240, 72), (500, 62), (760, 74), (964, 62)]), *hem[2:-2]]], (176, 170, 182), a=0.26, edge=0.08)
    a.wash([ellipse(330, -86, 26, 30), ellipse(650, -86, 26, 30)], YELLOW, a=0.5, soft=True, dx=0, dy=0, edge=0)
    return a.wash([spline([(330, -68), (321, -84), (330, -104), (339, -84)], close=True), spline([(650, -68), (641, -84), (650, -104), (659, -84)], close=True)], (236, 140, 50), a=0.9, dx=1, dy=1)


def star(r=60):
    p = [((r if k % 2 == 0 else r * 0.45) * math.cos(math.radians(36 * k - 90)), (r if k % 2 == 0 else r * 0.45) * math.sin(math.radians(36 * k - 90))) for k in range(10)]
    return Art().line(p, w=5, close=True).wash([p], YELLOW, a=0.95, dx=4, dy=4, edge=0.15)


def chart():
    """Falling sales: axes, four bars and a coral line down; 460 x 320."""
    a = Art().line([(0, 0), (0, 300), (450, 300)], w=6)
    bars = [(40, 90), (140, 150), (240, 206), (340, 250)]
    for x, y in bars:
        a.line([(x, 300), (x, y), (x + 62, y), (x + 62, 300)], w=4.5)
    a.coral(spline([(30, 44), (140, 108), (250, 176), (330, 208), (412, 232)]), w=8).coral([(376, 238), (414, 234), (400, 198)], w=8, twice=False)
    return a.wash([rect(x, y, 62, 300 - y) for x, y in bars], BLUE, a=0.6)


def door(w=250, h=470, c=TEAL, number=False):
    """A door leaf with two panels: its frame is another drawing, so the leaf can swing."""
    a = Art().line(rect(0, 0, w, h), w=5.5, close=True)
    a.line(rect(w * 0.16, h * 0.08, w * 0.68, h * 0.34), w=3.6, close=True, twice=False, a=0.85).line(rect(w * 0.16, h * 0.52, w * 0.68, h * 0.38), w=3.6, close=True, twice=False, a=0.85)
    a.line(ellipse(w * 0.90, h * 0.50, 9), w=5, close=True, twice=False, c=CORAL)
    a.wash([rect(0, 0, w, h)], c, a=0.72, dx=5, dy=4)
    return a.wash([rect(w * 0.16, h * 0.08, w * 0.68, h * 0.34), rect(w * 0.16, h * 0.52, w * 0.68, h * 0.38)], c, a=0.28, dx=5, dy=4, edge=0.18)


def doorframe(w=250, h=470):
    t = 24
    a = Art().line([(-t, h + 4), (-t, -t), (w + t, -t), (w + t, h + 4)], w=6).line([(-2, h), (-2, -2), (w + 2, -2), (w + 2, h)], w=4)
    a.wash([[(-t, h), (-t, -t), (w + t, -t), (w + t, h), (w, h), (w, 0), (0, 0), (0, h)]], (196, 158, 116), a=0.62, dx=4, dy=3)
    return a


def light(w=250, h=470):
    """The light behind an open door, and on the floor in front of it."""
    a = Art().wash([rect(0, 0, w, h)], (255, 214, 96), a=0.80, dx=0, dy=0, edge=0.05, rag=0.5)
    return a.wash([[(0, h - 6), (w, h - 6), (w + 190, h + 128), (-190, h + 128)]], (255, 220, 120), a=0.46, dx=0, dy=0, soft=True, edge=0)


def ground(w=900, c=SAND, h=26):
    return Art().line(spline([(0, 0), (w * 0.3, 4), (w * 0.7, -3), (w, 2)]), w=4.5, twice=False).wash([ellipse(w / 2, 10, w / 2, h)], c, a=0.5, dx=0, dy=0, dry=0.8)


def blob(w=700, h=420, c=BLUE, a=0.4, soft=True):
    """A loose wash behind a scene."""
    p = spline([(w * x, h * y) for x, y in ((0.06, 0.5), (0.16, 0.16), (0.42, 0.05), (0.70, 0.12), (0.94, 0.34), (0.90, 0.70), (0.64, 0.94), (0.30, 0.92), (0.10, 0.78))], close=True)
    return Art().wash([p], c, a=a, dx=0, dy=0, soft=soft, edge=0 if soft else 0.22, dry=0.0)


def ticks(r=70, n=7, a0=-150, a1=-30, l=34, c=CORAL):
    """Short strokes bursting round something: look here."""
    a = Art()
    for k in range(n):
        t = math.radians(a0 + (a1 - a0) * k / (n - 1))
        a.line([(r * math.cos(t), r * math.sin(t)), ((r + l) * math.cos(t), (r + l) * math.sin(t))], w=7, c=c, twice=False)
    return a


def road(pts, w=6):
    """A dashed path."""
    p, a = spline(pts, 6), Art()
    for i in range(0, len(p) - 6, 10):
        a.line(p[i:i + 6], w=w, twice=False, a=0.8)
    return a


def plaque(r=70):
    """A round paper plate for a small picture."""
    return Art().line(ellipse(0, 0, r), w=4.5, close=True).wash([ellipse(0, 0, r)], (252, 247, 236), a=0.97, dx=2, dy=2, edge=0.06, rag=0.5, clean=True)


def rough(pts, w=6, c=INK, close=False, **k):
    return Art().line(spline(pts, close=close), w=w, c=c, **k)


def talkkey():
    """A key whose head is a speech bubble: a conversation that opens a door. 470 x 190."""
    head = ellipse(100, 82, 96, 74, 60, 390, 6)
    a = Art().line(head + [(150, 146), (118, 188), (112, 154)], w=6, close=True)
    a.line([(196, 70), (452, 70), (452, 96), (196, 96)], w=5.5)
    a.line([(364, 96), (364, 134), (388, 134), (388, 96)], w=5.5, twice=False).line([(416, 96), (416, 146), (440, 146), (440, 96)], w=5.5, twice=False)
    for x in (62, 100, 138):
        a.line(ellipse(x, 82, 7), w=7, close=True, twice=False)
    a.wash([ellipse(100, 82, 95, 73), [(150, 140), (118, 188), (112, 150)]], YELLOW, a=0.80)
    return a.wash([rect(196, 70, 256, 26), rect(364, 96, 24, 38), rect(416, 96, 24, 50)], OCHRE, a=0.86, dx=4, dy=4)


def heart(r=30, c=CORAL):
    p = spline([(0, r * 0.95), (-r * 0.95, 0), (-r * 0.8, -r * 0.7), (-r * 0.3, -r * 0.8), (0, -r * 0.35), (r * 0.3, -r * 0.8), (r * 0.8, -r * 0.7), (r * 0.95, 0)], close=True)
    return Art().line(p, w=5).wash([p], c, a=0.8, dx=3, dy=3)


def flag(h=170):
    return Art().line([(0, 0), (0, -h)], w=6).line([(0, -h), (96, -h + 30), (0, -h + 62)], w=5, close=False).wash([[(0, -h), (96, -h + 30), (0, -h + 62)]], CORAL, a=0.8)


def scribble(w=210, h=90):
    """Words that came out wrong."""
    p = [(w * (0.05 + 0.9 * k / 26), h * (0.5 + 0.42 * math.sin(k * 1.9) * (0.7 + 0.3 * math.sin(k * 0.7)))) for k in range(27)]
    return Art().coral(spline(p), w=8)


def lamp(drop=120):
    a = Art().line([(0, 0), (0, drop)], w=3.5, twice=False).line([(-52, drop + 46), (-26, drop), (26, drop), (52, drop + 46), (-52, drop + 46)], w=5)
    a.wash([[(-52, drop + 46), (-26, drop), (26, drop), (52, drop + 46)]], OCHRE, a=0.8, dx=3, dy=3)
    return a.wash([[(-50, drop + 48), (50, drop + 48), (190, drop + 330), (-190, drop + 330)]], (255, 222, 128), a=0.34, dx=0, dy=0, soft=True, edge=0)


def parking(w=1500):
    """The painted bays of a car park, seen low; the ground line is y = 0."""
    a = Art().line([(0, 0), (w, 0)], w=5)
    for k in range(5):
        x = 60 + k * (w - 120) / 4
        a.line([(x, 14), (x - 90, 120)], w=6, twice=False, c=(120, 112, 104))
    return a.wash([[(0, 4), (w, 4), (w + 40, 140), (-60, 140)]], GREY, a=0.44, dx=0, dy=0, dry=0.7)


def sign(w=190, h=150, post=230):
    a = Art().line(rounded(-w / 2, -post - h, w, h, 14), w=5.5, close=True).line([(0, -post), (0, 0)], w=8)
    return a.wash([rounded(-w / 2, -post - h, w, h, 14)], BLUE, a=0.66)


def drops(c=RED, n=9, r=240, seed=4):
    """Splashes thrown by a loaded brush."""
    import random
    q, a = random.Random(seed), Art()
    for _ in range(n):
        t, d, s = q.uniform(0, 2 * math.pi), r * q.uniform(0.5, 1), q.uniform(4, 15)
        a.wash([ellipse(d * math.cos(t), 0.6 * d * math.sin(t), s, s * q.uniform(0.7, 1.1))], c, a=0.8, dx=0, dy=0, edge=0.2, rag=0.5)
    return a


def emptybox():
    a = Art().line([(0, 40), (70, 0), (250, 0), (180, 40), (0, 40)], w=5).line([(0, 40), (0, 170), (180, 170), (180, 40)], w=5.5).line([(180, 170), (250, 124), (250, 0)], w=5)
    return a.wash([rect(0, 40, 180, 130), [(180, 40), (250, 0), (250, 124), (180, 170)]], SAND, a=0.6).wash([[(0, 40), (70, 0), (250, 0), (180, 40)]], (120, 96, 74), a=0.42, dx=2, dy=2)


def clockface(r=70):
    a = Art().line(ellipse(0, 0, r), w=5.5, close=True)
    for k in range(12):
        t = math.radians(30 * k)
        a.line([(math.cos(t) * r * 0.80, math.sin(t) * r * 0.80), (math.cos(t) * r * 0.90, math.sin(t) * r * 0.90)], w=3.5, twice=False)
    return a.wash([ellipse(0, 0, r)], (250, 240, 214), a=0.85, edge=0.2, dx=3, dy=3)


def hand(l=60, w=7, c=INK):
    return Art().line([(0, 8), (0, -l)], w=w, c=c, twice=False)


def dots(n=3, gap=30, r=6, c=INK):
    a = Art()
    for k in range(n):
        a.line(ellipse((k - (n - 1) / 2) * gap, 0, r * 0.5), w=r * 1.6, close=True, twice=False, c=c)
    return a


def lines_of_talk(w=170, n=3):
    a = Art()
    for k in range(n):
        a.line(spline([(0, k * 26), (w * 0.3, k * 26 - 4), (w * 0.6, k * 26 + 3), (w * (0.95 - 0.22 * (k == n - 1)), k * 26)]), w=4.5, twice=False, a=0.75)
    return a


def wall(w=2500, h=640):
    """The corridor: its floor, its ceiling, the skirting and a long carpet; the floor line is y = 0."""
    a = Art().line([(0, 0), (w, 0)], w=6).line([(0, -h), (w, -h)], w=5)
    a.light([(0, -26), (w, -26)], w=3)
    a.wash([rect(0, -h, w, h)], (232, 214, 180), a=0.40, dx=0, dy=0, edge=0.10, clean=True)
    return a.wash([[(0, 4), (w, 4), (w + 120, 150), (-120, 150)]], (186, 96, 82), a=0.50, dx=0, dy=0, dry=0.5)

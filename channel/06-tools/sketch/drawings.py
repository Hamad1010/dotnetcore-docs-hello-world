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


# ---------------------------------------------------------------- added for the full EP006 (Dec 2026)
CREAM = (252, 247, 236)
WOOD = (176, 128, 88)
SKIN = (236, 200, 168)


def pie(r=120, share=0.9, c1=YELLOW, c2=CORAL, start=-90):
    """An hour (or a whole) cut in two: `share` of it in c1, the rest in c2."""
    mid = start + 360 * share
    a = Art().line(ellipse(0, 0, r), w=6, close=True)
    for k in range(12):
        t = math.radians(30 * k)
        a.line([(math.cos(t) * r * 0.86, math.sin(t) * r * 0.86), (math.cos(t) * r * 0.95, math.sin(t) * r * 0.95)], w=3.5, twice=False, a=0.7)
    for t in (start, mid):
        a.line([(0, 0), (r * 0.97 * math.cos(math.radians(t)), r * 0.97 * math.sin(math.radians(t)))], w=5)
    a.wash([[(0, 0), *ellipse(0, 0, r * 0.98, None, start, mid)]], c1, a=0.78, dx=3, dy=3, edge=0.2)
    return a.wash([[(0, 0), *ellipse(0, 0, r * 0.98, None, mid, start + 360)]], c2, a=0.80, dx=3, dy=3, edge=0.2)


def blackboard(w=520, h=320, c=(64, 92, 84)):
    """A dark board in a wooden frame; what is written on it is lettering in PAPER colour, added by the page."""
    a = Art().line(rect(0, 0, w, h), w=6, close=True).line(rect(16, 16, w - 32, h - 32), w=3.5, close=True, twice=False, a=0.8)
    a.line([(w * 0.30, h + 4), (w * 0.62, h + 4)], w=7, twice=False)
    a.wash([[(0, 0), (w, 0), (w, h), (0, h), (0, 16), (16, 16), (16, h - 16), (w - 16, h - 16), (w - 16, 16), (0, 16)]], WOOD, a=0.72, dx=2, dy=2, edge=0.15)
    return a.wash([rect(16, 16, w - 32, h - 32)], c, a=0.93, dx=0, dy=0, edge=0.12, rag=0.6)


def easel(h=420):
    """The legs of a board that stands on the floor: put them under it. The feet are on y = 0."""
    return Art().line([(-120, 0), (-60, -h)], w=6).line([(120, 0), (60, -h)], w=6).line([(-84, -h * 0.42), (84, -h * 0.42)], w=4.5)


def magnifier(r=70):
    a = Art().line(ellipse(0, 0, r), w=7, close=True).line(ellipse(0, 0, r * 0.84), w=3, close=True, twice=False, a=0.7)
    a.line([(r * 0.74, r * 0.74), (r * 1.95, r * 1.95)], w=15, twice=False).line(spline([(-r * 0.52, -r * 0.2), (-r * 0.4, -r * 0.46), (-r * 0.14, -r * 0.56)]), w=4, twice=False, a=0.7)
    return a.wash([ellipse(0, 0, r * 0.84)], (190, 214, 226), a=0.42, dx=2, dy=2, edge=0.2)


def sheet(w=300, h=380, lines=8, title=True, c=CREAM, stamp=False):
    """A typed page: a heading and lines of text."""
    a = Art().line([(0, 0), (w - 44, 0), (w, 44), (w, h), (0, h), (0, 0)], w=5.5).line([(w - 44, 0), (w - 44, 44), (w, 44)], w=4, twice=False)
    if title:
        a.line([(w * 0.12, h * 0.12), (w * 0.62, h * 0.12)], w=7, twice=False)
    for i in range(lines):
        y = h * (0.24 if title else 0.14) + i * h * (0.68 if title else 0.78) / max(1, lines)
        a.line([(w * 0.12, y), (w * (0.88 - 0.24 * (i % 4 == 3)), y)], w=3, twice=False, a=0.6)
    return a.wash([[(0, 0), (w - 44, 0), (w, 44), (w, h), (0, h)]], c, a=0.94, dx=4, dy=4, edge=0.12, rag=0.6, clean=True)


def tick(s=60, c=GREEN, w=12):
    return Art().line(spline([(0, s * 0.55), (s * 0.34, s * 0.92), (s * 1.0, 0)]), w=w, c=c)


def seal(r=44, c=GREEN):
    """A round mark with a tick in it: checked."""
    a = Art().line(ellipse(0, 0, r), w=5.5, close=True, c=c).line(spline([(-r * 0.42, r * 0.02), (-r * 0.10, r * 0.36), (r * 0.46, -r * 0.34)]), w=8, c=c, twice=False)
    return a.wash([ellipse(0, 0, r)], c, a=0.30, dx=2, dy=2)


def rubber(w=330, h=120, c=CORAL):
    """The frame of a rubber stamp; its word is lettering in the same colour, added by the page."""
    return Art().line(rounded(0, 0, w, h, 14), w=8, close=True, c=c).line(rounded(11, 11, w - 22, h - 22, 9), w=3.5, close=True, c=c, twice=False)


def cloud(w=420, h=230, c=None, tail=None):
    """A thought: a cloud and small bubbles leading down to the head ('left', 'right' or none)."""
    pts = []
    n = 11
    for k in range(n):
        t = 2 * math.pi * k / n - math.pi / 2
        cx, cy = w / 2 + w * 0.36 * math.cos(t), h / 2 + h * 0.30 * math.sin(t)
        r = (w * 0.13 + h * 0.10) * (1.0 + 0.12 * math.sin(k * 2.3))
        d = math.degrees(t)
        pts += ellipse(cx, cy, r, r * 0.86, d - 66, d + 66, 7)
    a = Art().line(pts, w=5.5, close=True)
    if tail:
        sx = 1 if tail == 'right' else -1
        for i, (dx, dy, r) in enumerate(((0.26, 1.06, 17), (0.33, 1.24, 11), (0.37, 1.38, 7))):
            a.line(ellipse(w / 2 + sx * w * dx, h * dy, r), w=4.5, close=True, twice=False)
    return a.wash([pts], c or CREAM, a=0.90 if c is None else 0.60, dx=4, dy=4, edge=0.10 if c is None else 0.22, rag=0.6, clean=c is None)


def tower(w=190, h=380, c=GREY, floors=5, cols=3, roof='flat'):
    """An office building on y = 0."""
    a = Art().line([(0, 0), (0, -h), (w, -h), (w, 0)], w=5.5)
    if roof == 'point':
        a.line([(0, -h), (w / 2, -h - 74), (w, -h)], w=5).line([(w / 2, -h - 74), (w / 2, -h - 116)], w=4, twice=False)
    elif roof == 'step':
        a.line([(w * 0.2, -h), (w * 0.2, -h - 44), (w * 0.8, -h - 44), (w * 0.8, -h)], w=5)
    ww, wh = w * 0.62 / cols, h * 0.44 / floors
    win = [rect(w * 0.12 + i * (w * 0.76 - ww) / max(1, cols - 1), -h + h * 0.08 + j * h * 0.74 / floors, ww, wh) for j in range(floors) for i in range(cols)]
    for q in win:
        a.line(q, w=3, close=True, twice=False, a=0.75)
    dr = rect(w * 0.38, -h * 0.14, w * 0.24, h * 0.14)
    a.line(dr, w=4, close=True, twice=False)
    body = rect(0, -h, w, h) if roof != 'point' else [(0, 0), (0, -h), (w / 2, -h - 74), (w, -h), (w, 0)]
    a.wash([body], c, a=0.56, holes=win)
    return a.wash(win, (252, 226, 150), a=0.55, dx=2, dy=2, edge=0.1)


def smallcar(c=OCHRE):
    """An ordinary small car: 420 wide, wheels on y = 0, nose to the left."""
    body = spline([(8, -52), (14, -92), (70, -104), (122, -112), (168, -164), (214, -172), (300, -170), (344, -112), (398, -104), (412, -60), (404, -40)]) + [(14, -40)]
    a = Art().line(body, w=5.5, close=True)
    glass = spline([(142, -112), (178, -154), (232, -158), (232, -112)]) + [(142, -112)]
    glass2 = [(246, -112), (246, -158), (292, -157), (322, -112), (246, -112)]
    a.line(glass, w=4).line(glass2, w=4).line([(238, -110), (238, -46)], w=3, twice=False)
    for cx in (96, 322):
        a.line(ellipse(cx, -36, 36), w=5.5, close=True).line(ellipse(cx, -36, 15), w=3.5, close=True, twice=False)
    a.wash([body], c, a=0.72, holes=[glass, glass2]).wash([glass, glass2], BLUE, a=0.42, dx=2, dy=2, edge=0.2)
    return a.wash([ellipse(96, -36, 35), ellipse(322, -36, 35)], DARK, a=0.70, dx=2, dy=2, holes=[ellipse(96, -36, 15), ellipse(322, -36, 15)])


def ticket(w=120, h=170):
    """A parking ticket: a P and a sum to pay."""
    a = Art().line(rect(0, 0, w, h), w=4.5, close=True).line([(0, h * 0.30), (w, h * 0.30)], w=3.5, twice=False)
    a.line([(w * 0.40, h * 0.25), (w * 0.40, h * 0.06)], w=6, twice=False).line(ellipse(w * 0.47, h * 0.11, w * 0.10, h * 0.05, -90, 90, 4), w=5, twice=False)
    for k in (0.44, 0.56, 0.68):
        a.line([(w * 0.16, h * k), (w * (0.84 if k < 0.6 else 0.56), h * k)], w=2.8, twice=False, a=0.6)
    a.coral([(w * 0.18, h * 0.84), (w * 0.82, h * 0.84)], w=5, twice=False)
    return a.wash([rect(0, 0, w, h)], (255, 244, 214), a=0.92, dx=2, dy=2, clean=True, edge=0.12).wash([rect(0, 0, w, h * 0.30)], CORAL, a=0.55, dx=2, dy=2)


def bars(w=420, h=440, n=7):
    """A cell: its bars, floor to ceiling; the person stands behind them (a lower z)."""
    a = Art().line([(-14, 0), (w + 14, 0)], w=8).line([(-14, h), (w + 14, h)], w=8).line([(-6, h * 0.46), (w + 6, h * 0.46)], w=5)
    for k in range(n):
        x = w * k / (n - 1)
        a.line([(x, 0), (x, h)], w=7)
    a.line(rect(w * 0.80, h * 0.42, w * 0.13, h * 0.11), w=4.5, close=True, twice=False)
    return a.wash([rect(-14, -8, w + 28, 16), rect(-14, h - 8, w + 28, 16)] + [rect(w * k / (n - 1) - 6, 0, 12, h) for k in range(n)], (110, 116, 130), a=0.62, dx=2, dy=2, edge=0.1)


def bunk():
    """Two bunk beds of a shelter: 420 wide, feet on y = 0."""
    a = Art()
    for x in (0, 420):
        a.line([(x, 0), (x, -300)], w=6.5)
    for y in (-90, -230):
        a.line([(0, y), (420, y)], w=6).line([(0, y + 26), (420, y + 26)], w=4.5)
        a.line(spline([(16, y - 2), (26, y - 40), (84, y - 44), (104, y - 4)]), w=4.5, twice=False)
        a.line(spline([(110, y - 6), (180, y - 34), (300, y - 26), (408, y - 8)]), w=4.5, twice=False)
    a.wash([rect(0, -90, 420, 26), rect(0, -230, 420, 26)], WOOD, a=0.6)
    a.wash([spline([(16, y - 2), (26, y - 40), (84, y - 44), (104, y - 4)], close=True) for y in (-90, -230)], CREAM, a=0.95, dx=2, dy=2, clean=True)
    return a.wash([spline([(110, y - 4), (180, y - 34), (300, y - 26), (408, y - 4)], close=True) for y in (-90, -230)], BLUE, a=0.62, dx=3, dy=3)


def train():
    """A city train seen from the side: 640 wide, on y = 0, nose to the left."""
    body = spline([(0, -40), (8, -150), (60, -206), (120, -214)]) + [(640, -214), (640, -40)]
    a = Art().line(body, w=6, close=True).line([(20, -92), (640, -92)], w=3.5, twice=False)
    win = [rounded(150 + 118 * i, -186, 88, 66, 8) for i in range(4)]
    for q in win:
        a.line(q, w=4, close=True, twice=False)
    front = spline([(34, -124), (44, -166), (76, -188), (124, -188)]) + [(124, -124)]
    a.line(front, w=4, close=True, twice=False)
    for x in (90, 180, 460, 550):
        a.line(ellipse(x, -22, 22), w=5, close=True, twice=False)
    a.line([(-30, 2), (670, 2)], w=5)
    a.wash([body], (196, 206, 214), a=0.66, holes=[*win, front]).wash([rect(4, -92, 636, 30)], BLUE, a=0.70, dx=2, dy=2)
    return a.wash([*win, front], NAVY, a=0.46, dx=2, dy=2)


def clapper(w=270, h=210):
    """A film clapperboard; the year or title is lettering, added by the page."""
    a = Art().line(rect(0, 56, w, h - 56), w=5.5, close=True).line([(0, 52), (w, 22), (w - 6, -14), (-6, 16)], w=5.5, close=True)
    for k in range(4):
        x = w * (0.08 + 0.25 * k)
        a.line([(x, 47 - k * 7), (x + 34, 6 - k * 7)], w=4.5, twice=False)
    a.wash([rect(0, 56, w, h - 56)], (70, 74, 92), a=0.86, dx=2, dy=2)
    return a.wash([[(0, 52), (w, 22), (w - 6, -14), (-6, 16)]], CREAM, a=0.95, dx=2, dy=2, clean=True).wash([[(w * (0.08 + 0.25 * k), 47 - k * 7), (w * (0.08 + 0.25 * k) + 34, 6 - k * 7), (w * (0.08 + 0.25 * k) + 62, 3 - k * 7), (w * (0.08 + 0.25 * k) + 28, 44 - k * 7)] for k in range(4)], (70, 74, 92), a=0.86, dx=1, dy=1, edge=0.1)


def stage(w=1040, h=620):
    """A theatre stage: curtains, boards and a spotlight on the middle; the boards are on y = 0."""
    a = Art().line([(0, 0), (w, 0)], w=6).line([(-50, 70), (w + 50, 70)], w=5).line([(0, 0), (-50, 70)], w=4.5).line([(w, 0), (w + 50, 70)], w=4.5)
    lc = spline([(0, -h), (w * 0.20, -h), (w * 0.16, -h * 0.66), (w * 0.06, -h * 0.40), (w * 0.10, -h * 0.16), (w * 0.12, 0)]) + [(0, 0)]
    rc = [(w - x, y) for x, y in lc]
    top = spline([(0, -h), (0, -h * 0.90), (w * 0.12, -h * 0.80), (w * 0.25, -h * 0.90), (w * 0.38, -h * 0.80), (w * 0.5, -h * 0.90), (w * 0.62, -h * 0.80), (w * 0.75, -h * 0.90), (w * 0.88, -h * 0.80), (w, -h * 0.90), (w, -h)])
    a.line(lc, w=5.5, close=True).line(rc, w=5.5, close=True).line(top, w=5.5, close=True)
    for x in (0.05, 0.10, 0.145):
        a.line(spline([(w * x, -h * 0.80), (w * x * 0.8, -h * 0.42), (w * x * 0.9, -h * 0.04)]), w=3, twice=False, a=0.55).line(spline([(w * (1 - x), -h * 0.80), (w * (1 - x * 0.8), -h * 0.42), (w * (1 - x * 0.9), -h * 0.04)]), w=3, twice=False, a=0.55)
    a.wash([[(w * 0.46, -h * 0.84), (w * 0.54, -h * 0.84), (w * 0.72, 30), (w * 0.28, 30)]], (255, 226, 130), a=0.50, dx=0, dy=0, soft=True, edge=0)
    a.wash([lc, rc, top], (178, 62, 58), a=0.80)
    return a.wash([[(0, 0), (w, 0), (w + 50, 70), (-50, 70)]], WOOD, a=0.62, dx=2, dy=2).wash([ellipse(w / 2, 32, w * 0.20, 24)], (255, 236, 170), a=0.75, dx=0, dy=0, soft=True, edge=0)


def brain(hot=True):
    """A brain seen from the side, 330 x 260, its reward spots glowing when `hot`."""
    out = spline([(24, 150), (8, 104), (30, 52), (84, 18), (150, 6), (222, 16), (284, 54), (318, 112), (308, 166), (262, 188), (226, 184), (206, 214), (176, 222), (150, 196), (96, 200), (46, 186)], close=True)
    a = Art().line(out, w=6).line(spline([(206, 214), (212, 244), (200, 262)]), w=6).line(spline([(176, 222), (178, 248), (170, 262)]), w=6)
    for q in ([(56, 70), (96, 84), (112, 56), (150, 60)], [(150, 12), (140, 44), (172, 76), (160, 110)], [(222, 24), (206, 62), (240, 90), (228, 124)], [(284, 62), (262, 92), (292, 122)],
              [(30, 122), (74, 116), (96, 142), (140, 134)], [(150, 194), (164, 160), (208, 156), (246, 164)], [(98, 100), (124, 112), (150, 104)]):
        a.line(spline(q), w=4, twice=False, a=0.8)
    a.wash([out], (232, 168, 158), a=0.74)
    if hot:
        a.wash([ellipse(118, 150, 34, 28), ellipse(178, 128, 26, 22)], (255, 196, 40), a=0.92, dx=0, dy=0, edge=0.3, late=True)
        for cx, cy, r in ((118, 150, 48), (178, 128, 38)):
            for k in range(8):
                t = math.radians(45 * k + 10)
                a.line([(cx + r * math.cos(t), cy + r * 0.84 * math.sin(t)), (cx + (r + 13) * math.cos(t), cy + (r + 13) * 0.84 * math.sin(t))], w=4.5, c=CORAL, twice=False)
    return a


def plate():
    """A plate of food with steam: 260 x 180."""
    a = Art().line(ellipse(130, 120, 126, 40), w=5.5, close=True).line(ellipse(130, 114, 84, 24), w=3.5, close=True, twice=False, a=0.7)
    food = spline([(58, 110), (76, 70), (118, 58), (164, 62), (194, 86), (204, 112)]) + [(58, 110)]
    a.line(food, w=5)
    for x in (100, 134, 168):
        a.line(spline([(x, 44), (x - 9, 28), (x + 7, 12), (x - 3, -6)]), w=3.5, twice=False, a=0.6)
    return a.wash([ellipse(130, 120, 126, 40)], CREAM, a=0.94, dx=3, dy=3, clean=True, edge=0.12).wash([food], OCHRE, a=0.84).wash([ellipse(96, 92, 14, 10), ellipse(160, 88, 13, 9)], RED, a=0.75, dx=1, dy=1)


def gift(w=170, h=150, c=TEAL):
    a = Art().line(rect(0, 40, w, h - 40), w=5.5, close=True).line(rect(-8, 14, w + 16, 34), w=5, close=True).line([(w / 2 - 12, 14), (w / 2 - 12, h)], w=4, twice=False).line([(w / 2 + 12, 14), (w / 2 + 12, h)], w=4, twice=False)
    l, r = spline([(w / 2, 12), (w / 2 - 52, -34), (w / 2 - 64, 2), (w / 2, 12)]), spline([(w / 2, 12), (w / 2 + 52, -34), (w / 2 + 64, 2), (w / 2, 12)])
    a.line(l, w=5).line(r, w=5)
    return a.wash([rect(0, 40, w, h - 40), rect(-8, 14, w + 16, 34)], c, a=0.70).wash([rect(w / 2 - 12, 14, 24, h - 14), l, r], CORAL, a=0.80, dx=2, dy=2)


def sun(r=58, rays=11):
    a = Art().line(ellipse(0, 0, r), w=5.5, close=True)
    for k in range(rays):
        t = math.radians(360 / rays * k - 90)
        a.line([((r + 16) * math.cos(t), (r + 16) * math.sin(t)), ((r + 42) * math.cos(t), (r + 42) * math.sin(t))], w=5, twice=False)
    return a.wash([ellipse(0, 0, r)], YELLOW, a=0.88)


def moon(r=54):
    c, k = 0.62 * r, 0.659 * r
    p = ellipse(0, 0, r, None, 40, 320, 6) + ellipse(c, 0, k, None, -77, -283, 6)
    a = Art().line(p, w=5.5, close=True).wash([p], (246, 214, 130), a=0.88)
    for x, y in ((r * 1.7, -r * 0.8), (r * 2.3, r * 0.2), (-r * 1.7, -r * 0.7)):
        a.line([(x - 8, y), (x + 8, y)], w=3.5, twice=False).line([(x, y - 8), (x, y + 8)], w=3.5, twice=False)
    return a


def school():
    """A school front, 700 wide, on y = 0; its name is lettering, added by the page."""
    a = Art().line([(0, 0), (0, -250), (700, -250), (700, 0)], w=6).line([(240, -250), (240, -340), (460, -340), (460, -250)], w=5.5)
    a.line([(350, -340), (350, -452)], w=5).line([(350, -452), (430, -430), (350, -404)], w=4.5, twice=False)
    win = [rect(40 + 96 * i, y, 60, 62) for i in (0, 1, 5, 6) for y in (-216, -118)]
    for q in win:
        a.line(q, w=4, close=True, twice=False)
    dr = rect(290, -140, 120, 140)
    a.line(dr, w=5, close=True).line([(350, -138), (350, 0)], w=4, twice=False).line([(-40, 2), (740, 2)], w=5)
    a.wash([rect(0, -250, 700, 250), rect(240, -340, 220, 90)], (238, 212, 168), a=0.62, holes=[*win, dr]).wash(win, BLUE, a=0.5, dx=3, dy=3)
    return a.wash([dr], WOOD, a=0.7, dx=2, dy=2).wash([[(350, -452), (430, -430), (350, -404)]], GREEN, a=0.85, dx=2, dy=2)


def desk(empty=False):
    """A pupil's desk and chair: 150 wide, on y = 0."""
    a = Art().line([(0, -86), (150, -86)], w=6).line([(14, -84), (8, 0)], w=4.5).line([(136, -84), (142, 0)], w=4.5).line([(10, -70), (140, -70)], w=3.5, twice=False)
    a.line(spline([(40, -104), (40, -150), (110, -150), (110, -104)]), w=5) if empty else None
    return a.wash([rect(0, -90, 150, 22)], WOOD, a=0.7, dx=2, dy=2)


def bulb(r=60):
    """An idea."""
    g = spline([(-r * 0.36, r * 0.98), (-r * 0.46, r * 0.62), (-r * 0.92, r * 0.16), (-r * 0.86, -r * 0.54), (0, -r), (r * 0.86, -r * 0.54), (r * 0.92, r * 0.16), (r * 0.46, r * 0.62), (r * 0.36, r * 0.98)])
    a = Art().line(g, w=5.5).line([(-r * 0.36, r * 0.98), (r * 0.36, r * 0.98)], w=4.5).line([(-r * 0.32, r * 1.18), (r * 0.32, r * 1.18)], w=4.5, twice=False).line([(-r * 0.2, r * 1.36), (r * 0.2, r * 1.36)], w=4.5, twice=False)
    a.line(spline([(-r * 0.2, r * 0.9), (-r * 0.30, r * 0.1), (0, r * 0.34), (r * 0.30, r * 0.1), (r * 0.2, r * 0.9)]), w=3.5, twice=False, a=0.8)
    for t in (-150, -120, -90, -60, -30):
        q = math.radians(t)
        a.line([(r * 1.28 * math.cos(q), r * 1.22 * math.sin(q)), (r * 1.62 * math.cos(q), r * 1.56 * math.sin(q))], w=5, c=CORAL, twice=False)
    return a.wash([g], YELLOW, a=0.86)


def warning(s=150):
    p = [(0, s * 0.88), (s / 2, 0), (s, s * 0.88)]
    a = Art().line(rounded_poly(p, 14), w=6.5, close=True).line([(s / 2, s * 0.30), (s / 2, s * 0.58)], w=10, twice=False).line(ellipse(s / 2, s * 0.72, 3), w=9, close=True, twice=False)
    return a.wash([rounded_poly(p, 14)], (250, 190, 60), a=0.86)


def rounded_poly(p, r):
    """A polygon with its corners rounded."""
    out = []
    n = len(p)
    for i in range(n):
        a, b, c = p[i - 1], p[i], p[(i + 1) % n]
        da, dc = math.dist(a, b), math.dist(c, b)
        s = (b[0] + (a[0] - b[0]) * r / da, b[1] + (a[1] - b[1]) * r / da)
        e = (b[0] + (c[0] - b[0]) * r / dc, b[1] + (c[1] - b[1]) * r / dc)
        out += [((1 - t) ** 2 * s[0] + 2 * t * (1 - t) * b[0] + t * t * e[0], (1 - t) ** 2 * s[1] + 2 * t * (1 - t) * b[1] + t * t * e[1]) for t in (0, 0.25, 0.5, 0.75, 1)]
    return out


def podium(w=190, h=230):
    """A speaker's stand on y = 0 with a microphone."""
    p = [(0, -h), (w, -h), (w * 0.86, 0), (w * 0.14, 0)]
    a = Art().line(p, w=5.5, close=True).line([(-12, -h), (w + 12, -h), (w + 12, -h - 18), (-12, -h - 18)], w=5, close=True).line(spline([(w * 0.5, -h - 18), (w * 0.52, -h - 54), (w * 0.70, -h - 76)]), w=4, twice=False).line(ellipse(w * 0.73, -h - 80, 11), w=5, close=True, twice=False)
    return a.wash([p, rect(-12, -h - 18, w + 24, 18)], WOOD, a=0.70)


def closedbook(w=230, h=300, c=TEAL):
    """A book standing face to us; its title is lettering, added by the page."""
    a = Art().line(rounded(0, 0, w, h, 8), w=6, close=True).line([(24, 2), (24, h - 2)], w=3.5, twice=False, a=0.8).line(rect(44, 26, w - 68, h - 52), w=3, close=True, twice=False, a=0.6)
    a.line([(6, h + 9), (w + 8, h + 9), (w + 8, 10)], w=4, twice=False)
    return a.wash([rounded(0, 0, w, h, 8)], c, a=0.80).wash([rect(0, 0, 24, h)], (40, 60, 70), a=0.26, dx=2, dy=2, edge=0.1)


def plant(kind=0):
    """A potted plant, on y = 0: 0 leaves, 1 a flower, 2 a cactus."""
    pot = [(-46, -74), (46, -74), (34, 0), (-34, 0)]
    a = Art().line(pot, w=5.5, close=True).line([(-54, -92), (54, -92), (54, -74), (-54, -74)], w=5, close=True)
    green = []
    if kind == 0:
        for x0, x1, y1, b in ((-6, -84, -210, -40), (0, -30, -260, -20), (4, 34, -250, 22), (8, 88, -196, 42)):
            leaf = spline([(x0, -92), ((x0 + x1) / 2 - b * 0.5, (-92 + y1) / 2 - 12), (x1, y1), ((x0 + x1) / 2 + 30, (-92 + y1) / 2 + 12)], close=True)
            a.line(leaf, w=4.5).line(spline([(x0 + 4, -98), ((x0 + x1) / 2 + 8, (-92 + y1) / 2), (x1, y1)]), w=2.8, twice=False, a=0.6)
            green.append(leaf)
    elif kind == 1:
        a.line(spline([(0, -92), (6, -150), (-2, -206)]), w=5)
        for s in (-1, 1):
            leaf = spline([(2, -128), (s * 34, -166), (s * 72, -164), (s * 48, -132)], close=True)
            a.line(leaf, w=4.5)
            green.append(leaf)
        petals = [ellipse(-2 + 30 * math.cos(math.radians(60 * k)), -236 + 30 * math.sin(math.radians(60 * k)), 20, 20) for k in range(6)]
        for q in petals:
            a.line(q, w=4, close=True, twice=False)
        a.line(ellipse(-2, -236, 14), w=4, close=True, twice=False)
        a.wash(petals, ROSE, a=0.85, dx=2, dy=2).wash([ellipse(-2, -236, 14)], YELLOW, a=0.95, dx=1, dy=1)
    else:
        body = rounded(-34, -240, 68, 150, 32)
        arm = spline([(34, -150), (64, -150), (66, -196)])
        a.line(body, w=5.5, close=True).line(arm, w=16, twice=False, c=(110, 146, 104)).line(arm, w=4, twice=False)
        for x in (-14, 8):
            a.line([(x, -222), (x, -106)], w=2.6, twice=False, a=0.55)
        green.append(body)
    if green:
        a.wash(green, GREEN, a=0.84, dx=3, dy=3)
    return a.wash([pot, rect(-54, -92, 108, 18)], (196, 112, 80), a=0.78)


def leafpage(w=260, h=330):
    """A botanist's page: a pressed leaf and its notes."""
    a = sheet(w, h, 0, False)
    a.line(spline([(w * 0.5, h * 0.62), (w * 0.49, h * 0.4), (w * 0.52, h * 0.14)]), w=4)
    lf = []
    for s in (-1, 1):
        for y in (0.50, 0.38, 0.26):
            q = spline([(w * 0.5, h * y), (w * (0.5 + s * 0.16), h * (y - 0.09)), (w * (0.5 + s * 0.30), h * (y - 0.05)), (w * (0.5 + s * 0.15), h * (y + 0.02))], close=True)
            a.line(q, w=3.5, twice=False)
            lf.append(q)
    for k in (0.72, 0.79, 0.86):
        a.line([(w * 0.14, h * k), (w * (0.84 if k < 0.8 else 0.6), h * k)], w=3, twice=False, a=0.6)
    return a.wash(lf, GREEN, a=0.8, dx=2, dy=2)


def skyline(w=1500):
    """New York as a row of towers, on y = 0."""
    a = Art()
    x = 0
    for i, (bw, bh, c, roof) in enumerate(((150, 250, BLUE, 'flat'), (120, 360, DUSK, 'step'), (170, 300, GREY, 'flat'), (150, 470, BLUE, 'point'), (190, 330, SAND, 'step'), (130, 420, GREY, 'flat'), (160, 280, DUSK, 'flat'), (140, 390, BLUE, 'step'), (170, 240, SAND, 'flat'))):
        if x + bw > w:
            break
        a.add(tower(bw, bh, c, 5 if bh > 300 else 4, 3 if bw > 140 else 2, roof), x, 0)
        x += bw + 14
    return a


def polaroid(w=230, h=270, c=(206, 222, 226)):
    """An instant photo; whoever is in it is drawn by the page."""
    a = Art().line(rect(0, 0, w, h), w=5, close=True).line(rect(16, 16, w - 32, h - 82), w=4, close=True, twice=False)
    a.wash([rect(10, 12, w, h)], GREY, a=0.30, dx=0, dy=0, edge=0.05, rag=0.6)
    a.wash([rect(0, 0, w, h)], (254, 251, 244), a=0.98, dx=0, dy=0, clean=True, edge=0.08, rag=0.4)
    return a.wash([rect(16, 16, w - 32, h - 82)], c, a=0.66, dx=0, dy=0, edge=0.15)


def phone(w=330, h=640, c=(70, 74, 92)):
    """A smartphone, its screen left as paper."""
    a = Art().line(rounded(0, 0, w, h, 42), w=7, close=True).line(rounded(16, 44, w - 32, h - 92, 14), w=3.5, close=True, twice=False)
    a.line([(w * 0.40, 23), (w * 0.60, 23)], w=5, twice=False).line(ellipse(w / 2, h - 24, 11), w=3.5, close=True, twice=False)
    a.wash([rounded(16, 44, w - 32, h - 92, 14)], (254, 251, 244), a=0.98, dx=0, dy=0, clean=True, edge=0.05, rag=0.3)
    return a.wash([rounded(0, 0, w, h, 42)], c, a=0.78, dx=0, dy=0, holes=[rounded(16, 44, w - 32, h - 92, 14)], edge=0.15)


def iceberg():
    """Small talk above the water, the deep talk under it: 620 wide, the water line at y = 0."""
    top = [(-120, 0), (-84, -70), (-30, -96), (20, -150), (74, -84), (128, -60), (156, 0)]
    under = [(-190, 6), (-240, 90), (-196, 190), (-110, 268), (-10, 336), (96, 282), (196, 196), (250, 96), (210, 6)]
    a = Art().line(spline([(-330, 4), (-200, -5), (-60, 5), (90, -4), (220, 5), (340, -2)]), w=5.5).line(top, w=5.5).line(under, w=5.5)
    a.line([(-30, -96), (-6, 0)], w=3, twice=False, a=0.6).line([(20, -150), (40, -60), (30, 0)], w=3, twice=False, a=0.6).line([(-110, 30), (-60, 150), (-10, 336)], w=3, twice=False, a=0.5).line([(110, 26), (90, 160), (-10, 336)], w=3, twice=False, a=0.5)
    a.wash([top], (226, 238, 244), a=0.92, dx=2, dy=2, edge=0.2)
    a.wash([rect(-330, 2, 670, 350)], (92, 148, 180), a=0.42, dx=0, dy=0, soft=True, edge=0)
    return a.wash([under], TEAL, a=0.66)


def weather():
    """A sun behind a cloud: small talk. 220 x 150."""
    c = spline([(40, 140), (8, 118), (24, 82), (62, 82), (80, 50), (128, 48), (148, 80), (190, 84), (204, 116), (180, 140)]) + [(40, 140)]
    a = Art().line(ellipse(140, 44, 34, 34, -190, 40), w=5)
    for t in (-170, -130, -90, -50, -10):
        q = math.radians(t)
        a.line([(140 + 46 * math.cos(q), 44 + 46 * math.sin(q)), (140 + 64 * math.cos(q), 44 + 64 * math.sin(q))], w=4.5, twice=False)
    a.line(c, w=5.5)
    return a.wash([ellipse(140, 44, 34)], YELLOW, a=0.85).wash([c], (222, 230, 236), a=0.95, dx=2, dy=2, clean=True, edge=0.14)


def bikeshop():
    """A small shop front of the 1890s, 760 wide, on y = 0; its sign is lettering, added by the page."""
    a = Art().line([(0, 0), (0, -400), (760, -400), (760, 0)], w=6).line([(-18, -400), (778, -400), (760, -440), (0, -440)], w=5.5, close=True)
    a.line(rect(60, -380, 640, 78), w=5, close=True)
    awn = [(40, -286), (720, -286), (756, -222), (4, -222)]
    a.line(awn, w=5, close=True)
    for k in range(1, 8):
        a.line([(40 + 85 * k, -286), (4 + 94 * k, -222)], w=3, twice=False, a=0.7)
    w1, w2, dr = rect(40, -196, 230, 160), rect(490, -196, 230, 160), rect(316, -204, 128, 204)
    for q in (w1, w2):
        a.line(q, w=5, close=True)
    a.line(dr, w=5, close=True).line(rect(336, -184, 88, 90), w=3.5, close=True, twice=False).line([(424, -84), (424, -70)], w=6, twice=False).line([(-40, 2), (800, 2)], w=5)
    a.wash([rect(0, -400, 760, 400)], (206, 160, 124), a=0.62, holes=[w1, w2, dr, rect(60, -380, 640, 78), awn])
    a.wash([awn], TEAL, a=0.62, dx=2, dy=2).wash([rect(60, -380, 640, 78)], CREAM, a=0.95, dx=2, dy=2, clean=True).wash([w1, w2], (200, 220, 226), a=0.62, dx=2, dy=2)
    a.add(bicycle(), 72, -44, 0.42).add(bicycle(), 520, -44, 0.42)
    return a.wash([dr], WOOD, a=0.72, dx=2, dy=2)


def flyer():
    """The aeroplane of 1903, seen a little from the front: two wings, struts, a rudder, a pilot lying down. 900 x 300, centre (0, 0)."""
    a = Art()
    up = [(-430, -96), (430, -120), (444, -92), (-418, -66)]
    lo = [(-430, 44), (430, 20), (444, 48), (-418, 74)]
    a.line(up, w=5.5, close=True).line(lo, w=5.5, close=True)
    for k in range(8):
        x = -400 + 116 * k
        yu, yl = -80 - 0.028 * (x + 430), 52 - 0.028 * (x + 430)
        a.line([(x, yu + 6), (x + 4, yl)], w=3.8, twice=False)
        if k < 7:
            a.line([(x, yu + 6), (x + 116, yl)], w=1.8, twice=False, a=0.45).line([(x + 116, yu + 6), (x, yl)], w=1.8, twice=False, a=0.45)
    a.line([(-90, 60), (-300, 118), (-350, 96)], w=4, twice=False).line([(-60, 62), (-280, 142), (-340, 122)], w=4, twice=False).line([(-404, 84), (-272, 100), (-260, 122), (-396, 104)], w=4.5, close=True)
    a.line([(80, -76), (290, -140)], w=3.5, twice=False).line([(80, 40), (290, -40)], w=3.5, twice=False).line([(284, -190), (334, -196), (338, -30), (288, -24)], w=4.5, close=True)
    for x in (-160, 150):
        a.line([(x, -58), (x + 8, 34)], w=6, twice=False).line(ellipse(x + 4, -12, 11, 56), w=2.4, close=True, twice=False, a=0.4)
    a.line(rect(20, 0, 58, 34), w=4, close=True, twice=False)
    a.line(ellipse(-52, 12, 13), w=5, close=True, twice=False).line([(-40, 18), (14, 26)], w=8, twice=False)
    a.line(spline([(-190, 104), (0, 112), (170, 92)]), w=4.5, twice=False)
    a.wash([up, lo], (244, 228, 192), a=0.90, edge=0.25).wash([[(-404, 84), (-272, 100), (-260, 122), (-396, 104)], [(284, -190), (334, -196), (338, -30), (288, -24)]], (244, 228, 192), a=0.85, dx=2, dy=2)
    return a.wash([rect(20, 0, 58, 34)], DARK, a=0.7, dx=1, dy=1)


def dunes(w=1700):
    """Sand hills by the sea; the ground line is about y = 0."""
    p = spline([(0, 0), (w * 0.14, -34), (w * 0.30, -10), (w * 0.52, -4), (w * 0.72, -28), (w * 0.88, -74), (w, -50)])
    q = spline([(w * 0.62, -20), (w * 0.78, -110), (w * 0.92, -150), (w, -128)])
    a = Art().light(q, w=3.5).line(p, w=5.5)
    for x in (0.10, 0.36, 0.60):
        a.line(spline([(w * x, 40), (w * (x + 0.05), 34), (w * (x + 0.11), 42)]), w=3, twice=False, a=0.5)
    a.wash([[*q, (w, 10), (w * 0.62, 10)]], (222, 198, 150), a=0.5, dx=0, dy=0)
    return a.wash([[*p, (w, 120), (0, 120)]], (232, 206, 150), a=0.66, dx=0, dy=0, dry=0.4)


def paperplane(s=1.0):
    p = [(0, 40), (150, 0), (62, 104), (54, 62)]
    a = Art().line([(q[0] * s, q[1] * s) for q in p], w=5.5, close=True).line([(150 * s, 0), (54 * s, 62 * s)], w=4, twice=False)
    return a.wash([[(q[0] * s, q[1] * s) for q in p]], CREAM, a=0.95, dx=3, dy=3, clean=True, edge=0.15)


def bookrow(n=6, seed=2, h=170):
    """Books on a shelf, their feet on y = 0."""
    import random
    q, a, x = random.Random(seed), Art(), 0
    for i in range(n):
        w, k = q.uniform(30, 54), h * q.uniform(0.74, 1.0)
        c = (TEAL, OCHRE, ROSE, BLUE, DUSK, OLIVE, (190, 96, 78))[(i + seed) % 7]
        a.line(rect(x, -k, w, k), w=4.5, close=True, twice=False).line([(x + 6, -k * 0.8), (x + w - 6, -k * 0.8)], w=3, twice=False, a=0.7)
        a.wash([rect(x, -k, w, k)], c, a=0.76, dx=2, dy=2)
        x += w + 3
    return a


def shelves(w=560, h=520, rows=3, gap=None):
    """A bookshop's shelf, on y = 0. `gap` = (row, x0, x1): an empty place on it."""
    a = Art().line(rect(0, -h, w, h), w=6, close=True)
    a.wash([rect(0, -h, w, h)], WOOD, a=0.42)
    for r in range(rows):
        y = -h + (r + 1) * h / rows
        a.line([(0, y), (w, y)], w=5)
        x, k = 14, 0
        while x < w - 60:
            if gap and gap[0] == r and gap[1] - 40 < x < gap[2]:
                x = gap[2]
                continue
            n = 3
            b = bookrow(n, seed=3 + r * 5 + k, h=h / rows * 0.80)
            bw = max(p[0] for l in b.lines for p in l['p'])
            if x + bw > w - 8 or (gap and gap[0] == r and x < gap[1] and x + bw > gap[1]):
                x += 30
                k += 1
                if k > 40:
                    break
                continue
            a.add(b, x, y - 2)
            x += bw + 8
            k += 1
    return a


def booklet(w=260, h=350, c=OCHRE):
    """The guide: a booklet with a spiral; its title is lettering, added by the page."""
    a = Art().line(rounded(0, 0, w, h, 12), w=6, close=True).line(rect(w * 0.16, h * 0.14, w * 0.70, h * 0.34), w=4, close=True, twice=False)
    for k in range(9):
        y = h * (0.08 + 0.105 * k)
        a.line(ellipse(0, y, 13, 7, 40, 320, 4), w=4, twice=False)
    for k in (0.60, 0.68, 0.76):
        a.line([(w * 0.18, h * k), (w * (0.84 if k < 0.7 else 0.6), h * k)], w=3.5, twice=False, a=0.6)
    a.wash([rounded(8, 12, w, h, 12)], GREY, a=0.32, dx=0, dy=0, edge=0.05)
    return a.wash([rounded(0, 0, w, h, 12)], c, a=0.82, dx=2, dy=2).wash([rect(w * 0.16, h * 0.14, w * 0.70, h * 0.34)], CREAM, a=0.96, dx=1, dy=1, clean=True)


def mask():
    """A theatre mask on a stick: a question that is only an act. 190 x 240."""
    p = spline([(8, 20), (60, 34), (95, 36), (130, 34), (182, 20), (184, 96), (152, 158), (95, 188), (38, 158), (6, 96)], close=True)
    e1, e2 = spline([(40, 82), (62, 68), (82, 84), (60, 92)], close=True), spline([(108, 84), (128, 68), (150, 82), (130, 92)], close=True)
    m = spline([(52, 122), (95, 142), (138, 122), (95, 164)], close=True)
    a = Art().line(p, w=6).line(e1, w=4, twice=False).line(e2, w=4, twice=False).line(m, w=4.5, twice=False).line([(182, 100), (226, 250)], w=8, twice=False)
    return a.wash([p], (238, 214, 180), a=0.9, holes=[e1, e2, m]).wash([e1, e2, m], DARK, a=0.7, dx=1, dy=1)


def eye(w=190):
    p = spline([(0, 0), (w * 0.24, -w * 0.20), (w * 0.5, -w * 0.27), (w * 0.76, -w * 0.20), (w, 0), (w * 0.76, w * 0.18), (w * 0.5, w * 0.24), (w * 0.24, w * 0.18)], close=True)
    a = Art().line(p, w=5.5).line(ellipse(w / 2, -w * 0.01, w * 0.15), w=5, close=True).line(ellipse(w / 2, -w * 0.01, w * 0.055), w=w * 0.07, close=True, twice=False)
    return a.wash([p], (254, 251, 244), a=0.96, dx=1, dy=1, clean=True).wash([ellipse(w / 2, -w * 0.01, w * 0.15)], TEAL, a=0.8, dx=1, dy=1)


def lantern():
    """A hanging lantern, its ring at (0, 0): 150 wide, 330 tall."""
    a = Art().line(ellipse(0, 12, 12), w=5, close=True, twice=False).line([(0, 24), (0, 48)], w=4.5, twice=False)
    cap = spline([(-58, 118), (-46, 82), (0, 48), (46, 82), (58, 118)]) + [(-58, 118)]
    body = [(-58, 118), (58, 118), (44, 268), (-44, 268)]
    foot = [(-52, 268), (52, 268), (34, 304), (-34, 304)]
    a.line(cap, w=5.5).line(body, w=5.5, close=True).line(foot, w=5, close=True).line([(-20, 120), (-15, 266)], w=3.5, twice=False).line([(20, 120), (15, 266)], w=3.5, twice=False)
    a.line(spline([(0, 246), (-12, 220), (0, 188), (12, 220), (0, 246)]), w=4, twice=False)
    a.wash([ellipse(0, 200, 170, 190)], (255, 224, 130), a=0.46, dx=0, dy=0, soft=True, edge=0)
    return a.wash([cap, foot], OCHRE, a=0.88, dx=2, dy=2).wash([body], (255, 226, 140), a=0.72, dx=2, dy=2).wash([spline([(0, 246), (-12, 220), (0, 188), (12, 220)], close=True)], (240, 140, 50), a=0.9, dx=0, dy=0)


def rosette(r=70, c=TEAL):
    """An eight-point star of the Arabic geometric pattern."""
    sq = lambda t: [(r * math.cos(math.radians(t + 90 * k)), r * math.sin(math.radians(t + 90 * k))) for k in range(4)]
    a = Art().line(sq(45), w=4.5, close=True).line(sq(0), w=4.5, close=True).line(ellipse(0, 0, r * 0.40), w=3.5, close=True, twice=False)
    return a.wash([sq(45), sq(0)], c, a=0.52, dx=2, dy=2, holes=[ellipse(0, 0, r * 0.40)])


def openbook(w=560):
    """A large open book seen from the front, 0.42 w tall: its text is lettering, added by the page."""
    h = w * 0.42
    l = spline([(w / 2, h * 0.10), (w * 0.38, 0), (w * 0.18, 0), (0, h * 0.07)]) + [(0, h * 0.93)] + spline([(0, h * 0.93), (w * 0.18, h * 0.86), (w * 0.38, h * 0.87), (w / 2, h)])
    r = [(w - x, y) for x, y in l]
    a = Art().line(l, w=5.5).line(r, w=5.5).line([(w / 2, h * 0.10), (w / 2, h)], w=4.5).line(spline([(-14, h * 0.97), (w * 0.24, h * 0.94), (w / 2, h * 1.06), (w * 0.76, h * 0.94), (w + 14, h * 0.97)]), w=4.5, twice=False)
    return a.wash([[*l], [*r]], (254, 249, 236), a=0.97, dx=0, dy=0, clean=True, edge=0.12)


def tv(w=520, h=310):
    """A frame for a video: 16:9, left empty for the end screen."""
    a = Art().line(rounded(0, 0, w, h, 22), w=7, close=True).line(rounded(14, 14, w - 28, h - 28, 14), w=3, close=True, twice=False, a=0.7)
    return a.wash([rounded(12, 14, w, h, 22)], GREY, a=0.30, dx=0, dy=0, edge=0.05).wash([rounded(0, 0, w, h, 22)], (252, 247, 236), a=0.92, dx=0, dy=0, clean=True, edge=0.10)


def comment(w=520, h=190):
    """A comment box: a round picture and two lines."""
    a = Art().line(rounded(0, 0, w, h, 24), w=5.5, close=True).line(ellipse(w - 62, 62, 34), w=4.5, close=True, twice=False).line([(w - 120, 48), (w - 300, 48)], w=5, twice=False, a=0.8)
    a.line([(w - 120, 92), (40, 92)], w=3.5, twice=False, a=0.6).line([(w - 120, 126), (w * 0.34, 126)], w=3.5, twice=False, a=0.6)
    return a.wash([rounded(0, 0, w, h, 24)], CREAM, a=0.95, dx=3, dy=3, clean=True, edge=0.12).wash([ellipse(w - 62, 62, 34)], TEAL, a=0.75, dx=2, dy=2)


def steps(n=3, w=230, h=90, c=(OCHRE, ROSE, TEAL)):
    """Stairs going up to the left; the bottom right corner is (0, 0)."""
    a = Art()
    pts = [(0, 0)]
    for k in range(n):
        pts += [(-w * k, -h * (k + 1)), (-w * (k + 1), -h * (k + 1))]
    pts += [(-w * n, 0)]
    a.line(pts, w=6, close=True)
    for k in range(n):
        a.wash([rect(-w * (k + 1), -h * (k + 1), w, h * (k + 1))], c[k % len(c)], a=0.66, dx=2, dy=2)
    return a


def tie(s=1.0):
    p = [(-12, 0), (12, 0), (8, 18), (20, 74), (0, 98), (-20, 74), (-8, 18)]
    q = [(x * s, y * s) for x, y in p]
    return Art().line(q, w=4, close=True).line([(-8 * s, 18 * s), (8 * s, 18 * s)], w=3.5, twice=False).wash([q], CORAL, a=0.85, dx=1, dy=1)


def scales(w=300, tilt=0.0):
    """A balance on y = 0; `tilt` in degrees, the left pan goes down when it is positive."""
    t = math.radians(tilt)
    a = Art().line([(-60, 0), (60, 0)], w=7).line([(0, 0), (0, -240)], w=6).line(ellipse(0, -250, 10), w=5, close=True, twice=False)
    ends = [(-w / 2 * math.cos(t), -240 + w / 2 * math.sin(t)), (w / 2 * math.cos(t), -240 - w / 2 * math.sin(t))]
    a.line(ends, w=6)
    for x, y in ends:
        a.line([(x, y), (x - 50, y + 96)], w=3, twice=False).line([(x, y), (x + 50, y + 96)], w=3, twice=False).line(spline([(x - 58, y + 96), (x - 34, y + 118), (x + 34, y + 118), (x + 58, y + 96)]) + [(x - 58, y + 96)], w=5)
        a.wash([spline([(x - 58, y + 96), (x - 34, y + 118), (x + 34, y + 118), (x + 58, y + 96)], close=True)], OCHRE, a=0.8, dx=2, dy=2)
    return a


def crossroad(w=420, h=320):
    """One road that becomes two: it starts at (0, h) and ends at (-w/2, 0) and (w/2, 0)."""
    a = Art()
    for s in (-1, 1):
        a.line(spline([(s * 34, h), (s * 34, h * 0.62), (s * (w / 2 + 30), 0)]), w=5.5).line(spline([(0, h * 0.46), (s * w * 0.18, h * 0.26), (s * (w / 2 - 34), 0)]), w=5.5)
    a.wash([[*spline([(34, h), (34, h * 0.62), (w / 2 + 30, 0)]), (w / 2 - 34, 0), *spline([(w / 2 - 34, 0), (w * 0.18, h * 0.26), (0, h * 0.46)]), *spline([(0, h * 0.46), (-w * 0.18, h * 0.26), (-w / 2 + 34, 0)]), (-w / 2 - 30, 0), *spline([(-w / 2 - 30, 0), (-34, h * 0.62), (-34, h)])]], SAND, a=0.6, dx=2, dy=2)
    return a


def key(w=150):
    a = Art().line(ellipse(0, 0, 34), w=7, close=True).line(ellipse(0, 0, 13), w=4.5, close=True, twice=False).line([(34, 0), (w, 0)], w=9, twice=False).line([(w - 14, 0), (w - 14, 26)], w=8, twice=False).line([(w - 42, 0), (w - 42, 20)], w=8, twice=False)
    return a.wash([ellipse(0, 0, 34)], YELLOW, a=0.86, holes=[ellipse(0, 0, 13)])


def curtainline(w=700):
    """A wavy loose line, under a scene."""
    return Art().light(spline([(0, 0), (w * 0.25, -8), (w * 0.5, 6), (w * 0.75, -6), (w, 2)]), w=4)


def peoplegrid(cols=20, rows=6, dx=44, dy=70, c=(150, 139, 127), wash=BLUE):
    """A crowd as rows of tiny people: a study's volunteers."""
    a = Art()
    for j in range(rows):
        for i in range(cols):
            x, y = i * dx + (dx / 2 if j % 2 else 0), j * dy
            a.line(ellipse(x, y, 7, None, 0, 360, 5), w=3.4, close=True, twice=False, c=c, wob=0.5).line([(x, y + 8), (x, y + 30)], w=3.4, twice=False, c=c, wob=0.5).line([(x - 9, y + 17), (x + 9, y + 17)], w=2.8, twice=False, c=c, wob=0.4).line([(x - 7, y + 46), (x, y + 30), (x + 7, y + 46)], w=3, twice=False, c=c, wob=0.4)
    return a.wash([rect(-24, -20, cols * dx + 30, rows * dy + 6)], wash, a=0.20, dx=0, dy=0, soft=True, edge=0)


def gauge(r=130):
    """A dial from green to red, centre (0, 0); its needle is another drawing."""
    a = Art().line(ellipse(0, 0, r, None, 180, 360), w=6).line(ellipse(0, 0, r * 0.66, None, 180, 360), w=4, twice=False).line([(-r, 0), (-r * 0.66, 0)], w=5).line([(r, 0), (r * 0.66, 0)], w=5)
    band = lambda a0, a1: ellipse(0, 0, r, None, a0, a1) + ellipse(0, 0, r * 0.66, None, a1, a0)
    return a.wash([band(180, 250)], GREEN, a=0.82, dx=0, dy=0, edge=0.1).wash([band(250, 306)], YELLOW, a=0.85, dx=0, dy=0, edge=0.1).wash([band(306, 360)], CORAL, a=0.85, dx=0, dy=0, edge=0.1)


def newspaper(w=340, h=420):
    """A page of an old magazine: heading, a picture, two columns."""
    a = Art().line(rect(0, 0, w, h), w=5.5, close=True).line([(24, 34), (w - 24, 34)], w=9, twice=False).line([(24, 58), (w - 24, 58)], w=3, twice=False)
    a.line(rect(24, 78, w * 0.42, h * 0.28), w=4, close=True, twice=False)
    for i in range(6):
        a.line([(w * 0.56, 90 + i * 22), (w - 24, 90 + i * 22)], w=3, twice=False, a=0.6)
    for i in range(8):
        y = h * 0.52 + i * h * 0.053
        a.line([(24, y), (w * 0.47, y)], w=3, twice=False, a=0.6).line([(w * 0.54, y), (w - 24, y)], w=3, twice=False, a=0.6)
    return a.wash([rect(0, 0, w, h)], (240, 224, 188), a=0.86, dx=3, dy=3).wash([rect(24, 78, w * 0.42, h * 0.28)], GREY, a=0.5, dx=1, dy=1)


def torii(w=230, h=200):
    """A Japanese gate, on y = 0: Japan."""
    a = Art().line([(w * 0.16, 0), (w * 0.20, -h * 0.86)], w=10).line([(w * 0.84, 0), (w * 0.80, -h * 0.86)], w=10).line(spline([(-14, -h * 1.02), (w * 0.5, -h * 0.93), (w + 14, -h * 1.02)]), w=13).line([(w * 0.10, -h * 0.68), (w * 0.90, -h * 0.68)], w=9)
    return a.wash([[(-14, -h * 1.05), (w + 14, -h * 1.05), (w + 8, -h * 0.88), (-8, -h * 0.88)], rect(w * 0.10, -h * 0.72, w * 0.80, h * 0.08), rect(w * 0.14, -h * 0.88, w * 0.08, h * 0.88), rect(w * 0.78, -h * 0.88, w * 0.08, h * 0.88)], (206, 74, 54), a=0.8, dx=2, dy=2)


def stackcash(n=6, w=230):
    """Bundles of banknotes, the lowest on y = 0."""
    a = Art()
    for k in range(n):
        y, x = -(k + 1) * 44, 6 * math.sin(k * 1.7)
        a.line([(x, y + 14), (x + 34, y), (x + w + 34, y), (x + w, y + 14), (x, y + 14)], w=4, twice=False).line(rect(x, y + 14, w, 30), w=4.5, close=True, twice=False).line([(x + w, y + 44), (x + w + 34, y + 30), (x + w + 34, y)], w=4, twice=False)
        a.wash([rect(x, y + 14, w, 30), [(x, y + 14), (x + 34, y), (x + w + 34, y), (x + w, y + 14)], [(x + w, y + 14), (x + w + 34, y), (x + w + 34, y + 30), (x + w, y + 44)]], GREEN, a=0.74, dx=1, dy=1, edge=0.15).wash([rect(x + w * 0.40, y + 14, w * 0.18, 30)], CREAM, a=0.9, dx=0, dy=0, clean=True)
    return a


def chain(n=4, r=26):
    a = Art()
    for k in range(n):
        a.line(ellipse(k * r * 1.5, 0, r, r * 0.62), w=6, close=True, twice=False)
    return a.wash([ellipse(k * r * 1.5, 0, r, r * 0.62) for k in range(n)], GREY, a=0.5, holes=[ellipse(k * r * 1.5, 0, r * 0.66, r * 0.34) for k in range(n)], dx=1, dy=1)


def ruler(w=460, h=70):
    a = Art().line(rect(0, 0, w, h), w=5.5, close=True)
    for k in range(1, 23):
        a.line([(w * k / 23, 0), (w * k / 23, h * (0.52 if k % 5 == 0 else 0.30))], w=3, twice=False)
    return a.wash([rect(0, 0, w, h)], (246, 214, 130), a=0.82)


def snooze():
    """Letters of sleep."""
    a = Art()
    for x, y, s in ((0, 0, 30), (40, -44, 22), (70, -78, 15)):
        a.line([(x, y - s), (x + s, y - s), (x, y), (x + s, y)], w=5, twice=False)
    return a


def smiley(r=60, c=YELLOW, happy=True):
    a = Art().line(ellipse(0, 0, r), w=5.5, close=True).line(ellipse(-r * 0.34, -r * 0.18, r * 0.07), w=6, close=True, twice=False).line(ellipse(r * 0.34, -r * 0.18, r * 0.07), w=6, close=True, twice=False)
    s = 1 if happy else -1
    a.line(spline([(-r * 0.48, r * (0.26 if happy else 0.56)), (0, r * (0.26 if happy else 0.56) + s * r * 0.30), (r * 0.48, r * (0.26 if happy else 0.56))]), w=5.5, twice=False)
    return a.wash([ellipse(0, 0, r)], c, a=0.82)


def market(w=460, h=280):
    """A price line that goes up and down and ends where it began (never a promise)."""
    a = Art().line([(0, 0), (0, h), (w, h)], w=6)
    pts = [(0.04, 0.56), (0.13, 0.34), (0.21, 0.52), (0.31, 0.22), (0.42, 0.62), (0.52, 0.40), (0.61, 0.72), (0.72, 0.36), (0.82, 0.58), (0.94, 0.50)]
    a.line([(w * x, h * y) for x, y in pts], w=6.5, c=CORAL)
    for x, y in pts[1::2]:
        a.line(ellipse(w * x, h * y, 6), w=5, close=True, twice=False, c=CORAL)
    for k in (0.25, 0.5, 0.75):
        a.line([(6, h * k), (w * 0.96, h * k)], w=2, twice=False, a=0.35)
    return a.wash([rect(4, 4, w - 8, h - 8)], BLUE, a=0.22, dx=2, dy=2, edge=0.1)


def pause(r=70):
    a = Art().line(ellipse(0, 0, r), w=6, close=True).line([(-r * 0.26, -r * 0.42), (-r * 0.26, r * 0.42)], w=r * 0.24, twice=False).line([(r * 0.26, -r * 0.42), (r * 0.26, r * 0.42)], w=r * 0.24, twice=False)
    return a.wash([ellipse(0, 0, r)], CORAL, a=0.55)


def stains(w=60, h=90):
    """Marks on a shirt."""
    return Art().wash([ellipse(w * 0.2, h * 0.2, 9, 7), ellipse(w * 0.66, h * 0.36, 12, 8), ellipse(w * 0.34, h * 0.68, 10, 9), ellipse(w * 0.8, h * 0.78, 8, 7)], (104, 82, 58), a=0.85, dx=0, dy=0, edge=0.3)


def noterow(n=10, w=150, h=84, gap=14, cols=5):
    """n banknotes in rows."""
    a = Art()
    for i in range(n):
        a.add(note(w, h), i % cols * (w + gap), i // cols * (h + gap))
    return a


def questioncard(w=420, h=190, c=(255, 222, 122)):
    return Art().line(rounded(0, 0, w, h, 26), w=6, close=True).wash([rounded(0, 0, w, h, 26)], c, a=0.86, dx=3, dy=3, edge=0.18)


def meeting(w=1000, h=170):
    """A plain meeting table with papers on it: its top edge is y = 0, people sit behind it."""
    a = Art().line([(0, 0), (w, 0), (w, 26), (0, 26)], w=6, close=True).line([(50, 28), (50, h + 40)], w=6).line([(w - 50, 28), (w - 50, h + 40)], w=6).line([(50, h - 30), (w - 50, h - 30)], w=4, twice=False)
    sheets = [[(w * x, -2), (w * x + 16, -18), (w * x + 96, -18), (w * x + 84, -2)] for x in (0.10, 0.36, 0.62, 0.84)]
    for q in sheets:
        a.line(q, w=4, close=True, twice=False)
    a.wash([rect(0, 0, w, 26)], WOOD, a=0.85, dx=2, dy=2).wash([rect(50, 26, w - 100, h - 56)], (214, 180, 146), a=0.72, dx=2, dy=2)
    return a.wash(sheets, CREAM, a=0.97, dx=0, dy=0, clean=True, edge=0.1)


def puzzle(s=1.0, c1=TEAL, c2=OCHRE):
    """Two pieces that fit: 200 x 100."""
    k = lambda pts: [(x * s, y * s) for x, y in pts]
    knob = [(100, 34)] + ellipse(114, 50, 19, 19, -140, 140, 14) + [(100, 66)]
    l = [(0, 0), (100, 0), *knob, (100, 100), (0, 100)]
    r = [(100, 0), (200, 0), (200, 100), (100, 100), *reversed(knob)]
    a = Art().line(k(l), w=5.5, close=True).line(k([(100, 0), (200, 0), (200, 100), (100, 100)]), w=5.5)
    return a.wash([k(l)], c1, a=0.78, dx=2, dy=2).wash([k(r)], c2, a=0.80, dx=2, dy=2)


def medal(r=36, c=YELLOW):
    a = Art().line([(-r * 0.7, -r * 2.2), (-r * 0.2, -r * 0.9)], w=5).line([(r * 0.7, -r * 2.2), (r * 0.2, -r * 0.9)], w=5).line([(-r * 0.2, -r * 2.2), (r * 0.1, -r * 0.95)], w=4, twice=False).line([(r * 0.2, -r * 2.2), (-r * 0.1, -r * 0.95)], w=4, twice=False)
    a.line(ellipse(0, 0, r), w=5.5, close=True).line(ellipse(0, 0, r * 0.68), w=3, close=True, twice=False)
    a.wash([[(-r * 0.7, -r * 2.2), (-r * 0.2, -r * 2.2), (r * 0.1, -r * 0.9), (-r * 0.2, -r * 0.9)], [(r * 0.7, -r * 2.2), (r * 0.2, -r * 2.2), (-r * 0.1, -r * 0.9), (r * 0.2, -r * 0.9)]], CORAL, a=0.8, dx=1, dy=1)
    return a.wash([ellipse(0, 0, r)], c, a=0.9, dx=2, dy=2)


def needle(l=100, deg=200, c=INK, w=9):
    """A gauge's needle, its pin at (0, 0): 180 is left, 270 up, 360 right."""
    t = math.radians(deg)
    return Art().line([(-14 * math.cos(t), -14 * math.sin(t)), (l * math.cos(t), l * math.sin(t))], w=w, c=c, twice=False).line(ellipse(0, 0, 11), w=8, close=True, twice=False, c=c)


def lens(r=130):
    """A large magnifier to put over someone."""
    a = Art().line(ellipse(0, 0, r), w=9, close=True).line([(r * 0.72, r * 0.72), (r * 1.55, r * 1.55)], w=20, twice=False)
    return a.wash([ellipse(0, 0, r * 0.96)], (190, 214, 226), a=0.22, dx=0, dy=0, edge=0.3)


def laptop(w=230):
    h = w * 0.62
    a = Art().line(rounded(0, -h, w, h, 10), w=5.5, close=True).line(rect(12, -h + 12, w - 24, h - 24), w=3, close=True, twice=False).line([(-26, 4), (w + 26, 4), (w + 14, 18), (-14, 18)], w=5, close=True)
    return a.wash([rect(12, -h + 12, w - 24, h - 24)], (222, 234, 238), a=0.9, dx=0, dy=0, clean=True).wash([[(-26, 4), (w + 26, 4), (w + 14, 18), (-14, 18)]], GREY, a=0.6, dx=1, dy=1)


def uturn(w=300, h=180, c=CORAL):
    """An arrow that comes back: it starts at (0, 0) and ends at (w, 0)."""
    pts = spline([(0, 0), (-w * 0.04, -h * 0.66), (w * 0.30, -h), (w * 0.78, -h * 0.84), (w * 0.98, -h * 0.24)])
    return Art().line(pts, w=12, c=c, twice=False).line([(w * 0.98 - 34, -h * 0.40), (w, 0), (w * 0.98 + 40, -h * 0.34)], w=12, c=c, twice=False)


def mouse():
    """A small mouse on y = 0, its nose to the left, 230 wide: the fear itself."""
    body = spline([(0, -22), (26, -52), (66, -76), (112, -72), (140, -40), (134, -4), (60, 0), (20, -6)], close=True)
    a = Art().line(body, w=5, close=True).line(spline([(136, -14), (168, -8), (194, -32), (228, -22)]), w=4.5, twice=False).line(ellipse(58, -78, 19), w=4.5, close=True).line(ellipse(27, -34, 3), w=6, close=True, twice=False)
    a.line([(6, -20), (-24, -28)], w=2.6, twice=False).line([(6, -16), (-24, -12)], w=2.6, twice=False)
    return a.wash([body, ellipse(58, -78, 19)], GREY, a=0.78, dx=1, dy=1).wash([ellipse(58, -78, 10)], ROSE, a=0.8, dx=0, dy=0)


def monster(w=640, h=640):
    """The shadow a small fear throws on the wall, on y = 0: round ears, slanted eyes, teeth."""
    k = lambda pts: [(w * x, h * y) for x, y in pts]
    body = spline(k([(0.10, 0), (0.06, -0.26), (0.13, -0.52), (0.30, -0.72), (0.50, -0.77), (0.70, -0.72), (0.87, -0.52), (0.94, -0.26), (0.90, 0)])) + [(w * 0.10, 0)]
    ears = [ellipse(w * x, -h * 0.80, w * 0.155, h * 0.17) for x in (0.21, 0.79)]
    eyes = [k([(0.27, -0.56), (0.44, -0.47), (0.30, -0.43)]), k([(0.73, -0.56), (0.56, -0.47), (0.70, -0.43)])]
    grin = k([(0.27, -0.27), (0.34, -0.33), (0.40, -0.26), (0.46, -0.33), (0.52, -0.26), (0.58, -0.33), (0.64, -0.26), (0.72, -0.33), (0.70, -0.20), (0.50, -0.14), (0.31, -0.19)])
    return Art().wash([*ears, body], (92, 90, 112), a=0.62, holes=[*eyes, grin], dx=0, dy=0, edge=0.16, rag=0.5)


def pricetag(w=190, h=96, c=YELLOW):
    p = [(0, h / 2), (38, 0), (w, 0), (w, h), (38, h)]
    a = Art().line(p, w=5, close=True).line(ellipse(38, h / 2, 8), w=4, close=True, twice=False).line(spline([(36, h / 2), (8, h * 0.16), (-34, -h * 0.26)]), w=3.5, twice=False)
    return a.wash([p], c, a=0.85, dx=2, dy=2)


def post(w=330, h=300, c=(210, 224, 228)):
    """A picture in a phone's feed."""
    return Art().line(rounded(0, 0, w, h, 12), w=4.5, close=True).wash([rounded(0, 0, w, h, 12)], c, a=0.9, dx=0, dy=0, edge=0.15)


def flower(h=120):
    a = Art().line(spline([(0, 0), (4, -h * 0.5), (0, -h)]), w=5, twice=False)
    petals = [ellipse(22 * math.cos(math.radians(t)), -h - 4 + 22 * math.sin(math.radians(t)), 15) for t in range(0, 360, 60)]
    for q in petals:
        a.line(q, w=3.5, close=True, twice=False)
    return a.wash(petals, ROSE, a=0.8, dx=1, dy=1).wash([ellipse(0, -h - 4, 11)], YELLOW, a=0.95, dx=0, dy=0)


def ear(h=170):
    """Someone who listens, or doesn't."""
    k = h / 170
    o = spline([(30 * k, 150 * k), (18 * k, 112 * k), (4 * k, 64 * k), (24 * k, 14 * k), (70 * k, 0), (108 * k, 26 * k), (112 * k, 70 * k), (88 * k, 104 * k), (72 * k, 144 * k), (48 * k, 166 * k), (30 * k, 150 * k)])
    a = Art().line(o, w=5.5).line(spline([(30 * k, 74 * k), (38 * k, 36 * k), (68 * k, 24 * k), (90 * k, 46 * k), (82 * k, 76 * k), (58 * k, 92 * k), (54 * k, 118 * k)]), w=4.5, twice=False)
    return a.wash([o], (236, 200, 168), a=0.75, dx=2, dy=2)


def palm(h=330):
    """A palm tree on y = 0."""
    top = (h * 0.10, -h)
    a = Art().line(spline([(-9, 0), (2, -h * 0.45), (top[0] - 7, top[1])]), w=5.5).line(spline([(11, 0), (20, -h * 0.45), (top[0] + 7, top[1])]), w=5.5)
    for k in range(6):
        y = -h * (0.14 + 0.13 * k)
        a.line([(-6 + 26 * (0.14 + 0.13 * k), y), (12 + 22 * (0.14 + 0.13 * k), y - 7)], w=3, twice=False)
    leaves = []
    for t, l in ((-168, 0.50), (-140, 0.46), (-108, 0.40), (-72, 0.40), (-40, 0.46), (-12, 0.50)):
        c, s, l = math.cos(math.radians(t)), math.sin(math.radians(t)), l * h
        tip = (top[0] + c * l, top[1] + s * l * 0.72 + l * 0.42)
        mid = (top[0] + c * l * 0.55, top[1] + s * l * 0.72)
        q = spline([top, mid, tip]) + spline([tip, (mid[0] - s * 4, mid[1] + h * 0.075), top])
        leaves.append(q)
        a.line(q, w=4.5, twice=False)
    return a.wash([spline([(-9, 0), (2, -h * 0.45), (top[0] - 7, top[1])]) + spline([(top[0] + 7, top[1]), (20, -h * 0.45), (11, 0)])], WOOD, a=0.8, dx=1, dy=1).wash(leaves, GREEN, a=0.78, dx=2, dy=2)


def arch(w=300, h=460, lit=True):
    """A pointed doorway, on y = 0, centred on x = 0; `lit`: light behind it."""
    k = lambda f: spline([(-w * f / 2, 0), (-w * f / 2, -h * 0.60 * f)]) + spline([(-w * f / 2, -h * 0.60 * f), (-w * f * 0.40, -h * 0.80 * f), (0, -h * f)]) + spline([(0, -h * f), (w * f * 0.40, -h * 0.80 * f), (w * f / 2, -h * 0.60 * f)]) + [(w * f / 2, 0)]
    a = Art().line(k(1.0), w=6).line(k(0.80), w=4.5, twice=False).line([(-w / 2, 0), (w / 2, 0)], w=5)
    a.wash([k(1.0)], (222, 196, 160), a=0.72, holes=[k(0.80)], dx=2, dy=2)
    return a.wash([k(0.79)], (255, 222, 128) if lit else (120, 116, 140), a=0.85 if lit else 0.5, dx=0, dy=0, edge=0.08)


def stars(w=900, h=260, n=14, seed=4):
    """A quiet sky: small crosses of light."""
    import random
    r, a = random.Random(seed), Art()
    for _ in range(n):
        x, y, s = r.uniform(0, w), r.uniform(0, h), r.uniform(5, 11)
        a.line([(x - s, y), (x + s, y)], w=3, twice=False, a=0.7).line([(x, y - s), (x, y + s)], w=3, twice=False, a=0.7)
    return a


def server(w=230, h=430, rows=5):
    """A computer that runs an app for everyone: a cabinet on y = 0, its lights on."""
    a = Art().line(rounded(0, -h, w, h, 14), w=6, close=True)
    bays = [rect(w * 0.12, -h + h * 0.07 + k * h * 0.80 / rows, w * 0.76, h * 0.80 / rows - 14) for k in range(rows)]
    for q in bays:
        x, y = q[0][0], q[0][1]
        t = h * 0.40 / rows - 7
        a.line(q, w=3.5, close=True, twice=False).line([(x + w * 0.30, y + t), (x + w * 0.66, y + t)], w=3, twice=False, a=0.6)
    a.line([(w * 0.2, 0), (w * 0.2, 12)], w=7, twice=False).line([(w * 0.8, 0), (w * 0.8, 12)], w=7, twice=False)
    a.wash([rounded(0, -h, w, h, 14)], BLUE, a=0.62, holes=bays).wash(bays, CREAM, a=0.92, dx=0, dy=0, clean=True, edge=0.08)
    return a.wash([ellipse(q[0][0] + w * 0.12, q[0][1] + h * 0.40 / rows - 7, 9) for q in bays], GREEN, a=0.95, dx=0, dy=0)


def bell(s=1.0):
    """A notification bell, its middle at (0, 0), about 130 tall."""
    p = spline([(-62 * s, 40 * s), (-46 * s, 18 * s), (-42 * s, -26 * s), (0, -62 * s), (42 * s, -26 * s), (46 * s, 18 * s), (62 * s, 40 * s)]) + [(-62 * s, 40 * s)]
    a = Art().line(p, w=5.5).line([(0, -62 * s), (0, -76 * s)], w=7, twice=False).line(ellipse(0, 52 * s, 13 * s), w=5, close=True, twice=False)
    return a.wash([p], YELLOW, a=0.86, dx=2, dy=2)


def wheel(r=190):
    """A car wheel seen from the side, its middle at (0, 0): five holes for the nuts, the top one is where the wrench goes."""
    a = Art().line(ellipse(0, 0, r), w=7, close=True).line(ellipse(0, 0, r * 0.66), w=5, close=True).line(ellipse(0, 0, r * 0.13), w=4, close=True, twice=False)
    for k in range(5):
        t = math.radians(-90 + 72 * k)
        a.line(ellipse(math.cos(t) * r * 0.38, math.sin(t) * r * 0.38, r * 0.075), w=4.5, close=True, twice=False)
    return a.wash([ellipse(0, 0, r)], INK, a=0.66, holes=[ellipse(0, 0, r * 0.66)], dx=2, dy=2).wash([ellipse(0, 0, r * 0.66)], GREY, a=0.5, dx=0, dy=0)


def longwrench(l=420):
    """A long wheel wrench: its head is at (0, 0), its handle goes left. Turn it with a move (r)."""
    a = Art().line(ellipse(0, 0, 30), w=6, close=True).line(rounded(-l, -13, l - 28, 26, 12), w=5.5, close=True)
    return a.wash([ellipse(0, 0, 30), rounded(-l, -13, l - 28, 26, 12)], CORAL, a=0.78, dx=1, dy=1)


def smallphones(n=5, gap=86, w=52, h=96):
    """A row of small phones."""
    a = Art()
    for k in range(n):
        a.line(rounded(k * gap, 8 * (k % 2), w, h, 10), w=4.5, close=True, twice=False).line([(k * gap + w * 0.36, h - 10 + 8 * (k % 2)), (k * gap + w * 0.64, h - 10 + 8 * (k % 2))], w=3, twice=False)
        a.wash([rounded(k * gap, 8 * (k % 2), w, h, 10)], (BLUE, TEAL, OCHRE, ROSE, GREEN)[k % 5], a=0.6, dx=1, dy=1)
    return a


# ---- EP002–EP005 in the v8 format
def fax():
    """An old fax machine: 340 x 240, its handset on the left and a sheet coming out."""
    a = Art().line([(120, 96), (132, 0), (290, 0), (300, 96)], w=5).line([(156, 30), (262, 30)], w=3, twice=False, a=0.6).line([(154, 56), (240, 56)], w=3, twice=False, a=0.6)
    body = [(14, 112), (44, 92), (322, 92), (338, 222), (0, 222)]
    a.line(body, w=6, close=True).line(rounded(22, 110, 66, 96, 20), w=5, close=True).line(rect(112, 116, 90, 34), w=4, close=True, twice=False)
    keys = [ellipse(226 + 32 * i, 128 + 30 * j, 9) for i in range(3) for j in range(3)]
    for q in keys:
        a.line(q, w=3, close=True, twice=False)
    a.wash([body], SAND, a=0.9, dx=3, dy=3).wash([[(120, 96), (132, 0), (290, 0), (300, 96)]], (252, 247, 236), a=0.95, dx=2, dy=2, clean=True, edge=0.1)
    return a.wash([rounded(22, 110, 66, 96, 20)], GREY, a=0.7, dx=1, dy=1).wash([rect(112, 116, 90, 34)], TEAL, a=0.75, dx=1, dy=1)


def scissors(s=1.0):
    """Open scissors, the screw at (0, 0), the points to the left: about 330 wide."""
    a = Art()
    for k in (1, -1):
        blade = [(20 * s, 8 * k * s), (-190 * s, -58 * k * s), (-178 * s, -30 * k * s), (10 * s, 26 * k * s)]
        ring = ellipse(108 * s, 52 * k * s, 48 * s, 32 * s)
        a.line(blade, w=5, close=True).line(ring, w=10, close=True).line([(14 * s, 14 * k * s), (66 * s, 34 * k * s)], w=10, twice=False)
        a.wash([blade], GREY, a=0.66, dx=1, dy=1).wash([ring], CORAL, a=0.7, dx=1, dy=1, holes=[ellipse(108 * s, 52 * k * s, 34 * s, 20 * s)])
    return a.line(ellipse(0, 0, 8 * s), w=5, close=True, twice=False)


def trousers(w=210, h=340, c=CREAM, cut=False):
    """A pair of trousers; `cut` = the feet are gone (the first try with the scissors)."""
    b = h * (0.72 if cut else 1.0)
    p = [(w * 0.14, 0), (w * 0.86, 0), (w, b), (w * 0.64, b), (w * 0.5, h * 0.34), (w * 0.36, b), (0, b)]
    a = Art().line(p, w=5.5, close=True).line([(w * 0.12, h * 0.09), (w * 0.88, h * 0.09)], w=4, twice=False).line([(w * 0.5, h * 0.09), (w * 0.5, h * 0.26)], w=3, twice=False, a=0.7)
    if cut:
        a.coral([(-14, b + 14), (w * 0.38, b + 14)], w=5, twice=False).coral([(w * 0.62, b + 14), (w + 14, b + 14)], w=5, twice=False)
    return a.wash([p], c, a=0.85, dx=3, dy=3)


def jeep(c=OLIVE):
    """A 1950s jeep: 400 wide, wheels on y = 0, nose to the left."""
    body = [(10, -70), (14, -126), (140, -136), (150, -134), (392, -134), (392, -64), (10, -60)]
    a = Art().line(body, w=6, close=True).line([(146, -136), (168, -214), (386, -214), (390, -134)], w=5.5).line([(262, -212), (262, -134)], w=4.5, twice=False).line([(262, -134), (262, -68)], w=3.5, twice=False)
    a.line(ellipse(34, -104, 12), w=4, close=True, twice=False)
    wheels = [ellipse(92, -48, 48), ellipse(318, -48, 48)]
    for q, x in zip(wheels, (92, 318)):
        a.line(q, w=7, close=True).line(ellipse(x, -48, 18), w=4, close=True, twice=False)
    a.wash([body, [(146, -136), (168, -214), (386, -214), (390, -134)]], c, a=0.82, dx=2, dy=2, holes=[[(172, -204), (254, -204), (254, -142), (158, -142)], [(270, -204), (378, -204), (382, -142), (270, -142)]])
    return a.wash(wheels, INK, a=0.66, dx=1, dy=1, holes=[ellipse(92, -48, 20), ellipse(318, -48, 20)])


def pump(c=RED):
    """An old petrol pump on y = 0: 190 wide with its hose, 400 tall."""
    b = rounded(0, -300, 130, 300, 14)
    a = Art().line(b, w=6, close=True).line(ellipse(65, -350, 46), w=5.5, close=True).line(ellipse(65, -226, 40), w=4.5, close=True, twice=False).line([(65, -226), (88, -246)], w=5, twice=False).line([(18, -150), (112, -150)], w=4, twice=False)
    a.line(spline([(130, -200), (186, -150), (176, -40), (150, -96), (146, -180)]), w=7, twice=False)
    return a.wash([b], c, a=0.84, dx=3, dy=3, holes=[ellipse(65, -226, 40)]).wash([ellipse(65, -350, 46)], YELLOW, a=0.85, dx=2, dy=2)


def gavel():
    """A judge's gavel over its block: 330 x 210."""
    h = [(36, 46), (78, 4), (168, 92), (126, 134)]
    a = Art().line(h, w=6, close=True).line([(62, 72), (106, 30)], w=4, twice=False).line([(100, 108), (144, 66)], w=4, twice=False).line([(140, 80), (320, 196)], w=14, twice=False)
    a.line(rounded(0, 176, 190, 34, 8), w=5.5, close=True)
    return a.wash([h, rounded(0, 176, 190, 34, 8)], (150, 98, 62), a=0.86, dx=2, dy=2)


def carpet(c=RED, l=400, r=52):
    """A rolled carpet lying on y = 0."""
    p = [(r, 0), (l, 0), (l, -2 * r), (r, -2 * r)]
    a = Art().line([(r, 0), (l, 0)], w=6).line([(r, -2 * r), (l, -2 * r)], w=6).line(spline([(l, -2 * r), (l + r * 0.5, -r), (l, 0)]), w=6).line(ellipse(r, -r, r * 0.62, r), w=6, close=True).line(ellipse(r, -r, r * 0.32, r * 0.55), w=4, close=True, twice=False)
    for x in (0.34, 0.42, 0.82, 0.90):
        a.line(spline([(l * x, -2 * r), (l * x + r * 0.4, -r), (l * x, 0)]), w=4, twice=False, c=OCHRE)
    return a.wash([p, spline([(l, -2 * r), (l + r * 0.5, -r), (l, 0)]), ellipse(r, -r, r * 0.62, r)], c, a=0.84, dx=2, dy=2)


def pin(c=CORAL, s=1.0):
    """A map pin, its point at (0, 0), 150 tall."""
    p = spline([(0, 0), (-46 * s, -78 * s), (-40 * s, -128 * s), (0, -150 * s), (40 * s, -128 * s), (46 * s, -78 * s), (0, 0)])
    return Art().line(p, w=6, close=True).line(ellipse(0, -100 * s, 17 * s), w=4.5, close=True, twice=False).wash([p], c, a=0.9, dx=2, dy=2, holes=[ellipse(0, -100 * s, 17 * s)])


def sofa(c=TEAL):
    """A sofa on y = 0: 360 wide."""
    back, seat = rounded(40, -190, 280, 120, 26), rounded(18, -104, 324, 84, 20)
    a = Art().line(back, w=5.5, close=True).line(seat, w=5.5, close=True).line([(180, -186), (180, -40)], w=3.5, twice=False).line([(50, -20), (50, 0)], w=8, twice=False).line([(310, -20), (310, 0)], w=8, twice=False)
    return a.wash([back, seat], c, a=0.8, dx=3, dy=3)


def cupboard(w=210, h=340, c=OCHRE):
    """A wooden cupboard on y = 0."""
    a = Art().line(rect(0, -h, w, h - 16), w=6, close=True).line([(w / 2, -h), (w / 2, -16)], w=4.5, twice=False).line(rect(w * 0.10, -h * 0.92, w * 0.30, h * 0.72), w=3.5, close=True, twice=False).line(rect(w * 0.60, -h * 0.92, w * 0.30, h * 0.72), w=3.5, close=True, twice=False)
    a.line([(w * 0.44, -h * 0.5), (w * 0.44, -h * 0.42)], w=6, twice=False).line([(w * 0.56, -h * 0.5), (w * 0.56, -h * 0.42)], w=6, twice=False).line([(16, -16), (16, 0)], w=8, twice=False).line([(w - 16, -16), (w - 16, 0)], w=8, twice=False)
    return a.wash([rect(0, -h, w, h - 16)], c, a=0.84, dx=3, dy=3)


def mosque(c=CREAM):
    """A neighbourhood mosque on y = 0: 430 wide, its minaret 520 tall."""
    hall, dome = rect(110, -230, 320, 230), spline([(170, -230), (176, -310), (270, -374), (364, -310), (370, -230)])
    mina = [(20, 0), (20, -400), (80, -400), (80, 0)]
    top = [(12, -400), (50, -520), (88, -400)]
    a = Art().line(hall, w=5.5, close=True).line(dome, w=5.5).line(mina, w=5.5, close=True).line(top, w=5, close=True).line([(8, -316), (92, -316)], w=6, twice=False).line([(270, -374), (270, -410)], w=4, twice=False)
    doors = [spline([(x, 0), (x, -96), (x + 36, -136), (x + 72, -96), (x + 72, 0)]) for x in (140, 234, 328)]
    for q in doors:
        a.line(q, w=4.5, twice=False)
    return a.wash([hall, mina], c, a=0.92, dx=2, dy=2).wash([dome + [(170, -230)], top], TEAL, a=0.72, dx=2, dy=2).wash(doors, OCHRE, a=0.7, dx=1, dy=1)


def shop(w=380, h=300, c=CORAL, lit=True):
    """A small shop on y = 0 with a striped awning and a lit window."""
    a = Art().line(rect(0, -h, w, h), w=6, close=True).line(rect(w * 0.08, -h * 0.52, w * 0.50, h * 0.36), w=4.5, close=True).line(rect(w * 0.68, -h * 0.56, w * 0.22, h * 0.56), w=4.5, close=True)
    y0, y1, n = -h * 0.86, -h * 0.62, 7
    strips = [[(-14 + (w + 28) * k / n, y1), (w * k / n, y0), (w * (k + 1) / n, y0), (-14 + (w + 28) * (k + 1) / n, y1)] for k in range(n)]
    a.line([(0, y0), (w, y0), (w + 14, y1), (-14, y1)], w=5, close=True)
    for q in strips[1:]:
        a.line([q[1], q[0]], w=3.5, twice=False)
    a.wash([rect(0, -h, w, h)], SAND, a=0.62, dx=3, dy=3).wash([q for k, q in enumerate(strips) if k % 2 == 0], c, a=0.88, dx=1, dy=1)
    return a.wash([rect(w * 0.08, -h * 0.52, w * 0.50, h * 0.36)], YELLOW if lit else GREY, a=0.72, dx=1, dy=1).wash([rect(w * 0.68, -h * 0.56, w * 0.22, h * 0.56)], TEAL, a=0.7, dx=1, dy=1)


def streetmap(w=620, h=420, c=(214, 226, 200)):
    """A map of a quarter: blocks, streets, one blue line."""
    a = Art().line(rect(0, 0, w, h), w=6, close=True)
    for x in (0.24, 0.52, 0.78):
        a.line([(w * x, 0), (w * (x - 0.05), h)], w=4, twice=False)
    for y in (0.30, 0.64):
        a.line([(0, h * y), (w, h * (y + 0.05))], w=4, twice=False)
    a.line(spline([(w * 0.02, h * 0.86), (w * 0.30, h * 0.80), (w * 0.60, h * 0.90), (w * 0.98, h * 0.78)]), w=9, twice=False, c=BLUE)
    return a.wash([rect(0, 0, w, h)], c, a=0.85, dx=3, dy=3)


def torncard(w=300, h=180):
    """A business card torn in two."""
    l = [(0, 0), (w * 0.46, 0), (w * 0.40, h * 0.3), (w * 0.50, h * 0.55), (w * 0.42, h), (0, h)]
    r = [(w * 0.60, -14), (w * 1.06, 10), (w * 1.02, h + 8), (w * 0.54, h - 12), (w * 0.62, h * 0.50), (w * 0.52, h * 0.26)]
    a = Art().line(l, w=5, close=True).line(r, w=5, close=True).line([(w * 0.08, h * 0.34), (w * 0.32, h * 0.34)], w=4, twice=False).line([(w * 0.08, h * 0.60), (w * 0.34, h * 0.60)], w=3, twice=False).line([(w * 0.70, h * 0.40), (w * 0.94, h * 0.43)], w=3, twice=False)
    return a.wash([l, r], CREAM, a=0.95, dx=2, dy=2, clean=True, edge=0.12)

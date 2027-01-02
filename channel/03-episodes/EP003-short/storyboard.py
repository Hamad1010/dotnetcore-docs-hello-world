"""EP003 in the v8 format: one road, from the giant that arrived to the giant that paid. The same small green car and the same
big dark one all the way; the camera only goes forward (right to left)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, GREEN, GREY, NAVY, OCHRE, OLIVE, ROSE, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, Cell  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
MUD, MAG, YOU, GUEST = GREEN, BLUE, YELLOW, OCHRE
G = 412  # the road
CHAT = (203, 228, 200)
LITTLE, GIANT = (96, 176, 96), (70, 74, 92)


def road(p, n, w=1900):
    return [Cell(p, -w * i, 0) for i in range(n)]


def giant(a, x, cue, s=1.9, label=True, **k):
    """The same big car, its wheels on the road; x = its left end."""
    flip = k.pop('flip', True)
    a.draw(D.smallcar(GIANT), x + (420 * s if flip else 0), G - 2, cue, s=s, flip=flip, d=k.pop('d', 0.45), wash_d=0.35, **k)
    if label:
        a.label('أوبر', x + 210 * s, G - 172 * s - 62, cue, 78, dt=0.25 + k.get('dt', 0), **{q: v for q, v in k.items() if q == 'until'})


def little(a, x, cue, s=0.75, **k):
    a.draw(D.smallcar(LITTLE), x + (420 * s if k.get('flip') else 0), G - 2, cue, s=s, d=k.pop('d', 0.35), wash_d=0.3, z=k.pop('z', 5), **k)


def hook():
    p = Page('hook', 1)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.skyline(1500), -760, G - 6, None, dt=0.1, d=0.6)
    a.text('أغسطس 2013', 420, -240, 124, 'ألفين وثلاثطعش', dt=-0.3, d=0.5, c=CORAL, until='وجوجل')
    giant(a, -760, 'أوبر توصل')
    a.text('دبي', 470, -70, 130, 'دبي، وجوجل', d=0.25)
    for i, x in enumerate((180, 420, 660)):
        a.draw(D.stackcash(4 + i, 190), x, G - 4, 'ميتين وثمانية', dt=0.12 * i, d=0.3, wash_d=0.25, z=6)
    a.text('258 مليون دولار', -380, -250, 118, 'ميتين وثمانية', d=0.6, mark='258')
    # one against a hundred and fifty
    b.shot('وقدامها شركة', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وقدامها شركة')
    little(b, 400, 'وقدامها شركة', s=0.8)
    b.text('شركة صغيرة', 560, 170, 92, 'شركة صغيرة', d=0.4)
    b.text('1.7 مليون دولار', 430, -230, 104, 'مليون وسبعمية', d=0.6)
    b.draw(D.coin(74), 560, 20, 'يعني أنت', dt=0.3, d=0.3, wash_d=0.25, pop=True)
    giant(b, -900, 'واللي قدامك', s=1.5, label=False, dt=-0.2)
    for i in range(24):
        b.draw(D.coin(38), -840 + (i % 8) * 88, 120 - (i // 8) * 84, 'أكثر من', dt=0.035 * i, d=0.1, wash_d=0.1, pop=i % 4 == 0, sound='none' if i % 4 else 'coin')
    b.text('+150', -500, -200, 170, 'مية وخمسين', d=0.35, c=CORAL, mark='150')
    b.text('مين يكسب؟', 120, -60, 108, 'مين تتوقع', d=0.4, c=CORAL)
    # the giant buys it
    c.shot('بعد أقل', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'بعد أقل')
    c.text('أقل من 6 سنين', 430, -230, 100, 'أقل من', d=0.5)
    giant(c, -860, 'أوبر وافقت', s=1.6)
    little(c, 360, 'الشركة الصغيرة', s=0.95)
    c.draw(D.arrow([(0, 0), (150, -46), (290, 0)], 42), -90, 250, 'الشركة الصغيرة', dt=0.2, d=0.35, wash_d=0.3)
    c.text('بكم؟', 130, 60, 130, 'بكم', d=0.2, until='ثلاثة مليار')
    c.text('3.1 مليار دولار', 330, 30, 138, 'ثلاثة مليار', d=0.6, c=CORAL, mark='3.1 مليار')
    # how
    d.shot('كيف الصغير', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'كيف الصغير')
    little(d, 330, 'كيف الصغير', s=0.95)
    d.bubble(520, -40, 273, 203, 'ما انداس', 'left', ASK, pop=True, z=5)
    d.text('؟', 520, -22, 118, 'ما انداس', dt=0.15, d=0.2, halo=False, z=6)
    d.draw(D.house(), -520, 130, 'وصفة بيتك', dt=-0.4, d=0.4, wash_d=0.3)
    d.draw(D.pin(CORAL, 1.3), -410, 130, 'بيتك.', dt=-0.1, d=0.25, wash_d=0.2, pop=True, z=6)
    d.text('وصفة بيتك', -400, -200, 150, 'وصفة بيتك', d=0.45, mark='بيتك')
    return p


def start():
    p = Page('start', 2)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    little(a, -170, None, s=0.9)
    a.text('كريم', 20, -240, 200, 'كريم', d=0.35, c=GREEN, mark='كريم')
    a.person(560, G + 24, 420, 'مدثر', dt=-0.15, c=MUD, tie=True, flip=True, z=6, poses=[(None, 'wave')])
    a.names('مدثر شيخة', 'Mudassir Sheikha', 560, -130, 'مدثر', None, size=84)
    a.person(-560, G + 24, 420, 'وماغنوس', dt=-0.15, c=MAG, tie=True, z=6, poses=[(None, 'wave')])
    a.names('ماغنوس أولسون', 'Magnus Olsson', -540, -130, 'وماغنوس', None, size=72)
    # always travelling
    b.shot('كانوا مستشارين', 20, 10, 1.02, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'كانوا مستشارين')
    b.person(600, G + 24, 410, 'كانوا مستشارين', c=MUD, tie=True, flip=True, z=6, poses=[(None, 'hold'), ('وما يدرون', 'look'), ('بتجي أو', 'shrug')])
    b.person(380, G + 24, 410, 'كانوا مستشارين', dt=0.12, c=MAG, tie=True, flip=True, z=5, poses=[(None, 'hold'), ('وما يدرون', 'look'), ('بتجي أو', 'shrug')])
    b.draw(D.briefcase(), 130, 220, 'مستشارين، وشغلهم', d=0.3, wash_d=0.25)
    b.draw(D.paperplane(1.7), 300, -170, 'كله سفر', dt=-0.2, d=0.3, wash_d=0.25, z=7, moves=[dict(cue='كله سفر', dt=0.1, x=-900, y=-90, d=1.1)])
    b.text('كله سفر', -330, -30, 120, 'كله سفر', d=0.35, until='ويحجزون سيارة')
    b.draw(D.smallcar(GREY), -700, G - 2, 'ويحجزون سيارة', s=0.95, d=0.4, wash_d=0.3, opacity=0.5)
    b.text('بتجي؟', -500, 90, 130, 'بتجي أو', d=0.25, c=CORAL)
    b.text('ولا لا؟', -180, 90, 110, 'أو لا', dt=0.15, d=0.25, font='note')
    # a simple site
    c.shot('فسووا موقع', 20, 10, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'فسووا موقع')
    c.draw(D.laptop(430), 260, 130, 'فسووا موقع', dt=0.05, d=0.4, wash_d=0.35)
    c.text('احجز سيارة', 475, 0, 72, 'يحجز لك', d=0.4, halo=False, z=6)
    little(c, -130, 'سيارة توصل', s=0.9, dt=-0.1)
    c.text('ما كملوا سنتين', 430, -230, 100, 'وما كملوا', d=0.5, font='note')
    c.door(-560, -130, 420, 540, NAVY, [dict(cue='عند الباب', to=1, dt=0.0, d=0.5)], cue='إلا والعملاق', dt=-0.1, d=0.4)
    c.text('العملاق', -560, -240, 108, 'إلا والعملاق', dt=0.15, d=0.35, c=CORAL)
    # everything it had
    d.shot('فلوسه أكثر', 20, 10, 1.02, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'فلوسه أكثر')
    giant(d, -420, 'فلوسه أكثر', s=1.9, label=False)
    for i, x in enumerate((-900, -680)):
        d.draw(D.stackcash(6 + i, 190), x, G - 4, 'فلوسه أكثر', dt=0.15 * i, d=0.3, wash_d=0.25)
    d.text('فلوس', -690, 20, 104, 'فلوسه أكثر', d=0.25)
    d.text('أوبر', -20, -60, 190, 'واسمه أكبر', d=0.3, c=CORAL)
    d.draw(D.streetmap(440, 300), 420, -220, 'وجاي من', d=0.35, wash_d=0.3)
    for i, (x, y) in enumerate(((500, -90), (620, 0), (740, -120), (560, 50), (800, 30))):
        d.draw(D.pin(CORAL, 0.55), x, y, 'مدن كثيرة', dt=0.1 * i - 0.1, d=0.15, wash_d=0.12, pop=True, z=6)
    d.text('مدن كثيرة', 630, 160, 96, 'مدن كثيرة', d=0.35)
    # change the game
    e.shot('لو لعبت', 20, 10, 1.03, -0.3, d=0.9)
    e.ground(-1000, 1000, G, 'لو لعبت')
    giant(e, -870, 'لو لعبت', s=1.3, label=False)
    little(e, 380, 'لو لعبت', s=0.8, dt=0.1)
    e.text('نفس لعبته؟', -80, -240, 124, 'نفس لعبته', d=0.4, until='فهم غيّروا')
    e.cross(560, 320, 360, 230, 'بتخسر', until='فهم غيّروا')
    e.text('بتخسر', 550, 110, 116, 'بتخسر', d=0.25, c=CORAL, until='فهم غيّروا')
    e.draw(D.uturn(360, 200, CORAL), 0, 70, 'فهم غيّروا', d=0.4, wash_d=0.3)
    e.text('غيّروا اللعبة', -60, -230, 170, 'غيّروا اللعبة', d=0.45, c=CORAL, mark='غيّروا')
    return p


def address():
    p = Page('address', 3)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    little(a, 420, None, s=0.9)
    a.text('دوّر مشكلة', -60, -190, 150, 'دوّر مشكلة', d=0.4, c=CORAL)
    a.draw(D.magnifier(110), 330, 90, 'دوّر مشكلة', dt=0.1, d=0.35, wash_d=0.3)
    a.draw(D.house(), -640, 120, 'في ديرتك', dt=-0.1, d=0.35, wash_d=0.3)
    a.text('في ديرتك', -60, 20, 130, 'في ديرتك', d=0.35)
    a.text('وحلّها', -60, 220, 150, 'وحلّها', d=0.3, mark='وحلّها')
    # your own address
    b.shot('جرّبها الحين', 20, 10, 1.01, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'جرّبها الحين')
    b.person(700, G + 24, 360, 'جرّبها الحين', c=YOU, flip=True, z=6, poses=[(None, 'talk'), ('عند المسجد', 'point')])
    b.text('صف بيتك', 520, -210, 120, 'صف بيتك', d=0.35)
    b.draw(D.mosque(), 130, G - 4, 'عند المسجد', dt=-0.2, d=0.45, wash_d=0.35)
    b.draw(D.arrow([(0, 0), (-40, -130), (-190, -150)], 42), 80, 210, 'لف يمين', d=0.3, wash_d=0.25, z=7)
    b.text('لف يمين', -40, -60, 92, 'لف يمين', dt=0.1, d=0.3)
    b.draw(D.shop(360, 280), -440, G - 4, 'وبعد البقالة', dt=-0.1, d=0.4, wash_d=0.3)
    b.text('البقالة', -260, 70, 88, 'البقالة ثالث', d=0.25)
    for i, x in enumerate((-530, -660, -790)):
        b.door(x, 190, 100, 218, (GREY, GREY, CORAL)[i], [], cue='ثالث باب', dt=0.12 * i - 0.2, d=0.25, glow=False)
    b.text('3', -790, 110, 120, 'ثالث باب', dt=0.25, d=0.2, c=CORAL)
    # the map is lost
    c.shot('الخرايط وقتها', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'الخرايط وقتها')
    c.draw(D.streetmap(620, 420), 90, -240, 'الخرايط وقتها', d=0.4, wash_d=0.35)
    c.bubble(400, -40, 273, 203, 'ضايعة في', 'left', ASK, pop=True, z=6)
    c.text('؟', 400, -22, 118, 'ضايعة في', dt=0.15, d=0.2, halo=False, z=7)
    little(c, -860, 'والكابتن واقف', s=0.85, flip=True, dt=-0.1)
    c.person(-330, G + 24, 400, 'والكابتن واقف', c=MUD, z=6, poses=[(None, 'stand'), ('يدوّر', 'look')])
    c.text('وين البيت؟', -480, -130, 116, 'الشارع، يدوّر', d=0.4, c=CORAL)
    # so they drew their own
    d.shot('فوش سووا', 20, 10, 1.01, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'فوش سووا')
    d.draw(D.streetmap(560, 380, CREAM), 300, -140, 'بنوا خرايطهم', dt=-0.2, d=0.6, wash_d=0.4)
    d.draw(D.pen(), 620, 90, 'بنوا خرايطهم', dt=0.2, d=0.3, wash_d=0.25, z=7)
    for i, (x, y) in enumerate(((400, 40), (560, -20), (720, 90))):
        d.draw(D.pin(CORAL, 0.6), x, y, 'بنفسهم', dt=0.12 * i, d=0.15, wash_d=0.12, pop=True, z=6)
    d.text('خرايطهم', 560, 320, 104, 'خرايطهم بنفسهم', d=0.35)
    d.text('2015', -60, -250, 130, 'ألفين وخمسطعش', d=0.4, c=CORAL)
    d.names('عنواني', 'Enwani', -520, -230, 'اسمها عنواني', None, size=124, dt=0.15, mark='عنواني')
    d.text('شركة سعودية', -470, 40, 76, 'شركة من', d=0.5, font='note')
    d.draw(D.house(), -780, 120, 'نوصل لبيتك', dt=-0.3, d=0.35, wash_d=0.3)
    little(d, -180, 'نوصل لبيتك', s=0.8, dt=-0.2, moves=[dict(cue='نوصل لبيتك', dt=0.1, x=-190, d=0.9)])
    return p


def cash():
    p = Page('cash', 4)
    a, b, c, d, e, f, g = road(p, 7)
    a.shot(None, 20, 10, 1.02, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.house(), 520, 120, None, d=0.4)
    a.text('والفلوس؟', 130, -240, 140, 'والفلوس', d=0.3, c=CORAL, until='أوبر في')
    a.card(-510, 20, 380, 240, 'تبي بطاقة', c=(206, 222, 226))
    a.draw(D.box(380, 52, NAVY, 2), -700, -50, 'تبي بطاقة', dt=0.15, d=0.15, wash_d=0.15, z=4, sound='none')
    a.text('بطاقة', -510, 70, 96, 'تبي بطاقة', dt=0.15, d=0.25, halo=False, z=6)
    a.text('أوبر في بدايتها', -500, -190, 92, 'أوبر في', d=0.5)
    a.crowd([330, 220, 110, 0, -110], G + 18, 270, 'وناس كثير', step=0.07, tone=None, c=OCHRE, poses=[(None, 'stand'), ('عطنا كاش', 'cheer')])
    a.draw(D.note(230, 120), 90, -60, 'إلا كاش', dt=-0.1, d=0.3, wash_d=0.25, pop=True, z=6)
    a.says('عطنا كاش', 160, -230, 520, 180, 'عطنا كاش', 100, 'right', c=CHAT, mark='كاش')
    # a number to call
    b.shot('وفيه ناس', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وفيه ناس')
    b.person(520, G + 24, 400, 'وفيه ناس', c=OLIVE, flip=True, z=6, poses=[(None, 'hold'), ('ما تعرف', 'shrug'), ('يدقون عليه', 'cheer')])
    b.draw(D.phone(260, 480), 60, -100, 'ما تعرف', dt=-0.1, d=0.35, wash_d=0.3, until='حطوا لهم')
    b.cross(190, 130, 330, 300, 'للتطبيقات', dt=0.1, until='حطوا لهم')
    b.draw(D.phone(260, 480), -520, -100, 'حطوا لهم', d=0.35, wash_d=0.3)
    b.draw(D.bell(1.1), -390, 110, 'رقم يدقون', d=0.25, wash_d=0.2, pop=True, z=6)
    b.ticks(-390, 100, 'يدقون عليه', r=110, n=7, a0=-160, a1=-20)
    b.text('رقم تدق عليه', 60, -190, 130, 'رقم يدقون', d=0.5, c=CORAL, mark='رقم')
    # not a driver, a captain
    c.shot('حتى السواق', 20, 10, 1.03, 0.3, d=0.8)
    c.ground(-1000, 1000, G, 'حتى السواق')
    c.person(-60, G + 24, 430, 'حتى السواق', c=MUD, z=6, poses=[(None, 'stand'), ('سموه كابتن', 'cheer')])
    little(c, 240, 'حتى السواق', s=0.95, dt=0.1)
    c.text('سواق', -500, 40, 130, 'ما سموه', dt=-0.1, d=0.3)
    c.cross(-500, 50, 330, 180, 'سواق. سموه', dt=0.1)
    c.text('كابتن', -60, -220, 190, 'سموه كابتن', dt=0.15, d=0.35, c=CORAL, mark='كابتن')
    # no billions needed
    d.shot('شفت وش', 20, 10, 1.02, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'شفت وش')
    for i, (w, x) in enumerate((('خريطة', 680), ('كاش', 430), ('رقم', 190), ('كابتن', -60))):
        d.label(w, x, -30, 'شفت وش', 58, dt=0.12 * i)
    for i, x in enumerate((-880, -670)):
        d.draw(D.stackcash(6 + i, 190), x, G - 4, 'تحتاج مليارات', dt=0.1 * i - 0.1, d=0.3, wash_d=0.25)
    d.cross(-670, 230, 470, 380, 'مليارات. تحتاج', dt=0.1)
    d.person(-260, G + 24, 400, 'واحد عايش', dt=-0.1, c=MUD, z=6, poses=[(None, 'stand'), ('وفاهم وش', 'think')])
    d.draw(D.house(), 200, 125, 'عايش هنا', dt=0.1, d=0.3, wash_d=0.25)
    d.text('واحد فاهم الناس', -60, -210, 130, 'وفاهم وش', d=0.5, c=CORAL, mark='فاهم')
    # the word for it
    e.shot('هذا اسمه', 20, 10, 1.02, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'هذا اسمه')
    e.text('تموضع', -60, -190, 195, 'اسمه تموضع', d=0.4, c=CORAL, mark='تموضع')
    e.person(430, G + 24, 400, 'وش يجي', c=GUEST, flip=True, z=6, poses=[(None, 'think'), ('ولما يسمع', 'look'), ('يفهموني', 'cheer')])
    e.text('وش يجي في راسه؟', -60, 20, 96, 'وش يجي', dt=0.1, d=0.6, font='note', until='ولما يسمع')
    little(e, -760, 'يسمع كريم', s=0.9, dt=-0.2, flip=True)
    e.says('هذولي يفهموني', -60, 80, 700, 190, 'هذولي', 90, 'right', c=CHAT, mark='يفهموني')
    # how far it went
    f.shot('وصاروا أكثر', 20, 10, 1.02, -0.3, d=0.8)
    f.ground(-1000, 1000, G, 'وصاروا أكثر')
    f.draw(D.peoplegrid(18, 6, 50, 72), -40, -60, 'وصاروا أكثر', dt=0.1, d=0.6, wash_d=0.3)
    f.text('+30 مليون مستخدم', 400, -190, 92, 'ثلاثين مليون', d=0.55, mark='30 مليون')
    for i in range(15):
        f.draw(D.pin((CORAL, GREEN, TEAL)[i % 3], 0.75), -780 + (i % 5) * 125, 90 + (i // 5) * 135, 'خمسطعش دولة', dt=0.05 * i - 0.3, d=0.12, wash_d=0.1, pop=i % 3 == 0, sound='none' if i % 3 else 'pencil')
    f.text('15 دولة', -520, -180, 140, 'خمسطعش دولة', d=0.35, c=CORAL)
    # the deal
    g.shot('وفي مارس', 20, 10, 1.02, 0.3, d=0.9)
    g.ground(-1000, 1000, G, 'وفي مارس')
    g.text('مارس 2019', 440, -220, 110, 'وفي مارس', dt=0.15, d=0.5)
    giant(g, -900, 'جات الصفقة', s=1.4, dt=-0.2)
    little(g, 330, 'جات الصفقة', s=0.95)
    g.draw(D.arrow([(0, 0), (150, -46), (290, 0)], 42), -240, 260, 'جات الصفقة', dt=0.2, d=0.3, wash_d=0.25)
    g.text('+11 مليار ريال', 340, -20, 120, 'إحدعش مليار', d=0.5, c=CORAL, mark='11 مليار')
    g.label('كريم', 530, 160, 'وحتى الاسم', 84, dt=0.1)
    g.ring(530, 160, 330, 160, 'بقى مثل', d=0.3)
    return p


def close():
    p = Page('close', 5)
    a, b, c, d, e, f, g = road(p, 7)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.text('دورك', 620, -200, 110, 'دورك', d=0.3, c=CORAL, until='لا تنزّل')
    a.draw(D.shop(260, 220, TEAL), 480, G - 4, None, d=0.4, dt=0.2)
    a.person(400, G + 24, 320, None, dt=0.3, c=YOU, flip=True, z=6, poses=[(None, 'look'), ('لا تنزّل', 'stand'), ('هذي لعبته', 'shrug')])
    a.draw(D.shop(700, 560, NAVY), -860, G - 4, 'محل أكبر', dt=-0.1, d=0.5, wash_d=0.4)
    a.draw(D.pricetag(250, 120), 20, -60, 'وأرخص منك', d=0.3, wash_d=0.25)
    a.text('أرخص', 160, 0, 74, 'وأرخص منك', dt=0.1, d=0.25, halo=False, z=6)
    a.crowd([-40, -130, -220], G + 20, 200, 'والناس تعرفه', step=0.08)
    a.text('لا تنزّل سعرك', 150, -220, 124, 'لا تنزّل', d=0.45, c=CORAL, mark='لا')
    # open the map
    b.shot('افتح خرايط', 20, 0, 1.02, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'افتح خرايط')
    b.draw(D.phone(430, 730), 260, -355, 'افتح خرايط', d=0.4, wash_d=0.35)
    b.draw(D.streetmap(360, 250), 295, -240, 'خرايط جوجل', dt=-0.1, d=0.35, wash_d=0.3, z=4)
    b.draw(D.pin(CORAL, 0.9), 475, -60, 'أكبر منافس', d=0.2, wash_d=0.15, pop=True, z=6)
    b.text('أكبر منافس', 475, 80, 66, 'أكبر منافس', dt=0.1, d=0.35, halo=False, z=6)
    for i in range(5):
        b.draw(D.star(58), 30 - 165 * i, -190, 'الخمس نجوم', dt=0.07 * i - 0.1, d=0.15, wash_d=0.12)
    b.cross(-300, -190, 860, 190, 'نجوم. روح', dt=0.1, d=0.3)
    b.draw(D.star(130), -300, 90, 'للنجمة الوحدة', dt=-0.1, d=0.3, wash_d=0.25, pop=True)
    b.text('20 تعليق', -300, 310, 124, 'عشرين تعليق', d=0.4, c=CORAL, mark='20')
    # the same complaint
    c.shot('بتلقى شكوى', 20, 0, 1.02, -0.3, d=0.9)
    c.text('شكوى تتكرر', -60, -250, 130, 'شكوى تتكرر', d=0.4, c=CORAL)
    for w, x, y, q in (('يتأخرون', 480, 0, 'يتأخرون'), ('ما يردون', 0, 100, 'ما يردون'), ('يوصل بارد', -500, 0, 'يوصل بارد')):
        c.draw(D.bubble(430, 210, 'left'), x - 215, y - 105, q, dt=-0.15, d=0.25, wash_d=0.2, pop=True)
        c.text(w, x, y + 10, 84, q, d=0.25, halo=False, z=6)
        c.draw(D.star(28), x + 150, y - 125, q, dt=0.1, d=0.12, wash_d=0.1, z=6)
    # an empty place
    d.shot('هم يشوفونها', 20, 10, 1.02, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'هم يشوفونها')
    d.draw(D.bubble(380, 190, 'left'), 400, -130, 'هم يشوفونها', dt=0.1, d=0.3, wash_d=0.25)
    d.text('شكوى', 590, -30, 96, 'شكوى. أنت', dt=-0.1, d=0.25, halo=False, z=6)
    d.draw(D.shop(250, 230, NAVY), 180, G - 4, 'شوفها مكان', dt=-0.2, d=0.3, wash_d=0.25)
    d.draw(D.shop(250, 230, NAVY), -860, G - 4, 'شوفها مكان', dt=-0.1, d=0.3, wash_d=0.25)
    d.draw(D.box(620, 250, ASK, 20), -520, G - 254, 'مكان فاضي', d=0.35, wash_d=0.3)
    d.text('مكان فاضي', -210, 300, 124, 'مكان فاضي', d=0.35, halo=False, z=6)
    d.text('محد واقف فيه', -210, -60, 124, 'محد واقف', d=0.45, c=CORAL)
    # turn it into a promise
    e.shot('خذها، واقلبها', 20, 0, 1.02, -0.3, d=0.9)
    e.draw(D.bubble(330, 170, 'left'), 420, -230, 'خذها، واقلبها', d=0.25, wash_d=0.2)
    e.text('ما يردون', 585, -145, 72, 'خذها، واقلبها', dt=0.1, d=0.25, halo=False, z=6)
    e.draw(D.arrow([(0, 0), (-130, -40), (-260, 20)], 40), 370, -130, 'واقلبها وعد', d=0.3, wash_d=0.25)
    e.text('وعد', -40, -160, 170, 'وعد، واكتبها', d=0.25, c=CORAL)
    e.card(-30, 200, 1180, 330, 'أول سطر')
    e.text('نرد عليك خلال 10 دقايق', -30, 210, 110, 'نرد عليك', d=1.1, halo=False, z=6, mark='10 دقايق')
    # be good for it
    f.shot('وقدها', 20, 10, 1.03, 0.3, d=0.7)
    f.ground(-1000, 1000, G, 'وقدها')
    f.text('وقدها', 60, -190, 200, 'وقدها', d=0.25, c=CORAL, mark='وقدها')
    f.person(460, G + 24, 430, 'وقدها', c=YOU, flip=True, z=6, poses=[(None, 'cheer'), ('لا تكتب', 'point')])
    f.draw(D.sheet(230, 290, 6), -470, 70, 'لا تكتب', d=0.3, wash_d=0.25)
    f.cross(-355, 215, 300, 300, 'ما تقدر', dt=-0.1)
    # the last line
    g.shot('العملاق كان', 20, 10, 1.03, -0.3, d=0.8)
    g.ground(-1000, 1000, G, 'العملاق كان')
    giant(g, -860, 'العملاق كان', s=1.6, label=False)
    g.text('كل شي', -520, 10, 130, 'كل شي', d=0.3)
    little(g, 130, 'إلا وصفة', s=0.8, dt=-0.1)
    g.draw(D.house(), 540, 120, 'وصفة بيتك', d=0.35, wash_d=0.3)
    g.draw(D.pin(CORAL, 1.1), 650, 120, 'بيتك.', d=0.2, wash_d=0.15, pop=True, z=6)
    g.text('إلا وصفة بيتك', 30, -220, 160, 'إلا وصفة', d=0.5, c=CORAL, mark='بيتك')
    return p


PAGES = {'hook': hook, 'start': start, 'address': address, 'cash': cash, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

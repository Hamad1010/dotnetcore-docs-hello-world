"""EP005 in the v8 format: one road in the sand, from a petrol station to four jeeps, and from four jeeps to a partnership of
seventy years. The same two men and the same jeeps all the way; the camera only goes forward (right to left)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "06-tools", "sketch"))
from artist import BLUE, CORAL, GREEN, GREY, INK, NAVY, OCHRE, OLIVE, RED, ROSE, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, Cell  # noqa: E402

OUT = os.path.join(HERE, "sketch")
G = 412  # the road
SAND = (226, 200, 150)

JAMEEL, TOYOTA, YOU = (150, 132, 172), NAVY, YELLOW
JEEPS = (GREEN, OCHRE, TEAL, CORAL)


def road(p, n, w=1900):
    return [Cell(p, -w * i, 0) for i in range(n)]


def jeep(a, x, cue, c=GREEN, s=1.0, **k):
    """A jeep driving left on the road; x is its nose."""
    a.draw(D.jeep(c), x, G - 2, cue, s=s, **{**dict(d=0.35, wash_d=0.3, z=5), **k})


def half(a, x, y, w, h, c, cue, **k):
    """One half of a picture, or of a page."""
    a.draw(D.box(w, h, c, 10), x - w / 2, y - h / 2, cue, **{**dict(d=0.35, wash_d=0.3, z=2), **k})


def hook():
    p = Page('hook', 1)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.pump(CORAL), 560, G - 2, None, dt=0.3, d=0.5, wash_d=0.35)
    a.person(360, G + 24, 420, 'صاحب محطة', dt=-0.2, c=JAMEEL, flip=True, z=6, poses=[(None, 'stand'), ('يطلب سيارات', 'talk'), ('أربع. بس', 'point')])
    a.text('جدة 1955', 330, -230, 150, 'ألف وتسعمية', dt=-0.3, d=0.5, c=CORAL, mark='1955')
    a.text('كم طلب؟', -420, -190, 140, 'كم طلب', d=0.35, until='أربع. بس')
    for i in range(4):
        jeep(a, -50 - 235 * i, 'أربع. بس', JEEPS[i], 0.52, dt=0.13 * i, d=0.25, wash_d=0.2, pop=True)
    a.text('4 بس', -420, -110, 230, 'أربع. بس', dt=0.1, d=0.3, c=CORAL, mark='4')
    # a quarter of a million a year
    b.shot('وفي الثمانينات', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وفي الثمانينات')
    for r in range(3):
        for i in range(9):
            b.draw(D.smallcar((GREEN, OCHRE, TEAL, CORAL, GREY, BLUE)[(i + 2 * r) % 6]), 640 - 176 * i, 200 + 104 * r, 'ربع مليون', s=0.38, dt=0.03 * (i + 3 * r) - 0.4, d=0.12, wash_d=0.1, z=4, pop=True, sound='paper' if i % 4 == 0 else 'none')
    b.text('الثمانينات', 560, -190, 100, 'وفي الثمانينات', d=0.4)
    b.text('+250,000 سيارة كل سنة', -60, -30, 118, 'ربع مليون', d=0.7, c=CORAL, mark='+250,000')
    # one every two minutes
    c.shot('تبي تتخيلها', 20, 10, 1.03, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'تبي تتخيلها')
    c.draw(D.clockface(190), 360, -50, 'تبي تتخيلها', d=0.35, wash_d=0.3)
    c.text('سيارة كل دقيقتين تقريبًا', -340, -190, 84, 'سيارة كل', d=0.7, c=CORAL, mark='دقيقتين')
    for i in range(3):
        jeep(c, 120 - 330 * i, 'كل دقيقتين', JEEPS[i], 0.72, dt=0.5 * i)
    c.draw(D.moon(62), -300, -10, 'نايم وأنت', d=0.3, wash_d=0.25)
    c.draw(D.sun(56), -600, -10, 'صاحي. والشركة', dt=-0.1, d=0.3, wash_d=0.25)
    # longer than some countries
    d.shot('والشركة اليابانية', 20, 10, 1.02, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'والشركة اليابانية')
    d.person(420, G + 24, 420, 'مع شركته', c=JAMEEL, flip=True, z=6, poses=[(None, 'wave'), ('فيه دول', 'hands')])
    d.person(-420, G + 24, 420, 'والشركة اليابانية', c=TOYOTA, tie=True, z=6, poses=[(None, 'wave'), ('فيه دول', 'hands')])
    d.text('+70 سنة', 0, -210, 210, 'سبعين سنة', dt=-0.1, d=0.45, c=CORAL, mark='+70')
    d.draw(D.chain(5, 30), -170, 210, 'سبعين سنة', dt=0.2, d=0.4, wash_d=0.3)
    d.text('فيه دول أصغر', 0, 20, 100, 'فيه دول', d=0.45)
    # it is not the car
    e.shot('كيف أربع', 20, 10, 1.03, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'كيف أربع')
    for i in range(4):
        jeep(e, 470 - 235 * i, 'كيف أربع', JEEPS[i], 0.52, dt=0.08 * i - 0.1, d=0.22, wash_d=0.2)
    e.bubble(520, -190, 273, 203, 'جابت كل', 'left', ASK, pop=True, z=5)
    e.text('؟', 520, -172, 118, 'جابت كل', dt=0.18, d=0.2, halo=False, z=6)
    e.text('السر مو في السيارة', -240, -150, 122, 'السر مو', d=0.6, c=CORAL, mark='السر')
    e.cross(210, 320, 1000, 190, 'في السيارة', dt=0.0)
    return p


def station():
    p = Page('station', 2)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(580, G + 24, 430, None, c=JAMEEL, flip=True, z=6, poses=[(None, 'wave'), ('وقبلها بعشر', 'stand'), ('ويبيع معها', 'hold')])
    a.names('عبداللطيف جميل', 'Abdul Latif Jameel', 190, -250, 'عبداللطيف', None, size=124, until='وقبلها بعشر')
    a.text('1945', 300, -210, 180, 'وقبلها بعشر', d=0.45, c=CORAL)
    a.draw(D.pump(CORAL), 130, G - 2, 'محطة بنزين', dt=-0.2, d=0.45, wash_d=0.35)
    a.draw(D.dunes(2000), -1000, G + 8, 'على طريق', d=0.5, wash_d=0.4)
    a.text('طريق مكة القديم', -420, -150, 96, 'مكة القديم', dt=-0.2, d=0.5)
    a.draw(D.wheel(78), -250, 220, 'قطع غيار', d=0.3, wash_d=0.25, z=6, pop=True)
    a.draw(D.wrench(), -500, 220, 'قطع غيار', dt=0.2, d=0.3, wash_d=0.25, z=6)
    # sand
    b.shot('والطرق وقتها', 20, 10, 1.03, 0.3, d=0.9)
    b.draw(D.dunes(1900), -950, G + 30, 'والطرق وقتها', d=0.5, wash_d=0.4)
    b.text('رمل', 460, -210, 220, 'رمل. السيارة', d=0.3, c=CORAL)
    b.draw(D.smallcar(GREY), -330, G - 14, 'السيارة العادية', d=0.35, wash_d=0.3, s=1.1, z=4, moves=[dict(cue='تغرز', dt=0.0, y=46, r=4, d=0.35)])
    b.draw(D.box(620, 110, SAND, 40), -400, G - 46, 'تغرز، وأصحابها', dt=0.15, d=0.3, wash_d=0.25, z=7)
    b.person(300, G + 24, 380, 'وأصحابها ينزلون', c=OCHRE, flip=True, z=6, poses=[(None, 'stand'), ('يدفونها', 'point')])
    b.person(470, G + 24, 370, 'وأصحابها ينزلون', dt=0.2, c=OLIVE, flip=True, z=5, poses=[(None, 'stand'), ('يدفونها', 'point')])
    b.text('تغرز', -430, -40, 130, 'تغرز، وأصحابها', d=0.3)
    # the man at the pump hears everything
    c.shot('واللي واقف', 20, 10, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'واللي واقف')
    c.draw(D.pump(CORAL), 590, G - 2, 'واللي واقف', d=0.35, wash_d=0.3)
    c.person(420, G + 24, 420, 'واللي واقف', dt=0.1, c=JAMEEL, flip=True, z=6, poses=[(None, 'stand'), ('يعرف وجع', 'think'), ('يعرف وش', 'point')])
    c.draw(D.smallcar(OCHRE), -480, G - 2, 'يعرف وجع', d=0.3, wash_d=0.25, s=0.95)
    c.says('غرزت!', -60, 40, 300, 150, 'وجع السواقين', 76, 'left')
    c.says('وين القطع؟', -500, 30, 410, 150, 'وجع السواقين', 68, 'right', dt=0.3)
    c.text('يعرف وش ناقص البلد', -110, -200, 118, 'يعرف وش', d=0.6, c=CORAL, mark='ناقص')
    # the answer is at the end of the world
    d.shot('بس ما عنده', 20, 10, 1.03, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'بس ما عنده')
    d.person(600, G + 24, 420, 'بس ما عنده', c=JAMEEL, flip=True, z=6, poses=[(None, 'shrug'), ('آخر الدنيا', 'look')])
    d.text('الحل؟', 300, -210, 170, 'ما عنده الحل', d=0.3, c=CORAL)
    d.draw(D.road([(420, 300), (180, 240), (-60, 270), (-300, 180), (-480, 120)]), 0, 0, 'الحل كان', d=0.7)
    d.draw(D.pin(CORAL), -560, 110, 'آخر الدنيا', dt=-0.1, d=0.25, wash_d=0.2, pop=True)
    d.text('آخر الدنيا', -500, -190, 120, 'آخر الدنيا', d=0.4)
    return p


def four():
    p = Page('four', 3)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.person(600, G + 24, 420, None, c=TOYOTA, tie=True, flip=True, z=6, poses=[(None, 'stand'), ('تدوّر لها', 'look'), ('عندها جيب', 'point'), ('بس ما عندها', 'shrug')])
    a.names('تويوتا', 'Toyota', 330, -240, 'تويوتا، تدوّر', None, size=150, dt=-0.1)
    a.text('اليابان', 660, -70, 96, 'اليابان، شركة', dt=-0.1, d=0.3)
    a.draw(D.magnifier(96), -40, -60, 'تدوّر لها', d=0.3, wash_d=0.25, until='عندها جيب')
    a.draw(D.dunes(2000), -1000, G + 8, 'يمشي في الرمل', dt=-0.6, d=0.45, wash_d=0.35)
    jeep(a, -140, 'عندها جيب', GREEN, 1.15, moves=[dict(cue='يمشي في', dt=0.0, x=-360, d=1.0)])
    a.text('يمشي في الرمل', -430, -130, 112, 'يمشي في', d=0.5, until='بس ما عندها')
    a.bubble(-430, -130, 273, 203, 'بس ما عندها', 'right', ASK, pop=True, z=5)
    a.text('؟', -430, -112, 118, 'بس ما عندها', dt=0.18, d=0.2, halo=False, z=6)
    # two halves of one picture
    b.shot('ركّب الصورتين', 20, 0, 1.02, -0.3, d=0.9)
    half(b, 400, 110, 740, 500, (214, 224, 236), 'هم عندهم', moves=[dict(cue='وما عنده السيارة', dt=0.5, x=-30, d=0.4)])
    half(b, -400, 110, 740, 500, (240, 226, 190), 'وهو يعرف', moves=[dict(cue='وما عنده السيارة', dt=0.5, x=30, d=0.4)])
    b.text('ركّب الصورتين', -60, -240, 128, 'ركّب الصورتين', d=0.45, c=CORAL, mark='ركّب')
    b.person(660, 350, 330, 'هم عندهم', c=TOYOTA, tie=True, flip=True, z=6, poses=[(None, 'stand'), ('وما يعرفون', 'shrug')])
    b.draw(D.jeep(GREEN), 190, 190, 'عندهم السيارة', dt=0.1, d=0.3, wash_d=0.25, s=0.78, z=5)
    b.text('البلد؟', 350, 285, 96, 'وما يعرفون', d=0.3, c=CORAL, halo=False, z=6)
    b.person(-660, 350, 330, 'وهو يعرف', c=JAMEEL, z=6, poses=[(None, 'stand'), ('وما عنده السيارة', 'shrug')])
    b.draw(D.streetmap(300, 200), -480, -70, 'يعرف البلد', dt=0.1, d=0.3, wash_d=0.25, z=5)
    b.text('السيارة؟', -330, 250, 96, 'وما عنده السيارة', d=0.3, c=CORAL, halo=False, z=6)
    # four, by the size of his pocket
    c.shot('عبداللطيف ما', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'عبداللطيف ما')
    c.person(600, G + 24, 430, 'عبداللطيف ما', c=JAMEEL, flip=True, z=6, poses=[(None, 'shrug'), ('ما قعد', 'stand'), ('طلب أربع', 'point')])
    c.draw(D.stackcash(1, 190), 200, G - 4, 'فلوس كثيرة', dt=-0.1, d=0.3, wash_d=0.25)
    c.draw(D.calendar(230, 210), 60, -250, 'ما قعد', d=0.3, wash_d=0.25, until='طلب أربع')
    c.cross(175, -145, 300, 230, 'لين تكثر', dt=-0.1, until='طلب أربع')
    c.text('1,000,000', -400, -140, 120, 'بأرقام خيالية', dt=-0.3, d=0.4, until='طلب أربع')
    c.cross(-400, -135, 620, 170, 'خيالية. طلب', dt=0.0, until='طلب أربع')
    for i in range(4):
        jeep(c, -30 - 235 * i, 'طلب أربع', JEEPS[i], 0.52, dt=0.12 * i, d=0.22, wash_d=0.2, pop=True)
    c.text('4', 110, -140, 300, 'طلب أربع', dt=0.05, d=0.25, c=CORAL)
    c.text('على قد جيبه', -390, -110, 140, 'على قد', d=0.45)
    # signed
    d.shot('وفي أكتوبر', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'وفي أكتوبر')
    d.text('أكتوبر 1955', 210, -230, 140, 'وفي أكتوبر', d=0.5, c=CORAL, mark='أكتوبر', until='موزّع تويوتا')
    d.person(560, G + 24, 420, 'وفي أكتوبر', dt=0.15, c=TOYOTA, tie=True, flip=True, z=6, poses=[(None, 'hold'), ('وصار هو', 'cheer')])
    d.person(-560, G + 24, 420, 'وفي أكتوبر', dt=0.3, c=JAMEEL, z=6, poses=[(None, 'stand'), ('وقّعوا معه', 'hold'), ('وصار هو', 'cheer')])
    d.draw(D.sheet(290, 360, 7), -145, -60, 'وقّعوا معه', dt=-0.2, d=0.3, wash_d=0.25)
    d.draw(D.pen(), 60, 130, 'وقّعوا معه', d=0.3, wash_d=0.25, z=6)
    d.text('موزّع تويوتا في السعودية', -60, -210, 100, 'موزّع تويوتا', d=0.7, mark='موزّع')
    return p


def monthly():
    p = Page('monthly', 4)
    a, b, c, d, e, f = road(p, 6)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.shop(560, 440, TEAL), 180, G - 4, None, dt=0.2, d=0.5, wash_d=0.35)
    a.text('الاسم', 590, -210, 130, 'صار معه', dt=0.1, d=0.3, c=CORAL)
    a.text('ما يبيع لحاله', 10, -210, 108, 'ما يبيع', d=0.45)
    a.person(-280, G + 24, 400, 'الناس تبي', c=OCHRE, flip=False, z=6, poses=[(None, 'point'), ('وما معها', 'sad')])
    a.person(-470, G + 24, 390, 'الناس تبي', dt=0.15, c=OLIVE, z=5, poses=[(None, 'point'), ('وما معها', 'shrug')])
    a.person(-660, G + 24, 400, 'الناس تبي', dt=0.3, c=ROSE, cloak=(150, 120, 110), z=5, poses=[(None, 'point'), ('وما معها', 'shrug')])
    a.text('الثمن كامل؟', -430, -70, 112, 'ثمنها كامل', dt=-0.2, d=0.4, c=CORAL, mark='كامل')
    # come back when you have it
    b.shot('وش تسوي', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وش تسوي')
    b.person(560, G + 24, 430, 'وش تسوي', c=JAMEEL, flip=True, z=6, poses=[(None, 'think'), ('تقول له', 'talk')])
    b.person(-200, G + 24, 400, 'تقول له', dt=-0.1, c=OCHRE, z=6, poses=[(None, 'stand'), ('لما تجمع', 'walk', -420, 0.0)])
    b.says('ارجع لما تجمع', 200, -200, 640, 190, 'ارجع لما', 96, 'right')
    # a second door
    c.shot('عبداللطيف فتح', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'عبداللطيف فتح')
    c.door(560, -130, 260, 540, CORAL, [dict(cue='عبداللطيف فتح', to=0.0)], cue='عبداللطيف فتح')
    c.door(230, -130, 260, 540, TEAL, [dict(cue='باب ثاني', to=1.0, d=0.6)], cue='عبداللطيف فتح', dt=0.15)
    c.text('باب ثاني', 400, -230, 120, 'باب ثاني', d=0.35, c=CORAL, mark='ثاني')
    jeep(c, -330, 'خذها الحين', GREEN, 0.9)
    c.person(-460, G + 24, 400, 'خذها الحين', c=OCHRE, z=6, poses=[(None, 'cheer')])
    c.text('خذها الحين', -330, -230, 120, 'خذها الحين', d=0.4, until='أوائل اللي')
    for i in range(5):
        c.draw(D.calendar(120, 112), -40 - 145 * i, -110, 'وادفع كل', dt=0.13 * i - 0.1, d=0.18, wash_d=0.15, sound='paper')
        c.draw(D.coin(26), 20 - 145 * i, -28, 'وادفع كل', dt=0.13 * i + 0.1, d=0.12, wash_d=0.1, z=6, pop=True, sound='coin' if i % 2 == 0 else 'none')
    c.text('من أوائل التقسيط في السعودية', -350, -230, 64, 'أوائل اللي', d=0.7, mark='أوائل')
    # the same move
    d.shot('دقق فيها', 20, 0, 1.02, -0.3, d=0.9)
    d.text('نفس الحركة', -40, -250, 140, 'نفس الحركة', d=0.45, c=CORAL, mark='نفس')
    half(d, 400, 110, 740, 480, (240, 226, 190), 'الزبون ناقصه', moves=[dict(cue='كل واحد', dt=0.2, x=-30, d=0.4)])
    half(d, -400, 110, 740, 480, (214, 236, 214), 'والتاجر ناقصه', moves=[dict(cue='كل واحد', dt=0.2, x=30, d=0.4)])
    d.person(630, 340, 340, 'الزبون ناقصه', c=OCHRE, flip=True, z=6, poses=[(None, 'shrug'), ('الثاني اللي', 'cheer')])
    d.draw(D.clockface(90), 300, 60, 'ناقصه وقت', dt=-0.1, d=0.3, wash_d=0.25, z=5)
    d.text('وقت', 300, 255, 110, 'ناقصه وقت', d=0.3, halo=False, z=6)
    d.person(-630, 340, 340, 'والتاجر ناقصه', c=JAMEEL, z=6, poses=[(None, 'shrug'), ('الثاني اللي', 'cheer')])
    d.draw(D.smiley(80), -300, 60, 'ناقصه زبون', dt=-0.1, d=0.3, wash_d=0.25, z=5)
    d.text('زبون', -300, 255, 110, 'ناقصه زبون', d=0.3, halo=False, z=6)
    # this is the partnership
    e.shot('هذي هي', 20, 10, 1.02, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'هذي هي')
    e.text('الشراكة', -40, -210, 220, 'الشراكة. مو', dt=-0.1, d=0.4, c=CORAL, mark='الشراكة')
    e.person(430, G + 24, 420, 'هذي هي', c=JAMEEL, flip=True, z=6, poses=[(None, 'stand'), ('اثنين، لو', 'hands'), ('الثاني يخسر', 'sad')])
    e.person(-430, G + 24, 420, 'هذي هي', dt=0.15, c=TOYOTA, tie=True, z=6, poses=[(None, 'stand'), ('اثنين، لو', 'hands'), ('راح واحد', 'walk', -300, 0.0), ('عشان كذا', 'walk', 0, 0.0), ('بعض. السيارات', 'cheer', 0)])
    e.draw(D.gift(150, 130), -75, 120, 'يتفضّل على', dt=-0.1, d=0.3, wash_d=0.25, until='اثنين، لو')
    e.cross(0, 180, 260, 220, 'على واحد. اثنين', dt=0.0, until='اثنين، لو')
    e.text('2', 0, 150, 220, 'اثنين، لو', d=0.25, until='عشان كذا')
    e.draw(D.chain(5, 30), -170, 210, 'عشان كذا', dt=0.2, d=0.4, wash_d=0.3)
    e.text('ما تركوا بعض', 0, 60, 110, 'ما تركوا', d=0.45)
    # four, then thousands, then seventy years
    f.shot('السيارات الأربع', 20, 10, 1.02, -0.3, d=0.9)
    f.ground(-1000, 1000, G, 'السيارات الأربع')
    for i in range(4):
        jeep(f, 690 - 105 * i, 'السيارات الأربع', JEEPS[i], 0.24, dt=0.08 * i - 0.1, d=0.15, wash_d=0.15, pop=True)
    f.text('4', 570, 210, 130, 'السيارات الأربع', d=0.2)
    for i, (h, w, q) in enumerate(((230, 'عشرات الألوف', 'عشرات الألوف'), (400, 'مئات الألوف', 'وبعدها مئات'))):
        x = 170 - 370 * i
        f.draw(D.box(290, h, (TEAL, CORAL)[i], 8), x - 145, G - h, q, dt=-0.1, d=0.35, wash_d=0.3)
        f.text(w, x, G - h - 56, 62, q, dt=0.1, d=0.35)
    f.text('2025', 600, -230, 130, 'ألفين وخمسة', d=0.4, c=CORAL)
    f.text('70 سنة سوا', -20, -230, 130, 'بسبعين سنة', d=0.45, mark='70')
    f.person(-500, G + 24, 400, 'احتفلوا', c=JAMEEL, z=6, poses=[(None, 'cheer')])
    f.person(-680, G + 24, 400, 'احتفلوا', dt=0.15, c=TOYOTA, tie=True, z=5, poses=[(None, 'cheer')])
    return p


def close():
    p = Page('close', 5)
    a, b, c, d, e, f = road(p, 6)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.text('دورك', 520, -210, 130, 'دورك', d=0.3, c=CORAL, until='ساعدني')
    a.person(480, G + 24, 420, None, c=YOU, flip=True, z=6, poses=[(None, 'stand'), ('أغلبنا يروح', 'walk', 160, 0.0), ('ساعدني', 'talk', 160)])
    a.person(-520, G + 24, 430, 'للي عنده', c=NAVY, tie=True, flip=False, z=6, poses=[(None, 'stand'), ('وهو مشغول', 'hold'), ('وما بيرد', 'shrug')])
    a.says('ساعدني', 260, -170, 420, 180, 'ساعدني', 110, 'left')
    a.text('مشغول', -480, -160, 120, 'وهو مشغول', d=0.3)
    # turn it round: a page in two halves
    b.shot('اقلبها', 20, 0, 1.02, 0.3, d=0.9)
    b.draw(D.uturn(260, 160, CORAL), -180, -330, 'اقلبها', d=0.35)
    b.text('اقلبها', 300, -240, 140, 'اقلبها', d=0.3, c=CORAL, mark='اقلبها')
    b.draw(D.box(1460, 560, CREAM, 8), -750, -150, 'خذ ورقة', d=0.4, wash_d=0.35, z=2, sound='paper')
    b.draw(D.rough([(-20, -140), (-20, 400)], 7), 0, 0, 'واقسمها نصين', d=0.35, z=5)
    b.text('وش ناقصني؟', 350, -50, 106, 'وش ناقصني', d=0.4, halo=False, z=6)
    b.text('وش عندي وغيري\nمحتاجه؟', -390, -20, 96, 'وش عندي', d=0.8, halo=False, c=CORAL, z=6)
    b.draw(D.rough([(100, 110), (600, 112)], 4, GREY), 0, 0, 'وش ناقصني', dt=0.4, d=0.3, z=5)
    b.draw(D.rough([(100, 220), (600, 222)], 4, GREY), 0, 0, 'وش ناقصني', dt=0.6, d=0.3, z=5)
    b.draw(D.rough([(-640, 200), (-140, 202)], 4, GREY), 0, 0, 'محتاجه؟ تسوين', dt=0.0, d=0.3, z=5)
    b.draw(D.rough([(-640, 300), (-140, 302)], 4, GREY), 0, 0, 'محتاجه؟ تسوين', dt=0.2, d=0.3, z=5)
    # sweets and a coffee shop
    c.shot('تسوين حلى', 20, 10, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'تسوين حلى')
    c.person(620, G + 24, 400, 'تسوين حلى', c=ROSE, cloak=(222, 176, 106), flip=True, z=6, poses=[(None, 'hold'), ('وما عندك', 'shrug'), ('ويمكن ناقصه', 'point')])
    c.draw(D.plate(), 250, 200, 'تسوين حلى', dt=0.1, d=0.3, wash_d=0.25, s=0.8)
    c.text('حلى', 370, -130, 130, 'حلى، وما', d=0.25, until='عندك زباين')
    c.text('زباين؟', 300, -240, 120, 'عندك زباين', d=0.3, c=CORAL, until='الكوفي')
    c.draw(D.shop(560, 440, OCHRE), -840, G - 4, 'الكوفي', d=0.45, wash_d=0.35)
    c.text('الكوفي', -560, -130, 120, 'الكوفي', d=0.3)
    c.crowd([-200, -110, -20], G + 18, 300, 'حارتكم عنده', tone=None, c=OLIVE, poses=[(None, 'stand')])
    c.text('عنده زباين', -10, -40, 96, 'عنده زباين', d=0.35)
    c.text('ناقصه حلى', -60, -230, 130, 'ناقصه حلى', d=0.4, c=CORAL, mark='حلى')
    # take four
    d.shot('لا تقولين', 20, 10, 1.02, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'لا تقولين')
    d.person(600, G + 24, 400, 'لا تقولين', c=ROSE, cloak=(222, 176, 106), flip=True, z=6, poses=[(None, 'talk'), ('خذ أربع', 'hold'), ('سهل عليه', 'cheer')])
    d.person(-560, G + 24, 420, 'لا تقولين', dt=0.15, c=OLIVE, z=6, poses=[(None, 'stand'), ('سهل عليه', 'cheer')])
    d.says('وظفني', 260, -190, 420, 170, 'وظفني', 104, 'right', until='خذ أربع')
    d.cross(260, -190, 380, 170, 'وظفني', dt=0.3, until='خذ أربع')
    d.says('خذ 4 حبات، وإذا انباعت نكمل', 110, -190, 1060, 180, 'خذ أربع', 74, 'right', mark='4', until='أربع، مو')
    for i in range(4):
        d.draw(D.plate(), 270 - 165 * i, 250, 'أربع حبات', dt=0.12 * i, d=0.18, wash_d=0.15, s=0.42, pop=True)
    d.text('4 مو 100', 190, -200, 160, 'أربع، مو', d=0.4, c=CORAL, mark='4')
    d.says('إيه', -380, -90, 260, 160, 'يقول إيه', 110, 'left')
    # one name, tonight
    e.shot('اكتب اسم', 20, 0, 1.02, -0.3, d=0.9)
    e.ground(-1000, 1000, G, 'اكتب اسم')
    e.person(620, G + 24, 400, 'اكتب اسم', c=YOU, flip=True, z=6, poses=[(None, 'hold'), ('وابدأ رسالتك', 'talk')])
    e.draw(D.sheet(280, 330, 0, False), 190, -60, 'اكتب اسم', d=0.3, wash_d=0.25)
    e.text('اسم واحد', 330, 80, 58, 'اسم واحد', d=0.35, halo=False, z=6)
    e.draw(D.paperplane(0.9), 20, -240, 'وأرسل له', d=0.3, wash_d=0.25, moves=[dict(cue='وأرسل له', dt=0.35, x=-120, y=-20, d=0.7)])
    e.draw(D.phone(400, 700), -700, -330, 'وابدأ رسالتك', d=0.4, wash_d=0.3)
    e.says('عندي لك…', -500, -120, 330, 150, 'باللي بتعطيه', 66, 'right', c=(203, 228, 200))
    e.says('أبغى منك…', -500, 100, 330, 150, 'باللي تبيه', 66, 'right')
    e.cross(-500, 100, 330, 130, 'باللي تبيه', dt=0.35)
    e.draw(D.tick(70), -270, -150, 'باللي بتعطيه', dt=0.35, d=0.25, z=7)
    # four cars
    f.shot('ترى تويوتا', 20, 10, 1.03, 0.3, d=0.8)
    f.ground(-1000, 1000, G, 'ترى تويوتا')
    f.draw(D.sheet(260, 320, 7), 480, -80, 'بعقد كبير', dt=-0.1, d=0.3, wash_d=0.25)
    f.cross(610, 80, 320, 340, 'كبير. جات', dt=-0.1)
    f.person(330, G + 24, 400, 'ترى تويوتا', c=JAMEEL, flip=True, z=6, poses=[(None, 'stand'), ('بأربع سيارات', 'cheer')])
    for i in range(4):
        jeep(f, 20 - 235 * i, 'بأربع سيارات', JEEPS[i], 0.52, dt=0.12 * i, d=0.22, wash_d=0.2, pop=True)
    f.text('4 سيارات', -260, -110, 200, 'بأربع سيارات', dt=0.1, d=0.4, c=CORAL, mark='4')
    return p


PAGES = {'hook': hook, 'station': station, 'four': four, 'monthly': monthly, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

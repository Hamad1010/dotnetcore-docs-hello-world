"""EP006 «سر السؤال»: what is drawn on each word of the owner's recording (30 Dec 2026). One page per part; each beat of the
story is a cell of the page (06-tools/sketch/parts.py), and the camera walks from cell to cell. Run by the studio
(scripts/storyboard.mjs); `python3 storyboard.py hook door1` draws only those pages."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, DUSK, GREEN, GREY, INK, LIGHT, NAVY, OCHRE, OLIVE, PAPER, RED, ROSE, SAND, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, WHITE, Cell, cells  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
CHRIS, BOB, YOU = BLUE, NAVY, YELLOW
NOUF, NOUF_S, HEAD, HEAD_S, GIRL = ROSE, (168, 84, 86), DUSK, (84, 74, 108), (176, 196, 212)
CARNEGIE, BOTANIST, HOST = OCHRE, GREEN, ROSE
BRANDON = DUSK
WILBUR, ORVILLE = TEAL, OCHRE


def crossed_days(w, h, n):
    """n days crossed out on a drawings.calendar(w, h), from its second row, right to left."""
    a = D.Art()
    for k in range(n):
        x, y = w - (k % 7 + 0.5) * w / 7, 58 + (k // 7 + 1.5) * (h - 70) / 5
        for q in (1, -1):
            a.line([(x - 11 * q, y - 11), (x + 11 * q, y + 11)], w=5, c=CORAL, twice=False)
    return a


DOORS = [(720, TEAL), (300, OCHRE), (-120, ROSE), (-540, BLUE), (-960, DUSK)]


def hook():
    p = Page('hook', 1)
    c = Cell(p, 0, 0)
    # the red car, drawn close up while they recall where the last file stopped
    p.shot(None, -330, 60, 2.05, -1.5)
    p.shot('إذا', 130, 10, 1.62, 1.0, d=1.3)
    p.shot('فيراري', 0, -20, 1.06, 0, d=0.95)
    p.draw(D.car(), -570, -190, d=2.6, s=1.27, wash_cue='فيراري', wash_d=0.9, frm=(0.15, 0.8))
    p.draw(D.drops(n=11, r=640), 20, 40, cue='حمراء،', d=0, wash_d=0.4, sound='none')
    p.text('فيراري حمراء', -170, -330, 96, cue='فيراري', d=0.6)
    p.draw(D.underline(420), -380, -262, cue='حمراء،', dt=0.15, d=0.3)
    p.draw(D.folder(230, 160), -860, -440, cue='الملف', d=0.5, wash_d=0.5, until='خلني أرجع')
    p.text('الملف 05', -744, -348, 40, cue='فات', d=0.3, font='note', w=600, halo=False, until='خلني أرجع')
    for i, (x, y) in enumerate(((560, -300), (330, -370))):
        c.q(x + 95, y + 70, 'وسؤالين', 0.92, dt=0.16 * i)

    # San Francisco, and the man
    p.shot('خلني أرجع', -2130, 40, 0.98, -0.6, d=1.1)
    p.draw(D.bridge(), -2870, -330, cue='خلني أرجع', dt=0.05, d=1.8, wash_dt=0.2, wash_d=1.1)
    p.text('بداية الثمانينات', -2620, -400, 66, cue='لبداية', d=0.7, font='note', until='رجّال اسمه', until_dt=-0.1)
    p.text('سان فرانسيسكو', -2150, 412, 84, cue='سان', d=0.6)
    p.text('San Francisco', -2150, 504, 58, cue='سان', dt=0.5, d=0.45, font='latin', en=True)
    p.shot('رجّال اسمه', -1430, 200, 1.18, 0.8, d=0.85)
    p.draw(D.blob(620, 560, BLUE, 0.30), -1730, 40, cue='رجّال اسمه', d=0, wash_d=0.8, z=1, sound='none')
    p.person(-1420, 560, 420, cue='رجّال اسمه', c=CHRIS, poses=[(None, 'stand'), ('كريس', 'wave'), ('كان يبيع', 'hold')])
    p.draw(D.ground(520), -1680, 566, cue='رجّال اسمه', d=0.3, wash_d=0.5)
    p.text('كريس جاردنر', -1420, -20, 92, cue='كريس', d=0.7)
    p.text('Chris Gardner', -1420, 86, 62, cue='جاردنر', dt=0.1, d=0.45, font='latin', en=True)
    p.shot('كان يبيع', -1220, 250, 1.12, -0.5, d=0.8)
    p.draw(D.device(), -1190, 300, cue='كان يبيع', dt=0.1, d=0.7, wash_d=0.6)
    p.text('أجهزة طبية', -1020, 634, 64, cue='أجهزة', d=0.5, font='note')

    # what he does not have
    p.shot('ما عنده شهادة', -3380, 0, 1.42, 0.6, d=0.9)
    p.shot('ولا معارف', -3990, 10, 1.42, -0.4, d=0.7)
    p.draw(D.diploma(), -3560, -190, cue='ما عنده شهادة', dt=0.05, d=0.55, s=1.15, wash_d=0.4)
    p.draw(D.cross(330, 250), -3540, -180, cue='جامعية', dt=0.2, d=0.3, z=4)
    p.text('شهادة جامعية', -3370, 190, 62, cue='شهادة', d=0.5, font='note')
    for i, x in enumerate((-4190, -4000, -3810)):
        p.person(x, 80 + (20 if i == 1 else 0), 230, cue='ولا معارف', dt=0.08 * i, tone=PALE, poses=[(None, 'hands')], until='وبعد كم')
    p.draw(D.cross(420, 270), -4210, -170, cue='معارف', dt=0.4, d=0.3, z=4, until='وبعد كم')
    p.text('معارف', -4000, 190, 62, cue='معارف', d=0.35, font='note', until='وبعد كم')
    p.shot('وبعد كم', -4745, -10, 1.36, -0.6, d=0.85)
    p.text('بعد كم شهر…', -4740, -300, 66, cue='وبعد كم', d=0.5, font='note')
    p.draw(D.house(), -4940, -180, cue='شهر', dt=-0.1, d=0.6, s=1.12, wash_d=0.5, moves=[dict(cue='بيت.', dt=0.15, a=0.30, d=0.5)])
    p.draw(D.cross(380, 300), -4930, -150, cue='بيت.', dt=0.1, d=0.3, z=4)
    p.text('بيت', -4750, 220, 70, cue='بيت.', d=0.25, font='note')

    # the car park, the man
    g = 1760
    p.shot('في يوم', -4440, 1500, 1.12, 0.5, d=1.0)
    p.draw(D.hospital(), -5080, g - 560, cue='في يوم', dt=0.0, d=0.95, wash_d=0.7)
    p.text('مستشفى', -4700, g - 500, 50, cue='المستشفى', dt=-0.2, d=0.35, halo=False)
    p.person(-4600, g + 24, 330, cue='في يوم', dt=0.5, c=CHRIS, z=4, poses=[('وهو عند', 'stand', 330, 0.05), ('شاف', 'look', 330), ('كريس ما', 'think', 330), ('كريس راح', 'stand', 1020, 0.1), ('ما طلب', 'ask', 1020), ('سأله', 'talk', 1020), ('والسؤالين', 'ask', 1020)])
    p.shot('شاف', -3000, 1520, 1.0, -0.5, d=0.95)
    p.draw(D.car(), -3060, g - 344, cue='شاف', dt=-0.15, d=1.0, s=1.2, wash_cue='ينزل', wash_dt=-0.3, wash_d=0.8)
    p.draw(D.ground(2700, SAND, 34), -4330, g + 4, cue='شاف', d=0.4, wash_d=0.7, z=1)
    p.person(-2560, g + 24, 340, cue='ينزل', dt=0.0, c=BOB, tie=True, z=4, poses=[('ينزل', 'stand', -790, 0.35), ('كريس راح', 'look', -790), ('سأله', 'think', -790), ('والسؤالين', 'talk', -790)])
    # most people
    p.shot('أغلب', -2200, 1540, 0.98, 0.6, d=0.9)
    for i, x in enumerate((-1830, -1660, -1490, -1320)):
        p.person(x, g + 24, 300 - 8 * (i % 2), cue='أغلب', dt=0.09 * i, tone=PALE, flip=True, poses=[(None, 'stand'), ('يطالعون', 'look', 0, 0.05 * i), ('يصورونها', 'ask' if i % 2 == 0 else 'point', 0, 0.06 * i), ('ويكملون', 'stand', 1150, 0.06 * i)])
    p.text('أغلب الناس', -1570, 1330, 74, cue='أغلب', d=0.45, font='note')
    p.draw(D.road([(-1880, 1500), (-1960, 1470), (-2050, 1490)], 7), 0, 0, cue='يطالعون', d=0.35)
    for i, x in enumerate((-1905, -1565)):
        p.draw(D.camera(), x, 1500, cue='يصورونها', dt=-0.25 + 0.12 * i, d=0.25, s=0.36, wash_d=0.2, z=5, pop=True, until='ويكملون')
        p.draw(D.ticks(46, 9, -200, 20, 26, YELLOW), x + 34, 1514, cue='يصورونها', dt=0.12 + 0.2 * i, d=0.2, z=5, until='ويكملون')
    # Chris does not
    p.shot('كريس ما', -3960, 1540, 1.22, -0.8, d=0.9)
    p.text('لا', -4050, 1290, 170, cue='ما سوّى', d=0.25, c=CORAL, until='ما طلب')
    p.shot('كريس راح', -3560, 1540, 1.14, 0.4, d=0.9)
    p.draw(D.arrow([(0, 0), (260, 34), (560, 0)], 34), -4180, g + 100, cue='راح له', dt=-0.1, d=0.45, wash_d=0.35, until='ما طلب', until_dt=0.3)
    p.shot('ما طلب', -3430, 1475, 1.36, -0.4, d=0.8)
    p.draw(D.bubble(330, 200, 'right'), -3920, 1195, cue='ما طلب', dt=0.05, d=0.35, wash_d=0.3, until='سأله', until_dt=-0.1)
    p.draw(D.note(220, 110), -3865, 1240, cue='فلوس،', dt=-0.1, d=0.25, wash_d=0.25, until='سأله', z=3)
    p.draw(D.cross(250, 150), -3880, 1220, cue='فلوس،', dt=0.25, d=0.26, until='سأله', z=4)
    p.draw(D.bubble(300, 210, 'left'), -3130, 1200, cue='ولا طلب', dt=0.0, d=0.35, wash_d=0.3, until='سأله', until_dt=-0.1)
    p.draw(D.briefcase(), -3076, 1214, cue='شغل،', dt=-0.15, s=0.72, d=0.3, wash_d=0.3, until='سأله', z=3)
    p.draw(D.cross(250, 160), -3105, 1210, cue='شغل،', dt=0.3, d=0.26, until='سأله', z=4)
    for i, (x, y) in enumerate(((-3835, 1315), (-3575, 1250))):
        c.q(x, y, 'سؤالين.', 1.1, dt=0.2 * i, tail='right')

    # the door
    p.shot('والسؤالين هذولي', -3420, 2760, 0.98, 0, d=1.1)
    p.draw(D.arrow([(0, 0), (-60, 260), (20, 520)], 40), -3560, 1880, cue='والسؤالين هذولي', dt=0.05, d=0.5, wash_d=0.4)
    c.blob(-3400, 2780, 1500, 900, OCHRE, 0.26, 'والسؤالين هذولي', dt=0.2)
    c.door(-3415, 2470, 330, 600, TEAL, [dict(cue='فتحوا', dt=0.15, to=1, d=0.9)], cue='والسؤالين هذولي', dt=0.25, d=0.7)
    c.ground(-4170, -2670, 3070, 'والسؤالين هذولي', h=36, dt=0.4)
    p.person(-3930, 3096, 360, cue='والسؤالين هذولي', dt=0.45, c=CHRIS, poses=[(None, 'look'), ('كبير', 'cheer'), ('ما كان يدري', 'shrug'), ('وش هم', 'think')])
    p.text('باب كبير', -2940, 2640, 118, cue='باب كبير', d=0.5, mark='كبير', until='وش هم')
    p.text('ما كان يدري إنه موجود', -2920, 2800, 60, cue='ما كان يدري', d=0.9, font='note', until='وش هم')
    p.shot('وش هم', -3140, 2735, 1.20, 0.8, d=0.75, drift=1.4)
    p.text('وش هم؟', -2830, 2700, 180, cue='وش هم', dt=0.05, d=0.3, z=7, mark='هم؟')
    # and you, who know nobody
    e = Cell(p, -5700, 2760)
    e.shot('وليش', 0, 20, 1.08, -0.5, d=1.0)
    e.blob(0, 60, 1300, 760, YELLOW, 0.22, 'وليش')
    e.ground(-640, 640, 330, 'وليش')
    e.person(0, 352, 420, 'وليش', dt=0.2, c=YOU, poses=[(None, 'think'), ('حتى', 'shrug'), ('أحد؟', 'look')])
    for i, x in enumerate((-300, 300)):
        e.q(x, -60, 'ينفعون', 1.1, dt=0.12 * i, tail='right' if i == 0 else 'left')
    e.text('حتى لو ما تعرف أحد؟', -20, -262, 88, 'حتى لو', d=0.9, mark='ما تعرف أحد؟')
    e.crowd((-560, -430, 430, 560), 330, 230, 'ما تعرف', poses=[(None, 'stand')])
    for i, x in enumerate((-495, 495)):
        e.cross(x, 215, 280, 230, 'أحد؟', dt=0.1 * i)
    return p


def corridor():
    p = Page('corridor', 3)
    c = cells(p, 20)

    # welcome
    a = c[0]
    a.shot(None, 0, 20, 1.18, 0.4)
    a.shot('حياكم', 0, 20, 1.0, -0.3, d=0.9)
    a.blob(0, 60, 1500, 860, OCHRE, 0.28, None, dt=-0.3)
    a.door(0, -150, 290, 520, TEAL, [dict(cue='حياكم', to=1, d=0.9)], dt=-0.4, d=0.8)
    a.ground(-760, 760, 372, None, dt=-0.2)
    a.text('حياكم الله', -520, 20, 128, 'حياكم', d=0.6, mark='الله')
    a.draw(D.ribbon(820, 124), -410, -368, 'الموسم الثاني', d=0.5, wash_d=0.35, z=6)
    a.text('غرفة الفرص · الموسم الثاني', 0, -308, 62, 'الموسم الثاني', d=0.8, halo=False, z=7)
    a.draw(D.key(220), 420, 60, 'غرفة الفرص', d=0.4, wash_d=0.3, pop=True)

    # a question for you: a chance you let go
    a = c[1]
    a.shot('خلني أبدأ', 330, 40, 1.30, 0.6, d=0.9)
    a.person(420, 400, 420, 'خلني أبدأ', c=YOU, flip=True, poses=[(None, 'wave'), ('صار لك إنك', 'stand'), ('وفيه شخص', 'look'), ('وسكتّ؟', 'sad')])
    a.text('أنت', 420, -80, 70, 'معك', d=0.2, font='note')
    a.q(130, -120, 'بسؤال يا', 1.5, tail='right', until='وفيه شخص')
    a.ground(-900, 800, 392, 'خلني أبدأ')
    a.shot('صار لك إنك', -60, 20, 1.0, -0.4, d=1.0)
    a.draw(D.lamp(60), 60, -520, 'كنت في مكان', d=0.35, wash_d=0.5, z=1)
    a.crowd((740, 640, 200), 380, 280, 'كنت في مكان', poses=[(None, 'talk')], z=2)
    a.person(-330, 410, 420, 'وفيه شخص', c=NAVY, tie=True, poses=[(None, 'talk')])
    a.draw(D.crossroad(560, 330), -640, -330, 'يغيّر', d=0.7, wash_d=0.5, z=1)
    a.text('طريقك كله', -650, 50, 70, 'طريقك', d=0.4, font='note', mark='كله')
    a.bubble(250, -110, 230, 130, 'وسكتّ؟', 'right')
    a.draw(D.dots(3, 44, 9), 250, -112, 'وسكتّ؟', dt=0.1, d=0.3, z=5, sound='none')

    # a thousand words, too late
    a = c[2]
    a.shot('وبعد ما راح', 0, 0, 1.06, 0.5, d=0.95)
    a.person(-420, 420, 400, 'وبعد ما راح', c=NAVY, tie=True, flip=True, poses=[(None, 'walk'), ('وبعد ما راح', 'stand', -460, 0.25)])
    a.person(260, 420, 430, 'وبعد ما راح', c=YOU, flip=True, poses=[(None, 'look'), ('جاتك', 'hands'), ('كان ودك', 'sad')])
    a.ground(-900, 720, 412, 'وبعد ما راح')
    spots = [(20, -110, 0.9), (520, -90, 0.95), (90, -300, 1.0), (430, -265, 1.0), (650, 90, 0.8), (-90, 90, 0.8), (-60, -385, 0.75), (690, -200, 0.7), (-130, -230, 0.75)]
    for i, (x, y, s) in enumerate(spots):
        a.bubble(x, y, 190 * s, 100 * s, 'جاتك', 'left' if x > 260 else 'right', dt=0.10 * i, d=0.22, pop=True, z=5)
        a.draw(D.lines_of_talk(110 * s, 2), x - 55 * s, y - 20 * s, 'جاتك', dt=0.10 * i + 0.1, d=0.2, z=6, sound='none')
    a.text('1000', -520, -190, 170, 'ألف كلمة', d=0.9, count={'from': 0, 'to': 1000}, c=CORAL)
    a.text('كلمة… بعد ما راح', -520, -40, 66, 'كان ودك', d=0.8, font='note')

    # you are not alone
    a = c[3]
    a.shot('إذا صار', 0, 60, 1.22, -0.5, d=0.95)
    a.shot('مو لحالك', 0, 40, 0.94, 0.3, d=0.9)
    a.blob(0, 80, 1500, 700, YELLOW, 0.20, 'إذا صار')
    a.ground(-900, 900, 372, 'إذا صار')
    a.person(0, 400, 440, 'إذا صار', c=YOU, poses=[(None, 'sad'), ('مو لحالك', 'look'), ('أغلبنا كذا', 'shrug')])
    for i, x in enumerate((-780, -590, -400, 400, 590, 780)):
        a.person(x, 384, 330, 'مو لحالك', dt=0.07 * abs(i - 2.5), tone=PALE, poses=[(None, 'sad' if i % 2 else 'stand')])
        a.bubble(x, 5, 130, 76, 'أغلبنا كذا', 'left', dt=0.08 * i, d=0.2, pop=True)
        a.draw(D.dots(3, 26, 6), x, 4, 'أغلبنا كذا', dt=0.08 * i + 0.1, d=0.15, z=5, sound='none')
    a.text('مو لحالك', 0, -240, 128, 'مو لحالك', d=0.5, mark='لحالك')

    # next time you will know
    a = c[4]
    a.shot('وهالملف', 0, 20, 1.12, -0.4, d=0.95)
    a.draw(D.folder(420, 290), 190, -200, 'وهالملف', d=0.55, wash_d=0.45)
    a.text('الملف 06', 400, -30, 80, 'وهالملف', dt=0.25, d=0.35, halo=False)
    a.person(-420, 380, 420, 'المرة الجاية', c=YOU, poses=[(None, 'think'), ('تعرف وش', 'talk')])
    a.ground(-820, 640, 372, 'وهالملف')
    a.draw(D.thin_arrow([(150, 40), (-20, 20), (-160, 60)]), 0, 0, 'المرة الجاية', d=0.35)
    a.q(-190, -200, 'تعرف وش', 1.45, tail='left')
    a.text('المرة الجاية… تعرف وش تقول', -40, 450, 64, 'تعرف وش', d=0.9, font='note')

    # last file's question
    a = c[5]
    a.shot('في آخر الملف', 60, 0, 1.10, 0.5, d=1.0)
    a.draw(D.folder(330, 230), 420, -330, 'في آخر الملف', d=0.5, wash_d=0.4)
    a.text('الملف 05', 585, -190, 60, 'الملف الخامس', d=0.35, halo=False)
    a.says('مين الشخص اللي فتح لك باب…\nوهو ما يدري؟', -260, -250, 880, 260, 'سؤال: مين', 60, 'right', ASK, word='مين الشخص', d=1.9, font='hand')
    a.door(300, 20, 190, 340, ROSE, [dict(cue='فتح لك', to=1, d=0.8)], cue='الشخص اللي', d=0.6)
    a.ground(-760, 640, 358, 'في آخر الملف')
    a.person(0, 382, 340, 'الشخص اللي', c=TEAL, poses=[(None, 'point'), ('وهو ما يدري', 'shrug')])
    a.person(-420, 382, 340, 'أنا أعطيتكم', c=YOU, poses=[(None, 'stand'), ('الشخص اللي', 'look'), ('وهو ما يدري', 'think')])
    a.text('أنت', -420, 10, 54, 'أنا أعطيتكم', dt=0.3, d=0.2, font='note')

    # one minute: the first time you spoke
    a = c[6]
    a.shot('بس فكّر', 260, 0, 1.12, -0.5, d=1.05)
    a.shot('أول ما تكلمته', -60, 0, 1.0, 0.4, d=0.85)
    a.draw(D.stopwatch(), 480, -40, 'فكّر فيه', d=0.65, s=1.5, wash_d=0.5)
    a.draw(D.hand(112, 9, CORAL), 480, -40, 'دقيقة، أول', d=0.15, z=4, spin=dict(cue='دقيقة، أول', end='كثير منا', turns=1), sound='none')
    a.text('دقيقة', 480, 260, 84, 'دقيقة، أول', d=0.35, font='note')
    a.person(-560, 420, 400, 'أول ما تكلمته', c=YOU, poses=[(None, 'talk')])
    a.person(-150, 420, 400, 'أول ما تكلمته', dt=0.12, c=TEAL, flip=True, poses=[(None, 'look'), ('وش اللي', 'talk')])
    a.ground(-780, 60, 408, 'أول ما تكلمته')
    a.bubble(-430, -130, 230, 130, 'تكلمته', 'left')
    a.draw(D.lines_of_talk(140, 2), -500, -154, 'تكلمته', dt=0.15, d=0.3, z=5, sound='none')
    a.text('وش اللي صار؟', -360, -320, 110, 'وش اللي صار', d=0.5, mark='صار؟')

    # it started with a word, or a question
    a = c[7]
    a.shot('كثير منا', 0, 40, 1.0, -0.4, d=1.0)
    a.draw(D.rough([(640, 400), (380, 430), (120, 340), (-180, 400), (-460, 300), (-680, 180), (-780, 30)], 8), 0, 0, 'كثير منا', dt=0.2, d=1.3)
    a.blob(-80, 320, 1560, 400, GREEN, 0.34, 'كثير منا', dt=0.2)
    a.person(640, 398, 390, 'كثير منا', c=YOU, flip=True, poses=[(None, 'stand'), ('بكلمة', 'talk'), ('بسؤال. في', 'ask')])
    a.draw(D.flag(200), -786, 32, 'قصته', d=0.35, wash_d=0.3)
    a.text('قصته', -640, -90, 78, 'قصته', d=0.3, font='note')
    a.says('كلمة', 300, -70, 310, 150, 'بكلمة', 80, 'right')
    a.says('سؤال؟', -60, -230, 360, 170, 'بسؤال. في', 94, 'right', ASK, pop=True)

    # the season: conversations that opened doors
    a = c[8]
    a.shot('في هذا الموسم', 0, 10, 1.04, 0.4, d=0.95)
    a.draw(D.talkkey(), 60, -70, 'المحادثات اللي', dt=-0.1, d=0.7, s=1.2, wash_d=0.5, z=6, moves=[dict(cue='فتحت الأبواب', dt=-0.1, x=-250, y=30, d=0.4)])
    a.door(-480, -190, 250, 470, TEAL, [dict(cue='فتحت الأبواب', dt=0.2, to=1, d=0.8)], cue='بنتكلم', d=0.7)
    a.ground(-860, 760, 284, 'بنتكلم')
    a.text('الموسم الثاني', 60, -330, 92, 'هذا الموسم', d=0.6)
    a.text('المحادثات اللي فتحت الأبواب', 0, 400, 80, 'المحادثات اللي', d=1.2, font='note')

    # every file, one kind; today: the question
    a = c[9]
    a.shot('كل ملف', 0, 30, 1.04, -0.4, d=0.9)
    for i, (n, col) in enumerate((('06', OCHRE), ('07', ROSE), ('08', TEAL), ('09', BLUE), ('10', DUSK))):
        x = 640 - 320 * i
        a.draw(D.folder(266, 196, col), x - 133, -40, 'كل ملف', dt=0.05 + 0.16 * i, d=0.32, wash_d=0.3)
        a.text(n, x, 78, 88, 'كل ملف', dt=0.22 + 0.16 * i, d=0.18, halo=False)
    a.text('كل ملف… نوع واحد من المحادثات', 0, 300, 70, 'نوع واحد', d=0.9, font='note')
    a.shot('واليوم', 500, -60, 1.45, 0.7, d=0.8)
    a.ring(640, 62, 350, 280, 'واليوم', dt=0.1)
    a.text('اليوم: السؤال', 560, -210, 112, 'السؤال. والكلام', dt=-0.15, d=0.5, mark='السؤال')

    # it is for you
    a = c[10]
    a.shot('والكلام هنا', 0, -40, 1.12, -0.5, d=0.95)
    a.bubble(0, -100, 640, 380, 'والكلام هنا', 'left', d=0.5, until='معلّم')
    a.text('لك', 0, -110, 230, 'لك أنت', d=0.25, c=CORAL, until='معلّم')
    a.ticks(0, -100, 'لك أنت', r=370, n=9, a0=-170, a1=-10, l=46, dt=0.1, until='معلّم')
    a.shot('معلّم', 0, 70, 1.06, 0.3, d=0.9)
    who = (('معلّم', 'معلّم', D.book(), 0.66, 78, 50, CHRIS), ('صانع محتوى', 'صانع محتوى', D.camera(), 0.72, 76, 59, DUSK), ('فني', 'فني', D.wrench(), 0.74, 46, 62, OCHRE), ('كاتب', 'كاتب', D.pen(), 0.76, 51, 57, GREEN), ('منسّق مشاريع', 'منسّق', D.clipboard(), 0.62, 50, 67, ROSE))
    for i, (t, cue, art, s, hw, hh, col) in enumerate(who):
        x = 640 - 320 * i
        a.person(x, 360, 380, cue, c=col, poses=[(None, 'wave'), (who[i + 1][1] if i < 4 else 'وبدايتك', 'stand')])
        a.draw(art, x - hw, -150 - hh, cue, dt=0.1, d=0.35, s=s, wash_d=0.3, pop=True)
        a.text(t, x, 440, 58 if len(t) < 9 else 48, cue, dt=0.05, d=0.3, font='note')
    a.ground(-820, 820, 356, 'معلّم')

    # a small start
    a = c[11]
    a.shot('وبدايتك', 420, 20, 1.16, -0.5, d=0.95)
    a.blob(430, 60, 760, 620, GREEN, 0.26, 'وبدايتك')
    a.draw(D.sprout(), 430, 330, 'وبدايتك', dt=0.1, d=0.9, s=1.9, wash_d=0.6)
    a.text('بدايتك… على قدها', 430, -180, 84, 'وبدايتك', dt=0.1, d=0.9, until='لا علاقات', until_dt=-0.35)
    a.shot('ما عندك', -260, 30, 1.0, 0.5, d=0.95)
    for i, x in enumerate((-60, -200)):
        a.person(x, 170, 240, 'لا علاقات', dt=0.08 * i, tone=PALE, poses=[(None, 'hands')])
    a.cross(-130, 50, 320, 250, 'علاقات', dt=0.35)
    a.text('علاقات', -130, 290, 62, 'علاقات', d=0.3, font='note')
    a.draw(D.note(280, 138), -590, -20, 'ولا فلوس', d=0.3, wash_d=0.3)
    a.cross(-450, 48, 310, 210, 'فلوس ولا', dt=0.15)
    a.text('فلوس', -450, 290, 62, 'ولا فلوس', d=0.25, font='note')
    a.draw(D.emptybox(), -920, -40, 'ولا شي.', d=0.35, wash_d=0.3)
    a.text('ولا شي', -795, 290, 62, 'ولا شي.', d=0.3, font='note')

    # the famous line
    a = c[12]
    a.shot('وبصراحة', 0, 0, 1.08, 0.5, d=1.0)
    a.blob(0, 0, 1500, 820, DUSK, 0.18, 'وبصراحة')
    a.draw(D.folder(300, 210), 480, 70, 'أبدأ الملف', d=0.45, wash_d=0.4)
    a.text('الملف 06', 630, 200, 56, 'أبدأ الملف', dt=0.2, d=0.3, halo=False)
    a.says('جملة مشهورة', 180, -200, 560, 190, 'بجملة', 88, 'right', d=0.6)
    a.draw(D.easel(420), -500, 500, 'يقولون إنها', d=0.4, z=1)
    a.draw(D.blackboard(560, 340), -780, -150, 'يقولون إنها', d=0.6, wash_d=0.5, z=3)
    a.text('E = mc²', -500, 16, 108, 'لأينشتاين', d=0.5, font='latin', en=True, c=WHITE, halo=False)
    a.text('أينشتاين؟', -500, -250, 84, 'لأينشتاين', dt=0.1, d=0.45, mark='أينشتاين؟')

    # an hour: 55 and 5
    a = c[13]
    a.shot('«لو عندي', 0, 0, 1.0, -0.4, d=0.95)
    a.shot('حلوة', 10, 26, 1.0, 0.5, d=0.8)
    a.draw(D.stopwatch(), 0, -30, '«لو عندي', d=0.7, s=2.05, wash_d=0.5, until='خمسة وخمسين', until_dt=-0.1)
    a.draw(D.hand(200, 14, CORAL), 0, -30, 'ساعة', d=0.12, z=4, spin=dict(cue='ساعة', end='بقضي', turns=1), sound='none', until='خمسة وخمسين', until_dt=-0.1)
    a.text('ساعة وحدة… ومشكلة', 0, 330, 78, 'ساعة', d=0.9, font='note', until='خمسة وخمسين')
    a.draw(D.pie(250, 55 / 60), 0, -30, 'خمسة وخمسين', d=0.6, wash_d=0.5, z=3)
    a.text('55', 520, -100, 210, 'خمسة وخمسين', d=0.5, count={'from': 0, 'to': 55})
    a.text('دقيقة… أدوّر السؤال الصح', 590, 60, 52, 'أدوّر السؤال', d=0.8, font='note', mark='السؤال الصح')
    a.text('5', -480, -100, 210, 'وخمس دقايق', d=0.25, c=CORAL)
    a.text('دقايق… أحلها', -500, 60, 60, 'دقايق أحلها', d=0.45, font='note')
    a.text('حلوة، صح؟', 0, 350, 96, 'حلوة', d=0.35)

    # no proof
    a = c[14]
    a.shot('بس رحت', 0, 10, 1.10, 0.5, d=0.95)
    for i, (x, y, r) in enumerate(((330, -200, 5), (20, -170, -4), (-300, -210, 3))):
        a.draw(D.sheet(280, 360), x, y, 'بس رحت', dt=0.12 * i, d=0.4, wash_d=0.3, z=2 + i, moves=[dict(cue='بس رحت', dt=0, r=r, d=0.01)])
    a.draw(D.magnifier(110), 470, -40, 'مصدرها', dt=-0.1, d=0.45, wash_d=0.3, z=8, moves=[dict(cue='مصدرها', dt=0.35, x=-330, y=60, d=0.7), dict(cue='وما لقيت', dt=0.1, x=-680, y=-20, d=0.8)])
    a.text('وين المصدر؟', 20, -330, 88, 'مصدرها', d=0.5)
    a.draw(D.rubber(620, 170), -300, 230, 'أي دليل', dt=0.1, d=0.3, z=9, rot=0, pop=True)
    a.text('ما فيه أي دليل', 10, 312, 96, 'أي دليل', dt=0.2, d=0.4, c=CORAL, z=10, rot=-2)

    # 1966
    a = c[15]
    a.shot('أقدم شي', 330, 0, 1.14, -0.5, d=0.95)
    a.draw(D.newspaper(380, 470), 380, -270, 'أقدم شي', d=0.75, wash_d=0.5)
    a.text('مقال', 570, 270, 70, 'مقال', d=0.3, font='note')
    a.text('1966', 110, -190, 160, 'ألف وتسعمية', d=0.6, c=CORAL, mark='1966')
    a.shot('كان ناسبها', -240, 20, 1.04, 0.4, d=0.95)
    a.draw(D.institute(), -940, -190, 'لأستاذ', d=0.8, s=0.82, wash_d=0.5, z=1)
    a.text('جامعة ييل', -660, 290, 74, 'جامعة ييل', d=0.45)
    a.text('Yale University', -660, 380, 54, 'جامعة ييل', dt=0.4, d=0.45, font='latin', en=True)
    a.person(-230, 330, 400, 'لأستاذ', c=TEAL, tie=True, poses=[(None, 'talk'), ('وما ذكر', 'shrug')])
    a.ground(-400, 60, 320, 'لأستاذ')
    a.card(-260, -165, 260, 110, 'وما ذكر', d=0.3)
    a.text('اسمه: ؟؟؟', -260, -171, 54, 'حتى اسمه', d=0.4, halo=False, c=CORAL)

    # even the numbers were different
    a = c[16]
    a.shot('حتى الأرقام', 0, 10, 1.08, -0.4, d=0.95)
    a.draw(D.pie(150, 55 / 60), 480, -60, 'حتى الأرقام', d=0.4, wash_d=0.35)
    a.text('55 + 5', 480, 170, 80, 'حتى الأرقام', dt=0.2, d=0.35, en=True)
    a.cross(480, 20, 380, 420, 'كانت غير', dt=0.1)
    a.draw(D.arrow([(0, 0), (-120, -30), (-230, 0)], 34), 230, -30, 'كانت غير', dt=0.2, d=0.35, wash_d=0.3)
    a.draw(D.pie(220, 40 / 60), -330, -60, 'أربعين دقيقة', d=0.5, wash_d=0.4)
    a.text('40', 40, -200, 150, 'أربعين دقيقة', dt=0.1, d=0.3, mark='40')
    a.text('20', -660, -160, 130, 'وعشرين.', d=0.25, c=CORAL)
    a.text('دقيقة', -330, 260, 70, 'أربعين دقيقة', dt=0.4, d=0.3, font='note')

    # a file about the question that began with a question
    a = c[17]
    a.shot('يعني الملف', 20, -6, 1.06, 0.5, d=0.95)
    a.draw(D.folder(620, 420), -310, -130, 'يعني الملف', d=0.7, wash_d=0.5)
    a.text('الملف 06', 0, 80, 100, 'اللي عن', d=0.45, halo=False)
    a.text('السؤال', 0, 200, 76, 'السؤال، بدأ', d=0.35, font='note', halo=False)
    a.says('وين المصدر؟', -20, -270, 680, 210, 'بسؤال: وين', 112, 'left', ASK, word='وين المصدر؟ فكل', d=0.5, pop=True)
    a.ticks(-20, -270, 'وين المصدر؟ فكل', r=390, n=6, a0=-200, a1=-150, l=40, dt=0.25)

    # every story is documented, but one
    a = c[18]
    a.shot('فكل قصة', 0, 10, 1.02, -0.4, d=1.0)
    pics = [(D.car(), 0.22, 198, 66), (D.school(), 0.26, 182, -112), (D.plant(0), 0.62, 2, -130), (D.camera(), 0.72, 151, 118), (D.letter(), 0.58, 174, 116)]
    for i, (art, s, pw, ph) in enumerate(pics):
        x = 680 - 340 * i
        a.card(x, -40, 290, 330, 'فكل قصة', dt=0.12 * i, d=0.3)
        a.draw(art, x - pw / 2, -70 - ph / 2, 'فكل قصة', dt=0.12 * i + 0.15, d=0.3, s=s, wash_d=0.3, z=4)
        if i != 1:
            a.draw(D.seal(48), x, 128, 'موثّقة', dt=0.10 * i, d=0.25, wash_d=0.25, z=6, pop=True)
    a.text('موثّقة', 0, 300, 100, 'موثّقة', dt=0.1, d=0.4, font='note', until='وبقول لكم', until_dt=0.2)
    a.shot('إلا وحدة', 340, 0, 1.40, 0.4, d=0.85)
    a.ring(340, -40, 350, 400, 'إلا وحدة', dt=0.05)
    a.text('إلا وحدة', 340, -310, 88, 'إلا وحدة', d=0.4, c=CORAL)
    a.text('أقولها لكم لما نوصلها', 340, 250, 60, 'وبقول لكم', d=0.9, font='note')
    a.draw(D.star(40), 340, 128, 'لما نوصلها', d=0.25, wash_d=0.2, z=6, pop=True)

    # the title
    a = c[19]
    a.shot('هذا الملف السادس', 0, 0, 1.06, 0, d=1.0, drift=1.5)
    a.blob(0, 0, 1500, 780, OCHRE, 0.28, 'هذا الملف السادس')
    a.text('الملف 06', 0, -220, 94, 'السادس', dt=-0.1, d=0.4, font='note')
    a.draw(D.ribbon(1000, 214), -500, -110, 'السادس', d=0.5, wash_d=0.35)
    a.text('سر السؤال', 0, -8, 160, 'سر السؤال.', d=0.6, mark='السؤال', halo=False)
    a.ticks(0, 270, 'سر السؤال.', r=720, n=7, a0=-150, a1=-30, l=60, dt=0.5, d=0.4)

    # the corridor and its five doors
    k = Cell(p, -5600, 4680)
    w, h, top, floor = 236, 440, -140, 300
    k.shot('قدامنا', 60, 10, 0.80, 0.3, d=1.3)
    k.draw(D.wall(2560, 640), -1190, floor, 'قدامنا', dt=-0.2, d=1.0, wash_d=1.0, z=0, frm=(0.95, 0.5))
    for i, x in enumerate((640, 20, -640)):
        k.draw(D.lamp(56), x, -340, 'ممر', dt=0.1 * i, d=0.35, wash_d=0.6, z=1)
    k.person(1130, 326, 330, 'قدامنا', dt=0.2, c=YOU, flip=True, z=6, until='بسم الله', until_dt=1.6, poses=[(None, 'look'), ('يلا', 'stand', -90, 0.1), ('بسم الله', 'point', -90), ('نفتح', 'stand', -270, 0.0)])
    cues = {0: [dict(cue='نفتح', dt=-0.1, to=1, d=0.7)], 1: [dict(cue='وفي كل قصة', to=0.55, d=0.6), dict(cue='ينقفل', dt=0.05, to=0, d=0.22)],
            2: [dict(cue='في الباب الثالث', dt=0.2, to=1, d=0.6)], 4: [dict(cue='وفي الباب الخامس', dt=0.2, to=1, d=0.6)]}
    for i, (x, col) in enumerate(DOORS):
        st = cues.get(i, [dict(cue='نفتح', dt=60, to=0)])
        if i != 3:
            k.draw(D.light(w, h), x, top, st[0]['cue'], dt=st[0].get('dt', 0), d=0, wash_d=0.6, z=1, frm=(0.5, 0.7), sound='none', until='ينقفل' if i == 1 else None, until_dt=0.2)
        k.draw(D.doorframe(w, h), x, top, 'خمس أبواب', dt=-0.25 + 0.11 * i, d=0.35, wash_d=0.35, z=2, quiet=True)
        k.draw(D.door(w, h, col), x, top, 'خمس أبواب', dt=-0.12 + 0.11 * i, d=0.4, wash_d=0.35, z=3, sound='none', swing=dict(hinge='right', w=w, h=h, angle=74, steps=st))
        k.text(str(i + 1), x + w / 2, top - 66, 66, 'خمس أبواب', dt=0.1 + 0.11 * i, d=0.15)
    offs = ('بسم الله', 'وفي كل قصة', 'في الباب الثالث', None, 'وفي الباب الخامس')
    pics = [(D.car(), 0.145, 131, 44), (D.book(), 0.42, 99, 64), (D.bubble(230, 126), 0.44, 101, 66), (D.camera(), 0.46, 97, 75), (D.letter(), 0.35, 105, 70)]
    for i, ((x, _), (art, s, pw, ph)) in enumerate(zip(DOORS, pics)):
        o = dict(until=offs[i], until_dt=-0.1, pop=True, quiet=True)
        k.draw(D.plaque(74), x + w / 2, top + 126, 'باب قصة', dt=0.08 * i, d=0.22, wash_d=0.2, z=4, **o)
        k.draw(art, x + w / 2 - pw / 2, top + 126 - ph / 2, 'باب قصة', dt=0.08 * i + 0.1, d=0.3, s=s, wash_d=0.3, z=5, **o)
    # the wrong word shuts a door
    k.shot('وفي كل قصة', 330, 12, 1.42, 0.7, d=0.95)
    k.person(660, 326, 330, 'وفي كل قصة', dt=0.05, tone='rgb(98,88,80)', flip=True, until='في الباب الثالث', until_dt=0.3, poses=[(None, 'stand'), ('شي غلط', 'talk'), ('ينقفل', 'sad', 0, 0.2)], z=6)
    k.draw(D.bubble(250, 130, 'right'), 420, -170, 'لو انقال', d=0.35, wash_d=0.3, z=5, until='في الباب الثالث', until_dt=0.3)
    k.draw(D.scribble(180, 70), 456, -138, 'شي غلط', d=0.5, z=6, until='في الباب الثالث', until_dt=0.3)
    k.draw(D.lock(), DOORS[1][0] + 70, 10, 'ينقفل', dt=0.3, d=0.25, s=0.78, wash_d=0.25, z=5, pop=True)
    # the third door: a dinner
    k.shot('في الباب الثالث', DOORS[2][0] + w / 2, 15, 1.62, -0.6, d=0.8)
    k.shot('رجّال ما', 0, 1500, 1.02, 0.4, d=0.9)
    k.blob(0, 1470, 1500, 820, OCHRE, 0.24, 'الثالث،')
    k.draw(D.table(), -490, 1610, 'الثالث،', dt=0.1, d=0.8, wash_d=0.6, z=5)
    for x, col, f, q in ((-330, HOST, False, 'talk'), (330, BOTANIST, True, 'talk'), (0, CARNEGIE, False, 'sit')):
        k.person(x, 1810, 400, 'الثالث،', dt=0.3, c=col, flip=f, bust=True, poses=[(None, q)] + ([('أمتع', 'cheer')] if x == 0 else [('أمتع', 'look')]), z=2)
    for x, tail in ((-445, 'right'), (455, 'left')):
        k.bubble(x, 1243, 230, 126, 'ما تكلم', tail, dt=0.25)
        k.draw(D.lines_of_talk(150, 2), x - 75, 1226, 'تقريبًا', dt=0.0, d=0.4, z=5, sound='none')
    k.draw(D.bubble(130, 84, 'left'), 30, 1290, 'ما تكلم', d=0.3, wash_d=0.3, until='وطلع')
    k.draw(D.dots(3, 26, 6), 96, 1330, 'ما تكلم', dt=0.2, d=0.2, z=5, sound='none', until='وطلع')
    k.spinning(0, 1110, 78, 'طول فترة', 'وطلع', 3, c=INK)
    k.draw(D.star(56), 0, 1350, 'أمتع', d=0.3, wash_d=0.25, z=6, pop=True)
    k.text('أمتع واحد في السهرة', 0, 1920, 88, 'أمتع', d=0.9, mark='أمتع')
    # the fifth: a letter
    k.shot('وفي الباب الخامس', DOORS[4][0] + w / 2, -4, 1.62, 0.6, d=0.9)
    k.shot('رسالة كتبها', -1960, 1490, 1.06, -0.4, d=0.8)
    gr = 1810
    k.blob(-1910, 1470, 1300, 700, TEAL, 0.20, 'الخامس،')
    k.draw(D.letter(), -2130, 1080, 'رسالة كتبها', dt=-0.2, d=0.45, s=1.05, wash_d=0.35, z=8, moves=[dict(cue='لمؤسسة', dt=0.05, x=-480, y=-20, r=-8, d=0.6), dict(cue='علمية', dt=0.25, x=-880, y=80, s=0.55, r=4, d=0.6)])
    k.person(-1530, gr, 370, 'اثنين', dt=-0.1, c=WILBUR, flip=True, poses=[(None, 'stand'), ('يصلّحون', 'point')], z=4)
    k.person(-2330, gr, 370, 'اثنين', dt=0.05, c=ORVILLE, poses=[(None, 'stand'), ('يصلّحون', 'point')], z=4)
    k.draw(D.bicycle(), -2150, gr, 'يصلّحون', dt=-0.2, d=0.9, s=1.0, wash_d=0.5)
    k.draw(D.wrench(), -1700, 1520, 'سياكل', dt=0.0, d=0.3, s=0.62, wash_d=0.3, z=5, pop=True)
    k.text('سياكل', -1930, 1925, 74, 'سياكل', d=0.35, font='note')
    k.draw(D.ground(2700, SAND, 30), -3900, gr + 2, 'رسالة كتبها', dt=0.3, d=0.5, wash_d=0.7, z=1)
    k.shot('لمؤسسة', -2780, 1480, 0.90, 0.3, d=1.0)
    k.draw(D.institute(), -3560, gr - 481, 'لمؤسسة', dt=0.0, d=0.85, wash_d=0.5)
    k.text('مؤسسة علمية مشهورة', -3220, 1925, 66, 'علمية', dt=-0.1, d=0.8, font='note')
    k.text('التفاصيل… بعدين', -2480, 1190, 74, 'تفاصيلها', dt=-0.1, d=0.7, font='note', mark='بعدين')
    # back to the first door, and through it
    k.shot('يلا', DOORS[0][0] + w / 2 + 30, 60, 1.28, -0.4, d=0.8)
    k.shot('الباب الأول', DOORS[0][0] + w / 2 + 6, 90, 4.4, 0, d=0.95, drift=0)
    return p


def door1():
    p = Page('door1', 4)
    # who he was (the approved trial page, on the new recording's words)
    p.shot(None, 40, 60, 1.16, 0.5)
    p.draw(D.blob(900, 760, BLUE, 0.28), -560, -290, d=0, wash_d=0.8, z=0, sound='none')
    p.person(-120, 440, 460, c=CHRIS, poses=[(None, 'wave'), ('كان يبيع', 'hold')])
    p.draw(D.ground(620), -420, 446, d=0.3, wash_d=0.5, z=1)
    p.text('كريس', 330, 20, 150, cue='لكريس', d=0.35, until='أجهزة طبية', until_dt=-0.7)
    p.text('خوينا', 330, 170, 84, cue='خوينا', d=0.35, font='note', until='أجهزة طبية', until_dt=-0.7)
    p.draw(D.heart(30), 500, 176, cue='خوينا', dt=0.3, d=0.25, wash_d=0.25, pop=True, until='أجهزة طبية', until_dt=-0.7)
    p.shot('كان يبيع', -760, 70, 0.96, -0.5, d=1.0)
    p.draw(D.device(), -640, 90, cue='كان يبيع', dt=0.25, d=0.6, wash_d=0.5, s=1.1)
    p.text('أجهزة طبية', -455, 460, 64, cue='أجهزة', d=0.45, font='note')
    p.draw(D.arrow([(0, 0), (-150, -50), (-310, 0)], 34), -700, 210, cue='للمستشفيات', dt=-0.15, d=0.35, wash_d=0.3)
    for i, (x, y) in enumerate(((-1360, -60), (-1700, 140), (-1330, 250))):
        p.draw(D.hospital(), x, y - 60, cue='للمستشفيات', dt=0.12 * i - 0.1, d=0.45, s=0.40, wash_d=0.4, quiet=True)
    p.shot('والمبيعات', -2720, 30, 1.12, 0.5, d=1.0)
    p.draw(D.chart(), -2990, -170, cue='والمبيعات', dt=-0.1, d=1.1, s=1.22, wash_d=0.6)
    p.text('المبيعات', -2560, -230, 78, cue='والمبيعات', dt=0.1, d=0.45, font='note')
    p.text('ضعيفة', -2330, 60, 92, cue='ضعيفة', d=0.35, c=CORAL)
    p.shot('والفلوس ما', -4080, 30, 1.12, -0.5, d=0.95)
    p.draw(D.calendar(430, 400), -4380, -220, cue='والفلوس ما', dt=-0.15, d=0.65, wash_d=0.5)
    for i in range(3):
        p.draw(D.coin(52), -3780, 150 - 112 * i, cue='والفلوس ما', dt=0.02 + 0.08 * i, d=0.25, wash_d=0.25, z=4 + i, until=('تكفي', 'آخر الشهر', 'الشهر أصلًا')[2 - i], until_dt=0.12)
    p.draw(D.ring(150, 110), -4420, 72, cue='آخر الشهر', dt=0.2, d=0.4, z=6)
    p.text('آخر الشهر', -4170, 290, 76, cue='آخر الشهر', d=0.45, font='note')
    p.text('0', -3780, 60, 190, cue='الشهر أصلًا', dt=0.35, d=0.25, c=CORAL)

    # the car park
    g = 400
    p.shot('وفي يوم وهو', -5700, 60, 1.0, 0.4, d=1.0)
    p.draw(D.hospital(), -5560, g - 470, cue='يوم وهو', dt=-0.2, d=0.8, s=0.84, wash_d=0.6, z=1)
    p.text('مستشفى', -5241, g - 420, 42, cue='المستشفى، شاف', dt=-0.3, d=0.3, halo=False)
    p.draw(D.parking(2300), -7200, g + 4, cue='يوم وهو', dt=0.0, d=0.6, wash_d=0.7, z=1)
    p.draw(D.sign(), -5790, g + 6, cue='في موقف', dt=-0.1, d=0.35, wash_d=0.3)
    p.text('موقف', -5790, g - 300, 56, cue='في موقف', dt=0.1, d=0.25, halo=False)
    p.person(-5990, g + 60, 350, cue='يوم وهو', dt=0.3, c=CHRIS, flip=True, poses=[(None, 'stand'), ('شاف الفيراري', 'look'), ('وقال في', 'think')], z=6)
    p.shot('شاف الفيراري', -6480, 90, 1.08, -0.5, d=1.05, drift=1.6)
    p.draw(D.car(), -7240, g - 290, cue='شاف الفيراري', dt=-0.15, d=0.65, s=1.24, wash_cue='الفيراري', wash_dt=0.1, wash_d=0.8, z=3, frm=(0.9, 0.7))
    p.draw(D.drops(n=12, r=640, seed=9), -6700, g - 120, cue='الحمراء', dt=0.05, d=0, wash_d=0.4, sound='none', z=4)
    p.person(-6560, g + 66, 360, cue='ونزل منها', dt=-0.05, c=BOB, tie=True, z=5, poses=[(None, 'stand'), ('ونزل منها', 'stand', 180, 0.3), ('لابس بدلة', 'hands', 180), ('وقال في', 'stand', 180)])
    p.draw(D.ring(200, 220), -6480, g - 236, cue='لابس بدلة', dt=0.1, d=0.4, z=7, until='وقال في')
    p.text('بدلة', -6240, g - 330, 74, cue='لابس بدلة', dt=0.15, d=0.3, font='note', until='وقال في')
    p.shot('وقال في', -6110, -56, 1.0, 0.5, d=0.85)
    p.draw(D.cloud(820, 300, tail='left'), -6290, -400, cue='وقال في', dt=0.15, d=0.55, wash_d=0.35, z=7)
    p.text('هالرجّال يعرف شي…\nأنا ما أعرفه', -5880, -250, 72, cue='هالرجّال', d=1.7, halo=False, z=8)

    c = cells(p, 30, y0=1700)
    man = dict(c=BOB, tie=True)

    # stop here: put yourself in his place
    a = c[2]
    a.shot('طيب، وقّف', 0, 10, 1.04, -0.4, d=1.05)
    a.ground(-930, 930, 392, 'طيب، وقّف')
    a.draw(D.car(), -950, 170, 'طيب، وقّف', d=0.55, s=0.72, wash_d=0.5)
    a.person(-170, 412, 390, 'طيب، وقّف', dt=0.25, poses=[(None, 'stand'), ('وش بتقول', 'look')], **man)
    a.draw(D.pause(78), 330, -250, 'وقّف معي', d=0.35, wash_d=0.3, pop=True, until='نفسك مكانه')
    a.person(330, 412, 390, 'طيب، وقّف', dt=0.4, tone=PALE, poses=[(None, 'stand')], until='نفسك مكانه', until_dt=0.55)
    a.text('مكان كريس', 330, -50, 60, 'وحط نفسك', d=0.4, font='note', until='وش بتقول')
    a.person(820, 412, 390, 'وقّف معي', c=YOU, flip=True, poses=[(None, 'stand'), ('نفسك مكانه', 'stand', -490, 0.0), ('وش بتقول', 'think', -490)])
    a.text('وش بتقول له؟', 250, -220, 132, 'وش بتقول', d=0.5, mark='بتقول له؟')

    # one: a nice car
    a = c[3]
    a.shot('أغلبنا بيقول', 0, 10, 1.06, 0.4, d=0.95)
    a.ground(-930, 800, 392, 'أغلبنا بيقول')
    a.draw(D.car(), -940, 190, 'أغلبنا بيقول', d=0.5, s=0.66, wash_d=0.4)
    a.person(-150, 412, 380, 'أغلبنا بيقول', dt=0.1, poses=[(None, 'stand'), ('ابتسامة', 'wave'), ('وخلاص', 'stand', -260, 0.1)], **man)
    a.person(360, 412, 390, 'أغلبنا بيقول', dt=0.15, c=YOU, flip=True, poses=[(None, 'point'), ('ابتسامة', 'wave'), ('وخلاص', 'shrug')])
    a.line('سيارتك حلوة', 360, 20, 'سيارتك حلوة', 84, 'left')
    a.draw(D.smiley(58), -270, -30, 'ابتسامة', d=0.3, wash_d=0.25, pop=True, until='وخلاص', until_dt=0.15)
    a.text('وخلاص', 640, 60, 96, 'وخلاص', d=0.3, c=CORAL)

    # two: how much do you make
    a = c[4]
    a.shot('أو بيسأله', 0, 10, 1.04, -0.5, d=0.95)
    a.ground(-930, 800, 392, 'أو بيسأله')
    a.draw(D.car(), -940, 190, 'أو بيسأله', d=0.5, s=0.66, wash_d=0.4)
    a.person(-150, 412, 380, 'أو بيسأله', dt=0.1, poses=[(None, 'stand'), ('يحرج', 'sad'), ('بيقفل السيارة', 'point')], flip=True, **man)
    a.person(360, 412, 390, 'أو بيسأله', dt=0.15, c=YOU, flip=True, poses=[(None, 'ask'), ('يحرج', 'stand'), ('ويقفل الكلام', 'sad')])
    a.line('كم تربح؟', 360, 20, 'كم تربح', 90, 'left')
    for i in range(3):
        a.draw(D.coin(38), 580 + 78 * i, -120 - 30 * (i % 2), 'من الفلوس', dt=0.09 * i, d=0.22, wash_d=0.2, pop=True)
    a.text('سؤال يحرج', -330, -300, 92, 'يحرج', dt=-0.2, d=0.4, c=CORAL)
    a.draw(D.drops(CORAL, 7, 120, 5), -150, 20, 'يحرج', d=0, wash_d=0.3)
    a.draw(D.lock(), -690, 230, 'بيقفل السيارة', dt=0.1, d=0.3, s=0.8, wash_d=0.25, z=6, pop=True)
    a.draw(D.lock(), -112, -168, 'ويقفل الكلام', dt=0.1, d=0.3, s=0.8, wash_d=0.25, z=8, pop=True)

    # three: any jobs
    a = c[5]
    a.shot('أو: عندكم', 0, 10, 1.04, 0.4, d=0.95)
    a.ground(-1300, 900, 392, 'أو: عندكم')
    a.draw(D.car(), -940, 190, 'أو: عندكم', d=0.5, s=0.66, wash_d=0.4, moves=[dict(cue='والسيارة تمشي', dt=0.0, x=-1500, y=0, d=2.4)])
    a.person(-150, 412, 380, 'أو: عندكم', dt=0.1, poses=[(None, 'stand'), ('أرسل سيرتك', 'talk'), ('ويمشي', 'walk', -330, 0.0)], until='والسيارة تمشي', until_dt=-0.1, **man)
    a.person(330, 412, 390, 'أو: عندكم', dt=0.15, c=YOU, flip=True, poses=[(None, 'ask'), ('أرسل سيرتك', 'hold'), ('والسيارة تمشي', 'sad')])
    a.line('عندكم وظيفة؟', 330, 20, 'عندكم وظيفة', 74, 'right', until='والسيارة تمشي')
    a.line('أرسل سيرتك…', -150, 20, 'أرسل سيرتك', 78, 'left', until='والسيارة تمشي')
    a.draw(D.sheet(150, 190, 6), 140, 160, 'أرسل سيرتك', dt=0.2, d=0.35, wash_d=0.25, z=6)
    a.draw(D.star(58), -70, -110, 'والفرصة تمشي', dt=-0.1, d=0.25, wash_d=0.2, pop=True, moves=[dict(cue='والفرصة تمشي', dt=0.3, x=-1400, y=60, d=1.7)])
    a.text('الفرصة', -70, -230, 92, 'والفرصة تمشي', dt=-0.1, d=0.3, moves=[dict(cue='والفرصة تمشي', dt=0.35, x=-1400, y=60, d=1.7)])

    # Chris did none of them: two questions
    a = c[6]
    a.shot('كريس ما سوّى', 0, 0, 1.0, -0.4, d=1.0)
    for i, (x, t) in enumerate(((560, 'سيارتك حلوة'), (0, 'كم تربح؟'), (-560, 'عندكم وظيفة؟'))):
        a.bubble(x, -250, 430, 130, 'كريس ما سوّى', 'left', dt=0.12 * i, until='سأله سؤالين')
        a.text(t, x, -256, 56, 'كريس ما سوّى', dt=0.1 + 0.12 * i, d=0.3, font='note', halo=False, until='سأله سؤالين')
        a.cross(x, -250, 400, 150, 'ولا وحدة', dt=0.16 * i, until='سأله سؤالين')
    a.ground(-460, 460, 446, 'كريس ما سوّى')
    a.person(0, 466, 420, 'كريس ما سوّى', c=CHRIS, poses=[(None, 'stand'), ('ولا وحدة', 'shrug'), ('سأله سؤالين', 'ask'), ('وكيف تسويها', 'talk')])
    for i, (x, t, cue) in enumerate(((520, 'وش تشتغل؟', 'وش تشتغل'), (-520, 'كيف تسويها؟', 'وكيف تسويها'))):
        a.draw(D.questioncard(620, 230), x - 310, -150, 'سأله سؤالين', dt=0.18 * i, d=0.4, wash_d=0.3, z=3)
        a.text(t, x, -42, 104, cue, d=0.55, halo=False, z=5)
        a.text(str(i + 1), x, -220, 92, 'سأله سؤالين', dt=0.18 * i + 0.2, d=0.15, c=CORAL)

    # his name
    a = c[7]
    a.shot('الرجّال كان', 60, 0, 1.12, 0.5, d=0.95)
    a.blob(-250, 60, 620, 700, NAVY, 0.22, 'الرجّال كان')
    a.person(-250, 430, 480, 'الرجّال كان', poses=[(None, 'stand'), ('بوب', 'wave'), ('وسيط', 'hold')], **man)
    a.ground(-620, 160, 412, 'الرجّال كان')
    a.names('بوب بريدجز', 'Bob Bridges', 330, -130, 'بوب', 'بريدجز،', size=116)
    a.draw(D.star(34), -250, -120, 'بريدجز،', d=0.2, wash_d=0.2, pop=True)

    # a broker: he buys and sells shares for people
    a = c[8]
    a.shot('وكان وسيط', 0, 10, 1.04, -0.4, d=0.95)
    a.draw(D.market(560, 330), -280, -330, 'وكان وسيط', d=0.8, wash_d=0.5)
    a.text('وسيط أسهم', 0, 76, 92, 'سوق الأسهم', dt=-0.1, d=0.45)
    a.person(0, 470, 300, 'وكان وسيط', dt=0.3, poses=[(None, 'stand'), ('يعني يبيع', 'hands')], **man)
    a.crowd((-640, -500), 470, 270, 'يعني يبيع', tone=PALE, poses=[(None, 'ask')])
    a.crowd((500, 640), 470, 270, 'يعني يبيع', dt=0.1, tone=PALE, poses=[(None, 'ask')], flip=True)
    a.draw(D.arrow([(0, 0), (130, -40), (270, 0)], 30), 130, 330, 'يبيع', d=0.3, wash_d=0.25)
    a.text('يبيع', 270, 240, 66, 'يبيع', d=0.25, font='note')
    a.draw(D.arrow([(0, 0), (130, -40), (270, 0)], 30, TEAL), -400, 330, 'ويشتري', d=0.3, wash_d=0.25)
    a.text('يشتري', -270, 240, 66, 'ويشتري', d=0.25, font='note')

    # he explains everything
    a = c[9]
    a.shot('وما رد', 0, 0, 1.0, 0.4, d=1.0)
    a.ground(-900, 900, 412, 'وما رد')
    a.person(-560, 432, 430, 'وما رد', poses=[(None, 'stand'), ('شرح له', 'point'), ('كيف يربح', 'talk'), ('وإيش يحتاج', 'point')], **man)
    a.person(650, 432, 400, 'وما رد', dt=0.1, c=CHRIS, flip=True, poses=[(None, 'stand'), ('شرح له', 'look'), ('كيف يربح', 'think'), ('وإيش يحتاج', 'look')])
    a.bubble(-330, -110, 250, 130, 'وما رد', 'left', until='شرح له')
    a.draw(D.lines_of_talk(140, 2), -400, -134, 'بكلمتين', dt=-0.1, d=0.2, z=5, sound='none', until='شرح له')
    a.cross(-330, -115, 290, 180, 'ومشى،', until='شرح له')
    a.draw(D.easel(440), 60, 446, 'شرح له', dt=-0.1, d=0.3, z=1)
    a.draw(D.blackboard(720, 430), -300, -330, 'شرح له', dt=-0.15, d=0.5, wash_d=0.4, z=3)
    for i, (t, cue) in enumerate((('شغله', 'شغله، وكيف'), ('كيف يربح', 'كيف يربح'), ('وش يحتاج', 'وإيش يحتاج'))):
        a.text(f'{i + 1}', 330, -240 + 122 * i, 74, cue, d=0.15, c=(255, 214, 110), halo=False)
        a.text(t, 20, -240 + 122 * i, 72, cue, dt=0.1, d=0.55, c=WHITE, halo=False)

    # interviews with branch managers
    a = c[10]
    a.shot('وبعدها رتّب', 60, 20, 1.02, -0.4, d=1.0)
    a.ground(-930, 930, 400, 'وبعدها رتّب')
    a.draw(D.calendar(330, 300), 480, -250, 'رتّب له', d=0.5, wash_d=0.4)
    a.text('مقابلات', 620, 112, 74, 'مقابلات مع', d=0.35, font='note')
    for i, (x, col, roof, tall) in enumerate(((180, GREY, 'flat', 400), (-190, SAND, 'step', 470), (-580, BLUE, 'point', 430))):
        a.draw(D.tower(220, tall, col, 5, 3, roof), x - 110, 402, 'مدراء فروع', dt=0.16 * i - 0.2, d=0.45, wash_d=0.35, z=2)
        a.person(x - 150, 424, 240, 'مدراء فروع', dt=0.16 * i + 0.1, tie=True, c=(OLIVE, TEAL, DUSK)[i], poses=[(None, 'stand'), ('برامج تدريب', 'wave')], z=4)
        a.draw(D.tick(54), 515 + 92 * i, -90 + 40 * (i % 2), 'مقابلات مع', dt=0.15 * i, d=0.2, z=6)
    a.person(868, 424, 330, 'وبعدها رتّب', dt=0.2, c=CHRIS, flip=True, poses=[(None, 'stand'), ('مدراء فروع', 'look')], z=5)
    a.text('برامج تدريب', 505, 214, 64, 'برامج تدريب', d=0.45, font='note')

    # no degree, no experience
    a = c[11]
    a.shot('طيب يا كريس', 0, 30, 1.16, 0.5, d=0.95)
    a.ground(-420, 420, 420, 'طيب يا كريس')
    a.person(0, 440, 450, 'طيب يا كريس', c=CHRIS, poses=[(None, 'look'), ('شهادة ولا', 'shrug'), ('وش بتقول لهم', 'think')])
    a.draw(D.diploma(), 330, -140, 'ما عندك شهادة', d=0.4, wash_d=0.3)
    a.cross(495, -20, 330, 240, 'شهادة ولا', dt=0.1)
    a.draw(D.market(330, 210), -660, -130, 'ولا خبرة', d=0.45, wash_d=0.3)
    a.cross(-495, -20, 330, 240, 'الأسهم، وش')
    a.text('شهادة', 495, 170, 64, 'شهادة ولا', d=0.3, font='note')
    a.text('خبرة', -495, 170, 64, 'خبرة', d=0.3, font='note')
    a.text('وش بتقول لهم؟', -110, -238, 110, 'وش بتقول لهم', d=0.6, mark='بتقول لهم؟')

    # one interview after another
    a = c[12]
    a.shot('كان يدخل', 60, 10, 0.98, -0.4, d=1.0)
    a.ground(-930, 1000, 400, 'كان يدخل')
    for i, (x, col) in enumerate(((560, OLIVE), (180, OCHRE), (-200, ROSE), (-640, NAVY))):
        a.door(x, -30 if i < 3 else -80, 210 if i < 3 else 240, 430 if i < 3 else 480, col, [dict(cue='مقابلات وحدة' if i < 3 else 'شركة اسمها', dt=0.05 + 0.42 * i if i < 3 else 0.1, to=1, d=0.45)] + ([dict(cue='مقابلات وحدة', dt=0.75 + 0.42 * i, to=0, d=0.3)] if i < 3 else []), cue='كان يدخل', dt=0.08 * i, d=0.45)
    a.person(860, 424, 340, 'كان يدخل', c=CHRIS, flip=True, z=6, poses=[(None, 'stand'), ('مقابلات وحدة', 'walk', -150, 0.0), ('ورا الثانية', 'walk', -560, 0.0), ('ووحدة منهم', 'stand', -960, 0.0), ('شركة اسمها', 'look', -1200, 0.0)])
    a.names('دين ويتر', 'Dean Witter', -640, -290, 'دين ويتر', size=92)

    # before the interview: ten days in jail (sources.md; the film shows one night)
    a = c[13]
    a.shot('وقبل هالمقابلة', 0, 0, 1.06, 0.5, d=1.0)
    a.draw(D.calendar(300, 270), 470, -260, 'وقبل هالمقابلة', d=0.5, wash_d=0.4)
    a.text('قبل المقابلة', 620, 80, 62, 'وقبل هالمقابلة', dt=0.3, d=0.4, font='note', until='ما دفعها', until_dt=0.1)
    a.draw(crossed_days(300, 270, 10), 470, -260, 'ما دفعها', dt=0.1, d=0.75, z=3)
    a.text('10 أيام', 620, 74, 94, 'ما دفعها', dt=0.35, d=0.35, c=CORAL)
    a.person(-180, 420, 420, 'وقبل هالمقابلة', dt=0.2, c=CHRIS, poses=[(None, 'stand'), ('انمسك!', 'sad'), ('ما دفعها', 'shrug'), ('ونام في', 'sad')], z=2)
    a.draw(D.bars(480, 500), -420, -70, 'انمسك!', dt=-0.05, d=0.18, wash_d=0.25, z=6, sound='thud')
    a.text('انمسك!', -180, -190, 124, 'انمسك!', dt=0.1, d=0.25, c=CORAL)
    for i, (x, y, r) in enumerate(((210, 158, -8), (350, 192, 6), (480, 166, 12), (610, 200, -5))):
        a.draw(D.ticket(), x, y, 'مخالفات مواقف', dt=0.14 * i, d=0.25, wash_d=0.2, z=4 + i, sound='paper', moves=[dict(cue='مخالفات مواقف', dt=0, r=r, d=0.01)])
    a.text('مخالفات مواقف', 460, 434, 60, 'مخالفات مواقف', dt=0.1, d=0.5, font='note')
    a.draw(D.moon(56), -720, -250, 'ونام في', d=0.35, wash_d=0.3)
    a.draw(D.snooze(), 96, 40, 'ونام في', dt=0.25, d=0.35, z=7)

    # the interview, in the same clothes
    a = c[14]
    a.shot('والصبح راح', 0, 10, 1.0, -0.4, d=1.0)
    a.draw(D.sun(56), 700, -190, 'والصبح راح', d=0.35, wash_d=0.3)
    a.ground(-930, 930, 440, 'والصبح راح')
    a.draw(D.meeting(800), -910, 220, 'راح المقابلة', d=0.6, wash_d=0.4, z=4)
    for i, x in enumerate((-720, -510, -300)):
        a.person(x, 372, 330, 'راح المقابلة', dt=0.15 + 0.08 * i, bust=True, tie=True, c=(TEAL, NAVY, OLIVE)[i], z=2, poses=[(None, 'look'), ('الملابس اللي', 'think')])
    a.person(700, 460, 430, 'والصبح راح', dt=0.1, c=CHRIS, flip=True, z=5, poses=[(None, 'stand'), ('راح المقابلة', 'walk', -400, 0.0), ('بنفس الملابس', 'hands', -400), ('تخيل نفسك', 'look', -400)], until='داخل مقابلة', until_dt=0.1)
    a.draw(D.stains(), 272, 180, 'بنفس الملابس', d=0, wash_d=0.35, z=6, until='داخل مقابلة', until_dt=0.1)
    a.ring(300, 226, 240, 240, 'بنفس الملابس', dt=0.1, until='تخيل نفسك', until_dt=0.4)
    a.text('نفس الملابس', 300, -70, 86, 'بنفس الملابس', dt=0.05, d=0.5, until='تخيل نفسك', until_dt=0.4)
    a.person(300, 460, 430, 'داخل مقابلة', c=YOU, flip=True, z=5, poses=[(None, 'look'), ('بهالشكل', 'hands')])
    a.draw(D.stains(), 272, 180, 'داخل مقابلة', d=0, wash_d=0.3, z=6)
    a.text('تخيل نفسك مكانه', 180, -120, 104, 'تخيل نفسك', dt=0.45, d=0.6, mark='نفسك')
    a.draw(D.drops(BLUE, 6, 80, 4), 300, 40, 'بهالشكل', d=0, wash_d=0.3)

    # accepted
    a = c[15]
    a.shot('والرجّال انقبل', 0, 0, 1.12, 0.5, d=0.9)
    a.blob(0, 60, 1300, 760, GREEN, 0.26, 'والرجّال انقبل')
    a.person(-330, 420, 440, 'والرجّال انقبل', c=CHRIS, poses=[(None, 'stand'), ('انقبل!', 'cheer')])
    a.ground(-640, 640, 412, 'والرجّال انقبل')
    a.draw(D.rubber(620, 210, GREEN), -20, -200, 'انقبل!', d=0.15, z=5, pop=True, sound='thud')
    a.text('انقبل', 290, -105, 170, 'انقبل!', dt=0.05, d=0.2, c=GREEN, z=6)
    a.text('برنامج التدريب', 290, 130, 78, 'انقبل في', dt=0.3, d=0.55, font='note')
    a.draw(D.tick(110, GREEN, 18), 235, 220, 'برنامج التدريب. وفي', dt=0.4, d=0.3)

    # no home, for about a year
    a = c[16]
    a.shot('وفي نفس', 330, 20, 1.16, -0.4, d=1.0)
    a.ground(-900, 880, 420, 'وفي نفس')
    a.person(300, 440, 400, 'وفي نفس', c=CHRIS, poses=[(None, 'stand'), ('ما عندهم بيت', 'sad')])
    a.person(430, 440, 220, 'وولده الصغير', c=TEAL, poses=[(None, 'stand'), ('ما عندهم بيت', 'look')])
    a.draw(D.house(), 560, -250, 'ما عندهم بيت', d=0.4, s=0.82, wash_d=0.3)
    a.cross(700, -110, 330, 270, 'بيت قرابة', dt=0.15)
    a.text('قرابة سنة', 130, -170, 92, 'قرابة السنة', d=0.45, c=CORAL)
    a.shot('مرة ينامون', -390, 40, 1.02, 0.5, d=0.95)
    a.draw(D.bunk(), -330, 420, 'مرة ينامون', dt=0.0, d=0.55, wash_d=0.4)
    a.text('ملجأ', -120, 60, 72, 'الملجأ،', d=0.3, font='note')
    a.draw(D.train(), -1130, 200, 'ومرة في', dt=0.0, d=0.55, s=0.72, wash_d=0.4)
    a.door(-560, 60, 170, 340, BLUE, None, cue='حمّام محطة', d=0.4, glow=False)
    a.text('حمّام المحطة', -780, -60, 72, 'حمّام محطة', d=0.5, font='note')
    a.draw(D.moon(44), -560, -240, 'مرة ينامون', dt=0.3, d=0.3, wash_d=0.3)

    # he passes, first time
    a = c[17]
    a.shot('وكمّل الرجّال', 0, 0, 1.08, -0.5, d=0.95)
    a.ground(-800, 800, 420, 'وكمّل الرجّال')
    a.person(-420, 440, 430, 'وكمّل الرجّال', c=CHRIS, poses=[(None, 'walk'), ('وكمّل الرجّال', 'stand', 80, 0.1), ('ونجح في', 'cheer', 80)])
    a.draw(D.sheet(380, 480, 7), 180, -190, 'ونجح في', dt=-0.25, d=0.45, wash_d=0.35)
    a.label('اختبار الرخصة', 370, -262, 'اختبار الرخصة', 60)
    for i in range(4):
        a.draw(D.tick(50), 470, -90 + 82 * i, 'اختبار الرخصة', dt=0.1 + 0.14 * i, d=0.2, z=6)
    a.text('من أول مرة', -300, -130, 116, 'من أول', d=0.45, mark='أول مرة')

    # his own company, and the film
    a = c[18]
    a.shot('وفي ألف وتسعمية وسبعة', 330, 0, 1.12, 0.5, d=0.95)
    a.draw(D.tower(300, 520, TEAL, 5, 3, 'step'), 330, 420, 'وفي ألف وتسعمية وسبعة', dt=0.1, d=0.7, wash_d=0.5)
    a.ground(-900, 800, 420, 'وفي ألف وتسعمية وسبعة')
    a.text('1987', 90, -170, 150, 'وسبعة وثمانين', dt=-0.3, d=0.5, c=CORAL, until='فيلم مشهور', until_dt=-0.3)
    a.person(150, 440, 390, 'أسس شركته', c=CHRIS, tie=True, poses=[(None, 'cheer'), ('وقصته', 'stand')])
    a.draw(D.box(300, 96, CREAM), 330, -20, 'أسس شركته', dt=0.1, d=0.3, wash_d=0.25, z=5)
    a.text('شركته', 480, 26, 66, 'أسس شركته', dt=0.25, d=0.3, halo=False, z=6)
    a.shot('وقصته بعدين', -570, 10, 1.10, -0.4, d=0.95)
    a.draw(D.clapper(440, 340), -760, -110, 'فيلم مشهور', dt=-0.3, d=0.5, wash_d=0.4)
    a.text('2006', -540, 130, 130, 'ألفين وستة', d=0.4, c=WHITE, halo=False)
    a.text('The Pursuit of Happyness', -540, 320, 58, 'ألفين وستة', dt=0.3, d=0.7, font='latin', en=True)
    a.ticks(-540, 0, 'تخيل. طيب', r=330, n=7, a0=-160, a1=-20, l=44)

    # the second question is the one that worked: the stage
    a = c[19]
    a.shot('طيب، السؤال الثاني', 0, 10, 1.06, 0.4, d=1.0)
    for i, (x, t) in enumerate(((430, 'وش تشتغل؟'), (-310, 'كيف تسويها؟'))):
        a.draw(D.questioncard(560, 210), x - 280, -120, 'طيب، السؤال', dt=0.15 * i, d=0.4, wash_d=0.3)
        a.text(t, x, -20, 92, 'طيب، السؤال', dt=0.2 + 0.15 * i, d=0.4, halo=False)
        a.text(str(i + 1), x, -190, 92, 'طيب، السؤال', dt=0.25 + 0.15 * i, d=0.15, c=CORAL)
    a.ring(-310, -50, 720, 400, 'الثاني بالذات', dt=0.1)
    a.text('هو اللي نفع', -310, 250, 96, 'هو اللي', d=0.45, mark='نفع')
    a = c[20]
    a.shot('أعطت بوب', 0, -30, 0.98, -0.4, d=1.0)
    a.draw(D.stage(1240, 700), -620, 340, 'أعطت بوب', dt=-0.45, d=0.9, wash_d=0.6, z=1)
    a.person(0, 362, 370, 'أعطت بوب', dt=0.1, poses=[(None, 'look'), ('المسرح،', 'cheer'), ('خلته يتكلم', 'talk')], z=4, **man)
    a.text('المسرح', 0, -168, 92, 'المسرح،', d=0.35)
    for i, (x, y) in enumerate(((-270, -10), (270, -30))):
        a.bubble(x, y, 260, 130, 'عن نفسه وعن' if i == 0 else 'وعن طريقه', 'right' if i == 0 else 'left')
        a.text(('نفسه', 'طريقه')[i], x, y - 6, 66, 'عن نفسه وعن' if i == 0 else 'وعن طريقه', dt=0.1, d=0.25, halo=False)

    # you, the last time someone asked
    a = c[21]
    a.shot('تتذكرون آخر', 0, 10, 1.10, 0.5, d=0.95)
    a.blob(0, 100, 1300, 760, YELLOW, 0.20, 'تتذكرون آخر')
    a.ground(-760, 760, 412, 'تتذكرون آخر')
    a.person(-60, 432, 430, 'تتذكرون آخر', c=YOU, poses=[(None, 'think'), ('تحبه', 'hands'), ('الكلام يطلع', 'talk')])
    a.person(430, 432, 400, 'أحد سألك', c=TEAL, flip=True, poses=[(None, 'ask'), ('الكلام يطلع', 'look')])
    a.q(300, -90, 'أحد سألك', 1.15, tail='right', until='الكلام يطلع')
    a.draw(D.heart(54), -330, -50, 'تحبه', d=0.35, wash_d=0.3, pop=True)
    a.text('شي تحبه وتعرفه', -360, -230, 78, 'تحبه', d=0.7, font='note', until='كيف صار')
    for i, (x, y, s) in enumerate(((-280, -170, 1.0), (-520, -60, 0.95), (-120, -290, 0.9), (-470, -280, 1.0), (-660, 90, 0.85), (80, -190, 0.8))):
        a.bubble(x, y, 210 * s, 110 * s, 'الكلام يطلع', 'right' if x < -60 else 'left', dt=0.13 * i, d=0.22, pop=True, z=5)
        a.draw(D.lines_of_talk(120 * s, 2), x - 60 * s, y - 20 * s, 'الكلام يطلع', dt=0.13 * i + 0.1, d=0.2, z=6, sound='none')
    a.spinning(640, -120, 96, 'وما حسيت', 'هالإحساس', 4)

    # it was measured
    a = c[22]
    a.shot('هالإحساس', 40, 0, 1.10, -0.4, d=0.95)
    a.draw(D.heart(120), 480, -90, 'هالإحساس', d=0.45, wash_d=0.35)
    a.draw(D.ruler(420, 64), 270, 120, 'قاسوه.', dt=-0.1, d=0.4, wash_d=0.3)
    a.text('قاسوه؟', 480, 270, 78, 'قاسوه.', d=0.3, font='note')
    a.study(-290, -20, '2012', 'جامعة هارفارد', 'Harvard University', 'في ألفين واثنعش', 'جامعة هارفارد', w=760, h=380)

    # about yourself, or about someone else
    a = c[23]
    a.shot('شخص يختار', 0, 10, 1.02, 0.4, d=0.95)
    a.ground(-300, 300, 440, 'شخص يختار')
    a.person(0, 460, 380, 'شخص يختار', c=TEAL, poses=[(None, 'think'), ('يجاوب عن نفسه', 'point'), ('أو يجاوب', 'point', 0, 0.0), ('ومع كل', 'hands'), ('وكثير مرات', 'look')])
    a.draw(D.crossroad(620, 360), 0, -290, 'شخص يختار', dt=0.2, d=0.5, wash_d=0.4, z=0)
    a.card(520, -140, 430, 200, 'يجاوب عن نفسه', d=0.35)
    a.text('عن نفسه', 520, -146, 88, 'يجاوب عن نفسه', d=0.35, halo=False)
    a.card(-520, -140, 430, 200, 'أو يجاوب', d=0.35)
    a.text('عن غيره', -520, -146, 88, 'أو يجاوب', dt=0.1, d=0.35, halo=False)
    for i in range(3):
        a.draw(D.coin(40), 520, 260 - 52 * i, 'ومع كل', dt=0.10 * i, d=0.2, wash_d=0.2, z=4 + i)
        a.draw(D.coin(40), -520, 260 - 52 * i, 'ومع كل', dt=0.15 + 0.10 * i, d=0.2, wash_d=0.2, z=4 + i)
    for i in range(2):
        a.draw(D.coin(40), -640, 260 - 52 * i, 'يدفع أكثر', dt=0.12 * i, d=0.2, wash_d=0.2, z=4 + i, pop=True)
    a.text('يدفع أكثر', -560, 370, 76, 'يدفع أكثر', d=0.4, c=CORAL)

    # and they gave the money up
    a = c[24]
    a.shot('والنتيجة؟', 0, 0, 1.08, -0.4, d=0.95)
    a.text('والنتيجة؟', 0, -250, 110, 'والنتيجة؟', d=0.35, until='عن سبعطعش')
    a.ground(-760, 760, 412, 'والنتيجة؟')
    a.person(420, 432, 420, 'والنتيجة؟', dt=0.2, c=TEAL, flip=True, poses=[(None, 'stand'), ('الناس تنازلوا…', 'hands'), ('بس عشان', 'talk')])
    for i in range(8):
        off = i >= 6
        a.draw(D.coin(48), -330, 340 - 52 * i, 'الناس تنازلوا…', dt=0.06 * i, d=0.16, wash_d=0.16, z=4 + i, quiet=i % 2 == 1, **(dict(moves=[dict(cue='عن سبعطعش', dt=0.1 * (i - 6), x=-330, y=60, a=0.55, d=0.7)]) if off else {}))
    a.text('17 – 25%', -20, -230, 170, 'عن سبعطعش', d=0.9, c=CORAL, en=True)
    a.text('من فلوسهم', -20, -90, 74, 'من الفلوس اللي كانوا', d=0.4, font='note')
    a.bubble(620, -20, 320, 150, 'بس عشان', 'left')
    a.text('أنا… أنا…', 620, -26, 66, 'يتكلمون عن', d=0.45, halo=False)

    # out of every hundred riyals
    a = c[25]
    a.shot('يعني من كل مية', 0, 0, 1.04, 0.4, d=0.95)
    for i in range(10):
        away = i in (4, 9)
        a.draw(D.note(170, 92), 230 - 190 * (i % 5), -200 + 116 * (i // 5), 'يعني من كل مية', dt=0.05 * i, d=0.2, wash_d=0.18, quiet=i % 2 == 1, **(dict(moves=[dict(cue='يترك قرابة', dt=0.1 * (i == 9), x=-190, y=-10 if i == 4 else 20, r=-9 if i == 4 else 7, a=0.75, d=0.7)]) if away else {}))
    a.text('100 ريال', 60, -300, 96, 'مية ريال', d=0.4)
    a.text('20', -720, 170, 170, 'قرابة عشرين', d=0.35, c=CORAL)
    a.text('ريال يتركها', -700, 290, 62, 'قرابة عشرين', dt=0.3, d=0.4, font='note')
    a.person(300, 480, 380, 'يعني من كل مية', dt=0.3, c=TEAL, poses=[(None, 'stand'), ('يترك قرابة', 'hands'), ('يتكلم عن نفسه. إنت', 'talk')])
    a.says('عن نفسي', 560, 150, 330, 140, 'يتكلم عن نفسه. إنت', 66, 'left')
    a.person(-280, 480, 380, 'إنت متخيل', c=YOU, poses=[(None, 'hands')])
    a.text('؟!', -160, 120, 130, 'إنت متخيل', dt=0.1, d=0.2, c=CORAL)

    # the brain: like food, like money
    b = c[26]
    b.shot('لدرجة إنهم', 0, 0, 1.10, -0.4, d=1.1)
    b.blob(0, 0, 1300, 780, ROSE, 0.18, 'لدرجة إنهم')
    b.draw(D.brain(False), -330, -280, 'لدرجة إنهم', dt=-0.1, d=0.8, s=2.0, wash_d=0.6, z=2, until='يشغّل مناطق', until_dt=0.35)
    b.draw(D.camera(), 430, -120, 'صوّروا أدمغتهم', d=0.35, s=0.9, wash_d=0.3, until='ولقوا إن', pop=True)
    b.draw(D.ticks(110, 7, 130, 230, 40, YELLOW), 440, -50, 'صوّروا أدمغتهم', dt=0.3, d=0.2, until='ولقوا إن')
    b.bubble(560, -200, 280, 140, 'الكلام عن النفس', 'left', until='نفس اللي يشغلها')
    b.text('أنا…', 560, -206, 72, 'الكلام عن النفس', dt=0.1, d=0.25, halo=False, until='نفس اللي يشغلها')
    b.draw(D.brain(True), -330, -280, 'يشغّل مناطق', d=0.3, s=2.0, wash_d=0.35, z=3)
    b.text('مناطق المكافأة', 0, 330, 104, 'مناطق المكافأة', d=0.6, mark='المكافأة')
    b.draw(D.plate(), 500, -80, 'الأكل والفلوس', d=0.4, wash_d=0.3, s=1.05)
    b.draw(D.thin_arrow([(0, 0), (-60, -20), (-130, 0)]), 480, 60, 'الأكل والفلوس', dt=0.25, d=0.2)
    for i in range(3):
        b.draw(D.coin(50), -640, 100 - 60 * i, 'والفلوس، لهالدرجة', dt=0.09 * i, d=0.2, wash_d=0.2, z=4 + i)
    b.draw(D.thin_arrow([(0, 0), (60, -20), (130, 0)]), -560, 50, 'والفلوس، لهالدرجة', dt=0.25, d=0.2)
    b.ticks(0, -20, 'لهالدرجة وصل', r=430, n=9, a0=-165, a1=-15, l=50)

    # so the question is a gift
    b = c[27]
    b.shot('فلما تسأل', 0, 10, 1.08, 0.4, d=1.0)
    b.ground(-760, 760, 412, 'فلما تسأل')
    b.person(420, 432, 420, 'فلما تسأل', c=YOU, flip=True, poses=[(None, 'ask'), ('أنت تعطيه', 'hold'), ('قبل ما تطلب', 'stand')])
    b.person(-420, 432, 420, 'واحد: كيف', dt=-0.2, c=TEAL, poses=[(None, 'stand'), ('شي يحبه', 'cheer'), ('قبل ما تطلب', 'talk')])
    b.line('كيف سويتها؟', 420, -10, 'كيف سويتها', 92, 'left', c=ASK, until='أنت تعطيه', until_dt=0.2)
    b.draw(D.gift(210, 180), 110, 60, 'أنت تعطيه', d=0.35, wash_d=0.3, pop=True, z=6, moves=[dict(cue='شي يحبه', dt=0.0, x=-320, y=40, d=0.7)])
    b.draw(D.heart(40), -420, -90, 'شي يحبه', dt=0.4, d=0.25, wash_d=0.2, pop=True)
    b.text('هدية… قبل أي طلب', 0, -240, 104, 'قبل ما تطلب', d=0.7, mark='قبل أي طلب')

    # what two questions brought him
    b = c[28]
    b.shot('وكريس من', 0, 10, 0.98, -0.4, d=1.0)
    b.ground(-900, 900, 400, 'وكريس من')
    b.person(760, 420, 390, 'وكريس من', c=CHRIS, flip=True, poses=[(None, 'wave'), ('معلّم فتح', 'look'), ('شركة باسمه', 'cheer')])
    for i, y in enumerate((-60, -230)):
        b.q(560 - 60 * i, y, 'سؤالين بس، طلع', 0.95, dt=0.14 * i, tail='right')
    b.person(230, 420, 380, 'معلّم فتح', dt=-0.1, poses=[(None, 'point')], **man)
    b.text('معلّم', 230, -20, 72, 'معلّم فتح', dt=0.0, d=0.3, font='note')
    b.door(-20, 0, 190, 400, TEAL, [dict(cue='فتح له الأبواب', dt=0.05, to=1, d=0.6)], cue='معلّم فتح', d=0.4)
    b.draw(D.briefcase(), -430, 210, 'ووظيفة،', d=0.35, wash_d=0.3, s=0.92, pop=True)
    b.text('وظيفة', -305, 130, 72, 'ووظيفة،', dt=0.05, d=0.3, font='note')
    b.draw(D.tower(270, 500, TEAL, 5, 3, 'step'), -860, 400, 'شركة باسمه', dt=-0.35, d=0.45, wash_d=0.35)
    b.draw(D.box(300, 96, CREAM), -876, -60, 'شركة باسمه', dt=0.0, d=0.25, wash_d=0.2, z=5)
    b.text('جاردنر', -726, -14, 66, 'شركة باسمه', dt=0.1, d=0.3, halo=False, z=6)
    return p


def door2():
    p = Page('door2', 5)
    c = cells(p, 19)
    # Nouf's story is an example built on a study: it says so on every second of it
    p.note = dict(cue='مثال توضيحي', dt=1.4, until='طيب ليش نفع', text='مثال توضيحي', plain=True)
    nouf, head = dict(c=NOUF, cloak=NOUF_S), dict(c=HEAD, cloak=HEAD_S)
    girls = [dict(c=GIRL, cloak=(226, 231, 236)), dict(c=(196, 208, 190), cloak=(228, 234, 224))]
    g = 350

    a = c[0]
    a.shot(None, 300, 10, 1.15, 0.4)
    a.ground(-930, 930, g, None, dt=-0.2)
    a.door(430, -130, 250, 480, OCHRE, [dict(cue='الثاني من', dt=0.25, to=1, d=0.8)], number=2, dt=-0.4, d=0.7)
    a.shot('وهذي القصة', -20, 0, 1.0, -0.3, d=1.0)
    a.draw(D.school(), -560, g, 'مدرسة. وهذي', dt=-0.1, d=1.0, s=0.90, wash_d=0.7)
    a.text('مدرسة', -245, 84, 46, 'مدرسة. وهذي', dt=0.7, d=0.3, halo=False)
    a.label('مثال توضيحي', -330, -250, 'مثال توضيحي', 88)
    a.draw(D.sheet(150, 190, 6), 120, -345, 'مبني على', d=0.35, wash_d=0.25)
    a.draw(D.magnifier(40), 236, -200, 'على بحث', dt=0.1, d=0.3, wash_d=0.2, z=6)

    # Nouf, a maths teacher in Riyadh
    a = c[1]
    a.shot('نوف معلّمة', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'نوف معلّمة')
    a.draw(D.blackboard(620, 390), -820, -260, 'نوف معلّمة', dt=0.2, d=0.6, wash_d=0.4)
    a.text('3 × 7 = 21', -510, -140, 84, 'رياضيات', d=0.5, en=True, c=WHITE, halo=False)
    a.text('x² + 5x + 6', -510, 0, 76, 'رياضيات', dt=0.45, d=0.5, font='latin', en=True, c=(255, 222, 122), halo=False)
    a.person(30, g + 22, 440, 'نوف معلّمة', flip=True, poses=[(None, 'wave'), ('رياضيات', 'point'), ('وكان عندها مشكلة', 'sad'), ('إيش هذي', 'think')], **nouf)
    a.text('نوف', 420, -190, 170, 'نوف معلّمة', dt=0.15, d=0.4)
    a.text('معلّمة رياضيات', 420, -30, 74, 'معلّمة رياضيات', d=0.6, font='note')
    a.text('الرياض', 420, 70, 74, 'في الرياض', dt=0.1, d=0.3, font='note', mark='الرياض')
    a.draw(D.scribble(170, 66), -55, -170, 'عندها مشكلة', d=0.4, until='إيش هذي')
    a.q(-60, -170, 'إيش هذي', 1.1, tail='right')

    # grade nine: more girls missing every Sunday
    a = c[2]
    a.shot('طالبات صف', 0, 0, 1.0, -0.4, d=0.95)
    a.ground(-930, 220, g + 6, 'طالبات صف')
    gone = {1: 0, 4: 1, 6: 2, 8: 3}
    for n in range(10):
        j, i = divmod(n, 5)
        x, y, k = -860 + 208 * i + 24 * (1 - j), 160 + 190 * j, (0.86, 1.0)[j]
        fx = dict(until='غيابهن يزيد', until_dt=0.22 * gone[n]) if n in gone else {}
        a.person(x + 75 * k, y + 30 * k, 226 * k, 'طالبات صف', dt=0.05 * n, bust=True, poses=[(None, 'sit' if n % 3 else 'look')], z=2 + 3 * j, **girls[n % 2], **fx)
        if n in gone:
            a.person(x + 75 * k, y + 30 * k, 226 * k, 'غيابهن يزيد', dt=0.15 + 0.22 * gone[n], bust=True, tone='rgb(196,186,170)', poses=[(None, 'sit')], z=2 + 3 * j)
        a.draw(D.desk(), x, y, 'طالبات صف', dt=0.05 * n, d=0.3, s=k, wash_d=0.25, z=3 + 3 * j, quiet=n % 3 > 0)
    a.text('صف ثالث متوسط', -350, -260, 92, 'ثالث متوسط', dt=-0.1, d=0.6)
    a.draw(D.calendar(400, 360), 330, -260, 'كل يوم أحد', dt=-0.3, d=0.5, wash_d=0.35)
    a.draw(D.ring(92, 330), 666, -210, 'يوم أحد', dt=0.1, d=0.45, z=6)
    a.text('الأحد', 530, 190, 104, 'يوم أحد', dt=0.1, d=0.3, c=CORAL)

    # an idea, no position, nobody asks her
    a = c[3]
    a.shot('وكان عندها فكرة', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'وكان عندها فكرة')
    a.person(0, g + 22, 440, 'وكان عندها فكرة', poses=[(None, 'think'), ('ما عندها منصب', 'shrug'), ('ولا أحد يسألها', 'sad')], **nouf)
    a.draw(D.bulb(76), 0, -230, 'عندها فكرة، بس', d=0.35, wash_d=0.3, pop=True)
    a.text('فكرة', 240, -230, 110, 'عندها فكرة، بس', dt=0.15, d=0.3)
    a.card(-540, -40, 380, 160, 'ما عندها منصب', d=0.35)
    a.text('منصب', -540, -48, 96, 'ما عندها منصب', dt=0.2, d=0.3, halo=False)
    a.cross(-540, -40, 420, 200, 'منصب، ولا', dt=0.25)
    for i, x in enumerate((430, 580, 730)):
        a.person(x, g + 12, 330, 'ولا أحد يسألها', dt=0.08 * i, tone=PALE, cloak=(214, 206, 194), poses=[(None, 'stand')])
    a.text('ولا أحد سألها', 580, -90, 76, 'ولا أحد يسألها', dt=0.15, d=0.5, font='note')

    # the meeting
    def table_of(cell, cue, who, dt=0.0, x0=-700, w=1000):
        cell.draw(D.meeting(w), x0, 130, cue, dt=dt, d=0.55, wash_d=0.4, z=4)
        for i, look in enumerate(who):
            cell.person(x0 + 120 + i * (w - 240) / max(1, len(who) - 1), 296, 350, cue, dt=dt + 0.15 + 0.06 * i, bust=True, z=2, **look)
    others = [dict(c=TEAL, cloak=(70, 118, 122)), dict(c=OLIVE, cloak=(112, 118, 78)), dict(c=SAND, cloak=(150, 124, 92))]
    a = c[4]
    a.shot('في اجتماع', 0, 0, 1.02, -0.4, d=0.95)
    a.ground(-930, 930, g, 'في اجتماع')
    table_of(a, 'في اجتماع', [dict(poses=[(None, 'sit')], **others[0]), dict(poses=[(None, 'look')], **others[1]), dict(poses=[(None, 'sit'), ('أحد عنده', 'think')], **nouf), dict(poses=[(None, 'sit')], **others[2])])
    a.text('نوف', 53, -130, 62, 'في اجتماع', dt=0.6, d=0.2, font='note')
    a.person(640, g + 22, 440, 'المديرة قالت', dt=-0.3, flip=True, poses=[(None, 'stand'), ('أحد عنده', 'ask')], **head)
    a.text('المديرة', 640, 436, 66, 'المديرة قالت', d=0.3, font='note')
    a.line('أحد عنده شي؟', 640, -76, 'أحد عنده', 80, 'left')

    # what if she complains like all of us
    a = c[5]
    a.shot('وش لو قالت', 240, 0, 1.14, 0.5, d=0.9)
    a.ground(-930, 880, g, 'وش لو قالت')
    a.person(560, g + 22, 430, 'وش لو قالت', flip=True, poses=[(None, 'think'), ('والله الغياب', 'shrug'), ('والطالبات ما', 'hands'), ('والأهل ما', 'shrug'), ('هذي شكوى', 'stand')], **nouf)
    a.text('وش لو؟', 180, -200, 130, 'وش لو قالت', d=0.3, mark='وش لو؟', until='والله الغياب')
    a.shot('والله الغياب', 0, 0, 1.0, -0.3, d=0.8)
    for i, (t, cue, x, y) in enumerate((('الغياب كثير', 'والله الغياب', 190, -240), ('الطالبات ما يهتمون', 'والطالبات ما', 100, -80), ('الأهل ما يتابعون', 'والأهل ما', 150, 80))):
        a.bubble(x, y, 620, 128, cue, 'right', dt=-0.1)
        a.text(t, x, y - 5, 70, cue, d=0.55, halo=False)
    a.draw(D.rubber(420, 160), -40, 166, 'هذي شكوى', dt=0.05, d=0.15, z=8, pop=True, sound='thud')
    a.text('شكوى', 170, 238, 132, 'هذي شكوى', dt=0.1, d=0.2, c=CORAL, z=9, rot=-3)
    a.person(-700, g + 22, 430, 'والمديرة تسمع', dt=-0.1, poses=[(None, 'stand'), ('بتهز راسها', 'look'), ('راسها وتكمّل', 'stand'), ('وتكمّل الاجتماع', 'look')], **head)
    for i in range(20):
        a.draw(D.bubble(84, 50, 'left'), -568 + 82 * (i % 4), -290 + 64 * (i // 4), 'تسمع عشرين', dt=0.045 * i, d=0.14, wash_d=0.1, quiet=i % 4 > 0, z=3)
    a.text('20', -715, -180, 140, 'تسمع عشرين', d=0.8, count={'from': 0, 'to': 20}, c=CORAL)
    a.text('كل أسبوع', -420, 100, 62, 'كل أسبوع، بتهز', d=0.4, font='note')

    # easy to say, no use
    a = c[6]
    a.shot('وأقولها لك', 0, 0, 1.06, 0.4, d=0.95)
    a.text('الشكوى في الاجتماع', 0, -290, 92, 'الشكوى في الاجتماع أسهل', d=0.8)
    a.ground(-620, 620, 300, 'وأقولها لك')
    a.text('بصراحة…', 0, -60, 120, 'وأقولها لك', dt=0.35, d=0.5, until='أسهل شي')
    a.draw(D.box(200, 440, TEAL), 180, -146, 'أسهل شي', d=0.7, wash_d=0.7, grow='up', z=3)
    a.text('سهولة قولها', 280, 376, 72, 'أسهل شي', dt=0.2, d=0.5, font='note')
    a.draw(D.box(200, 40, CORAL), -380, 254, 'وأقل شي', d=0.5, wash_d=0.5, grow='up', z=3)
    a.text('فايدتها', -280, 376, 72, 'وأقل شي', dt=0.2, d=0.4, font='note')
    a.draw(D.thin_arrow([(0, -120), (6, -60), (0, 0)]), -280, 230, 'شي ينفع', d=0.3)

    # she says nothing there; afterwards she knocks
    a = c[7]
    a.shot('نوف ما قالت', 340, 0, 1.12, -0.4, d=0.95)
    a.ground(-930, 930, g, 'نوف ما قالت')
    a.draw(D.meeting(560), 280, 130, 'نوف ما قالت', d=0.45, wash_d=0.35, z=4)
    a.person(560, 296, 350, 'نوف ما قالت', dt=0.1, bust=True, z=2, poses=[(None, 'sit')], until='بعدها استأذنت', until_dt=0.1, **nouf)
    a.bubble(660, -120, 190, 110, 'ما قالت شي', 'left', until='بعدها استأذنت')
    a.draw(D.dots(3, 38, 8), 622, -122, 'ما قالت شي', dt=0.1, d=0.25, z=5, sound='none', until='بعدها استأذنت')
    a.shot('بعدها استأذنت', -240, 0, 1.04, 0.4, d=0.9)
    a.door(-560, -120, 260, 470, DUSK, [dict(cue='المديرة وسألتها', dt=0.1, to=1, d=0.6)], cue='بعدها استأذنت', dt=-0.1, d=0.55)
    a.text('المديرة', -560, -222, 74, 'المديرة وسألتها', dt=-0.2, d=0.3, font='note')
    a.person(60, g + 22, 430, 'بعدها استأذنت', flip=True, poses=[(None, 'walk'), ('بعدها استأذنت', 'point', -260, 0.2), ('وسألتها:', 'ask', -260)], **nouf)
    a.ticks(-420, 60, 'استأذنت المديرة', r=36, n=3, a0=-60, a1=60, l=24, dt=0.1)

    # her question
    a = c[8]
    a.shot('أستاذة، أنتِ', 0, 0, 1.0, -0.4, d=0.95)
    a.ground(-930, 930, g, 'أستاذة، أنتِ')
    a.person(560, g + 22, 430, 'أستاذة، أنتِ', flip=True, poses=[(None, 'ask'), ('لو كنتِ', 'point'), ('وعندي صف', 'hands'), ('وش أول شي', 'ask')], **nouf)
    a.person(-620, g + 22, 430, 'أستاذة، أنتِ', dt=0.1, poses=[(None, 'look'), ('شفتِ مدارس', 'stand'), ('وش أول شي', 'think')], **head)
    for i in range(3):
        a.draw(D.school(), -500 + 290 * i, -80, 'شفتِ مدارس', dt=0.14 * i, d=0.4, s=0.37, wash_d=0.3, until='لو كنتِ', until_dt=-0.1)
    a.text('شفتِ مدارس كثيرة', -80, -300, 80, 'شفتِ مدارس', dt=0.1, d=0.8, until='لو كنتِ', until_dt=-0.1)
    a.draw(D.arrow([(0, 0), (-300, -90), (-620, 0)], 34), 330, -110, 'لو كنتِ', d=0.4, wash_d=0.3, until='وعندي صف')
    a.text('لو كنتِ مكاني', 10, -300, 100, 'لو كنتِ', d=0.5, mark='مكاني', until='وعندي صف')
    a.draw(D.calendar(330, 290), -170, -170, 'وعندي صف', d=0.4, wash_d=0.3, until='وش أول شي', until_dt=-0.1)
    a.draw(D.ring(80, 260), 100, -130, 'يوم الأحد، وش', d=0.35, z=6, until='وش أول شي', until_dt=-0.1)
    a.text('غيابه يزيد يوم الأحد', -10, -300, 78, 'غيابه يزيد', d=0.8, font='note', until='وش أول شي', until_dt=-0.1)
    a.says('وش أول شي\nبتسوينه؟', 60, -170, 620, 300, 'وش أول شي', 104, 'right', ASK, d=1.0, pop=True)

    # three ideas
    a = c[9]
    a.shot('المديرة سكتت', -260, 0, 1.12, 0.5, d=0.95)
    a.ground(-930, 930, g, 'المديرة سكتت')
    a.person(-620, g + 22, 430, 'المديرة سكتت', poses=[(None, 'think'), ('وبعدين أعطتها', 'talk'), ('جربيها', 'point'), ('وعلميني', 'hands')], **head)
    a.bubble(-440, -140, 200, 116, 'سكتت لحظة', 'left', until='وبعدين أعطتها')
    a.draw(D.dots(3, 40, 8), -480, -142, 'سكتت لحظة', dt=0.15, d=0.4, z=5, sound='none', until='وبعدين أعطتها')
    a.shot('وبعدين أعطتها', 0, 0, 1.0, -0.4, d=0.8)
    a.person(620, g + 22, 430, 'وبعدين أعطتها', flip=True, poses=[(None, 'look'), ('جربيها', 'cheer'), ('وعلميني', 'stand')], **nouf)
    for i in range(3):
        x = 300 - 270 * i
        a.draw(D.bulb(72), x, -170, 'ثلاث أفكار', dt=0.2 * i, d=0.35, wash_d=0.3, pop=True)
        a.text(str(i + 1), x, 10, 92, 'ثلاث أفكار', dt=0.2 * i + 0.1, d=0.15, c=CORAL)
    a.text('جربيها…', 30, 170, 100, 'جربيها', d=0.3)
    a.text('وعلميني وش بيصير', 30, 280, 76, 'وعلميني', d=0.8, font='note', mark='وعلميني')

    # a month later: the numbers are down
    a = c[10]
    a.shot('شوفوا، وبعد شهر', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'شوفوا، وبعد شهر')
    a.draw(D.calendar(330, 300), 430, -250, 'وبعد شهر رجعت', dt=-0.2, d=0.45, wash_d=0.35)
    a.text('بعد شهر', 595, 110, 84, 'وبعد شهر رجعت', d=0.35, font='note')
    a.person(190, g + 22, 430, 'وبعد شهر رجعت', flip=True, poses=[(None, 'hold'), ('والغياب كان', 'cheer')], **nouf)
    a.draw(D.chart(), -700, -190, 'نوف بالأرقام', dt=-0.1, d=0.9, s=1.25, wash_d=0.5)
    a.text('الغياب', -420, -270, 92, 'والغياب كان', d=0.35)
    a.text('نازل', -170, -80, 100, 'كان نازل', dt=0.1, d=0.3, c=GREEN)

    # from one class to all of them; from teacher to coordinator
    a = c[11]
    a.shot('تخيلوا، والمديرة', 0, -20, 1.0, -0.4, d=0.95)
    a.ground(-930, 930, g, 'تخيلوا، والمديرة')
    a.person(-740, g + 22, 420, 'تخيلوا، والمديرة', poses=[(None, 'ask'), ('معلّمة صارت', 'cheer')], **head)
    for i in range(6):
        x, y = 330 - 270 * (i % 3), -250 + 190 * (i // 3)
        a.draw(D.box(230, 150, (TEAL, OCHRE, ROSE, BLUE, DUSK, OLIVE)[i]), x - 115, y - 75, 'تنسّق نفس' if i == 0 else 'للصفوف كلها', dt=0 if i == 0 else 0.10 * i, d=0.3, wash_d=0.25, z=3)
        a.text('صف', x, y - 6, 66, 'تنسّق نفس' if i == 0 else 'للصفوف كلها', dt=0.1 if i == 0 else 0.10 * i + 0.1, d=0.15, halo=False)
    a.person(700, g + 22, 430, 'تخيلوا، والمديرة', dt=0.2, flip=True, poses=[(None, 'look'), ('معلّمة صارت', 'cheer')], **nouf)
    a.text('معلّمة', 380, 200, 84, 'يعني معلّمة', d=0.3)
    a.draw(D.arrow([(0, 0), (-90, -20), (-180, 0)], 32), 230, 210, 'صارت منسّقة', dt=-0.1, d=0.3, wash_d=0.25)
    a.text('منسّقة', -110, 200, 108, 'صارت منسّقة', dt=0.15, d=0.35, mark='منسّقة')
    a.q(-420, 176, 'بسؤال واحد بس', 1.05, tail='left')
    a.text('1', -575, 180, 120, 'واحد بس. طيب', dt=-0.2, d=0.15, c=CORAL)

    # why it works
    a = c[12]
    a.shot('طيب ليش', 0, 0, 1.12, 0.5, d=0.95)
    a.ground(-800, 800, g, 'طيب ليش')
    a.person(470, g + 22, 420, 'طيب ليش', c=YOU, flip=True, poses=[(None, 'think'), ('لأن طلب', 'ask'), ('أنا أثق', 'hold')])
    a.text('ليش نفع؟', 60, -230, 130, 'ليش نفع', d=0.4, mark='نفع؟', until='لأن طلب')
    a.person(-470, g + 22, 420, 'لأن طلب', c=TEAL, poses=[(None, 'look'), ('أنا أثق', 'cheer')])
    a.line('وش تنصحني؟', 470, -56, 'طلب النصيحة', 84, 'left', c=ASK)
    a.draw(D.letter(), -190, -10, 'يقول للشخص', d=0.4, s=0.95, wash_d=0.3, z=6)
    a.draw(D.heart(36), -48, 96, 'أنا أثق', dt=-0.1, d=0.25, wash_d=0.2, z=7, pop=True)
    a.text('أنا أثق في خبرتك', -40, 250, 96, 'أنا أثق', d=0.8, mark='أثق')

    # the hidden word, the partner, the plant
    a = c[13]
    a.shot('يعني تخيل', 340, 0, 1.12, -0.4, d=0.95)
    a.ground(-930, 880, g, 'يعني تخيل')
    a.person(420, g + 22, 420, 'يعني تخيل', c=YOU, flip=True, poses=[(None, 'talk'), ('تقولها مخفية', 'hold'), ('شريك في', 'hands')])
    a.bubble(150, -130, 480, 190, 'هذي الكلمة', 'right', dash=True)
    a.text('أثق فيك', 150, -136, 96, 'ما تنقال', dt=-0.3, d=0.4, halo=False, c=(186, 172, 156))
    a.text('ما تنقال… تنحس', 180, -300, 74, 'تقولها مخفية', d=0.6, font='note')
    a.shot('ويخليه شريك', -150, 0, 1.02, 0.4, d=0.9)
    a.person(-140, g + 22, 420, 'ويخليه شريك', dt=-0.1, c=TEAL, poses=[(None, 'hands'), ('يبي يشوفه', 'look')])
    a.draw(D.puzzle(1.0), 40, 30, 'شريك في', d=0.45, wash_d=0.35, z=6)
    a.text('شريك', 140, 200, 84, 'شريك في', dt=0.2, d=0.3, font='note')
    a.draw(D.sprout(), -560, g - 10, 'يبي يشوفه', d=0.8, s=1.7, wash_d=0.5)
    a.draw(D.star(44), -560, -150, 'ينجح. في', d=0.25, wash_d=0.2, pop=True)
    a.text('يبي يشوفه ينجح', -560, -250, 76, 'يبي يشوفه', dt=0.2, d=0.7, font='note')

    # the study of 2015
    a = c[14]
    a.shot('في ألفين وخمسطعش', 0, 10, 1.10, -0.4, d=0.95)
    a.study(120, -20, '2015', 'هارفارد ووارتون', 'Harvard · Wharton', 'في ألفين وخمسطعش', 'هارفارد ووارتون', w=820, h=390)
    for i in range(4):
        a.draw(D.sheet(130, 165, 5), -640 + 34 * i, -110 + 30 * i, 'سلسلة تجارب', dt=0.12 * i, d=0.22, wash_d=0.2, z=2 + i)
    a.text('سلسلة تجارب', -500, 250, 70, 'سلسلة تجارب', dt=0.2, d=0.5, font='note')

    # smarter or weaker?
    a = c[15]
    a.shot('وكان السؤال', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'وكان السؤال')
    a.person(0, g + 22, 420, 'وكان السؤال', c=YOU, poses=[(None, 'stand'), ('اللي يطلب', 'ask'), ('أذكى،', 'look'), ('وش لقوا', 'shrug')])
    a.line('ممكن تنصحني؟', 0, -50, 'اللي يطلب', 72, 'left', c=ASK, until='أذكى،')
    a.crowd((-760, -640, 640, 760), g + 6, 300, 'الناس يشوفونه', poses=[(None, 'look')])
    a.draw(D.arrow([(0, 0), (14, -110), (0, -220)], 44, GREEN), 420, 180, 'أذكى،', dt=-0.1, d=0.35, wash_d=0.3)
    a.text('أذكى؟', 420, -130, 124, 'أذكى،', d=0.3, c=GREEN)
    a.draw(D.arrow([(0, 0), (-14, 110), (0, 220)], 44), -420, -40, 'ولا أضعف', dt=-0.1, d=0.35, wash_d=0.3)
    a.text('أضعف؟', -420, -130, 124, 'ولا أضعف', d=0.3, c=CORAL)
    a.text('وش لقوا؟', 0, -290, 112, 'وش لقوا', d=0.35, mark='لقوا؟')

    # more capable, when the problem is hard and you ask the one who knows it
    a = c[16]
    a.shot('شافوه أكفأ', 0, 0, 1.0, -0.4, d=0.95)
    a.ground(-460, 460, g, 'شافوه أكفأ')
    a.person(0, g + 22, 400, 'شافوه أكفأ', c=YOU, poses=[(None, 'cheer'), ('المشكلة صعبة', 'think'), ('ولما يطلبها', 'ask')])
    a.text('أكفأ', 0, -250, 190, 'شافوه أكفأ', dt=0.25, d=0.35, c=GREEN)
    a.ticks(0, -230, 'شافوه أكفأ', r=230, n=8, a0=-170, a1=-10, l=44, dt=0.5)
    a.card(570, 30, 560, 330, 'لما تكون', d=0.4)
    a.draw(D.scribble(220, 110), 460, -90, 'المشكلة صعبة', d=0.4, z=5)
    a.text('المشكلة صعبة', 570, 120, 70, 'المشكلة صعبة', dt=0.1, d=0.5, halo=False)
    a.card(-570, 30, 560, 330, 'ولما يطلبها', d=0.4)
    a.person(-570, 74, 170, 'ولما يطلبها', dt=0.2, c=TEAL, poses=[(None, 'wave')], z=5)
    a.draw(D.star(26), -480, -70, 'هو خبير', d=0.2, wash_d=0.2, z=6, pop=True)
    a.text('واللي تسأله خبير فيها', -570, 126, 50, 'شي هو', dt=-0.4, d=0.7, halo=False)
    a.text('للأمانة: دراسة ثانية على 2,521 موظف لقت إن السؤال ما نقّص قدرهم عند المدير… ولا زاده', 0, 466, 38, 'شافوه أكفأ', dt=0.6, d=1.1, font='note', c=(104, 92, 84))

    # careful
    a = c[17]
    a.shot('بس انتبه', 260, 0, 1.16, 0.5, d=0.9)
    a.draw(D.warning(230), 300, -260, 'بس انتبه', d=0.4, wash_d=0.35, pop=True, sound='thud')
    a.text('انتبه', 40, -130, 150, 'انتبه لهذي', d=0.3)
    a.shot('لو طلبت نصيحة', 0, 0, 1.0, -0.4, d=0.9)
    a.ground(-880, 880, g, 'لو طلبت نصيحة')
    a.person(480, g + 22, 400, 'لو طلبت نصيحة', c=YOU, flip=True, poses=[(None, 'ask'), ('انقلبت عليك', 'sad')])
    a.person(-420, g + 22, 400, 'من واحد ما', c=OLIVE, poses=[(None, 'stand'), ('يفهم في الموضوع', 'shrug')])
    for i, (x, y, s) in enumerate(((-560, -110, 100), (-420, -170, 130), (-290, -110, 90))):
        a.text('؟', x, y, s, 'يفهم في الموضوع', dt=0.12 * i, d=0.15, c=CORAL)
    a.draw(D.uturn(420, 200), -190, 110, 'انقلبت عليك', dt=0.0, d=0.5, z=6)
    a.text('انقلبت عليك', 40, 250, 92, 'انقلبت عليك', dt=0.1, d=0.45, c=CORAL)

    # ask yourself first
    a = c[18]
    a.shot('فقبل ما تسأل', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'فقبل ما تسأل')
    a.person(560, g + 22, 420, 'فقبل ما تسأل', c=YOU, flip=True, poses=[(None, 'think'), ('هل الشخص', 'point'), ('ولا لا', 'ask')])
    a.text('اسأل نفسك أول', 40, -280, 104, 'اسأل نفسك', d=0.6, mark='نفسك')
    a.person(-380, g + 22, 380, 'هل الشخص', dt=-0.2, c=TEAL, poses=[(None, 'stand'), ('ولا لا', 'look')])
    a.draw(D.lens(150), -380, 70, 'هل الشخص', dt=0.1, d=0.45, wash_d=0.35, z=7)
    a.text('يعرف في هالشي؟', 90, -110, 84, 'يعرف في هالشي', d=0.6)
    a.draw(D.tick(84, GREEN, 15), 170, 60, 'ولا لا', dt=-0.15, d=0.25)
    a.cross(-30, 104, 100, 90, 'ولا لا', dt=0.15)
    return p


def door3():
    p = Page('door3', 6)
    c = cells(p, 17)
    g = 390
    dk = dict(c=CARNEGIE, tie=True)

    # a teacher of public speaking, evening classes, New York
    a = c[0]
    a.shot(None, 300, 0, 1.14, 0.4)
    a.ground(-930, 930, g, None, dt=-0.2)
    a.door(430, -110, 250, 500, ROSE, [dict(cue='الباب الثالث، فيه', dt=0.1, to=1, d=0.7)], number=3, dt=-0.4, d=0.6)
    a.shot('فيه رجّال', -60, 0, 1.0, -0.4, d=1.0)
    a.person(30, g + 22, 430, 'فيه رجّال', poses=[(None, 'wave'), ('كان يعلّم', 'talk'), ('في فصول', 'hands')], **dk)
    a.names('ديل كارنيجي', 'Dale Carnegie', -480, -260, 'ديل كارنيجي', 'كارنيجي، كان', size=104)
    a.draw(D.podium(190, 210), -66, g + 20, 'فن الإلقاء', dt=-0.2, d=0.4, wash_d=0.3, z=5)
    a.crowd((-820, -690, -560, -430, -300), g + 30, 230, 'يعلّم الناس', poses=lambda i: [(None, 'look')], z=4)
    a = c[1]
    a.shot('في فصول مسائية', 0, 0, 1.04, 0.4, d=0.95)
    a.draw(D.skyline(1500), -750, g, 'في فصول مسائية', dt=-0.1, d=1.0, wash_d=0.7, z=1)
    a.draw(D.moon(60), 420, -270, 'مسائية في', dt=-0.1, d=0.35, wash_d=0.3)
    a.ground(-930, 930, g, 'في فصول مسائية')
    a.names('نيويورك', 'New York', -120, -290, 'في نيويورك، وبعدين', size=110)

    # the book
    a = c[2]
    a.shot('وبعدين كتب', 0, 0, 1.10, -0.4, d=0.95)
    a.blob(80, 20, 1000, 800, OCHRE, 0.26, 'وبعدين كتب')
    a.draw(D.closedbook(360, 460, OCHRE), 60, -250, 'كتب كتاب', d=0.6, wash_d=0.45)
    a.text('التعامل\nمع الناس', 254, -60, 76, 'التعامل مع', d=0.6, halo=False)
    for i in range(5):
        a.draw(D.star(28), 120 + 62 * i, 268, 'من أشهر', dt=0.09 * i, d=0.2, wash_d=0.18, pop=True)
    a.person(-380, g + 10, 400, 'وبعدين كتب', dt=0.15, poses=[(None, 'hold'), ('من أشهر', 'cheer')], **dk)
    a.ground(-640, 620, g - 10, 'وبعدين كتب')

    # the dinner, beside a famous botanist
    a = c[3]
    a.shot('وفي كتابه', 240, 0, 1.14, 0.4, d=0.95)
    a.draw(D.openbook(620), 0, -120, 'وفي كتابه', d=0.6, wash_d=0.35)
    a.text('حكاية عشا…', 462, 0, 50, 'حكى عن عشا', d=0.5, font='note', halo=False)
    a.draw(D.house(), -560, -170, 'في بيت ناشر', d=0.5, s=1.1, wash_d=0.4)
    a.text('بيت ناشر كتب', -380, 240, 70, 'ناشر كتب', d=0.5, font='note')
    a.shot('في بيت ناشر', -60, 0, 1.0, -0.4, d=0.9)
    b = c[4]
    b.shot('جلّسوه جنب', 0, 0, 1.04, 0.4, d=0.95)
    b.blob(0, 0, 1500, 820, OCHRE, 0.22, 'جلّسوه جنب')
    b.draw(D.table(), -490, 150, 'جلّسوه جنب', d=0.7, wash_d=0.5, z=5)
    b.person(200, 350, 430, 'جلّسوه جنب', dt=0.15, bust=True, z=2, poses=[(None, 'sit'), ('وكارنيجي ما', 'shrug')], **dk)
    b.text('كارنيجي', 300, -140, 62, 'جلّسوه جنب', dt=0.35, d=0.3, font='note', until='وكارنيجي ما')
    b.person(-200, 350, 430, 'عالم نبات', dt=-0.1, c=BOTANIST, bust=True, z=2, poses=[(None, 'talk')])
    b.text('عالم نبات مشهور', -330, -270, 84, 'عالم نبات', d=0.7, mark='نبات')
    for i, x in enumerate((-620, -760)):
        b.draw(D.plant(i), x, 410, 'نبات مشهور', dt=0.15 * i, d=0.45, wash_d=0.35, z=6)
    b.draw(D.leafpage(210, 260), 420, -290, 'في النبات ولا', dt=-0.1, d=0.4, wash_d=0.3)
    b.cross(525, -160, 280, 290, 'ولا ورقة', dt=0.05)
    b.text('ولا ورقة', 525, 40, 78, 'ولا ورقة', dt=0.05, d=0.3, font='note')

    # you in his chair: silent, watching the clock
    a = c[5]
    a.shot('لو كنت مكانه', 0, 0, 1.06, -0.4, d=0.95)
    a.draw(D.table(), -490, 150, 'لو كنت مكانه', d=0.6, wash_d=0.4, z=5)
    a.person(200, 350, 430, 'لو كنت مكانه', dt=0.1, c=YOU, bust=True, z=2, poses=[(None, 'think'), ('أغلبنا بيسكت', 'sit'), ('ويطالع الساعة', 'look'), ('ويتمنى العشا', 'sad')])
    a.text('أنت', 200, -130, 66, 'لو كنت مكانه', dt=0.3, d=0.2, font='note', until='أغلبنا بيسكت')
    a.person(-200, 350, 430, 'لو كنت مكانه', dt=0.2, c=BOTANIST, bust=True, z=2, poses=[(None, 'look'), ('ويطالع الساعة', 'stand')])
    a.text('وش بتسوي؟', 0, -280, 124, 'وش بتسوي', d=0.4, mark='بتسوي؟', until='أغلبنا بيسكت')
    a.bubble(320, -160, 220, 124, 'أغلبنا بيسكت', 'left')
    a.draw(D.dots(3, 44, 9), 276, -162, 'أغلبنا بيسكت', dt=0.15, d=0.4, z=5, sound='none')
    a.text('ما يعرف الموضوع', -60, -290, 74, 'راح يعرف', d=0.6, font='note', until='ويطالع الساعة', until_dt=-0.35)
    a.spinning(-40, -230, 104, 'ويطالع الساعة', 'أو بيتكلم', 4)
    a.draw(D.snooze(), -330, -110, 'ويتمنى العشا', d=0.5)
    a.draw(D.plate(), 470, 210, 'ويتمنى العشا', dt=0.2, d=0.4, s=0.9, wash_d=0.3, z=6)

    # or talking about yourself
    a = c[6]
    a.shot('أو بيتكلم عن', 0, 0, 1.06, 0.4, d=0.95)
    a.draw(D.table(), -490, 150, 'أو بيتكلم عن', d=0.6, wash_d=0.4, z=5)
    a.person(200, 350, 430, 'أو بيتكلم عن', dt=0.05, c=YOU, bust=True, z=2, poses=[(None, 'talk'), ('وعن شغله، عشان', 'hands'), ('إنه ضايع', 'sad')])
    a.person(-200, 350, 430, 'أو بيتكلم عن', dt=0.1, c=BOTANIST, bust=True, z=2, poses=[(None, 'stand'), ('وعن شغله، عشان', 'look')])
    a.line('أنا… أنا…', 200, -70, 'عن نفسه، وعن', 88, 'right', until='وعن شغله، عشان', until_dt=-0.1)
    a.line('وشغلي…', 200, -70, 'وعن شغله، عشان', 84, 'left')
    a.draw(D.scribble(230, 100), 330, -150, 'إنه ضايع', dt=-0.05, d=0.5, z=7)
    a.text('ضايع', 445, 0, 88, 'إنه ضايع', dt=0.15, d=0.3, c=CORAL)

    # either way he forgets you before the door
    a = c[7]
    a.shot('في الحالتين', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-930, 930, g, 'في الحالتين')
    a.door(-560, -80, 250, 470, ROSE, [dict(cue='قبل ما يوصل', dt=0.1, to=1, d=0.6)], cue='في الحالتين', dt=0.1, d=0.55)
    a.person(280, g + 22, 420, 'في الحالتين', dt=0.1, c=BOTANIST, flip=True, poses=[(None, 'stand'), ('الرجّال ينساه', 'walk', -300, 0.0), ('قبل ما يوصل', 'walk', -520, 0.0)])
    a.person(640, g + 22, 420, 'في الحالتين', c=YOU, flip=True, poses=[(None, 'wave')], until='ينساه قبل', until_dt=0.45)
    a.person(640, g + 22, 420, 'ينساه قبل', dt=0.2, tone='rgb(200,190,174)', flip=True, poses=[(None, 'sad')])
    a.text('ينساك', 560, -190, 130, 'الرجّال ينساه', dt=0.2, d=0.35, c=CORAL)

    # and Carnegie? He asks
    a = c[8]
    a.shot('وكارنيجي وش', 0, 0, 1.08, 0.5, d=0.95)
    a.blob(0, 0, 1500, 820, OCHRE, 0.22, 'وكارنيجي وش')
    a.draw(D.table(), -490, 170, 'وكارنيجي وش', d=0.6, wash_d=0.45, z=5)
    a.person(230, 370, 430, 'وكارنيجي وش', dt=0.05, bust=True, z=2, poses=[(None, 'look'), ('جلس يسأل', 'ask'), ('وعن النباتات', 'point'), ('وكل جواب', 'think')], flip=True, **dk)
    a.person(-230, 370, 430, 'وكارنيجي وش', dt=0.1, c=BOTANIST, bust=True, z=2, poses=[(None, 'sit'), ('سأله عن شغله، وعن', 'talk'), ('وعن النباتات', 'hands')])
    a.q(400, -150, 'جلس يسأل', 1.15, tail='left')
    a.draw(D.leafpage(190, 236), -510, -330, 'سأله عن شغله، وعن', dt=0.2, d=0.4, wash_d=0.3)
    for i in range(3):
        a.draw(D.plant(i), -210 + 150 * i, -120, 'وعن النباتات', dt=0.14 * i, d=0.4, s=0.74, wash_d=0.3)
    # every answer grows another question
    a = c[9]
    a.shot('وكل جواب', 60, 0, 1.0, -0.4, d=0.95)
    steps_ = [(620, 260, 'q'), (360, 170, 'a'), (100, 80, 'q'), (-160, -10, 'a'), (-420, -100, 'q'), (-680, -190, 'a')]
    for i, (x, y, k) in enumerate(steps_):
        if k == 'q':
            a.q(x, y, 'وكل جواب', 0.98, dt=0.28 * i, tail='right')
        else:
            a.bubble(x, y, 220, 140, 'وكل جواب', 'left', dt=0.28 * i, pop=True)
            a.draw(D.lines_of_talk(130, 2), x - 65, y - 22, 'وكل جواب', dt=0.28 * i + 0.1, d=0.2, z=5, sound='none')
        if i:
            a.draw(D.thin_arrow([(0, 0), (-24, -4), (-46, -16)]), (steps_[i - 1][0] + x) / 2 + 26, (steps_[i - 1][1] + y) / 2 + 8, 'وكل جواب', dt=0.28 * i - 0.12, d=0.14, sound='none')
    a.text('كل جواب… سؤال', 330, -210, 100, 'سؤال ثاني', dt=-0.2, d=0.7, mark='سؤال')
    a.spinning(-660, 260, 100, 'وجلس يسمع', 'وآخر الليل', 4)
    a.text('يسمع… طول السهرة', -160, 300, 78, 'وجلس يسمع', d=0.9, font='note')

    # the most interesting man he has talked to
    a = c[10]
    a.shot('وآخر الليل', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'وآخر الليل')
    a.draw(D.moon(60), 640, -190, 'وآخر الليل', d=0.35, wash_d=0.3)
    a.person(130, g + 22, 420, 'وآخر الليل', dt=0.1, c=BOTANIST, flip=True, poses=[(None, 'stand'), ('راح لصاحب', 'walk', -170, 0.0), ('وقال عن', 'point', -170), ('هذا من أمتع', 'cheer', -170), ('والرجّال تقريبًا', 'stand', -170)])
    a.person(-440, g + 22, 420, 'لصاحب البيت', dt=-0.2, c=HOST, tie=True, poses=[(None, 'look'), ('هذا من أمتع', 'hands')])
    a.text('صاحب البيت', -600, -90, 62, 'لصاحب البيت', d=0.4, font='note', until='هذا من أمتع')
    a.person(560, g + 22, 420, 'عن كارنيجي', dt=-0.1, flip=True, poses=[(None, 'stand'), ('هذا من أمتع', 'wave'), ('والرجّال تقريبًا', 'shrug')], **dk)
    a.says('هذا من أمتع اللي\nتكلمت معهم', -200, -190, 680, 260, 'هذا من أمتع', 84, 'left', d=1.2, mark='أمتع', until='والرجّال تقريبًا')
    a.draw(D.star(46), 440, -130, 'هذا من أمتع', dt=0.5, d=0.25, wash_d=0.2, pop=True, until='والرجّال تقريبًا')
    a.shot('والرجّال تقريبًا', 300, 0, 1.18, -0.4, d=0.9)
    a.bubble(330, -110, 230, 130, 'ما قال له', 'right')
    a.draw(D.dots(3, 44, 9), 286, -112, 'ما قال له', dt=0.1, d=0.3, z=5, sound='none')
    a.draw(D.plant(0), 760, g + 20, 'ولا كلمة', d=0.4, s=0.86, wash_d=0.3)
    a.cross(760, 300, 220, 270, 'عن النبات،', dt=0.1)

    # the study of 2017
    a = c[11]
    a.shot('وفي ألفين وسبعطعش', 330, 0, 1.12, -0.4, d=0.95)
    a.study(400, -40, '2017', 'جامعة هارفارد', 'Harvard University', 'وفي ألفين وسبعطعش', 'من هارفارد جابوا', w=740, h=380)
    a.shot('جابوا أربعمية', -120, 0, 0.98, 0.4, d=0.9)
    a.draw(D.peoplegrid(16, 6), -900, -170, 'جابوا أربعمية', d=0.9, wash_d=0.6)
    a.text('430', -540, -270, 170, 'أربعمية وثلاثين', d=0.9, count={'from': 0, 'to': 430}, c=CORAL)
    a.text('شخص', -540, 320, 80, 'وثلاثين شخص', dt=0.1, d=0.25, font='note')
    a = c[12]
    a.shot('وخلوا كل', 0, 0, 1.08, 0.4, d=0.95)
    a.ground(-800, 800, g - 20, 'وخلوا كل')
    for s, col in ((1, ROSE), (-1, TEAL)):
        a.draw(D.meeting(420, 130), 380 * s - 210, 170, 'وخلوا كل', dt=0.1, d=0.4, wash_d=0.3, z=4)
        a.person(400 * s + 70 * s, 336, 350, 'كل اثنين', dt=0.05 if s > 0 else 0.15, c=col, bust=True, flip=s > 0, z=2, poses=[(None, 'hold')])
        a.draw(D.laptop(180), 330 * s - 90, 152, 'محادثة كتابية', dt=-0.2, d=0.35, wash_d=0.25, z=6)
    for i, (x, y, t) in enumerate(((230, -190, 'right'), (-60, -110, 'left'), (180, -30, 'right'))):
        a.bubble(x, y, 250, 76, 'محادثة كتابية', t, dt=0.12 + 0.2 * i, d=0.22, pop=True)
        a.draw(D.lines_of_talk(170, 1), x - 85, y - 6, 'محادثة كتابية', dt=0.2 + 0.2 * i, d=0.2, z=5, sound='none')
    a.text('محادثة كتابية', 0, -300, 84, 'محادثة كتابية', d=0.6, font='note')

    # nine or more, four or less; and who was liked
    a = c[13]
    a.shot('نصهم قالوا', 0, 0, 1.0, -0.4, d=0.95)
    a.card(480, -10, 780, 640, 'نصهم قالوا', d=0.45)
    a.text('9', 760, -190, 190, 'اسأل تسع', d=0.25, c=CORAL)
    a.text('على الأقل', 520, -190, 76, 'على الأقل،', d=0.35, font='note', halo=False)
    for i in range(9):
        a.q(250 + 118 * (i % 5), 20 + 130 * (i // 5), 'اسأل تسع', 0.48, dt=0.07 * i, tail='right', z=5)
    a.card(-480, -10, 780, 640, 'والنص الثاني', d=0.45)
    a.text('4', -200, -190, 190, 'أربع بالكثير', d=0.25, c=CORAL)
    a.text('بالكثير', -430, -190, 76, 'بالكثير.', d=0.3, font='note', halo=False)
    for i in range(4):
        a.q(-710 + 118 * i, 20, 'أربع بالكثير', 0.48, dt=0.08 * i, tail='right', z=5)
    for i in range(6):
        a.draw(D.heart(34), 230 + 100 * i, 262, 'حبهم اللي', dt=0.08 * i, d=0.2, wash_d=0.2, pop=True, z=6)
    a.draw(D.heart(34), -710, 262, 'كلموهم أكثر', dt=0.2, d=0.2, wash_d=0.2, z=6, pop=True)
    a.text('سألوا أكثر… حبوهم أكثر', 0, 420, 84, 'اللي سألوا أكثر', d=1.0, mark='حبوهم أكثر')
    a.ring(480, 262, 690, 130, 'حبهم اللي', dt=0.5)

    # the follow-up question
    a = c[14]
    a.shot('وأقوى نوع', 0, 0, 1.06, 0.4, d=0.95)
    a.text('سؤال المتابعة', -20, -290, 116, 'سؤال المتابعة', d=0.6, mark='المتابعة')
    a.ground(-880, 880, g, 'وأقوى نوع')
    a.person(-620, g + 22, 400, 'وأقوى نوع', c=TEAL, poses=[(None, 'talk'), ('وبعدين؟ وكيف', 'cheer')])
    a.person(620, g + 22, 400, 'وأقوى نوع', dt=0.1, c=YOU, flip=True, poses=[(None, 'look'), ('وبعدين؟ وكيف', 'ask')])
    a.draw(D.box(620, 120, BLUE), -310, 250, 'كلام الشخص', dt=-0.1, d=0.35, wash_d=0.3, z=3)
    a.text('كلامه هو', 0, 304, 76, 'كلام الشخص', dt=0.05, d=0.4, halo=False)
    a.draw(D.box(440, 120, ASK), -220, 126, 'وبعدين؟ وكيف', d=0.35, wash_d=0.3, z=3)
    a.text('وبعدين؟', 0, 180, 80, 'وبعدين؟ وكيف', dt=0.1, d=0.3, halo=False)
    a.draw(D.box(660, 120, ASK), -330, 2, 'وكيف وصلت', d=0.35, wash_d=0.3, z=3)
    a.text('وكيف وصلت لهالشي؟', 0, 56, 70, 'وكيف وصلت', dt=0.1, d=0.6, halo=False)
    # not your medals: his words
    a = c[15]
    a.shot('يعني في أول', 0, 0, 1.06, -0.4, d=0.95)
    a.ground(-880, 880, g, 'يعني في أول')
    a.person(380, g + 22, 420, 'يعني في أول', c=YOU, flip=True, poses=[(None, 'wave'), ('لا تعد', 'hands'), ('خلك تبني', 'point')])
    a.person(-420, g + 22, 420, 'يعني في أول', dt=0.1, c=TEAL, poses=[(None, 'stand'), ('لا تعد', 'look'), ('خلك تبني', 'talk')])
    for i in range(4):
        a.draw(D.medal(40), 560 + 88 * (i % 3) - 30 * (i // 3), -150 + 40 * (i % 2), 'إنجازاتك،', dt=-0.3 + 0.1 * i, d=0.25, wash_d=0.2, pop=True)
    a.cross(660, -170, 400, 250, 'إنجازاتك،', dt=0.3)
    a.bubble(-170, -170, 400, 170, 'خلك تبني', 'left')
    a.draw(D.lines_of_talk(260, 2), -300, -196, 'خلك تبني', dt=0.1, d=0.3, z=5, sound='none')
    a.q(200, -210, 'على كلامه', 1.0, tail='right')
    a.text('ابنِ على كلامه', -40, 60, 88, 'على كلامه', dt=0.1, d=0.6, font='note', mark='كلامه')

    # not too much
    a = c[16]
    a.shot('وعشان ما', 0, 10, 1.12, 0.4, d=0.95)
    a.draw(D.gauge(260), 0, 120, 'وعشان ما', d=0.7, wash_d=0.5)
    a.draw(D.needle(200, 205), 0, 120, 'وعشان ما', dt=0.4, d=0.2, z=5, spin=dict(cue='الأسئلة لو', end='تضايقك.', turns=0.375))
    a.text('أسئلة', -390, 90, 80, 'وعشان ما', dt=0.4, d=0.3, font='note')
    a.text('زادت', 0, -230, 92, 'لو زادت', d=0.3)
    a.text('شخصية زيادة', 540, -70, 78, 'شخصية زيادة', d=0.5, font='note')
    a.text('تضايق', 480, 100, 110, 'تضايقك.', d=0.3, c=CORAL)
    a.text('الأسئلة لها حد', 0, 280, 92, 'نبّهوا إن', d=0.7, mark='حد')
    # from that idea: books, classes, a school
    e = Cell(p, -2300 * 5, 1560 * 2 + 1560)
    e.shot('وكارنيجي بنى', 0, 0, 1.0, -0.4, d=1.0)
    e.ground(-930, 930, g, 'وكارنيجي بنى')
    e.person(-640, g + 22, 420, 'وكارنيجي بنى', poses=[(None, 'wave'), ('لين صار', 'cheer')], **dk)
    e.draw(D.bookrow(7, 4, 190), -440, g, 'كتب وفصول', d=0.5, wash_d=0.4)
    for i in range(3):
        e.draw(D.desk(True), -70 + 175 * i, g + 4, 'وفصول، لين', dt=0.08 * i, d=0.3, wash_d=0.25, z=4)
    e.draw(D.school(), 90, 130, 'لين صار', dt=-0.1, d=0.7, s=0.80, wash_d=0.5, z=2)
    e.text('كارنيجي', 370, -108, 46, 'صار اسمه', dt=0.2, d=0.3, halo=False)
    e.text('اسمه… مدرسة', -260, -200, 124, 'اسمه مدرسة', d=0.6, mark='مدرسة')
    return p


def door4():
    p = Page('door4', 7)
    c = cells(p, 18)
    g = 390
    br, passer, me = dict(c=BRANDON), dict(c=OCHRE), dict(c=OLIVE)

    # a young man in 2010
    a = c[0]
    a.shot(None, 300, 0, 1.14, 0.4)
    a.ground(-930, 930, g, None, dt=-0.2)
    a.door(430, -110, 250, 500, BLUE, [dict(cue='الباب الرابع', dt=0.2, to=1, d=0.7)], number=4, dt=-0.4, d=0.6)
    a.draw(D.camera(), 60, 60, 'لصناعة المحتوى', d=0.4, wash_d=0.3, pop=True, until='كان فيه شاب', until_dt=-0.1)
    a.shot('في ألفين وعشرة', -60, 0, 1.0, -0.4, d=1.0)
    a.text('2010', -480, -300, 150, 'في ألفين وعشرة', d=0.4, c=CORAL)
    a.person(60, g + 22, 430, 'كان فيه شاب', poses=[(None, 'stand'), ('براندون ستانتون', 'wave')], **br)
    a.names('براندون ستانتون', 'Brandon Stanton', -480, -120, 'براندون ستانتون', 'ستانتون،', size=100)

    # he lost his job in Chicago
    a = c[1]
    a.shot('خسر وظيفته', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'خسر وظيفته')
    for i, (x, w, h, col, roof) in enumerate(((300, 180, 470, TEAL, 'flat'), (494, 150, 350, SAND, 'step'), (660, 180, 540, GREY, 'point'))):
        a.draw(D.tower(w, h, col, 6, 3, roof), x, g, 'خسر وظيفته', dt=-0.2 + 0.1 * i, d=0.5, wash_d=0.35)
    a.person(130, g + 22, 420, 'خسر وظيفته', dt=0.1, flip=True, poses=[(None, 'hold'), ('كان يتداول', 'sad')], **br)
    a.draw(D.emptybox(), -80, 170, 'خسر وظيفته', dt=0.35, d=0.35, s=0.70, wash_d=0.25, z=6)
    a.names('شيكاغو', 'Chicago', -20, -300, 'في شيكاغو', size=110, en_dt=0.25)
    a.draw(D.sheet(240, 300, 6), -640, -160, 'كان يتداول', d=0.4, wash_d=0.3)
    a.text('سندات', -520, 210, 80, 'سندات،', dt=-0.1, d=0.35, font='note')
    a.cross(-520, -10, 300, 290, 'سندات،', dt=0.25)

    # New York, a camera and one idea
    a = c[2]
    a.shot('وانتقل لنيويورك', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'وانتقل لنيويورك')
    a.draw(D.skyline(860), 40, g, 'وانتقل لنيويورك', dt=-0.15, d=0.8, wash_d=0.6, z=1)
    a.names('نيويورك', 'New York', -480, -310, 'لنيويورك ومعاه', size=100, en_dt=0.2)
    a.person(-140, g + 22, 420, 'لنيويورك ومعاه', dt=-0.1, flip=True, poses=[(None, 'walk'), ('ومعاه كاميرا', 'hold'), ('يصوّر الناس', 'hold')], **br)
    a.draw(D.camera(), -330, 90, 'ومعاه كاميرا', dt=0.05, d=0.35, s=0.70, wash_d=0.25, z=6)
    a.draw(D.bulb(58), -140, -120, 'وفكرة وحدة', d=0.3, wash_d=0.25, pop=True)
    a.crowd((-840, -700, -560), g + 14, 330, 'الناس في الشارع', dt=-0.25, poses=lambda i: [(None, ('walk', 'stand', 'wave')[i])])
    a.ticks(-345, 140, 'الناس في الشارع', r=40, n=5, a0=150, a1=230, l=36)

    # nothing at all
    a = c[3]
    a.shot('ما كان عنده متابعين', 0, 0, 1.0, 0.4, d=0.95)
    for i, (x, cue, t, art, s, ax, ay) in enumerate((
            (660, 'ما كان عنده متابعين', 'متابعين', D.peoplegrid(6, 3), 0.86, -112, -130), (220, 'ولا معارف في الإعلام', 'معارف في الإعلام', D.tv(230, 170), 1.0, -115, -130),
            (-220, 'ولا خبرة تذكر', 'خبرة في التصوير', D.camera(), 1.0, -105, -125), (-660, 'ولا شي حتى', 'ولا شي', None, 1, 0, 0))):
        a.card(x, 10, 410, 440, cue, dt=-0.05, d=0.35)
        if art:
            a.draw(art, x + ax, ay, cue, dt=0.1, d=0.4, s=s, wash_d=0.3, z=4)
            a.cross(x, -40, 280, 220, cue, dt=0.45)
        else:
            a.text('0', x, -70, 260, cue, dt=0.1, d=0.3, c=CORAL, halo=False)
        a.text(t, x, 150, 50 if len(t) > 9 else 72, cue, dt=0.15, d=0.4, halo=False)

    # what most photographers do
    a = c[4]
    a.shot('وش لو سوّى', 0, 0, 1.06, -0.4, d=0.95)
    a.ground(-880, 880, g, 'وش لو سوّى')
    a.text('وش لو؟', -30, -230, 140, 'وش لو سوّى', d=0.35, mark='وش لو؟', until='يصوّر الشخص', until_dt=-0.1)
    a.person(-420, g + 22, 420, 'اللي يسويه أغلب', poses=[(None, 'stand'), ('يصوّر الشخص', 'wave'), ('ويمشي،', 'look')], **passer)
    a.person(330, g + 22, 420, 'أغلب المصورين', dt=0.1, flip=True, poses=[(None, 'hold')], until='ويمشي،', until_dt=0.1, tone=None, c=GREY)
    a.draw(D.camera(), 120, 90, 'أغلب المصورين', dt=0.25, d=0.35, s=0.72, wash_d=0.25, z=6, until='ويمشي،', until_dt=0.1)
    a.ticks(110, 145, 'يصوّر الشخص', r=44, n=7, a0=130, a1=240, l=50, until='ويمشي،')
    a.person(330, g + 22, 420, 'ويمشي،', dt=0.1, c=GREY, poses=[(None, 'walk'), ('ويمشي،', 'walk', 330, 0.12)])

    # a nice picture, scrolled past and forgotten
    a = c[5]
    a.shot('صورة حلوة', 0, 0, 1.06, 0.5, d=0.9)
    a.draw(D.phone(420, 780), -210, -400, 'صورة حلوة', dt=-0.2, d=0.5, wash_d=0.4, z=3)
    up = dict(moves=[dict(cue='والناس يمررونها', y=-300, a=0, d=0.45)])
    a.draw(D.post(340, 330), -170, -300, 'صورة حلوة', dt=0.05, d=0.3, wash_d=0.25, z=4, **up)
    for i, (x, w, h, col) in enumerate(((-150, 74, 220, TEAL), (-66, 60, 160, SAND), (88, 66, 250, DUSK))):
        a.draw(D.tower(w, h, col, 4, 2), x, 26, 'صورة حلوة', dt=0.15 + 0.06 * i, d=0.25, wash_d=0.2, z=5, quiet=True, **up)
    a.person(34, 28, 170, 'صورة حلوة', dt=0.3, z=6, poses=[(None, 'wave')], **passer, **up)
    a.text('شارع في نيويورك', 0, 100, 50, 'وتعليق', d=0.6, font='note', halo=False, z=6, **up)
    feed = ((D.house(), 0.62, 78, 134, (236, 222, 196)), (D.plant(1), 1.3, 0, 290, (214, 228, 206)), (D.bicycle(), 0.62, 34, 262, (230, 214, 216)))
    for i, (art, s, dx, dy, col) in enumerate(feed):
        t = 0.38 + 0.44 * i
        fx = dict(moves=[dict(cue='والناس يمررونها', dt=t + 0.36, y=-300, a=0, d=0.4)]) if i < 2 else {}
        a.draw(D.post(340, 330, col), -170, -300, 'والناس يمررونها', dt=t, d=0.15, wash_d=0.15, z=4, sound='paper', **fx)
        a.draw(art, -170 + (dx if i != 1 else 170), -300 + dy, 'والناس يمررونها', dt=t + 0.04, d=0.2, s=s, wash_d=0.15, z=5, quiet=True, **fx)
    a.draw(D.thin_arrow([(0, 180), (-10, 90), (0, 0)]), 280, -120, 'والناس يمررونها', d=0.4)
    a.crowd((-760, -600, 600, 760), g + 12, 330, 'والناس يمررونها', dt=-0.1, poses=lambda i: [(None, 'look'), ('وينسون.', 'walk', -90 if i < 2 else 90, 0.0)])
    a.text('نسوها', -560, -150, 110, 'وينسون.', d=0.35, c=CORAL)

    # not Brandon: he stops them and asks first
    a = c[6]
    a.shot('براندون لأ، ما', 0, 0, 1.08, -0.4, d=0.9)
    a.ground(-860, 860, g, 'براندون لأ، ما')
    a.person(330, g + 22, 420, 'براندون لأ، ما', flip=True, poses=[(None, 'hands'), ('براندون صار', 'wave'), ('ويستأذنه', 'ask')], **br)
    a.text('لأ', -240, -120, 260, 'لأ، ما سوّى', d=0.3, c=CORAL, until='براندون صار', until_dt=-0.1)
    a.person(-520, g + 22, 420, 'براندون صار', dt=-0.1, poses=[(None, 'walk'), ('يوقّف الشخص', 'walk', 180, -0.1), ('ويستأذنه', 'look', 180)], **passer)
    a.line('ممكن أصوّرك؟', 330, -8, 'ويستأذنه', 84, 'left', c=ASK)

    # his life, then his answer, down to what he has told no one
    a = c[7]
    a.shot('ويسأله عن حياته', 0, -10, 1.04, 0.4, d=0.95)
    a.person(560, 300, 380, 'ويسأله عن حياته', flip=True, poses=[(None, 'ask'), ('يسأله عن جوابه', 'point')], until='لين يوصل', until_dt=0.35, **br)
    a.person(-560, 300, 380, 'ويسأله عن حياته', dt=0.1, poses=[(None, 'look'), ('وإذا جاوبه', 'talk'), ('لين يوصل', 'hands')], **passer)
    a.says('وحياتك؟', 270, -230, 400, 160, 'عن حياته', 88, 'right', ASK, pop=True)
    a.bubble(-270, -120, 360, 160, 'وإذا جاوبه', 'left')
    a.draw(D.lines_of_talk(230, 2), -385, -146, 'وإذا جاوبه', dt=0.15, d=0.3, z=5, sound='none')
    a.q(150, 30, 'يسأله عن جوابه', 0.95, tail='right')
    a.draw(D.thin_arrow([(0, 0), (90, 30), (150, 96)]), -100, -60, 'يسأله عن جوابه', dt=0.25, d=0.25)
    a.shot('لين يوصل', 0, 420, 1.0, -0.4, d=1.1)
    for i, (x, y) in enumerate(((-90, 150), (90, 270), (-60, 390))):
        if i % 2:
            a.q(x, y, 'لين يوصل', 0.72, dt=0.16 * i, tail='right')
        else:
            a.bubble(x, y, 190, 110, 'لين يوصل', 'left', dt=0.16 * i, d=0.25)
            a.draw(D.lines_of_talk(110, 2), x - 55, y - 18, 'لين يوصل', dt=0.16 * i + 0.1, d=0.2, z=5, sound='none')
    a.draw(D.light(300, 260), -150, 500, 'لشي ما قاله', d=0, wash_d=0.6, z=1, sound='none')
    a.draw(D.heart(112), 0, 640, 'لشي ما قاله', dt=-0.05, d=0.45, wash_d=0.35, z=3, pop=True)
    a.draw(D.lock(), -46, 560, 'لشي ما قاله', dt=0.15, d=0.3, s=0.72, wash_d=0.25, z=5, until='لأحد من قبل', until_dt=0.35)
    a.text('ما قاله لأحد', 0, 830, 104, 'ما قاله لأحد', d=0.7, mark='لأحد')

    # his own words under his picture
    a = c[8]
    a.shot('وبعدين يحط', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g + 20, 'وبعدين يحط')
    a.draw(D.box(560, 720, CREAM), -430, -400, 'وبعدين يحط', dt=-0.1, d=0.45, wash_d=0.35, z=2)
    a.draw(D.post(500, 380, (206, 222, 226)), -400, -370, 'وبعدين يحط', dt=0.1, d=0.35, wash_d=0.3, z=3)
    a.person(-150, 6, 310, 'وبعدين يحط', dt=0.3, z=5, poses=[(None, 'stand'), ('الشخص نفسه', 'talk')], **passer)
    a.text('«', 96, 70, 110, 'كلام الشخص', d=0.12, c=CORAL, halo=False)
    a.draw(D.lines_of_talk(400, 4), -350, 70, 'كلام الشخص', d=0.9, z=5)
    a.text('»', -392, 190, 110, 'تحت صورته', d=0.12, c=CORAL, halo=False)
    a.person(560, g + 40, 420, 'وبعدين يحط', dt=0.1, flip=True, poses=[(None, 'hold'), ('كلام الشخص', 'point')], **br)
    a.text('كلامه هو', 440, -150, 100, 'نفسه تحت', d=0.4, mark='هو')

    # Humans of New York
    a = c[9]
    a.shot('وصفحته اللي', 0, 0, 1.12, -0.4, d=0.95)
    for i in range(5):
        x = 460 - 230 * i
        a.draw(D.polaroid(170, 200, ((206, 222, 226), (232, 214, 196), (214, 226, 206), (226, 210, 216), (212, 212, 230))[i]), x - 85, 60, 'وصفحته اللي', dt=0.13 * i - 0.05, d=0.22, wash_d=0.2, sound='paper', until='صار يتابعها', until_dt=0.1)
        a.person(x, 196, 104, 'وصفحته اللي', dt=0.13 * i + 0.1, d=0.25, z=5, c=(TEAL, OCHRE, GREEN, ROSE, DUSK)[i], poses=[(None, ('stand', 'wave', 'hands', 'look', 'cheer')[i])], until='صار يتابعها', until_dt=0.1)
    a.names('هيومنز أوف نيويورك', 'Humans of New York', 0, -200, 'هيومنز أوف', 'نيويورك» صار', size=116)
    a.shot('صار يتابعها', 0, 60, 0.96, 0.4, d=1.0)
    a.draw(D.peoplegrid(38, 5), -850, 100, 'صار يتابعها', d=1.2, wash_d=0.9)
    a.text('ملايين', 0, 500, 150, 'الملايين.', dt=-0.1, d=0.4, c=CORAL)

    # the book, first on the list
    a = c[10]
    a.shot('وفي ألفين وثلاثطعش', 0, 0, 1.04, 0.4, d=0.95)
    a.blob(330, 20, 860, 800, DUSK, 0.24, 'وفي ألفين وثلاثطعش')
    a.text('2013', -470, -300, 150, 'وفي ألفين وثلاثطعش', d=0.4, c=CORAL)
    a.draw(D.closedbook(360, 470, DUSK), 150, -230, 'طلع كتابه', d=0.5, wash_d=0.4)
    a.draw(D.box(276, 270, CREAM, 10), 206, -214, 'طلع كتابه', dt=0.15, d=0.3, wash_d=0.25, z=4)
    a.text('هيومنز\nأوف\nنيويورك', 344, -80, 62, 'طلع كتابه', dt=0.3, d=0.5, halo=False, z=6)
    a.card(-470, 110, 700, 500, 'في قائمة نيويورك', dt=-0.3, d=0.45)
    a.text('نيويورك تايمز', -470, -70, 70, 'في قائمة نيويورك', d=0.45, halo=False)
    a.text('New York Times', -470, 10, 48, 'في قائمة نيويورك', dt=0.35, d=0.4, font='latin', en=True, halo=False)
    for i in range(3):
        a.text(str(i + 1), -220, 104 + 88 * i, 66, 'في قائمة نيويورك', dt=0.35 + 0.1 * i, d=0.12, halo=False, c=CORAL if i == 0 else INK)
        a.draw(D.lines_of_talk(400 - 60 * i, 1), -680 + 60 * i, 98 + 88 * i, 'في قائمة نيويورك', dt=0.4 + 0.1 * i, d=0.2, z=5, sound='none')
    a.draw(D.medal(54), 520, 210, 'المركز الأول', d=0.35, wash_d=0.25, z=6, pop=True)
    a.text('1', 520, 206, 60, 'المركز الأول', dt=0.2, d=0.1, halo=False, z=7)
    a.ring(-440, 100, 620, 104, 'الأكثر مبيعًا', dt=0.0)
    a.text('الأكثر مبيعًا', -470, 440, 80, 'الأكثر مبيعًا', d=0.5, font='note')

    # a confession
    a = c[11]
    a.shot('وأنا أعترف لك', 240, 0, 1.18, -0.5, d=0.95)
    a.ground(-880, 880, g, 'وأنا أعترف لك')
    a.person(300, g + 22, 420, 'وأنا أعترف لك', flip=True, poses=[(None, 'hands'), ('وقفني في الشارع', 'look'), ('أول شي بيجي', 'think'), ('وش يبي ذا', 'shrug')], **me)
    a.text('أعترف لك…', 300, -190, 110, 'أعترف لك', d=0.5, font='note', until='لو واحد وقفني')
    a.shot('لو واحد وقفني', -60, 0, 1.0, 0.4, d=0.9)
    a.person(-560, g + 22, 420, 'لو واحد وقفني', poses=[(None, 'wave'), ('وسألني عن', 'ask')], **br)
    a.says('وحياتك؟', -290, -130, 380, 156, 'وسألني عن', 84, 'left', ASK, pop=True)
    a.draw(D.cloud(560, 230, None, 'left'), 60, -330, 'أول شي بيجي', d=0.6, wash_d=0.4, z=4)
    a.text('وش يبي ذا؟', 340, -212, 92, 'وش يبي ذا', d=0.4, halo=False, z=6)

    # the opposite happened: people like to be asked something real
    a = c[12]
    a.shot('بس اللي صار', 0, 0, 1.08, 0.5, d=0.95)
    a.text('اللي صار…', 10, -270, 92, 'بس اللي صار', dt=0.1, d=0.5, font='note')
    a.draw(D.uturn(520, 220), -240, 40, 'كان عكس', dt=-0.2, d=0.55)
    a.text('العكس', 10, 160, 150, 'كان عكس', d=0.35, mark='العكس')
    b = c[13]
    b.shot('الناس يحبون', 0, 0, 1.04, -0.4, d=0.95)
    b.ground(-900, 900, g, 'الناس يحبون')
    b.person(0, g + 22, 430, 'الناس يحبون', poses=[(None, 'ask')], **br)
    b.line('شي حقيقي؟', 0, -18, 'عن شي حقيقي', 88, 'left', c=ASK)
    for i, x in enumerate((-780, -560, 480, 700)):
        b.person(x, g + 16, 350, 'الناس يحبون', dt=0.1 + 0.08 * i, c=(TEAL, OCHRE, ROSE, BLUE)[i], poses=[(None, 'look'), ('عن شي حقيقي', 'cheer')])
        b.draw(D.heart(34), x, -100, 'عن شي حقيقي', dt=0.1 + 0.12 * i, d=0.2, wash_d=0.2, pop=True)

    # and we are afraid to
    a = c[14]
    a.shot('وإحنا نخاف نسأل', 0, 0, 1.12, 0.4, d=0.95)
    a.ground(-820, 820, g, 'وإحنا نخاف نسأل')
    a.person(-250, g + 22, 420, 'وإحنا نخاف نسأل', c=YOU, poses=[(None, 'sad'), ('ونحسبها بتكون', 'think')])
    a.person(560, g + 22, 420, 'وإحنا نخاف نسأل', dt=0.1, tone=PALE, flip=True, poses=[(None, 'stand')])
    a.q(-60, -90, 'نخاف نسأل', 0.95, tail='left')
    a.draw(D.lock(), -52, -70, 'نخاف نسأل', dt=0.35, d=0.25, s=0.66, wash_d=0.2, z=9, pop=True)
    a.text('محرجة؟', 330, -260, 124, 'بتكون محرجة', d=0.4, c=CORAL)

    # the study of 2021
    a = c[15]
    a.shot('في ألفين وواحد وعشرين', 380, 0, 1.12, -0.4, d=0.95)
    a.study(440, -30, '2021', 'جامعة شيكاغو', 'University of Chicago', 'في ألفين وواحد وعشرين', 'من جامعة شيكاغو', w=760, h=390)
    a.shot('سووا اثنعش تجربة', -60, 0, 0.98, 0.4, d=0.95)
    a.text('12', -170, -300, 150, 'سووا اثنعش تجربة', d=0.25, c=CORAL)
    a.text('تجربة', -390, -290, 80, 'سووا اثنعش تجربة', dt=0.3, d=0.25, font='note')
    a.draw(D.peoplegrid(18, 4), -930, -130, 'على أكثر من ألف', d=0.9, wash_d=0.6)
    a.text('+1,800', -520, 250, 150, 'ألف وثمانمية شخص', dt=-0.1, d=0.8, en=True, c=CORAL)
    a.text('أغلبهم غرباء', -520, 390, 84, 'أغلبهم غرباء', d=0.5, font='note', mark='غرباء')

    # small talk, and the talk under the water
    a = c[16]
    a.shot('بعضهم تكلموا', 0, -150, 1.14, 0.4, d=0.95)
    a.draw(D.iceberg(), -330, 20, 'بعضهم تكلموا', dt=-0.1, d=0.9, s=1.10, wash_d=0.7)
    a.text('كلام سطحي', -470, -290, 96, 'كلام سطحي', d=0.5)
    a.draw(D.weather(), 250, -370, 'عن الطقس', d=0.4, s=1.1, wash_d=0.3, until='وبعضهم أسئلة', until_dt=0.1)
    a.says('الجو حر اليوم', 430, -110, 480, 130, 'عن الطقس مثلًا', 66, 'left', dt=0.25)
    a.shot('وبعضهم أسئلة', 0, 80, 0.98, -0.3, d=0.95)
    a.text('أسئلة أعمق', 560, 330, 104, 'أسئلة أعمق', d=0.5, mark='أعمق')
    for i, (x, y) in enumerate(((-620, 190), (-480, 370), (-700, 480))):
        a.q(x, y, 'أسئلة أعمق', 0.8, dt=0.14 * i + 0.1, tail='right')
    a.text('عن حياتهم', 560, 450, 80, 'عن حياتهم.', d=0.35, font='note')

    # less awkward, and nicer than they thought (heights show the direction only)
    a = c[17]
    a.shot('واللي صار إن', 0, 0, 1.0, 0.4, d=0.95)
    for x, title, cue, h0, h1, col0, col1 in ((470, 'الإحراج', 'كانت أقل إحراج', 330, 130, CORAL, GREEN), (-470, 'المتعة', 'وأمتع من اللي', 150, 350, GREY, GREEN)):
        a.card(x, 10, 780, 720, 'واللي صار إن' if x > 0 else cue, dt=0 if x > 0 else -0.25, d=0.45)
        a.text(title, x, -270, 96, cue, dt=-0.2, d=0.35, halo=False)
        a.draw(D.box(170, h0, col0), x + 70, 230 - h0, cue, d=0.4, wash_d=0.4, grow='up', z=4)
        a.draw(D.box(170, h1, col1), x - 240, 230 - h1, cue, dt=0.3, d=0.5, wash_d=0.5, grow='up', z=4)
        a.text('توقعوا', x + 155, 296, 60, cue, dt=0.1, d=0.25, font='note', halo=False)
        a.text('اللي صار', x - 155, 296, 60, cue, dt=0.4, d=0.3, font='note', halo=False)
    e = Cell(p, c[17].x, c[17].y + 1560)
    e.shot('والناس كانوا يستقلّون', 0, 0, 1.06, -0.4, d=1.0)
    e.ground(-880, 880, g, 'والناس كانوا يستقلّون')
    e.person(420, g + 22, 420, 'والناس كانوا يستقلّون', c=YOU, flip=True, poses=[(None, 'think'), ('مهتم يعرف', 'cheer')])
    e.person(-380, g + 22, 420, 'والناس كانوا يستقلّون', dt=0.1, c=TEAL, poses=[(None, 'stand'), ('مهتم يعرف', 'hands')])
    e.draw(D.cloud(360, 210, None, 'left'), 230, -330, 'يستقلّون قد إيش', d=0.45, wash_d=0.3)
    e.draw(D.heart(24), 410, -232, 'يستقلّون قد إيش', dt=0.3, d=0.2, wash_d=0.2, z=6)
    e.text('حسبته كذا', 60, -230, 60, 'يستقلّون قد إيش', dt=0.4, d=0.35, font='note')
    e.draw(D.heart(118), -380, -190, 'مهتم يعرف', d=0.4, wash_d=0.35, pop=True)
    e.text('مهتم فيك\nأكثر مما تحسب', 40, 170, 74, 'مهتم يعرف', dt=0.25, d=0.8, mark='أكثر')
    # the fear is small, its shadow is big
    f = Cell(p, e.x - 2300, e.y)
    f.shot('يعني الإحراج', -40, 0, 1.04, 0.4, d=0.95)
    f.ground(-900, 900, g, 'يعني الإحراج')
    f.draw(D.monster(620, 640), -760, g, 'يعني الإحراج', dt=0.0, d=0, wash_d=0.9, z=1, sound='brush')
    f.text('الإحراج', -450, -330, 96, 'يعني الإحراج', dt=0.35, d=0.4, c=CORAL)
    f.shot('غالبًا أصغر', 300, 120, 1.5, -0.5, d=0.9)
    f.draw(D.mouse(), 260, g + 2, 'غالبًا أصغر', dt=-0.15, d=0.4, wash_d=0.3, z=4)
    f.draw(D.lens(128), 372, 342, 'أصغر بكثير', dt=0.0, d=0.35, wash_d=0.3, z=6)
    f.text('أصغر بكثير', 350, 90, 96, 'أصغر بكثير', d=0.45, mark='أصغر')
    return p


def door5():
    p = Page('door5', 8)
    c = cells(p, 21)
    g = 390
    wi, ov, sage = dict(c=WILBUR, tie=True), dict(c=ORVILLE, tie=True), dict(c=DUSK, tie=True)

    # the bicycle shop
    a = c[0]
    a.shot(None, 250, 0, 1.08, 0.4)
    a.ground(-930, 930, g, None, dt=-0.2)
    a.door(560, -110, 250, 500, DUSK, [dict(cue='والباب الخامس', dt=0.1, to=1, d=0.7)], number=5, dt=-0.4, d=0.6)
    a.draw(D.bikeshop(), -500, g, 'والباب الخامس', dt=0.1, d=0.9, wash_d=0.6)
    a.text('دراجات', -120, g - 344, 78, 'محل الدراجات', d=0.4, halo=False)

    # America, 1899: two brothers
    a = c[1]
    a.shot('في ألف وثمانمية وتسعة', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'في ألف وثمانمية وتسعة')
    a.text('1899', 0, -310, 170, 'في ألف وثمانمية وتسعة', dt=0.2, d=0.8, c=CORAL)
    a.text('أمريكا', 0, -180, 74, 'في أمريكا،', d=0.3, font='note')
    a.person(420, g + 22, 420, 'كان فيه أخوين', flip=True, poses=[(None, 'stand'), ('ويلبر وأورفيل', 'wave')], **wi)
    a.person(-420, g + 22, 420, 'كان فيه أخوين', dt=0.15, poses=[(None, 'stand'), ('وأورفيل رايت', 'wave')], **ov)
    a.names('ويلبر', 'Wilbur', 640, -160, 'ويلبر وأورفيل', size=92, en_dt=0.25)
    a.names('أورفيل', 'Orville', -640, -160, 'وأورفيل رايت', size=92, en_dt=0.25)
    a.names('رايت', 'Wright', 0, 60, 'رايت، عندهم', dt=-0.2, en_dt=0.1, size=130, mark='رايت')

    # they sell bicycles and mend them
    a = c[2]
    a.shot('عندهم محل صغير', 0, 0, 1.04, 0.4, d=0.95)
    a.ground(-900, 900, g, 'عندهم محل صغير')
    a.person(120, g + 22, 410, 'عندهم محل صغير', poses=[(None, 'wave'), ('يبيعون الدراجات', 'point')], **wi)
    a.draw(D.bicycle(), 300, g, 'يبيعون الدراجات', dt=-0.2, d=0.6, s=1.05, wash_d=0.45)
    a.draw(D.pricetag(190, 90), 600, -60, 'يبيعون الدراجات', dt=0.3, d=0.3, wash_d=0.2, z=6)
    a.text('للبيع', 712, -18, 56, 'يبيعون الدراجات', dt=0.45, d=0.2, halo=False, z=7)
    a.person(-140, g + 22, 410, 'ويصلّحونها', dt=-0.2, flip=True, poses=[(None, 'hold')], **ov)
    a.draw(D.bicycle(), -800, g, 'ويصلّحونها', dt=-0.15, d=0.5, s=1.05, wash_d=0.4)
    a.draw(D.wrench(), -330, 40, 'ويصلّحونها', d=0.3, s=1.1, wash_d=0.25, z=6, pop=True)

    # no degrees, no contacts, a strange dream
    a = c[3]
    a.shot('ما عندهم شهادات', 0, 0, 1.08, -0.4, d=0.95)
    a.draw(D.diploma(), 180, -190, 'ما عندهم شهادات', dt=-0.1, d=0.45, s=1.4, wash_d=0.35)
    a.cross(410, -20, 440, 310, 'شهادات جامعية', dt=0.25)
    a.text('شهادات', 410, 240, 84, 'شهادات جامعية', d=0.35, font='note')
    a.crowd((-560, -410, -260), 170, 330, 'ولا معارف في العلم', dt=-0.1, poses=[(None, 'think')], tie=True)
    a.cross(-410, 10, 440, 310, 'ولا معارف في العلم', dt=0.4)
    a.text('معارف في العلم', -410, 240, 84, 'ولا معارف في العلم', dt=0.1, d=0.5, font='note')
    a = c[4]
    a.shot('وكان عندهم حلم', 0, 0, 1.04, 0.4, d=0.95)
    a.ground(-900, 900, g, 'وكان عندهم حلم')
    a.person(-30, g + 22, 400, 'وكان عندهم حلم', poses=[(None, 'think'), ('يبون يطيرون', 'cheer')], **wi)
    a.person(-270, g + 22, 400, 'وكان عندهم حلم', dt=0.1, flip=True, poses=[(None, 'think'), ('يبون يطيرون', 'cheer')], **ov)
    a.draw(D.cloud(900, 330, None, None), -620, -390, 'حلم غريب', d=0.7, wash_d=0.5, z=2)
    a.draw(D.flyer(), -170, -230, 'يبون يطيرون', dt=-0.45, d=0.6, s=0.62, wash_d=0.45, z=4)
    a.text('حلم غريب', 560, -60, 104, 'حلم غريب', dt=0.1, d=0.5, mark='غريب')

    # what was known then: little, and scattered
    a = c[5]
    a.shot('والمعلومات عن الطيران', 0, 0, 1.0, -0.4, d=0.9, dt=0.3)
    spots = ((620, -170, 150, 190, 0.0), (-800, -330, 130, 170, 0.0), (560, 200, 130, 160, 0.0), (-620, 190, 150, 190, 0.0), (-120, -380, 120, 150, 0.0))
    for i, (x, y, w, h, _) in enumerate(spots):
        a.draw(D.sheet(w, h, 4), x, y, 'والمعلومات عن الطيران' if i < 3 else 'كانت قليلة', dt=0.22 * (i if i < 3 else i - 3), d=0.3, wash_d=0.25)
    a.text('قليلة', 0, -50, 140, 'كانت قليلة', d=0.35)
    for i, (x0, y0, x1, y1) in enumerate(((90, 40, 560, 230), (-130, 40, -480, 220), (120, -110, 600, -110), (-150, -120, -660, -220))):
        a.draw(D.thin_arrow([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 - 24), (x1, y1)]), 0, 0, 'وكل شي في مكان', dt=0.12 * i, d=0.2, sound='pencil')
    a.text('كل شي في مكان', 0, 90, 72, 'وكل شي في مكان', dt=0.1, d=0.5, font='note')

    # who are we to write to scientists?
    a = c[6]
    a.shot('وش لو قالوا', 0, 0, 1.06, 0.5, d=0.95)
    a.ground(-880, 880, g, 'وش لو قالوا')
    a.person(620, g + 22, 400, 'وش لو قالوا', flip=True, poses=[(None, 'think'), ('إحنا مين', 'shrug')], **wi)
    a.person(400, g + 22, 400, 'وش لو قالوا', dt=0.1, flip=True, poses=[(None, 'think'), ('إحنا مين', 'shrug'), ('بيضحكون', 'sad')], **ov)
    a.text('وش لو؟', -60, -230, 140, 'وش لو قالوا', dt=0.1, d=0.35, mark='وش لو؟', until='إحنا مين')
    a.line('إحنا مين؟', 400, -10, 'إحنا مين', 96, 'left')
    for i, x in enumerate((-760, -590, -420)):
        a.person(x, g + 14, 350, 'نكتب لعلماء', dt=0.08 * i - 0.1, tone=PALE, tie=True, poses=[(None, 'stand'), ('بيضحكون', 'cheer')])
    a.text('هههههه', -590, -70, 110, 'بيضحكون', d=0.5, c=CORAL)

    # years alone, repeating the mistakes of others
    a = c[7]
    a.shot('كان بيجربون', 0, 0, 1.0, -0.4, d=0.95)
    a.ground(-930, 930, g, 'كان بيجربون')
    for i in range(4):
        a.draw(D.calendar(170, 150), 660 - 210 * i, -400 + 130, 'لحالهم سنين', dt=0.13 * i - 0.1, d=0.25, wash_d=0.2)
    a.text('سنين', -330, -200, 120, 'سنين، ويعيدون', dt=-0.3, d=0.3)
    for i, x in enumerate((560, 60, -440)):
        a.draw(D.flyer(), x, 80, 'لحالهم سنين' if i == 0 else 'ويعيدون أخطاء', dt=(0, 0, 0.35)[i], d=0.35, s=0.36, wash_d=0.25, z=4, moves=[dict(cue='لحالهم سنين' if i == 0 else 'ويعيدون أخطاء', dt=(0.55, 0.4, 0.75)[i], x=-70, y=196, r=-24, d=0.35)])
        a.cross(x - 60, 270, 220, 150, 'لحالهم سنين' if i == 0 else 'ويعيدون أخطاء', dt=(0.95, 0.75, 1.1)[i], d=0.22)
    a.text('نفس الخطأ', -30, 452, 72, 'أخطاء غيرهم', d=0.4, font='note', mark='نفس')

    # Wilbur writes a letter to the Smithsonian
    a = c[8]
    a.shot('بس ويلبر جلس', 380, 0, 1.12, 0.5, d=0.95)
    a.ground(-930, 930, g, 'بس ويلبر جلس')
    a.draw(D.meeting(560, 170), 240, 170, 'بس ويلبر جلس', d=0.45, wash_d=0.35, z=4)
    a.person(560, 336, 380, 'بس ويلبر جلس', dt=0.1, bust=True, z=2, flip=True, poses=[(None, 'sit'), ('وكتب رسالة', 'hold')], **wi)
    a.text('ويلبر', 640, -100, 66, 'بس ويلبر جلس', dt=0.35, d=0.25, font='note')
    a.draw(D.sheet(130, 160, 5), 330, 14, 'وكتب رسالة', d=0.5, wash_d=0.3, z=6, until='لمؤسسة سميثسونيان', until_dt=0.05)
    a.draw(D.pen(), 420, -20, 'وكتب رسالة', dt=0.1, d=0.25, s=0.8, wash_d=0.2, z=7, until='لمؤسسة سميثسونيان', until_dt=0.05)
    a.shot('لمؤسسة سميثسونيان', -160, 0, 0.98, -0.4, d=1.0)
    a.draw(D.letter(), 250, -40, 'لمؤسسة سميثسونيان', dt=0.05, d=0.2, s=0.5, wash_d=0.2, z=7, moves=[dict(cue='لمؤسسة سميثسونيان', dt=0.4, x=-210, y=-120, d=0.5), dict(cue='لمؤسسة سميثسونيان', dt=0.95, x=-520, y=20, d=0.5), dict(cue='سميثسونيان، من', dt=0.55, x=-830, y=330, s=0.5, a=0, d=0.6)])
    a.draw(D.institute(), -930, g - 480, 'لمؤسسة سميثسونيان', dt=-0.1, d=0.9, wash_d=0.7, z=2)
    a.names('سميثسونيان', 'Smithsonian', -120, -330, 'سميثسونيان، من', size=96, en_dt=0.3)
    for i in range(5):
        a.draw(D.star(24), -720 + 62 * i, -190, 'من أشهر المؤسسات', dt=0.1 * i, d=0.2, wash_d=0.18, pop=True)

    # a clear request
    a = c[9]
    a.shot('وطلبه كان جدًا', 0, 0, 1.04, 0.4, d=0.95)
    a.draw(D.sheet(920, 780, 0, title=False), -600, -360, 'وطلبه كان جدًا', dt=-0.1, d=0.55, wash_d=0.4, z=2)
    a.text('طلب واضح', -140, -255, 110, 'جدًا واضح', d=0.5, halo=False, mark='واضح')
    a.text('1', 230, -90, 100, 'أرسلوا لي', d=0.15, c=CORAL, halo=False)
    a.text('اللي نشرتوه عن الطيران', -190, -90, 74, 'أرسلوا لي', dt=0.15, d=1.2, halo=False)
    a.draw(D.flyer(), -170, 20, 'عن الطيران، وأسماء', dt=-0.2, d=0.4, s=0.26, wash_d=0.3, z=5)
    a.text('2', 230, 140, 100, 'وأسماء الكتب', d=0.15, c=CORAL, halo=False)
    a.text('كتب تنصحون فيها', -120, 140, 74, 'وأسماء الكتب', dt=0.15, d=0.9, halo=False)
    a.draw(D.bookrow(7, 3, 110), -290, 330, 'اللي تنصحون فيها', d=0.45, wash_d=0.3, z=5)
    a.person(640, g + 30, 420, 'وطلبه كان جدًا', dt=0.15, flip=True, poses=[(None, 'hold'), ('أرسلوا لي', 'point')], **wi)

    # the sentence the owner loves (Wilbur Wright to the Smithsonian, 30 May 1899)
    a = c[10]
    a.shot('وكتب فيها جملة', 0, 0, 1.10, -0.5, d=0.95)
    a.blob(0, -30, 1500, 760, TEAL, 0.24, 'وكتب فيها جملة')
    a.draw(D.heart(40), 0, -330, 'جملة أحبها', dt=0.1, d=0.3, wash_d=0.25, pop=True)
    a.text('«أنا متحمس…', 0, -170, 130, 'أنا متحمس', d=0.6)
    a.text('بس مو واحد عنده\nنظرية غريبة»', 0, 30, 100, 'بس مو واحد', d=1.4)
    a.text('ويلبر رايت · 1899', 0, 300, 64, 'نظرية غريبة', dt=0.2, d=0.6, font='note')

    # short, small, no flattery, no begging
    a = c[11]
    a.shot('لاحظ معي', 330, -20, 1.18, 0.5, d=0.9)
    a.draw(D.letter(), 180, -190, 'لاحظ معي', dt=-0.1, d=0.4, s=1.6, wash_d=0.3, z=3)
    a.draw(D.lens(130), 420, -30, 'لاحظ معي', dt=0.2, d=0.45, wash_d=0.3, z=5)
    a.shot('رسالة قصيرة', 0, 0, 1.0, -0.4, d=0.9)
    for i, (t, cue, ok) in enumerate((('رسالة قصيرة', 'رسالة قصيرة', 1), ('طلب صغير', 'وطلب صغير', 1), ('مدح زايد', 'وما فيه مدح', 0), ('ترجّي', 'ولا حتى ترجّي', 0))):
        y = -300 + 190 * i
        a.text(t, -420, y, 100, cue, d=0.45, c=INK if ok else (150, 138, 124))
        if ok:
            a.draw(D.seal(44), -46, y, cue, dt=0.3, d=0.3, wash_d=0.2, z=6)
        else:
            a.cross(-420, y + 4, 330, 90, cue, dt=0.35)

    # three weeks later
    a = c[12]
    a.shot('بعد قرابة ثلاث', 0, 0, 1.06, 0.4, d=0.95)
    a.draw(D.calendar(440, 400), 260, -330, 'بعد قرابة ثلاث', dt=-0.1, d=0.45, wash_d=0.35)
    for i in range(3):
        a.draw(D.tick(54, CORAL, 10), 620 - 0, -236 + 76 * i, 'ثلاث أسابيع', dt=0.16 * i - 0.1, d=0.15, z=6)
    a.text('3 أسابيع', 480, 170, 92, 'أسابيع جاه', dt=-0.15, d=0.4, font='note')
    a.draw(D.letter(), -640, -260, 'جاه الرد', dt=-0.05, d=0.35, s=1.2, wash_d=0.3, z=3, pop=True)
    a.text('الرد', -460, -330, 96, 'جاه الرد', dt=0.1, d=0.25, c=CORAL)
    a.draw(D.sheet(280, 340, 8), -330, -40, 'قائمة كتب', d=0.45, wash_d=0.35, z=5)
    a.draw(D.bookrow(6, 5, 190), -760, 310, 'كتب ومقالات', dt=0.1, d=0.45, wash_d=0.35, z=4)
    a.text('كتب ومقالات', -480, 400, 84, 'ومقالات.', dt=-0.2, d=0.45, font='note')

    # a year later: Octave Chanute
    a = c[13]
    a.shot('وبعدها بسنة', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'وبعدها بسنة')
    a.text('بعد سنة', 560, -230, 92, 'وبعدها بسنة', d=0.35, font='note')
    a.person(600, g + 22, 410, 'وبعدها بسنة', dt=0.1, flip=True, poses=[(None, 'hold'), ('عرّفه بنفسه', 'wave'), ('وطلب رأيه', 'ask')], **wi)
    a.person(-330, g + 22, 410, 'لمهندس مشهور', poses=[(None, 'stand'), ('عرّفه بنفسه', 'look')], **sage)
    a.names('أوكتاف شانوت', 'Octave Chanute', -380, -290, 'أوكتاف شانوت', 'شانوت، من', size=104)
    a.draw(D.star(42), -120, -10, 'من أكبر خبراء', d=0.25, wash_d=0.2, pop=True)
    a.text('خبير طيران', -640, 60, 66, 'خبراء الطيران', dt=-0.2, d=0.6, font='note')
    a.draw(D.letter(), 140, 60, 'عرّفه بنفسه', dt=-0.1, d=0.3, s=0.72, wash_d=0.25, z=6, moves=[dict(cue='عرّفه بنفسه', dt=0.45, x=-190, y=-20, d=0.7)])
    a.says('وش رأيك؟', 330, -90, 400, 150, 'وطلب رأيه', 80, 'right', ASK, pop=True)

    # four days, then years of letters
    a = c[14]
    a.shot('وشانوت رد', 0, 0, 1.04, 0.4, d=0.95)
    a.ground(-900, 900, g, 'وشانوت رد')
    a.person(620, g + 22, 410, 'وشانوت رد', flip=True, poses=[(None, 'stand'), ('برسالة مشجعة', 'cheer'), ('وصاروا يتراسلون', 'hold')], **wi)
    a.person(-620, g + 22, 410, 'وشانوت رد', dt=0.05, poses=[(None, 'hold'), ('برسالة مشجعة', 'point'), ('وصاروا يتراسلون', 'hold')], **sage)
    for i in range(4):
        a.card(250 - 170 * i, -290, 140, 140, 'بعد أربعة أيام', dt=0.13 * i - 0.1, d=0.2)
        a.text(str(i + 1), 250 - 170 * i, -294, 92, 'بعد أربعة أيام', dt=0.13 * i, d=0.12, halo=False, c=CORAL if i == 3 else INK)
    a.text('أيام', -430, -290, 80, 'أيام برسالة', dt=-0.1, d=0.2, font='note')
    a.draw(D.letter(), -440, 0, 'برسالة مشجعة', dt=-0.1, d=0.3, s=0.8, wash_d=0.25, z=6, until='وصاروا يتراسلون', moves=[dict(cue='برسالة مشجعة', dt=0.4, x=620, y=-40, d=0.7)])
    for i in range(5):
        go = 1 if i % 2 else -1
        a.draw(D.letter(), -110 if go > 0 else -20, -150 + 78 * i, 'وصاروا يتراسلون', dt=0.18 * i, d=0.15, s=0.34, wash_d=0.15, z=6, quiet=True, moves=[dict(cue='وصاروا يتراسلون', dt=0.18 * i + 0.1, x=go * 330, d=0.8)])
        a.draw(D.thin_arrow([(0, 0), (go * 60, -8), (go * 120, 0)]), go * 60, -116 + 78 * i, 'وصاروا يتراسلون', dt=0.18 * i + 0.1, d=0.2, sound='none')
    a.text('سنين', 0, 340, 100, 'يتراسلون سنين', dt=0.2, d=0.35, mark='سنين')

    # 1903
    a = c[15]
    a.shot('في ألف وتسعمية وثلاثة', 0, 0, 1.0, -0.4, d=1.0)
    a.draw(D.dunes(1900), -950, g, 'في ألف وتسعمية وثلاثة', dt=-0.2, d=0.7, wash_d=0.6, z=1)
    a.text('1903', -500, -290, 180, 'في ألف وتسعمية وثلاثة', dt=0.1, d=0.8, c=CORAL)
    a.draw(D.flyer(), 420, 250, 'طاروا الأخوين', dt=-0.7, d=0.7, s=0.82, wash_d=0.5, z=4, moves=[dict(cue='طاروا الأخوين', dt=0.15, x=-160, y=-190, r=4, d=1.6), dict(cue='وأول طيران', dt=0.3, x=-590, y=-260, r=1, d=2.4), dict(cue='اثنعش ثانية', dt=0.0, x=-800, y=-230, r=-2, d=2.0)])
    a.person(800, g + 8, 260, 'طاروا الأخوين', poses=[(None, 'wave'), ('وأول طيران', 'cheer')], flip=True, **wi)
    a.text('أول طيران بمحرك', 420, 60 - 330, 84, 'وأول طيران', d=0.8, font='note')
    a.spinning(640, 0, 96, 'فيها محرك', 'بس. طيب', 1)
    a.text('12', 420, -10, 180, 'اثنعش ثانية', d=0.5, count={'from': 0, 'to': 12}, c=CORAL)
    a.text('ثانية', 420, 120, 80, 'ثانية بس', d=0.25, font='note')

    # why it worked
    a = c[16]
    a.shot('طيب ليش نفع', 0, 0, 1.10, 0.5, d=0.95)
    a.text('ليش نفع؟', 60, -270, 140, 'ليش نفع', d=0.4, mark='نفع؟')
    a.draw(D.letter(), 180, -110, 'لأن طلبهم', d=0.4, s=1.5, wash_d=0.3, z=3)
    for i, (t, cue) in enumerate((('صغير', 'كان صغير'), ('واضح', 'وواضح، ويبيّن'), ('جادّ', 'إنهم جادين'))):
        a.draw(D.seal(38), -150, -90 + 135 * i, cue, dt=0.1, d=0.25, wash_d=0.2)
        a.text(t, -350, -90 + 135 * i, 104, cue, d=0.3)
    b = c[17]
    b.shot('وسهل على أي أحد', 0, 0, 1.08, -0.4, d=0.95)
    b.ground(-860, 860, g, 'وسهل على أي أحد')
    b.person(-300, g + 22, 420, 'وسهل على أي أحد', c=TEAL, poses=[(None, 'look'), ('حاضر، أبشر', 'cheer')])
    b.person(480, g + 22, 420, 'وسهل على أي أحد', dt=0.1, flip=True, poses=[(None, 'hold')], **wi)
    b.draw(D.letter(), 200, 60, 'وسهل على أي أحد', dt=0.25, d=0.3, s=0.6, wash_d=0.25, z=6)
    b.line('حاضر، أبشر', -300, -8, 'حاضر، أبشر', 104, 'right', pop=True)

    # the study of 2008
    a = c[18]
    a.shot('وفي ألفين وثمانية', 330, 0, 1.12, 0.4, d=0.95)
    a.study(400, -40, '2008', 'جامعة ستانفورد', 'Stanford University', 'وفي ألفين وثمانية', 'من جامعة ستانفورد', w=760, h=390)
    a.shot('خلوا ناس', -100, 0, 0.98, -0.4, d=0.95)
    a.ground(-930, 60, g, 'خلوا ناس')
    a.person(-160, g + 22, 370, 'خلوا ناس', c=YOU, flip=True, poses=[(None, 'ask')])
    a.crowd((-830, -690, -550), g + 14, 330, 'من غرباء', dt=-0.3, poses=[(None, 'look')])
    a.says('ممكن تساعدني؟', -420, -120, 520, 150, 'يطلبون مساعدة', 72, 'right', ASK)

    # how many will say yes? (heights show the direction; the number is theirs)
    a = c[19]
    a.shot('وقبلها سألوهم', 0, 0, 1.04, 0.4, d=0.95)
    a.text('كم واحد بيوافق؟', -90, -310, 104, 'كم واحد', d=0.7, mark='بيوافق؟')
    a.ground(-640, 640, 270, 'وقبلها سألوهم')
    a.draw(D.box(230, 210, GREY), 150, 60, 'بيوافق؟', dt=0.3, d=0.5, wash_d=0.5, grow='up', z=3)
    a.text('توقعوا', 265, 340, 78, 'بيوافق؟', dt=0.5, d=0.3, font='note')
    a.draw(D.box(230, 420, GREEN), -380, -150, 'أقل من الحقيقة', dt=0.2, d=0.6, wash_d=0.6, grow='up', z=3)
    a.text('الحقيقة', -265, 340, 78, 'أقل من الحقيقة', dt=0.4, d=0.35, font='note')
    a.text('أقل، لين 50% تقريبًا', 300, -150, 74, 'لين خمسين بالمية', d=0.7, c=CORAL)

    # more people say yes than you think
    a = c[20]
    a.shot('يعني اللي تخاف', 0, 0, 1.0, -0.4, d=0.95)
    a.ground(-930, 930, g, 'يعني اللي تخاف')
    a.person(720, g + 22, 410, 'يعني اللي تخاف', c=YOU, flip=True, poses=[(None, 'think'), ('يوافقون أكثر', 'cheer')])
    for i in range(7):
        x = 400 - 190 * i
        a.person(x, g + 14 + 8 * (i % 2), 340, 'يعني اللي تخاف', dt=0.1 + 0.06 * i, c=(TEAL, OCHRE, ROSE, BLUE, OLIVE, DUSK, GREEN)[i], poses=[(None, 'stand'), ('يوافقون أكثر', 'wave' if i != 3 else 'stand')])
        if i != 3:
            a.draw(D.tick(60, GREEN, 13), x - 30, -90, 'يوافقون أكثر', dt=0.12 * i, d=0.16)
    a.text('يوافقون أكثر مما تتوقع', -80, -260, 104, 'أكثر بكثير', dt=-0.2, d=0.9, mark='أكثر')

    # a company that sells aeroplanes
    e = Cell(p, c[20].x, c[20].y + 1560)
    e.shot('والأخوين رايت بعد', 0, 0, 1.04, 0.4, d=1.0)
    e.ground(-900, 900, g, 'والأخوين رايت بعد')
    e.draw(D.tower(340, 500, TEAL, 5, 4), 440, g, 'أسسوا شركة', dt=-0.5, d=0.7, wash_d=0.5)
    e.label('رايت', 610, -170, 'أسسوا شركة', 64)
    e.person(300, g + 22, 400, 'والأخوين رايت بعد', dt=0.1, poses=[(None, 'stand'), ('وصاروا يبيعون', 'cheer')], **wi)
    e.person(120, g + 22, 400, 'والأخوين رايت بعد', dt=0.2, flip=True, poses=[(None, 'stand'), ('وصاروا يبيعون', 'point')], **ov)
    for i, (x, y, s) in enumerate(((-420, -230, 0.62), (-520, 60, 0.70))):
        e.draw(D.flyer(), x, y, 'وصاروا يبيعون', dt=0.25 * i - 0.1, d=0.45, s=s, wash_d=0.35, z=3)
    e.draw(D.pricetag(230, 110), -240, 110, 'الطيارات.', dt=-0.1, d=0.3, wash_d=0.25, z=6)
    e.text('للبيع', -104, 162, 68, 'الطيارات.', dt=0.1, d=0.2, halo=False, z=7)
    return p


def pattern():
    p = Page('pattern', 9)
    c = cells(p, 6)
    g = 390

    # five doors, five people, one move
    a = c[0]
    a.shot(None, 0, 0, 1.0, 0.3)
    a.ground(-960, 960, g, None, dt=-0.3)
    xs = (735, 368, 0, -368, -735)
    who = (('كريس', 'كريس سأل بوب', 'طريقه؟', 'عن طريقه، ونوف', dict(c=CHRIS)), ('نوف', 'ونوف سألت', 'رأيها؟', 'عن رأيها', dict(c=NOUF, cloak=NOUF_S)), ('كارنيجي', 'وكارنيجي سأل', 'شغله؟', 'عن شغله', dict(c=CARNEGIE, tie=True)),
           ('براندون', 'وبراندون سأل', 'حياتهم؟', 'عن حياتهم', dict(c=BRANDON)), ('الأخوين رايت', 'والأخوين رايت سألوا', 'خبرتهم؟', 'عن اللي يعرفه', dict(c=WILBUR, tie=True)))
    for i, x in enumerate(xs):
        a.door(x + 78, 70, 160, 320, DOORS[i][1], [dict(cue='وش اللي يجمع', dt=0.13 * i, to=1, d=0.5)], dt=0.1 * i - 0.3, d=0.45)
        a.text(str(i + 1), x + 78, -8, 64, None, dt=0.1 * i, d=0.2, until=who[i][3], until_dt=-0.15)
    for i, (name, cue, t, t_cue, look) in enumerate(who):
        x = xs[i]
        a.person(x - 88, g + 18, 290, cue, poses=[(None, 'wave'), (t_cue, 'ask')], z=6, **look)
        a.text(name, x - (20 if i < 4 else 0), 442, 50, cue, dt=0.1, d=0.35, font='note')
        a.says(t, x - 40, -44, 268, 120, t_cue, 60, 'left', ASK, pop=True, z=6)
    a.shot('كريس سأل', 270, 30, 1.08, -0.3, d=0.9)
    a.shot('وكارنيجي سأل', 0, 30, 1.08, 0.3, d=1.0)
    a.shot('وبراندون سأل', -270, 30, 1.08, -0.3, d=1.0)
    a.shot('وكلهم سألوا', 0, -30, 0.98, 0.0, d=1.0)
    a.text('سألوا قبل ما يطلبون', -110, -300, 112, 'قبل ما يطلبون', dt=-0.25, d=0.8, mark='سألوا')

    # ask them about themselves and they talk, feel respected, and offer to help
    a = c[1]
    a.shot('لما تسأل الشخص', 0, 0, 1.08, -0.4, d=0.95)
    a.ground(-860, 860, g, 'لما تسأل الشخص')
    a.person(440, g + 22, 420, 'لما تسأل الشخص', c=YOU, flip=True, poses=[(None, 'ask'), ('بيتكلم،', 'look'), ('هو اللي يعرض', 'cheer')])
    a.person(-440, g + 22, 420, 'لما تسأل الشخص', dt=0.1, c=TEAL, poses=[(None, 'look'), ('بيتكلم،', 'talk'), ('إنك تحترمه', 'hands'), ('هو اللي يعرض', 'hold')])
    a.q(230, -90, 'عن نفسه أو', 1.2, tail='right')
    a.text('عن نفسه… عن خبرته', 0, -300, 84, 'عن نفسه أو', d=0.8, font='note', until='بيتكلم،')
    a.bubble(-210, -130, 380, 170, 'بيتكلم،', 'left', until='هو اللي يعرض')
    a.draw(D.lines_of_talk(250, 3), -335, -168, 'بيتكلم،', dt=0.1, d=0.5, z=5, sound='none', until='هو اللي يعرض')
    a.draw(D.heart(50), -440, -90, 'إنك تحترمه', dt=-0.1, d=0.3, wash_d=0.25, pop=True, until='هو اللي يعرض')
    a.text('احترام', -660, -90, 92, 'إنك تحترمه', d=0.35, mark='احترام', until='هو اللي يعرض')
    a.says('أساعدك؟', -200, -140, 420, 170, 'هو اللي يعرض', 96, 'left', pop=True)
    a.draw(D.gift(150, 130), -330, 110, 'عليك المساعدة', dt=-0.1, d=0.35, wash_d=0.25, z=6, pop=True)

    # the sentence to remember
    a = c[2]
    a.shot('والجملة اللي', 0, 0, 1.12, 0.4, d=0.95)
    a.blob(0, 0, 1560, 800, YELLOW, 0.26, 'والجملة اللي')
    a.draw(D.road([(800, 330), (330, 250), (-160, 340), (-760, 230)], 8), 0, 0, 'أبيك تتذكرها', dt=-0.2, d=0.9)
    a.text('اسأل عن طريقه', 0, -130, 168, 'اسأل عن طريقه', d=0.8, mark='طريقه')
    a.text('قبل ما تطلب منه الطريق', 0, 90, 112, 'قبل ما تطلب', d=1.1)

    # not every door opens
    a = c[3]
    a.shot('وما أقول لك', 0, 0, 1.06, -0.4, d=0.95)
    a.ground(-880, 880, g, 'وما أقول لك')
    a.person(660, g + 22, 420, 'وما أقول لك', c=YOU, flip=True, poses=[(None, 'hands'), ('السؤال يفتح', 'ask'), ('ما تنفتح', 'shrug')])
    a.q(470, -110, 'السؤال يفتح', 1.0, tail='right')
    a.door(150, -90, 230, 460, TEAL, [dict(cue='يفتح لك الباب', dt=0.0, to=1, d=0.6)], cue='وما أقول لك', dt=0.15, d=0.5)
    a.door(-420, -90, 230, 460, GREY, None, cue='فيه أبواب ما', dt=-0.2, d=0.5)
    a.draw(D.chain(6, 24), -540, 120, 'ما تنفتح', dt=-0.2, d=0.3, wash_d=0.2, z=7)
    a.draw(D.lock(), -478, 130, 'ما تنفتح', dt=0.0, d=0.3, s=0.9, wash_d=0.25, z=8, pop=True, sound='thud')
    a.text('مو كل باب ينفتح', -160, -300, 104, 'مهما سألت', dt=-0.3, d=0.7)

    # when it does not work: when it is an act
    a = c[4]
    a.shot('ومتى ما ينفع', 0, 0, 1.08, 0.5, d=0.95)
    a.text('متى ما ينفع؟', 0, -290, 124, 'ومتى ما ينفع', d=0.5, mark='ما ينفع')
    a.draw(D.mask(), 330, -130, 'السؤال تمثيل', dt=-0.2, d=0.5, s=1.5, wash_d=0.4)
    a.text('تمثيل', 470, 330, 108, 'تمثيل: تسأل', d=0.35, c=CORAL)
    a.person(-330, g + 22, 420, 'تسأل وأنت', c=YOU, poses=[(None, 'ask'), ('ما تسمع', 'look')])
    a.q(-130, -60, 'تسأل وأنت', 0.95, tail='left')
    a.draw(D.ear(190), -640, -80, 'ما تسمع', dt=-0.1, d=0.35, wash_d=0.3)
    a.cross(-580, 14, 230, 240, 'ما تسمع', dt=0.25)
    a = c[5]
    a.shot('أو تسأل عشان', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'أو تسأل عشان')
    a.person(560, g + 22, 420, 'أو تسأل عشان', c=YOU, flip=True, poses=[(None, 'ask'), ('على طلبك', 'talk')])
    a.q(420, -100, 'أو تسأل عشان', 0.8, tail='right', until='على طلبك')
    a.says('طلبي…', 330, -110, 380, 170, 'على طلبك', 104, 'right', pop=True)
    a.draw(D.stopwatch(), 0, 60, 'على طلبك بسرعة', dt=0.2, d=0.35, s=0.85, wash_d=0.3)
    a.crowd((-420, -600, -780), g + 14, 360, 'والناس يحسون', dt=-0.1, poses=[(None, 'look'), ('من أول دقيقة', 'shrug')])
    for i in range(3):
        a.draw(D.eye(130), -485 - 180 * i, -60, 'والناس يحسون', dt=0.12 * i + 0.1, d=0.3, wash_d=0.2)
    a.text('من أول دقيقة', -560, -220, 96, 'من أول دقيقة', d=0.6, mark='أول')
    return p


def practice():
    p = Page('practice', 10)
    c = cells(p, 10)
    g = 390
    writer, coord, owner, boss = dict(c=GREEN), dict(c=ROSE), dict(c=OLIVE), dict(c=NAVY, tie=True)

    # two messages from the same person
    a = c[0]
    a.shot(None, 0, 0, 1.12, 0.4)
    a.draw(D.phone(300, 560), 120, -280, None, dt=-0.2, d=0.6, wash_d=0.45, z=3)
    a.draw(D.letter(), 180, -90, 'للمواقف،', d=0.3, s=0.6, wash_d=0.25, z=5, pop=True)
    a.draw(D.eye(230), -560, -30, 'خلني أوريك', d=0.4, wash_d=0.35)
    a.text('رسالتين', -440, 150, 110, 'أوريك شي', dt=-0.1, d=0.4, mark='رسالتين')

    a = c[1]
    a.shot('هذي الرسالة', 490, 40, 1.18, -0.4, d=0.95)
    pa, pb = 475, -475
    a.draw(D.phone(520, 836), pa - 260, -368, 'هذي الرسالة', dt=-0.15, d=0.55, wash_d=0.45, z=2)
    a.text('لشخص سبقنا', pa, -278, 44, 'لشخص سبقنا', d=0.5, font='note', halo=False)
    a.draw(D.underline(400), pa - 200, -246, 'لشخص سبقنا', dt=0.3, d=0.25, z=3, sound='none')
    grey = (224, 218, 206)
    a.says('السلام عليكم\nأنا فلان', pa + 20, -150, 400, 156, 'السلام عليكم، أنا', 50, 'right', grey, d=0.8)
    a.says('أبي فرصة عندكم', pa + 10, 0, 430, 104, 'أبي فرصة عندكم', 48, 'right', grey)
    a.bubble(pa + 40, 130, 360, 120, 'هذا ملفي', 'right', grey)
    a.text('هذا ملفي', pa + 78, 124, 48, 'هذا ملفي', dt=0.05, d=0.3, halo=False)
    a.draw(D.sheet(62, 78, 3), pa - 110, 88, 'هذا ملفي', dt=0.2, d=0.2, wash_d=0.15, z=6)
    a.draw(D.dots(3, 44, 9), pa, 268, 'وش بيصير', d=0.4, z=5, sound='none', until='غالبًا ولا رد')
    a.text('ولا رد', pa, 300, 104, 'غالبًا ولا رد', dt=0.15, d=0.35, c=CORAL, halo=False)
    a.shot('الحين نفس', -490, 40, 1.18, 0.4, d=1.0)
    a.draw(D.phone(520, 836), pb - 260, -368, 'الحين نفس', dt=-0.1, d=0.5, wash_d=0.45, z=2)
    a.text('نفس الشخص', pb, -278, 44, 'نفس الشخص، بس', d=0.35, font='note', halo=False)
    a.draw(D.underline(400), pb - 200, -246, 'نفس الشخص، بس', dt=0.2, d=0.25, z=3, sound='none')
    a.says('السلام عليكم أستاذ', pb + 6, -176, 448, 100, 'السلام عليكم أستاذ', 46, 'right', (206, 226, 206), d=0.7)
    a.says('شفت لقاءك عن كذا', pb + 6, -52, 448, 100, 'شفت لقاءك', 46, 'right', (206, 226, 206), d=0.6)
    a.says('وعندي سؤال واحد:', pb + 6, 72, 448, 100, 'وعندي سؤال واحد', 46, 'right', (206, 226, 206), d=0.5)
    a.says('كيف بديت\nأول سنة؟', pb + 6, 236, 440, 176, 'كيف بديت أول', 64, 'right', ASK, d=0.8, pop=True)
    a.shot('لاحظ الفرق', 0, 40, 0.96, -0.2, d=1.0)
    a.text('الفرق', 0, -230, 104, 'الفرق،', d=0.3, mark='الفرق')
    a.text('بدون طلب', 0, -40, 78, 'ما طلبت منه', d=0.45, font='note')
    a.draw(D.thin_arrow([(150, 0), (0, 18), (-150, 0)]), 0, 70, 'سألته عن طريقه', dt=-0.1, d=0.3)
    a.text('سؤال عن\nطريقه', 0, 190, 80, 'سألته عن طريقه', d=0.6)

    # two situations for this week
    a = c[2]
    a.shot('وهذي موقفين', 0, 0, 1.08, 0.4, d=0.95)
    a.text('موقفين لهالأسبوع', -40, -300, 104, 'وهذي موقفين', d=0.6, mark='موقفين')
    for x, n, art, s, dx, dy, cue, dt in ((400, '1', D.pen(), 1.5, -100, -90, 'وهذي موقفين', 0.3), (-400, '2', D.clipboard(), 1.15, -92, -110, 'جربهم', 0.0)):
        a.card(x, 80, 560, 480, cue, dt=dt - 0.1, d=0.4)
        a.text(n, x + 190, -70, 120, cue, dt=dt + 0.1, d=0.15, c=CORAL, halo=False)
        a.draw(art, x + dx, 60 + dy, cue, dt=dt + 0.15, d=0.45, s=s, wash_d=0.35, z=5)

    # one: a writer walks into a big bookshop
    a = c[3]
    a.shot('الموقف الأول', 300, 0, 1.14, -0.4, d=0.95)
    a.ground(-930, 930, g, 'الموقف الأول')
    a.person(420, g + 22, 420, 'الموقف الأول', poses=[(None, 'wave'), ('عندك كتاب', 'hold'), ('ودخلت مكتبة', 'walk', -160)], flip=True, **writer)
    a.text('1', 690, -170, 150, 'الموقف الأول', dt=0.1, d=0.2, c=CORAL)
    a.text('كاتب', 420, -110, 108, 'أنت كاتب', dt=0.0, d=0.35, until='عندك كتاب')
    a.draw(D.closedbook(130, 170, GREEN), 200, 70, 'عندك كتاب', dt=-0.1, d=0.35, wash_d=0.3, z=6, moves=[dict(cue='ودخلت مكتبة', x=-160, d=0.45)])
    a.draw(D.bulb(56), 420, -140, 'أو فكرة كتاب', d=0.3, wash_d=0.25, pop=True, until='ودخلت مكتبة')
    a.shot('ودخلت مكتبة', -120, 0, 0.98, 0.4, d=1.0)
    a.draw(D.shelves(640, 620, 3), -900, g, 'ودخلت مكتبة', dt=-0.15, d=0.9, wash_d=0.7, z=1)
    a.label('مكتبة', -580, -330, 'مكتبة كبيرة', 72, dt=0.1)

    # the usual pitch
    a = c[4]
    a.shot('وش لو قلت', 0, 0, 1.06, -0.4, d=0.95)
    a.ground(-880, 880, g, 'وش لو قلت')
    a.person(520, g + 22, 420, 'وش لو قلت', dt=0.05, flip=True, poses=[(None, 'think'), ('عندي كتاب، تبون', 'hold'), ('وتنتهي القصة', 'sad')], **writer)
    a.draw(D.meeting(380, 170), -660, 200, 'لصاحب المكتبة', dt=-0.2, d=0.4, wash_d=0.35, z=4)
    a.person(-470, 366, 390, 'لصاحب المكتبة', bust=True, z=2, poses=[(None, 'sit'), ('غالبًا يقول', 'talk'), ('وتنتهي القصة', 'look')], **owner)
    a.text('وش لو؟', 20, -240, 130, 'وش لو قلت', d=0.35, mark='وش لو؟', until='عندي كتاب، تبون', until_dt=-0.05)
    a.says('عندي كتاب،\nتبون تبيعونه؟', 270, -170, 500, 240, 'عندي كتاب، تبون', 78, 'right', d=0.9)
    a.says('خلّ نسخة عندنا\nونشوف بعدها', -270, -190, 520, 240, 'خلّ نسخة', 74, 'left', d=1.0)
    a.draw(D.snooze(), -120, 150, 'وتنتهي القصة', dt=0.2, d=0.5, s=1.1)
    a.text('خلاص', 20, 240, 124, 'خلاص يعني', d=0.35, c=CORAL)

    # ask about their readers instead
    a = c[5]
    a.shot('جرّب بدالها', 0, 0, 1.04, 0.4, d=0.95)
    a.ground(-900, 900, g, 'جرّب بدالها')
    a.person(620, g + 22, 420, 'جرّب بدالها', flip=True, poses=[(None, 'cheer'), ('وش أكثر موضوع', 'ask'), ('واسمع،', 'look')], **writer)
    a.draw(D.meeting(380, 170), -850, 200, 'جرّب بدالها', d=0.4, wash_d=0.35, z=4)
    a.person(-660, 366, 390, 'جرّب بدالها', dt=0.1, bust=True, z=2, poses=[(None, 'sit'), ('وما يلقون', 'think'), ('واسمع،', 'talk')], **owner)
    a.says('وش أكثر موضوع\nيسأل عنه زباينك…', 60, -222, 720, 250, 'وش أكثر موضوع', 84, 'right', ASK, d=1.6, pop=True, until='يمكن تطلع', until_dt=-0.15)
    a.says('وما يلقون فيه\nكتاب يرضيهم؟', 40, 50, 620, 236, 'وما يلقون فيه', 80, 'right', ASK, d=1.2, pop=True, until='يمكن تطلع', until_dt=-0.15)
    a.draw(D.ear(150), 420, 190, 'واسمع،', dt=-0.15, d=0.35, wash_d=0.3, z=6, pop=True)
    a.q(-300, 282, 'سؤال متابعة', 0.95, tail='right')
    a.text('وبعدين؟', -30, 290, 78, 'سؤال متابعة', dt=0.1, d=0.35, font='note')

    # your next book, or a place on the shelf
    a = c[6]
    a.shot('يمكن تطلع', 260, 0, 1.10, -0.4, d=0.95)
    a.draw(D.closedbook(300, 390, GREEN), 330, -160, 'بفكرة كتابك', dt=-0.3, d=0.5, wash_d=0.4)
    a.text('كتابك\nالجاي', 490, 30, 76, 'كتابك الجاي', d=0.45, halo=False)
    a.draw(D.bulb(74), 160, -60, 'بفكرة كتابك', dt=0.0, d=0.35, wash_d=0.3, pop=True)
    a.shot('أو بمكان كتابك', -120, 0, 0.98, 0.4, d=0.95)
    a.draw(D.shelves(720, 640, 3, gap=(1, 300, 390)), -880, 330, 'أو بمكان كتابك', dt=-0.2, d=0.8, wash_d=0.6, z=2)
    a.draw(D.closedbook(72, 160, YELLOW), -40, -120, 'أو بمكان كتابك', dt=0.35, d=0.25, wash_d=0.2, z=6, moves=[dict(cue='على الرف', dt=-0.1, x=-526, y=50, d=0.6)])
    a.ticks(-528, -110, 'على الرف', r=90, n=7, a0=-160, a1=-20, l=34, dt=0.5)

    # two: a coordinator, or someone new, and the first meeting
    a = c[7]
    a.shot('الموقف الثاني', 300, 0, 1.14, 0.4, d=0.95)
    a.ground(-930, 930, g, 'الموقف الثاني')
    a.text('2', 880, -150, 150, 'الموقف الثاني', dt=0.1, d=0.2, c=CORAL, until='عندك اجتماع')
    a.person(500, g + 22, 420, 'لو أنت منسّق', flip=True, poses=[(None, 'hold'), ('عندك اجتماع', 'walk', -240)], **coord)
    a.draw(D.clipboard(), 316, 90, 'منسّق مشاريع', d=0.35, s=0.78, wash_d=0.25, z=6, moves=[dict(cue='عندك اجتماع', x=-240, d=0.45)])
    a.text('منسّق مشاريع', 540, -130, 84, 'منسّق مشاريع', d=0.5, until='عندك اجتماع')
    a.person(20, g + 22, 400, 'أو حتى موظف', c=OCHRE, poses=[(None, 'wave')], until='عندك اجتماع')
    a.text('موظف جديد', 20, -110, 74, 'أو حتى موظف', dt=0.1, d=0.45, font='note', until='عندك اجتماع')
    a.shot('عندك اجتماع', -140, 0, 1.0, -0.4, d=1.0)
    a.draw(D.meeting(620, 170), -860, 200, 'عندك اجتماع', dt=0.05, d=0.5, wash_d=0.4, z=4)
    a.person(-560, 366, 400, 'مدير الإدارة لأول', dt=-0.2, bust=True, z=2, poses=[(None, 'sit')], **boss)
    a.text('مدير الإدارة', -560, -150, 84, 'مدير الإدارة لأول', d=0.5, font='note')
    a.text('أول مرة', -60, -270, 104, 'لأول مرة', d=0.4, mark='أول')

    # a list of requests
    a = c[8]
    a.shot('وش لو دخلت', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'وش لو دخلت')
    a.person(560, g + 22, 420, 'وش لو دخلت', flip=True, poses=[(None, 'hold')], **coord)
    a.draw(D.sheet(330, 590, 11), 20, -250, 'بقائمة طلبات', dt=-0.2, d=0.8, wash_d=0.45, z=4)
    a.text('طلبات', 185, -330, 92, 'بقائمة طلبات', dt=0.2, d=0.3, c=CORAL)
    a.draw(D.meeting(380, 170), -760, 200, 'وش لو دخلت', dt=0.1, d=0.4, wash_d=0.35, z=4)
    a.person(-570, 366, 400, 'وش لو دخلت', dt=0.15, bust=True, z=2, poses=[(None, 'sit'), ('بقائمة طلبات', 'shrug')], **boss)
    a.cross(185, 45, 400, 500, 'بقائمة طلبات', dt=0.95)

    # one question, then one small step two weeks later
    a = c[9]
    a.shot('جرّب: وش أكثر', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'جرّب: وش أكثر')
    a.person(620, g + 22, 420, 'جرّب: وش أكثر', flip=True, poses=[(None, 'ask'), ('واكتب الجواب', 'hold'), ('وارجع له', 'walk', -60), ('بخطوة صغيرة', 'cheer', -60)], **coord)
    a.draw(D.meeting(380, 170), -850, 200, 'جرّب: وش أكثر', d=0.4, wash_d=0.35, z=4)
    a.person(-660, 366, 400, 'جرّب: وش أكثر', dt=0.1, bust=True, z=2, poses=[(None, 'sit'), ('يفرق معك', 'think'), ('واكتب الجواب', 'talk'), ('بخطوة صغيرة', 'cheer')], **boss)
    a.says('وش أكثر شي لو تغيّر\nيفرق معك هالسنة؟', 150, -220, 830, 270, 'أكثر شي لو', 86, 'right', ASK, d=2.2, pop=True)
    a.draw(D.clipboard(), 280, 90, 'واكتب الجواب', dt=-0.05, d=0.35, s=0.95, wash_d=0.3, z=6)
    a.draw(D.pen(), 380, 40, 'واكتب الجواب', dt=0.2, d=0.25, s=0.62, wash_d=0.2, z=7)
    a.draw(D.calendar(230, 200), -100, 30, 'بعد أسبوعين', dt=-0.1, d=0.35, wash_d=0.3, z=5)
    a.text('بعد أسبوعين', 15, 280, 62, 'بعد أسبوعين', dt=0.1, d=0.4, font='note')
    a.draw(D.steps(3, 80, 62), -170, g, 'بخطوة صغيرة', dt=-0.05, d=0.5, wash_d=0.4, z=5)
    a.draw(D.tick(54, GREEN, 12), -238, 252, 'صغيرة بس', d=0.2, z=7)
    return p


def actions():
    p = Page('actions', 11)
    c = cells(p, 5)
    g = 390

    a = c[0]
    a.shot(None, 0, 0, 1.06, 0.4)
    a.ground(-880, 880, g, None, dt=-0.2)
    a.draw(D.steps(3, 330, 150), 500, g, None, dt=-0.1, d=0.8, wash_d=0.6, z=2)
    for i, t in enumerate(('اليوم', 'هالأسبوع', 'خلال شهر')):
        a.text(str(i + 1), 335 - 330 * i, g - 150 * (i + 1) + 76, 100, 'ثلاث خطوات', dt=0.16 * i, d=0.15, halo=False)
        a.text(t, 335 - 330 * i, g - 150 * (i + 1) - 54, 62, 'ثلاث خطوات', dt=0.16 * i + 0.15, d=0.3, font='note')
    a.person(730, g + 22, 380, None, dt=0.1, c=YOU, flip=True, poses=[(None, 'look'), ('ثلاث خطوات', 'point')])

    # today: three names
    a = c[1]
    a.shot('اليوم، اكتب', 0, 0, 1.08, -0.4, d=0.95)
    a.text('1', 700, -190, 170, 'اليوم، اكتب', d=0.2, c=CORAL)
    a.text('اليوم', 660, 0, 110, 'اليوم، اكتب', dt=0.1, d=0.3, mark='اليوم')
    a.draw(D.sheet(620, 700, 0, title=False), -330, -350, 'اليوم، اكتب', dt=0.05, d=0.5, wash_d=0.4, z=2)
    a.text('سبقوني في مجالي', -20, -240, 64, 'أسماء ثلاثة', d=0.6, font='note', halo=False)
    for i in range(3):
        y = -110 + 150 * i
        a.text(str(i + 1), 220, y, 84, 'ثلاثة أشخاص', dt=0.18 * i, d=0.12, c=CORAL, halo=False)
        a.person(140, y + 54, 104, 'ثلاثة أشخاص', dt=0.18 * i + 0.1, c=(TEAL, OCHRE, ROSE)[i], poses=[(None, 'stand')], z=5)
        a.draw(D.lines_of_talk(290, 1), -230, y + 10, 'سبقوك في المجال', dt=0.2 * i - 0.1, d=0.3, z=5)
    a.draw(D.pen(), -480, 40, 'سبقوك في المجال', d=0.35, s=1.3, wash_d=0.3, z=7, moves=[dict(cue='اللي تبيه', dt=-0.2, y=140, d=0.6)])

    # this week: one question, and the one after it
    a = c[2]
    a.shot('هالأسبوع، اسأل', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, g, 'هالأسبوع، اسأل')
    a.text('2', 760, -210, 170, 'هالأسبوع، اسأل', d=0.2, c=CORAL)
    a.text('هالأسبوع', 640, -80, 92, 'هالأسبوع، اسأل', dt=0.1, d=0.35, mark='هالأسبوع')
    a.person(420, g + 22, 400, 'اسأل واحد منهم', c=YOU, flip=True, poses=[(None, 'ask'), ('وبعده سؤال', 'point')])
    a.person(-560, g + 22, 400, 'اسأل واحد منهم', dt=0.15, c=TEAL, poses=[(None, 'look'), ('كيف بديت؟', 'talk')])
    a.says('كيف بديت؟', 40, -220, 540, 180, 'كيف بديت؟', 108, 'right', ASK, pop=True)
    a.says('وبعدين؟', -80, 40, 400, 150, 'وبعده سؤال', 84, 'right', ASK, pop=True)
    a.text('سؤال متابعة', -80, 220, 72, 'سؤال متابعة.', d=0.4, font='note')

    # this month: advice from someone who knows, then go back to them
    a = c[3]
    a.shot('وخلال شهر', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-900, 900, g, 'وخلال شهر')
    a.text('3', 780, -210, 170, 'وخلال شهر', d=0.2, c=CORAL)
    a.text('خلال شهر', 660, -80, 92, 'وخلال شهر', dt=0.1, d=0.35, mark='شهر')
    a.person(440, g + 22, 400, 'اطلب نصيحة', dt=-0.2, c=YOU, flip=True, poses=[(None, 'ask'), ('وبعدين ارجع', 'walk', -30), ('وش سويت', 'talk', -30)])
    a.card(60, -210, 480, 250, 'في مشكلة صعبة', d=0.35, until='وبعدين ارجع')
    a.draw(D.scribble(260, 110), -70, -300, 'في مشكلة صعبة', dt=0.15, d=0.4, z=5, until='وبعدين ارجع')
    a.text('مشكلة صعبة', 60, -130, 64, 'في مشكلة صعبة', dt=0.2, d=0.4, halo=False, until='وبعدين ارجع')
    a.person(-560, g + 22, 400, 'من شخص خبير', dt=-0.1, c=TEAL, poses=[(None, 'wave'), ('وبعدين ارجع', 'look'), ('وش سويت', 'cheer')])
    a.draw(D.star(44), -560, -120, 'خبير فيها', d=0.25, wash_d=0.2, pop=True)
    a.text('خبير فيها', -560, -220, 76, 'خبير فيها', dt=0.1, d=0.35, font='note')
    a.draw(D.uturn(460, 170), -280, 120, 'وبعدين ارجع', d=0.45, z=3)
    a.says('سويت بنصيحتك…', 60, -210, 680, 170, 'وش سويت بنصيحته', 74, 'right', pop=True)

    # the question of the episode
    a = c[4]
    a.shot('وسؤال الحلقة', 0, 0, 1.08, 0.4, d=0.95)
    a.blob(0, -60, 1500, 760, YELLOW, 0.24, 'وسؤال الحلقة')
    a.text('سؤال الحلقة', -20, -350, 84, 'وسؤال الحلقة', d=0.45, font='note')
    a.text('وش أفضل سؤال\nسألك إياه أحد؟', 0, -98, 126, 'وش أفضل سؤال', d=1.7, mark='أفضل سؤال')
    a.draw(D.heart(52), 0, 150, 'فعلًا مهتم فيك', dt=-0.1, d=0.35, wash_d=0.3, pop=True)
    a.draw(D.comment(760, 200), -380, 240, 'اكتبه في التعليقات', dt=-0.15, d=0.55, wash_d=0.4, z=4)
    for i, x in enumerate((-820, 440)):
        a.draw(D.comment(380, 140), x, 90 + 50 * i, 'يمكن سؤالك', dt=0.2 * i, d=0.35, wash_d=0.3, z=3)
    return p


def guide():
    p = Page('guide', 12)
    c = cells(p, 4)
    g = 390
    a = c[0]
    a.shot(None, 0, 0, 1.06, 0.4)
    a.blob(0, 20, 1300, 860, OCHRE, 0.26, None, dt=-0.3)
    a.draw(D.booklet(400, 540, OCHRE), -40, -290, 'سويت لكم دليل', dt=-0.45, d=0.6, wash_d=0.5, z=3)
    a.text('سر\nالسؤال', 168, -128, 66, 'على هالملف', dt=-0.3, d=0.5, halo=False, c=INK, z=6)
    a.text('الملف 06', 168, 160, 52, 'على هالملف', dt=0.2, d=0.3, font='note', halo=False, z=6)
    a.text('دليل\nالتمرين', -400, 0, 120, 'سويت لكم دليل', d=0.6, mark='التمرين')
    # one for each of the five
    a = c[1]
    a.shot('فيه مواقف', 0, 0, 1.04, -0.4, d=0.95)
    a.ground(-930, 930, g, 'فيه مواقف')
    roles = (('المعلّم', 'المعلّم، وصانع', CHRIS, D.book(), 0.66, 78, 50), ('صانع المحتوى', 'وصانع المحتوى', DUSK, D.camera(), 0.72, 76, 59), ('الفني', 'والفني،', OCHRE, D.wrench(), 0.74, 46, 62), ('الكاتب', 'والكاتب،', GREEN, D.pen(), 0.76, 51, 57), ('المنسّق', 'والمنسّق.', ROSE, D.clipboard(), 0.62, 50, 67))
    for i, (t, cue, col, art, s, w2, h2) in enumerate(roles):
        x = 720 - 360 * i
        a.person(x, g + 14, 330, 'لكل واحد منكم', dt=0.08 * i, c=col, poses=[(None, 'stand'), (cue, 'cheer')])
        a.draw(D.plaque(88), x, -120, cue, dt=-0.05, d=0.25, wash_d=0.25, z=4, pop=True)
        a.draw(art, x - w2 + 2, -120 - h2, cue, dt=0.1, d=0.3, s=s, wash_d=0.25, z=5, quiet=True)
        a.text(t, x, -262, 58 if len(t) > 8 else 72, cue, dt=0.05, d=0.35)
    # what is in it
    a = c[2]
    a.shot('وفي كل موقف', 0, 0, 1.06, 0.4, d=0.95)
    a.says('وش لو؟', 610, -90, 420, 200, '«وش لو؟»', 110, 'left', ASK, pop=True)
    a.bubble(130, -90, 420, 200, 'وكلمات جاهزة', 'left')
    a.draw(D.lines_of_talk(290, 3), -15, -138, 'وكلمات جاهزة', dt=0.1, d=0.5, z=5, sound='none')
    a.text('كلمات جاهزة', 130, 120, 72, 'وكلمات جاهزة', dt=0.15, d=0.45, font='note')
    a.text('14', -440, -260, 150, 'وخطة أربعطعش', dt=0.2, d=0.3, c=CORAL)
    a.text('يوم', -620, -240, 84, 'أربعطعش يوم', dt=0.3, d=0.2, font='note')
    for i in range(14):
        x, y = -300 - 76 * (i % 7), -110 + 86 * (i // 7)
        a.draw(D.box(64, 70, CREAM, 8), x - 32, y - 35, 'وخطة أربعطعش', dt=0.05 * i, d=0.12, wash_d=0.1, quiet=i % 5 > 0, z=3)
        a.draw(D.tick(30, GREEN, 7), x - 15, y - 14, 'وخطة أربعطعش', dt=0.05 * i + 0.5, d=0.1, z=5, sound='none')
    # it is paid, and the video is enough
    a = c[3]
    a.shot('الدليل مدفوع', 0, 0, 1.06, -0.4, d=0.95)
    a.draw(D.booklet(250, 340, OCHRE), 420, -250, 'الدليل مدفوع', dt=-0.05, d=0.45, wash_d=0.4, z=3)
    a.draw(D.pricetag(260, 120), 200, 30, 'الدليل مدفوع', dt=0.2, d=0.3, wash_d=0.25, z=6)
    a.text('مدفوع', 348, 88, 68, 'مدفوع، ورابطه', dt=0.0, d=0.25, halo=False, z=7)
    a.draw(D.arrow([(0, 0), (12, 90), (0, 180)], 44), 545, 170, 'ورابطه في الوصف', d=0.35, wash_d=0.3)
    a.text('الرابط في الوصف', 440, 420, 80, 'ورابطه في الوصف', dt=0.1, d=0.6, font='note')
    a.draw(D.tv(560, 330), -760, -230, 'والفيديو يكفيك', dt=-0.1, d=0.5, wash_d=0.4, z=3)
    a.draw(D.seal(84), -480, -66, 'يكفيك لحاله', d=0.35, wash_d=0.3, z=5, pop=True)
    a.text('الفيديو يكفيك…\nإذا طبقته', -480, 230, 84, 'يكفيك لحاله', dt=0.15, d=1.0, mark='طبقته')
    return p


def faith():
    """The «وقفة» (framework §3.15): the verse and the hadith exactly as written, with their references, among lanterns, books and
    a desert night. No figure of anyone, and no sound effects."""
    p = Page('faith', 13)
    c = cells(p, 7)
    g = 390
    a = c[0]
    a.shot(None, 0, 0, 1.04, 0.2)
    a.blob(0, 0, 1640, 900, TEAL, 0.20, None, dt=-0.3)
    for i, x in enumerate((-760, 760)):
        a.draw(D.lantern(), x, -300, None, dt=0.2 * i - 0.1, d=0.8, wash_d=0.7)
    a.text('وقفة', 0, -60, 150, 'وقبل ما نختم', d=0.5, until='ربنا سبحانه', until_dt=-0.05)
    a.text('قال الله تعالى', 0, -300, 72, 'ربنا سبحانه', d=0.6, font='naskh', w=400, halo=False)
    a.text('﴿فَاسْأَلُوا أَهْلَ الذِّكْرِ', 0, -112, 132, '﴿فَاسْأَلُوا', d=1.2, font='quran', w=400, halo=False, lh=1.8)
    a.text('إِن كُنتُمْ لَا تَعْلَمُونَ﴾', 0, 104, 132, 'إِن كُنتُمْ', d=1.1, font='quran', w=400, halo=False, lh=1.8)
    for i, x in enumerate((-420, 420)):
        a.draw(D.rosette(44), x, 350, 'في سورة النحل', dt=0.2 * i, d=0.5, wash_d=0.5)
    a.text('سورة النحل · الآية 43', 0, 350, 62, 'في سورة النحل', dt=0.1, d=0.8, font='naskh', w=400, halo=False)

    # when you don't know, go to those who do
    a = c[1]
    a.shot('يعني إذا', 0, 0, 1.08, -0.3, d=1.1)
    a.draw(D.openbook(760), -380, 0, 'يعني إذا', dt=-0.1, d=0.8, wash_d=0.6)
    a.text('إذا ما تعرف', 0, -260, 110, 'ما تعرف،', dt=-0.3, d=0.6)
    a.draw(D.lantern(), 640, -300, 'ارجع لأهل العلم', d=0.7, wash_d=0.6)
    a.text('ارجع لأهل العلم', 196, 110, 50, 'ارجع لأهل العلم', d=0.7, halo=False, mark='لأهل العلم')
    a.text('واسألهم', -190, 110, 76, 'واسألهم.', d=0.5, halo=False)

    # its words are general
    a = c[2]
    a.shot('وذكر أهل التفسير', 0, 0, 1.06, 0.3, d=1.1)
    a.draw(D.bookrow(9, 6, 210), -700, 340, 'أهل التفسير', dt=-0.1, d=0.7, wash_d=0.6)
    a.ground(-760, 760, 344, 'وذكر أهل التفسير')
    a.text('لفظ الآية عام', 60, -270, 124, 'لفظ الآية عام', d=0.7, mark='عام')
    for i, (art, s, dx, dy) in enumerate(((D.wrench(), 0.62, 38, 52), (D.pen(), 0.62, 42, 47), (D.plant(0), 0.50, 0, -52), (D.coin(40), 0.9, 0, 0), (D.scales(150), 0.44, 33, -46))):
        x = 640 - 210 * i
        a.draw(D.plaque(76), x, -60, 'كل شي ما تعرفه', dt=0.22 * i, d=0.3, wash_d=0.3, z=3)
        a.draw(art, x - dx, -60 - dy, 'كل شي ما تعرفه', dt=0.22 * i + 0.1, d=0.35, s=s, wash_d=0.3, z=5)
    a.draw(D.thin_arrow([(120, 0), (60, 110), (-60, 150)]), 0, 60, 'ترجع فيه', d=0.4)
    a.text('لأهل العلم', 380, 210, 96, 'ترجع فيه', dt=0.2, d=0.5)

    # the hadith of Jibril: a desert night and the words, no one is drawn
    a = c[3]
    a.shot('والنبي صلى الله', 0, 0, 1.0, -0.3, d=1.2)
    a.draw(D.dunes(1900), -950, 400, 'والنبي صلى الله', dt=-0.1, d=0.9, wash_d=0.8, z=1)
    a.draw(D.moon(64), -640, -270, 'والنبي صلى الله', dt=0.3, d=0.5, wash_d=0.5)
    a.draw(D.stars(1000, 220, 14), -480, -440, 'والنبي صلى الله', dt=0.6, d=0.8)
    a.draw(D.palm(360), -700, 392, 'والنبي صلى الله', dt=0.5, d=0.8, wash_d=0.6, z=2)
    a.draw(D.palm(280), -560, 400, 'والنبي صلى الله', dt=0.9, d=0.7, wash_d=0.6, z=2)
    a.text('حديث جبريل', 200, -130, 150, 'جاه جبريل', d=0.7, font='naskh', w=400, lh=1.6)
    a.text('عليه السلام', 200, 10, 84, 'عليه السلام في', d=0.5, font='naskh', w=400, lh=1.6)
    for i in range(3):
        a.text('؟', 470 - 260 * i, 180, 170, 'وسأله أسئلة', dt=0.25 * i, d=0.3, c=(214, 160, 40))
    a.text('والصحابة يسمعون', 210, 318, 76, 'والصحابة يسمعون', d=0.7, font='naskh', w=400, lh=1.6)

    # the words of the Prophet, peace be upon him
    a = c[4]
    a.shot('ولما راح', 0, 0, 1.04, 0.2, d=1.1)
    a.blob(0, 0, 1640, 900, OCHRE, 0.20, 'ولما راح')
    for i, x in enumerate((-770, 770)):
        a.draw(D.rosette(80, OCHRE), x, -60, 'ولما راح', dt=0.25 * i, d=0.6, wash_d=0.5)
    a.text('قال رسول الله ﷺ', 0, -260, 80, 'قال النبي', d=0.7, font='naskh', w=400, halo=False, lh=1.6)
    a.text('«هَذَا جِبْرِيلُ جَاءَ', 0, -80, 124, '«هَذَا جِبْرِيلُ', d=1.1, font='naskh', w=400, halo=False, lh=1.8)
    a.text('يُعَلِّمُ النَّاسَ دِينَهُمْ»', 0, 110, 124, 'يُعَلِّمُ النَّاسَ', d=1.1, font='naskh', w=400, halo=False, lh=1.8)
    a.text('رواه البخاري (50)', 0, 310, 64, 'رواه البخاري', d=0.6, font='naskh', w=400, halo=False)

    # the questions were the lesson
    a = c[5]
    a.shot('يعني الأسئلة نفسها', 0, 0, 1.08, -0.3, d=1.0)
    a.draw(D.openbook(820), -410, 20, 'يعني الأسئلة نفسها', dt=-0.1, d=0.8, wash_d=0.6)
    for i in range(3):
        a.text('؟', 210 + 90 * (1 - i), 160, 130, 'الأسئلة نفسها', dt=0.15 * i, d=0.2, c=(214, 160, 40), halo=False)
    a.text('الأسئلة نفسها… درس', 0, -230, 120, 'الأسئلة نفسها', dt=0.2, d=1.0, mark='درس')
    a.text('درس', -205, 160, 110, 'كانت درس', dt=0.1, d=0.4, halo=False)

    # knowledge first, then the chance
    a = c[6]
    a.shot('والأثر؟ السؤال', 0, 0, 1.04, 0.3, d=1.1)
    a.ground(-900, 900, g, 'والأثر؟ السؤال')
    a.text('الأثر', 0, -330, 110, 'والأثر؟ السؤال', d=0.4, mark='الأثر', until='يفتح لك العلم', until_dt=-0.1)
    a.q(0, -80, 'السؤال الصح لأهله', 1.4, dt=0.2)
    a.draw(D.arch(330, 500, False), 480, g, 'السؤال الصح لأهله', d=0.7, wash_d=0.5, until='يفتح لك العلم', until_dt=0.3)
    a.draw(D.arch(330, 500), 480, g, 'يفتح لك العلم', dt=-0.1, d=0.4, wash_d=0.6, z=3)
    a.draw(D.book(), 376, 160, 'يفتح لك العلم', dt=0.3, d=0.4, s=0.88, wash_d=0.4, z=5)
    a.text('العلم', 480, -180, 116, 'يفتح لك العلم', dt=0.3, d=0.4)
    a.draw(D.thin_arrow([(230, 0), (0, 30), (-230, 0)]), 0, 210, 'قبل ما يفتح', d=0.5)
    a.draw(D.arch(330, 500), -480, g, 'قبل ما يفتح', dt=0.2, d=0.6, wash_d=0.6, z=3)
    a.text('الفرصة', -480, -180, 116, 'لك الفرصة', d=0.45, mark='الفرصة')
    return p


def close():
    p = Page('close', 14)
    c = cells(p, 7)
    g = 390
    p.note = dict(cue='بس فيه شي', dt=0.6, until='كان فيه معلّم', until_dt=-0.35, text='فيه مشهد في النهاية')
    p.night = dict(cue='كان فيه معلّم', dt=-0.35, d=1.1)
    jack, son = dict(c=OCHRE), dict(c=NAVY, tie=True)

    # you asked, and they opened up; but something comes before
    a = c[0]
    a.shot(None, 0, 0, 1.08, 0.4)
    a.ground(-860, 860, g, None, dt=-0.2)
    a.person(420, g + 22, 420, None, dt=-0.1, c=YOU, flip=True, poses=[(None, 'ask'), ('والشخص فتح', 'cheer')])
    a.person(-420, g + 22, 420, None, dt=0.05, c=TEAL, poses=[(None, 'look'), ('والشخص فتح', 'hands')])
    a.q(230, -90, 'سألت السؤال', 1.25, tail='right')
    a.draw(D.heart(96), -420, -170, 'فتح لك قلبه', dt=-0.1, d=0.4, wash_d=0.35, pop=True)
    a.ticks(-420, -170, 'فتح لك قلبه', r=130, n=9, a0=-200, a1=20, l=40, dt=0.25)
    a = c[1]
    a.shot('بس فيه شي', 0, -20, 1.08, -0.4, d=0.95)
    a.draw(D.road([(760, 130), (300, 100), (-260, 140), (-760, 110)], 8), 0, 0, 'بس فيه شي', d=0.7)
    a.q(-430, -30, 'قبل السؤال، أول', 1.1, tail='left')
    a.text('السؤال', -430, 210, 76, 'قبل السؤال، أول', dt=0.15, d=0.3, font='note')
    a.draw(D.thin_arrow([(0, 0), (190, -70), (400, -10)]), -300, -160, 'قبل السؤال، أول', dt=0.3, d=0.4)
    a.draw(D.clockface(120), 330, -20, 'أول دقايق', dt=-0.15, d=0.4, wash_d=0.35, z=4)
    a.draw(D.hand(74, 11, CORAL), 330, -20, 'أول دقايق', dt=0.0, d=0.1, z=5, spin=dict(cue='أول دقايق', end='لأن الناس', turns=1), sound='none')
    a.text('أول دقايق', 330, -240, 112, 'أول دقايق', d=0.45, mark='أول')
    a.text('قبل ما تسأل', 330, 210, 76, 'قبل ما تسأل أصلًا', d=0.45, font='note')
    a = c[2]
    a.shot('لأن الناس', 0, 0, 1.06, 0.4, d=0.95)
    a.ground(-880, 880, 280, 'لأن الناس')
    a.person(520, 302, 420, 'لأن الناس', c=YOU, flip=True, poses=[(None, 'wave'), ('يحكمون عليك', 'look')])
    a.crowd((-280, -500, -720), 294, 380, 'لأن الناس', dt=0.05, poses=[(None, 'look')])
    for i in range(3):
        a.draw(D.eye(150), -355 - 220 * i, -150, 'يحكمون عليك', dt=0.12 * i, d=0.3, wash_d=0.25)
    a.draw(D.stopwatch(), 130, 10, 'أسرع بكثير', dt=-0.1, d=0.35, s=0.95, wash_d=0.3)
    a.draw(D.hand(74, 9, CORAL), 130, 10, 'أسرع بكثير', dt=0.1, d=0.1, z=5, spin=dict(cue='أسرع بكثير', end='ووقتك غالي', turns=3), sound='none')
    a.text('أسرع مما تتخيل', -60, -310, 112, 'أسرع بكثير', dt=0.1, d=0.8, mark='أسرع')
    a = c[3]
    a.shot('ووقتك غالي', 0, 0, 1.10, -0.4, d=0.95)
    a.blob(0, 0, 1400, 760, YELLOW, 0.26, 'ووقتك غالي')
    a.draw(D.gift(300, 260, TEAL), 320, -110, 'ووقتك غالي', dt=0.0, d=0.5, wash_d=0.4)
    a.draw(D.clockface(62), 470, 60, 'ووقتك غالي', dt=0.3, d=0.3, wash_d=0.25, z=6)
    a.text('وقتك', 470, -230, 96, 'ووقتك غالي', dt=0.2, d=0.3, font='note')
    a.text('شكرًا', -260, -30, 230, 'شكرًا إنك', d=0.5)
    a.draw(D.heart(44), -560, -170, 'شكرًا إنك', dt=0.4, d=0.3, wash_d=0.25, pop=True)

    # the next file, by the light of one lamp
    a = c[4]
    a.shot('كان فيه معلّم', 0, 0, 1.12, 0.3, d=1.0, dt=-0.2)
    a.ground(-640, 640, 330, 'كان فيه معلّم')
    a.draw(D.blackboard(460, 290), -520, -270, 'كان فيه معلّم', d=0.5, wash_d=0.4)
    a.text('A B C', -290, -130, 100, 'معلّم إنجليزي', d=0.4, font='latin', en=True, c=WHITE, halo=False)
    a.person(20, 350, 400, 'كان فيه معلّم', dt=0.1, flip=True, poses=[(None, 'point'), ('قرابة اثنعش', 'shrug')], **jack)
    a.text('معلّم سابق', -330, 100, 78, 'إنجليزي سابق', dt=0.2, d=0.4, font='note')
    a.draw(D.note(230, 116), 260, 20, 'قرابة اثنعش', dt=-0.1, d=0.35, wash_d=0.3, z=5)
    a.text('12 دولار', 375, -70, 84, 'قرابة اثنعش', dt=0.1, d=0.4)
    a.text('في الشهر', 375, 200, 66, 'في الشهر.', d=0.3, font='note')
    a = c[5]
    a.shot('دخل على مؤسس', 0, 0, 1.12, -0.3, d=1.0)
    a.ground(-640, 640, 330, 'دخل على مؤسس')
    a.draw(D.meeting(420, 160), -580, 170, 'دخل على مؤسس', d=0.45, wash_d=0.4, z=4)
    a.person(-370, 330, 380, 'دخل على مؤسس', dt=0.15, bust=True, z=2, poses=[(None, 'sit'), ('وعنده ست', 'look')], **son)
    a.person(480, 350, 400, 'دخل على مؤسس', dt=0.05, flip=True, poses=[(None, 'walk'), ('سوفت بنك', 'walk', -120), ('وعنده ست', 'talk', -120)], **jack)
    a.text('سوفت بنك', -370, -270, 100, 'سوفت بنك', d=0.45)
    a.text('SoftBank', -370, -170, 62, 'سوفت بنك', dt=0.35, d=0.35, font='latin', en=True)
    a.draw(D.torii(170, 150), -70, 320, 'رجال اليابان', dt=-0.2, d=0.4, wash_d=0.35, z=3)
    a.draw(D.stopwatch(), 130, -80, 'وعنده ست', dt=-0.1, d=0.35, s=0.9, wash_d=0.3, z=5)
    a.draw(D.hand(70, 9, CORAL), 130, -80, 'وعنده ست', dt=0.1, d=0.1, z=6, spin=dict(cue='وعنده ست', end='وطلع منها', turns=1), sound='none')
    a.text('6 دقايق', 150, -270, 110, 'ست دقايق بس', dt=0.0, d=0.35, c=CORAL)
    a = c[6]
    a.shot('وطلع منها', 0, 0, 1.12, 0.3, d=1.0)
    a.ground(-640, 640, 330, 'وطلع منها')
    a.person(420, 350, 400, 'وطلع منها', flip=True, poses=[(None, 'cheer'), ('وش قال في', 'shrug')], **jack)
    for i, x in enumerate((-560, -270)):
        a.draw(D.stackcash(5 - i, 210), x, 330, 'باستثمار عشرين', dt=0.15 * i - 0.1, d=0.4, wash_d=0.35)
    a.text('20 مليون دولار', -60, -190, 130, 'عشرين مليون', d=0.7, until='وش قال في')
    a.text('وش قال؟', -40, -200, 170, 'وش قال في', d=0.5, mark='وش قال؟', until='نشوفك في')
    a.draw(D.folder(420, 290), -250, -330, 'نشوفك في', dt=0.0, d=0.45, wash_d=0.4, z=6)
    a.text('الملف 07', -40, -160, 84, 'الملف السابع', dt=-0.1, d=0.35, halo=False, z=7)
    return p


def end():
    """The end card: the next file, and two empty frames where YouTube's own end screen goes."""
    p = Page('end', 15)
    p.night = dict(cue=None, dt=-1.0, d=0.1)
    a = Cell(p, 0, 0)
    a.shot(None, 0, 0, 1.0, 0.2)
    a.label('الملف 07', 0, -330, None, 92, dt=0.0)
    a.text('قريبًا', 0, -166, 88, None, dt=0.4, d=0.4, font='note')
    for i, x in enumerate((390, -390)):
        a.draw(D.tv(620, 360), x - 310, -80, None, dt=0.5 + 0.35 * i, d=0.8, wash_d=0.5, z=3)
    a.draw(D.key(230), -60, 400, None, dt=1.5, d=0.6, wash_d=0.5, z=4)
    return p


PAGES = {'hook': hook, 'corridor': corridor, 'door1': door1, 'door2': door2, 'door3': door3, 'door4': door4, 'door5': door5, 'pattern': pattern, 'practice': practice, 'actions': actions,
         'guide': guide, 'faith': faith, 'close': close, 'end': end}


if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

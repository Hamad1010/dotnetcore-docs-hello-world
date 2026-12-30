"""EP006, the owner's trial recording (29 Dec 2026): what is drawn on each word. Four pages: the hook, the season, the
corridor, the first door. Run by the studio (scripts/storyboard.mjs); `python3 storyboard.py hook` draws one page."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, DUSK, GREEN, GREY, INK, LIGHT, NAVY, OCHRE, ROSE, SAND, TEAL, YELLOW, Page  # noqa: E402
import drawings as D  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sketch')
PALE = 'rgb(158,146,133)'
ASK = (255, 222, 122)   # the question: the one yellow thread of the episode


def swinging(p, x, y, w, h, c, steps, number=None, cue=None, dt=0, d=0.7, glow=True, hinge='right'):
    """A door that can open: its light, its frame, its leaf."""
    if glow:
        p.draw(D.light(w, h), x, y, cue=steps[0]['cue'], dt=steps[0].get('dt', 0) + 0.05, d=0, wash_d=0.7, z=1, frm=(0.5, 0.7), sound='none')
    p.draw(D.doorframe(w, h), x, y, cue=cue, dt=dt, d=d * 0.6, wash_d=0.5, z=2)
    p.draw(D.door(w, h, c), x, y, cue=cue, dt=dt + d * 0.3, d=d * 0.8, wash_d=0.5, z=3, sound='none',
           swing=dict(hinge=hinge, w=w, h=h, angle=74, steps=steps))
    if number:
        p.text(number, x + w / 2, y - 74, 64, cue=cue, dt=dt + d * 0.6, d=0.2)


def hook():
    p = Page('hook', 1)
    # the red car, drawn close up while he recalls where the last file stopped
    p.shot(None, -330, 60, 2.05, -1.5)
    p.shot('إذا', 150, 10, 1.62, 1.0, d=1.5)
    p.shot('فيراري', 0, -20, 1.06, 0, d=1.0)
    p.draw(D.car(), -570, -190, d=2.7, s=1.27, wash_cue='فيراري', wash_d=1.0, frm=(0.15, 0.8))
    p.draw(D.drops(n=11, r=640), 20, 40, cue='حمراء', d=0, wash_d=0.4, sound='none')
    p.text('فيراري حمراء', -170, -330, 96, cue='فيراري', d=0.75)
    p.draw(D.underline(420), -380, -262, cue='حمراء', dt=0.25, d=0.3)
    p.draw(D.folder(230, 160), -860, -440, cue='الملف', d=0.5, wash_d=0.5)
    p.text('الملف 05', -744, -348, 40, cue='فات', d=0.3, font='note', w=600, halo=False)
    for i, (x, y) in enumerate(((560, -330), (330, -390))):
        p.draw(D.bubble(190, 140, 'left', ASK), x, y, cue='سؤالين', dt=0.16 * i, d=0.35, wash_d=0.35, pop=True)
        p.text('؟', x + 96, y + 66, 104, cue='سؤالين', dt=0.16 * i + 0.2, d=0.2, halo=False)

    # San Francisco, and the man
    p.shot('بداية', -2130, 40, 0.98, -0.6, d=1.0)
    p.draw(D.bridge(), -2870, -330, cue='بداية', dt=-0.25, d=1.7, wash_dt=-0.35, wash_d=1.1)
    p.text('بداية الثمانينات', -2620, -400, 66, cue='بداية', dt=0.15, d=0.7, font='note', w=700)
    p.text('سان فرانسيسكو', -2150, 428, 84, cue='سان', d=0.6)
    p.text('San Francisco', -2150, 530, 58, cue='سان', dt=0.55, d=0.45, font='latin', en=True)
    p.shot('رجّال', -1430, 200, 1.18, 0.8, d=0.95)
    p.draw(D.blob(620, 560, BLUE, 0.30), -1730, 40, cue='رجّال', d=0, wash_d=0.8, z=1, sound='none')
    p.person(-1420, 560, 420, cue='رجّال', c=BLUE, poses=[(None, 'stand'), ('كريس', 'wave'), ('كان', 'hold')])
    p.draw(D.ground(520), -1680, 566, cue='رجّال', d=0.3, wash_d=0.5)
    p.text('كريس جاردنر', -1420, -20, 92, cue='كريس', d=0.7)
    p.text('Chris Gardner', -1420, 86, 62, cue='جاردنر', dt=0.1, d=0.45, font='latin', en=True)
    p.shot('كان يبيع أجهزة', -1220, 250, 1.12, -0.5, d=0.9)
    p.draw(D.device(), -1190, 300, cue='يبيع', d=0.7, wash_d=0.6)
    p.text('أجهزة طبية', -1020, 634, 64, cue='أجهزة', d=0.5, font='note')

    # what he does not have
    p.shot('ما عنده شهادة', -3380, 0, 1.42, 0.6, d=0.95)
    p.shot('ولا معارف', -3990, 10, 1.42, -0.4, d=0.8)
    p.draw(D.diploma(), -3560, -190, cue='ما عنده شهادة', dt=0.1, d=0.6, s=1.15, wash_d=0.5)
    p.draw(D.cross(330, 250), -3540, -180, cue='جامعية', dt=0.35, d=0.35, z=4)
    p.text('شهادة جامعية', -3370, 190, 62, cue='شهادة', d=0.55, font='note')
    for i, x in enumerate((-4190, -4000, -3810)):
        p.person(x, 80 + (20 if i == 1 else 0), 230, cue='ولا معارف', dt=0.10 * i, tone=PALE, poses=[(None, 'hands')])
    p.draw(D.cross(420, 270), -4210, -170, cue='معارف', dt=0.45, d=0.35, z=4)
    p.text('معارف', -4000, 190, 62, cue='معارف', d=0.35, font='note')
    p.shot('بعد كم', -4745, -10, 1.36, -0.6, d=0.9)
    p.text('بعد كم شهر…', -4740, -300, 66, cue='بعد كم', d=0.5, font='note')
    p.draw(D.house(), -4940, -180, cue='شهر', dt=-0.1, d=0.65, s=1.12, wash_d=0.5, moves=[dict(cue='بيت', dt=0.15, a=0.30, d=0.5)])
    p.draw(D.cross(380, 300), -4930, -150, cue='بيت', dt=0.12, d=0.35, z=4)
    p.text('بيت', -4750, 220, 70, cue='بيت', d=0.25, font='note')

    # the hospital door, the car park, the man
    g = 1760
    p.shot('وهو بيطلع', -4440, 1500, 1.12, 0.5, d=1.0)
    p.draw(D.hospital(), -5080, g - 560, cue='وهو بيطلع', dt=-0.2, d=0.95, wash_d=0.7)
    p.text('مستشفى', -4700, g - 500, 50, cue='المستشفى', dt=-0.2, d=0.35, halo=False)
    p.person(-4600, g + 24, 330, cue='وهو بيطلع', dt=0.1, c=BLUE, poses=[('بيطلع', 'stand', 330, 0.05), ('شاف', 'look', 330), ('كريس لا', 'think', 330), ('كريس راح', 'stand', 1020, 0.1), ('ما طلب', 'ask', 1020), ('سأله', 'talk', 1020), ('بس… السؤالين', 'ask', 1020)], z=4)
    p.shot('شاف', -3000, 1520, 1.0, -0.5, d=0.95)
    p.draw(D.car(), -3060, g - 344, cue='شاف', dt=-0.15, d=1.15, s=1.2, wash_cue='ينزل', wash_dt=-0.3, wash_d=0.8)
    p.draw(D.ground(2700, SAND, 34), -4330, g + 4, cue='شاف', d=0.4, wash_d=0.7, z=1)
    p.person(-2560, g + 24, 340, cue='ينزل', dt=0.0, c=NAVY, poses=[('ينزل', 'stand', -790, 0.35), ('كريس راح', 'look', -790), ('سأله', 'think', -790), ('بس… السؤالين', 'talk', -790)], z=4, flip=False)
    # most people
    p.shot('أغلب', -2200, 1540, 0.98, 0.6, d=0.9)
    for i, x in enumerate((-1830, -1660, -1490, -1320)):
        p.person(x, g + 24, 300 - 8 * (i % 2), cue='أغلب', dt=0.09 * i, tone=PALE, flip=True, poses=[(None, 'stand'), ('يطالعون', 'look', 0, 0.05 * i), ('ويكملون', 'stand', 1150, 0.06 * i)])
    p.text('أغلب الناس', -1570, 1330, 74, cue='أغلب', d=0.45, font='note')
    p.draw(D.road([(-1880, 1500), (-1960, 1470), (-2050, 1490)], 7), 0, 0, cue='يطالعون', d=0.35)
    # Kris does not
    p.shot('كريس لا', -3960, 1540, 1.22, -0.8, d=0.9)
    p.text('لا', -4050, 1290, 170, cue='لا… كريس', d=0.25, c=CORAL, until='ما طلب')
    p.shot('كريس راح', -3560, 1540, 1.14, 0.4, d=0.9)
    p.draw(D.arrow([(0, 0), (260, 34), (560, 0)], 34), -4180, g + 100, cue='راح', dt=-0.1, d=0.45, wash_d=0.35, until='ما طلب', until_dt=0.3)
    p.shot('ما طلب', -3430, 1475, 1.36, -0.4, d=0.9)
    p.draw(D.bubble(330, 200, 'right'), -3920, 1195, cue='ما طلب', dt=0.05, d=0.4, wash_d=0.3, until='سأله', until_dt=-0.1)
    p.draw(D.note(220, 110), -3865, 1240, cue='فلوس', dt=-0.12, d=0.3, wash_d=0.3, until='سأله', z=3)
    p.draw(D.cross(250, 150), -3880, 1220, cue='فلوس', dt=0.32, d=0.28, until='سأله', z=4)
    p.draw(D.bubble(300, 210, 'left'), -3130, 1200, cue='ولا طلب', dt=0.0, d=0.4, wash_d=0.3, until='سأله', until_dt=-0.1)
    p.draw(D.briefcase(), -3076, 1214, cue='شغل', dt=-0.15, s=0.72, d=0.3, wash_d=0.3, until='سأله', z=3)
    p.draw(D.cross(250, 160), -3105, 1210, cue='شغل', dt=0.3, d=0.28, until='سأله', z=4)
    for i, (x, y) in enumerate(((-3950, 1230), (-3690, 1165))):
        p.draw(D.bubble(230, 170, 'right', ASK), x, y, cue='سؤالين بس', dt=0.2 * i, d=0.35, wash_d=0.35, pop=True)
        p.text('؟', x + 116, y + 80, 130, cue='سؤالين بس', dt=0.2 * i + 0.2, d=0.2, halo=False)

    # the door
    p.shot('السؤالين فتحوا', -3420, 2760, 0.98, 0, d=1.15)
    p.draw(D.arrow([(0, 0), (-60, 260), (20, 520)], 40), -3560, 1880, cue='السؤالين فتحوا', dt=0.1, d=0.5, wash_d=0.4)
    p.draw(D.blob(1500, 900, OCHRE, 0.26), -4150, 2330, cue='السؤالين فتحوا', dt=0.2, d=0, wash_d=1.0, z=0, sound='none')
    swinging(p, -3580, 2470, 330, 600, TEAL, [dict(cue='فتحوا', dt=0.15, to=1, d=0.9)], cue='السؤالين فتحوا', dt=0.35, d=0.8)
    p.draw(D.ground(1500, SAND, 36), -4170, 3074, cue='السؤالين فتحوا', dt=0.4, d=0.4, wash_d=0.6, z=1)
    p.person(-3930, 3096, 360, cue='السؤالين فتحوا', dt=0.5, c=BLUE, poses=[(None, 'look'), ('كبير', 'cheer'), ('ما كان', 'shrug'), ('وش هم', 'think')])
    p.text('باب كبير', -2940, 2640, 118, cue='باب كبير', d=0.5, mark='كبير', until='وش هم')
    p.text('ما كان يدري إنه موجود', -2920, 2800, 60, cue='ما كان', d=0.9, font='note', until='وش هم')
    p.shot('وش هم', -3230, 2735, 1.34, 0.8, d=0.75, drift=1.6)
    p.text('وش هم؟', -2920, 2700, 190, cue='وش هم', dt=0.05, d=0.3, z=7, mark='هم؟')
    return p


def bridge():
    p = Page('bridge', 2)
    p.shot(None, 130, -20, 1.14, 0.5)
    p.draw(D.folder(440, 300), 130, -220, cue='قبل', dt=-0.85, d=0.75, wash_d=0.6)
    p.text('الملف 05', 350, -84, 76, cue='الملف الخامس', d=0.4, halo=False)
    p.text('سر الشراكة', 350, 14, 54, cue='الخامس', d=0.4, font='note', w=600, halo=False)
    p.shot('مين', -230, 30, 0.96, -0.5, d=0.95)
    p.draw(D.bubble(860, 270, 'right', ASK), -990, -330, cue='سؤال: مين', d=0.6, wash_d=0.5)
    p.text('مين الشخص اللي فتح لك باب…\nوهو ما يدري؟', -556, -198, 57, cue='مين', d=2.7, halo=False)
    swinging(p, -520, 90, 180, 330, ROSE, [dict(cue='فتح', to=1, d=0.8)], cue='سؤال: مين', dt=0.3, d=0.7)
    p.draw(D.ground(1250, SAND, 28), -1080, 424, cue='مين', d=0.4, wash_d=0.6, z=1)
    p.person(-190, 440, 330, cue='الشخص', c=TEAL, flip=True, poses=[(None, 'point'), ('ما يدري', 'shrug')])
    p.person(-800, 440, 330, cue='لك باب', c=YELLOW, poses=[(None, 'look'), ('ما يدري', 'think')])
    p.text('أنت', -800, 60, 56, cue='لك باب', dt=0.2, d=0.2, font='note')

    p.shot('بس فكّر', -2070, 20, 1.02, 0.5, d=1.0)
    p.draw(D.stopwatch(), -1590, -20, cue='فكّر', dt=-0.15, d=0.7, s=1.5, wash_d=0.6)
    p.draw(D.hand(112, 9, CORAL), -1590, -20, cue='دقيقة', d=0.15, z=4, spin=dict(cue='دقيقة', end='صار', turns=1), sound='none')
    p.text('دقيقة', -1590, 268, 78, cue='دقيقة', d=0.35, font='note')
    p.text('أول ما تكلمتوا…', -2370, -330, 80, cue='أول', d=0.7, font='note', until='وش اللي')
    p.person(-2570, 400, 380, cue='أول', c=YELLOW, poses=[(None, 'talk')])
    p.person(-2170, 400, 380, cue='أول', dt=0.15, c=TEAL, flip=True, poses=[(None, 'look'), ('وش اللي', 'talk')])
    p.draw(D.ground(800, SAND, 26), -2770, 384, cue='أول', d=0.3, wash_d=0.5, z=1)
    p.draw(D.bubble(210, 120, 'left'), -2540, -190, cue='تكلمتوا', d=0.35, wash_d=0.3)
    p.draw(D.dots(3, 40, 8), -2434, -132, cue='تكلمتوا', dt=0.2, d=0.3, z=4, sound='none')
    p.text('وش اللي صار؟', -2370, -330, 100, cue='وش اللي', dt=0.08, d=0.5, mark='صار؟')

    p.shot('كثير', -4030, 70, 1.0, -0.5, d=1.0)
    p.draw(D.rough([(-3420, 400), (-3700, 440), (-3960, 350), (-4260, 420), (-4540, 330), (-4760, 210), (-4860, 60)], 8), 0, 0, cue='بدأ', d=1.5)
    p.draw(D.blob(1500, 380, GREEN, 0.34), -4900, 150, cue='بدأ', dt=0.3, d=0, wash_d=1.2, z=0, frm=(0.95, 0.6), sound='none')
    p.draw(D.flag(190), -4866, 60, cue='سؤال. وفي', dt=0.1, d=0.35, wash_d=0.3)
    p.person(-3420, 396, 380, cue='كثير', c=YELLOW, flip=True, poses=[(None, 'stand'), ('بكلمة', 'talk'), ('سؤال. وفي', 'ask')])
    p.text('قصته', -4400, 190, 74, cue='قصته', d=0.35, font='note')
    p.draw(D.bubble(300, 140, 'right'), -3900, -20, cue='بكلمة', d=0.35, wash_d=0.3)
    p.text('كلمة', -3750, 46, 74, cue='بكلمة', dt=0.12, d=0.3, halo=False)
    p.draw(D.bubble(340, 160, 'right', ASK), -3900, -260, cue='سؤال. وفي', dt=-0.1, d=0.35, wash_d=0.3)
    p.text('سؤال؟', -3730, -184, 88, cue='سؤال. وفي', d=0.3, halo=False)

    p.shot('وفي هذا', -6000, 10, 1.04, 0.4, d=0.95, dt=0.45)
    p.draw(D.ribbon(900, 136), -6450, -330, cue='هذا الموسم', d=0.6, wash_d=0.4)
    p.text('غرفة الفرص · الموسم 2', -6000, -266, 76, cue='الموسم', d=0.8, halo=False)
    p.draw(D.talkkey(), -5900, 40, cue='المحادثة', dt=-0.1, d=0.8, wash_d=0.6, z=4, moves=[dict(cue='فتحت', dt=-0.15, x=-190, y=30, d=0.45)])
    swinging(p, -6480, -80, 220, 420, TEAL, [dict(cue='فتحت', dt=0.2, to=1, d=0.8)], cue='من غرفة', dt=0.0, d=0.8)
    p.draw(D.ground(900, SAND, 26), -6700, 344, cue='المحادثة', d=0.3, wash_d=0.5, z=1)
    p.text('المحادثة اللي فتحت الأبواب', -5980, 440, 72, cue='المحادثة', d=1.2, font='note')

    p.shot('كل ملف', -8040, 70, 1.12, -0.4, d=1.0)
    for i, (n, c) in enumerate((('06', OCHRE), ('07', ROSE), ('08', TEAL), ('09', BLUE), ('10', DUSK))):
        x = -7420 - 310 * i
        p.draw(D.folder(256, 190, c), x - 128, -60, cue='كل ملف', dt=0.1 + 0.22 * i, d=0.35, wash_d=0.35)
        p.text(n, x, 56, 84, cue='كل ملف', dt=0.3 + 0.22 * i, d=0.18, halo=False)
    p.text('كل ملف… نوع واحد من المحادثات', -8040, 270, 66, cue='نوع', d=1.0, font='note', moves=[dict(cue='اليوم', a=0.25, d=0.3)])
    p.shot('اليوم', -7470, -70, 1.52, 0.8, d=0.8)
    p.text('اليوم', -7180, -230, 66, cue='اليوم', d=0.3, font='note')
    p.text('السؤال', -7480, -230, 132, cue='السؤال. والكلام', dt=-0.1, d=0.4, mark='السؤال')
    p.draw(D.ring(330, 260), -7586, -94, cue='السؤال. والكلام', dt=0.35, d=0.45, z=4)

    p.shot('والكلام', -10280, -120, 1.12, -0.6, d=1.0)
    p.draw(D.bubble(660, 400, 'left'), -10610, -366, cue='والكلام', dt=0.2, d=0.6, wash_d=0.5, until='معلّم')
    p.text('لك', -10280, -150, 230, cue='لك… إذا', dt=-0.05, d=0.25, c=CORAL, until='معلّم')
    p.draw(D.ticks(180, 9, -170, -10, 46), -10280, -120, cue='لك… إذا', dt=0.15, d=0.3, until='معلّم')
    p.shot('معلّم', -10284, 130, 1.18, 0.3, d=1.1)
    who = (('معلّم', D.book(), 0.62, BLUE), ('صانع محتوى', D.camera(), 0.68, DUSK), ('فني', D.wrench(), 0.70, OCHRE), ('كاتب', D.pen(), 0.72, GREEN), ('منسّق مشاريع', D.clipboard(), 0.58, ROSE))
    size = {0: (146, 94), 1: (143, 112), 2: (87, 118), 3: (96, 108), 4: (93, 125)}
    for i, (t, a, s, c) in enumerate(who):
        x, cue = -9760 - 262 * i, t.split(' ')[0]
        p.person(x, 390, 364, cue=cue, c=c, poses=[(None, 'wave'), (who[i + 1][0].split(' ')[0] if i < 4 else 'وبدايتك', 'hands', 0, 0.05 if i < 4 else -0.7)])
        p.draw(a, x - size[i][0] / 2, -30 - size[i][1], cue=cue, dt=0.12, d=0.4, s=s, wash_d=0.35)
        p.text(t, x, 458 + (0 if i % 2 == 0 else 0), 50 if len(t) < 9 else 42, cue=cue, dt=0.05, d=0.35, font='note', w=700)
    p.draw(D.ground(1500, SAND, 26), -11040, 396, cue='معلّم', d=0.4, wash_d=0.6, z=1)

    p.shot('وبدايتك', -12080, 60, 1.18, -0.5, d=1.0)
    p.draw(D.blob(620, 520, GREEN, 0.26), -12390, -60, cue='وبدايتك', d=0, wash_d=0.9, z=0, sound='none')
    p.draw(D.sprout(), -12080, 330, cue='وبدايتك', dt=0.2, d=1.0, s=1.9, wash_d=0.7)
    p.text('بدايتك… على قدها', -12080, -210, 82, cue='وبدايتك', dt=0.15, d=1.2)
    p.shot('ما عندك', -12960, 40, 1.06, 0.5, d=0.95)
    for i, x in enumerate((-12610, -12470)):
        p.person(x, 140, 220, cue='لا علاقات', dt=0.08 * i, tone=PALE, poses=[(None, 'hands')])
    p.draw(D.cross(300, 230), -12690, -90, cue='علاقات', dt=0.35, d=0.3, z=4)
    p.text('علاقات', -12540, 250, 60, cue='علاقات', d=0.3, font='note')
    p.draw(D.note(270, 134), -13085, -30, cue='ولا فلوس', d=0.35, wash_d=0.3)
    p.draw(D.cross(300, 200), -13100, -62, cue='فلوس… ولا', dt=0.12, d=0.25, z=4)
    p.text('فلوس', -12950, 250, 60, cue='فلوس… ولا', d=0.25, font='note')
    p.draw(D.emptybox(), -13500, -40, cue='ولا شي', d=0.35, wash_d=0.3)
    p.text('ولا شي', -13376, 250, 60, cue='شي. هذا', d=0.3, font='note')

    p.shot('هذا الملف', -15000, 0, 1.06, 0, d=1.0, drift=1.5)
    p.draw(D.blob(1500, 760, OCHRE, 0.28), -15750, -380, cue='هذا الملف', d=0, wash_d=1.0, z=0, sound='none')
    p.text('الملف 06', -15000, -220, 92, cue='السادس', dt=-0.2, d=0.5, font='note')
    p.draw(D.ribbon(980, 210), -15490, -110, cue='السادس', d=0.6, wash_d=0.4)
    p.text('سر السؤال', -15000, -10, 158, cue='سر السؤال', d=0.7, mark='السؤال', halo=False)
    p.draw(D.ticks(700, 7, -30, -150, 60), -15000, 240, cue='السؤال.@2', dt=0.35, d=0.4)
    return p


DOORS = [(720, TEAL), (300, OCHRE), (-120, ROSE), (-540, BLUE), (-960, DUSK)]


def corridor():
    p = Page('corridor', 3)
    w, h, top, floor = 236, 440, -140, 300
    p.shot(None, 1130, 90, 1.35, -0.5)
    p.shot('بيكون', 60, 10, 0.80, 0.3, d=1.7)
    p.draw(D.wall(2560, 640), -1190, floor, dt=-0.4, d=1.2, wash_d=1.2, wash_dt=-0.3, z=0, frm=(0.95, 0.5))
    for i, x in enumerate((640, 20, -640)):
        p.draw(D.lamp(56), x, -340, cue='ممر', dt=0.15 * i, d=0.4, wash_d=0.6, z=1)
    p.person(1190, 326, 330, dt=0.1, c=YELLOW, flip=True, until='الأول', until_dt=0.25, poses=[(None, 'look'), ('يلا', 'stand', -150, 0.15), ('نفتح', 'point', -150), ('الباب الأول', 'stand', -330, 0.1)], z=6)
    cues = {0: [dict(cue='نفتح', dt=0.05, to=1, d=0.8)], 1: [dict(cue='ولو', dt=-0.2, to=0.55, d=0.6), dict(cue='ينقفل', dt=0.05, to=0, d=0.22)],
            2: [dict(cue='الثالث', dt=-0.1, to=1, d=0.7)], 4: [dict(cue='الخامس', dt=-0.1, to=1, d=0.7)]}
    for i, (x, c) in enumerate(DOORS):
        steps = cues.get(i, [dict(cue='نفتح', dt=60, to=0)])
        if i != 3:
            p.draw(D.light(w, h), x, top, cue=steps[0]['cue'], dt=steps[0]['dt'], d=0, wash_d=0.6, z=1, frm=(0.5, 0.7), sound='none', until='ينقفل' if i == 1 else None, until_dt=0.2)
        p.draw(D.doorframe(w, h), x, top, cue='خمس', dt=-0.25 + 0.13 * i, d=0.4, wash_d=0.4, z=2, quiet=True)
        p.draw(D.door(w, h, c), x, top, cue='خمس', dt=-0.12 + 0.13 * i, d=0.45, wash_d=0.4, z=3, sound='none', swing=dict(hinge='right', w=w, h=h, angle=74, steps=steps))
        p.text(str(i + 1), x + w / 2, top - 66, 66, cue='خمس', dt=0.1 + 0.13 * i, d=0.15)
    # a story behind each: a small picture over the door
    pics = [(D.car(), 0.145, 131, 44, 'نفتح'), (D.book(), 0.42, 99, 64, 'ولو'), (D.bubble(230, 126), 0.44, 101, 66, 'في الباب الثالث'), (D.camera(), 0.46, 97, 75, None), (D.letter(), 0.35, 105, 70, 'وفي الباب الخامس')]
    for i, ((x, _), (a, s, pw, ph, off)) in enumerate(zip(DOORS, pics)):
        o = dict(cue='قصة… وفي', dt=0.09 * i, until=off, until_dt=-0.1, pop=True, quiet=True)
        p.draw(D.plaque(74), x + w / 2, top + 126, d=0.22, wash_d=0.2, z=4, **o)
        p.draw(a, x + w / 2 - pw / 2, top + 126 - ph / 2, d=0.3, s=s, wash_d=0.3, z=5, **{**o, 'dt': 0.09 * i + 0.1})
    # the wrong word shuts a door
    p.shot('ولو', 330, 12, 1.42, 0.7, d=0.95)
    p.person(660, 326, 330, cue='ولو', dt=0.05, tone='rgb(98,88,80)', flip=True, until='في الباب الثالث', until_dt=0.3, poses=[(None, 'stand'), ('الشي', 'talk'), ('ينقفل', 'sad', 0, 0.2)], z=6)
    p.draw(D.bubble(250, 130, 'right'), 420, -170, cue='انقال', d=0.35, wash_d=0.3, z=5, until='في الباب الثالث', until_dt=0.3)
    p.draw(D.scribble(180, 70), 456, -138, cue='الشي', d=0.6, z=6, until='في الباب الثالث', until_dt=0.3)
    p.draw(D.lock(), DOORS[1][0] + 70, 10, cue='ينقفل', dt=0.3, d=0.25, s=0.78, wash_d=0.25, z=5, pop=True)
    # the third door: a dinner
    p.shot('في الباب الثالث', DOORS[2][0] + w / 2, 15, 1.62, -0.6, d=0.85)
    p.shot('الرجّال', 0, 1500, 1.02, 0.4, d=0.9)
    p.draw(D.blob(1500, 820, OCHRE, 0.24), -750, 1060, cue='الثالث', d=0, wash_d=0.9, z=0, sound='none')
    p.draw(D.table(), -490, 1610, cue='الثالث', dt=0.1, d=0.9, wash_d=0.6, z=5)
    for x, c, f, q in ((-330, ROSE, False, 'talk'), (330, GREEN, True, 'talk'), (0, BLUE, False, 'sit')):
        p.person(x, 1810, 400, cue='الثالث', dt=0.35, c=c, flip=f, bust=True, poses=[(None, q)] + ([('أمتع', 'cheer')] if x == 0 else [('أمتع', 'look')]), z=2)
    for x, tail in ((-560, 'right'), (340, 'left')):
        p.draw(D.bubble(230, 126, tail), x, 1180, cue='الرجّال', dt=0.25, d=0.35, wash_d=0.3)
        p.draw(D.lines_of_talk(150, 2), x + 40, 1226, cue='تكلم', dt=0.0, d=0.5, z=4, sound='none')
    p.draw(D.bubble(130, 84, 'left'), 30, 1290, cue='ما تكلم', d=0.3, wash_d=0.3, until='وطلع')
    p.draw(D.dots(3, 26, 6), 96, 1330, cue='ما تكلم', dt=0.2, d=0.2, z=4, sound='none', until='وطلع')
    p.draw(D.clockface(78), 0, 1110, cue='طول', dt=-0.3, d=0.4, wash_d=0.3)
    p.draw(D.hand(46, 7), 0, 1110, cue='طول', d=0.1, z=4, spin=dict(cue='طول', end='وطلع', turns=3), sound='none')
    p.draw(D.star(56), 0, 1350, cue='أمتع', d=0.3, wash_d=0.25, z=6, pop=True)
    p.text('أمتع واحد في السهرة', 0, 1920, 88, cue='أمتع', d=0.9, mark='أمتع')
    # the fifth: a letter
    p.shot('وفي الباب الخامس', DOORS[4][0] + w / 2, -4, 1.62, 0.6, d=1.0)
    p.shot('رسالة', -1960, 1490, 1.06, -0.4, d=0.9)
    gr = 1810
    p.draw(D.blob(1300, 700, TEAL, 0.20), -2560, 1120, cue='الخامس', d=0, wash_d=0.9, z=0, sound='none')
    p.draw(D.letter(), -2130, 1080, cue='رسالة', dt=-0.2, d=0.55, s=1.05, wash_d=0.4, z=8, moves=[dict(cue='لمؤسسة', dt=0.05, x=-480, y=-20, r=-8, d=0.6), dict(cue='علمية', dt=0.25, x=-880, y=80, s=0.55, r=4, d=0.6)])
    p.person(-1530, gr, 370, cue='اثنين', dt=-0.1, c=TEAL, flip=True, poses=[(None, 'stand'), ('يصلّحون', 'point')], z=4)
    p.person(-2330, gr, 370, cue='اثنين', dt=0.05, c=OCHRE, poses=[(None, 'stand'), ('يصلّحون', 'point')], z=4)
    p.draw(D.bicycle(), -2150, gr, cue='يصلّحون', dt=-0.2, d=1.0, s=1.0, wash_d=0.5)
    p.draw(D.wrench(), -1700, 1520, cue='يصلّحون', dt=0.15, d=0.3, s=0.62, wash_d=0.3, z=5, pop=True)
    p.text('دراجات', -1930, 1925, 74, cue='دراجات', d=0.35, font='note')
    p.draw(D.ground(2700, SAND, 30), -3900, gr + 2, cue='رسالة', dt=0.4, d=0.5, wash_d=0.7, z=1)
    p.shot('لمؤسسة', -2780, 1480, 0.90, 0.3, d=1.1)
    p.draw(D.institute(), -3560, gr - 481, cue='لمؤسسة', dt=0.0, d=0.95, wash_d=0.6)
    p.text('مؤسسة علمية مشهورة', -3220, 1925, 66, cue='علمية', dt=-0.1, d=0.8, font='note')
    p.text('التفاصيل… بعدين', -2560, 1190, 78, cue='تفاصيلها', dt=-0.1, d=0.8, font='note', mark='بعدين')
    # back to the first door, and through it
    p.shot('يلا', DOORS[0][0] + w / 2 + 30, 60, 1.28, -0.4, d=1.1)
    p.shot('الباب الأول', DOORS[0][0] + w / 2 + 6, 90, 4.4, 0, d=1.05, drift=0)
    return p


def door1():
    p = Page('door1', 4)
    p.shot(None, 40, 60, 1.16, 0.5)
    p.draw(D.blob(900, 760, BLUE, 0.28), -560, -290, d=0, wash_d=0.8, z=0, sound='none')
    p.person(-120, 440, 460, c=BLUE, poses=[(None, 'wave'), ('كان', 'hold')])
    p.draw(D.ground(620), -420, 446, d=0.3, wash_d=0.5, z=1)
    p.text('كريس', 330, 20, 150, cue='لكريس', d=0.35)
    p.text('خوينا', 330, 170, 84, cue='خوينا', d=0.35, font='note')
    p.draw(D.heart(30), 500, 176, cue='خوينا', dt=0.3, d=0.25, wash_d=0.25, pop=True)
    p.shot('كان', -760, 70, 0.96, -0.5, d=1.0)
    p.draw(D.device(), -640, 90, cue='قلت', dt=0.0, d=0.6, wash_d=0.5, s=1.1)
    p.text('أجهزة طبية', -455, 460, 64, cue='أجهزة', d=0.45, font='note')
    p.draw(D.arrow([(0, 0), (-150, -50), (-310, 0)], 34), -700, 210, cue='للمستشفيات', dt=-0.15, d=0.35, wash_d=0.3)
    for i, (x, y) in enumerate(((-1360, -60), (-1700, 140), (-1330, 250))):
        p.draw(D.hospital(), x, y - 60, cue='للمستشفيات', dt=0.12 * i - 0.1, d=0.45, s=0.40, wash_d=0.4, quiet=True)
    p.shot('والمبيعات', -2720, 30, 1.12, 0.5, d=1.0)
    p.draw(D.chart(), -2990, -170, cue='والمبيعات', dt=-0.1, d=1.1, s=1.22, wash_d=0.6)
    p.text('المبيعات', -2560, -230, 78, cue='والمبيعات', dt=0.1, d=0.45, font='note')
    p.text('ضعيفة', -2330, 60, 92, cue='ضعيفة', d=0.35, c=CORAL)
    p.shot('والفلوس', -4080, 30, 1.12, -0.5, d=1.0)
    p.draw(D.calendar(430, 400), -4380, -220, cue='والفلوس', dt=-0.15, d=0.65, wash_d=0.5)
    for i in range(3):
        p.draw(D.coin(52), -3780 + 0 * i, 150 - 112 * i, cue='والفلوس', dt=0.02 + 0.08 * i, d=0.25, wash_d=0.25, z=4 + i, until=('تكفي', 'آخر الشهر', 'الشهر أصلًا')[2 - i], until_dt=0.12)
    p.draw(D.ring(150, 110), -4420, 72, cue='آخر الشهر', dt=0.2, d=0.4, z=6)
    p.text('آخر الشهر', -4170, 290, 76, cue='آخر الشهر', d=0.45, font='note')
    p.text('0', -3780, 60, 190, cue='أصلًا', dt=-0.05, d=0.25, c=CORAL)

    g = 400
    p.shot('وفي يوم', -5700, 60, 1.0, 0.4, d=1.0)
    p.draw(D.hospital(), -5560, g - 470, cue='يوم… وهو', dt=-0.2, d=0.8, s=0.84, wash_d=0.6, z=1)
    p.text('مستشفى', -5241, g - 420, 42, cue='المستشفى… شاف', dt=-0.3, d=0.3, halo=False)
    p.draw(D.parking(2300), -7200, g + 4, cue='يوم… وهو', dt=0.0, d=0.6, wash_d=0.7, z=1)
    p.draw(D.sign(), -5790, g + 6, cue='موقف', dt=-0.1, d=0.35, wash_d=0.3)
    p.text('موقف', -5790, g - 300, 56, cue='موقف', dt=0.1, d=0.25, halo=False)
    p.person(-5990, g + 60, 350, cue='وهو في', c=BLUE, flip=True, poses=[(None, 'stand'), ('شاف الفيراري', 'look'), ('الحمراء', 'think', 0, 0.9)], z=6)
    p.shot('شاف الفيراري', -6480, 90, 1.08, -0.5, d=1.05, drift=1.6)
    p.draw(D.car(), -7240, g - 350 + 60, cue='شاف الفيراري', dt=-0.15, d=0.65, s=1.24, wash_cue='الفيراري', wash_dt=0.1, wash_d=0.8, z=5, frm=(0.9, 0.7))
    p.draw(D.drops(n=12, r=640, seed=9), -6700, g - 120, cue='الحمراء', dt=0.05, d=0, wash_d=0.4, sound='none', z=4)
    for i, (x, y) in enumerate(((-6560, -236), (-6820, -196))):
        p.draw(D.bubble(230, 170, 'right', ASK), x, y, cue='الحمراء', dt=0.95 + 0.25 * i, d=0.35, wash_d=0.35, pop=True, z=6)
        p.text('؟', x + 116, y + 80, 130, cue='الحمراء', dt=1.15 + 0.25 * i, d=0.2, halo=False, z=7)
    return p


PAGES = {'hook': hook, 'bridge': bridge, 'corridor': corridor, 'door1': door1}


def make(name):
    p = PAGES[name]()
    p.save(OUT)
    return f'{name}: {len(p.items)} drawings and words, {len(p.shots)} camera stops, {len(p.pics)} pictures'


if __name__ == '__main__':
    names = [n for n in sys.argv[1:] if n in PAGES] or list(PAGES)
    with ProcessPoolExecutor(min(4, len(names))) as pool:
        for line in pool.map(make, names):
            print(' ', line)

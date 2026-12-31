"""EP006, the 3-minute format test (31 Dec 2026): one idea, one story. Drawn on the words of the owner's cloned voice."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, DUSK, GREEN, GREY, NAVY, OCHRE, OLIVE, ROSE, SAND, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import CREAM, PALE, WHITE, cells  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
CHRIS, YOU = BLUE, YELLOW
BOB = dict(c=NAVY, tie=True)


def crossed_days(w, h, n):
    a = D.Art()
    for k in range(n):
        x, y = w - (k % 7 + 0.5) * w / 7, 58 + (k // 7 + 1.5) * (h - 70) / 5
        for q in (1, -1):
            a.line([(x - 11 * q, y - 11), (x + 11 * q, y + 11)], w=5, c=CORAL, twice=False)
    return a


def hook():
    p = Page('hook', 1)
    c = cells(p, 4)
    # the question: no degree, and in he goes
    a = c[0]
    a.shot(None, 420, 60, 1.34, -0.5)
    a.shot('يدخل شركة', 75, 10, 0.92, 0.4, d=1.0)
    a.blob(420, 80, 900, 760, BLUE, 0.26, None)
    a.ground(-930, 930, 412)
    a.person(400, 432, 440, None, c=CHRIS, flip=True, poses=[(None, 'stand'), ('ما عنده', 'shrug'), ('يدخل شركة', 'look'), ('بسؤالين', 'ask')])
    a.draw(D.diploma(), 640, -150, 'ما عنده', d=0.45, wash_d=0.4)
    a.cross(815, -30, 340, 250, 'جامعية', dt=0.1)
    a.text('شهادة جامعية', 790, 170, 62, 'شهادة', d=0.45, font='note')
    a.draw(D.tower(420, 700, TEAL, 6, 4, 'step'), -780, 412, 'يدخل شركة', dt=-0.1, d=0.8, wash_d=0.6)
    a.label('شركة أسهم', -570, -345, 'أسهم معروفة', 72)
    a.door(-570, 130, 150, 280, OCHRE, [dict(cue='بسؤالين', dt=0.2, to=1, d=0.7)], cue='معروفة', d=0.4, z=5)
    for i, (x, y) in enumerate(((130, -40), (-120, -150))):
        a.q(x, y, 'بسؤالين', 1.35, dt=0.25 * i, tail='right')
    # connections? no
    a = c[1]
    a.shot('أول شي', 0, 10, 1.04, -0.4, d=0.95)
    a.ground(-800, 800, 412, 'أول شي')
    a.person(520, 432, 400, 'أول شي', c=CHRIS, flip=True, poses=[(None, 'think'), ('لكنه ما', 'shrug')])
    a.text('واسطة؟', 0, -210, 170, 'واسطة', d=0.4)
    a.crowd((-140, -340, -540), 432, 340, 'واسطة', tone=PALE, poses=[(None, 'wave'), ('لكنه ما', 'stand')])
    a.cross(0, -215, 620, 240, 'أحد هناك')
    a.text('ما يعرف أحد', -340, 0, 88, 'لكنه ما', dt=0.2, d=0.6, c=CORAL)
    # experience? no
    a = c[2]
    a.shot('طيب، يمكن', 0, 10, 1.04, 0.5, d=0.95)
    a.ground(-800, 800, 412, 'طيب، يمكن')
    a.person(500, 432, 400, 'طيب، يمكن', c=CHRIS, flip=True, poses=[(None, 'look'), ('ولا عنده', 'shrug')])
    a.text('خبرة؟', 60, -210, 170, 'خبرة؟', d=0.4)
    a.draw(D.market(620, 370), -640, 10, 'طيب، يمكن', dt=0.2, d=0.7, wash_d=0.5)
    a.cross(60, -215, 560, 240, 'ولا عنده')
    a.cross(-330, 195, 560, 340, 'الأسهم.', dt=-0.1)
    # it began in a car park
    a = c[3]
    a.shot('اللي صار', 330, 60, 1.16, -0.5, d=1.0)
    a.shot('وبدأ في', 0, 20, 0.98, 0.3, d=1.1)
    a.ground(-930, 930, 412, 'اللي صار')
    a.person(520, 432, 400, 'اللي صار', c=CHRIS, flip=True, poses=[(None, 'stand'), ('وبدأ في', 'look')])
    a.text('أغرب من كذا', 260, -190, 124, 'أغرب', d=0.5, mark='أغرب')
    a.draw(D.sign(), 230, 418, 'وبدأ في', d=0.35, wash_d=0.3)
    a.text('موقف', 230, 114, 56, 'موقف', dt=0.1, d=0.25, halo=False)
    a.draw(D.car(), -900, 90, 'وبدأ في', dt=0.0, d=0.8, s=1.12, wash_cue='سيارات', wash_dt=-0.3, wash_d=0.7)
    return p


def meet():
    p = Page('meet', 2)
    c = cells(p, 10, per_row=5)
    # San Francisco
    a = c[0]
    a.shot(None, -120, 40, 0.98, 0.3)
    a.draw(D.bridge(), -900, -330, None, dt=0.1, d=1.6, wash_dt=0.3, wash_d=1.0)
    a.text('سان فرانسيسكو', -150, 322, 96, 'سان', d=0.6)
    a.text('San Francisco', -150, 446, 62, 'سان', dt=0.5, d=0.45, font='latin', en=True)
    a.text('بداية الثمانينات', 340, -330, 80, None, dt=0.3, d=0.7, font='note')
    # him
    a = c[1]
    a.shot('كريس جاردنر', 0, 20, 1.06, -0.4, d=1.0)
    a.blob(-60, 80, 1100, 760, BLUE, 0.26, 'كريس جاردنر')
    a.ground(-900, 900, 412, 'كريس جاردنر')
    a.person(0, 432, 440, 'كريس جاردنر', c=CHRIS, poses=[(None, 'wave'), ('كان يبيع', 'hold'), ('والبيع ضعيف', 'sad'), ('وعنده ولد', 'look')])
    a.names('كريس جاردنر', 'Chris Gardner', 0, -250, 'كريس جاردنر', 'جاردنر', size=104)
    a.draw(D.device(), 260, 90, 'كان يبيع', d=0.6, wash_d=0.5, s=1.1)
    a.text('أجهزة طبية', 560, 60, 68, 'أجهزة', d=0.45, font='note')
    a.draw(D.chart(), -800, -80, 'والبيع ضعيف', dt=-0.1, d=0.7, wash_d=0.4)
    a.text('البيع ضعيف', -610, 290, 68, 'ضعيف', d=0.35, c=CORAL, font='note')
    a.person(-210, 432, 230, 'ولد صغير', c=TEAL, poses=[(None, 'wave')])
    # the red car
    a = c[2]
    a.shot('وفي يوم', 380, 60, 1.12, 0.5, d=1.0)
    a.shot('شاف فيراري', -60, 40, 0.94, -0.3, d=1.0)
    a.draw(D.hospital(), 420, -110, 'وفي يوم', d=0.8, s=0.92, wash_d=0.6, z=1)
    a.text('مستشفى', 770, -60, 46, 'المستشفى', dt=-0.2, d=0.3, halo=False)
    a.ground(-1000, 1050, 412, 'وفي يوم')
    a.person(330, 438, 390, 'وفي يوم', dt=0.2, c=CHRIS, flip=True, z=6, poses=[(None, 'stand'), ('شاف فيراري', 'look')])
    a.draw(D.car(), -900, 70, 'شاف فيراري', dt=-0.1, d=0.8, s=1.2, wash_cue='حمراء', wash_dt=-0.2, wash_d=0.7, z=3)
    a.text('فيراري حمراء', -330, -250, 108, 'فيراري', dt=0.2, d=0.6)
    a.person(-60, 442, 380, 'ومعها رجّال', z=5, poses=[(None, 'stand'), ('لابس بدلة', 'hands')], **BOB)
    # what he could have said
    a = c[3]
    a.shot('كان ممكن', 0, 10, 1.04, 0.4, d=0.95)
    a.ground(-930, 900, 412, 'كان ممكن')
    a.draw(D.car(), -940, 200, 'كان ممكن', d=0.5, s=0.68, wash_d=0.4)
    a.person(-130, 432, 390, 'كان ممكن', dt=0.1, poses=[(None, 'stand'), ('أرسل سيرتك', 'talk')], **BOB)
    a.person(400, 432, 400, 'كان ممكن', dt=0.15, c=CHRIS, flip=True, poses=[(None, 'point'), ('ويمشي', 'shrug'), ('أو يطلب', 'ask'), ('أرسل سيرتك', 'sad')])
    a.line('سيارتك حلوة', 400, 10, 'يمدح', 84, 'left', until='أو يطلب')
    a.line('عندكم وظيفة؟', 400, 10, 'أو يطلب', 72, 'right', w=520, dt=0.1)
    a.line('أرسل سيرتك', -130, 10, 'أرسل سيرتك', 84, 'left')
    a.draw(D.sheet(150, 190, 6), 60, 170, 'أرسل سيرتك', dt=0.2, d=0.35, wash_d=0.25, z=6)
    # the two questions
    a = c[4]
    a.shot('لكن كريس', 0, 0, 1.0, -0.4, d=1.0)
    a.ground(-900, 900, 446, 'لكن كريس')
    a.person(-420, 466, 390, 'لكن كريس', poses=[(None, 'stand'), ('وكيف تسويها', 'think')], **BOB)
    a.person(700, 466, 400, 'لكن كريس', dt=0.1, c=CHRIS, flip=True, poses=[(None, 'stand'), ('قرّب منه', 'walk', -330, 0.0), ('وش تشتغل', 'ask', -330), ('وكيف تسويها', 'talk', -330)])
    for i, (x, t, cue) in enumerate(((440, 'وش تشتغل؟', 'وش تشتغل'), (-420, 'كيف تسويها؟', 'وكيف تسويها'))):
        a.draw(D.questioncard(680, 240), x - 340, -330, cue, dt=-0.1, d=0.35, wash_d=0.3, z=3)
        a.text(t, x, -214, 116, cue, d=0.5, halo=False, z=5)
        a.text(str(i + 1), x + 280, -30, 84, cue, dt=0.2, d=0.15, c=CORAL)
    # his name, his job
    a = c[5]
    a.shot('الرجّال طلع', 0, 10, 1.0, 0.4, d=1.0)
    a.blob(420, 60, 700, 720, NAVY, 0.20, 'الرجّال طلع')
    a.ground(-900, 900, 422, 'الرجّال طلع')
    a.person(400, 442, 430, 'الرجّال طلع', poses=[(None, 'wave'), ('وسيط أسهم', 'hold'), ('يشتري ويبيع', 'hands')], **BOB)
    a.names('بوب بريدجز', 'Bob Bridges', 400, -260, 'بوب', 'بريدجز', size=104)
    a.draw(D.market(560, 330), -720, -330, 'وسيط أسهم', d=0.7, wash_d=0.5)
    a.text('وسيط أسهم', -440, 72, 92, 'وسيط أسهم', dt=0.1, d=0.45)
    a.crowd((-640, -460, -280), 442, 260, 'أسهم للناس', dt=-0.3, tone=PALE, poses=[(None, 'ask')])
    # he explains
    a = c[6]
    a.shot('ووقف يشرح', 0, 0, 1.0, -0.4, d=1.0)
    a.ground(-900, 900, 422, 'ووقف يشرح')
    a.person(-600, 442, 420, 'ووقف يشرح', poses=[(None, 'point'), ('من وين', 'talk'), ('وإيش لازم', 'point')], **BOB)
    a.person(690, 442, 400, 'ووقف يشرح', dt=0.1, c=CHRIS, flip=True, poses=[(None, 'look'), ('وإيش لازم', 'think')])
    a.draw(D.easel(440), 60, 456, 'ووقف يشرح', dt=-0.1, d=0.3, z=1)
    a.draw(D.blackboard(760, 440), -320, -340, 'ووقف يشرح', dt=0.0, d=0.5, wash_d=0.4, z=3)
    a.text('المهنة من أولها', 60, -240, 84, 'المهنة', d=0.5, c=(255, 214, 110), halo=False)
    a.text('من وين تجي الفلوس', 60, -110, 70, 'من وين', d=0.7, c=WHITE, halo=False)
    a.text('إيش لازم تتعلم', 60, 10, 70, 'وإيش لازم', d=0.7, c=WHITE, halo=False)
    # interviews
    a = c[7]
    a.shot('وما اكتفى', 40, 10, 1.0, 0.4, d=1.0)
    a.ground(-930, 930, 412, 'وما اكتفى')
    a.person(560, 434, 400, 'وما اكتفى', poses=[(None, 'talk'), ('رتّب له', 'point')], flip=True, **BOB)
    a.person(820, 434, 390, 'وما اكتفى', dt=0.1, c=CHRIS, flip=True, poses=[(None, 'look'), ('مقابلات', 'cheer')])
    a.text('مقابلات', 560, -190, 116, 'مقابلات', d=0.45, mark='مقابلات')
    for i, (x, col, roof, tall) in enumerate(((180, GREY, 'flat', 430), (-230, SAND, 'step', 510), (-660, BLUE, 'point', 470))):
        a.draw(D.tower(230, tall, col, 5, 3, roof), x - 115, 414, 'رتّب له', dt=0.2 * i, d=0.5, wash_d=0.35, z=2)
        a.person(x - 170, 436, 250, 'مدراء،', dt=0.14 * i - 0.1, tie=True, c=(OLIVE, TEAL, DUSK)[i], poses=[(None, 'stand'), ('ناس جدد', 'wave')], z=4)
    a.text('تدرّب ناس جدد', -230, -230, 76, 'تدرّب', d=0.5, font='note')
    return p


def why():
    p = Page('why', 3)
    c = cells(p, 4)
    a = c[0]
    a.shot(None, 0, 10, 1.04, 0.3)
    a.ground(-800, 800, 412)
    a.person(-330, 432, 410, None, poses=[(None, 'stand'), ('ليش يعطي', 'talk')], **BOB)
    a.person(400, 432, 400, None, c=CHRIS, flip=True, poses=[(None, 'look')])
    a.text('ليش؟', 0, -230, 210, 'ليش يعطي', d=0.35, mark='ليش؟')
    a.draw(D.clockface(96), -650, -130, 'مشغول', dt=-0.1, d=0.4, wash_d=0.3)
    a.draw(D.hand(60, 9, CORAL), -650, -130, 'مشغول', dt=0.1, d=0.1, z=5, spin=dict(cue='مشغول', end='ما يعرفه', turns=3), sound='none')
    a.text('مشغول', -650, 60, 76, 'مشغول', d=0.3, font='note')
    a.text('غريب عنه', 620, -30, 76, 'ما يعرفه', dt=-0.2, d=0.4, font='note')
    # the experiment
    a = c[1]
    a.shot('في ألفين', 0, -20, 1.1, -0.4, d=1.0)
    a.shot('خيّروا الناس', 0, 20, 1.0, 0.4, d=0.9)
    a.study(0, -170, '2012', 'جامعة هارفارد', 'Harvard University', 'في ألفين', 'هارفارد', w=760)
    a.ground(-880, 880, 432, 'خيّروا الناس', dt=-0.2)
    a.person(0, 452, 330, 'خيّروا الناس', c=YOU, poses=[(None, 'think'), ('أو تتكلم', 'talk')])
    a.draw(D.stackcash(6, 260), 480, 400, 'تاخذ فلوس', d=0.5, wash_d=0.4)
    a.text('فلوس أكثر', 610, 40, 86, 'تاخذ فلوس', dt=0.1, d=0.4)
    a.says('أنا…', -560, 270, 360, 190, 'أو تتكلم', 96, 'right')
    a.text('تتكلم عن نفسك', -590, 110, 76, 'تتكلم عن', d=0.5)
    # 20 of every 100
    a = c[2]
    a.shot('وفي المتوسط', 0, 10, 1.0, -0.4, d=1.0)
    a.ground(-900, 900, 422, 'وفي المتوسط')
    for i in range(10):
        gone = i >= 8
        kw = dict(moves=[dict(cue='تركوا', dt=0.15 * (i - 8), x=-690, y=150, r=-6, d=0.8)]) if gone else {}
        a.draw(D.note(150, 84), 660 - 170 * (i % 5) - (0 if not gone else 0), -300 + 110 * (i // 5), 'من كل', dt=0.06 * i, d=0.25, wash_d=0.2, z=3 + (4 if gone else 0), quiet=i > 0, **kw)
    a.text('100 ريال', 400, 10, 110, 'مية', d=0.4)
    a.text('تركوا 20', -560, 170, 130, 'تركوا', dt=0.3, d=0.45, c=CORAL, mark='20')
    a.person(180, 442, 330, 'وفي المتوسط', dt=0.2, c=YOU, poses=[(None, 'hold'), ('تركوا', 'wave'), ('يحكون عن', 'talk')])
    a.text('عشان يحكون عن أنفسهم', -430, 320, 72, 'بس عشان', d=0.8, font='note')
    # so: a question is a gift
    a = c[3]
    a.shot('يعني لما', 0, 10, 1.04, 0.4, d=1.0)
    a.blob(-240, 60, 1000, 700, OCHRE, 0.24, 'يعني لما')
    a.ground(-800, 800, 422, 'يعني لما')
    a.person(480, 442, 400, 'يعني لما', c=CHRIS, flip=True, poses=[(None, 'ask'), ('تعطيه', 'hold')])
    a.person(-360, 442, 410, 'يعني لما', dt=0.1, poses=[(None, 'look'), ('شي يحبه', 'cheer'), ('ويمكن', 'talk')], **BOB)
    a.q(330, -70, 'تسأل إنسان', 1.3, tail='right', until='تعطيه')
    a.draw(D.gift(190, 170), 180, 170, 'تعطيه', dt=-0.1, d=0.4, wash_d=0.3, pop=True, z=6, moves=[dict(cue='شي يحبه', dt=0.0, x=-340, y=40, d=0.6)])
    a.text('السؤال هدية', 20, -260, 128, 'أنت تعطيه', d=0.6, mark='هدية')
    for i, (x, y) in enumerate(((-620, -70), (-120, -90))):
        a.bubble(x, y, 260, 130, 'ويمكن', 'right' if i == 0 else 'left', dt=0.3 * i)
        a.draw(D.lines_of_talk(150, 2), x - 75, y - 24, 'ويمكن', dt=0.2 + 0.3 * i, d=0.4, z=5, sound='none')
    return p


def test():
    p = Page('test', 4)
    c = cells(p, 6)
    a = c[0]
    a.shot(None, 0, 10, 1.04, -0.3)
    a.ground(-800, 800, 422)
    a.door(-80, -100, 280, 520, TEAL, [dict(cue='فتح الباب', dt=0.0, to=1, d=0.7)], cue=None, d=0.6)
    a.person(-460, 442, 400, None, poses=[(None, 'point')], **BOB)
    a.person(560, 442, 400, None, dt=0.2, c=CHRIS, flip=True, poses=[(None, 'stand'), ('والدخول', 'walk', -220, 0.0), ('على كريس', 'look', -220)])
    a.text('بوب فتح', -500, -110, 92, 'فتح الباب', d=0.35)
    a.text('والدخول عليك', 430, -110, 92, 'والدخول', d=0.45, mark='عليك')
    # ten days
    a = c[1]
    a.shot('وقبل مقابلته', 0, 0, 1.04, 0.5, d=1.0)
    a.draw(D.calendar(320, 290), 440, -270, 'وقبل مقابلته', d=0.5, wash_d=0.4)
    a.text('دين ويتر', -540, -250, 84, 'دين ويتر', d=0.4)
    a.text('Dean Witter', -540, -160, 56, 'دين ويتر', dt=0.3, d=0.4, font='latin', en=True)
    a.person(-130, 420, 420, 'وقبل مقابلته', dt=0.2, c=CHRIS, poses=[(None, 'stand'), ('انحبس', 'sad'), ('ما قدر', 'shrug')], z=2)
    a.draw(D.bars(480, 500), -370, -70, 'انحبس', d=0.18, wash_d=0.25, z=6, sound='thud')
    a.draw(crossed_days(320, 290, 10), 440, -270, 'عشرة أيام', dt=-0.1, d=0.75, z=4)
    a.text('10 أيام', 600, 90, 116, 'عشرة أيام', d=0.35, c=CORAL)
    for i, (x, y, r) in enumerate(((250, 168, -8), (390, 200, 6), (530, 172, 12), (660, 206, -5))):
        a.draw(D.ticket(), x, y, 'مخالفات', dt=0.14 * i, d=0.25, wash_d=0.2, z=4 + i, sound='paper', moves=[dict(cue='مخالفات', dt=0, r=r, d=0.01)])
    a.text('مخالفات مواقف', 480, 424, 60, 'مخالفات', dt=0.1, d=0.5, font='note')
    # the interview
    a = c[2]
    a.shot('طلع من', 0, 10, 1.0, -0.4, d=1.0)
    a.draw(D.sun(56), 700, -170, 'وثاني يوم', d=0.35, wash_d=0.3)
    a.ground(-930, 930, 440, 'طلع من')
    a.draw(D.meeting(700), -820, 220, 'قدام المدير', dt=-0.3, d=0.6, wash_d=0.4, z=4)
    a.person(-480, 372, 340, 'قدام المدير', dt=-0.2, bust=True, tie=True, c=OLIVE, z=2, poses=[(None, 'look'), ('انمسك فيها', 'think')])
    a.person(760, 460, 430, 'طلع من', dt=0.1, c=CHRIS, flip=True, z=5, poses=[(None, 'stand'), ('وثاني يوم', 'walk', -460, 0.0), ('بنفس الملابس', 'hands', -460), ('تخيل', 'sad', -460)])
    a.draw(D.stains(), 272, 180, 'بنفس الملابس', d=0, wash_d=0.35, z=6)
    a.ring(300, 226, 250, 250, 'بنفس الملابس', dt=0.1)
    a.text('نفس الملابس', 300, -90, 104, 'بنفس الملابس', dt=0.05, d=0.5)
    a.text('الموعد؟', -480, -230, 104, 'غيره كان', dt=0.1, d=0.4)
    a.cross(-480, -235, 380, 170, 'بيعتذر', dt=0.1)
    # accepted
    a = c[3]
    a.shot('ومع كذا', 0, 0, 1.12, 0.5, d=0.9)
    a.blob(0, 60, 1300, 760, GREEN, 0.26, 'ومع كذا')
    a.ground(-640, 640, 412, 'ومع كذا')
    a.person(-330, 420, 440, 'ومع كذا', c=CHRIS, poses=[(None, 'stand'), ('قبلوه', 'cheer')])
    a.draw(D.rubber(620, 210, GREEN), -20, -200, 'قبلوه', d=0.15, z=5, pop=True, sound='thud')
    a.text('انقبل', 290, -105, 170, 'قبلوه', dt=0.05, d=0.2, c=GREEN, z=6)
    a.text('برنامج التدريب', 290, 130, 78, 'برنامج التدريب', d=0.55, font='note')
    # no home
    a = c[4]
    a.shot('بعدها عاش', 330, 20, 1.14, -0.4, d=1.0)
    a.ground(-930, 900, 420, 'بعدها عاش')
    a.person(300, 440, 400, 'بعدها عاش', c=CHRIS, poses=[(None, 'stand'), ('بدون بيت', 'sad')])
    a.person(430, 440, 220, 'وولده', c=TEAL, poses=[(None, 'stand'), ('بدون بيت', 'look')])
    a.draw(D.house(), 570, -230, 'بدون بيت', dt=-0.2, d=0.4, s=0.82, wash_d=0.3)
    a.cross(710, -90, 330, 270, 'بدون بيت', dt=0.3)
    a.text('قرابة سنة', 170, -170, 100, 'قرابة سنة', d=0.45, c=CORAL)
    a.shot('ليلة في ملجأ', -390, 40, 1.02, 0.5, d=0.95)
    a.draw(D.bunk(), -330, 420, 'ليلة في ملجأ', d=0.55, wash_d=0.4)
    a.text('ملجأ', -120, 60, 72, 'ملجأ،', d=0.3, font='note')
    a.draw(D.train(), -1130, 200, 'وليلة في', d=0.55, s=0.72, wash_d=0.4)
    a.door(-560, 60, 170, 340, BLUE, None, cue='حمّام', d=0.4, glow=False)
    a.text('حمّام المحطة', -780, -60, 72, 'حمّام', d=0.5, font='note')
    a.draw(D.moon(44), -560, -240, 'ليلة في ملجأ', dt=0.3, d=0.3, wash_d=0.3)
    # he studies and passes
    a = c[5]
    a.shot('وكان يذاكر', 0, 0, 1.08, -0.5, d=0.95)
    a.ground(-800, 800, 420, 'وكان يذاكر')
    a.person(-340, 440, 430, 'وكان يذاكر', c=CHRIS, poses=[(None, 'hold'), ('ونجح في', 'cheer')])
    a.draw(D.book(), -740, 280, 'وكان يذاكر', d=0.4, wash_d=0.3)
    a.draw(D.sheet(380, 480, 7), 180, -190, 'ونجح في', dt=-0.2, d=0.45, wash_d=0.35)
    a.label('اختبار الرخصة', 370, -262, 'اختبار الرخصة', 60)
    for i in range(4):
        a.draw(D.tick(50), 470, -90 + 82 * i, 'اختبار الرخصة', dt=0.1 + 0.14 * i, d=0.2, z=6)
    a.text('من أول محاولة', -320, -150, 110, 'من أول', d=0.5, mark='أول محاولة')
    return p


def close():
    p = Page('close', 5)
    c = cells(p, 6)
    a = c[0]
    a.shot(None, 330, 0, 1.12, 0.4)
    a.ground(-900, 900, 420)
    a.draw(D.tower(300, 520, TEAL, 5, 3, 'step'), 330, 420, None, dt=0.1, d=0.7, wash_d=0.5)
    a.text('1987', 90, -170, 150, 'وسبعة وثمانين', dt=-0.3, d=0.5, c=CORAL)
    a.person(150, 440, 390, None, dt=0.4, c=CHRIS, tie=True, poses=[(None, 'stand'), ('شركة باسمه', 'cheer')])
    a.draw(D.box(300, 96, CREAM), 330, -20, 'شركة باسمه', dt=0.0, d=0.3, wash_d=0.25, z=5)
    a.text('جاردنر', 480, 26, 66, 'شركة باسمه', dt=0.2, d=0.3, halo=False, z=6)
    a.shot('وبعدها بسنين', -570, 10, 1.10, -0.4, d=0.95)
    a.draw(D.clapper(440, 340), -760, -110, 'وبعدها بسنين', dt=0.2, d=0.5, wash_d=0.4)
    a.text('2006', -540, 130, 130, 'صارت فيلم', d=0.4, c=WHITE, halo=False)
    a.text('The Pursuit of Happyness', -540, 320, 58, 'صارت فيلم', dt=0.3, d=0.6, font='latin', en=True)
    # the second question
    a = c[1]
    a.shot('لو ترجع', 0, 10, 1.0, 0.4, d=1.0)
    for i, (x, t) in enumerate(((440, 'وش تشتغل؟'), (-420, 'كيف تسويها؟'))):
        a.draw(D.questioncard(680, 240), x - 340, -330, 'لو ترجع', dt=0.15 * i, d=0.4, wash_d=0.3)
        a.text(t, x, -214, 116, 'لو ترجع', dt=0.2 + 0.15 * i, d=0.4, halo=False)
    a.ring(-420, -210, 780, 340, 'الثاني', dt=0.0)
    a.draw(D.arrow([(0, 0), (-10, 50), (0, 100)], 30), 440, -60, 'الأول جوابه', d=0.3, wash_d=0.25)
    a.text('وسيط أسهم', 440, 130, 96, 'وسيط أسهم', d=0.4)
    a.text('جواب من كلمتين', 440, 250, 66, 'كلمتين', dt=0.1, d=0.5, font='note')
    a.draw(D.arrow([(0, 0), (-10, 50), (0, 100)], 30), -420, -30, 'أما', d=0.3, wash_d=0.25)
    a.person(-650, 432, 320, 'أما', dt=0.1, poses=[(None, 'talk')], **BOB)
    a.draw(D.openbook(420), -540, 190, 'يعلّمك', dt=-0.1, d=0.6, wash_d=0.4)
    a.text('يعلّمك', -330, 130, 104, 'يعلّمك', d=0.35, mark='يعلّمك')
    # you, and the one ahead of you
    a = c[2]
    a.shot('فإذا قابلت', 0, 10, 1.04, -0.4, d=1.0)
    a.ground(-850, 850, 422, 'فإذا قابلت')
    a.draw(D.steps(3, 180, 80), -480, 422, 'سبقك', dt=-0.3, d=0.5, wash_d=0.4, z=1)
    a.person(-60, 442, 400, 'فإذا قابلت', c=OLIVE, poses=[(None, 'stand'), ('كيف جبت', 'think'), ('واسمعه', 'talk')])
    a.person(480, 442, 400, 'فإذا قابلت', dt=0.15, c=YOU, flip=True, poses=[(None, 'wave'), ('خلّي طلبك', 'stand'), ('اسأله', 'ask'), ('واسمعه', 'look')])
    a.text('طلبك بعدين', 480, -120, 100, 'خلّي طلبك', d=0.45, c=CORAL, until='اسأله')
    a.line('كيف جبت\nأول عميل؟', 480, 20, 'كيف جبت', 92, 'left', c=(255, 222, 122))
    a.draw(D.ear(150), 690, 60, 'واسمعه', d=0.35, wash_d=0.3)
    a.text('اسمع للآخر', 660, 270, 70, 'واسمعه', dt=0.1, d=0.4, font='note')
    # what you take, what you leave
    a = c[3]
    a.shot('بتاخذ منه', 0, 10, 1.04, 0.4, d=1.0)
    a.ground(-850, 850, 422, 'بتاخذ منه')
    a.person(420, 442, 400, 'بتاخذ منه', c=YOU, flip=True, poses=[(None, 'hold'), ('انطباع', 'wave')])
    a.person(-420, 442, 400, 'بتاخذ منه', dt=0.1, c=OLIVE, poses=[(None, 'point'), ('جاي تتعلم', 'cheer')])
    a.draw(D.closedbook(170, 220, TEAL), -260, 150, 'بتاخذ منه', dt=0.2, d=0.4, wash_d=0.3, z=6, moves=[dict(cue='درس', dt=0.0, x=440, y=0, d=0.7)])
    a.text('درس بسنين', 420, -150, 112, 'درس دفع', d=0.45, mark='بسنين')
    a.draw(D.heart(56), -420, -20, 'انطباع', d=0.35, wash_d=0.3, pop=True)
    a.text('جاي تتعلم', -420, -170, 112, 'جاي تتعلم', dt=-0.1, d=0.45)
    # back to the car park: he came in knowing nobody
    a = c[4]
    a.shot('كريس دخل', 200, 30, 1.14, -0.4, d=1.0)
    a.shot('وطلع منه', -120, 20, 0.98, 0.3, d=1.4, drift=1.8)
    a.ground(-1000, 950, 412, 'كريس دخل')
    a.draw(D.sign(), 690, 418, 'كريس دخل', d=0.35, wash_d=0.3)
    a.text('موقف', 690, 114, 56, 'الموقف', d=0.25, halo=False)
    a.person(400, 434, 410, 'كريس دخل', c=CHRIS, flip=True, z=6, poses=[(None, 'stand'), ('ما يعرف', 'shrug'), ('وطلع منه', 'walk', -170, 0.0), ('يعرف بوب', 'wave', -170)])
    a.text('ما يعرف أحد', 330, -150, 104, 'ما يعرف', d=0.5, until='وطلع منه')
    a.draw(D.car(), -960, 60, 'وطلع منه', dt=-0.3, d=0.8, s=1.2, wash_dt=0.2, wash_d=0.7, z=3)
    a.person(-110, 438, 400, 'وطلع منه', dt=0.1, z=5, poses=[(None, 'stand'), ('يعرف بوب', 'wave')], **BOB)
    a.text('يعرف بوب', 40, -220, 150, 'يعرف بوب', d=0.45, mark='بوب')
    return p


PAGES = {'hook': hook, 'meet': meet, 'why': why, 'test': test, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

"""EP006, the 3-minute format test, second version (31 Dec 2026): one road from the car park to his own company. The same two
people and the same car; the camera only goes forward (right to left), and the study happens beside the car."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, DUSK, GREEN, GREY, NAVY, OLIVE, SAND, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, WHITE, Cell  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
CHRIS, YOU = BLUE, YELLOW
BOB = dict(c=NAVY, tie=True)
G = 412  # the road


def road(p, n, w=1900):
    """n stops along one road, right to left."""
    c = [Cell(p, -w * i, 0) for i in range(n)]
    return c


def crossed_days(w, h, n):
    a = D.Art()
    for k in range(n):
        x, y = w - (k % 7 + 0.5) * w / 7, 58 + (k // 7 + 1.5) * (h - 70) / 5
        for q in (1, -1):
            a.line([(x - 11 * q, y - 11), (x + 11 * q, y + 11)], w=5, c=CORAL, twice=False)
    return a


def park(a, cue, **k):
    """The car park, always the same: his car on the left, the sign on the right."""
    a.ground(-1000, 1000, G, cue)
    a.draw(D.car(), -930, 82, cue, dt=0.05, d=0.7, s=1.14, wash_d=0.7, z=3, **k)
    a.draw(D.sign(), 790, G + 6, cue, d=0.35, wash_d=0.3)
    a.text('موقف', 790, G - 298, 56, cue, dt=0.2, d=0.25, halo=False)


def hook():
    p = Page('hook', 1)
    a, b = road(p, 2)
    a.shot(None, 360, 60, 1.3, -0.4)
    a.ground(-1000, 1000, G)
    a.person(400, G + 22, 420, None, c=CHRIS, flip=True, z=6, poses=[(None, 'shrug'), ('ولا يعرف', 'sad'), ('وقّف صاحب', 'ask'), ('وبعدها دخل', 'walk', -120, 0.0), ('ما طلب', 'talk', -120), ('بقول لك', 'stand', -120)])
    a.draw(D.note(210, 116), -130, -190, 'فلوسه', dt=-0.05, d=0.35, wash_d=0.3, until='وقّف صاحب')
    a.cross(-25, -132, 270, 180, 'تكفيه،', dt=0.1, until='وقّف صاحب')
    a.draw(D.diploma(), 640, -200, 'بدون شهادة', dt=-0.05, d=0.35, wash_d=0.3, s=0.85, until='وقّف صاحب')
    a.cross(788, -100, 290, 210, 'جامعية،', dt=0.1, until='وقّف صاحب')
    a.text('ما يعرف أحد', 770, 130, 72, 'ولا يعرف', d=0.4, c=CORAL, until='وقّف صاحب')
    a.shot('وقّف صاحب', 0, 20, 0.98, 0.3, d=0.9)
    a.draw(D.car(), -930, 82, 'وقّف صاحب', dt=0.0, d=0.6, s=1.14, wash_d=0.6, z=3)
    a.person(-60, G + 26, 400, 'وقّف صاحب', dt=0.15, z=5, poses=[(None, 'stand'), ('سأله سؤالين', 'think')], **BOB)
    a.draw(D.sign(), 790, G + 6, 'في موقف', dt=-0.1, d=0.35, wash_d=0.3)
    a.text('موقف', 790, G - 298, 56, 'في موقف', dt=0.1, d=0.25, halo=False)
    # where it took him
    b.shot('وبعدها دخل', 0, 0, 1.0, -0.4, d=0.9)
    b.ground(-1000, 1000, G, 'وبعدها دخل')
    b.draw(D.tower(560, 720, TEAL, 6, 5, 'step'), -280, G, 'وبعدها دخل', d=0.6, wash_d=0.5)
    b.label('شركة أسهم', 0, -345, 'عالم الأسهم', 76)
    b.door(0, 112, 170, 300, YELLOW, [dict(cue='بابه.', dt=-0.1, to=1, d=0.5)], cue='وبعدها دخل', dt=0.3, d=0.4, z=5)
    # what he did not ask for, and what he asked
    a.shot('ما طلب', 40, 10, 1.06, 0.3, d=0.9)
    a.draw(D.stackcash(3, 200), 300, -140, 'ما طلب', d=0.35, wash_d=0.3, until='سأله سؤالين')
    a.cross(415, -200, 330, 210, 'ريال.', until='سأله سؤالين')
    a.draw(D.briefcase(), -240, -330, 'ولا طلب', d=0.35, wash_d=0.3, until='سأله سؤالين')
    a.cross(-130, -250, 330, 230, 'وظيفة.', until='سأله سؤالين')
    for i, (x, y) in enumerate(((330, -150), (60, -190))):
        a.q(x, y, 'سأله سؤالين،', 1.35, dt=0.2 * i, tail='right')
    a.text('وش قال له؟', -470, -170, 112, 'بقول لك', dt=0.15, d=0.45, mark='قال له؟')
    return p


def meet():
    p = Page('meet', 2)
    a, b, c = road(p, 3)
    # him, at the hospital
    a.shot(None, 60, 20, 1.04, 0.3)
    a.ground(-1000, 1000, G)
    a.person(60, G + 22, 430, None, c=CHRIS, z=6, poses=[(None, 'wave'), ('يلف على', 'hold'), ('والبيع تعبان', 'sad'), ('وعنده ولد', 'look')])
    a.names('كريس جاردنر', 'Chris Gardner', 60, -260, None, None, size=112, dt=0.1)
    a.text('سان فرانسيسكو', -560, -190, 76, 'سان', d=0.45, font='note')
    a.text('بداية الثمانينات', -560, -80, 66, 'بداية', d=0.5, font='note')
    a.draw(D.hospital(), 420, -30, 'يلف على', d=0.6, s=0.8, wash_d=0.5, z=1)
    a.draw(D.device(), -480, 105, 'أجهزة', dt=-0.15, d=0.5, wash_d=0.4, s=1.05)
    a.text('البيع تعبان', -560, 30, 80, 'والبيع تعبان', d=0.35, c=CORAL)
    a.person(-110, G + 22, 230, 'وعنده ولد', c=TEAL, z=6, poses=[(None, 'wave')])
    # the car
    b.shot('يوم من', 60, 10, 1.0, -0.3, d=1.0)
    park(b, 'يوم من', wash_cue='حمراء.', wash_dt=-0.3)
    b.person(460, G + 26, 410, 'يوم من', dt=0.1, c=CHRIS, flip=True, z=6, poses=[(None, 'stand'), ('يلقى قدامه', 'look'), ('هنا أغلب', 'think'), ('كريس قال', 'walk', -90, 0.0), ('وش تشتغل', 'ask', -90), ('وكيف تسويها', 'talk', -90)])
    b.text('فيراري حمراء', -420, -110, 112, 'فيراري حمراء', dt=0.1, d=0.5, until='هنا أغلب')
    b.person(-60, G + 28, 400, 'وراعيها', z=5, poses=[(None, 'stand'), ('ولا شي.', 'shrug'), ('أرسل سيرتك', 'talk'), ('وش تشتغل', 'look'), ('وكيف تسويها', 'think')], **BOB)
    # two mistakes, on the same spot
    b.text('غلطتين', -330, -190, 130, 'هنا أغلب', dt=0.1, d=0.4, c=CORAL, until='بيقول لك')
    b.line('سيارتك حلوة', 460, 10, 'سيارتك حلوة', 80, 'left', until='أو:')
    b.cross(330, -90, 460, 170, 'ولا شي.', until='أو:')
    b.line('عندك لي وظيفة؟', 460, 10, 'أو:', 74, 'left', dt=0.1, w=520, until='كريس قال')
    b.line('أرسل سيرتك', -60, 10, 'أرسل سيرتك', 78, 'left', until='كريس قال')
    b.cross(290, -90, 540, 170, 'وانتهى', until='كريس قال')
    # the two questions
    b.draw(D.questioncard(620, 210), 130, -350, 'وش تشتغل', dt=-0.1, d=0.3, wash_d=0.3)
    b.text('1. وش تشتغل؟', 440, -248, 92, 'وش تشتغل', d=0.4, halo=False)
    b.draw(D.questioncard(660, 210), -640, -350, 'وكيف تسويها', dt=-0.1, d=0.3, wash_d=0.3)
    b.text('2. كيف تسويها؟', -310, -248, 92, 'وكيف تسويها', d=0.4, halo=False)
    b.shot('السؤال الأول', 60, -20, 1.03, 0.3, d=0.8)
    b.ring(440, -245, 700, 270, 'السؤال الأول', until='الثاني هو')
    b.ring(-310, -245, 750, 280, 'الثاني هو')
    b.draw(D.arrow([(0, 0), (-170, -30), (-340, 0)], 40), -330, 20, 'حرّكها.', dt=-0.1, d=0.35, wash_d=0.3, z=7)
    return p


def why():
    p = Page('why', 3)
    a, b = road(p, 2)
    # you, on the same spot
    a.shot(None, 60, 10, 1.03, -0.3)
    park(a, None)
    a.person(430, G + 26, 410, None, c=YOU, flip=True, z=6, poses=[(None, 'stand'), ('بتعطيه كلمتين', 'shrug'), ('بتحكي له', 'talk'), ('خذ مبلغ', 'think'), ('خسروا', 'wave'), ('يتكلمون!', 'talk')], until='وأظن هذا')
    a.text('أنت', 610, 60, 76, 'نفسك.', d=0.25, font='note', until='وأظن هذا')
    a.person(-60, G + 26, 400, 'لو أحد', tone=PALE, z=5, poses=[(None, 'ask'), ('بتحكي له', 'look')], until='وأظن هذا')
    a.says('كيف وصلت؟', -230, -130, 480, 170, 'كيف وصلت', 88, 'right', c=ASK, until='هارفارد')
    a.bubble(300, -120, 330, 150, 'بتحكي له', 'right', until='هارفارد')
    a.draw(D.lines_of_talk(230, 3), 185, -160, 'من البداية', dt=-0.3, d=0.5, z=5, sound='none', until='هارفارد')
    # the test: the same person, with money on the table
    a.says('تكلم عن نفسك', 400, -110, 480, 160, 'تكلم عن', 74, 'right', until='وأظن هذا')
    a.draw(D.stackcash(3, 230), -420, -30, 'أو خذ', d=0.4, wash_d=0.35, z=6, until='وأظن هذا')
    a.text('مبلغ أكبر', -290, 36, 70, 'مبلغ أكبر', d=0.35, until='وأظن هذا')
    a.text('جامعة هارفارد', -300, -250, 66, 'هارفارد', d=0.4, font='note', until='وفي المتوسط')
    a.shot('وفي المتوسط', 60, -10, 1.06, 0.3, d=0.8)
    a.text('خسروا 20 من كل 100', 20, -270, 116, 'خسروا', d=0.7, c=CORAL, mark='20', until='وأظن هذا')
    # so did the man with the car
    a.person(-60, G + 28, 400, 'وأظن هذا', dt=0.1, z=6, poses=[(None, 'stand'), ('بوب', 'wave'), ('يبيع ويشتري', 'hands')], **BOB)
    a.person(430, G + 26, 410, 'وأظن هذا', dt=0.15, c=CHRIS, flip=True, z=6, poses=[(None, 'look')])
    a.names('بوب بريدجز', 'Bob Bridges', -60, -260, 'بوب', 'بريدجز', size=112)
    a.text('وسيط أسهم', 470, -130, 80, 'يبيع ويشتري', d=0.45, font='note')
    # he explains, then the interviews
    b.shot('وقف وشرح', 0, 0, 1.0, -0.3, d=1.0)
    b.ground(-1000, 1000, G, 'وقف وشرح')
    b.person(330, G + 26, 410, 'وقف وشرح', z=5, flip=True, poses=[(None, 'talk'), ('رتّب له', 'point')], **BOB)
    b.person(700, G + 26, 400, 'وقف وشرح', dt=0.1, c=CHRIS, flip=True, z=6, poses=[(None, 'look'), ('مقابلات', 'cheer')])
    b.bubble(100, -110, 420, 180, 'وقف وشرح', 'right', dt=0.1, until='رتّب له')
    b.draw(D.lines_of_talk(300, 3), -50, -160, 'الشغلة كلها', dt=-0.2, d=0.5, z=5, sound='none', until='رتّب له')
    b.text('مقابلات', 330, -190, 130, 'مقابلات', d=0.4, mark='مقابلات')
    for i, (x, col, roof, tall) in enumerate(((-60, GREY, 'flat', 430), (-400, SAND, 'step', 510), (-740, BLUE, 'point', 470))):
        b.draw(D.tower(220, tall, col, 5, 3, roof), x - 110, G, 'رتّب له', dt=0.14 * i, d=0.4, wash_d=0.35, z=2)
        b.person(x - 160, G + 24, 240, 'مدراء.', dt=0.1 * i - 0.15, tie=True, c=(OLIVE, TEAL, DUSK)[i], poses=[(None, 'wave')], z=4)
    return p


def test():
    p = Page('test', 4)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 40, 10, 1.04, 0.3)
    a.ground(-1000, 1000, G)
    a.person(560, G + 22, 410, None, c=CHRIS, flip=True, poses=[(None, 'cheer'), ('لا.', 'stand'), ('والباقي', 'look')])
    a.door(-330, -100, 280, 512, TEAL, [dict(cue='السؤال جاب', dt=0.1, to=1, d=0.6)], cue=None, d=0.5)
    a.q(130, -90, 'السؤال جاب', 1.4, tail='right')
    a.text('الموعد', -330, -190, 104, 'الموعد،', d=0.35)
    a.text('والباقي عليه', 560, -130, 100, 'والباقي', d=0.45, mark='عليه')
    # ten days
    b.shot('وقبل المقابلة', 60, 0, 1.03, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وقبل المقابلة')
    b.person(-160, G + 10, 420, 'وقبل المقابلة', c=CHRIS, z=2, poses=[(None, 'stand'), ('مسكته', 'sad'), ('وما معه', 'shrug')])
    b.draw(D.bars(480, 500), -400, -85, 'مسكته', d=0.18, wash_d=0.25, z=6, sound='thud')
    for i, (x, y, r) in enumerate(((190, 178, -8), (330, 210, 6), (470, 182, 12), (610, 214, -5))):
        b.draw(D.ticket(), x, y, 'مخالفات', dt=0.12 * i, d=0.25, wash_d=0.2, z=4 + i, sound='paper', moves=[dict(cue='مخالفات', dt=0, r=r, d=0.01)])
    b.draw(D.calendar(320, 290), 300, -270, 'عشرة أيام', dt=-0.3, d=0.35, wash_d=0.3)
    b.draw(crossed_days(320, 290, 10), 300, -270, 'عشرة أيام', dt=0.05, d=0.7, z=4)
    b.text('10 أيام', 460, 96, 120, 'عشرة أيام', d=0.35, c=CORAL)
    # he went
    c.shot('طلع، والمقابلة', 0, 10, 1.0, 0.3, d=1.0)
    c.ground(-1000, 1000, G, 'طلع، والمقابلة')
    c.person(760, G + 26, 420, 'طلع، والمقابلة', c=CHRIS, flip=True, z=5, poses=[(None, 'stand'), ('فراح لها', 'walk', -300, 0.0), ('بالملابس', 'hands', -300), ('هو راح', 'walk', -620, 0.0), ('وقبلوه', 'cheer', -620)])
    c.draw(D.meeting(560), -920, 200, 'والمقابلة', dt=0.1, d=0.5, wash_d=0.4, z=4)
    c.person(-640, 360, 330, 'والمقابلة', dt=0.2, bust=True, tie=True, c=OLIVE, z=2, poses=[(None, 'look')])
    c.text('نفس الملابس', 460, -100, 104, 'بالملابس', d=0.45, until='غيره كان')
    c.ring(460, 210, 250, 250, 'بالملابس', dt=0.1, until='غيره كان')
    c.person(-60, G + 26, 390, 'غيره كان', tone=PALE, z=3, poses=[(None, 'talk')], until='هو راح')
    c.says('أنا تعبان', -200, -90, 380, 160, 'أنا تعبان', 84, 'right', until='هو راح')
    c.text('هو راح', 140, -120, 150, 'هو راح', d=0.3, mark='راح', until='وقبلوه')
    c.draw(D.rubber(560, 200, GREEN), -140, -250, 'وقبلوه', d=0.15, z=7, pop=True, sound='thud')
    c.text('انقبل', 140, -160, 160, 'وقبلوه', dt=0.05, d=0.2, c=GREEN, z=8)
    # no home, and he studies
    d.shot('وبعدها صارت', 0, 20, 1.0, -0.3, d=1.0)
    d.ground(-1000, 1000, G, 'وبعدها صارت')
    d.person(560, G + 24, 400, 'وبعدها صارت', c=CHRIS, z=5, poses=[(None, 'stand'), ('بدون بيت', 'sad'), ('وهو يذاكر', 'hold'), ('ونجح.', 'cheer')])
    d.person(720, G + 24, 220, 'وولده', c=TEAL, z=5, poses=[(None, 'look'), ('ونجح.', 'cheer')])
    d.text('قرابة سنة', 610, -270, 100, 'قرابة سنة', d=0.4, c=CORAL, until='وهو يذاكر')
    d.draw(D.house(), 480, -190, 'بدون بيت', dt=-0.2, d=0.35, s=0.75, wash_d=0.3, until='وهو يذاكر')
    d.cross(610, -65, 300, 230, 'بدون بيت', dt=0.25, until='وهو يذاكر')
    d.draw(D.bunk(), -200, G, 'ينامون', d=0.5, wash_d=0.4)
    d.text('ملجأ', 20, 40, 76, 'ملجأ،', d=0.3, font='note')
    d.door(-560, 60, 190, 350, BLUE, None, cue='ومرات', d=0.4, glow=False)
    d.text('حمّام المحطة', -560, -40, 72, 'حمّام', d=0.45, font='note')
    d.draw(D.moon(48), -270, -230, 'ينامون', d=0.3, wash_d=0.3)
    d.draw(D.sheet(230, 290, 6), 180, -180, 'وهو يذاكر', dt=0.1, d=0.4, wash_d=0.3, z=6)
    d.text('الرخصة', 290, -240, 72, 'الرخصة.', d=0.3, font='note')
    d.draw(D.tick(130, GREEN, 20), 230, -90, 'ونجح.', dt=-0.1, d=0.25, z=8)
    # his own company
    e.shot('وفي ألف', 0, 0, 1.04, 0.3, d=1.0)
    e.ground(-1000, 1000, G, 'وفي ألف')
    e.draw(D.tower(520, 690, TEAL, 6, 4, 'step'), -520, G, 'وفي ألف', dt=0.1, d=0.7, wash_d=0.5)
    e.text('1987', 380, -180, 200, 'وسبعة وثمانين', dt=-0.4, d=0.4, c=CORAL)
    e.person(330, G + 24, 420, 'وفي ألف', dt=0.2, c=CHRIS, tie=True, poses=[(None, 'look'), ('وعليها اسمه', 'cheer')])
    e.label('جاردنر', -260, -330, 'وعليها اسمه', 100)
    return p


def close():
    p = Page('close', 5)
    a, b, c = road(p, 3)
    a.shot(None, 60, 10, 1.06, -0.3)
    a.ground(-1000, 1000, G)
    a.person(420, G + 24, 420, None, c=YOU, flip=True, z=5, poses=[(None, 'look'), ('بطّل', 'ask'), ('فيه واحد', 'look'), ('روح له', 'walk', -170, 0.0), ('كيف جبت', 'ask', -170), ('وبعدها اسكت', 'stand', -170), ('لا تقاطعه', 'look', -170)])
    a.text('أنت', 620, 60, 76, None, dt=0.4, d=0.25, font='note', until='روح له')
    a.text('بطّل تطلب', 40, -230, 150, 'بطّل', d=0.45, c=CORAL, until='فيه واحد')
    a.person(-330, G + 24, 420, 'فيه واحد', c=OLIVE, z=5, poses=[(None, 'stand'), ('كيف جبت', 'think'), ('وبعدها اسكت', 'talk')])
    a.text('سبقك', -330, -80, 92, 'سبقك', d=0.3, until='كيف جبت')
    a.says('كيف جبت\nأول عميل؟', 110, -180, 540, 310, 'كيف جبت', 100, 'right', c=ASK, until='لا تقاطعه')
    a.text('اسكت', 560, -90, 130, 'وبعدها اسكت', dt=0.35, d=0.3, c=CORAL, mark='اسكت')
    a.bubble(-90, -140, 420, 190, 'لا تقاطعه', 'left')
    a.draw(D.lines_of_talk(300, 3), -240, -190, 'لا تقاطعه', dt=0.15, d=1.0, z=5, sound='none')
    # do it, come back with the result
    b.shot('خذ كلامه', 40, 10, 1.04, 0.3, d=1.0)
    b.ground(-1000, 1000, G, 'خذ كلامه')
    b.person(560, G + 24, 410, 'خذ كلامه', c=YOU, flip=True, z=5, poses=[(None, 'hold'), ('وارجع له', 'walk', -450, 0.0), ('بالنتيجة', 'cheer', -450)])
    b.person(-420, G + 24, 410, 'خذ كلامه', dt=0.1, c=OLIVE, z=5, poses=[(None, 'stand'), ('الناس توقف', 'cheer')])
    b.text('طبّقه', 480, -170, 124, 'وطبّقه،', d=0.3)
    b.draw(D.arrow([(0, 0), (-150, -40), (-300, 0)], 38), 290, -150, 'وارجع له', d=0.35, wash_d=0.3)
    b.text('ارجع بالنتيجة', -400, -170, 104, 'وارجع له', dt=0.25, d=0.5, mark='بالنتيجة')
    # back where it started
    c.shot('كريس ما كان', 60, 10, 1.03, -0.3, d=1.0)
    park(c, 'كريس ما كان')
    c.person(560, G + 26, 410, 'كريس ما كان', c=CHRIS, flip=True, z=6, poses=[(None, 'shrug'), ('كان عنده سؤال', 'look'), ('وراح', 'walk', -230, 0.0), ('وقاله.', 'ask', -230)])
    c.person(-60, G + 28, 400, 'كريس ما كان', dt=0.1, z=5, poses=[(None, 'stand'), ('وقاله.', 'look')], **BOB)
    c.draw(D.note(200, 110), 330, -260, 'فلوس', d=0.3, wash_d=0.25, until='كان عنده سؤال')
    c.cross(430, -205, 280, 180, 'فلوس', dt=0.25, until='كان عنده سؤال')
    c.text('واسطة', -10, -200, 110, 'واسطة.', dt=-0.2, d=0.3, until='كان عنده سؤال')
    c.cross(-10, -205, 360, 170, 'واسطة.', dt=0.15, until='كان عنده سؤال')
    c.q(330, -100, 'كان عنده سؤال', 1.6, tail='right')
    c.text('سؤالين فتحوا له الباب', -230, -280, 104, 'وراح', dt=0.1, d=0.8, mark='سؤالين')
    return p


PAGES = {'hook': hook, 'meet': meet, 'why': why, 'test': test, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

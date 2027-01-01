"""EP001 in the v8 format: one road, from the door that said no to the same door coming back. The same two people (Brian in
blue, Yan in green), the same phone and the same computer all the way; the camera only goes forward (right to left)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, GREEN, GREY, NAVY, OCHRE, OLIVE, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, Cell  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
BRIAN, YAN, YOU = BLUE, GREEN, YELLOW
G = 412  # the road
CHAT = (203, 228, 200)


def road(p, n, w=1900):
    return [Cell(p, -w * i, 0) for i in range(n)]


def facebook(a, cue, x=-880, **k):
    """The company that said no: always the same building, on the left."""
    a.draw(D.tower(430, 640, NAVY, 5, 4, 'flat'), x, G, cue, d=0.6, wash_d=0.5, **k)
    a.label('فيسبوك', x + 215, G - 690, cue, 76, dt=0.25 + k.get('dt', 0))


def hook():
    p = Page('hook', 1)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 20, 1.04, 0.3)
    a.ground(-1000, 1000, G)
    facebook(a, None)
    a.text('2009', 560, -230, 170, 'ألفين وتسعة', d=0.4, c=CORAL, until='ودفعت')
    a.person(560, G + 24, 420, None, c=BRIAN, flip=True, z=6, poses=[(None, 'hold'), ('قدّم على', 'walk', -420, 0.0), ('ورفضوه', 'sad', -420), ('فيسبوك رجعت', 'look', -420), ('ودفعت', 'cheer', -420)])
    a.draw(D.sheet(120, 156, 5), 20, 70, 'قدّم على', dt=0.5, d=0.3, wash_d=0.25, until='وبعد أقل')
    a.draw(D.rubber(470, 180), -290, -170, 'ورفضوه', d=0.15, z=7, pop=True, sound='thud', until='فيسبوك رجعت')
    a.text('مرفوض', -55, -88, 128, 'ورفضوه', dt=0.05, d=0.2, c=CORAL, z=8, until='فيسبوك رجعت')
    a.text('أقل من 5 سنين', 540, -60, 80, 'أقل من', d=0.6, until='ودفعت')
    a.draw(D.arrow([(0, 0), (170, -50), (330, 0)], 42), -410, 20, 'فيسبوك رجعت', d=0.4, wash_d=0.3, until='ودفعت')
    a.shot('ودفعت', 60, 10, 1.06, -0.3, d=0.8)
    for i, x in enumerate((-400, -90)):
        a.draw(D.stackcash(4 - i, 210), x, G - 4, 'ودفعت', dt=0.15 * i, d=0.35, wash_d=0.3, z=4)
    a.text('19 مليار دولار', 180, -190, 150, 'تسعتعش', d=0.7, mark='19')
    a.person(480, G + 24, 400, 'مع صاحبه', dt=-0.2, c=YAN, flip=True, z=5, poses=[(None, 'cheer')])
    # a riyal a second
    b.shot('تبي تحس', 20, 0, 1.02, 0.3, d=0.9)
    b.spinning(430, 20, 220, 'تبي تحس', 'يبي لك', turns=6, dt=0.3)
    for i, (x, y) in enumerate(((20, 220), (-120, 250), (-260, 215), (-400, 245), (-540, 220))):
        b.draw(D.coin(52), x, y, 'ريال كل', dt=0.28 * i, d=0.2, wash_d=0.15, pop=True)
    b.text('ريال كل ثانية', -290, 60, 104, 'ريال كل', d=0.5, until='يبي لك')
    b.draw(D.moon(70), -130, -230, 'لا ليل', d=0.3, wash_d=0.25)
    b.draw(D.sun(64), -450, -230, 'ولا نهار', d=0.3, wash_d=0.25)
    b.text('أكثر من 2000 سنة', -360, 50, 112, 'أكثر من ألفين', d=0.6, c=CORAL, mark='2000')
    # how many people
    c.shot('طيب، كم', 20, 0, 1.02, -0.3, d=0.9)
    c.text('كم موظف؟', 0, -290, 140, 'كم موظف', d=0.4, until='خمسة وخمسين')
    c.draw(D.peoplegrid(36, 8, 44, 68), -790, -130, 'أكيد آلاف', dt=-0.35, d=0.7, wash_d=0.3, until='لا. خمسة')
    c.cross(0, 110, 1100, 480, 'لا. خمسة', dt=-0.1, d=0.3, until='خمسة وخمسين')
    c.text('55', 420, 60, 420, 'خمسة وخمسين', d=0.4, c=CORAL)
    c.draw(D.peoplegrid(11, 5, 66, 92), -680, -130, 'خمسة وخمسين', dt=0.1, d=0.6, wash_d=0.3)
    c.bubble(0, -250, 273, 203, 'كيف قلّة', 'left', ASK, pop=True, z=5)
    c.text('؟', 0, -232, 118, 'كيف قلّة', dt=0.18, d=0.2, halo=False, z=6)
    # a broken app
    d.shot('الجواب يبدأ', 0, 0, 1.06, 0.3, d=0.9)
    d.draw(D.phone(), -165, -330, 'الجواب يبدأ', d=0.45, wash_d=0.35)
    d.draw(D.smiley(86, CORAL, False), 0, -40, 'بتطبيق خربان', d=0.3, wash_d=0.25, z=5)
    d.text('خربان', 430, -30, 150, 'خربان', dt=-0.1, d=0.3, c=CORAL)
    return p


def fail():
    p = Page('fail', 2)
    a, b, c = road(p, 3)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(480, G + 24, 430, None, c=BRIAN, flip=True, z=6, poses=[(None, 'wave'), ('وطلع', 'walk', -230, 0.0), ('قالت له لا', 'shrug', -230), ('قالتها بعد', 'sad', -230)])
    a.names('براين أكتون', 'Brian Acton', 480, -270, 'براين', None, size=112, dt=0.0, until='وطلع')
    a.text('11 سنة في ياهو', -60, -60, 108, 'إحدعش سنة', d=0.6, mark='11', until='وطلع')
    a.text('يدوّر شغل', 540, -180, 104, 'يدوّر شغل', d=0.4, font='note')
    a.draw(D.tower(300, 470, TEAL, 4, 3, 'step'), -320, G, 'تويتر', dt=-0.15, d=0.4, wash_d=0.35)
    a.label('تويتر', -170, G - 570, 'تويتر', 68)
    a.cross(-170, 190, 260, 260, 'لا. وبعدها', dt=0.0)
    a.text('بعد شهرين وشوي', 520, -40, 78, 'بشهرين', d=0.5, font='note')
    facebook(a, 'فيسبوك قالتها', x=-890, dt=-0.2)
    a.cross(-675, 150, 330, 330, 'بعد. وفي', dt=0.0)
    # his friend's app
    b.shot('وفي نفس', 20, 10, 1.02, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وفي نفس')
    b.person(560, G + 24, 420, 'وفي نفس', c=YAN, flip=True, z=6, poses=[(None, 'hold'), ('تطفي كل', 'sad'), ('يان قالها', 'shrug')])
    b.names('يان كوم', 'Jan Koum', 560, -260, 'يان كوم', None, size=112)
    b.draw(D.phone(300, 590), -60, -240, 'تطبيق جوال', dt=-0.3, d=0.45, wash_d=0.35)
    b.draw(D.smiley(70, YELLOW, True), 90, 20, 'تطبيق جوال', dt=0.2, d=0.25, wash_d=0.2, z=5, until='تطفي كل')
    b.draw(D.smiley(70, CORAL, False), 90, 20, 'تطفي كل', d=0.25, wash_d=0.2, z=5)
    b.text('تطفي كل شوي', -430, -240, 104, 'تطفي كل', d=0.5, c=CORAL, until='كم واحد')
    b.text('كم واحد استخدمها؟', -430, -260, 84, 'كم واحد', d=0.6)
    b.crowd([-240, -360, -480, -600, -720], G + 18, 190, 'خمسة، يمكن', step=0.07)
    b.crowd([-300, -420, -540, -660, -780], G - 60, 160, 'عشرة. فقرر', dt=-0.15, step=0.05)
    b.text('5… يمكن 10', -480, -70, 120, 'خمسة، يمكن', d=0.7, c=CORAL)
    # do not stop now
    c.shot('فقرر يقفله', 20, 10, 1.03, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'فقرر يقفله')
    c.person(430, G + 24, 420, 'فقرر يقفله', c=YAN, flip=True, z=6, poses=[(None, 'sad'), ('ويدوّر وظيفة', 'walk', 120, 0.0), ('رد عليه', 'look', 0, 0.0), ('صار شي', 'think', 0)])
    c.draw(D.phone(190, 360), 130, 40, 'فقرر يقفله', dt=0.1, d=0.35, wash_d=0.3)
    c.cross(225, 210, 240, 250, 'يقفله', dt=0.15, until='أعطه كم')
    c.draw(D.briefcase(), 660, -150, 'ويدوّر وظيفة', d=0.35, wash_d=0.3, until='رد عليه')
    c.person(-560, G + 24, 430, 'رد عليه', c=BRIAN, z=6, poses=[(None, 'walk', -100, 0.0), ('بتكون غبي', 'point', 0), ('أعطه كم', 'talk', 0)])
    c.says('بتكون غبي\nلو وقفت الحين', -230, -210, 720, 310, 'بتكون غبي', 92, 'left', mark='غبي', until='أعطه كم')
    c.says('أعطه كم شهر زيادة', -230, -190, 780, 190, 'أعطه كم', 84, 'left', until='صار شي')
    c.draw(D.calendar(240, 220), -230, 60, 'كم شهر', d=0.35, wash_d=0.3)
    c.draw(D.bell(1.25), 225, -110, 'شي صغير', dt=-0.1, d=0.3, wash_d=0.25, z=7, pop=True)
    c.ticks(225, -120, 'قلب كل', r=130, n=9, a0=-170, a1=-10)
    c.text('شي صغير', -230, -200, 130, 'شي صغير', d=0.4, mark='صغير')
    return p


def turn():
    p = Page('turn', 3)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 0, 1.03, 0.3)
    a.draw(D.phone(380, 690), -190, -350, None, d=0.5)
    a.draw(D.bubble(340, 150, 'left'), 340, -230, 'ما فيه محادثات', dt=-0.2, d=0.3, wash_d=0.25, until='وفي يونيو')
    a.cross(510, -150, 330, 210, 'محادثات.', dt=0.1, until='وفي يونيو')
    a.text('بدون محادثات', 540, 60, 84, 'محادثات.', dt=0.2, d=0.4, until='وفي يونيو')
    a.text('حالتي', 0, -190, 84, 'حالتك، وبس', d=0.3, halo=False, c=TEAL)
    a.draw(D.underline(230, TEAL), -115, -130, 'حالتك، وبس', dt=0.2, d=0.25)
    a.text('مشغول', 0, -20, 108, 'مشغول.', d=0.25, halo=False, until='في النادي')
    a.text('في النادي', 0, -20, 74, 'في النادي', d=0.3, halo=False)
    a.text('يونيو 2009', -540, -250, 104, 'وفي يونيو', d=0.5, c=CORAL)
    a.draw(D.bell(1.9), -580, 0, 'التنبيهات', dt=-0.3, d=0.4, wash_d=0.3, z=6)
    a.text('تنبيه', -580, 210, 92, 'التنبيهات', dt=0.2, d=0.3)
    a.ticks(-580, -10, 'ما غيّرت', r=190, n=9, a0=-170, a1=-10)
    a.draw(D.smallphones(5), 330, 90, 'ترن جوالات', dt=-0.1, d=0.5, wash_d=0.3)
    for i in range(5):
        a.ticks(356 + 86 * i, 110, 'ترن جوالات', dt=0.25 + 0.14 * i, r=38, n=3, a0=-130, a1=-50, l=22)
    a.text('جوالات أصحابك', 540, -40, 84, 'أصحابك.', dt=-0.2, d=0.4)
    # people answer each other
    b.shot('والناس استخدموها', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'والناس استخدموها')
    b.person(610, G + 24, 420, 'والناس استخدموها', c=OCHRE, flip=True, z=5, poses=[(None, 'hold'), ('صحيت متأخر', 'talk'), ('أنا في', 'look'), ('يسولفون!', 'cheer')])
    b.person(-610, G + 24, 420, 'والناس استخدموها', dt=0.15, c=OLIVE, z=5, poses=[(None, 'hold'), ('أنا في', 'talk'), ('يسولفون!', 'cheer')])
    b.text('محد توقعها', 0, 60, 104, 'محد توقعها', d=0.4, font='note', until='قاعدين')
    b.says('صحيت متأخر', 300, -190, 570, 190, 'صحيت متأخر', 86, 'right', c=CHAT)
    b.says('أنا في الطريق', -300, -190, 570, 190, 'أنا في', 84, 'left')
    b.text('يسولفون!', 0, 90, 160, 'يسولفون!', dt=-0.1, d=0.35, mark='يسولفون!')
    # the turn, and the partner
    c.shot('يان شافها', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'يان شافها')
    c.person(330, G + 24, 420, 'يان شافها', c=YAN, flip=True, z=6, poses=[(None, 'look'), ('حوّله لتطبيق', 'point'), ('وبراين جمع', 'look'), ('ودخل شريك', 'hands', -36)])
    c.draw(D.phone(330, 620), -190, -250, 'يان شافها', dt=0.1, d=0.4, wash_d=0.35, until='وبراين جمع')
    c.draw(D.bubble(200, 100, 'right', CHAT), -95, -150, 'حوّله لتطبيق', dt=0.15, d=0.25, wash_d=0.2, z=5, pop=True, until='وبراين جمع')
    c.draw(D.bubble(210, 100, 'left'), -165, 10, 'رسايل. وبراين', dt=-0.1, d=0.25, wash_d=0.2, z=5, pop=True, until='وبراين جمع')
    c.text('تطبيق رسايل', -560, -130, 100, 'لتطبيق', d=0.45, mark='رسايل', until='وبراين جمع')
    c.person(-10, G + 24, 430, 'وبراين جمع', c=BRIAN, z=6, poses=[(None, 'hold'), ('ودخل شريك', 'hands')])
    c.text('250 ألف دولار', -100, -210, 140, 'ميتين وخمسين', d=0.6, mark='250')
    c.draw(D.stackcash(2, 160), -335, G - 4, 'ميتين وخمسين', dt=0.2, d=0.35, wash_d=0.3, z=4)
    c.crowd([-410, -500, -590, -680, -770], G + 16, 245, 'من زملاء', step=0.07)
    c.text('شريك', 640, -60, 130, 'ودخل شريك', dt=0.2, d=0.3, c=CORAL)
    # the one in your hand
    d.shot('وهو نفسه', 0, 0, 1.06, -0.3, d=0.9)
    d.draw(D.phone(380, 690), -190, -350, 'وهو نفسه', dt=0.1, d=0.4, wash_d=0.35)
    d.draw(D.bubble(290, 150, 'left', CHAT), -145, -120, 'في جوالك', d=0.25, wash_d=0.2, z=5, pop=True)
    d.text('في جوالك الحين', 500, -60, 92, 'في جوالك', d=0.4, font='note')
    d.text('واتساب', 0, -52, 96, 'واتساب.', dt=-0.05, d=0.3, halo=False, z=7)
    d.ticks(0, -60, 'واتساب.', r=250, n=11, a0=-175, a1=-5, l=44)
    return p


def scale():
    p = Page('scale', 4)
    a, b, c, d, e, f, g = road(p, 7)
    a.shot(None, 20, 10, 1.02, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.server(), 560, G - 8, None, dt=0.2, d=0.5)
    a.person(420, G + 24, 400, None, dt=0.1, c=YAN, flip=True, z=6, poses=[(None, 'look'), ('والرسايل تزيد', 'shrug')])
    a.text('المشكلة الثقيلة', -280, -300, 130, 'المشكلة', d=0.55, c=CORAL)
    for i in range(3):
        a.draw(D.peoplegrid(7, 5, 46, 74), 20 - 370 * i, 30, 'الناس تزيد', dt=0.35 * i, d=0.4, wash_d=0.25)
    for i, (x, y) in enumerate(((150, -200), (-90, -170), (-330, -205), (-570, -170), (-810, -200))):
        a.draw(D.bubble(170, 96, 'left' if i % 2 else 'right', CHAT if i % 2 else None), x, y, 'والرسايل تزيد', dt=0.16 * i, d=0.2, wash_d=0.15, pop=True)
    # the known answer
    b.shot('الحل المعروف', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'الحل المعروف')
    b.text('وظّف', 0, -300, 170, 'وظّف.', d=0.3, until='هم سووا')
    b.crowd([780, 680, 580, 480, 380], G + 18, 300, 'ناس أكثر', dt=-0.4, step=0.07)
    for i, x in enumerate((60, -210)):
        b.draw(D.tower(220, 380 + 60 * i, (GREY, TEAL)[i], 4, 3, ('flat', 'step')[i]), x - 60, G, 'مكاتب أكثر', dt=0.15 * i - 0.2, d=0.35, wash_d=0.3)
    for i, x in enumerate((-540, -850)):
        b.draw(D.stackcash(4 + i, 200), x, G - 4, 'رواتب أكثر', dt=0.15 * i - 0.1, d=0.35, wash_d=0.3)
    b.cross(-30, 120, 1560, 560, 'هم سووا', dt=0.0, d=0.35, z=9)
    b.text('العكس', 0, -300, 190, 'العكس.', d=0.3, c=CORAL, z=9)
    # one computer
    c.shot('مسكوا الكمبيوتر', 20, 10, 1.03, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'مسكوا الكمبيوتر')
    c.draw(D.server(300, 560, 5), -150, G - 8, 'مسكوا الكمبيوتر', d=0.5, wash_d=0.4)
    c.person(360, G + 24, 420, 'مسكوا الكمبيوتر', dt=0.15, c=BRIAN, flip=True, z=6, poses=[(None, 'look'), ('وقعدوا يعدّلون', 'point'), ('يشيل أكثر', 'cheer')])
    c.person(-360, G + 24, 410, 'مسكوا الكمبيوتر', dt=0.25, c=YAN, z=6, poses=[(None, 'look'), ('وقعدوا يعدّلون', 'point'), ('يشيل أكثر', 'cheer')])
    c.draw(D.wrench(), 190, -40, 'وقعدوا يعدّلون', d=0.3, wash_d=0.25, z=7, moves=[dict(cue='يعدّلون فيه', dt=0.1, r=-28, d=0.4), dict(cue='يعدّلون فيه', dt=0.6, r=10, d=0.4)], until='لين صار')
    c.draw(D.smallphones(5), 440, -130, 'لين صار', d=0.4, wash_d=0.3)
    c.draw(D.smallphones(5), -810, -130, 'لين صار', dt=0.3, d=0.4, wash_d=0.3)
    c.text('2,000,000', -40, -255, 150, 'اثنين مليون', d=0.5, c=CORAL, en=True)
    c.text('في نفس اللحظة', 655, 60, 56, 'جوال في', d=0.4, font='note')
    c.text('على جهاز واحد', -630, 60, 56, 'الواحد يشيل', d=0.4, font='note')
    # like one receptionist
    d.shot('زي موظف', 20, 10, 1.02, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'زي موظف')
    d.person(0, 330, 360, 'زي موظف', bust=True, tie=True, c=OCHRE, z=2, poses=[(None, 'talk'), ('ما يتعب', 'cheer')])
    d.draw(D.meeting(620), -310, 210, 'استقبال فاتح', dt=-0.3, d=0.4, wash_d=0.3, z=4)
    d.text('استقبال', 0, 320, 84, 'استقبال فاتح', d=0.3, halo=False, z=6)
    for i, (x, y) in enumerate(((470, -210), (640, 20), (470, 220), (-470, -210), (-640, 20), (-470, 220))):
        s = 1 if x > 0 else -1
        d.draw(D.thin_arrow([(s * 130, -20), (x - s * 90, y)], TEAL, 5), 0, 0, 'فاتح الخط', dt=0.09 * i, d=0.25, sound='none')
        d.draw(D.peoplegrid(4, 2, 44, 70), x - 66, y - 50, 'فاتح الخط', dt=0.1 + 0.09 * i, d=0.25, wash_d=0.2)
    d.text('ما يتعب', 0, -300, 130, 'ما يتعب', d=0.3, mark='ما يتعب')
    d.draw(D.calendar(210, 200), -850, -340, 'ولا يطلب', d=0.3, wash_d=0.25, z=6)
    d.cross(-745, -230, 270, 240, 'إجازة. تعرف', dt=0.05)
    # the lever
    e.shot('تعرف مفتاح', 20, 10, 1.02, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'تعرف مفتاح')
    e.draw(D.wheel(200), 420, G - 200, 'تعرف مفتاح', d=0.5, wash_d=0.4)
    e.draw(D.longwrench(760), 420, G - 276, 'الكفرات الطويل', dt=-0.3, d=0.4, wash_d=0.3, z=6, moves=[dict(cue='انفكت. هذي', dt=-0.2, r=-16, d=0.5)])
    e.person(-470, G + 24, 400, 'الكفرات الطويل', dt=0.2, c=YOU, z=7, poses=[(None, 'point'), ('ما زادت', 'shrug'), ('انفكت. هذي', 'cheer')])
    e.text('نفس القوة', -590, -70, 88, 'ما زادت', d=0.4, font='note')
    e.ticks(420, 130, 'انفكت. هذي', r=90, n=9, a0=-170, a1=-10)
    e.text('رافعة', 0, -270, 230, 'رافعة. تبني', d=0.4, c=CORAL, mark='رافعة', until='تبني الشي')
    e.text('تبنيه مرة', 340, -240, 112, 'تبني الشي', d=0.4)
    e.draw(D.arrow([(0, 0), (-90, -26), (-180, 0)], 36), 80, -230, 'ويشتغل لك', dt=-0.1, d=0.3, wash_d=0.25)
    e.text('ملايين المرات', -450, -240, 112, 'ملايين المرات', d=0.45, mark='ملايين')
    # do the sum
    f.shot('احسبها:', 20, 0, 1.02, -0.3, d=0.9)
    f.text('450 مليون مستخدم', 430, -240, 88, 'أربعمية وخمسين', d=0.6)
    f.text('÷', -90, -240, 150, 'على خمسة', d=0.2, c=CORAL)
    f.text('55 موظف', -460, -240, 108, 'خمسة وخمسين.', d=0.35)
    f.person(620, G + 10, 430, 'يعني الواحد', c=BRIAN, z=5, poses=[(None, 'stand'), ('يخدم أكثر', 'cheer')])
    f.text('الواحد يخدم', 110, -70, 92, 'الواحد منهم', d=0.4)
    f.text('8 مليون', 110, 150, 160, 'ثمانية مليون', d=0.45, c=CORAL, mark='8')
    f.draw(D.pie(180, 0.25, GREEN, CREAM), -500, 110, 'تقريبًا ربع', d=0.45, wash_d=0.35)
    f.text('ربع سكان السعودية', -500, 360, 76, 'ربع سكان', d=0.5)
    # the same door comes back
    g.shot('وفي فبراير', 20, 10, 1.03, 0.3, d=0.9)
    g.ground(-1000, 1000, G, 'وفي فبراير')
    facebook(g, 'وفي فبراير')
    g.text('2014', 560, -230, 170, 'ألفين وأربعطعش', d=0.4, c=CORAL)
    g.person(330, G + 24, 420, 'وفي فبراير', dt=0.1, c=BRIAN, flip=True, z=6, poses=[(None, 'stand'), ('دقت الباب', 'look'), ('ما عطت', 'shrug'), ('اشترت اللي', 'cheer')])
    g.person(560, G + 24, 400, 'وفي فبراير', dt=0.2, c=YAN, flip=True, z=5, poses=[(None, 'stand'), ('اشترت اللي', 'cheer')])
    g.draw(D.arrow([(0, 0), (170, -50), (330, 0)], 42), -390, 150, 'دقت الباب', d=0.35, wash_d=0.3)
    g.draw(D.briefcase(), -200, -180, 'ما عطت', dt=0.1, d=0.3, wash_d=0.25, until='اشترت اللي')
    g.cross(-90, -100, 320, 230, 'وظيفة، اشترت', dt=0.0, until='اشترت اللي')
    g.text('اشترت اللي بناه', -50, -60, 94, 'اشترت اللي', d=0.5, mark='بناه')
    return p


def close():
    p = Page('close', 5)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(420, G + 24, 430, None, c=YOU, flip=True, z=6, poses=[(None, 'look'), ('كم السعر', 'hold'), ('راحت عليك', 'sad')])
    a.text('أنت', 660, 60, 84, 'دورك.', d=0.25, font='note')
    a.says('كم السعر؟', -60, -250, 500, 170, 'كم السعر', 82, 'right', until='لو يجيك')
    a.says('وين موقعكم؟', -430, -40, 600, 170, 'وين موقعكم', 80, 'right', until='لو يجيك')
    a.says('متى تفتحون؟', -80, 180, 580, 170, 'متى تفتحون', 80, 'right', until='لو يجيك')
    a.text('40 سؤال', 10, -250, 120, 'أربعين سؤال', d=0.35)
    a.text('× 3 دقايق', -540, -250, 120, 'ثلاث دقايق', dt=-0.1, d=0.4)
    a.spinning(-580, 90, 170, 'راحت عليك', 'وأنت تكتب', turns=2)
    a.text('ساعتين', -130, 40, 170, 'ساعتين. كل', d=0.3, c=CORAL)
    a.text('كل يوم!', -130, 270, 116, 'كل يوم! وأنت', d=0.25, mark='كل يوم!')
    # write it once
    b.shot('وأنت تكتب', 20, 0, 1.03, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وأنت تكتب')
    b.person(560, G + 24, 430, 'وأنت تكتب', c=YOU, flip=True, z=6, poses=[(None, 'hold'), ('ليش؟', 'shrug'), ('افتح واتساب', 'point'), ('ويروح.', 'cheer')])
    for i, (x, y) in enumerate(((120, -120), (20, -40), (-80, 40))):
        b.draw(D.sheet(150, 190, 5), x, y, 'تكتب نفس', dt=0.2 * i, d=0.25, wash_d=0.2, sound='paper', until='افتح واتساب')
    b.text('ليش؟', -420, -60, 220, 'ليش؟', d=0.25, c=CORAL, until='افتح واتساب')
    b.draw(D.phone(400, 700), -260, -345, 'افتح واتساب', dt=0.05, d=0.4, wash_d=0.35)
    b.text('واتساب للأعمال', 460, -270, 70, 'للأعمال، وهو', dt=-0.2, d=0.5)
    b.text('مجاني', 400, -130, 100, 'مجاني. اكتب', d=0.25, c=GREEN, mark='مجاني')
    b.draw(D.bubble(330, 190, 'right', CHAT), -225, -60, 'اكتب الرد', d=0.3, wash_d=0.25, z=4)
    b.text('ردّك', -60, 20, 110, 'الرد مرة', d=0.3, halo=False, z=6)
    b.text('ردود سريعة', -60, -200, 66, 'الردود السريعة', d=0.4, halo=False, c=TEAL, z=6)
    b.ring(-60, 35, 390, 270, 'بعدها ضغطة', d=0.3)
    b.draw(D.paperplane(1.5), -400, -40, 'ويروح.', dt=-0.15, d=0.25, wash_d=0.2, z=7, moves=[dict(cue='ويروح.', dt=0.15, x=-340, y=-170, d=0.9)])
    b.text('بضغطة', -600, 110, 120, 'بعدها ضغطة', dt=0.15, d=0.3)
    # anything you repeat
    c.shot('ولا تقف', 20, 0, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'ولا تقف')
    c.text('أي شي تعيده كل يوم', -60, -265, 108, 'أي شي', dt=0.1, d=0.8, mark='تعيده')
    c.person(700, G + 24, 410, 'ولا تقف', dt=0.1, c=YOU, flip=True, z=6, poses=[(None, 'look'), ('نسخة تشتغل', 'point'), ('أو قالب', 'cheer')])
    c.text('نسخة تشتغل بدالك', -60, -110, 88, 'نسخة تشتغل', d=0.6, font='note')
    c.draw(D.tv(400, 260), 120, 20, 'فيديو يشرح', dt=-0.15, d=0.35, wash_d=0.3)
    c.text('فيديو', 320, 140, 96, 'فيديو يشرح', d=0.25, halo=False, z=6)
    c.draw(D.sheet(230, 300, 7), -230, 10, 'ورقة خطوات', dt=-0.15, d=0.35, wash_d=0.3)
    c.text('خطوات', -115, 365, 84, 'ورقة خطوات', dt=0.1, d=0.3)
    c.draw(D.folder(340, 250), -740, 50, 'قالب جاهز', dt=-0.15, d=0.35, wash_d=0.3)
    c.text('قالب', -570, 190, 100, 'قالب جاهز', d=0.25, halo=False, z=6)
    # the day stays, what you built grows
    d.shot('يومك أربعة', 20, 0, 1.02, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'يومك أربعة')
    d.spinning(480, 60, 220, 'يومك أربعة', 'يزيد. اللي', turns=2, dt=0.2)
    d.text('24 ساعة', 480, -260, 130, 'أربعة وعشرين', d=0.35)
    d.text('ما يزيد', 480, 360, 92, 'وما راح', d=0.3, c=CORAL)
    for i in range(5):
        d.draw(D.box(190, 96 + 96 * i, (ASK, CHAT, CREAM)[i % 3], 12), -40 - 205 * i, G - 96 - 96 * i, 'اللي يزيد', dt=0.28 * i - 0.1, d=0.25, wash_d=0.2, sound='thud' if i == 4 else 'pencil')
    d.text('اللي بنيته', -250, -260, 130, 'اللي بنيته', d=0.4, mark='بنيته')
    # fifty-five people, and it still runs
    e.shot('خمسة وخمسين شخص', 20, 0, 1.03, -0.3, d=0.9)
    e.ground(-1000, 1000, G, 'خمسة وخمسين شخص')
    e.draw(D.peoplegrid(11, 5, 62, 88), 130, -90, 'خمسة وخمسين شخص', d=0.5, wash_d=0.3)
    e.text('55 شخص', 520, -205, 120, 'خمسة وخمسين شخص', d=0.35, c=CORAL)
    e.draw(D.server(300, 560, 5), -560, G - 8, 'بنوها مرة', dt=-0.2, d=0.45, wash_d=0.35)
    e.ticks(-410, -60, 'وللحين شغّالة', r=250, n=11, a0=-165, a1=-15, l=46)
    e.text('ابنِها مرة', -170, -320, 140, 'وللحين شغّالة', dt=0.5, d=0.5, mark='مرة')
    return p


PAGES = {'hook': hook, 'fail': fail, 'turn': turn, 'scale': scale, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

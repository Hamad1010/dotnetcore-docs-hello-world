"""EP002 in the v8 format: one road, from seven years of «no» to one «yes». The same woman (Sara, in rose) and the same fax
machine all the way; the camera only goes forward (right to left)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '06-tools', 'sketch'))
from artist import BLUE, CORAL, GREEN, GREY, NAVY, OCHRE, OLIVE, ROSE, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, Cell  # noqa: E402

OUT = os.path.join(HERE, 'sketch')
SARA = dict(c=ROSE, cloak=(222, 176, 106))    # a rose dress, fair hair
BUYER = dict(c=NAVY, cloak=(120, 84, 62))     # the one who decides what the shop sells
YOU = YELLOW
G = 412  # the road
CHAT = (203, 228, 200)


def road(p, n, w=1900):
    return [Cell(p, -w * i, 0) for i in range(n)]


def hook():
    p = Page('hook', 1)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.person(560, G + 24, 430, None, **SARA, flip=True, z=6, poses=[(None, 'stand'), ('رسبت', 'sad'), ('فراحت تبيع', 'walk', -200, 0.0), ('سبع سنين', 'hold', -200)])
    a.draw(D.sheet(300, 380, 8), 20, -160, 'اختبار', dt=-0.3, d=0.4, wash_d=0.3, until='فراحت تبيع')
    a.cross(170, 30, 300, 300, 'رسبت', dt=0.15, until='فراحت تبيع')
    a.text('كلية المحاماة', 170, -270, 92, 'كلية المحاماة', d=0.5, until='فراحت تبيع')
    a.text('× 2', -330, 20, 230, 'مرتين', d=0.3, c=CORAL, until='فراحت تبيع')
    a.draw(D.fax(), 20, G - 236, 'مكاين فاكس', dt=-0.1, d=0.4, wash_d=0.3, z=5)
    for i, x in enumerate((-150, -415, -680)):
        a.door(x, -40, 205, 440, (TEAL, OCHRE, BLUE)[i], [], cue='من باب', dt=0.2 * i, d=0.4, glow=False)
    a.text('7 سنين', -400, -210, 170, 'سبع سنين', d=0.4, c=CORAL, mark='7')
    # all she had, and what it became
    b.shot('وبعدها فتحت', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وبعدها فتحت')
    b.person(600, G + 24, 420, 'وبعدها فتحت', **SARA, flip=True, z=6, poses=[(None, 'hold'), ('بمليار وميتين', 'cheer')])
    b.draw(D.stackcash(1, 190), 200, G - 4, 'بكل تحويشتها', d=0.35, wash_d=0.3)
    b.text('5,000 دولار', 270, -110, 110, 'خمسة آلاف', d=0.5, en=False)
    b.text('2021', 270, -270, 130, 'ألفين وواحد', d=0.4, c=CORAL)
    for i, x in enumerate((-180, -430, -680)):
        b.draw(D.stackcash(6 + i, 210), x, G - 4, 'بمليار وميتين', dt=0.15 * i - 0.2, d=0.4, wash_d=0.3)
    b.text('1.2 مليار دولار', -400, -250, 128, 'بمليار وميتين', d=0.6, mark='1.2 مليار')
    # one riyal
    c.shot('يعني كل ريال', 20, 0, 1.03, 0.3, d=0.9)
    c.draw(D.coin(90), 560, 60, 'كل ريال', d=0.35, wash_d=0.3, pop=True)
    c.text('ريال واحد', 560, 250, 96, 'كل ريال', dt=0.2, d=0.4)
    c.draw(D.arrow([(0, 0), (-130, -40), (-260, 0)], 42), 390, 70, 'صار قدامه', d=0.35, wash_d=0.3)
    for i in range(18):
        c.draw(D.coin(46), -700 + (i % 6) * 125, 250 - (i // 6) * 105, 'صار قدامه', dt=0.05 * i, d=0.12, wash_d=0.12, pop=i % 3 == 0, sound='none' if i % 4 else 'coin')
    c.text('+200,000 ريال', -330, -150, 126, 'ميتين ألف', dt=-0.1, d=0.5, c=CORAL, mark='200,000')
    # what she did not have
    d.shot('ما كان معها', 20, 10, 1.02, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'ما كان معها')
    d.person(620, G + 24, 420, 'ما كان معها', **SARA, flip=True, z=6, poses=[(None, 'stand'), ('وش كان معها', 'shrug'), ('شي تعلمته', 'walk', -330, 0.0)])
    d.draw(D.stackcash(4, 220), 120, 130, 'مستثمر', dt=-0.2, d=0.35, wash_d=0.3, until='طيب، وش')
    d.text('مستثمر', 230, -190, 104, 'مستثمر', d=0.3, until='طيب، وش')
    d.cross(230, 20, 320, 280, 'مستثمر', dt=0.25, until='طيب، وش')
    d.draw(D.trousers(190, 300), -470, -130, 'اشتغلت في', d=0.35, wash_d=0.3, until='طيب، وش')
    d.text('خبرة في الملابس', -375, -230, 92, 'اشتغلت في', dt=0.1, d=0.5, until='طيب، وش')
    d.cross(-375, 20, 320, 320, 'الملابس', dt=0.2, until='طيب، وش')
    d.bubble(330, -250, 273, 203, 'طيب، وش', 'right', ASK, pop=True, z=5)
    d.text('؟', 330, -232, 118, 'طيب، وش', dt=0.18, d=0.2, halo=False, z=6)
    d.door(-420, -60, 260, 470, TEAL, [dict(cue='وهي تنطرد', to=0, dt=0.1, d=0.3)], cue='شي تعلمته', d=0.4, glow=False)
    d.text('لا', -420, 100, 190, 'وهي تنطرد', d=0.25, c=CORAL, z=7)
    return p


def doors():
    p = Page('doors', 2)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(560, G + 24, 430, None, **SARA, flip=True, z=6, poses=[(None, 'wave'), ('تبي تصير', 'look'), ('لا. فلقت', 'sad')])
    a.names('سارة بلايكلي', 'Sara Blakely', 170, -280, 'سارة', None, size=112, dt=0.0)
    a.person(-560, G + 24, 430, 'أبوها محامي', c=BLUE, tie=True, z=5, poses=[(None, 'talk')])
    a.text('أبوها: محامي', -560, -90, 88, 'أبوها محامي', d=0.4)
    a.draw(D.scales(240), -360, G - 6, 'محامي، وكانت', d=0.4, wash_d=0.3)
    a.draw(D.thin_arrow([(0, 0), (-200, -60), (-400, 0)], TEAL, 7), 440, 90, 'تبي تصير', d=0.4)
    a.cross(240, 70, 260, 220, 'لا. فلقت', dt=-0.05)
    # a job to get by
    b.shot('فلقت وظيفة', 20, 10, 1.02, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'فلقت وظيفة')
    b.draw(D.fax(), 470, 10, 'فلقت وظيفة', dt=0.3, d=0.4, wash_d=0.3, until='تدخل على')
    b.text('بيع الفاكس', 620, -110, 104, 'بيع الفاكس', d=0.4, until='تدخل على')
    b.draw(D.tower(330, 620, GREY, 5, 3, 'flat'), -830, G, 'تدخل على', dt=-0.4, d=0.45, wash_d=0.4)
    b.person(600, G + 24, 410, 'تدخل على', **SARA, flip=True, z=6, poses=[(None, 'walk', -420, 0.0), ('ما نبي', 'look', -420), ('وناس تطلّعها', 'walk', 60, 0.15)])
    b.text('بدون موعد', 420, -210, 96, 'بدون موعد', d=0.4, font='note')
    b.person(-340, G + 24, 410, 'ناس تقول', c=OLIVE, tie=True, z=5, poses=[(None, 'stand'), ('ما نبي', 'shrug'), ('وناس تطلّعها', 'point')])
    b.says('ما نبي', -100, -130, 420, 170, 'ما نبي', 96, 'left', until='وناس تطلّعها')
    b.says('برا!', -100, -130, 330, 180, 'برا. ومرات', 110, 'left', dt=-0.3)
    # her card, and the next morning
    c.shot('ومرات يشقون', 20, 10, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'ومرات يشقون')
    c.draw(D.torncard(420, 250), 190, -240, 'ومرات يشقون', dt=0.25, d=0.35, wash_d=0.25, sound='paper', until='والصباح')
    c.text('كرتها', 400, 110, 96, 'كرتها قدامها', d=0.3, until='والصباح')
    c.draw(D.sun(84), 420, -210, 'والصباح', d=0.35, wash_d=0.3)
    c.person(620, G + 24, 410, 'ومرات يشقون', **SARA, flip=True, z=6, poses=[(None, 'sad'), ('ترجع تدق', 'walk', -600, 0.0), ('اللي يشوفها', 'point', -600)])
    c.door(-420, -110, 280, 520, OCHRE, [], cue='والصباح', dt=0.1, d=0.4, glow=False)
    c.ticks(-250, 120, 'باب جديد', r=70, n=5, a0=-60, a1=50)
    c.text('باب جديد', -420, -230, 110, 'باب جديد', d=0.4, mark='جديد')
    # what it looked like, and what it was
    d.shot('اللي يشوفها', 20, 10, 1.02, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'اللي يشوفها')
    d.person(660, G + 24, 400, 'اللي يشوفها', tone=PALE, flip=True, z=5, poses=[(None, 'point'), ('لا. كانت', 'look')])
    d.says('7 سنين على الفاضي', 250, -150, 760, 200, 'سبع سنين راحت', 88, 'right', until='لا. كانت')
    for i in range(4):  # a stair of her days, up to where she stands
        d.draw(D.box(180, 70 * (i + 1), (OCHRE, ROSE, TEAL, ASK)[i], 8), -70 - 190 * i, G - 70 * (i + 1), 'لا. كانت', dt=0.12 * i - 0.1, d=0.25, wash_d=0.2)
    d.person(-550, G - 268, 300, 'كانت تتدرب', dt=0.1, **SARA, z=6, poses=[(None, 'stand'), ('وهي ما تدري', 'shrug')])
    d.text('كانت تتدرب', 130, -190, 150, 'كانت تتدرب', d=0.5, c=CORAL, mark='تتدرب')
    return p


def scissors():
    p = Page('scissors', 3)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.moon(76), 250, -270, None, dt=0.2, d=0.35)
    a.person(560, G + 24, 430, None, **SARA, flip=True, z=6, poses=[(None, 'stand'), ('مو ضابط', 'shrug'), ('دوّرت في', 'walk', -160, 0.0), ('ما لقت', 'sad', -160)])
    a.draw(D.trousers(230, 370), -40, 0, 'ولبسها', d=0.4, wash_d=0.3, until='دوّرت في')
    a.text('مو ضابط', 75, -110, 120, 'مو ضابط', d=0.35, c=CORAL, until='دوّرت في')
    a.draw(D.box(640, 560, CREAM, 10), -760, -150, 'السوق، ما', dt=-0.3, d=0.35, wash_d=0.3, z=2)
    a.draw(D.rough([(-710, -96), (-170, -96)], 9), 0, 0, 'السوق، ما', dt=-0.15, d=0.2, z=3)
    for i, col in enumerate((TEAL, OCHRE, ROSE)):  # a rail of trousers: none of them is the one
        a.draw(D.trousers(150, 330, col), -700 + 180 * i, -90, 'السوق، ما', dt=0.14 * i, d=0.25, wash_d=0.2, z=4)
    a.text('السوق', -430, -230, 110, 'السوق، ما', d=0.3)
    a.cross(-430, 130, 460, 420, 'ما لقت', dt=0.1)
    # the scissors
    b.shot('فمسكت المقص', 20, 0, 1.04, -0.3, d=0.8)
    b.ground(-1000, 1000, G, 'فمسكت المقص')
    b.person(590, G + 24, 430, 'فمسكت المقص', **SARA, flip=True, z=6, poses=[(None, 'hold'), ('هذا لازم', 'cheer')])
    b.draw(D.trousers(300, 480), -330, -150, 'فمسكت المقص', d=0.35, wash_d=0.3, until='وقصّت')
    b.draw(D.scissors(1.25), 270, 210, 'المقص، وقصّت', dt=-0.1, d=0.35, wash_d=0.25, z=7, moves=[dict(cue='وقصّت', dt=0.0, x=-210, d=0.7)], until='هذا لازم')
    b.draw(D.trousers(300, 480, cut=True), -330, -150, 'وقصّت', d=0.1, wash_d=0.2, sound='none')
    b.text('بيدها', -180, -240, 120, 'بيدها. وقالت', d=0.3, mark='بيدها', until='هذا لازم')
    b.says('هذا لازم ينباع', 250, -170, 680, 200, 'هذا لازم', 100, 'right', mark='ينباع')
    # every factory
    c.shot('راحت للمصانع', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'راحت للمصانع')
    c.person(690, G + 24, 390, 'راحت للمصانع', **SARA, flip=True, z=6, poses=[(None, 'walk', -60, 0.0), ('ما فيه', 'look', -60), ('وما عادت', 'walk', -260, 0.0)])
    for i, x in enumerate((210, -190, -590)):
        c.draw(D.tower(260, 340 + 30 * i, (GREY, TEAL, OCHRE)[i], 3, 3, 'step'), x - 130, G, 'للمصانع، واحد', dt=0.25 * i - 0.1, d=0.35, wash_d=0.3)
        c.cross(x, 230, 230, 210, 'ما فيه', dt=0.25 * i, d=0.25)
    c.text('ما فيه أحد رضى', -190, -260, 120, 'أحد رضى', dt=-0.2, d=0.5, c=CORAL, until='غيرها كان')
    c.draw(D.house(), 130, -330, 'غيرها كان', d=0.35, wash_d=0.3, until='بس هي')
    c.text('غيرها رجع', -330, -240, 110, 'رجع البيت', dt=-0.2, d=0.4, font='note', until='بس هي')
    for i in range(6):
        c.text('لا', 330 - 210 * i, -240 + 40 * (i % 2), 120, 'كل يوم', dt=0.14 * i, d=0.15, c=CORAL)
    # two weeks later
    d.shot('وبعد أسبوعين', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'وبعد أسبوعين')
    d.draw(D.calendar(250, 230), 480, -260, 'وبعد أسبوعين', dt=0.1, d=0.35, wash_d=0.3, until='حكى لبناته')
    d.text('أسبوعين', 200, -150, 120, 'وبعد أسبوعين', dt=0.3, d=0.4, until='رن التلفون')
    d.person(640, G + 24, 410, 'رن التلفون', dt=-0.3, **SARA, flip=True, z=6, poses=[(None, 'hold'), ('ساعدها', 'cheer')])
    d.draw(D.bell(1.5), 190, -130, 'رن التلفون', d=0.3, wash_d=0.25, pop=True, until='صاحب مصنع')
    d.ticks(190, -140, 'رن التلفون', dt=0.2, r=150, n=9, a0=-170, a1=-10, until='صاحب مصنع')
    d.person(-120, G + 24, 420, 'صاحب مصنع', c=OCHRE, tie=True, flip=True, z=5, poses=[(None, 'think'), ('غيّر رأيه', 'cheer'), ('حكى لبناته', 'talk')])
    d.text('صاحب المصنع', -120, -60, 84, 'صاحب مصنع', d=0.4, until='ساعدها')
    for i, x in enumerate((-400, -560, -710)):
        d.person(x, G + 24, 300 - 30 * i, 'حكى لبناته', dt=0.12 * i - 0.1, c=(TEAL, ROSE, GREEN)[i], cloak=(120, 84, 62), z=5, poses=[(None, 'look'), ('وقالوا له', 'cheer')])
    d.says('ساعدها!', -380, -190, 480, 190, 'ساعدها', 118, 'left', dt=-0.1)
    return p


def minutes():
    p = Page('minutes', 4)
    a, b, c, d, e, f, g = road(p, 7)
    a.shot(None, 20, 10, 1.02, 0.3)
    a.ground(-1000, 1000, G)
    a.person(610, G + 24, 420, None, **SARA, flip=True, z=6, poses=[(None, 'hold'), ('مين يبيعه', 'shrug'), ('اختارت', 'point')])
    a.draw(D.trousers(220, 340), 180, 30, 'منتج', dt=-0.2, d=0.35, wash_d=0.3)
    a.text('منتج', 290, -60, 100, 'منتج', d=0.25)
    a.text('مين يبيعه؟', 260, -250, 130, 'مين يبيعه', d=0.4, c=CORAL)
    a.draw(D.tower(470, 560, CREAM, 4, 4, 'flat'), -720, G, 'اختارت', dt=0.1, d=0.5, wash_d=0.4)
    a.names('نيمان ماركس', 'Neiman Marcus', -485, -300, 'نيمان', None, size=92, dt=0.0)
    a.draw(D.stars(520, 90, 5), -740, -190, 'أفخم', d=0.4, wash_d=0.3)
    # the calls
    b.shot('دقت عليهم', 20, 0, 1.03, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'دقت عليهم')
    b.person(600, G + 24, 420, 'دقت عليهم', **SARA, flip=True, z=6, poses=[(None, 'hold'), ('وما ردوا', 'look'), ('وعاشرة', 'hold'), ('عشر دقايق', 'cheer')])
    b.draw(D.phone(250, 480), 180, -110, 'دقت عليهم', dt=0.05, d=0.4, wash_d=0.3)
    b.text('1', 305, 120, 190, 'دقت عليهم', dt=0.35, d=0.2, halo=False, until='مرة ثانية', z=6)
    b.text('2', 305, 120, 190, 'مرة ثانية', d=0.2, halo=False, until='وعاشرة', z=6)
    b.text('10', 305, 120, 170, 'وعاشرة', d=0.2, halo=False, c=CORAL, z=6)
    b.text('ما ردوا', -120, -200, 110, 'وما ردوا', d=0.3, font='note', until='تعالي على')
    b.says('تعالي على حسابك', -380, -240, 690, 190, 'تعالي على', 90, 'right')
    b.spinning(-560, 150, 190, 'ونعطيك', 'ركبت', turns=1, dt=0.3)
    b.text('10 دقايق', -110, 150, 104, 'عشر دقايق', d=0.35, c=CORAL, mark='10')
    # the meeting
    c.shot('ركبت الطيارة', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'ركبت الطيارة')
    c.draw(D.paperplane(1.7), 560, -130, 'ركبت الطيارة', d=0.3, wash_d=0.25, z=7, moves=[dict(cue='ركبت الطيارة', dt=0.3, x=-900, y=-120, d=1.3)], until='وفي نص')
    c.person(430, G + 24, 420, 'وقعدت تشرح', dt=-0.3, **SARA, flip=True, z=6, poses=[(None, 'talk'), ('حست إنها', 'shrug')])
    c.person(-430, G + 24, 430, 'وقعدت تشرح', dt=-0.1, **BUYER, z=5, poses=[(None, 'stand'), ('وفي نص', 'look', -60, 0.3)])
    c.text('المسؤولة', -430, -60, 88, 'للمسؤولة', d=0.35, until='هنا اشتغلت')
    for i, (x, y) in enumerate(((250, -90), (60, -150), (-130, -90))):
        c.draw(D.lines_of_talk(150, 3), x, y, 'وقعدت تشرح', dt=0.25 * i, d=0.3, until='هنا اشتغلت')
    c.text('بتضيع منها', -40, -270, 120, 'بتضيع منها', d=0.4, c=CORAL, until='هنا اشتغلت')
    c.text('هنا اشتغلت الـ7 سنين', -20, -230, 130, 'هنا اشتغلت', d=0.6, mark='7 سنين')
    # tell, or show
    d.shot('البيّاع الشاطر', 20, 0, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'البيّاع الشاطر')
    d.text('البيّاع الشاطر', -60, -310, 110, 'البيّاع الشاطر', d=0.5)
    d.draw(D.fax(), 290, 170, 'ما يقعد', d=0.35, wash_d=0.3)
    d.says('سريع، وخفيف، و…', 430, -110, 640, 170, 'يوصف الجهاز', 78, 'right', dt=-0.1)
    d.cross(440, 70, 560, 420, 'الجهاز. يشغّله', dt=0.15)
    d.draw(D.fax(), -640, 170, 'يشغّله قدامك', dt=-0.1, d=0.3, wash_d=0.25)
    d.draw(D.sheet(150, 190, 4), -540, 10, 'يشغّله قدامك', dt=0.2, d=0.25, wash_d=0.2, sound='paper', moves=[dict(cue='يشغّله قدامك', dt=0.4, y=-40, d=0.5)])
    d.text('يشغّله قدامك', -470, -130, 100, 'يشغّله قدامك', d=0.45, c=CORAL)
    # before and after
    e.shot('فوقفت الكلام', 20, 10, 1.02, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'فوقفت الكلام')
    e.person(620, G + 24, 420, 'فوقفت الكلام', **SARA, flip=True, z=6, poses=[(None, 'stand'), ('تعالي معي', 'wave'), ('ولبست المنتج', 'point'), ('وطلعت من', 'cheer')])
    e.person(-700, G + 24, 420, 'وقالت لها', **BUYER, z=5, poses=[(None, 'look'), ('قبل وبعد', 'cheer')])
    e.says('تعالي معي دقيقة', 200, -210, 690, 190, 'تعالي معي', 92, 'right', until='ولبست المنتج')
    e.card(230, 80, 330, 470, 'ولبست المنتج')
    e.draw(D.trousers(200, 320), 130, -60, 'ولبست المنتج', dt=0.2, d=0.3, wash_d=0.25, z=4)
    e.cross(230, 110, 130, 110, 'ووريتها', d=0.25)
    e.text('قبل', 230, -110, 92, 'قبل وبعد', d=0.2, halo=False, z=6)
    e.card(-230, 80, 330, 470, 'ووريتها')
    e.draw(D.trousers(200, 320, ASK), -330, -60, 'ووريتها', dt=0.2, d=0.3, wash_d=0.25, z=4)
    e.draw(D.tick(110), -285, 60, 'وبعد. وطلعت', d=0.25, z=6)
    e.text('بعد', -230, -110, 92, 'وبعد. وطلعت', d=0.2, halo=False, z=6)
    e.text('طلب لـ7 فروع', -60, -262, 132, 'بطلب لسبعة', d=0.45, c=CORAL, mark='7')
    # where the gift was
    f.shot('شفت وين', 20, 10, 1.02, -0.3, d=0.9)
    f.ground(-1000, 1000, G, 'شفت وين')
    f.text('وين كانت موهبتها؟', 20, -290, 124, 'شفت وين', d=0.6)
    f.draw(D.diploma(), 200, -60, 'الشهادة اللي', dt=-0.3, d=0.4, wash_d=0.3)
    f.cross(390, 70, 380, 300, 'ما جات', dt=-0.05)
    f.draw(D.fax(), -600, 30, 'في الوظيفة', d=0.4, wash_d=0.3)
    f.ring(-430, 150, 560, 400, 'محد يتمناها', d=0.45)
    f.text('الوظيفة العادية', -430, -120, 96, 'في الوظيفة', dt=0.2, d=0.5)
    # the definition
    g.shot('هذي موهبة', 20, 10, 1.03, 0.3, d=0.9)
    g.ground(-1000, 1000, G, 'هذي موهبة')
    g.text('موهبة مخفية', -60, -235, 150, 'موهبة مخفية', d=0.5, c=CORAL, mark='موهبة')
    g.person(430, G + 24, 410, 'شي صار', **SARA, flip=True, z=6, poses=[(None, 'stand'), ('سهل عليك', 'cheer')])
    g.text('سهل عليك', 560, -30, 96, 'سهل عليك', d=0.35)
    g.person(-450, G + 24, 400, 'وغيرك للحين', tone=PALE, z=5, poses=[(None, 'look'), ('يخاف منه', 'sad')])
    g.text('يخوّف غيرك', -560, -30, 96, 'وغيرك للحين', d=0.4)
    g.door(-10, 10, 220, 402, TEAL, [], cue='كثر ما', d=0.4, glow=False)
    return p


def close():
    p = Page('close', 5)
    a, b, c, d, e, f, g, h = road(p, 8)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(470, G + 24, 430, None, c=YOU, flip=True, z=6, poses=[(None, 'stand'), ('وظيفتك', 'look'), ('وش علّمتك', 'think')])
    a.text('دورك', 470, -140, 110, 'دورك', d=0.3, c=CORAL)
    a.draw(D.briefcase(), -330, 100, 'وظيفتك', d=0.4, wash_d=0.3)
    a.text('وش علّمتك؟', -230, -170, 150, 'وش علّمتك', d=0.4, mark='علّمتك')
    # three ordinary jobs
    b.shot('خدمة عملاء', 20, 10, 1.03, 0.3, d=0.7)
    b.ground(-1000, 1000, G, 'خدمة عملاء')
    b.text('خدمة عملاء', 20, -290, 116, 'خدمة عملاء', d=0.35)
    b.person(430, G + 24, 420, 'خدمة عملاء', c=YOU, flip=True, z=6, poses=[(None, 'talk')])
    b.person(-430, G + 24, 420, 'خدمة عملاء', dt=0.2, c=OLIVE, z=5, poses=[(None, 'shrug'), ('معصّب. محاسب', 'stand')])
    b.draw(D.scribble(300, 130), -580, -150, 'واحد معصّب', dt=-0.6, d=0.3, until='محاسب')
    b.text('تهدّي المعصّب', 20, 60, 96, 'تهدّي واحد', d=0.45, c=CORAL)
    c.shot('محاسب', 20, 10, 1.03, -0.3, d=0.7)
    c.ground(-1000, 1000, G, 'محاسب')
    c.text('محاسب', 20, -290, 120, 'محاسب', d=0.3)
    c.person(540, G + 24, 420, 'محاسب', c=YOU, flip=True, z=6, poses=[(None, 'look'), ('الفلوس وين', 'point')])
    for i in range(6):
        c.draw(D.coin(44), 160 - 150 * i, 130 + 40 * i, 'الفلوس وين', dt=0.07 * i, d=0.15, wash_d=0.12, pop=i % 2 == 0)
    c.draw(D.magnifier(130), -560, 150, 'وين تضيع', dt=-0.1, d=0.35, wash_d=0.3, z=6)
    c.text('يشوف وين تضيع', -60, -80, 100, 'وين تضيع', d=0.45, c=CORAL)
    d.shot('أم عندها', 20, 10, 1.03, 0.3, d=0.7)
    d.ground(-1000, 1000, G, 'أم عندها')
    d.text('أم', 20, -290, 130, 'أم عندها', d=0.2)
    d.person(430, G + 24, 430, 'أم عندها', c=TEAL, cloak=(70, 118, 122), flip=True, z=6, poses=[(None, 'hands'), ('تديرين', 'point')])
    for i, x in enumerate((90, -130, -340, -540)):
        d.person(x, G + 24, 270 - 26 * i, 'أربع عيال', dt=0.1 * i - 0.15, c=(OCHRE, GREEN, BLUE, ROSE)[i], z=5, poses=[(None, 'cheer' if i % 2 else 'wave')])
    d.text('تدير فريق كامل', -180, -80, 110, 'فريق كامل', dt=-0.3, d=0.45, c=CORAL)
    # you will not see it alone
    e.shot('بس ما', 20, 0, 1.03, -0.3, d=0.8)
    e.ground(-1000, 1000, G, 'بس ما')
    e.person(520, G + 24, 430, 'بس ما', c=YOU, flip=True, z=6, poses=[(None, 'think'), ('فلا تفكر', 'shrug'), ('اسأل', 'cheer')])
    e.draw(D.eye(330), -230, -40, 'بتشوفها لحالك', dt=-0.2, d=0.4, wash_d=0.3, until='فلا تفكر')
    e.cross(-65, 10, 420, 260, 'لحالك، لأنها', dt=0.1, until='فلا تفكر')
    e.text('لأنها سهلة عليك', -130, 250, 96, 'سهلة عليك', dt=-0.2, d=0.5, until='فلا تفكر')
    e.text('اسأل', -180, 0, 330, 'اسأل. افتح', d=0.3, c=CORAL, mark='اسأل')
    # the message
    f.shot('افتح جوالك', 20, 0, 1.02, 0.3, d=0.8)
    f.ground(-1000, 1000, G, 'افتح جوالك')
    f.draw(D.phone(420, 720), 270, -350, 'افتح جوالك', d=0.4, wash_d=0.3)
    for i, x in enumerate((-180, -430, -680)):
        f.person(x, G + 24, 330, 'وأرسل لثلاثة', dt=0.15 * i, c=(OLIVE, TEAL, OCHRE)[i], z=5, poses=[(None, 'stand'), ('اقرا الردود', 'hold')])
    f.draw(D.bubble(370, 330, 'left', CHAT), 295, -150, 'وش الشي', dt=-0.1, d=0.3, wash_d=0.25, z=5)
    f.text('وش الشي\nاللي لو احتجته\nتدق علي أنا؟', 480, -10, 54, 'وش الشي', d=1.9, halo=False, z=6)
    for i, x in enumerate((-180, -430, -680)):
        f.draw(D.bubble(215, 120, 'left' if i else 'right', CREAM), x - 108, -90 - 30 * (i % 2), 'اقرا الردود', dt=0.15 * i - 0.1, d=0.25, wash_d=0.2, pop=True)
        f.text('تهدّيني', x, -40 - 30 * (i % 2), 58, 'الكلمة اللي', dt=0.1 * i, d=0.2, halo=False, c=CORAL, z=6)
    f.text('موهبتك', -430, -240, 150, 'هي موهبتك', d=0.35, c=CORAL, mark='موهبتك')
    # one person, this week
    g.shot('وهالأسبوع', 20, 10, 1.03, -0.3, d=0.8)
    g.ground(-1000, 1000, G, 'وهالأسبوع')
    g.draw(D.calendar(250, 230), 560, -290, 'وهالأسبوع', d=0.35, wash_d=0.3)
    g.person(330, G + 24, 420, 'سوّها لواحد', dt=-0.4, c=YOU, flip=True, z=6, poses=[(None, 'walk', -140, 0.0), ('وشوف وش', 'look', -140)])
    g.draw(D.gift(150, 130, TEAL), -40, 230, 'سوّها لواحد', d=0.3, wash_d=0.25, z=7)
    g.person(-280, G + 24, 410, 'محتاجها. واحد', dt=-0.2, c=OLIVE, z=5, poses=[(None, 'stand'), ('وشوف وش', 'cheer')])
    g.text('واحد بس', 20, -230, 170, 'واحد بس', d=0.3, c=CORAL, mark='واحد')
    # the last line
    h.shot('سارة قضت', 20, 10, 1.03, 0.3, d=0.8)
    h.ground(-1000, 1000, G, 'سارة قضت')
    h.person(600, G + 24, 430, 'سارة قضت', **SARA, flip=True, z=6, poses=[(None, 'stand'), ('تسمع لا', 'look'), ('وطلعت منها', 'walk', -240, 0.0), ('تجيب نعم', 'cheer', -240)])
    for i in range(7):
        h.text('لا', 330 - 170 * i, -260 + 50 * (i % 2), 116, 'تسمع لا', dt=0.1 * i - 0.6, d=0.15, c=CORAL)
    h.door(-420, -60, 290, 472, TEAL, [dict(cue='تجيب نعم', to=1, dt=-0.1, d=0.6)], cue='وطلعت منها', d=0.4)
    h.text('نعم', 20, 60, 210, 'نعم.', dt=-0.15, d=0.35, mark='نعم')
    return p


PAGES = {'hook': hook, 'doors': doors, 'scissors': scissors, 'minutes': minutes, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

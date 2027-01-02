"""EP004 in the v8 format: one road, from a contract of one page back to the basement where it was earned, and to the page
again. The same woman (Mrs. B, grey hair, teal dress) all the way; the camera only goes forward (right to left)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "06-tools", "sketch"))
from artist import BLUE, CORAL, GREEN, GREY, INK, NAVY, OCHRE, OLIVE, RED, ROSE, TEAL, YELLOW, Page, save_all  # noqa: E402
import drawings as D  # noqa: E402
from parts import ASK, CREAM, PALE, Cell  # noqa: E402

OUT = os.path.join(HERE, "sketch")
G = 412  # the road
CHAT = (203, 228, 200)

MRSB = dict(c=TEAL, cloak=(196, 196, 202))    # a teal dress, grey hair
WARREN, JUDGE, YOU = NAVY, (78, 70, 74), YELLOW


def road(p, n, w=1900):
    return [Cell(p, -w * i, 0) for i in range(n)]


def page_and_a_bit(a, x, y, cue, **k):
    """The contract: one page, and the first lines of another."""
    a.draw(D.sheet(290, 370, 9), x, y, cue, d=0.4, wash_d=0.3, **k)
    a.draw(D.sheet(290, 120, 2, False), x - 320, y, cue, **{**k, 'dt': k.get('dt', 0) + 0.25}, d=0.3, wash_d=0.25)


def hook():
    p = Page('hook', 1)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.draw(D.shop(640, 500, TEAL), -800, G - 4, None, d=0.6)
    a.text('محل أثاث', -480, -190, 110, 'محل أثاث', d=0.35)
    a.person(640, G + 24, 430, None, c=WARREN, tie=True, flip=True, z=6, poses=[(None, 'stand'), ('يدخل', 'walk', -360, 0.0), ('أغنى واحد', 'wave', -360)])
    a.text('1983', 560, -210, 140, 'ألف وتسعمية', d=0.45, c=CORAL, until='الرجل اللي')
    a.names('وارن بافيت', 'Warren Buffett', 300, -285, 'الرجل اللي', None, size=100, dt=-0.1)
    a.text('أغنى واحد في العالم', 300, -70, 66, 'أغنى واحد', d=0.6, mark='أغنى واحد')
    # two questions
    b.shot('يبي يشتري', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'يبي يشتري')
    b.person(600, G + 24, 430, 'يبي يشتري', c=WARREN, tie=True, flip=True, z=6, poses=[(None, 'stand'), ('المبنى ملكك', 'talk'), ('وخلصت', 'cheer')])
    b.person(-560, G + 24, 390, 'من حرمة', **MRSB, z=6, poses=[(None, 'stand'), ('إيه. عليك', 'point'), ('قالت: لا', 'shrug'), ('وخلصت', 'cheer')])
    b.text('89 سنة', -560, -130, 130, 'تسعة وثمانين', d=0.4, c=CORAL, mark='89', until='قالت: إيه')
    b.says('المبنى ملكك؟', 270, -230, 590, 180, 'المبنى ملكك', 92, 'right', until='عليك ديون')
    b.says('إيه', -260, -110, 300, 170, 'إيه. عليك', 110, 'left', until='قالت: لا')
    b.says('عليك ديون؟', 270, -230, 560, 180, 'عليك ديون', 92, 'right')
    b.says('لا', -260, -110, 300, 180, 'قالت: لا', 120, 'left', dt=0.25)
    b.text('وخلصت!', 20, 170, 150, 'وخلصت', d=0.3, c=CORAL, mark='وخلصت')
    # the contract
    c.shot('أكثر من خمسين', 20, 0, 1.02, 0.3, d=0.9)
    for i, x in enumerate((720, 500, 280)):
        c.draw(D.stackcash(6 + i, 200), x - 60, 330, 'أكثر من خمسين', dt=0.12 * i, d=0.3, wash_d=0.25)
    c.text('+50 مليون دولار', 430, -230, 112, 'خمسين مليون', d=0.55, c=CORAL, mark='50 مليون')
    page_and_a_bit(c, -200, -90, 'بعقد طوله')
    c.text('صفحة وشوي', -380, -220, 120, 'صفحة وشوي', d=0.4)
    c.draw(D.briefcase(), -800, 90, 'لا محامين', d=0.3, wash_d=0.25)
    c.cross(-700, 160, 280, 230, 'محامين. ولا', dt=0.05)
    c.draw(D.openbook(300), -560, 250, 'دفاترها', dt=-0.3, d=0.3, wash_d=0.25)
    c.cross(-410, 320, 340, 170, 'دفاترها', dt=0.15)
    # your used car
    d.shot('أنت لو', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'أنت لو')
    d.person(620, G + 24, 420, 'أنت لو', c=YOU, flip=True, z=6, poses=[(None, 'stand'), ('يفحصونها', 'shrug')])
    d.draw(D.smallcar(), -160, G - 2, 'سيارة مستعملة', dt=-0.2, s=1.35, d=0.4, wash_d=0.3)
    for i, x in enumerate((-60, 150, 360)):
        d.draw(D.magnifier(74), x - 60, 10 + 30 * (i % 2), 'يفحصونها', dt=0.3 * i, d=0.25, wash_d=0.2, z=7, pop=True)
    d.text('× 3', -480, 60, 220, 'ثلاث مرات', d=0.3, c=CORAL)
    d.text('سيارة مستعملة', 60, -230, 112, 'سيارة مستعملة', d=0.45)
    # down to the basement
    e.shot('كيف كلمتها', 20, 10, 1.02, 0.3, d=0.9)
    e.bubble(470, -210, 273, 203, 'كيف كلمتها', 'left', ASK, pop=True, z=5)
    e.text('؟', 470, -192, 118, 'كيف كلمتها', dt=0.18, d=0.2, halo=False, z=6)
    e.text('كلمة', 130, -200, 150, 'كلمتها لحالها', d=0.3)
    e.ground(-1000, 1000, 40, 'القصة تبدأ')
    for i in range(5):
        e.draw(D.box(150, 62, (OCHRE, ROSE, TEAL, ASK, CREAM)[i], 6), 300 - 150 * i, 60 + 62 * i, 'تحت الأرض', dt=0.09 * i - 0.2, d=0.15, wash_d=0.15)
    e.text('تحت الأرض', -530, 210, 112, 'تحت الأرض', dt=0.1, d=0.45, c=CORAL, mark='تحت')
    return p


def basement():
    p = Page('basement', 2)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(560, G + 24, 400, None, **MRSB, flip=True, z=6, poses=[(None, 'wave'), ('وصلت أمريكا', 'walk', -260, 0.0), ('وما تتكلم', 'shrug', -260)])
    a.names('روز بلومكن', 'Rose Blumkin', 440, -270, 'روز', None, size=108, dt=0.0)
    a.text('مسز بي', -120, -220, 150, 'مسز بي', d=0.35, c=CORAL, mark='مسز بي')
    a.text('23 سنة', 660, 110, 92, 'ثلاثة وعشرين', d=0.35)
    a.draw(D.skyline(900), -900, G - 6, 'وصلت أمريكا', dt=-0.1, d=0.45, s=0.74, wash_d=0.35)
    a.draw(D.bubble(330, 170, 'right', CREAM), -60, -90, 'وما تتكلم', d=0.25, wash_d=0.2, until='ولا تعلمت')
    a.text('English', 105, -15, 84, 'إنجليزي. ولا', dt=-0.3, d=0.3, font='latin', en=True, halo=False, z=6, until='ولا تعلمت')
    a.cross(105, -5, 330, 170, 'إنجليزي. ولا', dt=0.05, until='ولا تعلمت')
    a.draw(D.openbook(360), -210, 50, 'تعلمت تقراه', dt=-0.1, d=0.3, wash_d=0.25)
    a.cross(-30, 130, 380, 210, 'طول عمرها', dt=-0.1)
    # five hundred borrowed dollars
    b.shot('وفي ألف وتسعمية وسبعة', 20, 10, 1.01, 0.3, d=0.9)
    b.ground(-1000, 1000, 60, 'وفتحت محل')
    b.text('1937', 620, -225, 130, 'ألف وتسعمية وسبعة', d=0.45, c=CORAL)
    b.text('500 دولار', 150, -225, 116, 'خمسمية دولار', d=0.4, mark='500')
    b.draw(D.stackcash(1, 190), 60, -90, 'خمسمية دولار', dt=0.1, d=0.3, wash_d=0.25, until='وفتحت محل')
    b.draw(D.shop(420, 300, GREY), -560, 56, 'تحت محل', dt=-0.2, d=0.4, wash_d=0.3)
    b.text('محل زوجها', -350, -290, 84, 'محل زوجها', d=0.4)
    b.draw(D.box(1000, 310, (196, 178, 156), 6), -700, 92, 'في قبو', dt=-0.3, d=0.4, wash_d=0.3)
    b.draw(D.lamp(60), -200, 92, 'في قبو', d=0.25, wash_d=0.2, z=5)
    b.draw(D.carpet(RED, 260, 34), -640, 390, 'محل أثاث', dt=0.1, d=0.3, wash_d=0.25, z=5)
    b.draw(D.sofa(), -310, 392, 'محل أثاث', dt=0.3, d=0.3, wash_d=0.25, z=5, s=0.72)
    b.person(160, 408, 250, 'في قبو', dt=0.1, **MRSB, flip=True, z=6, poses=[(None, 'cheer')])
    b.text('القبو', 500, 240, 150, 'في قبو', dt=0.1, d=0.35, c=CORAL)
    # three rules
    c.shot('لا ديكور', 20, 0, 1.02, -0.3, d=0.9)
    c.text('ديكور', 430, -250, 100, 'لا ديكور', d=0.25, until='عندها ثلاث')
    c.cross(430, -240, 300, 150, 'ديكور، ولا', dt=0.0, until='عندها ثلاث')
    c.text('إعلانات كبيرة', -260, -250, 100, 'إعلانات كبيرة', d=0.3, until='عندها ثلاث')
    c.cross(-260, -240, 560, 160, 'كبيرة. عندها', dt=-0.1, until='عندها ثلاث')
    c.text('3 قواعد', -40, -260, 150, 'ثلاث قواعد', d=0.35, c=CORAL, mark='3')
    for i, (w, q) in enumerate((('بيع رخيص', 'بيع رخيص'), ('قل الصدق', 'وقل الصدق'), ('لا تغش', 'ولا تغش'))):
        c.card(560 - 560 * i, 90, 490, 300, q, d=0.25)
        c.text(str(i + 1), 560 - 560 * i, 10, 100, q, dt=0.05, d=0.15, c=CORAL, halo=False, z=6)
        c.text(w, 560 - 560 * i, 140, 92, q, dt=0.1, d=0.3, halo=False, z=6)
    # he comes back with a neighbour
    d.shot('الزبون يشتري', 20, 10, 1.03, 0.3, d=0.9)
    d.ground(-1000, 1000, G, 'الزبون يشتري')
    d.draw(D.shop(560, 440, TEAL), -800, G - 4, 'الزبون يشتري', dt=-0.2, d=0.45, wash_d=0.35)
    d.person(-120, G + 24, 400, 'الزبون يشتري', c=OCHRE, z=6, poses=[(None, 'cheer'), ('مرة، ويرجع', 'walk', 330, 0.0), ('ومعه جاره', 'walk', 130, 0.0)])
    d.person(560, G + 24, 400, 'ومعه جاره', dt=-0.2, c=OLIVE, flip=True, z=5, poses=[(None, 'walk', -200, 0.0)])
    d.text('ويرجع…', 280, -230, 120, 'ويرجع', d=0.3)
    d.text('ومعه جاره', 280, -70, 120, 'ومعه جاره', d=0.4, c=CORAL, mark='جاره')
    return p


def court():
    p = Page('court', 3)
    a, b, c, d = road(p, 4)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.person(620, G + 24, 400, None, **MRSB, flip=True, z=6, poses=[(None, 'stand'), ('وش التهمة', 'shrug')])
    a.draw(D.tower(360, 560, GREY, 4, 3, 'flat'), -820, G, 'شركة سجاد', dt=-0.1, d=0.4, wash_d=0.35)
    a.draw(D.carpet(RED, 330, 42), -420, G - 4, 'شركة سجاد', dt=0.15, d=0.3, wash_d=0.25, z=5)
    a.text('شركة سجاد', -560, -220, 84, 'شركة سجاد', d=0.4)
    a.draw(D.folder(360, 250), -60, -60, 'قضية', dt=-0.2, d=0.3, wash_d=0.25, sound='paper')
    a.text('قضية', 120, 80, 104, 'قضية', d=0.25, halo=False, z=6)
    a.text('التهمة؟', 220, -230, 124, 'وش التهمة', d=0.35, c=CORAL, until='تبيع رخيص')
    a.text('تبيع رخيص زيادة!', 210, -230, 106, 'تبيع رخيص', d=0.5, c=CORAL, mark='رخيص')
    # her numbers, in front of the judge
    b.shot('وقفت قدام', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'وقفت قدام')
    b.person(-620, 210, 330, 'قدام القاضي', dt=-0.2, c=JUDGE, bust=True, z=2, poses=[(None, 'stand'), ('وغيري يبيعه', 'think')])
    b.draw(D.box(420, 300, (170, 120, 84), 10), -830, G - 300, 'قدام القاضي', d=0.35, wash_d=0.3, z=4)
    b.draw(D.gavel(), -770, 150, 'القاضي، وحكت', d=0.3, wash_d=0.25, z=5, s=0.8)
    b.person(660, G + 24, 390, 'وقفت قدام', **MRSB, flip=True, z=6, poses=[(None, 'talk'), ('ما خبّت', 'hands')])
    for i, (w, n, q, h, col) in enumerate((('تشتريه', '$3', 'بثلاثة دولار', 130, GREEN), ('تبيعه', '$3.95', 'بأربعة إلا', 172, ASK), ('غيرها', '$8', 'بثمانية', 346, CORAL))):
        x = 370 - 290 * i
        b.draw(D.box(200, h, col, 8), x - 100, G - h, q, dt=-0.15, d=0.3, wash_d=0.25)
        b.text(n, x, G - h - 60, 88, q, d=0.25, en=True)
        b.text(w, x, G - 46, 58, q, dt=0.1, d=0.2, halo=False, z=6)
    b.text('ما خبّت رقم', 210, -270, 124, 'ما خبّت', d=0.4, c=CORAL, mark='رقم')
    # the judge buys a carpet
    c.shot('القاضي حكم', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'القاضي حكم')
    c.draw(D.gavel(), 420, -150, 'القاضي حكم', d=0.3, wash_d=0.25, until='اليوم الثاني', moves=[dict(cue='حكم لها', dt=0.0, r=-14, d=0.2), dict(cue='حكم لها', dt=0.25, r=0, d=0.15)])
    c.text('لها!', 180, -30, 170, 'حكم لها', d=0.3, c=GREEN, until='اليوم الثاني')
    c.text('اليوم الثاني', 420, -245, 110, 'اليوم الثاني', d=0.4)
    c.draw(D.shop(560, 440, TEAL), -820, G - 4, 'اليوم الثاني', dt=0.1, d=0.45, wash_d=0.35)
    c.person(620, G + 24, 420, 'القاضي نفسه', c=JUDGE, flip=True, z=6, poses=[(None, 'walk', -360, 0.0), ('واشترى منها', 'cheer', -360)])
    c.person(-120, G + 24, 390, 'جا المحل', **MRSB, z=6, poses=[(None, 'wave'), ('واشترى منها', 'cheer')])
    c.draw(D.carpet(RED, 380, 50), 330, G - 4, 'منها سجاد', d=0.35, wash_d=0.3, z=7)
    c.text('1,400 دولار', 400, -95, 110, 'ألف وأربعمية', d=0.5, c=CORAL, mark='1,400')
    # the line
    d.shot('لما تقول', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'لما تقول')
    d.text('الحقيقة كاملة', 60, -230, 160, 'الحقيقة كاملة', d=0.5, c=CORAL, mark='كاملة')
    d.person(330, G + 24, 400, 'لما تقول', **MRSB, flip=True, z=6, poses=[(None, 'talk'), ('يصير زبونك', 'cheer')])
    d.person(-330, G + 24, 420, 'اللي يحاكمك', c=JUDGE, z=5, poses=[(None, 'point'), ('يصير زبونك', 'cheer')])
    d.text('يحاكمك', -610, 30, 96, 'اللي يحاكمك', d=0.3, until='يصير زبونك')
    d.text('زبونك', -610, 30, 130, 'زبونك.', d=0.3, c=GREEN)
    return p


def debt():
    p = Page('debt', 4)
    a, b, c, d, e, f = road(p, 6)
    a.shot(None, 20, 10, 1.03, 0.3)
    a.ground(-1000, 1000, G)
    a.person(480, G + 24, 390, None, **MRSB, flip=True, z=6, poses=[(None, 'stand'), ('البيع طاح', 'sad'), ('ما معها', 'shrug')])
    a.text('بداية الخمسينات', 430, -250, 96, 'بداية الخمسينات', d=0.5, c=CORAL)
    for i in range(5):
        a.draw(D.box(110, 330 - 70 * i, CORAL if i > 2 else OCHRE, 6), 60 - 150 * i, G - 330 + 70 * i, 'البيع طاح', dt=0.07 * i - 0.1, d=0.15, wash_d=0.15, sound='pencil' if i % 2 else 'none')
    a.text('البيع طاح', -430, -60, 120, 'البيع طاح', d=0.35)
    for i, (x, y) in enumerate(((330, -150), (420, -120), (520, -160), (600, -110))):
        a.draw(D.sheet(110, 130, 4), x - 40, y, 'والفواتير', dt=0.1 * i, d=0.2, wash_d=0.15, z=5, sound='paper')
    # a man from the bank
    b.shot('جاها واحد', 20, 10, 1.02, -0.3, d=0.9)
    b.ground(-1000, 1000, G, 'جاها واحد')
    b.person(620, G + 24, 420, 'جاها واحد', c=OLIVE, tie=True, flip=True, z=6, poses=[(None, 'walk', -300, 0.0), ('وعرف بوضعها', 'look', -300), ('وطلّع لها', 'hold', -300)])
    b.text('من البنك', 560, -130, 92, 'من البنك', d=0.3, until='خمسين ألف')
    b.draw(D.cupboard(230, 380), -60, G - 4, 'يشتري دولاب', dt=-0.1, d=0.4, wash_d=0.3)
    b.person(-360, G + 24, 390, 'يشتري دولاب', **MRSB, z=6, poses=[(None, 'point'), ('وعرف بوضعها', 'sad'), ('وطلّع لها', 'cheer')])
    b.draw(D.stackcash(5, 200), -760, G - 4, 'خمسين ألف', dt=-0.1, d=0.35, wash_d=0.3)
    b.text('قرض 50,000 دولار', -40, -230, 116, 'خمسين ألف', d=0.6, c=CORAL, mark='50,000')
    # three days in the hall
    c.shot('استأجرت صالة', 20, 10, 1.02, 0.3, d=0.9)
    c.ground(-1000, 1000, G, 'استأجرت صالة')
    c.draw(D.institute(), -330, -20, 'استأجرت صالة', dt=0.0, d=0.5, wash_d=0.4, name='hall', until='وباعت ثلاث')
    c.text('صالة المدينة', -140, -230, 110, 'صالة المدينة', d=0.4, until='وباعت ثلاث')
    c.draw(D.sofa(), 560, G - 4, 'ونقلت لها', d=0.25, wash_d=0.2, s=0.75, z=5)
    c.draw(D.carpet(RED, 300, 40), 230, G - 4, 'ونقلت لها', dt=0.15, d=0.25, wash_d=0.2, z=5)
    c.draw(D.cupboard(150, 250), 380, G - 84, 'البضاعة، وباعت', dt=-0.1, d=0.25, wash_d=0.2, z=3)
    c.crowd([80, -40, -160, -280, -400, -520, -640, -760], G + 18, 300, 'وباعت ثلاث', step=0.06, tone=None, c=OCHRE, poses=[(None, 'cheer')])
    for i, x in enumerate((-240, -470, -700)):
        c.draw(D.calendar(190, 180), x - 95, -170, 'ثلاث أيام', dt=0.22 * i, d=0.2, wash_d=0.15, sound='paper')
        c.text(str(i + 1), x, -55, 92, 'ثلاث أيام', dt=0.22 * i + 0.1, d=0.12, c=CORAL, halo=False, z=6)
    c.text('250,000 دولار', 330, -230, 122, 'ربع مليون', d=0.5, c=CORAL, mark='250,000')
    # no debt, ever again
    d.shot('سددت اللي', 20, 10, 1.03, -0.3, d=0.9)
    d.ground(-1000, 1000, G, 'سددت اللي')
    d.person(480, G + 24, 400, 'سددت اللي', **MRSB, flip=True, z=6, poses=[(None, 'stand'), ('بدون ديون', 'cheer')])
    d.draw(D.sheet(270, 340, 7), -330, 20, 'سددت اللي', d=0.3, wash_d=0.25)
    d.draw(D.tick(150), -290, 110, 'عليها، وكملت', dt=-0.1, d=0.25, z=6)
    d.text('بدون ديون', -60, -210, 170, 'بدون ديون', d=0.45, c=CORAL, mark='بدون')
    # back to his question
    e.shot('الحين ارجع', 20, 10, 1.02, 0.3, d=0.9)
    e.ground(-1000, 1000, G, 'الحين ارجع')
    e.person(600, G + 24, 430, 'الحين ارجع', c=WARREN, tie=True, flip=True, z=6, poses=[(None, 'talk'), ('وهو كتبها', 'hold')])
    e.person(-620, G + 24, 390, 'الحين ارجع', dt=0.15, **MRSB, z=6, poses=[(None, 'stand'), ('جوابها كان', 'shrug'), ('كلمتها كانت', 'cheer')])
    e.says('عليك ديون؟', 300, -230, 560, 180, 'عليك ديون', 92, 'right', until='وهو كتبها')
    e.says('لا', -360, -130, 280, 180, 'جوابها كان', 120, 'left', until='وهو كتبها')
    e.text('جاهز من +30 سنة', -20, 130, 104, 'ثلاثين سنة', dt=-0.4, d=0.5, c=CORAL, mark='+30', until='وهو كتبها')
    e.draw(D.sheet(820, 470, 0, False), -420, -230, 'وهو كتبها', d=0.35, wash_d=0.3, z=3)
    e.text('للمساهمين', 180, -165, 62, 'للمساهمين', d=0.35, halo=False, font='note', z=6)
    e.text('كلمتها\nكانت تكفيني', -10, 65, 118, 'كلمتها كانت', d=0.8, halo=False, c=CORAL, mark='تكفيني', z=6)
    # trust is money
    f.shot('الثقة عملة', 20, 10, 1.02, -0.3, d=0.9)
    f.ground(-1000, 1000, G, 'الثقة عملة')
    f.text('الثقة عملة', -40, -220, 200, 'الثقة عملة', d=0.45, c=CORAL, mark='عملة')
    for i in range(9):
        f.draw(D.coin(42), 640 - 92 * i, 330 - 34 * i, 'تجمعها قرش', dt=0.12 * i, d=0.14, wash_d=0.12, pop=True, sound='coin' if i % 3 == 0 else 'none')
    f.draw(D.moon(56), 560, 20, 'محد يشوفك', dt=-0.2, d=0.3, wash_d=0.25)
    f.draw(D.key(330), -440, 200, 'تشتري لك', d=0.35, wash_d=0.3, pop=True)
    f.draw(D.stackcash(3, 180), -780, G - 4, 'الفلوس ما', d=0.3, wash_d=0.25)
    f.cross(-690, 350, 250, 180, 'ما تشتريه', dt=0.0)
    return p


def close():
    p = Page('close', 5)
    a, b, c, d, e = road(p, 5)
    a.shot(None, 20, 10, 1.03, -0.3)
    a.ground(-1000, 1000, G)
    a.person(640, G + 24, 410, None, c=YOU, flip=True, z=6, poses=[(None, 'stand'), ('رصيدك', 'think'), ('فابدأ اليوم', 'cheer')])
    a.text('رصيدك كم؟', 80, -250, 140, 'رصيدك عند', d=0.45, c=CORAL, until='فابدأ اليوم')
    a.card(190, 70, 560, 330, 'كل وعد', c=(222, 236, 214))
    a.text('وعد وفيته', 190, 10, 84, 'كل وعد', dt=0.1, d=0.35, halo=False, z=6)
    a.text('+ إيداع', 190, 140, 108, 'إيداع. وكل', dt=-0.05, d=0.3, halo=False, c=(72, 128, 72), z=6)
    a.card(-480, 70, 620, 330, 'وكل «بكرة', c=(244, 214, 204))
    a.text('بكرة إن شاء الله', -480, 10, 74, 'وكل «بكرة', dt=0.15, d=0.5, halo=False, z=6)
    a.text('− سحب', -480, 140, 108, 'سحب. فابدأ', dt=-0.05, d=0.3, halo=False, c=CORAL, z=6)
    a.text('إيداع واحد اليوم', -60, -250, 128, 'بإيداع واحد', dt=-0.3, d=0.5, c=CORAL, mark='واحد')
    # who is waiting
    b.shot('افتح محادثاتك', 20, 0, 1.02, 0.3, d=0.9)
    b.ground(-1000, 1000, G, 'افتح محادثاتك')
    b.draw(D.phone(420, 720), 280, -345, 'افتح محادثاتك', d=0.4, wash_d=0.3)
    for i in range(3):
        b.draw(D.bubble(300, 120, 'left'), 340, -220 + 150 * i, 'مين ينتظر', dt=0.15 * i - 0.1, d=0.2, wash_d=0.15, z=5, pop=True)
        b.text('وين طلبي؟', 490, -155 + 150 * i, 50, 'مين ينتظر', dt=0.15 * i + 0.1, d=0.2, halo=False, z=6)
    b.text('قريب', -270, -230, 130, 'قريب. عطه', dt=-0.1, d=0.25)
    b.cross(-270, -220, 330, 170, 'قريب. عطه', dt=0.25)
    b.draw(D.calendar(300, 270), -780, -60, 'عطه يوم', d=0.35, wash_d=0.3)
    b.draw(D.clockface(110), -230, 90, 'وساعة. وسلّمه', dt=-0.2, d=0.3, wash_d=0.25)
    b.text('يوم وساعة', -430, 300, 118, 'عطه يوم', dt=0.3, d=0.4, c=CORAL, mark='يوم')
    b.ring(-690, 90, 110, 90, 'قبلها بيوم', d=0.25)
    # tell him the fault
    c.shot('وفي البضاعة', 20, 10, 1.02, -0.3, d=0.9)
    c.ground(-1000, 1000, G, 'وفي البضاعة')
    c.person(560, G + 24, 420, 'وفي البضاعة', c=YOU, flip=True, z=6, poses=[(None, 'look'), ('قله له', 'point'), ('عادي. بيرجع', 'shrug')])
    c.draw(D.cupboard(240, 380, OCHRE), 90, G - 4, 'وفي البضاعة', dt=0.05, d=0.35, wash_d=0.3)
    c.ring(260, 270, 130, 110, 'عيب؟ قله', dt=-0.2, d=0.25, z=8)
    c.text('هنا عيب', 380, -130, 104, 'قله له', d=0.35, c=CORAL)
    c.person(-240, G + 24, 410, 'قبل ما', dt=-0.1, c=OLIVE, z=5, poses=[(None, 'look'), ('يمكن تروح', 'walk', -480, 0.0), ('بيرجع لك', 'walk', -60, 0.0), ('ما لعب', 'cheer', -60)])
    c.text('بيرجع لك', -400, -230, 140, 'بيرجع لك', d=0.4, c=CORAL, mark='بيرجع')
    # one, then the next
    d.shot('سوّها مع', 20, 10, 1.03, 0.3, d=0.8)
    d.ground(-1000, 1000, G, 'سوّها مع')
    d.person(560, G + 24, 420, 'سوّها مع', c=YOU, flip=True, z=6, poses=[(None, 'hands')])
    d.person(100, G + 24, 400, 'زبون واحد', dt=-0.2, c=OLIVE, z=5, poses=[(None, 'cheer')])
    d.person(-300, G + 24, 400, 'وبعده الثاني', dt=-0.1, c=OCHRE, z=5, poses=[(None, 'cheer')])
    d.text('1', 100, -120, 170, 'زبون واحد', d=0.2, c=CORAL)
    d.text('2', -300, -120, 170, 'وبعده الثاني', d=0.2, c=CORAL)
    # forty-six years on a page
    e.shot('مسز بي', 20, 10, 1.03, -0.3, d=0.8)
    e.ground(-1000, 1000, G, 'مسز بي')
    e.person(640, G + 24, 390, 'مسز بي', **MRSB, flip=True, z=6, poses=[(None, 'stand'), ('وصرفتها كلها', 'cheer')])
    for i in range(12):
        e.draw(D.coin(40), 420 - 100 * (i % 4), 340 - 92 * (i // 4), 'قعدت تجمع', dt=0.06 * i, d=0.12, wash_d=0.1, pop=i % 3 == 0, sound='coin' if i % 4 == 0 else 'none')
    e.text('46 سنة', 340, -210, 135, 'ستة وأربعين', d=0.4, c=CORAL, mark='46')
    page_and_a_bit(e, -430, 10, 'وصرفتها كلها', dt=0.1)
    e.text('صفحة وشوي', -380, -200, 118, 'صفحة وشوي', d=0.45)
    return p


PAGES = {'hook': hook, 'basement': basement, 'court': court, 'debt': debt, 'close': close}

if __name__ == '__main__':
    save_all([PAGES[n]() for n in ([n for n in sys.argv[1:] if n in PAGES] or PAGES)], OUT)

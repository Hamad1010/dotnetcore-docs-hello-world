# EP003-short · الملف 03: تموضعك · Publish kit

> The story told again in the short format (framework v8). Written 2 Jan 2027 with [`05-templates/titles-and-thumbnails.md`](../../05-templates/titles-and-thumbnails.md)
> and the `/yt-*` skills. Every title is checked against what is said and against `sources.md`.

## 1. Start here: the package I would publish
The file `EP003-short.mp4` (LENGTH) · **pairing A** · the description of §4 · captions `subtitles.ar.srt` · no cards, no end screen ·
**altered or synthetic content: Yes** (the cloned voice, `01-plan/06` §3) · not made for kids · Education.

The long EP003 was never uploaded; this one takes its place.

## 2. Titles: 30 in 5 groups

### The three pairings to test first
| # | Title | Thumbnail |
|---|---|---|
| A | 258 مليون قدام 1.7 مليون.. مين كسب؟ (35) | Image 1, «1 ضد 150» |
| B | جنبك محل أكبر وأرخص؟ لا تنزّل سعرك! (35) | Image 4, «نجمة وحدة» |
| C | شركة صغيرة وقفت قدام أوبر.. واشتروها بـ3.1 مليار دولار! (55) | Image 2, «لف يمين» |

A title and its thumbnail share no word. The number after each title is its length.

### 1 · من الصفر · The underdog story
1. معهم ريال وقدامهم واحد معه 150.. وما انداسوا! (45)
2. شركة صغيرة وقفت قدام أوبر.. واشتروها بـ3.1 مليار دولار! (55)
3. تعبوا من حجز السيارات في السفر.. فبنوا كريم! (44)
4. بدت موقع بسيط يحجز سيارة.. وانتهت بصفقة 11 مليار ريال! (54)
5. ما كملوا سنتين.. إلا وأوبر عند الباب! (37)
6. العملاق دخل السوق.. وبعد أقل من 6 سنين اشترى الصغير! (52)

### 2 · الوجع اليومي · The pain point
7. جنبك محل أكبر وأرخص؟ لا تنزّل سعرك! (35)
8. منافسك أكبر منك وأشهر منك؟ ادخل على تقييماته! (45)
9. «عند المسجد لف يمين».. والسر كله في هالوصفة! (44)
10. الكابتن واقف في الشارع يدوّر بيتك.. وكذا حلّوها! (48)
11. الناس تعرف منافسك قبلك؟ فيه مكان ما وقف فيه أحد! (48)
12. زباين غيرك يشتكون كل يوم.. وأنت ما تدري وش يقولون! (50)

### 3 · بدون رأس مال · Actionable, zero capital
13. اقرا 20 تعليق على منافسك.. وبتلقى مكانك الفاضي! (47)
14. افتح خرايط جوجل وروح للتقييم السيئ.. فرصتك هناك! (48)
15. سطر واحد في حسابك يفرّقك عن اللي في حارتك! (42)
16. شكوى تتكرر عند غيرك؟ اقلبها وعد عندك! (37)
17. بدون ما تنزّل ريال من سعرك.. كذا توقف قدام الكبير! (50)
18. «نرد عليك خلال 10 دقايق».. وعد بسيط يسويه الصغير! (49)

### 4 · فخاخ تقفل الباب · Business traps
19. تنزّل سعرك عشان تنافس الكبير؟ هذي لعبته هو! (43)
20. لو لعبت لعبة الكبير بتخسر.. فهم غيّروا اللعبة! (46)
21. خريطة وكاش ورقم تدق عليه.. وما احتاجوا مليارات! (47)
22. لا تكتب وعد ما تقدر عليه.. شوف كيف تختاره! (42)
23. وش يجي في راس الزبون أول ما يسمع اسمك؟ (38)
24. تقرا تقييمات الخمس نجوم؟ الفايدة في الثانية! (44)

### 5 · الرقم اللي يفاجئك · The surprising number
25. 258 مليون قدام 1.7 مليون.. مين كسب؟ (35)
26. 3.1 مليار دولار.. والاسم بقى مثل ما هو! (39)
27. أكثر من 30 مليون مستخدم في 15 دولة.. والبداية وصفة بيت! (55)
28. فلوسه أكثر منهم بـ150 مرة.. وفي الآخر اشتراهم! (46)
29. من دبي 2013 إلى 11 مليار ريال.. وش اللي فرق؟ (44)
30. 20 تعليق سلبي تقراها الليلة.. وتعرف وين مكانك! (46)

**Checked against the sources:** «258 مليون» = Google Ventures in Uber, August 2013; «1.7 مليون» = Careem's round the same year (≈ 151 times); «3.1 مليار» = the price agreed in
March 2019 (≈ 11.6 billion riyals); «أكثر من 30 مليون» and «15 دولة» = the same announcement; «أقل من 6 سنين» = Aug 2013 → Mar 2019.
«وما احتاجوا مليارات» speaks of these ideas, not of Careem's later funding rounds.

## 3. Thumbnails: five finished images
`out/thumbnails/1.jpg` … `5.jpg` (1920×1080, sent to the owner), made from `thumbnails/art-*.jpg` and the words in `thumbnails/thumbnails.json`:
`node scripts/thumbwords.cjs EP003-short` in `04-studio` makes them again. No face, no head, no logo.

1. «1 ضد 150»: a tiny green car in front of a giant black one, a skyline behind
2. «لف يمين»: a thobe sleeve points from a car at a minaret and a grocery
3. «عطنا كاش»: cash handed over to a driver
4. «نجمة وحدة»: a phone with one lit star of five, outside bright shops
5. «3.1 مليار دولار»: a tower of money pushed toward a toy green car

## 4. Description (`/yt-seo`)
```
أوبر توصل دبي في 2013 وفلوسها أكثر من فلوس كريم بـ150 مرة. وبعد أقل من ست سنين اشترتها بـ3.1 مليار دولار. هذا هو التموضع: وش يجي في راس الزبون أول ما يسمع اسمك.
وفي آخرها حركة مجانية في خرايط جوجل تلقى فيها مكانك الفاضي.

القصة: كريم ما لعبوا لعبة العملاق. دوّروا مشاكل الناس هنا: العنوان، والكاش، ورقم تدق عليه.

سوّها اليوم (مجانًا):
1) افتح خرايط جوجل، وادخل على أكبر منافس في حيّك.
2) اقرا 20 تعليق من أبو نجمة وحدة.
3) خذ الشكوى اللي تتكرر، واقلبها وعد تقدر عليه.
4) اكتبه أول سطر في حسابك.

0:00 العملاق والصغير
0:29 سيارة ما تجي
0:55 عند المسجد لف يمين
1:20 يفهمني
2:04 مكانك الفاضي

المصادر:
جوجل تحط 258 مليون في أوبر (TechCrunch): https://techcrunch.com/2013/08/22/google-ventures-puts-258m-into-uber-its-largest-deal-ever/
الصفقة (Wamda): https://www.wamda.com/2019/03/uber-acquires-careem-3-1-billion
كريم تشتري عنواني (Wamda): https://www.wamda.com/2015/01/careem-acquires-saudi-based-home-delivery-service-enwani
مشكلة محلية وحل محلي (CNN): https://edition.cnn.com/2017/03/01/middleeast/careem-dubai-startup

الصوت: صوتي أنا، بنسخة رقمية منه.
```
**Searches it should win:** قصة كريم وأوبر · كيف أنافس محل أكبر مني · وش معنى التموضع.

## 5. Tags
التموضع, قصة كريم, كريم واوبر, مدثر شيخة, ماغنوس أولسون, Careem, Uber, المنافسة, تقييمات جوجل, مشروع صغير, تسويق, غرفة الفرص

## 6. First comment, to pin
افتح خرايط جوجل، واقرا 20 تعليق من أبو نجمة وحدة على أكبر منافس في حيّك. الشكوى اللي تتكرر، هي مكانك الفاضي.

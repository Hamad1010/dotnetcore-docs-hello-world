# Template · 30 titles and 5 thumbnail images (every new episode, and every one made again in v8)

The owner's brief of 17 Nov 2026, for EP006 and every video after it, so the whole publish kit comes "in one go". It goes
in the episode's `publish.md`, after the script is approved and before the recording (the description, tags and chapters
come after the recording). Run the titles through `/yt-package` (`title.py`) and report the characters of each; where
the YouTube agent's rules differ from this brief, the brief wins (`CLAUDE.md` rule 12). Example: `03-episodes/EP002-short/publish.md`.

## Part 1 · 30 story-driven titles, in Arabic

- **4 to 5 groups**, named in Arabic and English, for example: من الصفر · The underdog story; الوجع اليومي · The pain point;
  بدون رأس مال · Actionable, zero capital; فخاخ تقفل الباب · Business traps; الرقم اللي يفاجئك · The surprising number.
- **Tone:** deeply human, emotional, grounded in everyday Saudi life (الواسطة، السيرة الذاتية، الاجتماع، المدير، ريال…).
- **The formula:** a struggle or an everyday situation + a simple action + an unexpected big result.
- **Never** fluffy, generic or "AI" marketing words: «الدليل الشامل»، «اكتشف أسرار»، «استراتيجيات مذهلة» and their cousins.
- **The owner's golden examples** (the voice to match):
  - «طردوه في المقابلة فكتب تغريدة بسيطة.. وبعد سنين صار اللي ما توقعه أحد!»
  - «فني تكييف يسأله الكل "ليه يقطر ماي؟" فصوّر دقيقة وحدة وصار اللي ما توقعه!»
  - «"أم سارة" تطبخ في البيت وتبيع وتعبت من كثرة رسائل الزباين.. فسوّت حركة عجيبة!»
  - «بدأ بغرفة صغيرة وخياط واحد.. ويوم استقال صار عنده مصنع!»
- **Our own rules still hold** (`CLAUDE.md` 1, 6): every title is true to the video and to `sources.md`; a labelled
  illustration (مثال توضيحي) never appears in a title as if it were a real person; numbers as the sources give them; no
  income promises. Under each list, one line checks every number against its source.
- **Length:** desktop search cuts near 60 characters, so prefer 45–60; the golden examples run to ~75, which is fine when
  the story needs it. Put the character count after each title.
- **Then:** the three pairings to test first (a title and a thumbnail that share no word).

## Part 2 · 5 finished thumbnail images

The owner's rule, 2 Jan 2027: "from now on, generate 5 thumbnail images for each episode, so that i choose from". Five different
moments of the story, not one moment five times: a turning point, a number, a place, an object, the viewer's own small move.

- **Art style (mandatory):** soft watercolor painting blended with anime illustration, warm and cozy light, strong contrast.
- **Composition (mandatory):** a first-person point of view, or a close torso / over-the-shoulder shot. One thing to look at, big enough to
  read on a phone. **The left third stays calm** (a wall, sky, sand): the words go there.
- **No faces and no heads, ever:** cropped out of the frame, also in the background and in pictures on walls. Saudi characters are shown by a
  sleeve: a white thobe sleeve or a modest black abaya sleeve.
- **No letters, numbers or logos in the art.** An image generator spells Arabic wrong, so the words are added here.
- **The words:** 2 to 4, in Arabic, true to the video, and sharing no word with the title they are paired with.

**How it is made**
1. The art: Canva's `generate-image`, 16:9. It takes one job at a time: while one is still being painted it refuses the next ("must
   have required property 'jobId'"), so ask for the job until it is ready (1 to 5 minutes), then send the next. Nothing about the channel or the owner goes in the prompt.
2. Place the pictures as page backgrounds in one Canva file, export PNG at 1920×1080, and keep them as
   `03-episodes/EP00N/thumbnails/art-1.jpg` … `art-5.jpg`.
3. **Look at each one at full size:** a hidden face, a sixth finger, letters on a sign, a brand's shape. Blur a small stray mark; make the
   picture again for anything bigger.
4. `thumbnails/thumbnails.json`: the words of each (`*word*` = the yellow marker), their place and size. Then, in `04-studio`,
   `node scripts/thumbwords.cjs EP00N` writes `out/thumbnails/1.jpg` … `5.jpg` and says when words sit too close to the edge.
5. Look at the five side by side at phone size, then send them all with the video. The owner chooses; YouTube's Test & Compare takes three.

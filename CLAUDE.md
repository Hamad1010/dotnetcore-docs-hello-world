# CLAUDE.md: «غرفة الفرص» (Opportunity Room) YouTube production system

This repository hosts the production system for an Arabic (Saudi dialect) **business** YouTube channel. Its promise:
anyone, with a talent they know or one they haven't discovered yet, gets the mindset and the skills to start a
business and scale it, through **real stories, numbers and statistics**. Emotional intelligence and social skills
are taught as business tools: every idea ends in a business result (trust, deals, money, customers, followers).
Everything lives in [`channel/`](channel/). (The .NET sample files at the repo root are leftovers from the original
fork. Ignore them.)

Read [`channel/00-START-HERE.md`](channel/00-START-HERE.md) first. It is the map.

## Folder map (numbered = the order work flows)

| Folder | What it holds |
|---|---|
| `channel/01-plan/` | Strategy: blueprint, mistakes to avoid, viral playbook, growth, marketing, policy/legal, coaching roadmap, setup, voice, **video framework** |
| `channel/02-lessons/` | The tracker (`lessons.csv`, one row per video) and its readable catalog; `_archive-ei/` = the earlier emotional-intelligence catalog |
| `channel/03-episodes/EPxxx/` | One folder per video: `script-draft.md` (what the owner approves), then `episode.json` (the single source of truth after approval), `script.md`, `sources.md`, the publish kit (`publish.md`, `thumbnails/`), `audio/` and `out/` (both git-ignored) |
| `channel/04-studio/` | Remotion project that turns `episode.json` into the video, thumbnail, subtitles and chapters |
| `channel/05-templates/` | Templates and checklists |
| `channel/06-tools/` | Scripts: catalog builder, draft length check, transcript tools, the guide and store builders |
| `channel/07-products/` | The paid PDF guides (one per season-2 episode): sources and PDFs git-ignored (the repo is public); product pages and launch emails in `store/` |

## Non-negotiable rules

1. **Every story and number is real and verified.** Each needs ≥1 reputable source in `sources.md` (news outlet, official site, paper, Wikipedia + its primary citation). Numbers must match the source. If a fact is disputed, use the safer wording ("أقل من خمس سنين") or drop it. A study is also checked for what came after it (repeats, corrections, retractions; framework v7.3 §5), and a detail a
film made famous is checked in the news of the time. Never invent people, quotes or numbers. A "near-real" example must be labeled on screen as an illustration (مثال توضيحي).
2. **Private sources stay private.** The trainers' transcripts and everything derived from them (lesson extracts, course lists, lesson maps) live only in git-ignored `channel/02-lessons/sources/` and on the owner's computer. Never commit, upload, quote or publish them. Never name the trainers or their attendees in anything public. The lesson ideas are a syllabus: our titles, order, stories, examples, exercises and wording are original. Never copy sentences, examples or numbered lists from them. No course names, ids or refs in committed files.
3. **Language and delivery:** simple Saudi white dialect a 12-year-old understands, written for the owner to say *to people in front of them* with conviction (إبهار): short punchy sentences, real questions, pauses (…), concrete numbers. No academic words without an instant simple explanation. Numbers in narration use `{display|spoken}` (e.g. `{2009|ألفين وتسعة}`) so captions show digits and the voice reads words. How to tell it (step by step, with questions to the viewer, touchable numbers): the video framework, rule 5.
   Talk like you're talking to a friend: every draft goes through the `humanizer` skill (`.claude/skills/humanizer`)
   before the owner sees it, wording only, every fact kept; and a loop is paid off by telling it, never with «اللي
   وعدتك فيها / زي ما وعدتكم» (the owner's rule, Nov 2026; framework v5.4). From EP006 the telling follows the
   creators the owner loves (framework v7 §3.19: a friend's name for the viewer, the viewer's own feeling first, the
   honest detour, acted lines, plain verdicts, a live demonstration, a short thank-you), never copying their content;
   and what the owner says beyond the script is kept, captioned and drawn (§3.21, `06-tools/adopt_extras.py`).
   **The script comes in the owner's own way of explaining** (the owner's request, 29 Dec 2026; measured on the EP006 trial and
   recording, framework v7.3 §3.22): past tense with «كان / صار», breaths of 5–6 words, their words, a named feeling in every story, and
   under each part true facts to expand on («وسّعها») and what is easy to say wrong («انتبه», with the syllables of a hard foreign name, said once). Every new recording is compared
   with its script (`06-tools/how_said.py`) and what is new goes into the scripts not recorded yet.
4. **One idea, one story per video, always tied to business** (framework v8 §A, the owner's rule from 1 Jan 2027: "applied from now to
   all channel, change everything"). One person goes from a problem to a result; a second story, a side fact or a number that does not
   push that story is cut. The viewer has «التعفن الدماغي» and finds it hard to focus. It ends in one thing to do today, free.
   When choosing the story, the owner's favourite angles still lead: a small move with a big result, leverage (10x, 25x), scaling and alignment,
   comparisons that reveal an opportunity, connections that pay off years later, 1% a day that compounds.
5. **Format: the video framework, §A (v8).** [`channel/01-plan/11-video-framework.md`](channel/01-plan/11-video-framework.md) is the only place the
   structure is defined (versioned, with a changelog): read §A before writing a script, and change the structure only there. In short:
   2:30–3:15, one question held from the hook to the end, every solved problem opens a bigger one, a study only inside the story (a
   question to the viewer, then two sentences), nothing said twice in the episode or taken from another one, **nothing about earlier or
   later episodes, no question at the end**, no teaser, map, puzzle, «وقفة» or guide line. EP001–EP005 and the long EP006 are the old
   format. Lesson ids stay; episode numbers follow publication order (framework §0). An episode made again is `EP00N-short/` beside the old one.
6. **No cringe, no fluff, no hype.** The tone is blunt and warm, short verdicts to one person (the owner named Gary Vee and Scotty Kilmer for
   the directness; never their phrases). Forced surprise («غريب، صح؟») and lines said for effect go. Never ask viewers to subscribe or like (the owner will say when). No guaranteed-income or get-rich promises, no investment, trading or stock tips: numbers are examples, never promises (YouTube policy and Saudi financial-promotion rules). No politics or sectarian topics. Stress/mental-health points get a gentle "if it's heavy, talk to a specialist" line.
7. **Design:** our palette and font in `04-studio/src/theme.ts`. Depth comes from our own silhouettes ("shadows") of places, people and things (`src/components/Silhouettes.tsx`): no stock photos without a license, no other brands' logos (company names as text are fine). The channel's own avatar (`03-episodes/_assets/brand/avatar.png`)
   sits at the top right of every video. From EP005 the look is `aquarelle`: watercolor with minimal anime (torn paper,
   paint blooms, no ink lines; approved by the owner, 10 Nov 2026). Season 2's map is a corridor of doors (framework v6).
   **Every new episode's look is `sketchbook`** (from EP006; v8: one road, right to left, the same people and objects all the way,
   example `03-episodes/EP001-short/storyboard.py`) (the owner's blend of four styles of the `lemo-opuscar` plugin, 17 Nov 2026:
   Watercolor Brush, Tablet Sketch Explainer, Stick-figure Explainer, Sketchnote): one notebook page per part that draws
   itself on the owner's words (`src/components/SketchPage.tsx`), from the episode's `storyboard.py`, written with
   `06-tools/sketch/` (`artist.py` draws and paints, `drawings.py` and `library.py` hold the drawings, `parts.py` lays out a page in
   cells); `03-episodes/EP006/storyboard.py` is the full example (the look went ahead on 30 Dec 2026: "proceed the full
   rendering"). **No
   presenter on screen:** the owner turned the idea down on 18 Nov 2026 (framework v7 §3.20 is parked; don't propose it
   again unless they ask). The plugin's code is MIT but its written guides are CC BY-NC:
   read and follow them, never commit them or a copy (the repo is public). A foreign name or place shows on screen in Arabic and
   English; the script stays Arabic. Photos only when public domain or CC0 (Wikimedia Commons, Openverse), as a `photo`
   moment with the source in `sources.md`, and **never a photo of a woman**: she gets the watercolor avatar. **Every sentence is seen:** names, dates, numbers, quotes and comparisons get an explainer moment on the word that says them, each with a short non-melodic sound (the «foley» set from EP004: cards, paper, books, wood and coins from Kenney's CC0
   packs, `06-tools/sfx_foley.py`; EP001–EP003 keep the synthesized set); nothing sits still for more than ~4 seconds
   (framework §3.14).
8. **Voice: the owner's own ElevenLabs clone, on Eleven v4** (their choice, 31 Dec 2026), made with `python3 channel/06-tools/clone_voice.py EP00N`
   (one request for the whole script, a `delivery` per scene, three takes, the one closest to the script kept). Only their own clone, never
   another voice; the clone's id and the takes stay out of git. Claude can measure a voice, not hear it: the owner listens before the upload.
   **When the owner records instead** (how EP001–EP006 were made): Claude writes the script → the owner records it in the Recording Booth → Claude cleans it (retakes, stutters, long pauses, noise, EQ, loudness) and syncs it word by word (`python3 channel/06-tools/clean_recording.py EP00N <recording>`; it splits the parts at the Booth's pauses, or by the script when the owner reads straight through). From EP004 the voice sounds like a podcast: the cleaner runs the `audio-cleanup` skill's podcast preset (`.claude/skills/audio-cleanup`) on it (the owner's request, Nov 2026; `--voice=studio` is EP001–EP003's sound; `--voice=clear`, less boom and the missing top
   put back, was compared on 10 Nov 2026 and the owner kept the podcast voice). **From EP006 the default is the premium voice**
   (`06-tools/premium_voice.py`; `06-tools/setup_voice_tools.sh` on a new machine): the owner asked for "real clear, like in a
   premium podcast" on 29 Dec 2026 (framework §3.17). **Background:** soft hums with no instruments, never sad, under the voice so it isn't alone, and a bit noticeable (the owner's "Detective Backgrounds" hums, or ones made with `06-tools/ambient_bed.py` / `humming_bed.py`, screened with `06-tools/listen_check.py`). `channel.json` → `"background"` (a file in `03-episodes/_assets/music/`, at -18 LUFS) and `"backgroundLevel"` (dB under the voice: 15 from EP004, 5 dB louder than EP002–EP003's 20, at the owner's request).
9. **Test before you build long:** when the format or style changes, render the first 30 seconds for the owner's approval before making the full episode.
10. **Keep the tracker true:** update `channel/02-lessons/lessons.csv` (`status`, `episode`, dates, results) whenever an episode changes state.
11. **Cost discipline:** no paid API calls unless the owner configured a key. Preview with `npm run preview` before a full render.
12. **The YouTube agent, from the script to the publish (the owner's rule, Nov 2026):** the `youtube-agent` plugin (`.claude/settings.json`; skills `/yt-*`) runs at every stage of every episode: `/yt-script` scores the hooks before a script is written, `/yt-package` the titles, `/yt-edit` the recording's transcript, `/yt-chapters` and `/yt-seo` the publish kit, `/yt-comment`, `/yt-retention` and `/yt-audit` after the upload (how, step by step: the `/new-episode` skill, §2b). Its voice file is `channel/01-plan/14-youtube-voice.md` (copy it to `~/.claude/youtube/voice.md`). Where it differs from these rules, these rules win.
13. **No Shorts** until the owner decides (Nov 2026): don't design, render or plan them. **Every episode comes with 30 story-driven
    titles and 5 finished thumbnail images to choose from** (the owner's rule, 2 Jan 2027: "from now on, generate 5 thumbnail
    images for each episode, so that i choose from"; before it, 3 prompts), as `channel/05-templates/titles-and-thumbnails.md`
    says (no face or head, ever). The art is made in Canva and kept in the episode's `thumbnails/`; the Arabic words are added
    here (`04-studio/scripts/thumbwords.cjs`), never by the image generator. Never a render frame as a thumbnail.

## Producing an episode (the `/new-episode` skill automates this)

```bash
# 0) /yt-script (five hooks, scored), then episode.json in channel/03-episodes/EP00N/ (framework §A: 4–6 `sketch` scenes, each with its
#    `delivery`, numbers as {display|spoken}) + sources.md, then the humanizer pass
cd channel
python3 06-tools/check_script.py EP00N     # nothing said twice or in another episode, no other episode named, no closing question
# 1) the voice: three takes of the owner's clone, the closest one kept, cleaned and synced word by word
python3 06-tools/clone_voice.py EP00N      # then copy audio/timings.json to sync/; the last scene gets minSeconds = its length + 3.3
# 2) the pages, on the spoken words: 03-episodes/EP00N/storyboard.py (06-tools/sketch/, example: EP001-short)
python3 06-tools/check_cues.py EP00N       # every moment's word is in the narration (again after any script change)
cd 04-studio && npm install                # npm install: first time only
npm run layout -- EP00N                    # text on top of text, cut or off the screen (before every render)
npm run preview -- EP00N                   # still frames in out/preview/ → look at every beat
npm run render -- EP00N                    # mp4 + subtitles.ar.srt + chapters.txt (about 5 minutes for 3 minutes of video)
node scripts/render.mjs EP00N --pages=hook,turn    # only these pages' pictures; the full render uses the others again. Changing src/,
#    channel.json or _assets/sketch renews them all
npm run render -- EP00N --captions         # only the captions and chapters (works from sync/ after a reset)
# 3) check the file (length, -14 LUFS, no frozen stretch, every word heard), then send the owner the video and the script
# the publish kit: 30 titles + 5 thumbnail images (05-templates/titles-and-thumbnails.md)
node scripts/thumbwords.cjs EP00N            # the words on the five pictures → out/thumbnails/1.jpg … 5.jpg
```

**When the owner records their own voice** (EP001–EP006): `build_booth.py EP00N` fills the Booth, `clean_recording.py EP00N <recording>` cuts,
cleans and syncs it, `how_said.py` and `adopt_extras.py EP00N --write` keep what they said beyond the script, `clean_recording.py EP00N
--marks` times those words. A fact that must leave the recording: `audio/cuts.json` ({"find","cut"}, {"drop":[a,b]}, {"mute":[a,b]}), then
listen to every join. `draft_length.py` measures the old long drafts.

In a cloud session set `REMOTION_BROWSER=$(find /opt/pw-browsers \( -name headless_shell -o -name chrome-headless-shell \) -type f | head -1)`
before rendering. A cloud session's machine can be reset: the owner's audio and `out/` (git-ignored) go with it, the
edit stays in each episode's committed `sync/` (timings and cuts, no sound). The same recording sent again, cleaned with
`--same-edit`, gives that edit back to the word, so the video can be rendered again (EP005, 28 Dec 2026).

## Remotion rules used here

- All animation is driven by `useCurrentFrame()` + `interpolate`/`spring`. Never CSS animations or `setTimeout`.
- Scene timing comes only from `src/lib/plan.js` (`buildPlan`). When audio exists, `audio/timings.json` drives it.
- Visuals that must land on a word use a `cue` (a word from the spoken narration) via `cueAt()` in `src/scenes/common.tsx`; `phrase@2` = its second occurrence.
- Explainer visuals are a scene's `moments` in `episode.json` (`src/components/Moments.tsx` and `MomentKinds.tsx`, kinds in `src/types.ts`); parts after the bridge are `stage` scenes filled by them. Sound effects play through `<Sfx>` (`src/components/Sfx.tsx`); `channel.json` `"sfx"` picks the set: `"foley"` =
  `_assets/sfx-foley/` (CC0, `06-tools/sfx_foley.py`), `"synth"` = `_assets/sfx/` (`npm run music -- sfx`), and an
  episode.json `"sfx"` keeps its own.
- Remotion's own guidance is the `remotion-best-practices` skill (`.claude/skills/remotion-best-practices`): load it
  before studio work (Arabic text, audio, sound effects, images, transitions).
- Static files are served from `channel/03-episodes` (public dir). Reference them with `staticFile('EP001/...')`.
- Layout is RTL (`direction: rtl`); wrap numbers that must read LTR in `direction: 'ltr', unicodeBidi: 'isolate'`.
- Type-check with `npm run check` after code changes.

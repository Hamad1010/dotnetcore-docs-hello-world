# Start here

**The channel:** «غرفة الفرص» (Opportunity Room): business lessons in simple **Saudi dialect** for anyone who wants
to find their talent, start a business and scale it. **From 1 Jan 2027 every video is one true story, one idea, about 3 minutes**, and ends
in one thing to do today (framework v8, [`01-plan/11-video-framework.md`](01-plan/11-video-framework.md) §A).

**The system:** you pick a lesson from the tracker, Claude writes and fact-checks the script, your cloned voice says it, the studio draws and
renders it, and you listen and approve before the upload. Pages of `01-plan/` written before 2027 still speak of 8-minute videos, maps,
recordings and teasers: where they differ, framework v8 wins.

---

## Your next actions

1. **Listen to the new EP001–EP005** once each (`EP00N-short.mp4`: 3:12, 2:53, 2:43, 2:52, 2:33) and send the time of any line that sounds wrong.
   Claude can measure a voice, not hear it.
2. **Pick one of the five thumbnails** for each episode, EP001–EP006 (`EP00N-short/out/thumbnails/1.jpg` … `5.jpg`, sent in the chat).
3. **Upload them in order, EP001 to EP006**, each with its own `03-episodes/EP00N-short/publish.md`. Don't upload the long EP003–EP006.
   The old EP001 and EP002 are still live: decide what happens to them (unlisting keeps the link and the numbers).
4. **EP002's link**, and the first-week numbers of EP001 and EP002 (views, CTR, average view duration, the retention export).
5. **The season 2 guides** were written for the long episodes: before they go on sale, send `season2-guides.zip` for a fact check.

Then follow the week-by-week coaching plan: [`01-plan/08-coaching-roadmap.md`](01-plan/08-coaching-roadmap.md).

---

## Map

| # | Folder / file | Use it when |
|---|---|---|
| 01 | [`01-plan/01-channel-blueprint.md`](01-plan/01-channel-blueprint.md) | You want the *why*: audience, positioning, name, format, quality bar |
| 01 | [`01-plan/02-mistakes-to-avoid.md`](01-plan/02-mistakes-to-avoid.md) | Lessons from established YouTubers: 30 mistakes, why we avoid each, and how the system prevents it |
| 01 | [`01-plan/03-viral-playbook.md`](01-plan/03-viral-playbook.md) | Titles, thumbnails, hooks, Shorts, 2026 platform features, Saudi seasons |
| 01 | [`01-plan/04-growth-and-scaling.md`](01-plan/04-growth-and-scaling.md) | Phases, targets, the 2027 monetization rule change, how we scale |
| 01 | [`01-plan/05-marketing-plan.md`](01-plan/05-marketing-plan.md) | Where we promote, weekly routine, budget, collaborations |
| 01 | [`01-plan/06-monetization-policy-legal.md`](01-plan/06-monetization-policy-legal.md) | YouTube rules, AI disclosure, copyright, Mawthooq license, US tax |
| 01 | [`01-plan/07-things-you-forgot.md`](01-plan/07-things-you-forgot.md) | Extra ideas that make the channel stronger |
| 01 | [`01-plan/08-coaching-roadmap.md`](01-plan/08-coaching-roadmap.md) | Step-by-step plan for the first 90 days |
| 01 | [`01-plan/09-setup-guide.md`](01-plan/09-setup-guide.md) | Installing on your Mac/PC, the private repo, the background-sound switch |
| 01 | [`01-plan/10-voice-guide.md`](01-plan/10-voice-guide.md) | Your voice vs your clone vs Polly, the AI label, how to record, the trial Short |
| 01 | [`01-plan/11-video-framework.md`](01-plan/11-video-framework.md) | How every long video is built (versioned): the parts, storytelling, touchable numbers, loops, quotes, risks |
| 01 | [`01-plan/12-launch-and-monetization.md`](01-plan/12-launch-and-monetization.md) | After the render: the launch-day and first-week checklist, and the legal path to monetization in Saudi Arabia |
| 01 | [`01-plan/13-audience-words-and-trends.md`](01-plan/13-audience-words-and-trends.md) | The words viewers use now, the evidence and its limits, what's trending, and how to check it in Studio |
| 01 | [`01-plan/14-brand-kit.md`](01-plan/14-brand-kit.md) | The avatars and banners (specs, picks, the Google-like look done safely, how to upload) |
| 01 | [`01-plan/15-seasons.md`](01-plan/15-seasons.md) | The seasons: season 1 closed at five files, season 2's conversations and its corridor of doors |
| 01 | [`01-plan/16-digital-products.md`](01-plan/16-digital-products.md) | The paid guide for each season-2 episode: what's in it, the price, the legal side, launches |
| 01 | [`01-plan/17-gumroad-store.md`](01-plan/17-gumroad-store.md) | The Gumroad store, step by step from the account to the first sale and the payout |
| 02 | [`02-lessons/LESSONS.md`](02-lessons/LESSONS.md) | The business lesson catalog in publishing order (the earlier catalog is in `02-lessons/_archive-ei/`) |
| 02 | [`02-lessons/lessons.csv`](02-lessons/lessons.csv) | The tracker (open in Excel/Google Sheets) |
| 03 | [`03-episodes/EP001/`](03-episodes/EP001/) … `EP010/` | One folder per file: `script-draft.md` (for your approval) and `sources.md`, then the build and publish kit |
| 04 | [`04-studio/`](04-studio/) | The video engine (Remotion). You rarely need to open it |
| 05 | [`05-templates/`](05-templates/) | Checklists + episode template |
| 07 | [`07-products/`](07-products/) | The paid guides: their tools, product pages and emails (the guides themselves stay out of git) |

## The weekly rhythm

| Day | Who | What | Time |
|---|---|---|---|
| Sat | Claude | Draft next 2 episodes (script + sources + publish kit) | — |
| Sat | You | Read the 2 scripts (approve / change) | 10 min |
| Sun | Claude | Your cloned voice, the pages, the render, the checks | — |
| Sun | You | Listen to the 2 videos; send the time of any line that sounds wrong | 10 min |
| Mon & Thu | You | Publish one video (Studio: upload, subtitles, chapters, thumbnail A/B test) | 10 min each |
| Daily | You | Answer comments (no Shorts until you decide) | 10 min/day |
| Fri | You + Claude | Weekly review (`05-templates/weekly-review.md`): numbers, what to keep or change | 20 min |

## How to work with Claude on this

- **New video:** "Run `/new-episode`" (or "make the next episode"). Claude picks the next `todo` lesson from the tracker.
- **Change the format:** "Add … to the framework" → Claude updates `01-plan/11-video-framework.md` (new version, changelog).
- **Change something:** "In EP002 make story 3 shorter", "Switch the background to humming", "Thumbnail line should say …".
- **Weekly review:** paste your YouTube Studio numbers and say "run `/weekly-review`".
- The rules Claude follows are in [`../CLAUDE.md`](../CLAUDE.md).

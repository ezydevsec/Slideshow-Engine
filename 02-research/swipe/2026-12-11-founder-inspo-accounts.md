# Founder inspo accounts (11 Dec 2026)

Founder: "For inspo check these accounts out, and recreate posts that went viral" (screenshot of @ezyxbt's Following list).
One Apify run (clockworks/tiktok-scraper, latest 30 posts each, run `xh3gEN7WYgRE0iG0c`). Score = views ÷ the account's median over the last 60 days. Skipped: menswardrobeinspo, Leolie, GaryVee (not our niche).
swolotips and trobek_9 added to the daily scan's reference list (step 2b); the others were already in it.

| account | followers | 60-day median | type | what's breaking out |
|---|---|---|---|---|
| @neuronvisuals | 161K | 8.9K | 3D white mannequin/stick films, 12–13 s, no voice | **16.3M** "Procrastination doesn't save you time…" (procrastinator vs planner at desks, calendar counts down 30 → DUE, loops), **13M** "don't react, detach", 1.4M "finish early and you get their work" (fast vs slow worker, box counter), 1.2M comfort zone, 928K "same kid, same broken vase" (strict vs chill parents, 2D) |
| @appforthegym | 84K | 392K | study race, 13–16 s | 5.7M light vs heavy, 5.0M half vs full calf reps, **2.8M "30 guys did the same curls for 8 weeks, only difference was what they focused on"**, 2.0M seated vs lying leg curl, 1.6M fast vs slow curls |
| @dialedlift | 17K | 155K | narrated study duel, ~30 s | 1.6M one drop set vs 3 sets (we did it 3 Dec + 11 Dec), 875K pushdown vs overhead (done 7 Dec), 528K flat vs incline, 324K leg-extension drop sets |
| @trobek_9 | 64K | 37K | filmed lifter, workouts | 866K cable spider curls arm day, 599K "pretty well developed triceps", 424K back + triceps. Filmed, so topics and hooks only (no filming rule) |
| @swolotips | 155K | 61K | 3D dark-green muscle creature on mint, word-by-word captions, voiced, anatomy cut-aways, 33–39 s | 247K "lean on a wall. lift your toes. 20 reps. tell me your shins don't burn 💀", 214K "go halfway down a push-up. hold. how long? 💀", 177K diamond push-ups. Challenge hook + what happens over N weeks. Some lean on health claims ("heart health", "96%"): we don't copy those |
| @arrowfitnessapp | 199K | 3.3K | white tier-list slideshows | **series: "ranking every X exercise. sorry, Y fans."** 6 posts in one week at 4.3–5.6× (abs 18.4K / 215 saves, lats 18.2K, upper back 18.0K, triceps 16.3K, biceps 14.6K, shoulders 14.1K) |
| @bluebro.fit | 337K | 3.6K | blue mascot slideshows | 10.8K "most guys think they're strong. here's how you actually compare" (strength standards by bodyweight), 8.9K / 341 saves "most people do 10 exercises per muscle. you only need these 3" |

## What we take from each (by account angle, `03-ideas/account-angles-2026-12-11.md`)

1. **Arrow's "sorry, X fans."** is the new part. The ranking itself we already run; the cover now picks a fight with one popular exercise. → **Ryo** (rankings). Built: `2026-12-12-ryo-manga-abs-ranked` (Sat 15:40). Next in the series: lats (sorry, chin-up fans), shoulders (sorry, overhead press fans), chest (sorry, bench fans), quads (sorry, back squat fans). Our reasons, our words, no study claims unless verified.
2. **appforthegym's "same X, only difference was Y"** → **@lift.studies**. Built: `2026-12-12-liftstudies-chart-mind-muscle` (Sat 19:30; Schoenfeld 2018, PMID 29533715, verified: 30 untrained men, 8 weeks, elbow flexors +12.4% internal focus vs +6.9% external, quads similar).
3. **neuronvisuals' A vs B life film** (two identical figures, one difference, a counter that runs out, the twist, the loop): it's the same skeleton as the stickfit "Same squat" video (@quiet.reps4, rendering today). Gym versions queued for @quiet.reps4: "the one who skipped Monday vs the one who didn't" (calendar 30 → 0), "rested 3 min vs rested 60 s" (rep counter). Dale gets the joke version. Props (desks, calendars) need new Blender props in stickfit; until then the week counter stands in for the calendar.
4. **swolotips challenge hook** ("do X. tell me your Y don't burn 💀", "go halfway down. hold. how long?") → **@first12weeks** (beginners: a test they can do today). Needs narration + a 3D character: Watch list until a second account confirms it; first try as stills: "hold the bottom of a push-up. how long? week 1 vs week 12". No health claims.
5. **bluebro "you only need these 3"** = @earndapp's "pick one" (posted today). **"how you actually compare"** strength standards: skip (numbers vary by source; risk of physique/standard claims).
6. **trobek_9:** arm-day topics (spider curls, triceps) for Ryo rankings; nothing to recreate without filming.

## @speedy_devv (Instagram) + the Keyframes "Full Visual" pack (founder link 11 Dec)

Founder: "Instead of me paying for this, can u pull these guys reels, and recreate animated videos for our topics?"

**What the pack is:** "Full Visual" (getkeyframes.com) is a folder you open in Claude Code or Codex: video formats, instructions and a local workspace. You give it a topic and the agent researches, scripts, voices (your own ElevenLabs / OpenAI key) and animates an explainer reel, with captions that follow each spoken word. $99 on sale ($199 list). It is the same kind of pipeline we already run here, so we built our own: `explainer_compose.py`.

**@speedy_devv reels** (apify/instagram-scraper, 40 posts, median 248K plays):
- 13.7M "How does the touchscreen really work?"
- 10.2M "How does your phone's keyboard really work under the hood?"
- 6.5M "Why does Elon Musk want to build the biggest building in human history?"
- 5.0M processors explained
- 2.6M "What if you left a server open to the whole internet?"
- 2.1M "Does keeping your laptop plugged in wear your battery?"
- 1.7M anti-noise

Format:
- **Hook:** a curiosity question ("How does X really work under the hood?").
- **Length:** 60–150 s, narrated.
- **Captions:** 1–4 words at the top, the spoken word boxed.
- **Visuals:** dark cinematic 3D stills with slow camera moves, a new visual every 1–3 s, and code-drawn labels, leader lines and counters on the exact word.
- **Look:** gold/glow accents; some reels add a cartoon host at the bottom.
- **Ending:** a callback and "Follow for more".

**Our version:** "What actually happens inside your muscle when you lift?" (@lift.studies, 65 s).
- **Visuals:** 7 Higgsfield stills (gpt_image_2_6).
- **Voice:** ElevenLabs Brooks narration.
- **Captions:** word timings from whisper.
- **On screen:** MacDougall 1995 (verified, PMID 8563679: +50% at 4 h, +109% at 24 h, ~+14% at 36 h, 6 young men, biceps), then example weights climbing, then the real app screen and App Store card.

Next topics in this format (all verified before use): why 3 minutes of rest (what refills in the muscle), what "1 rep in reserve" means inside the fibre, why calves are stubborn, what a deload does, how double progression decides +2.5 kg.

# The 6 accounts @earnd_app follows: formats to copy (founder, 20 Dec 2026)

Founder (screenshot of @earnd_app's following list): "copy their formats leanbulk, dream and aestheticguy for Ryo and the other 3 accounts for dramas".

- **Ryo (@ryolifts0):** @leanbulkgod + @dreamina.fit2 + @aestheticguyofficial
- **@earnd_app drama (Sam vs Brody):** @linkinactionig + @swoleboysclub + @ab.maxx.app

Already written up: leanbulkgod (`2026-12-19-founder-link-leanbulkgod.md`), aestheticguy (`2026-12-13-founder-link-aestheticguyofficial.md`), linkinaction (`2026-12-18-founder-link-linkinaction.md`), ab.maxx (`2026-12-18-founder-link-abmaxx-core.md`). New here: swoleboysclub and dreamina.fit2 (Apify `apify/instagram-scraper`, 12 latest posts each, 20 Dec, run dhGtPCsYlnyemdMOV; frames from the top reel of each, 1 every 2 s).

## @swoleboysclub: "that one gym friend" comedy (top 1.16M)

| reel | views | length |
|---|---|---|
| "that one friend who eats everything… but with a diet coke, because balance" | **1.16M** | 48 s |
| the abs-once / six-pack friend | 168K | ~40 s |
| "someone cute looks at you, the weight feels light" | 146K | ~40 s |
| zero-sympathy gym partner | 143K | ~45 s |
| diet friend | 92K | ~40 s |
| chest-only guy · leg-day dictator | 73K · 72K | ~45 s |
| hype man | 59K | ~40 s |

**The format**
- **One archetype per reel**, named in the caption: "Every gym has that one guy…" / "Tag the friend who…". The comments are people tagging that friend, which feeds the reach.
- **Look:** stylised 2D/3D comic (bold ink lines, cel shading), warm orange lamp light against teal shadows. Two young lifters (a lean one and a big one) and an older moustached dad/coach as the straight man.
- **No narration and no dialogue cards.** Music plus a cut every 1–2 s. It's a list of situations where the archetype does the same dumb thing (the diet coke next to the pasta and cake, the pizza, then the party), each one a small gag, ending on a deadpan close-up of the straight man and a payoff shot (both lying flat on the gym floor).
- **CTA in the caption:** some posts say "Comment GYM to get the app link!" (57K views, 235 comments). Comment-to-DM again, same as leanbulkgod and dreamina. One caption says "Made with @higgsfield.ai".

## @dreamina.fit2: mock-then-reveal mini stories (top 1.74M)

| reel | views | length |
|---|---|---|
| "A stranger hit Camilo's Lamborghini…" | **1.74M** | 25 s |
| "They made fun of Andres for his pajamas, but he ended up leaving them speechless" | 279K | 22 s |
| Rolls-Royce story | 44K | ~22 s |
| the rest | 2–18K | |

**The format**
- **Photoreal AI family story**, 22–25 s, about 8 shots. It's a promo account for the Dreamina tool, with a model badge top right.
- **Skeleton:** an underdog (a toddler, a guy in pajamas) gets mocked or wronged → the bully escalates → a calm reveal flips it (the giant dad steps in; the pajama guy turns out to be the best) → a laughing family pose to close. The caption tells the whole story in one line: "They made fun of X for Y, but he ended up leaving them speechless".
- **No narration.** Music only, ~2–3 s shots, no on-screen text except the badge.
- **CTA:** "Comment [dreamina], I will send you the link."
- **Hit rate is low** (2 of 12 over 100K). The caption-as-story line and the "mocked → speechless" turn are the parts worth taking.

## What all 6 share
1. **A comment-to-DM CTA in the caption** (leanbulkgod "comment your goal", swoleboys "comment GYM", dreamina "comment dreamina"). We have "comment PLAN" ready (`04-sets/2026-12-21-earndapp-dm-plan-pdf/`). Until ManyChat is set up, the founder replies by hand.
2. **Text is minimal**, apart from aestheticguy's captions: the picture carries the story.
3. **One idea per reel**: one pain (leanbulk), one archetype (swoleboys), one reversal (dreamina / linkinaction), one numbered list (aestheticguy).

## How we use them

### Ryo (@ryolifts0): 3 reels a day, 3 formats, built with as little Higgsfield as possible
| slot | format (copied from) | how it's built | Higgsfield |
|---|---|---|---|
| 16:50 | **"If [pain]" one-move short** (leanbulkgod): "If your arms look flat from the side, stop doing only curls" → why (the long head) → one move (overhead extension) → the catch (2 × 4–8, control the lowering) → app beat. 20–25 s. | existing Ryo pose drawings (`earnie-v3/`), yellow muscle glow and small top labels drawn by code, slow zoom (`explainer_compose.py`) | voice only, ~1–2 credits |
| 20:50 | **"Every muscle, explained" numbered list** (aestheticguy): "your back is 4 muscles. here's how to hit each one" → 1 lats, 2 upper back, 3 rear delts, 4 lower back, each with its pose, glow and pill label → app. 30–40 s. | same tools, caps captions, numbered chips | voice only, ~1–2 credits |
| 00:50 | **"They laughed at Ryo…" mock-then-reveal story** (dreamina, with swoleboys' "tag the friend"): a one-line caption story, no voice, music only, ~22 s: Ryo does 2 sets and leaves → the gym laughs ("that's it?") → 12 weeks → he's the one adding weight while they guess → the laughing guy asks → "it's written down" → app beat. | existing poses (cover-arms-crossed, walking-sore, couch-controller, the exercise drawings) + code-drawn speech bubbles and week stamp, owned music bed | **0** |

- Ryo's poses are cut-outs on white. The story reel uses them as panels, not as animated scenes.
- If a format hits 1.5× Ryo's IG median, it takes 2 of the 3 daily slots (rule 1: milk it).

### @earnd_app drama (Sam vs Brody, one 30 s episode every 2 days)
Each episode now stacks the three skeletons:
1. **swoleboysclub:** the episode is about **one gym archetype**, named in the caption: "Tag the friend who [does X]". Brody plays the archetype each time: the January-starter, the program hopper, the ego lifter, the one who skips legs, the one who never writes it down, the "I'll go heavy today" guy.
2. **linkinaction / dreamina:** inside it, the mock-then-reveal: Brody mocks Sam in second 0 → Sam stays calm → time jump → the reveal on Sam's phone (the real app screen) → Brody comes back asking → the last line flips the first.
3. **ab.maxx:** the reveal carries **one concrete rule** the viewer can use (2 sets of 4–8, add weight when every set hits 8, 3 min rest), so the episode also teaches something and gets saved.
- **Caption pattern:** "[Brody's first line]" + "Tag the friend who [archetype] 👇" + ep. number. The reply stays the app line.
- The look stays the Pixar-like 3D the drama already uses. Swoleboys' warm-lamp and teal lighting goes into the prompts.
- Ep. 8 ("Christmas week") is rewritten to this pattern: the archetype is the "I'll start in January" friend.

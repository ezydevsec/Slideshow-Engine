# Founder links, 3 Dec 2026: @dialed.lift and @stickmaxx (Instagram), analysed and recreated

Apify apify/instagram-scraper, latest 24 posts each (pulled 3 Dec). Top videos downloaded, transcribed (faster-whisper) and tiled.

## @dialed.lift (median 131K plays, 23 posts in 3 weeks, ~1 a day)
| Plays | Post |
|---|---|
| 1.79M | "Flat bench builds your chest, but not all of it" (Ferreira-Júnior 2020, flat vs half-half vs incline, upper chest +4 / +4.5 / +9 mm) |
| 1.40M | "One drop set grew the triceps twice as much as three full sets" (Fink 2018, 16 guys, 6 weeks, MRI) |
| 655K | "Half reps on leg extensions beat full reps. Just not the half most people do" (Pedrosa 2022) |
| 326K | "Leaning back on leg extensions grew the rectus femoris nearly twice as much" (Larsen 2024) |
| 254K | "Every biceps curl, ranked by what the studies actually show" (53 s tier video) |
Also: "every triceps / back / shoulder exercise, ranked" 70–190K; and one post "Why Hevy is the tracker I recommend" (affiliate; not something we copy: we never pose as an independent user).

**Shot by shot (1.8M / 1.4M, 30 s):** frame 1 = the result as a claim ("one drop set grew the triceps twice as much…"). Near-black stage, 2–3 **translucent glass figures with a glowing X-ray skeleton** on the machines, side by side, the trained muscle glowing (orange vs blue/white), small boxed labels over each. **Narrated** by a calm male voice; **word-by-word captions** in condensed bold caps at the top with the key word in a coloured outline box (DROP SET, 3 FULL SETS, 8 WEEKS). A **WEEK n** counter ticks through the study; a **horizontal scan line** sweeps the figures when "they scanned…"; **bars rise** under each figure with the % / mm, the winner glows and gets "×2"; tiny cite line at the bottom; orange "SCIENCE" tag top right. Ends "Send this to the friend who…". Caption: hook line + study details + "keep in mind: small groups…" caveat.

## @stickmaxx (median 571K, 7 posts)
| Plays | Post |
|---|---|
| 3.08M | "Same exercise. Same effort. One kept adding weight." (deadlift, 16 s) |
| 2.79M | "Same bench. Only one progressively loaded." (14 s) |
| 2.09M | "Same gym. Only one added weight." (15 s) |
| 571K | "9 push-up variations" (3 stacked panels, chrome mannequins, the trained muscle glows, WEEK counter + size bar per panel, ends on a lineup "which one do you…", 30 s) |
| 134K | "lateral raise drop set makes him fly" (literal gag) |
**Shot by shot (3.1M, 16 s):** black void, two white 3D stick figures on glowing floor tiles with a small table between; top "WEEK n >>" + "same gym. same days."; left label "SAME WEIGHT · deadlift 60 kg · +0 kg", right "+5 KG A WEEK · deadlift 60 → 120 kg"; the right figure starts to glow as his plates grow, the left one sweats; at week 13 "SAME EFFORT. ONLY ONE ADDED WEIGHT." and the right one flexes, glowing. Hit on every rep over a low beat, swell at the reveal.

## Recreations built (3 Dec)
1. **@lift.studies video: "lift the weight or squeeze the muscle?"** in the dialed.lift layout (`duel_compose.py`): glass X-ray figures on preacher benches, the squeeze side's biceps glowing orange, narrated (ElevenLabs v4, Brooks), Oswald caps captions with boxed keywords, WEEK 1→8, scan sweep, bars +6.9% vs +12.4% with ×2, cite line, "send this to the guy who swings his curls", end card with the App Store card. Study: Schoenfeld 2018 (verified). Narration is a founder-link match (dialed.lift is narrated); the voice rule (Dale only) predates @lift.studies.
2. **@quiet.reps4 video: "same gym. only one added weight."** in the stickmaxx layout (`hf_compose.py`): white 3D stick figures on glowing tiles, WEEK counter, "SAME WEIGHT 60 kg" vs "+2.5 KG WHEN EARNED 60 → 85 kg (example)", reveal "same effort. only one added weight.", then our ending: the real EARNED screen ("he added it when he earned it") + end card. Hit on every rep, boom at the reveal.

## Couldn't match / changed
- Their exact study (Ferreira-Júnior 2020, Fink 2018) isn't verified in our bank yet: we used a verified one (Schoenfeld 2018). Queue Ferreira-Júnior 2020 and Fink 2018 for verification → next duels.
- stickmaxx's "+5 kg a week" is not our method: ours is +2.5 kg only when every set hits 8, labelled example.
- No copied wording, footage, characters or logos; their sounds aren't in our library (music beds are generated, ours).
- Next in line: the 3-panel "3 variations, 3 results" video (stickmaxx push-ups 571K / fitprotocolhq) for @heavy.and.soft or @first12weeks; "every curl, ranked by the studies" video for @lift.studies (dialed 254K).

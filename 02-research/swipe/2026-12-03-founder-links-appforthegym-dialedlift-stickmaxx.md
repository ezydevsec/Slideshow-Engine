# Founder links 3 Dec 2026: "recreate appforthegym, dialedlift, stickmaxx, then originals"

5 links = @appforthegym's top 5 study races (TikTok): light vs heavy 5.5M / 42.6K saves · half reps vs full (calf) 4.7M / 68.5K saves · lift vs squeeze 2.8M / 30.1K · seated vs lying leg curls 1.9M / 10.8K · fast vs slow curls 1.2M / 6.1K. Profiles pulled (TikTok, popular): @appforthegym (76K followers, top 30), @dialedlift (9.8K followers: drop set 888K, overhead vs pushdown 476K, flat vs incline 429K, deep vs half squat 184K, cable vs dumbbell laterals 131K, seated vs lying curls 96K, standing vs seated calves 109K), @stickmaxx (only 20 TikTok followers: its reach is on Instagram — 3.1M / 2.8M / 2.1M "only one added weight", 571K push-up variations, 134K literal gag).

## @appforthegym template (13–16 s, music only, loops)
1. 0–2.5 s: **"A vs B."** in the side colours (blue vs orange), "Which builds more muscle?" underneath.
2. Isolated **chrome single limbs** (just the arm / lower leg / leg), the trained muscle glowing blue (left) or orange (right), on a dark blue/orange split background, spotlight cones.
3. 2.5–9.5 s: **WEEK n OF 8** with a tick bar; labels over each limb ("Light · 25–35 reps"); bars grow every week (vertical growth bars, or paired Muscle / Strength / Endurance bars).
4. ~9.5 s: the verdict ("Half reps won." / "Squeezing won." / "Same muscle.") + the numbers on the bars + tiny cite.
5. ~12 s: **the twist** ("But only the bottom half." / "Same workout. Different focus." / "But slow reps doubled the strength.").
6. Last frame = the first frame → seamless loop. No app, no CTA, caption = the claim + "here's the catch".
→ Built: `race_compose.py`; 5 recreations (4–8 Dec, @lift.studies 15:30).

## @dialedlift template (19–34 s, narrated)
Result-first hook spoken in second 0; glass X-ray figures on the machines; word-by-word caps captions with boxed keywords; WEEK counter; scan sweep; rising bars with ×2; "the catch"; "send this to the friend who…"; caption ends with a question + "👇" ("Drop sets: love them or hate them?").
→ Built: `duel_compose.py`; squeeze (3 Dec), flat vs incline (4), drop set (5), calf (6); next: overhead vs pushdown, deep vs half squat. **Add the comment question to every caption** ("pushdowns or overhead, which one do you do? 👇").

## @stickmaxx template (14–16 s, IG)
Two white 3D stick figures on glowing tiles, "WEEK n >>", "same gym. same days.", left label static, right label numbers climbing, the progressing one starts to glow, reveal "same effort. only one added weight.", flex. Also: 3 stacked panels of one exercise's variations (push-ups → chest / shoulders / triceps) and literal gym-word gags.
→ Built: deadlift version (@quiet.reps4, 3 Dec); next: bench version (2.8M), push-up 3-variation panels (@first12weeks), originals ("same squat, only one went deep").

## Verified for these (study bank, 3 Dec)
Schoenfeld 2015 (light vs heavy, qualitative only) · Kassiano 2023 · Schoenfeld 2018 · Maeo 2021 (seated +14% vs prone +9%) · Kojić 2021 (same growth; strength +6.0 vs +3.3 kg — "almost doubled", not "doubled") · Chaves 2020 · Fink 2018 · Maeo 2023 (overhead +19.9% vs pushdown +13.9%) · Kubo 2019 (glutes +6.7% vs +2.2%).

## Corrections vs the originals
- dialedlift credits "Ferreira-Júnior 2020"; the first author is Chaves.
- appforthegym says slow reps "doubled" strength; Kojić 2021 = ~1.8× (we say "almost doubled").
- appforthegym's light vs heavy percentages couldn't be verified from the abstract → our version shows the result without numbers.

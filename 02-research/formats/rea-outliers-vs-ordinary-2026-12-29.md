# Outliers vs ordinary posts: @arrowfitnessapp + @bluebro.fit (method: Launchpoint "Reverse Engineering Content Formats", founder 29 Dec)

Sample: the last ~44 posts of each account (3 Dec–28 Dec), Apify ~$0.20. Medians: arrow 11,550, bluebro 8,241.
Group O = 10 outliers (≥4.7× the account median). Group N = 10 ordinary posts (0.95–1.25×). Covers viewed (first 2 slides).
Labels are SEEN (on the cover/caption) unless marked INFERRED.

| # | post | × median | scope (SEEN) |
|---|---|---|---|
| O0 | bluebro "how many exercises every muscle actually needs" (721.6K) | 87.6 | every muscle |
| O1 | arrow "the science of the perfect leg day" (419.5K) | 36.3 | whole session |
| O2 | bluebro video "a real push day / which one is missing" | 27.2 | whole session |
| O3 | bluebro "how many exercises every muscle actually needs" v2 | 15.0 | every muscle |
| O4 | arrow "perfect push day" | 12.9 | whole session |
| O5 | bluebro "are you stronger than most lifters?" (bench table) | 6.5 | every lifter |
| O6 | arrow "perfect back & biceps workout" | 5.7 | whole session |
| O7 | bluebro video "a real leg day" | 4.8 | whole session |
| O8 | arrow "7 exercise swaps that build more muscle" | 4.7 | whole body |
| O9 | arrow "protein tier list" | 4.7 | food (broad) |
| N0 | bluebro "the back day that builds an insanely huge back" | 1.0 | one muscle |
| N1 | bluebro "how to build disgustingly huge delts" | 1.0 | one muscle |
| N2 | arrow video "only doing lat pulldowns for your lats?" | 1.0 | one muscle |
| N3 | arrow "the perfect pull day" | 1.0 | whole session |
| N4 | arrow "5 exercises i wish i knew about sooner" | 1.0 | whole body |
| N5 | bluebro "elite leg numbers at 155 lb" | 1.0 | one area |
| N6 | arrow "best exercises for every pull muscle" | 1.0 | half body |
| N7 | arrow "the triceps exercise that grew 40% more" | 1.0 | one muscle |
| N8 | arrow "ranking every quad exercise. sorry, back squat fans" | 1.0 | one muscle |
| N9 | bluebro video "a real pull day" | 1.1 | whole session |

## Comparison (count of SEEN features, out of 10)
| feature | O | N | note |
|---|---|---|---|
| cover is about **one muscle** | **0** | **6** | the biggest gap (Fisher exact ≈ 0.01, but 6 features checked → a reason to test, not a finding) |
| correction ("you don't need 10…", "too many") | 6 | 2 | p ≈ 0.17 |
| question in the caption | 4 | 3 | no difference |
| ranking / tier list | 1 | 2 | no difference: arrow's "ranking every X. sorry, Y fans" sits at 1.0–3.6×, never an outlier |
| big figure / anatomy on the cover | 7 | 6 | no difference |
| same format at both ends | perfect leg day 36.3× (14 Dec) vs 0.8× (12 Dec); "too many" 87.6× (every muscle) vs 1.5× (arms only) | | huge luck/variance: volume of shots matters |

## Spec (FIXED / VARIABLE / UNKNOWN)
- FIXED (O0–O8): the cover promises the **whole thing**: every muscle, a complete session, or a standard for every lifter. Slide 2 starts paying it off. Clean white or dark card, one figure.
- VARIABLE: the topic, the number, video vs slideshow, the question in the caption.
- UNKNOWN: why the same leg-day post did 36× once and 0.8× two days earlier (timing, sound, cover art?); whether "correction" matters.

## What it means for us (INFERRED)
Ryo's single-muscle rankings (shoulders, triceps, quads, hamstrings) and @earndapp's arm and back workouts carry the ordinary group's feature. Our own best TikTok post (1,745, "perfect upper day") is a whole session. Test: one layer (scope), same format: "every muscle / whole session" vs "one muscle".

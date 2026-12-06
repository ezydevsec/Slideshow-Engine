# Weekly review: 29 Nov – 5 Dec 2026 (draft, waiting for founder approval)

Source: Apify `clockworks/tiktok-scraper`, Sun 6 Dec 08:51 UTC, run ENcIBce44MkMNILXf. All 8 accounts, latest 30 posts each, 151 rows (143 unique posts), one run under the $0.75 cap. Comments: `clockworks/tiktok-comments-scraper` run cZGhNuKT4Me2Pg9Rg on the only post with 3+ comments, under the $0.25 cap.

The scrape has views, likes, comments, shares and saves. Profile visits, installs and purchases aren't in it, so those stay blank (never 0). Nothing was posted on Sat 5 Dec after the Fri 23:00 slots, and the Sunday posts aren't up yet. "This week" means 29 Nov – 5 Dec: 78 posts on the 5 established accounts, plus 8 on the new ones.

## Headline
- **Six posts reached 2.3–2.5× their account's median, all of them posted 3–4 Dec.** Three were @ezyxbt first-person posts, one @earndapp contrast cover, and one Dale myth gag. That's the best two days we've had.
- **No breakout.** The best post was 1,538 views against a breakout bar of ~3,000 (5× median). No post reached 3×.
- **Everything else still lands in the ~600 first batch.**
- **The 3 new accounts got 0 views on all 8 posts.** TikTok isn't distributing them. Posting is paused until TikTok Studio has been checked.

## Followers
| Account | 29 Nov | 6 Dec | Change |
|---|---|---|---|
| @earndapp | 75 | 74 | −1 |
| @ezyxbt | 91 | 93 | +2 |
| @ryo.lifts0 (Ryo) | 11 | 12 | +1 |
| @quiet.reps4 | 2 | 3 | +1 |
| @whatif.overload | 2 | 4 | +2 |
| @heavy.and.soft | – | 0 | new |
| @lift.studies | – | 0 | new |
| @first12weeks | – | 0 | new |

## Account health (posts 29 Nov – 5 Dec)
| Account | Posts | Median views | Last week | Max | Saves (total) | Saves per post |
|---|---|---|---|---|---|---|
| @earndapp | 17 | 580 | 637 | 1,427 | 15 | 0.9 |
| @ezyxbt | 18 | 582 | 624 | 1,538 | 7 | 0.4 |
| @ryo.lifts0 | 17 | 609 | 627 | 717 | 25 | 1.5 |
| @quiet.reps4 | 14 | 608 | 609 | 714 | 5 | 0.4 |
| @whatif.overload | 12 | 593 | 582 | 1,432 | 1 | 0.1 |
| @heavy.and.soft | 3 | 0 | – | 0 | 0 | – |
| @lift.studies | 3 | 0 | – | 0 | 0 | – |
| @first12weeks | 2 | 0 | – | 0 | 0 | – |

- **Established accounts:** all five sit in the 300–1K band ("the content isn't good enough yet"). Medians are flat to slightly down, but the tops are higher than last week: 6 posts over 1,400, against 2 over 1,000 last week.
- **Ryo** has the steadiest saves: 25 in 17 posts.

## Winners (≥1.5× the account's 30-post median), with exact hooks
| Post | Account | Views | × median | Saves |
|---|---|---|---|---|
| "things i wish i knew in my first year of lifting. number 3 is why i built an app" | @ezyxbt | 1,538 | 2.5× | 1 |
| "your notes app is not a workout plan. here's what it can't do." (tweet card) | @ezyxbt | 1,441 | 2.3× | 0 |
| "i used to change my program every monday. now the only thing that changes is the weight." (tweet card) | @ezyxbt | 1,417 | 2.3× | 1 |
| "dale lost 3 kg of sweat. gains." | @whatif.overload | 1,432 | 2.3× | 0 |
| "3 months of guessing vs 3 months with a plan. same gym, same effort." | @earndapp | 1,427 | 2.3× | 1 |
| "maximize your back with these 4" (borderline, top saver) | @earndapp | 888 | 1.46× | 4 |

**What they share:** five of the six were posted 3 Dec 15:00 – 4 Dec 00:10, across 3 different accounts. That could be a good TikTok day as much as good hooks, so the remakes are the real test.

**Remakes:** the ×5 remakes are already queued from the 5 Dec daily pull (rule 1), starting today:
- @ezyxbt regret/contrast hooks: "i used to X. now Y." and "things i wish i knew"
- @earndapp "N months of guessing vs N months with a plan"
- Dale myth gags, in pixel art

Top savers: @earndapp "maximize your back" 4, "same weight since september?" 4. Ryo "how many sets per exercise? ranked" 4; "arms ranked", "shoulders ranked", "sleeper build" video and "you NEED these 4 shoulder exercises" 3 each. @ezyxbt "know your starting weights" 3.

## App questions per 1,000 views
- Only one post in the 30-per-account scrape had 3+ comments: @earndapp "every gym split ranked" (22 Nov, 674 views).
- I pulled its comments: one viewer, one reply from us, **0 app questions**.
- No other post this week got more than 2 comments, so `app_questions` is blank for those posts (not read, not zero).
- **Result: 0 app questions this week. There are no comments to quote.**

## Weekly cull (5+ posts under the median on views and saves, or a single test under half the median)
1. **@earndapp "maximize your X" remakes: stop the remakes for arms and shoulders.**
   - Results: arms 429 and 254, shoulders 451. Back did 888 with 4 saves; chest earlier did 1,033.
   - Rule 1 ends a remake run once a remake falls back to the median, and arms and shoulders did.
   - Proposal: keep "maximize" only for back and legs. Replace the freed slots with the "N months vs N months" contrast remake.
2. **Ryo "pain cover + every X, ranked": cull.**
   - 5 posts this week at 529–625 views (chest 609 and 580, back 530 and 529, shoulders 625), all under Ryo's median of 624.5.
   - Their median saves are 0, under Ryo's median of 1.
   - Replace with Ryo's "studies, ranked" covers ("every rep range, ranked by what the studies show" 669; "every rest time, ranked" 686; "how many sets per exercise" 654 with 4 saves) and a second video. "Sleeper build" did 717 with 3 saves, Ryo's best this week.
3. **@earndapp "you're probably doing too many sets" (268, 0.44×):** a single test under half the median. Drop it.
4. **@ezyxbt "be the guy who…" identity lines: scale back.**
   - 5 posts at 559–667 views (median 580, under 617), with 1 save in total.
   - It isn't below on saves because the account's median is 0, so it doesn't strictly hit the cull bar.
   - Rule 5 requires 2 a week. Proposal: keep exactly 2 a week, and turn them into "i used to X. now Y." lines, which won this week.
5. **@quiet.reps4:** every post this week sat at 0.9–1.2×, with 5 saves in 14 posts. Nothing falls under the cull bar, but nothing is moving either.
   - Proposal: one new format test a day from the queue (the gate-passed "labelled concept" story), instead of more "who is ???" quizzes. Those quizzes ran 4 times at 604–627.

## Slide-3 test (29 Nov – 6 Dec: app on slide 3, App Store card from 1 Dec)
- **The signals I can see show no change.**
  - Followers: +5 across the 5 accounts, against +3 last week.
  - App questions: 0, against 0 last week.
  - Median views: flat. @earndapp's saves per post went from 0.8 to 0.9.
- **Profile visits are the real signal, and the scrape doesn't have them.** Founder: please send TikTok Studio → Analytics → Overview → **Profile views** for 22–28 Nov and 29 Nov – 5 Dec on @earndapp and @ezyxbt.
- Without that, my call is **keep the app on slide 3 (no harm seen) and keep the App Store card.**

## New accounts' warm-up week
- **8 posts so far** (2–5 Dec):
  - @heavy.and.soft: 3 (glute swaps, glutes ranked, leg press feet)
  - @lift.studies: 3 (squeeze vs lift, calf half reps, light vs heavy)
  - @first12weeks: 2 (first week, know these 5)
- **0 views, 0 followers on every one.** That isn't a weak first batch. TikTok isn't distributing them at all.
- Likely causes, in order:
  1. Posts held "under review" or "not eligible for For You".
  2. All 3 accounts were created on one phone and one network on the same day as the other 5 (TikTok can link them).
  3. The posts went up with almost no warm-up scrolling.
- **Founder, in TikTok Studio, for each account:**
  1. Check the status on every post.
  2. Check Account status / account check.
  3. Log out and see whether the posts appear on the public profile.
- **Proposal:** no more posts on these 3 until Studio shows the cause. If they're simply not distributed, do 3 days of 20–30 min scrolling and engaging in the niche, then 1 post a day from Wed 9 Dec.

## Tweet-card retest
- **@ezyxbt has 5 tweet cards now, which meets the 5-post bar:**
  - so-i-built-this 548
  - no-plan 579
  - every-monday **1,417**
  - notes-app-not-a-plan **1,441**
  - never-delete 497
- That's median 579 (0.94×) and mean 896, with 2 of the 3 @ezyxbt winners and 1 save in total.
- **Verdict: keep.** It isn't under the median on saves, and it's where the account's winners came from. The ones that won had a regret or contrast line, not a product line ("i'll never delete", "so i built it").

## Does the first post of the day underperform?
| Slot (UK) | Posts | Median views | Mean |
|---|---|---|---|
| 1st (14:30–15:50) | 23 | 580 | 604 |
| 2nd (18:30–19:50) | 21 | 608 | 688 |
| 3rd (22:30–23:50) | 33 | 612 | 635 |

- **Yes, slightly:** about 5% lower median and 12% lower mean than the evening slots. That's the second week in a row.
- Proposal: put the strongest remake of the day in the 19:00 slot, not 15:00.

## Far below the floor: TikTok Studio checks
- **@quiet.reps4 "same gym. same days. same effort. only one added weight" (3D video, 3 Dec 19:39): 3 views.** It was probably held for review. Check its status in Studio.
- **@earndapp "maximize your arms with these 4" (2 Dec 15:55): 254 views,** and "too many sets" (2 Dec 23:25): 268. Both are under half the median on an account that never usually goes below 420, both on the same day. Worth a glance in Studio for "not eligible for For You".

## 7-day tests (rule: one week max)
- @whatif.overload pixel Dale (from 4 Dec): 546, 597 and 506 so far, against the 3D median of ~600. Verdict Fri 11 Dec.
- @earndapp flatmates mini-drama: posts today 19:00. Verdict Sat 12 Dec.

## Proposed entries (founder approval needed; nothing written yet)
**winners.md, week of 29 Nov – 5 Dec:**
- **"things i wish i knew in my first year of lifting. number 3 is why i built an app"**: @ezyxbt, 1,538 views (2.5×). Remake ×5.
- **"your notes app is not a workout plan. here's what it can't do."**: @ezyxbt tweet card, 1,441 (2.3×).
- **"i used to change my program every monday. now the only thing that changes is the weight."**: @ezyxbt tweet card, 1,417 (2.3×). Hook type: "i used to X. now Y."
- **"3 months of guessing vs 3 months with a plan. same gym, same effort."**: @earndapp, 1,427 (2.3×). Remake ×5.
- **"dale lost 3 kg of sweat. gains."**: @whatif.overload, 1,432 (2.3×). Remake the myth gag ×5 in pixel art.
- Top saver: **"maximize your back with these 4"**, @earndapp, 888 views, 4 saves.

**failure-log.md:**
- @earndapp "maximize your arms / shoulders" remakes: 429, 254, 451 views, 0 saves. The remake run ended (rule 1).
- @earndapp "you're probably doing too many sets": 268 views, 0 saves (0.44×). Single test under half the median.
- Ryo "pain cover + every X, ranked": 5 posts at 529–625 views, 0–3 saves, under the median on views and saves.

**CLAUDE.md:** none proposed beyond the cull and plan changes above.

## Next week's plan (7–13 Dec)
- **Remakes ×5:**
  - @ezyxbt "i used to X. now Y." / "things i wish i knew"
  - @earndapp "N months of guessing vs a plan"
  - Dale myth gags in pixel art
  - @earndapp "maximize" for back and legs only
- **New tests:**
  - Ryo "studies, ranked" covers in place of the pain covers
  - @quiet.reps4 labelled-concept story
  - one new hook × cover combo per slideshow account per day (rule 10)
- **The strongest post of the day goes in the 19:00 slot.**
- **New accounts:** paused until the Studio check.

## Need from you
1. **App Store Connect:** first-time downloads by day since 25 Nov, plus new paid subscriptions (annual / monthly) for 29 Nov – 5 Dec. These go into `revenue.csv`. Benchmark: ~2–5 downloads per 1,000 views; this week's 49k views would mean ~100–250 downloads.
2. **TikTok Studio:**
   - The location split per account (UK/US share).
   - Profile views for the slide-3 test.
   - The status of the 3 new accounts and of the 3-view quiet.reps4 video.

# New Year marketing plan (Jan 2027)

Written 20 Dec 2026 after the founder said: "apple search ads sounds good but first I gotta sort out the eu compliance etc, am thinking of testing ai ugc, and keep running the format that works on ig". Draft for the founder to edit.

**Why January:** the first two weeks of January are the busiest download weeks of the year for gym apps. More people search "workout tracker", and ad prices rise with demand. Everything below is set up before 1 Jan, so the money and posts land in the peak, not after it.

**What we know going in (20 Dec):**
- **TikTok:** 400+ posts and nothing above ~1.5K views. The main-phone accounts have sat at 200–300 views since 14 Dec.
- **Instagram:** the drama episodes are the only outliers we've had (34.1K, 21.2K, 11K).
- **Downloads and paid sign-ups:** unknown. Without them we can't judge any channel.

## The four parts

| # | Part | Start | Cost | Judged on |
|---|---|---|---|---|
| 0 | Tracking: campaign links + weekly App Store numbers | 21 Dec | free | everything below depends on it |
| 1 | EU compliance → EU storefronts live | now | free (founder's time) | app live in EU stores |
| 2 | Apple Search Ads, UK + US first | 27 Dec–1 Jan | ~$25/day to start | cost per paid user |
| 3 | AI UGC test | 2 Jan | Higgsfield credits (quoted per batch) | views + downloads per post vs drama |
| 4 | IG drama, daily, New Year storyline | ongoing | ~105 credits per episode | views, follows, downloads by link |

### 0. Tracking first (do this before anything else)
- **App Store campaign links:** each channel gets its own link, built with Apple's campaign-link tool in App Store Connect (`?pt=<provider id>&ct=<campaign>`).
  - `ct=ig_earnd_app`: @earnd_app bio
  - `ct=ig_ryolifts0`: @ryolifts0 bio
  - `ct=ugc_test`: the AI UGC account bio
  - `ct=tiktok_earndapp`: @earndapp bio
  - App Analytics → Sources then shows downloads per campaign. That's the first time we'll see which account actually sells.
- **Apple Search Ads:** reports its own installs. The paid conversions show in App Store Connect (Sales → Subscriptions).
- **Every Monday:** the founder sends App Store Connect downloads, paid sign-ups and proceeds for the past 7 days. They go into `07-results/revenue.csv`.

### 1. EU compliance (founder)
EARND isn't in EU stores yet because Apple's EU trader check isn't done. EU law (the Digital Services Act) makes Apple show a trader's contact details in EU storefronts. Steps:
1. **App Store Connect → Business:** declare trader status and enter the address, phone and email that will be shown publicly on the EU App Store page. A business address or virtual office keeps a home address private.
2. **Apple verifies the details**, usually within a few days, sometimes longer. Start now so it isn't still pending on 1 Jan.
3. **Privacy policy:** check it covers EU users (GDPR). EARND keeps workout data on the iPhone, which keeps it simple, but the policy should say what, if anything, leaves the phone: purchases through Apple, any analytics or crash reports. A short review by someone who does GDPR is worth it before EU launch.
4. **VAT:** Apple collects and pays EU VAT on App Store sales. No separate setup is needed for that.
5. **Once verified:** tick the EU countries under Pricing and Availability, and check the App Store page in one EU storefront.

**This does not block Apple Search Ads.** Ads in the UK and US can start before the EU is live. EU countries get added to the ads once the app is in those stores.

### 2. Apple Search Ads (UK + US first)
- **Setup** (Apple Search Ads Advanced, not Basic, so we choose the keywords):
  - **Campaign 1, brand:** "earnd", "earnd hypertrophy". It's cheap, and it protects our name, since two other apps are called Earnd.
  - **Campaign 2, category, exact match:** workout tracker, gym tracker, workout log, lifting log, gym log, hypertrophy app, progressive overload app, strength training app, weight lifting tracker.
  - **Campaign 3, discovery:** Search Match on at a low bid. Search terms that convert move into Campaign 2, and junk terms become negatives.
  - **Competitor names** (Hevy, Strong, Fitbod): optional test week 2, only if the category campaign converts. They usually cost more and convert less.
- **Budget:** start at $25/day across campaigns, 70% to category. Raise it only once there's a cost-per-paid-user number.
- **The number that matters: cost per paid user.**
  - At $29.99/year, Apple pays us ~$25.49 (15% Small Business rate) or ~$20.99 (30%). Check which rate EARND is on.
  - If one paid user costs more than about $20, the ads lose money in year one.
- **Benchmarks to watch:**
  - **Tap-through rate:** under ~5% means the icon, title or screenshots aren't winning the search.
  - **Tap → install:** under ~40% means the App Store page is the problem.
  - **Install → paid:** EARND has a hard paywall and no free trial, so this is the big unknown and the one to watch first. @ChadAppDev's benchmark is ~5%. If installs come but paid users don't, it's an onboarding or paywall problem, not an ads problem.
- **Timeline:** launch by 1 Jan (27 Dec if possible, to collect data before the peak). First verdict 14 Jan, after ~2 weeks of spend.

### 3. AI UGC test
- **Rules that still hold** (law and platform policy, CLAUDE.md 2026-12-17):
  - No AI person is presented as a real EARND customer: no "this app got me these results", no testimonials.
  - No fake reviews or user counts. AI-generated label ON.
  - Photoreal people can talk like real lifters about the method ("2 hard sets of 4–8, add weight when you hit 8 on both") and react to facts. The app appears as the product, via a real screen and the App Store card.
- **Where:** one account only. Recommendation: a fresh IG account (or @earnd_app's Trial Reels, so it doesn't touch the main grid), not the main TikTok phone, whose reach is suppressed.
- **Format:**
  - Muse Video 2 selfie clips, 8–12 s, native audio, one hook per clip.
  - Then the real app screen and the App Store card. Hooks come from `03-ideas/comment-hooks.md` and the New Year angle ("January plan that actually works").
- **Volume:** 10 clips over 2 weeks (2 Jan – 15 Jan). Credits are quoted before each batch (~10 credits a clip + voice: roughly 150 for the test).
- **Kill or scale:**
  - Judged against the IG drama median on views, follows and `ct=ugc_test` downloads.
  - Under half the drama median after 10 posts → drop it.
  - At or above → keep it as a second daily format.

### 4. IG drama (the format that works)
- **What:** keep 1 episode a day on @earnd_app in the eps 1/5 skeleton:
  - mocked for doing less → calm one-line rule → smug prediction → 12 WEEKS LATER → visible payoff → phone moment (real screen) → the mocker's line comes back.
- **New Year arc (26 Dec – 10 Jan):**
  - Sam vs Brody "New Year's resolution" season: Brody's 6-day bro split vs Sam's 4-day Upper/Lower.
  - Ends each episode on the split question ("who's still going in February? 👇").
  - The Santa beanie comes off after 25 Dec.
- **Cost:** ~105 credits per 15 s episode → ~1,500 credits for 14 episodes. **Balance is ~775 now**, so January needs a credit top-up. Otherwise run episodes every other day and fill the gaps with routine reels (~8–10 credits each).
- **Ryo IG:** keep 1–3 routine reels a day. Verdict was due 22 Dec vs @earnd_app.
- **Reuse:** any episode at 2× the IG median gets reposted to TikTok from a fresh account or phone as a reach test.

### TikTok
- **Main phone:** cut to 1 post a day per account (the best-saved format: Ryo's "perfect X day" cards, @earndapp's routine slideshows) until reach comes back.
- **One reach test:** move Ryo to phone 2 on mobile data for 3 days.
- **Before deciding:** TikTok Studio For You % and Locations for one post per account.

## Calendar

| When | What |
|---|---|
| 21–23 Dec | Founder: EU trader details in App Store Connect; campaign links made and put in bios; send last 30 days of App Store numbers. Claude: write ASA keyword lists + negative list; write New Year drama season (6 episode scripts); quote credits. |
| 24–26 Dec | Christmas episodes (beanie, last day 25 Dec); first New Year episode 26 Dec. |
| 27 Dec–1 Jan | ASA live in UK + US. AI UGC: 2 pilot clips made and shown before the test starts. |
| 2–15 Jan | Peak: ASA daily, drama daily (or every other day), UGC 10 posts, TikTok 1/day/account. |
| Mon 4 Jan, Mon 11 Jan | Weekly numbers: downloads by campaign link, ASA cost per paid user, IG views. |
| Thu 14 Jan | Verdict: ASA scale/stop, UGC keep/drop, drama cadence. EU storefronts added to ASA if live. |

## Founder decisions (20 Dec)
1. **Apple Search Ads start Mon 28 Dec**, UK + US, **$25/day**.
2. **AI UGC runs as Trial Reels on @earnd_app** (not shown to followers, doesn't touch the main grid).
3. **Small Business Program: yes (15%).** Apple pays ~$25.49 per $29.99 yearly sub (~$5.95 per $6.99 monthly). Break-even ad cost per paid yearly user is ~$25 in year one. Aim for under $20 to leave room for refunds and monthly subs.
4. **Credit top-up: likely** for daily drama in January (not confirmed yet). Until it lands, drama runs every other day.
5. **Ryo on IG: founder leaning towards dropping him** unless his reels can be made without Higgsfield. Option on the table: credit-free Ryo reels built from the 40 existing pose drawings (`01-app/brand/earnie-v3/`). Decide after the 22 Dec verdict + one sample.


## Hormozi additions (20 Dec)
See `03-ideas/hormozi-playbook.md`: full-plan giveaway posts, IG "comment PLAN" DM (`ct=ig_dm_plan`), value-equation checklist, paywall anchor / yearly upsell / win-back / review prompt (app side), warm outreach ×100, creator offer codes.

# Cal AI: how they grew, and what EARND takes (22 Dec 2026)

Founder link: x.com/jakecastilloooo/status/2069417525947912540. It's Jake Castillo's X article "The Ultimate Guide To Build And Scale Consumer Apps". Jake is Cal AI's co-founder and growth lead. **X needs a login (402), so the article itself wasn't readable.** This is built from his own words on RevenueCat's Sub Club podcast and his AIM 2026 talk (FunnelFox write-up), plus TechCrunch, CNBC/Latka figures and two teardowns. Founder-reported numbers are unaudited, and the sources disagree on some figures.

## The facts
- **Timeline:** built Mar 2024, live May 2024. A $2,000 first creator story brought ~1,000 downloads in 2 days and ~100 payers. ~$28–30K month 1, $100K+ month 2, $1M a month by month 6. ~$2M a month from creators alone. 15M+ downloads. MyFitnessPal deal closed Dec 2025, announced 2 Mar 2026. $30M (buyer's figure) to $50M ARR (founder's figure).
- **Engine = paid creators, not their own accounts.**
  - 250 creators on monthly fees by May 2025, ~20 new a week, 300+ in 18 months, 50–70 posting on a peak day. Bill: mid six figures a month.
  - **Flat fee plus a view guarantee:** "we'll pay you this, but … keep posting until you get there." Flat, not CPM, "to capture the asymmetry" of a viral outlier. Bonuses when someone crushed it.
  - **The price rule:** work out revenue per 1,000 views (RPM). "You can't pay a CPM that is higher than that RPM." Fitness CPMs ran $0.50–3. Early on they saw ~10 installs per 1,000 views.
  - **Vetting:** "Views can lie. Followers can lie, but comments cannot." A comment section full of 🔥 reactions doesn't convert. One full of "thank you for posting this" does. "For every 10 creators… nine probably won't convert." Small creators with a cult following are cheap before they pop (one went from 10–12K views to a 7M video in month 3).
  - **Audience fit beats size:** UFC creators got "crickets", mukbang got nothing, and some 100M-view videos didn't convert. The question is "does this audience even care about [tracking]?"
  - **Fitness is the best creator niche:** "practically everyone on social media" is a health creator, and the only brands paying them are apparel and supplements.
- **The brief:** creators kept making what they already made ("what I eat in a day") and added the **3-beat magic moment**: scan → analyse → result, readable in seconds. Creators got an app build with the logo on every screen. They hid the 4th beat (the streak pop-up) so it didn't break the rhythm. Subtle posts carried a "tracked with Cal AI" caption.
- **Paid ads came only after creators worked** (~a year in):
  - Boosting organic winners on Meta topped out at ~$5K a day.
  - Ad videos made by creators on purpose ("salesy") took them from $2M to $4M a month.
  - ~$770K a month on marketing (Sep 2025), returning ~$1.20–1.50 per $1.
- **App funnel:**
  - **$29.99/yr (our exact price) with a 3-day trial.** The payment screen comes before you can scan ("you can't scan anything until you have started the trial").
  - ~13 onboarding questions build "your plan". Extra questions *raised* conversion, and moving sign-in to the end was the biggest single gain.
  - 20–25% paid or started a trial in the first session.
  - 100+ paywall experiments (Superwall).
  - **The rating prompt fires ~12 s after the first scan result.**
  - Price kept low on purpose: "the easiest app to buy".
- **Limits:** growth slowed once the good-fit creators were all signed. Attribution gets murky at scale, so they used a monthly renewal score per creator, judged by the download spike after their posts.

## What maps to EARND
1. **Our gap is the engine, not the content.** 8 owned accounts × 3 posts a day for a month never broke the ~600-view floor. Cal AI's growth came from **other people's trusted audiences, paid flat with a view guarantee**. Our 8 Dec creator plan gave codes "no strings, post only if you want", which is the opposite of what worked for them.
2. **We fit their best niche.** ~90% of the creator reels Cal AI linked were *workout* content. Gym creators already film "leg day with me / my sets today", and EARND slots into that the way the scan slotted into "what I eat in a day".
3. **Our 3-beat magic moment:** set done → **one tap on the Lock Screen** → (next session) **+2.5 kg EARNED**. Readable in 3 seconds between sets, no unlocking. That's the creator brief, the same shot every time. The hero clip `lock-screen-tap.mp4` already shows it.
4. **RPM maths before paying anyone** (needs the founder's App Store numbers):
   - Net per paid yearly user ≈ $29.99 × 0.85 ≈ **$25**.
   - At 10 installs per 1,000 views and 5% paid → 0.5 payers per 1,000 views → **~$12.50 per 1,000 views**. At 2 installs and 5% → ~$2.50.
   - So **pay at most ~$2–3 CPM** until our own conversion numbers say otherwise. A 50K-view guarantee ≈ $100–150.
5. **App side, in order of evidence:**
   - **Trial:** their 3-day trial sits on the same $29.99/yr price, and Grok said the same. This is the strongest case yet for a 3–7-day introductory offer on the yearly plan, still with the paywall before the first workout. **Founder's call.**
   - **Rating prompt right after the magic moment:** after the first logged set or the first finished Week 0 workout, not after the first EARNED (that's 1–2 weeks in, and most users never get there).
   - **Onboarding builds "your plan":** questions that produce the 12-week target, sign-in at the end. Worth checking our order.
6. **Ads after creators, not before.** Apple Search Ads from 28 Dec is search intent, so it's a separate line and stays. Meta boosting waits for a creator post that converts.

## Proposed test (founder approves the money)
- **Paid creator pilot:** 3–5 UK/US gym creators, 10–60K followers, pass the comment test (questions and thanks, not just emojis).
  - **Flat fee ~$100–250 each for a view guarantee (~50–100K total views across their posts)**, #ad / paid-partnership ON.
  - Brief = film your normal session and show the Lock Screen tap between sets. Their words, no script.
  - Each creator gets their own App Store campaign link (`ct=creator_<handle>`) to measure installs per 1,000 views.
  - Budget **~$500–800**. Verdict after 14 days: installs and payers per 1,000 views vs the CPM paid.
- **Pick from the 8 Dec shortlist first** (`03-ideas/creator-seeding-plan-2026-12-01.md`). Anyone who already redeemed a code and liked it is the warmest start.
- **Not copied:** no "AI" (EARND has none), no fake users, every paid post labelled.

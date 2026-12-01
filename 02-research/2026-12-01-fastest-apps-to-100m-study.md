# The fastest consumer apps to $100M ARR, and what EARND takes from them (1 Dec 2026)

Founder link: @launchpoint, 1 Dec ("How fast consumer apps reach $100M ARR", time from launch to $100M ARR). Illustrative curves; AI apps use company-reported ARR or run-rate (Higgsfield is a Sacra estimate).

| App | ~Months to $100M | Kind | How it grew (short) |
|---|---|---|---|
| Higgsfield | ~7 | AI video, prosumer → business | Product that shows itself, a launch every ~4 days, creators on staff + paid creator posts, viral formats turned into one-click presets |
| Lovable | ~8 | AI app builder | Build in public on X, shipping constantly, users share what they built |
| Base44 | ~14 | AI app builder | Solo founder building in public daily on X; sold to Wix ~6 months in |
| Midjourney | ~17 | AI images | Zero marketing: every image was made in public Discord channels, so every user saw everyone else's results |
| Perplexity | ~26 | AI search | Launch cadence, distribution deals |
| Gamma | ~32 | AI decks | Fixed the first 30 seconds; ~1,000 micro-creators drove 50%+ of signups; charged the moment it clicked; profitable, ~50 staff |
| Netflix, Facebook, Snapchat, Pinterest | 36–66 | pre-AI | Network effects / content libraries: not our model |
| **Calm** | ~78 | **subscription wellness app** | Slow brand build: sleep stories, celebrities, App Store features. Our closest business model |
| **Duolingo** | ~96 | **subscription habit app** | Streaks + guilt notifications; Duo the owl as a TikTok character with one consistent "unhinged" voice |

Sources: chart (company announcements, TechCrunch, Sacra, SEC filings); Higgsfield: Doomers AI teardown (Oct 2026), Enduring Founder (Nov 2026), Forbes (Feb 2026); Gamma: Startup Riders (Jul 2026), Lenny's Podcast with Grant Lee; Duolingo: TikTok case study, Digiday.

## Reality check
The AI apps on the left sell $100–$1,000+/year to prosumers and businesses (Higgsfield's average customer spends ~$1,000/year, with 300%+ net revenue retention). EARND is $29.99/year to consumers, so $100M ARR = ~3.3M paying users. The models that fit our price point are **Calm and Duolingo**: years of steady content, a habit loop and a consistent character. Their curves are the right benchmark, not Higgsfield's.

## What we take (patterns that show up in 3+ of these apps)

### 1. A product that demonstrates itself (Higgsfield, Midjourney, Gamma)
Every Higgsfield clip shows a camera move; every Midjourney image was made in public; every Gamma deck is a Gamma ad.
- **EARND's version: the EARNED share card** ("+2.5 kg EARNED", feature 5). Every card a user posts to their story is a free demo.
- **Content:** the EARNED reveal goes into more posts (pillar 3), always the real `earned-card.png` / `earned.mp4`.
- **Checked 1 Dec (demo pack):** the card already carries the EARND logo, and "Share to your story" sits on the EARNED screen itself. Missing: a "Search EARND Hypertrophy" line. The card's footer is the tagline "Every set. Every rep. Numbers that move.". Swapping it is an app change (repo `rork-earnd`), waiting on the founder. That's the in-app version of our slide-3 App Store card.

### 2. Launch every release (Higgsfield: one launch every ~4 days; Lovable and Base44: build in public)
Most releases miss, and that's the point: many chances at a big one, and the audience learns to expect something new.
- **New @ezyxbt test, "shipped this week":** every app update becomes one founder post ("i shipped X this week because 40 of you asked"; real update only, real screen). This fits his "i'm building EARND" voice, and it's the format that took Base44 and Lovable from 0. Added to `format-test-queue.md` → Watch (1 Dec).
- If the founder posts on X, the same updates go there too (that's where Base44 and Lovable grew).

### 3. Micro-creators (Gamma: ~1,000 small creators drove 50%+ of signups; Higgsfield: creator program in 35+ countries)
Gamma's rule: small creators, many of them, with their own words.
- **Plan drafted 1 Dec: `03-ideas/creator-seeding-plan-2026-12-01.md`** (shortlist of 13, offer-code steps, DM, facts sheet). Seed 10–20 small UK/US gym creators (1K–30K followers) with a free year via Apple offer codes, asking them to post honestly with **#ad / paid-partnership disclosure**. This is not a fake user: they're real people, clearly labelled, saying what they actually think. Higgsfield's backlash (Forbes, Feb 2026: $200 posts, pre-made logo templates) shows the line: no scripts, no templates, real use only.

### 4. One character with one consistent voice (Duolingo)
Duo the owl works because the persona never changes: one running trait, posted daily for years.
- **Ryo, Dale and the gold figure are our Duos.** Write a one-line persona trait for each and keep every post on it, e.g. Ryo = "quietly obsessed with doing it right", Dale = "confidently wrong, every time". Done 1 Dec: `accounts.json` → `persona` on all 5 accounts.
- @earndapp stays mascot-free (brief), apart from the founder-approved ivory explainer mascot.

### 5. The first 30 seconds (Gamma bet the company on it)
Gamma went from a few hundred to 20K signups a day after rebuilding the first 30 seconds of the product.
- **Product (founder):** how fast does a new user see their first "target on this set"? Week 0 is the right idea; the question is whether the first screen after the paywall shows a set and a number within seconds.
- **Content:** our posts already sell that moment (feature 3). Keep the first frame of every hero / demo reel on it (the 1,633-videos rule: app close-up by second 2–3).

### 6. Turn what spreads into the next thing (Higgsfield presets)
Higgsfield turns any format that spreads into a one-click preset (~10 a day). For us this is rule 1 (milk winners ×5). Nothing new, but it confirms the rule and the comment tracking that feeds it.

## Don't copy
- **Shock marketing** (Higgsfield's controversial creator kits): short-term attention, lasting trust damage.
- **Discount-driven "unlimited" plans** that then throttle: complaints in public reviews.
- **Run-rate maths** in our own claims: we never post user counts or revenue (brief).

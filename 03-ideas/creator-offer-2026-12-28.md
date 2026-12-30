> **Offer v2 (30 Dec): `creator-offer-v2-2026-12-30.md`** replaces the stack and the DM below; the money, tracking and legal sections here still hold.
> Superseded in parts by `hormozi-100m-plan-2026-12-28.md`: founder picked **20% off** (not 30%), list starts Tue 29 Dec.

# EARND Founding Creator offer (Hormozi Grand Slam Offer, $0 upfront)

Founder 28 Dec: "I need a 100m from alex hormozi offer for those creators, but i cannot afford to pay upfront."
Built on the value equation ($100M Offers): **Dream outcome × Perceived likelihood ÷ (Time delay × Effort)**.
Every dollar a creator earns comes out of revenue they brought in. EARND pays nothing until money arrives.

## The offer in one line
**"Make 1 video about lifting smarter. Keep 50% of every subscription it brings in, paid monthly. We write the hooks; you get the app for 12 months; no contract, no minimums."**

## The stack

| Piece | What the creator gets | Value equation lever |
|---|---|---|
| **1. 50% revenue share, year 1** | Half of what EARND actually receives (after Apple's 15%) from every subscriber who uses their code or link, for that subscriber's first 12 months, renewals included | Dream outcome: real money from content they already make |
| **2. Founding Creator tier** | Rises to **60% once they pass 25 paid subscribers** | Dream outcome, bigger the better they do |
| **3. Done-for-you content pack** | 5 hooks written for their style, the real Lock Screen + EARNED clips to drop in, caption + CTA lines, the 1-page method (2 sets, 4–8 reps, both sets hit 8 → weight goes up) | Effort ↓: one video, ~20 min |
| **4. Formats that already work** | The exact skeletons that got 1.4K–18K on our accounts (the "perfect X day" pick-1, "i used to X, now Y", the story reel) | Likelihood ↑ |
| **5. 12 months of EARND** | A one-time offer code for the full app, so they actually use it before they talk about it | Likelihood ↑ (they speak from use), honest content |
| **6. Their own code for their audience** | A custom code (e.g. `JAKE`) for **30% off the first year**, so their followers get something real for using it | Likelihood ↑ (code gives the audience a reason, and us clean attribution) |
| **7. Monthly payout, open numbers** | Paid every month by PayPal/Wise, with a screenshot of their code's redemptions + proceeds from App Store Connect | Time delay ↓, trust ↑ |
| **8. No-lose terms** | No contract, no minimum posts, no exclusivity, keep earning on every subscriber they already brought even if they stop | Risk ↓ |

**Real scarcity only:** "Founding Creator" = the first 20 creators. Once 20 sign, the rate for new creators drops to 40%. That's true, so we can say it.

## The money (yearly plan, $29.99)

| | Without code | With the 30% code |
|---|---|---|
| Subscriber pays | $29.99 | ~$20.99 first year |
| Apple keeps (15%, Small Business Program) | $4.50 | $3.15 |
| EARND receives | $25.49 | $17.84 |
| **Creator's 50%** | **$12.75** | **$8.92** |
| Creator's 60% (after 25 subs) | $15.29 | $10.70 |

- At ~3 installs per 1,000 views and 5% install → paid (@ChadAppDev benchmarks), a 100K-view video ≈ 300 installs ≈ 15 paid ≈ **~$135 to the creator** from one video, and the same to us. Bigger accounts or a breakout scale it.
- Cash flow: Apple pays ~33 days after the end of each fiscal month. Creators are paid **within 5 days of Apple paying us**, so EARND never fronts money.
- Monthly subs ($6.99): same 50% of what we receive, for 12 months.

## How we track it (all inside App Store Connect, no SDK)
1. **Custom offer code per creator** (Subscriptions → yearly → Offer Codes → **custom code**, e.g. `JAKE`, "pay up front" 30% off the first year, new subscribers). Redemptions per code show in App Store Connect.
2. **Campaign link per creator** (`https://apps.apple.com/app/id6838016180?pt=…&ct=creator_jake`) for their bio. App Analytics shows downloads and proceeds by campaign.
3. A one-time **12-month code** for the creator's own account.
4. One row per creator in `07-results/creators.csv`: handle, code, link, post date, views, redemptions, proceeds, payout.

## Rules that stay (law and platform policy)
- Creator marks the post **#ad / paid partnership** (it's an affiliate deal).
- They say only what's true: the app's real features, the method, what they actually saw using it. No made-up results, no "I gained X kg because of EARND", no physique promises, no medical claims.
- Not "free", not "lifetime", no prices in our own posts (the creator's "30% off your first year with code JAKE" is fine).
- UK/US/CA/AU creators only (no EU storefront yet).

## The DM (founder sends; short, in his voice)
> hey [name], i'm the founder of EARND, an iPhone app that tells you exactly what to lift on every set and only adds weight when you've earned it.
>
> i can't pay upfront, so i'm doing this instead: make one video about it and you keep **50% of every subscription your code brings in**, paid monthly, for a year. i'll write the hooks for you and send the clips. you get the app for 12 months. no contract, no minimum.
>
> first 20 creators only. want me to send the pack?

Follow-up after 3 days if no reply: one line, "no worries if not, the 50% spots are filling, happy to send the hooks either way."

## What the founder sets up once (~20 min)
1. Offer codes: one custom 20%-off-first-year code per creator, plus one batch of one-time 12-month codes for the creators themselves.
2. A campaign link per creator (`ct=creator_<handle>`).
3. A PayPal/Wise account for payouts.

## What Claude does every day
- Builds the list of 100 UK/US gym creators (5K–100K followers, posted in the last 7 days, real engagement) in `06-queue/creators/YYYY-MM-DD.csv` with a personalised first line per creator.
- Writes each creator's content pack once they say yes.
- Tracks redemptions + proceeds each Monday from the App Store Connect numbers the founder sends.

## Who goes on the list (29 Dec, from @Tristanrhee3 / Launchpoint)
"Most good creators still don't call themselves creators. You'll find them by looking at their work, not their last job title."
- **Men only** (founder 30 Dec), matching EARND's audience.
- **Yes:** UK/US lifters who post their own training with clean form, 5K–100K followers (the range approved 28 Dec), 3+ posts a week, real comments, views spread across posts (not one spike). Gym-goers who explain what they do (sets, reps, machines) are the best fit for EARND.
- **Lower priority:** bios that say "UGC creator / influencer / brand deals / DM for collabs" (scripted, used to upfront fees).
- **Skip:** bought-looking engagement (one viral spike, comments in emoji or other languages only), PED/physique-transformation pages, under 18.
- Creators film in their own words; we send hooks, the format that's winning on our accounts, and real app clips.

## Running it like a program (29 Dec, from @daniyelmur, ex-Higgsfield creator program)
- Creators elsewhere get $75–150 base per video now; our edge is revenue share + a product they use + done-for-you hooks/edits. Pitch that, never compete on base.
- Audience fit before follower count: their viewers must be UK/US gym-goers like ours.
- Ask for a few videos a month for 3+ months, not one post.
- Weekly 10-minute check-in with the top 5 creators (founder), sharing what's working on our accounts (format, cover, where people drop off).
- Real creators who use EARND may say "I had this problem, this fixed it" in their own words, with paid-partnership / #ad on.

~~PAUSED 29 Dec~~ **RESTARTS Mon 4 Jan 2027 (founder 30 Dec: "Yes").** List of 50 on 4 Jan (`06-queue/creators/2027-01-04.csv`), founder sends 10–20 DMs a day. Codes: **20% off the first year** (not 30%).

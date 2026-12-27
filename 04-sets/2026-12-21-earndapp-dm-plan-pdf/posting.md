# @earnd_app comment-to-DM: "comment PLAN"

The file people get: `earnd-4-day-plan.pdf` (also `.png` for IG DMs, which show images better than PDFs). Rebuild: `python3 make_pdf.py`.

## Setup (founder, ~15 min, one time)
1. ManyChat (manychat.com) → connect Instagram @earnd_app (needs a Professional account, which it is).
2. Automation → **Instagram → Comments**: trigger = comment contains **PLAN** (also "plan", "Plan"), on **all posts** (or just the plan carousel + drama reels).
3. Public auto-reply under the comment (rotate so it doesn't look spammy): "sent 📩" · "check your DMs" · "in your inbox".
4. DM message 1: **"here's the whole 4-day plan 👇"** + the PNG (upload `earnd-4-day-plan.png`).
5. DM message 2 (button): **"if you want the weight for every set worked out for you, EARND does it. 🔎 Search EARND Hypertrophy"**, button "Open App Store" → the App Store campaign link with **`ct=ig_dm_plan`** (make it in App Store Connect → App Analytics → Campaigns).
6. ManyChat's free tier should cover comment trigger + DM at our volume (check its contact limit). Don't upgrade without checking.

## Where the CTA goes
- Caption last line on the plan carousel and the drama reels: **"comment PLAN and I'll send you the one-page version"**. Never the word "free".
- Judge after 7 days: comments per 1,000 views vs the account median, DMs sent (ManyChat), `ct=ig_dm_plan` downloads.

## ManyChat Quick Automation version (27 Dec, founder setting it up)
- Opening DM: "want the whole 4-day plan? 👇" · button "send it" · follow-gate OFF · email OFF
- Link DM (text, 705 chars, no image needed):
```
the whole 4-day plan 👇

2 hard sets of 4–8 on every exercise. 2–3 min rest. stop 1 rep short of failure.

UPPER A: incline machine chest press, wide pulldown, chest-supported row, lateral raise, preacher curl, poliquin pushdown
LOWER A: calf press, seated leg curl, leg extension, adductor, hip thrust
rest
UPPER B: shoulder press, pullover, shrug, pec deck, bayesian curl, triceps extension
LOWER B: calf press, single-leg curl, single-leg extension, RDL, pendulum/hack squat
rest, rest

the rule: keep the weight, add reps. when both sets hit 8 clean reps, add weight. the new weight puts you back near 4–5. build to 8 again.

want the weight for every set worked out for you? that's what EARND does 👇
```
- Link button: "Open App Store" → App Store link with ct=ig_dm_plan

## From Hormozi's DMs (founder screenshot 27 Dec)
- His comment DM = one bold line + one button, nothing else. Ours: opening DM "your 4-day plan 👇" · button "send it".
- He also DMs every **new follower** (shown as "messaged you because you followed their account"). Ours, if ManyChat offers a new-follower trigger:
  "thanks for the follow.\n\nthe whole method is one rule: hit 8 clean reps on every set, then the weight goes up. until then, it doesn't.\n\nwant the full 4-day plan built on it?" · button "send me the plan" → same plan text + App Store button.
- Not copied: "free, no catch" (we never say free).

# Competitor teardown: Hevy, Strong, Fitbod (1 Dec 2026)

Method: Jake Castillo's teardown (founder link 1 Dec, x.com/jakecastilloooo/status/2127129261643346055), run here.
Sources: Apple's public review feed (US, UK, CA, AU, newest 500 per country per app) + Google Play (newest 2,000 per app), 9,150 reviews in all; Meta Ad Library via Apify (`curious_coder/facebook-ads-library-scraper`, 385 ads, ~$0.30). Raw files stay in the session scratchpad (not committed).

## 1. The numbers

| App | App Store (US) | Recent reviews pulled | ≤2★ (Hevy ≤3★) | Active Meta ads |
|---|---|---|---|---|
| Hevy | 4.92 ★, 106K ratings | 4,000 | 84 | **none** (organic only) |
| Strong | 4.86 ★, 109K ratings | 3,650 | 581 | **none** |
| Fitbod | 4.81 ★, 291K ratings | 3,500 | 773 | **168** (30 distinct copies) |

Hevy is loved (2% negative). Strong and Fitbod are where the anger is.

## 2. What their users hate (negative reviews, grouped)

| Complaint | Hevy | Strong | Fitbod | Does EARND answer it? |
|---|---|---|---|---|
| Price / paywall / "said free, wasn't" | 9 | 165 | **374** | No. EARND is a hard paywall too (see §5) |
| Bugs, sync, lost workouts | 13 | **174** | 77 | Partly: "Your data stays on your iPhone" |
| **The plan picks bad weights / "AI" / random** | 2 | 35 | **125** | **Yes: the core of EARND** |
| Apple Watch sync broken | 7 | **108** | 29 | Don't mention (no watch app), but the Lock Screen replaces it |
| Support | 4 | 51 | 57 | n/a |
| Doesn't tell me what to lift / how many sets | 1 | 9 | 22 | **Yes** |
| Logging friction (taps, keyboard, clunky) | 9 | 28 | 12 | **Yes: one tap, Lock Screen** |
| Hevy's new ChatGPT tie-in | 5 (all Nov 2026) | – | – | EARND has no AI in it (see §5) |

### Quotes (verbatim, recent)

**The plan picks bad weights (Fitbod)**
- "The new AI system keeps advising me the same reps + weight for the past 2+ months. This is nonsense" (2★, 2 Nov)
- "It increases load and reps with little consideration for the previous workouts results." (2★, 10 Nov)
- "The Plan-based AI tends to either make exercises/workouts far too easy or hard and doesn't adjust" (2★, 17 Nov)
- "it does what it wants, adds sets reps, and exercises as it feels like." (1★, 12 Nov)
- "Two Years of Training Data. Still Doing the Programming Myself." (1★, 22 Oct)
- "Recommending six reps when you typically do 20-25… It doesn't adapt to your progress" (2★, 31 Oct)

**No guidance (Hevy)**
- "the trainer doesn't tell me how many sets and how much weight. i have a 'personalised program' that is NOT personalised. i have no idea how many sets or reps to do." (2★, 25 Nov)

**Logging friction / bugs**
- "Lost my entire workout: The latest release has a bug that will delete your entire workout before you can save it." (Hevy 1★, 24 Nov)
- "please revert the keyboard layout… new keyboard layout is clunky" (Hevy 3★, 23 Nov)
- "All of my years of data are gone. My workouts are gone." (Strong 1★, 16 Jun)
- "You'll go to change your reps or weight…" (Fitbod 2★, 28 Nov, "Buggiest app I've ever used")

**Paywall after setup (Fitbod)**
- "I spent more than 10 minutes setting up the app, then I found that I can't use it unless I subscribe to a paid plan." (1★, 23 Nov)
- "time waster to get you hooked then after all details filled forced to pay" (1★, 29 Nov)

**AI backlash (Hevy, since its ChatGPT tie-in)**
- "Been using this app for two years and now that they've teamed up with chatgpt, I'm out." (1★, 18 Nov)
- "chatgpt is not needed, the app worked fine before without it" (3★, 23 Nov)

## 3. Their ads (active, newest first)

**Hevy and Strong run no Meta ads.** They grow on organic content and word of mouth. Lyfta (a smaller rival) targets them directly with 15 ads tagged `#hevy #strong` ("Try this free gym app").

**Fitbod: 168 active ads, three types:**
1. **Creator follow-alongs (newest, Mar–Oct 2026):** creators posting a 3-minute workout "programmed with @fitbodapp" ("3 minutes. Arms on fire", "Ladies, save this workout", "Building a fuller chest with @fitbodapp"). This is where its new ads go.
2. **Algorithm claim (its biggest spend, Apr–Sep):** "Fitbod's innovative training algorithm will guide you through the right sets, reps, and weight" (×153 in Spanish, ×25 in Portuguese, ×13 in English); "Stop wasting time in the gym… AI-powered workouts. Better results, less guesswork." Headline: "Workout planning sucks. Fitbod helps."
3. **A data claim (Sep):** "Fitbod analyzed 390,000 users over 12 months and found that only 1 in 10 beginners…" (consistency).

**The gap:** Fitbod's main ad promises "the right sets, reps and weight", and its own 1★ reviews say the weights are wrong and stall for months. **No ad from any of the three answers "how do I know the weight is right?"** None answers lost workouts either. That's EARND's double progression rule, stated plainly: the weight only goes up when every set hits 8.

## 4. 10 hooks for our slideshows (no competitor names, brief-safe)

Each one is a pain cover (rule 4) with the answer on slide 2 and the app + App Store card on slide 3.

1. **"your app gave you the same weight for 2 months"** → the rule: every set hits 8, the weight goes up. (Fitbod "same reps + weight for 2+ months")
2. **"too heavy one week. too light the next."** → why guessed weights stall you; double progression on 4–8.
3. **"you have a 'personalised plan' and still don't know what to lift"** → the target on every set (feature 3).
4. **"2 years of logs. still writing your own program."** → Upper / Lower, 2 hard sets, 4–8. Done.
5. **"you logged 300 workouts. none of them told you what to beat today."** → last time vs today's target.
6. **"stop letting an app guess your weights"** → "Weight only goes up when you've earned it." (approved claim)
7. **"an update deleted your whole workout"** → "Your data stays on your iPhone." (approved claim)
8. **"your gym app has a feed. you needed a number."** → one number per set, nothing to scroll.
9. **"new exercises every session = nothing to beat"** → same exercises, fixed sequence, so progress shows.
10. **"one tap. no unlocking. no syncing."** → Lock Screen ✓ (hero feature; answers the watch-sync anger without promising a watch).

Best fits for the slide-3 test: 1, 3, 6 on @earndapp; 2 and 9 as Ryo "every X, ranked" pain covers; 5 on @ezyxbt in first person ("i built EARND because…").

## 5. For the founder (product, not posts)

- **Paywall after setup is Fitbod's #1 complaint (374 reviews).** EARND is a hard paywall too, so the same 1★ reviews can come. Worth checking how long onboarding runs before the price shows. A short "here's the price" screen before the questions costs some trials but saves 1★ reviews. Your call.
- **"No AI" is a live angle** (Hevy's ChatGPT backlash, Fitbod's "AI slop"). EARND has no AI in it, but the brief bans the word "AI" in posts. Hooks above avoid it ("an app guessing your weights"). Say if you want an explicit "no AI" line allowed.
- **Watch sync is Strong's #2 complaint (108).** Don't mention a watch. The Lock Screen is the answer.
- **Hevy and Strong don't buy Meta ads.** The paid channel in this niche is nearly empty apart from Fitbod, if you ever test ads.

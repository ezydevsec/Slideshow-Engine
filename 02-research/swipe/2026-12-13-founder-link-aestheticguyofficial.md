# Founder link 13 Dec: @aestheticguyofficial (Instagram), "copy this profile"

**Profile:** 201.6K followers, 23 posts (all since ~22 Nov). Bio: science-based fitness advice + "Try the FREE Top Challenger app" (a competing workout logger). This is an app's theme page, just like ours.

## What it posts
One format, two lengths, both narrated:
- **Long (4–13 min, horizontal 16:9 posted as reels):** these carry the whole account. Every muscle group explained 9.79M · isometric holds 2.58M · lats from the front 2.08M · skinny arms 1.92M · chest 1.06M · forearms 1.02M · aesthetic without being huge 690K · arms relaxed 618K. Median of the long ones ≈ 300K.
- **Short (43–48 s, vertical):** golden ratio 92K · serratus 97K · V-taper 31K · pull day 27K · "if I started again" 24K (posted today). Shorts sit 30–100K.

## The look (frames pulled from the 9.8M and 92K posts)
- One original anime lifter: greyscale manga shading, black hair, bright green shorts, shirtless. Dark navy studio, circular spotlight, heavy vignette, floor reflection.
- The muscle being talked about glows in one colour (each muscle group gets its own colour) with a pill label and a leader line.
- All-caps captions in the lower middle; words appear as they're spoken; the key word is coloured.
- Numbered progress chips at the top (1 ? ?) that fill as each item is covered.
- Lots of cuts: turnarounds (front / side / back), close-ups, exercise poses, a weekday strip, a scale. A new visual every 1–3 s.
- App moment at the end: the character holds a phone with the app; "the free app we built, logs every set, tracks your streak". The caption repeats the app pitch every time.
- Calm, clear young male narrator; quiet music bed; original audio.

## Script structure (short)
Hook with the outcome → one-line rule → "three muscles get you there" → number one / two / three, each = what it does + the exercise + one cue → the catch ("this takes months, the hard part is showing up") → the app, as the answer to the catch.

## Validation gate
- 50K+ ✓ · last 30 days ✓ · repeatable at scale ✓ (one character, stills + labels + voice).
- 3+ accounts: **2 so far.** @black.dude023 (TikTok, 61.8K) runs the same kind of long narrated mascot explainers (plank 30 days 1.2M, big arms 790K, flat stomach 636K, all 5–9 min horizontal). → Watch list until a third account shows it; built anyway because it's a founder link.

## Our version
- **Account: Ryo** (already our original anime lifter, persona "quietly obsessed with doing it right"). Their character, green shorts and wording are not copied: Ryo keeps his own white tank, black shorts and wrist wraps, and his yellow #FFD60A replaces their multi-colour glow (palette rule). Our script, our narrator (Julian), our music.
- **First build:** `04-sets/2026-12-14-ryo-explainer-shoulder-3-heads/` (47.5 s vertical, the "number 1 / 2 / 3" short structure on a topic with no physique promise).
- **Engine:** `explainer_compose.py` now has `caption_mode: "caps"` (their caption style, `caption_keys` coloured), a `chips` overlay (numbered 1-2-3) and per-scene `caps_y`.

## Couldn't match / not copied, and why
- Their **shirtless** character and green shorts: Ryo has a fixed outfit (clothing rule).
- **Per-muscle rainbow colours:** each account keeps its own palette, so Ryo uses yellow only.
- **Phone held in the hand showing the app:** a generated phone would mean generated UI (never). We cut to the real screen + App Store card instead.
- **"Free app":** banned. EARND has a hard paywall.
- **Long horizontal 5–7 min versions** (their real reach): not built yet. Next step if the short works or the founder wants to go straight to long form: "every muscle group explained" ≈ 11 sections × 30 s, ~35 stills.

## Update 14 Dec (re-scrape, 23 posts)
- Correction: the long reels are mostly **vertical** 360×640, not horizontal.
- Long 4–7 min reels carry the reach: every muscle group explained 10.4M (9 Dec), hidden arm muscle 6.9M, isometrics 2.6M, lats from the front 2.1M, skinny arms 2.0M, chest 1.08M, forearms 1.06M. Shorts (43–74 s) sit at 30–100K.
- Our short copy (Ryo shoulder, 47.5 s, 13 Dec) got 529 on day 1 (0.89× Ryo median).
- Next: the long version. Built `04-sets/2026-12-15-ryo-long-every-muscle` (~2 min, 12 muscles, proposed Tue 15 Dec 19:40). If it beats the median, go longer (3–4 min) on his other top topics (hidden arm muscle, lats from the front).

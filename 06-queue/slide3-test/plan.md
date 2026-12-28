# Slide-3 test: app on slide 3 vs app on the last slide (29 Dec 2026 – 1 Jan 2027)

Founder 28 Dec: "run the slide-3 test". This comes from the algorithm audit (`07-results/audit-2026-12-28-algorithm-mechanics.md`). Viewers leave after 2–3 slides, and slide 3 is where every post becomes an App Store listing. Leaving there may be scored as an ad skip.

**Variants (one bundle, the "feels like an ad" signals):**
- **A, control:** app + App Store card on slide 3, current caption with its ask ("where would you rank 👇", "save it", "be honest").
- **B, test:** same kind of post. The app slide (with its App Store card) moves to the **last slide**, and the caption has **no asks, no bait**: what the post is plus hashtags. No PIN.
- Everything else stays the same: formats (perfect-X-day, Ryo ranking/board, @ezyxbt native/tweet cards), topics, times, the REPLY line.

**Schedule (3 A + 3 B per account; the B slot alternates early/late to cancel out time of day):**
| day | @earndapp | @ezyxbt | Ryo |
|---|---|---|---|
| Tue 29 | 16:00 B (20:00 = duel video) | 16:20 B · 20:20 A | 16:40 B · 20:40 A |
| Wed 30 | 16:00 A · 20:00 B | 16:20 A · 20:20 B | 16:40 A · 20:40 B |
| Thu 31 | 16:00 B · 20:00 A | 16:20 B · 20:20 A | 16:40 B · 20:40 A |
| Fri 1 | 16:00 A | – | – |

**Judged Sat 2 Jan** (day-1 numbers, then a 48 h check), per account, B vs A:
1. TikTok Studio **slides viewed / % who swipe past slide 2** (founder sends screenshots: Studio → post → Analytics).
2. Views.
3. Saves ÷ views (target > 1%).
4. Profile visits.
5. App questions in comments.

B wins if it beats A on views and swipe-through on 2 of the 3 accounts without losing profile visits. If B wins, the default moves to app-last (it replaces the 29 Nov "app on slide 3" rule). If it ties, keep slide 3.

Each spec logs `"slide3_test": "A"` or `"B"`.

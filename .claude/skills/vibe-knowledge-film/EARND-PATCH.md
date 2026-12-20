# vibe-knowledge-film: vendored from github.com/HeyChengC/vibe-knowledge-film (MIT), 20 Dec 2026

Installed and tested for Ryo on the founder's OK ("yes install vibe-knowledge-film and test it on Ryo").

**Left out:**
- `examples/`: 47 MB, and two of the films in it belong to other creators.
- The fonts: run `python3 engine/get_fonts.py` once per container.

**Our patches** (each marked "EARND patch" in the code):
- `engine/vk.js`:
  - The canvas size comes from `window.VK_SIZE`. For 9:16, put `<script>window.VK_SIZE = [1080, 1920];</script>` in the project's index.html.
  - Before READY, it waits on `window.VK_WAIT` (image promises), so PNGs such as Ryo's poses and the app panel can be drawn.
- `engine/render.py`:
  - When Chrome isn't installed, it falls back to the container's Chromium (`/opt/pw-browsers/chromium`, or `$VK_CHROME`).
  - It reads the viewport size from index.html.
  - Contact sheets keep the 9:16 ratio.
- **Needs:** `pip install scipy playwright`. Python Playwright uses the preinstalled Chromium; never run `playwright install`.

**How we use it** (first test: `04-sets/2026-12-21-ryo-ig-vkf-double-progression/`):
- **We take its method, not its look:**
  - One real prop all the way through (the barbell) and one ruler (reps 4–8).
  - The action in each line happens on screen.
  - The name ("double progression.") comes only after the example.
  - The rule line gets no new picture.
- **Ryo's look goes on top:**
  - White background, ink, and one yellow #FFD60A.
  - Inter Black captions with a yellow marker on the key word.
  - Ryo's cut-out at the end, then the app panel (real screen + App Store card) from `rank_render.app`.
- **0 credits:** no voice, no Higgsfield. The sound is the engine's synth ticks and chords plus a music bed we own at −12 dB.
- **Steps:**
  1. `python3 <skill>/engine/render.py <proj> --sheet 2 9 16`, then check the sheet.
  2. `--jobs 4` (35 s renders in about a minute here).
  3. `--events`.
  4. `audio.py <proj> --bgm <mp3> -12`.

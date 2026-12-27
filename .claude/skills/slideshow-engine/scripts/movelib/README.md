# EARND move library

Our own anatomical exercise clips, so we don't buy a stock library (founder 2026-12-19: "can u do this so i dont pay them?" → "make it look detailed anatomical like theirs", reference movekit.com).
Built from scratch in free Blender. No Higgsfield credits, no AI motion (so no warping), and nothing taken from MoveKit: we looked at one public poster for the style only.

**Look:** a faceless grey mannequin with a lean, muscular build. The working muscles are drawn as individual muscles (each quad head, each hamstring, upper and mid chest, lats, delt heads and so on), with fibre lines and dark seams, in the account's colour: lime #C6FF3D for @earndapp, yellow #FFD60A for Ryo (use `--bg light` for Ryo's white).

## Files

- `build_body.py` builds `body.blend` (run once, about 10 s):
  - MakeHuman body through the MPFB extension (the extension's code is GPL; the characters it makes are CC0). Male, muscle 1.0, plus extra muscle targets.
  - Game-engine rig.
  - The MakeHuman head is hidden and swapped for a sculpted egg head on the head bone, which gives the faceless look.
  - Writes `body_muscles.npz`: a 2048² UV mask per muscle (weight + fibre stripes), made by `muscles.py`.
- `muscles.py`: the muscle map. Each muscle is a surface centreline taken from the rig bones plus a facing direction and a half-width.
  - `build()` rasterises the UV layout and writes the masks.
  - `paint(names)` makes the glow texture (R glow, G fibre, B seams).
  - Group names: quads, hamstrings, glutes, calves, biceps, triceps, forearms, chest, back, shoulders, core.
- `anim.py <exercise> <out_dir> [--stills] [--res 75] [--samples 20] [--accent HEX] [--bg dark|light]` animates one rep and renders a PNG sequence, or 4 stills.
  - Each exercise is a function that builds its machine from primitives and returns its tempo, the muscles to light, the camera and `pose(a, frame)`, where `a` = 0 at the start of the range and 1 at the end.
  - Limbs are 2-bone IK onto empties. Props (bar, dumbbells, roller) are placed from the real palm and ankle positions every frame.
- `look.py`: turntable look test of the body.

## Setup (once per machine)

```
curl -sL -o mpfb.zip "<extensions.blender.org mpfb 2.0.18 archive_url>"
blender --background --factory-startup --command extension install-file -r user_default --enable mpfb.zip
blender --background --python build_body.py -- /path/body.blend
```

## Render

1. Run `anim.py ... --stills` first and look at the 4 frames: start, mid-down, bottom, mid-up.
2. Then the full render. At 810×1012, 20 samples, it takes about 11 s a frame on this 4-core container, so about 20 min for a 3 s rep.
3. Encode with `ffmpeg -framerate 30 -i f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 out.mp4`.

Clips loop: one rep that starts and ends at the same pose.

## Exercises so far

| id | muscles lit | machine |
|---|---|---|
| seated-leg-curl | hamstrings, gastrocs | seat + backrest, thigh pad above the knees, roller behind the lower calves, lever on the knee axis |
| lat-pulldown | lats, biceps, rear delt, rhomboids | tower + top pulley, cable, wide bar, thigh roller |
| incline-db-press | upper chest, front delt, triceps (lateral head) | 30° incline bench (torso -58°), dumbbells |
| incline-machine-press | upper + mid chest, front delt, triceps | plate-loaded incline press (torso -38°): levers on a pivot above/behind the head, so the handles travel a real arc; plates on horns; front 3/4 camera like the MoveKit reference (2026-12-27) |

## Adding an exercise

Write a function like the ones in `anim.py`:
1. Build the machine with `box()` and `cyl()`.
2. Seat the hips with `place_torso(seat, lean)`.
3. Set the foot and hand targets and poles per frame.
4. Place props from `palm(s)`.
5. Return the tempo, glow, camera and grip.

Check the stills against a real photo of the machine (house rule: every pose is checked against a reference image of that machine, and the frame check runs on every clip).

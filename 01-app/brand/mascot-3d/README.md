# @earndapp 3D mascot (founder 27 Dec: "ivory one")

MoveKit-style faceless anatomical figure in our colours: matte ivory body, black shorts, bare feet, the working muscle in lime #C6FF3D, flat #0B0C0D background, soft studio light + white rim. Made with Higgsfield (Seedream 5.5 stills, Kling 3.0 pro motion), our own figure, nothing from MoveKit.

- `preview-A-ivory.png`: the picked look (B graphite not used). Higgsfield job 3a366dc7… = the look reference for every new still.
- `chest-press-start.png`: start frame (job fb371649…), form-checked: low-pivot seated chest press, handles beside the chest, back flat. `chest-press-start-rejected-pecdeck.png` failed (machine was a pec deck).
- `chest-press-loop.mp4`: 5 s, 1080×1920, 24 fps, one rep out and back, start frame = end frame (diff < 1/255), duplicate last frame dropped so it repeats seamlessly. 12.5 credits.
- Recipe for the next exercise: still from the look reference (1 credit, form check against a real photo of that machine) → Kling 3.0 pro 5 s, start_image = end_image = that still (12.5) → frame check at 4 fps → trim the last frame.

**Look update (founder 27 Dec, "can we do anything bout that glow?"):** the working muscle is **matte lime paint, no glow / bloom / light spill** (Nano Banana 3 edit of each still, ~0.75 credits, prompt: "keep everything identical… change ONLY the X: painted solid matte lime #C6FF3D like a coloured anatomy model… NO glow, NO bloom, NO halo"). `stills/` = matte; the glow versions are in `glow-v1/`. The 5 s chest press loop still has the glow; remake it from `chest-press-matte-test.png` when the app tutorials need it (12.5 credits).

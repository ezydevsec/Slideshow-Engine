#!/usr/bin/env python3
"""EARND: a new 9:16 Ryo rule film (Ryo's look via engine/ryo-kit.js).  python3 new_ryo.py <project dir>
Writes index.html only; film.js is written by hand for each rule (no templates of pictures)."""
import sys
from pathlib import Path
p = Path(sys.argv[1]); p.mkdir(parents=True, exist_ok=True)
(p / "index.html").write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>ryo film</title>
<script>window.VK_SIZE = [1080, 1920];</script>
<style>
@font-face{font-family:"VK Inter";src:url("engine/ryo-assets/Inter-Black.otf");font-weight:900}
@font-face{font-family:"VK Inter";src:url("engine/ryo-assets/Inter-Bold.otf");font-weight:700}
@font-face{font-family:"VK Serif";src:url("engine/fonts/NotoSerifSC-VF.ttf");font-weight:200 900}
@font-face{font-family:"VK Sans"; src:url("engine/fonts/NotoSansSC-VF.ttf"); font-weight:100 900}
@font-face{font-family:"VK Latin";src:url("engine/fonts/CormorantGaramond.ttf");font-weight:300 700}
@font-face{font-family:"VK Lora"; src:url("engine/fonts/Lora-Italic.ttf");font-style:italic}
@font-face{font-family:"VK Mono"; src:url("engine/fonts/JetBrainsMono.ttf");font-weight:100 800}
@font-face{font-family:"VK Type"; src:url("engine/fonts/CourierPrime-Regular.ttf")}
html,body{margin:0;background:#000;overflow:hidden}
canvas{display:block;height:100vh;width:56.25vh;margin:auto}
</style></head>
<body><canvas id="stage"></canvas>
<script src="engine/vk.js"></script>
<script src="engine/vk-kit.js"></script>
<script src="engine/ryo-kit.js"></script>
<script src="film.js"></script>
</body></html>
""", encoding="utf-8")
print("index.html ->", p)

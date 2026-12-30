#!/usr/bin/env python3
"""Paint out the generated Nike swooshes (black on Jay's orange tank, white on his black shorts) frame by frame,
and blur the generated phone screen in Sam's lap. in: hf/c1.mp4 -> hf/c1_clean.mp4 (audio copied)."""
import subprocess, numpy as np, cv2, os
D = os.path.dirname(os.path.abspath(__file__)); SRC = f"{D}/hf/c1.mp4"; OUT = f"{D}/hf/c1_clean.mp4"
W, H, FPS = 720, 1280, 24
fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout.strip()
num, den = map(int, fps.split("/")); FPS = num / den
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)); K2 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

K15 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
K7 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
def enclosed(region, max_area, ymin=0):
    r = cv2.morphologyEx(region, cv2.MORPH_CLOSE, K7)
    ff = r.copy(); pad = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff, pad, (0, 0), 255)
    hole = (cv2.bitwise_not(ff) > 0) | ((r > 0) & (region == 0))
    n, lab, st, _ = cv2.connectedComponentsWithStats(hole.astype(np.uint8), 8)
    m = np.zeros_like(region)
    for i in range(1, n):
        if 12 < st[i, cv2.CC_STAT_AREA] < max_area and st[i, cv2.CC_STAT_TOP] > ymin: m[lab == i] = 255
    return cv2.dilate(m, K2, iterations=2)

for i, f in enumerate(fr):
    t = i / FPS
    hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    mask = np.zeros((H, W), np.uint8)
    if t < 13.2:                                    # orange tank + black shorts scenes
        tank = (((h >= 2) & (h <= 15) & (s > 180) & (v > 150)) * 255).astype(np.uint8)
        mask |= enclosed(tank, 900)                         # swoosh on the tank: a hole fully inside the lit tank
        black = ((v < 60) * 255).astype(np.uint8)
        mask |= enclosed(black, 500, ymin=int(0.62 * H))    # swoosh on the shorts (lower body only)
        # dark swoosh on a shaded part of the tank: small dark stroke (black-hat) on tank-coloured cloth, chest height only
        broad = (((h >= 2) & (h <= 15) & (s > 170) & (v > 140)) * 255).astype(np.uint8)
        broad = cv2.morphologyEx(broad, cv2.MORPH_CLOSE, K15)
        bh = cv2.morphologyEx(v, cv2.MORPH_BLACKHAT, K15)
        cand = ((bh > 45) & (broad > 0)).astype(np.uint8) * 255; cand[: int(0.40 * H)] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(cand, 8)
        for j in range(1, n):
            if st[j, cv2.CC_STAT_AREA] < 400: mask[lab == j] = 255
        mask = cv2.dilate(mask, K2, iterations=1)
    if mask.any(): f[:] = cv2.inpaint(f, mask, 6, cv2.INPAINT_TELEA)
    if 9.9 <= t < 13.2:                             # generated phone screen in Sam's lap
        x0, y0, x1, y1 = 270, 960, 510, 1190
        f[y0:y1, x0:x1] = cv2.GaussianBlur(f[y0:y1, x0:x1], (0, 0), 14)

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", fps, "-i", "-", "-i", SRC,
                      "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy", OUT], stdin=subprocess.PIPE)
p.stdin.write(fr.tobytes()); p.stdin.close(); p.wait(); print(OUT, len(fr), FPS)

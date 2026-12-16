"""Founder 2026-12-16: "Cut that example word from every pic from now on."
Strips every "example" tag from a spec before rendering: `"example": true` flags,
overlay `"tag": "example"`, text overlays/lines that are just "example", and " (example)" suffixes."""
import re

_RX = re.compile(r"\s*\(example\)", re.I)


def strip(x):
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            if k == "example":
                continue
            if k == "tag" and isinstance(v, str) and v.strip().lower() == "example":
                continue
            out[k] = strip(v)
        return out
    if isinstance(x, list):
        res = []
        for v in x:
            if isinstance(v, dict) and str(v.get("text", "")).strip().lower() == "example":
                continue
            if isinstance(v, str) and v.strip().lower() in ("example", "(example)"):
                continue
            res.append(strip(v))
        return res
    if isinstance(x, str):
        return _RX.sub("", x)
    return x

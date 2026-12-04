"""Render the short margin notes as handwriting with Ductus (github.com/PrafullJ0shi/ductus).

    DUCTUS_PY=/path/to/python DUCTUS_STYLE=/path/to/private/style python scripts/hand_notes.py

Each note is tried with several seeds and the one with the best OCR check and no failed line is kept.
Output: docs/hand/<key>-light.png and -dark.png (transparent). Only these rendered images are
committed. The style folder (photos of the writing) stays private and is never part of this repo.
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "hand"
INK = {"light": (0x1B, 0x1A, 0x18), "dark": (0xEF, 0xEA, 0xE0)}
NOTES = json.loads((ROOT / "scripts" / "hand_notes.json").read_text())


def attempt(text, seed, base):
    py, style = os.environ["DUCTUS_PY"], os.environ["DUCTUS_STYLE"]
    r = subprocess.run([py, "-m", "ductus.cli", "write", "--text", text, "--style", style, "--look", "profile",
                        "--fast", "--no-pdf", "--ink", "#1B1A18", "--seed", str(seed), "-q", "-o", str(base)],
                       capture_output=True, text=True)
    meta = json.loads([l for l in r.stdout.splitlines() if l.startswith("{")][-1])
    return meta


def render(key, text):
    best = None
    with tempfile.TemporaryDirectory() as td:
        for seed in range(1, 9):
            base = Path(td) / f"{key}{seed}"
            meta = attempt(text, seed, base)
            score = (meta["still_failing"] == 0, meta["ocr_mean_score"])
            print(key, seed, meta["still_failing"], meta["ocr_mean_score"], flush=True)
            if best is None or score > best[0]:
                best = (score, f"{base}.png")
            if score[0] and score[1] >= 0.97:
                break
        g = np.asarray(Image.open(best[1]).convert("L"), dtype=float)
    alpha = np.clip((235 - g) / 140, 0, 1)
    ys, xs = np.where(alpha > 0.08)
    pad = 6
    box = (max(xs.min() - pad, 0), max(ys.min() - pad, 0), xs.max() + pad, ys.max() + pad)
    OUT.mkdir(parents=True, exist_ok=True)
    for mode, rgb in INK.items():
        a = (alpha * 255).astype(np.uint8)
        im = np.zeros(g.shape + (4,), dtype=np.uint8)
        im[..., 0], im[..., 1], im[..., 2], im[..., 3] = rgb[0], rgb[1], rgb[2], a
        out = Image.fromarray(im).crop(box)
        out = out.resize((out.width // 3, out.height // 3), Image.LANCZOS)
        out.save(OUT / f"{key}-{mode}.png", optimize=True)
    print("kept", key, best[0])


if __name__ == "__main__":
    for key, text in NOTES.items():
        if len(sys.argv) > 1 and key not in sys.argv[1:]:
            continue
        render(key, text)

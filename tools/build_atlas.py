#!/usr/bin/env python3
"""Prepare the Gray's Anatomy (1918) plates shown in the README.

    python tools/build_atlas.py

assets/atlas/src/ holds the unmodified Wikimedia Commons scans (public domain).
For every plate in PLATES the script writes a display copy into assets/atlas/:

    ink plates (black line work)   <id>-light.png / <id>-dark.png: the drawing as
                                   dark ink on a light panel / light ink on a dark
                                   panel. The panel is part of the image, so the
                                   plate stays readable whatever theme GitHub or
                                   the OS is set to.
    paper plates (hand-coloured or <id>.png: unchanged colours on white paper in a
                   printed white on black)   rounded frame

plus assets/atlas/sources.json with the figure number, the caption as printed in
1918 and the Commons file page. Cropping the blank margins is the only crop.

GitHub picks the <picture> source from the OS colour scheme, not from its own
theme, which is why the plates never rely on a transparent background.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "assets" / "atlas"
SRC = ATLAS / "src"

BOOK = "Gray, H. Anatomy of the Human Body, 20th ed. Lea & Febiger, Philadelphia, 1918"
CATEGORY = "https://commons.wikimedia.org/wiki/Category:Gray%27s_Anatomy_plates"
PANEL = {
    "light": {"bg": (246, 248, 252), "border": (213, 222, 238), "ink": (27, 31, 35)},
    "dark": {"bg": (11, 19, 38), "border": (29, 41, 69), "ink": (214, 227, 245)},
}
PAD, RADIUS, PAPER_MAX = 16, 12, 640
BOX = (240, 210)  # display box the README layout is built around

# id, scan, kind, figure, caption as printed in 1918, 中文译注, 学科
PLATES = [
    ("fig112", "Gray112.png", "ink", "112",
     "The thorax from in front. (Spalteholz.)", "胸廓（前面观）", "解剖学"),
    ("fig17", "Gray17.png", "ink", "17",
     "Human embryo, length 2 mm. Dorsal view, with the amnion laid open. X 30. (After Graf Spee.)",
     "2 mm 人胚，背面观，羊膜已打开。×30", "胚胎学"),
    ("fig77", "Gray77.png", "ink", "77",
     "Transverse section of body of human fibula, decalcified. X 250.",
     "人腓骨体横断面（脱钙）。×250", "组织学"),
    ("fig73", "Gray73.png", "ink", "73",
     "Transverse section of compact tissue bone. Magnified. (Sharpey.)",
     "骨密质横断面，放大", "组织学"),
    ("fig1132", "Gray1132.png", "ink", "1132",
     "Section of cortex of human kidney.", "人肾皮质切片", "组织学"),
    ("fig376", "Gray376.png", "ink", "376",
     "Diagram of a sarcomere. (After Schäfer.) A. In moderately extended condition. "
     "B. In a contracted condition. k, k. Membranes of Krause. H. Line or plane of Hensen. "
     "S.E. Poriferous sarcous element.",
     "肌节示意图：A 中度舒张，B 收缩", "生理学"),
    ("fig76", "Gray76.png", "ink", "76",
     "Nucleated bone cells and their processes, contained in the bone lacunæ and their canaliculi "
     "respectively. From a section through the vertebra of an adult mouse. (Klein and Noble Smith.)",
     "骨细胞及其突起，分别位于骨陷窝与骨小管内（成年小鼠椎骨切片）", "组织学"),
    ("fig30", "Gray30.png", "paper", "30",
     "Fetus of about eight weeks, enclosed in the amnion. Magnified a little over two diameters. "
     "(Drawn from stereoscopic photographs lent by Prof. A. Thomson, Oxford.)",
     "约八周的胎儿，包于羊膜内", "胚胎学"),
    ("fig1128", "Gray1128.png", "paper", "1128",
     "Scheme of renal tubule and its vascular supply.", "肾小管及其血供示意图", "解剖学"),
    ("fig1111", "Gray1111.png", "paper", "1111",
     "Transverse section of human embryo eight and a half to nine weeks old. (From model by Keibel.)",
     "8.5–9 周人胚横断面（据 Keibel 模型）", "胚胎学"),
    ("fig932", "Gray932.png", "paper", "932",
     "Organ of Corti: The lamina reticularis and subjacent structures. (Schematic.) A. Internal rod "
     "of Corti, with a, its plate. B. External rod (in yellow). C. Tunnel of Corti. D. Membrana "
     "basilaris. E. Inner hair cells. 1, 1’. Internal and external borders of the membrana "
     "reticularis. 2, 2’, 2”. The three rows of circular holes (in blue). 3. First row of phalanges "
     "(in yellow). 4, 4’, 4”. Second, third, and fourth rows of phalanges (in red). 6, 6’, 6”. The "
     "three rows of outer hair cells (in blue). 7, 7’, 7”. Cells of Deiters. 8. Cells of Hensen and "
     "Claudius.",
     "Corti 器：网状板及其下方结构（示意图）", "组织学"),
]


SUPERSAMPLE = 4  # ImageDraw has no anti-aliasing: draw the frame large, then shrink


def frame(size: tuple[int, int], fill: tuple[int, ...], border: tuple[int, ...]) -> Image.Image:
    w, h = size[0] + 2 * PAD + 2, size[1] + 2 * PAD + 2
    s = SUPERSAMPLE
    big = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    ImageDraw.Draw(big).rounded_rectangle((0, 0, w * s - 1, h * s - 1), RADIUS * s, fill, border, width=2 * s)
    return big.resize((w, h), Image.LANCZOS)


def fit(size: tuple[int, int]) -> dict[str, int]:
    scale = min(BOX[0] / size[0], BOX[1] / size[1])
    return {"w": round(size[0] * scale), "h": round(size[1] * scale)}


def save_indexed(canvas: Image.Image, edge: tuple[int, ...], target: Path) -> None:
    """PNG-8 with a hand-built palette: quantised interior, plus one entry per alpha
    level of the rounded edge so the corners stay smooth on any background."""
    arr = np.asarray(canvas).copy()
    alpha = arr[..., 3]
    partial = (alpha > 0) & (alpha < 255)
    alpha[partial] = (alpha[partial] // 43) * 43 + 21  # six alpha steps on the rounded edge
    opaque = Image.fromarray(np.where(alpha[..., None] == 255, arr[..., :3], 0).astype(np.uint8))
    levels = np.unique(alpha[partial])
    quantised = opaque.quantize(colors=256 - len(levels) - 1, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE)
    palette = quantised.getpalette()
    table = [255] * (len(palette) // 3)
    data = np.asarray(quantised).copy()
    for level in levels:
        data[alpha == level] = len(table)
        palette += list(edge)
        table.append(int(level))
    data[alpha == 0] = len(table)
    palette += [0, 0, 0]
    table.append(0)
    indexed = Image.fromarray(data, "P")
    indexed.putpalette(palette)
    indexed.info["transparency"] = bytes(table)
    indexed.save(target, optimize=True)


def build_ink(scan: Path, plate_id: str) -> tuple[list[str], dict[str, int]]:
    gray = np.asarray(Image.open(scan).convert("L"), dtype=np.float32)
    paper, ink = np.percentile(gray, 99.5), np.percentile(gray, 0.5)
    alpha = np.clip((paper - gray) / max(paper - ink, 1), 0, 1)
    alpha[alpha < 0.04] = 0
    rows, cols = np.where(alpha > 0.11)
    alpha = alpha[max(rows.min() - 6, 0):rows.max() + 7, max(cols.min() - 6, 0):cols.max() + 7]
    mask = Image.fromarray((alpha * 255).astype(np.uint8), "L")
    size = (mask.width + 2 * PAD + 2, mask.height + 2 * PAD + 2)
    files = []
    for theme, style in PANEL.items():
        canvas = frame(mask.size, style["bg"] + (255,), style["border"] + (255,))
        canvas.paste(Image.new("RGBA", mask.size, style["ink"] + (255,)), (PAD + 1, PAD + 1), mask)
        target = ATLAS / f"{plate_id}-{theme}.png"
        save_indexed(canvas, style["border"], target)
        files.append(target.name)
    return files, fit(size)


PAPER_EDGE = (208, 215, 222)


def build_paper(scan: Path, plate_id: str) -> tuple[list[str], dict[str, int]]:
    im = Image.open(scan).convert("RGB")
    if im.width > PAPER_MAX:
        im = im.resize((PAPER_MAX, round(im.height * PAPER_MAX / im.width)), Image.LANCZOS)
    canvas = frame(im.size, (255, 255, 255, 255), PAPER_EDGE + (255,))
    canvas.paste(im, (PAD + 1, PAD + 1))
    target = ATLAS / f"{plate_id}.png"
    save_indexed(canvas, PAPER_EDGE, target)
    return [target.name], fit(canvas.size)


BUILDERS = {"ink": build_ink, "paper": build_paper}


def main() -> None:
    ATLAS.mkdir(parents=True, exist_ok=True)
    sources = []
    for plate_id, scan, kind, fig, caption, zh, field in PLATES:
        path = SRC / scan
        if not path.exists():
            raise SystemExit(f"missing scan: {path}")
        files, display = BUILDERS[kind](path, plate_id)
        sources.append({
            "id": plate_id, "figure": fig, "field": field, "caption_1918": caption, "caption_zh": zh,
            "book": BOOK, "license": "Public domain", "category": CATEGORY,
            "commons": f"https://commons.wikimedia.org/wiki/File:{scan}",
            "scan": f"src/{scan}", "files": files, "display": display,
        })
        print(f"{plate_id:9s} fig. {fig:>5}  {kind:5s}  {display['w']:>3}x{display['h']:<3}  "
              f"{', '.join(files)}")
    (ATLAS / "sources.json").write_text(
        json.dumps(sources, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

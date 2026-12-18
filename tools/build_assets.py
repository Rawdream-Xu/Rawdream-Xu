#!/usr/bin/env python3
"""Build the animated SVG assets used by the profile README.

    python tools/build_assets.py

Writes into assets/:

    hero-dark.svg / hero-light.svg             banner: window chrome, connectome, typing line
    card-methodfork-dark.svg / -light.svg      featured project card
    divider-dark.svg / divider-light.svg       animated section divider

Everything is plain SVG + CSS keyframes: no script, no external font, no third
party service. That keeps the assets animating even when GitHub serves them
through its image proxy, and keeps the look identical everywhere.

Without animation support (or with prefers-reduced-motion) every asset falls
back to a readable static state.
"""
from __future__ import annotations

import random
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = (
    "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Cascadia Mono', "
    "'Liberation Mono', 'DejaVu Sans Mono', monospace"
)
SANS = (
    "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, "
    "'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
)

THEMES = {
    "dark": {
        "bg0": "#05080f", "bg1": "#0c1428", "bar": "#0e1730", "border": "#1d2945",
        "text": "#e8eefb", "muted": "#8a9ab8", "faint": "#5a6a8a",
        "cyan": "#22d3ee", "violet": "#a78bfa", "green": "#34d399", "amber": "#fbbf24",
        "grid": "#ffffff", "grid_op": "0.05", "glow": True,
        "title": ("#7dd3fc", "#a78bfa"),
    },
    "light": {
        "bg0": "#ffffff", "bg1": "#edf2fb", "bar": "#f3f6fc", "border": "#d5deee",
        "text": "#0f172a", "muted": "#51627f", "faint": "#8393ae",
        "cyan": "#0891b2", "violet": "#7c3aed", "green": "#059669", "amber": "#d97706",
        "grid": "#0f172a", "grid_op": "0.06", "glow": False,
        "title": ("#0e7490", "#6d28d9"),
    },
}

# typing line: seconds per line, seconds per character, fade-out tail
PER = 3.4
CHAR_DT = 0.045
FADE = 0.3

TAGLINES = [
    "building AI agents for science",
    "expert advice \u2192 testable decisions",
    "Bayesian design: plan the next best test",
    "MCP servers \u00b7 agent skills \u00b7 local-first",
    "single-cell & spatial, one pixel at a time",
    "digital pathology, minus the microscope",
]


def esc(text: str) -> str:
    return escape(text, {'"': "&quot;"})


def pct(seconds: float, total: float) -> float:
    return 100.0 * seconds / total


# --------------------------------------------------------------------------- #
# shared pieces
# --------------------------------------------------------------------------- #

def window_chrome(t: dict, width: int, height: int, css: list[str]) -> list[str]:
    """Gradients, grid and filters shared by the hero and the project card."""
    css.append(
        ".dot{animation:blink 2.4s ease-in-out infinite}"
        "@keyframes blink{0%,100%{opacity:1}50%{opacity:.35}}"
    )
    sheen_color, sheen_op = ("#fff", 0.10) if t["glow"] else (t["cyan"], 0.12)
    return [
        f'<clipPath id="win"><rect width="{width}" height="{height}" rx="18"/></clipPath>',
        '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/>'
        "</linearGradient>",
        f'<radialGradient id="gcyan" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{t["cyan"]}" stop-opacity="{0.20 if t["glow"] else 0.12}"/>'
        f'<stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></radialGradient>',
        f'<radialGradient id="gviolet" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{t["violet"]}" stop-opacity="{0.20 if t["glow"] else 0.10}"/>'
        f'<stop offset="1" stop-color="{t["violet"]}" stop-opacity="0"/></radialGradient>',
        '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{sheen_color}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{sheen_color}" stop-opacity="{sheen_op}"/>'
        f'<stop offset="1" stop-color="{sheen_color}" stop-opacity="0"/></linearGradient>',
        f'<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{t["title"][0]}"/><stop offset="1" stop-color="{t["title"][1]}"/>'
        "</linearGradient>",
        f'<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">'
        f'<path d="M40 0H0V40" fill="none" stroke="{t["grid"]}" '
        f'stroke-opacity="{t["grid_op"]}" stroke-width="1"/></pattern>',
        '<radialGradient id="gmask" cx="66%" cy="48%" r="62%">'
        '<stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>',
        f'<mask id="gm"><rect width="{width}" height="{height}" fill="url(#gmask)"/></mask>',
        '<filter id="glow" x="-20%" y="-60%" width="140%" height="220%">'
        '<feGaussianBlur stdDeviation="9" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
    ]


def window_body(t: dict, width: int, height: int, title: str) -> list[str]:
    """Everything that goes inside the rounded window clip."""
    return [
        f'<rect width="{width}" height="{height}" fill="url(#bg)"/>',
        f'<circle cx="{width - 210}" cy="120" r="300" fill="url(#gcyan)"/>',
        f'<circle cx="{width - 400}" cy="{height - 20}" r="260" fill="url(#gviolet)"/>',
        f'<rect width="{width}" height="{height}" fill="url(#grid)" mask="url(#gm)"/>',
        f'<rect width="{width}" height="46" fill="{t["bar"]}"/>',
        f'<path d="M0 46.5H{width}" stroke="{t["border"]}" stroke-width="1"/>',
        '<circle cx="28" cy="23" r="6" fill="#ff5f57"/>',
        '<circle cx="50" cy="23" r="6" fill="#febc2e"/>',
        '<circle cx="72" cy="23" r="6" fill="#28c840"/>',
        f'<text x="{width / 2:.0f}" y="29" text-anchor="middle" font-family="{MONO}" '
        f'font-size="14" fill="{t["faint"]}">{esc(title)}</text>',
    ]


def chips(t: dict, x: int, y: int, labels: list[str], size: int = 14) -> list[str]:
    """Row of outlined monospace chips."""
    out = []
    cursor = x
    height = size + 14
    for label in labels:
        w = round(len(label) * size * 0.6) + 22
        out.append(
            f'<rect x="{cursor}" y="{y}" width="{w}" height="{height}" rx="6" fill="none" '
            f'stroke="{t["border"]}" stroke-width="1"/>'
        )
        out.append(
            f'<text x="{cursor + w / 2:.1f}" y="{y + size + 4}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="{size}" fill="{t["muted"]}">{esc(label)}</text>'
        )
        cursor += w + 10
    return out


def typing_block(t: dict, x: int, y: int, size: int, css: list[str]) -> list[str]:
    """Prompt + cycled taglines typed character by character, with a block cursor."""
    cw = size * 0.6
    total = len(TAGLINES) * PER
    out = [
        f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{t["green"]}">&gt;</text>'
    ]
    # static fallback: first line fully shown, cursor parked after it
    css.append(
        ".ln{opacity:0}.l0{opacity:1}"
        ".ch{fill-opacity:0}.l0 .ch{fill-opacity:1}"
        f".l0 .cur{{transform:translateX({len(TAGLINES[0]) * cw:.2f}px)}}"
        f".cur rect{{animation:blink 1.1s steps(1) infinite}}"
        "@media (prefers-reduced-motion:reduce){"
        ".ln,.ch,.cur,.cur rect,.halo,.flow,.sheen,.dot,.pulse{animation:none!important}}"
    )
    for k, line in enumerate(TAGLINES):
        start = k * PER
        end = start + PER - FADE
        if k == 0:
            css.append(
                f"@keyframes w{k}{{0%,{pct(end, total):.4f}%{{opacity:1}}"
                f"{pct(start + PER, total):.4f}%,100%{{opacity:0}}}}"
            )
        else:
            css.append(
                f"@keyframes w{k}{{0%,{pct(start, total) - 0.0005:.4f}%{{opacity:0}}"
                f"{pct(start, total):.4f}%,{pct(end, total):.4f}%{{opacity:1}}"
                f"{pct(start + PER, total):.4f}%,100%{{opacity:0}}}}"
            )
        css.append(f".l{k}{{animation:w{k} {total:.2f}s linear infinite}}")

        spans = []
        for i, ch in enumerate(line):
            on = start + (i + 1) * CHAR_DT
            name = f"c{k}_{i}"
            css.append(
                f"@keyframes {name}{{0%,{max(pct(on, total) - 0.0005, 0):.4f}%{{fill-opacity:0}}"
                f"{pct(on, total):.4f}%,100%{{fill-opacity:1}}}}"
            )
            spans.append(
                f'<tspan class="ch" style="animation:{name} {total:.2f}s linear infinite">'
                f'{"&#160;" if ch == " " else esc(ch)}</tspan>'
            )

        stops = "".join(
            f"{pct(start + i * CHAR_DT, total):.4f}%{{transform:translateX({i * cw:.2f}px)}}"
            for i in range(len(line) + 1)
        )
        css.append(f"@keyframes u{k}{{{stops}}}")
        css.append(f".u{k}{{animation:u{k} {total:.2f}s step-end infinite}}")

        out.append(
            f'<g class="ln l{k}"><g class="cur u{k}">'
            f'<rect x="{x + size * 1.05:.1f}" y="{y - size * 0.82:.1f}" width="{size * 0.5:.1f}" '
            f'height="{size * 1.05:.1f}" fill="{t["cyan"]}"/></g>'
            f'<text x="{x + size * 1.05:.1f}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'fill="{t["text"]}" textLength="{len(line) * cw:.1f}" lengthAdjust="spacing">'
            f'{"".join(spans)}</text></g>'
        )
    return out


def connectome(t: dict, seed: int, box: tuple[int, int, int, int], css: list[str]) -> tuple[list[str], int, int]:
    """A small animated node graph: pulsing halos and dashes flowing along edges."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = box
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    pts: list[tuple[float, float]] = []
    while len(pts) < 17:
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 > 1:
            continue
        if all((x - px) ** 2 + (y - py) ** 2 > 56 ** 2 for px, py in pts):
            pts.append((x, y))

    edges: set[tuple[int, int]] = set()
    for i, (x, y) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)
        for j in near[1 : 1 + rng.choice([2, 2, 3])]:
            edges.add((min(i, j), max(i, j)))
    edges = set(sorted(edges))

    accents = [t["cyan"], t["violet"], t["green"]]
    css.append(
        ".flow{stroke-dasharray:5 11;animation:flow 2.6s linear infinite}"
        "@keyframes flow{to{stroke-dashoffset:-32}}"
        ".halo{transform-box:fill-box;transform-origin:center;animation:halo 4.2s ease-in-out infinite}"
        "@keyframes halo{0%,100%{opacity:.10;transform:scale(.7)}50%{opacity:.34;transform:scale(1.3)}}"
    )
    out = []
    for n, (i, j) in enumerate(sorted(edges)):
        (ax, ay), (bx, by) = pts[i], pts[j]
        col = accents[n % 3]
        if n % 2:
            ax, ay, bx, by = bx, by, ax, ay
        out.append(
            f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" '
            'stroke-opacity="0.2" stroke-width="1"/>'
        )
        out.append(
            f'<line class="flow" x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
            f'stroke="{col}" stroke-opacity="0.75" stroke-width="1.6" '
            f'style="animation-duration:{2.0 + (n % 5) * 0.35:.2f}s;animation-delay:-{(n * 0.37) % 2.6:.2f}s"/>'
        )
    for n, (x, y) in enumerate(pts):
        col = accents[n % 3]
        r = rng.choice([3.5, 4.5, 5.5, 7.0])
        out.append(
            f'<circle class="halo" cx="{x:.1f}" cy="{y:.1f}" r="{r * 2.8:.1f}" fill="{col}" '
            f'opacity="0.18" style="animation-delay:-{(n * 0.53) % 4.2:.2f}s"/>'
        )
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
        out.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 0.36:.1f}" fill="{t["bg0"]}" opacity="0.85"/>'
        )
    return out, len(pts), len(edges)


def sheen(width: int, height: int, css: list[str]) -> list[str]:
    css.append(
        ".sheen{animation:sheen 7.5s ease-in-out infinite}"
        f"@keyframes sheen{{0%,62%{{transform:translateX(0)}}100%{{transform:translateX({width + 420}px)}}}}"
    )
    return [
        f'<g transform="skewX(-18)"><rect class="sheen" x="-260" y="0" width="200" '
        f'height="{height}" fill="url(#sheen)"/></g>'
    ]


def svg_doc(t: dict, width: int, height: int, title: str, css: list[str], defs: list[str],
            body: list[str]) -> str:
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{esc(title)}">',
            f"<title>{esc(title)}</title>",
            "<defs>",
            "<style>",
            "\n".join(css),
            "</style>",
            *defs,
            "</defs>",
            f'<g clip-path="url(#win)">',
            *body,
            "</g>",
            f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="18" '
            f'fill="none" stroke="{t["border"]}"/>',
            "</svg>",
            "",
        ]
    )


# --------------------------------------------------------------------------- #
# hero
# --------------------------------------------------------------------------- #

def build_hero(name: str) -> str:
    t = THEMES[name]
    width, height = 1200, 400
    css: list[str] = []
    defs = window_chrome(t, width, height, css)
    body = window_body(t, width, height, "guanghua@rawdream: ~/profile")
    graph, nodes, edges = connectome(t, 7, (760, 74, 1150, 356), css)
    body += graph

    glow = ' filter="url(#glow)"' if t["glow"] else ""
    body += [
        f'<circle class="dot" cx="70" cy="87" r="5" fill="{t["green"]}"/>',
        f'<text x="86" y="92" font-family="{MONO}" font-size="15" letter-spacing="1.2" '
        f'fill="{t["muted"]}">ONLINE \u00b7 GUANGZHOU, CN \u00b7 SOUTHERN MEDICAL UNIVERSITY</text>',
        f'<text x="62" y="176" font-family="{MONO}" font-size="76" font-weight="700" '
        f'fill="url(#tg)"{glow}>Guanghua_Xu</text>',
        f'<text x="64" y="218" font-family="{MONO}" font-size="21" fill="{t["muted"]}">@Rawdream-Xu</text>',
        f'<text x="64" y="262" font-family="{SANS}" font-size="23" fill="{t["text"]}">'
        f'AI for Science <tspan fill="{t["cyan"]}">\u00b7</tspan> Agentic Research '
        f'<tspan fill="{t["cyan"]}">\u00b7</tspan> BioAI</text>',
    ]
    body += typing_block(t, 64, 312, 23, css)
    body += chips(t, 64, 334, ["MCP", "Agent Skills", "Bayesian Design", "Local-first"])
    body += [
        f'<text x="1150" y="382" text-anchor="end" font-family="{MONO}" font-size="13" '
        f'fill="{t["faint"]}">// {nodes} nodes \u00b7 {edges} edges \u00b7 1 human</text>'
    ]
    body += sheen(width, height, css)
    return svg_doc(t, width, height, "Guanghua_Xu \u2014 AI for Science", css, defs, body)


# --------------------------------------------------------------------------- #
# featured project card
# --------------------------------------------------------------------------- #

def build_card(name: str) -> str:
    t = THEMES[name]
    width, height = 1200, 330
    css: list[str] = []
    title = "methodfork \u2014 ~/projects/featured"
    defs = window_chrome(t, width, height, css)
    body = window_body(t, width, height, title)

    css.append(
        ".path{stroke-dasharray:7 9;animation:path 1.5s linear infinite}"
        "@keyframes path{to{stroke-dashoffset:-32}}"
        ".pulse{transform-box:fill-box;transform-origin:center;animation:halo 2.6s ease-in-out infinite}"
        "@keyframes halo{0%,100%{opacity:.12;transform:scale(.75)}50%{opacity:.4;transform:scale(1.35)}}"
    )

    # what-if tree: one highlighted route = the most informative next test
    root = (790, 188)
    mids = [(928, 108), (928, 188), (928, 268)]
    leaves = [(1066, 78), (1066, 138), (1066, 188), (1066, 238), (1066, 298)]
    tree = [
        ("M", 0, 0), ("M", 0, 1), ("M", 0, 2),
        ("L", 0, 0), ("L", 0, 1), ("L", 1, 2), ("L", 1, 3), ("L", 2, 4), ("L", 2, 3),
    ]
    chosen = {("M", 0, 1), ("L", 1, 3)}
    for kind, a, b in tree:
        (ax, ay) = root if kind == "M" else mids[a]
        (bx, by) = mids[b] if kind == "M" else leaves[b]
        hot = (kind, a, b) in chosen
        col = t["green"] if hot else t["violet"]
        body.append(
            f'<path d="M{ax} {ay}C{ax + 70} {ay} {bx - 70} {by} {bx} {by}" fill="none" '
            f'stroke="{col}" stroke-opacity="{0.9 if hot else 0.28}" stroke-width="{2.2 if hot else 1}"/>'
        )
        if hot:
            body.append(
                f'<path class="path" d="M{ax} {ay}C{ax + 70} {ay} {bx - 70} {by} {bx} {by}" '
                f'fill="none" stroke="{t["text"]}" stroke-opacity="0.85" stroke-width="2.2"/>'
            )

    body.append(
        f'<circle class="pulse" cx="{root[0]}" cy="{root[1]}" r="30" fill="{t["cyan"]}" opacity="0.2"/>'
        f'<circle cx="{root[0]}" cy="{root[1]}" r="19" fill="{t["cyan"]}"/>'
        f'<text x="{root[0]}" y="{root[1] + 6}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="18" font-weight="700" fill="{t["bg0"]}">?</text>'
    )
    for n, (x, y) in enumerate(mids):
        hot = n == 1
        col = t["green"] if hot else t["violet"]
        body.append(
            f'<circle class="pulse" cx="{x}" cy="{y}" r="24" fill="{col}" opacity="0.2" '
            f'style="animation-delay:-{n * 0.7:.1f}s"/>'
            f'<circle cx="{x}" cy="{y}" r="15" fill="{col}"/>'
            f'<text x="{x}" y="{y + 4}" text-anchor="middle" font-family="{MONO}" font-size="11" '
            f'font-weight="700" fill="{t["bg0"]}">H{n + 1}</text>'
        )
    for n, (x, y) in enumerate(leaves):
        hot = n == 3
        body.append(
            f'<circle cx="{x}" cy="{y}" r="{7 if hot else 5}" fill="{t["green"] if hot else t["faint"]}"/>'
        )
    body += [
        f'<text x="{root[0]}" y="{root[1] - 40}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="13" fill="{t["muted"]}">evidence</text>',
        f'<text x="{leaves[3][0] + 14}" y="{leaves[3][1] + 4}" font-family="{MONO}" font-size="13" '
        f'fill="{t["green"]}">next test</text>',
        f'<text x="1140" y="318" text-anchor="end" font-family="{MONO}" font-size="13" '
        f'fill="{t["faint"]}">// pick the test with the highest information gain</text>',
    ]

    glow = ' filter="url(#glow)"' if t["glow"] else ""
    body += [
        f'<text x="58" y="90" font-family="{MONO}" font-size="14" letter-spacing="3" '
        f'fill="{t["cyan"]}">FEATURED PROJECT</text>',
        f'<text x="56" y="150" font-family="{MONO}" font-size="54" font-weight="700" '
        f'fill="url(#tg)"{glow}>methodfork</text>',
        f'<text x="58" y="192" font-family="{SANS}" font-size="22" fill="{t["text"]}">'
        "Turn expert advice into a testable decision.</text>",
        f'<text x="58" y="224" font-family="{SANS}" font-size="19" fill="{t["muted"]}">'
        "\u628a\u4e13\u5bb6\u5efa\u8bae\u53d8\u6210\u53ef\u68c0\u9a8c\u7684\u51b3\u7b56\u3002</text>",
    ]
    body += chips(t, 58, 244, ["Offline Web App", "CLI", "MCP Server", "Agent Skill"])
    body += [
        f'<text x="58" y="306" font-family="{MONO}" font-size="16" fill="{t["cyan"]}">'
        "\u25b6 live demo \u2192 rawdream-xu.github.io/methodfork</text>"
    ]
    body += sheen(width, height, css)
    return svg_doc(t, width, height, "methodfork \u2014 turn expert advice into a testable decision",
                   css, defs, body)


# --------------------------------------------------------------------------- #
# divider
# --------------------------------------------------------------------------- #

def build_divider(name: str) -> str:
    t = THEMES[name]
    width, height = 1200, 26
    css = [
        ".run{animation:run 6s cubic-bezier(.45,0,.55,1) infinite}"
        f"@keyframes run{{0%{{transform:translateX(0);opacity:0}}"
        f"8%{{opacity:1}}92%{{opacity:1}}100%{{transform:translateX({width}px);opacity:0}}}}"
        "@media (prefers-reduced-motion:reduce){.run{animation:none!important}}"
    ]
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="section divider">',
            "<defs><style>", *css, "</style>",
            '<linearGradient id="ln" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0"/>'
            f'<stop offset="0.5" stop-color="{t["violet"]}" stop-opacity="0.75"/>'
            f'<stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></linearGradient>',
            '<radialGradient id="hd" cx="50%" cy="50%" r="50%">'
            f'<stop offset="0" stop-color="{t["cyan"]}" stop-opacity="0.9"/>'
            f'<stop offset="1" stop-color="{t["cyan"]}" stop-opacity="0"/></radialGradient>',
            "</defs>",
            f'<rect x="0" y="12" width="{width}" height="1.5" fill="url(#ln)"/>',
            f'<rect x="599" y="9" width="2" height="8" fill="{t["violet"]}" opacity="0.8"/>',
            f'<g class="run"><circle cx="0" cy="12.75" r="9" fill="url(#hd)"/>'
            f'<circle cx="0" cy="12.75" r="2.6" fill="{t["text"]}"/></g>',
            "</svg>",
            "",
        ]
    )


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for name in THEMES:
        for filename, svg in (
            (f"hero-{name}.svg", build_hero(name)),
            (f"card-methodfork-{name}.svg", build_card(name)),
            (f"divider-{name}.svg", build_divider(name)),
        ):
            (ASSETS / filename).write_text(svg, encoding="utf-8")
            print(f"{filename:32s} {len(svg) / 1024:6.1f} KB")


if __name__ == "__main__":
    main()

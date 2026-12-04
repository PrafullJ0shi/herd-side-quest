"""The one diagram: how the ten repositories connect into Herd. Hand-laid editorial SVG, drawn with
the diagram-design rules (right angles only, masks with a gap, 4 px grid, accent on two nodes)."""

SLUG = "herd-connections"
W, H = 960, 520
Y0 = 64

CSS = """
.dg { --d-paper: var(--paper); --d-box: var(--paper-2); --d-ink: var(--ink); --d-muted: var(--muted); --d-accent: var(--accent); --d-tint: var(--accent-tint); }
.dg .mask { fill: var(--paper); }
.dg .box { fill: var(--paper-2); stroke: var(--muted); stroke-width: 1; }
.dg .focal { fill: var(--accent-tint); stroke: var(--accent); stroke-width: 1.5; }
.dg .nm { fill: var(--ink); font: 600 13px/1 'IBM Plex Sans', system-ui, sans-serif; }
.dg .sb { fill: var(--muted); font: 400 11px/1 'IBM Plex Sans', system-ui, sans-serif; }
.dg .al { fill: var(--muted); font: 500 11px/1 'IBM Plex Sans', system-ui, sans-serif; letter-spacing: .06em; }
.dg .ln { fill: none; stroke: var(--muted); stroke-width: 1.2; }
.dg .ln.opt { stroke-dasharray: 4 3; stroke-width: 1; }
.dg .mk { fill: var(--muted); }
"""


def node(x, y, w, h, name, subs, focal=False):
    cls = "focal" if focal else "box"
    cx = x + w // 2
    out = [f'<rect class="mask" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>',
           f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>']
    n = 1 + len(subs)
    top = y + (h - (16 * n + 4)) // 2 + 14
    out.append(f'<text class="nm" x="{cx}" y="{top}" text-anchor="middle">{name}</text>')
    for i, s in enumerate(subs):
        out.append(f'<text class="sb" x="{cx}" y="{top + 18 + 16 * i}" text-anchor="middle">{s}</text>')
    return "\n".join(out)


def label(cx, y, text, w):
    """Mask 14 tall; its bottom edge sits at least 6 px from the connector stroke."""
    return (f'<rect class="mask" x="{cx - w // 2}" y="{y}" width="{w}" height="14" rx="2"/>\n'
            f'<text class="al" x="{cx}" y="{y + 11}" text-anchor="middle">{text}</text>')


def svg():
    p = []
    p.append(f'<svg class="dg" viewBox="0 {Y0} {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
             f'aria-labelledby="{SLUG}-title {SLUG}-desc">')
    p.append(f'<title id="{SLUG}-title">How the ten repositories connect into Herd</title>')
    p.append(f'<desc id="{SLUG}-desc">Leader Graph, Copy-Lag Lab and Skill Half-Life offer weight files to Herd of Top Traders; '
             f'Herd feeds Crowd Crack, three fill studies and the Perps Sentiment Meter; Herd and the sentiment meter send calls to Blind Test Arena.</desc>')
    p.append('<defs><marker id="dg-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
             '<polygon class="mk" points="0 0, 8 3, 0 6"/></marker></defs>')
    p.append(f'<rect x="0" y="{Y0}" width="{W}" height="{H}" fill="none"/>')
    # arrows first
    for y in (144, 240, 336):
        p.append(f'<line class="ln opt" x1="240" y1="{y}" x2="360" y2="{y}" marker-end="url(#dg-arrow)"/>')
    for y in (144, 240, 336):
        p.append(f'<line class="ln" x1="600" y1="{y}" x2="704" y2="{y}" marker-end="url(#dg-arrow)"/>')
    p.append('<line class="ln" x1="480" y1="384" x2="480" y2="440" marker-end="url(#dg-arrow)"/>')
    p.append('<path class="ln" d="M812,372 V468 Q812,476 804,476 H600" marker-end="url(#dg-arrow)"/>')
    # labels (masks sit 6 to 10 px off the stroke)
    for y in (144, 240, 336):
        p.append(label(300, y - 24, "WEIGHTS", 68))
        p.append(label(652, y - 24, {144: "LEAN", 240: "FILLS", 336: "METER"}[y], 52))
    p.append(label(532, 404, "HERD CALLS", 88))
    p.append(label(704, 452, "MOOD CALLS", 88))
    # nodes
    p.append(node(40, 108, 200, 72, "Leader Graph", ["who enters first,", "who follows"]))
    p.append(node(40, 204, 200, 72, "Copy-Lag Lab", ["edge left after", "a delay"]))
    p.append(node(40, 300, 200, 72, "Skill Half-Life", ["how long a good", "record lasts"]))
    p.append(node(360, 96, 240, 288, "Herd of Top Traders",
                  ["1,906 real traders", "of 1,871,953 addresses", "meter and live feed"], focal=True))
    p.append(node(704, 108, 216, 72, "Crowd Crack", ["crowded-trade state", "file Herd can read"]))
    p.append(node(704, 204, 216, 72, "Three fill studies", ["Trader Fingerprint, Sweep Radar,", "Capitulation Clock"]))
    p.append(node(704, 300, 216, 72, "Perps Sentiment Meter", ["needle from -100 to +100"]))
    p.append(node(360, 440, 240, 72, "Blind Test Arena", ["hash-locked calls,", "graded after costs"], focal=True))
    # legend strip
    p.append('<line class="ln" x1="40" y1="560" x2="80" y2="560" marker-end="url(#dg-arrow)"/>')
    p.append('<text class="sb" x="92" y="564">reads or feeds</text>')
    p.append('<line class="ln opt" x1="248" y1="560" x2="288" y2="560" marker-end="url(#dg-arrow)"/>')
    p.append('<text class="sb" x="300" y="564">file offered to Herd, not adopted</text>')
    p.append('<rect class="focal" x="560" y="552" width="16" height="16" rx="2"/>')
    p.append('<text class="sb" x="588" y="564">base and proof layer</text>')
    p.append('</svg>')
    return "\n".join(p)


def standalone(font_css):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>How the ten repositories connect into Herd</title>
<style>
{font_css}
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
:root {{ --paper:#F6F2EA; --paper-2:#EDE7DA; --ink:#1B1A18; --muted:#5D5A53; --rule:#D2CBBC; --accent:#A3123A; --accent-tint:#F2E0E0; }}
@media (prefers-color-scheme: dark) {{ :root {{ --paper:#141311; --paper-2:#1E1C19; --ink:#EFEAE0; --muted:#A9A398; --rule:#3A3731; --accent:#E2486E; --accent-tint:#3A1D26; }} }}
body {{ background: var(--paper); color: var(--ink); font: 400 17px/1.55 'Source Serif 4', Georgia, serif; padding: 40px 24px; }}
.frame {{ max-width: 1024px; margin: 0 auto; }}
.eyebrow {{ font: 500 11px/1 'IBM Plex Sans', system-ui, sans-serif; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); margin-bottom: 8px; }}
h1 {{ font: 600 24px/1.2 'Source Serif 4', Georgia, serif; margin-bottom: 24px; }}
.diagram-container {{ width: 100%; overflow-x: auto; }}
svg {{ width: 100%; min-width: {W}px; display: block; }}
@media print {{ .diagram-container {{ overflow-x: visible; }} svg {{ min-width: 0; }} }}
{CSS}
</style>
</head>
<body>
<div class="frame">
<p class="eyebrow">Architecture · Side Quest of Herd</p>
<h1>How the ten repositories connect into Herd</h1>
<div class="diagram-container">
{svg()}
</div>
</div>
</body>
</html>
"""

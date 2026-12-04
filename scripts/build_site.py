"""Build docs/ (the GitHub Pages site) from content.py and diagram.py. Static HTML and CSS, one small
script for the optional live strip. Run: python scripts/build_site.py"""
import html
import re
from pathlib import Path

import content as C
import diagram as D

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
SITE = "https://prafullj0shi.github.io/herd-side-quest/"
REPO = "https://github.com/PrafullJ0shi/herd-side-quest"
PROFILE = "https://github.com/PrafullJ0shi"
HERD_METER = "https://prafullj0shi.github.io/herd-of-top-traders/data/meter.json"
LOCAL = Path("/workspace")
e = html.escape

FONT_CSS = """@font-face{font-family:'Source Serif 4';font-weight:400;font-style:normal;font-display:swap;src:url(%(p)sfonts/SourceSerif4-Regular.woff2) format('woff2')}
@font-face{font-family:'Source Serif 4';font-weight:400;font-style:italic;font-display:swap;src:url(%(p)sfonts/SourceSerif4-Italic.woff2) format('woff2')}
@font-face{font-family:'Source Serif 4';font-weight:600;font-style:normal;font-display:swap;src:url(%(p)sfonts/SourceSerif4-SemiBold.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Sans';font-weight:400;font-style:normal;font-display:swap;src:url(%(p)sfonts/IBMPlexSans-Regular.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Sans';font-weight:500;font-style:normal;font-display:swap;src:url(%(p)sfonts/IBMPlexSans-Medium.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Sans';font-weight:600;font-style:normal;font-display:swap;src:url(%(p)sfonts/IBMPlexSans-SemiBold.woff2) format('woff2')}"""

CSS = """
/* Side Quest of Herd. Tokens and scales are fixed in DESIGN.md. */
*,*::before,*::after{box-sizing:border-box}
:root{
  --paper:#F6F2EA;--paper-2:#EDE7DA;--ink:#1B1A18;--muted:#5D5A53;--rule:#D2CBBC;--accent:#A3123A;--accent-tint:#F2E0E0;
  --t-11:11px;--t-13:13px;--t-17:17px;--t-24:24px;--t-32:32px;--t-40:40px;
  --s-4:4px;--s-8:8px;--s-16:16px;--s-24:24px;--s-40:40px;--s-64:64px;
  --serif:'Source Serif 4',Georgia,'Times New Roman',serif;
  --sans:'IBM Plex Sans',system-ui,-apple-system,'Segoe UI',sans-serif;
  color-scheme:light dark;
}
@media (prefers-color-scheme:dark){:root{--paper:#141311;--paper-2:#1E1C19;--ink:#EFEAE0;--muted:#A9A398;--rule:#3A3731;--accent:#E2486E;--accent-tint:#3A1D26}}
html{background:var(--paper);-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 var(--t-17)/1.55 var(--serif)}
a{color:var(--accent);text-underline-offset:3px;text-decoration-thickness:1px}
a:hover{text-decoration-thickness:2px}
a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.skip{position:absolute;left:-999px}.skip:focus{left:var(--s-16);top:var(--s-16);background:var(--paper);padding:var(--s-8);z-index:9}
.col{width:min(40rem,calc(100% - 2*var(--s-16)));margin-inline:auto}
.wide{width:min(64rem,calc(100% - 2*var(--s-16)));margin-inline:auto}
header.top{border-bottom:1px solid var(--rule);font:500 var(--t-13)/1 var(--sans)}
header.top .wide{display:flex;flex-wrap:wrap;gap:var(--s-8) var(--s-24);align-items:baseline;padding:var(--s-16) 0}
header.top .brand{font:600 var(--t-13)/1 var(--sans);color:var(--ink);text-decoration:none;margin-right:auto}
header.top a{color:var(--muted);text-decoration:none}
header.top a:hover{color:var(--accent);text-decoration:underline}
main{padding-bottom:var(--s-64)}
h1,h2,h3{font-family:var(--serif);font-weight:600;margin:0;letter-spacing:-.005em}
h1{font-size:var(--t-40);line-height:1.1;margin:var(--s-64) 0 var(--s-24)}
h2{font-size:var(--t-24);line-height:1.2;margin:var(--s-64) 0 var(--s-16)}
h3{font-size:var(--t-17);line-height:1.3;margin:var(--s-24) 0 var(--s-8)}
@media (max-width:640px){h1{font-size:var(--t-32);margin-top:var(--s-40)}h2{margin-top:var(--s-40)}}
p{margin:0 0 var(--s-16)}
code{font-family:var(--sans);font-size:.92em;background:var(--paper-2);padding:0 var(--s-4)}
.eyebrow{font:500 var(--t-11)/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:var(--s-64) 0 0}
.eyebrow+h1{margin-top:var(--s-8)}
.lede{font-size:var(--t-17);line-height:1.55}
ul,ol{margin:0 0 var(--s-16);padding-left:var(--s-24)}
li{margin-bottom:var(--s-8)}
.small,.cap{font:400 var(--t-13)/1.5 var(--sans);color:var(--muted)}
.cap{margin:var(--s-8) 0 var(--s-24)}
.label{font:500 var(--t-11)/1 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.rule{border:0;border-top:1px solid var(--rule);margin:var(--s-40) 0}
.verdict{border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);padding:var(--s-16) 0;margin:0 0 var(--s-24)}
.verdict .label{display:block;margin-bottom:var(--s-8)}
.verdict p{margin:0;font-weight:600}
/* tables */
.tw{overflow-x:auto;margin:0 0 var(--s-8)}
table{border-collapse:collapse;width:100%;font:400 var(--t-13)/1.45 var(--sans);font-variant-numeric:tabular-nums}
caption{text-align:left;color:var(--muted);padding:0 0 var(--s-8);caption-side:top}
th{font:500 var(--t-11)/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;text-align:left;color:var(--muted);background:var(--paper-2);padding:var(--s-8);border-top:1px solid var(--ink);border-bottom:1px solid var(--rule)}
td{padding:var(--s-8);border-bottom:1px solid var(--rule);vertical-align:top}
tbody tr:last-child td{border-bottom:1px solid var(--ink)}
td.n{width:32px;color:var(--muted)}
td strong{font-weight:600}
.vd{font-weight:600;white-space:nowrap}
.vd.soft{font-weight:500;color:var(--muted)}
.kv th{width:42%}
.kv td:first-child{width:42%;color:var(--muted)}
@media (max-width:640px){
  table.stack thead{position:absolute;left:-999px}
  table.stack caption{display:block;width:100%}
  table.stack,table.stack tbody,table.stack tr,table.stack td{display:block;width:100%}
  table.stack tr{border-top:1px solid var(--ink);padding:var(--s-8) 0 var(--s-16)}
  table.stack td{border:0;padding:var(--s-4) 0}
  table.stack tbody tr:last-child td{border-bottom:0}
  table.stack td::before{content:attr(data-l);display:block;font:500 var(--t-11)/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
  table.stack td.n{width:100%}
  .kv td:first-child{width:100%;padding-bottom:0}
  .kv tr{display:block;border-bottom:1px solid var(--rule);padding:var(--s-8) 0}
  .kv td{display:block;border:0;padding:var(--s-4) 0}
  .kv tbody tr:last-child td{border-bottom:0}
  .kv thead{position:absolute;left:-999px}
}
/* handwritten margin note */
.hand{margin:0 0 var(--s-24)}
.hand img{display:block;height:auto;width:min(280px,80%)}
/* live strip */
.live{border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);padding:var(--s-16) 0;margin:0 0 var(--s-8)}
.live .label{display:block;margin-bottom:var(--s-8)}
.live table{margin:var(--s-8) 0}
#live-out p{margin:0}
/* diagram */
.fig{margin:0 0 var(--s-8)}
.dgw{overflow-x:auto;border-top:1px solid var(--ink);border-bottom:1px solid var(--rule);background:var(--paper)}
.dgw svg{display:block;width:100%;min-width:960px;height:auto}
dl.words{font:400 var(--t-13)/1.5 var(--sans);margin:0 0 var(--s-24)}
dl.words dt{font-weight:600;margin-top:var(--s-8);color:var(--ink)}
dl.words dd{margin:0;color:var(--muted)}
/* project nav */
.pn{display:flex;justify-content:space-between;gap:var(--s-16);border-top:1px solid var(--rule);padding-top:var(--s-16);margin-top:var(--s-40);font:500 var(--t-13)/1.4 var(--sans)}
.pn a{text-decoration:none}
.pn a:hover{text-decoration:underline}
.links{list-style:none;padding:0;font:400 var(--t-13)/1.5 var(--sans)}
.links li{padding:var(--s-8) 0;border-bottom:1px solid var(--rule);margin:0}
.links li:first-child{border-top:1px solid var(--ink)}
.links span{color:var(--muted);display:inline-block;min-width:8rem}
footer{border-top:1px solid var(--ink);font:400 var(--t-13)/1.5 var(--sans);color:var(--muted)}
footer .wide{padding:var(--s-24) 0 var(--s-40);display:grid;grid-template-columns:1.4fr 1fr;gap:var(--s-16) var(--s-40)}
footer p{margin:0 0 var(--s-8)}
footer strong{color:var(--ink)}
@media (max-width:640px){footer .wide{grid-template-columns:1fr}}
@media print{header.top,.pn{display:none}.dgw{overflow:visible}.dgw svg{min-width:0}}
""" + D.CSS


def pic(key, alt):
    return (f'<figure class="hand"><picture><source media="(prefers-color-scheme: dark)" srcset="hand/{key}-dark.png">'
            f'<img src="hand/{key}-light.png" alt="{e(alt)}" loading="lazy"></picture></figure>')


def head(title, desc, path=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/SourceSerif4-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wide">
<a class="brand" href="index.html">Side Quest of Herd</a>
<a href="index.html#table">All ten</a>
<a href="index.html#connect">How they connect</a>
<a href="{REPO}">GitHub</a>
</div></header>
<main id="main">
"""


def foot():
    return f"""</main>
<footer><div class="wide">
<div>
<p><strong>Research, not advice.</strong> Nothing on this site is a recommendation to buy or sell anything. It reads public data only and places no orders.</p>
<p>Ten repositories by <a href="{PROFILE}">Prafull Joshi</a>. MIT licence. Handwriting is rendered with <a href="https://github.com/PrafullJ0shi/ductus">Ductus</a>, not typed.</p>
</div>
<div>
<p><a href="{REPO}">Source of this site on GitHub</a></p>
<p><a href="{PROFILE}">All repositories</a></p>
<p>Figures read from each README on 4 Dec 2026.</p>
</div>
</div></footer>
</body>
</html>
"""


def vclass(v):
    return "vd soft" if v == "no verdict yet" else "vd"


def vtext(v):
    return v.upper() if False else v.capitalize()


def home():
    P = C.PROJECTS
    counts = {k: sum(1 for p in P if p["verdict"][0] == k) for k in ("no edge", "no edge claimed", "no verdict yet")}
    add = len(P) - 1
    rows = []
    for i, p in enumerate(P):
        links = f'<a href="{p["slug"]}.html">Page</a> · <a href="{p["repo"]}">Repo</a>'
        if p["live"]:
            links += f' · <a href="{p["live"]}">Live</a>'
        rows.append(
            f'<tr><td class="n" data-l="No.">{i + 1}</td>'
            f'<td data-l="Project"><strong><a href="{p["slug"]}.html">{e(p["name"])}</a></strong></td>'
            f'<td data-l="Question">{e(p["short_q"])}</td>'
            f'<td data-l="Headline result">{e(p["table_headline"])}</td>'
            f'<td data-l="Verdict" class="{vclass(p["verdict"][0])}">{e(vtext(p["verdict"][0]))}</td>'
            f'<td data-l="Links">{links}</td></tr>')
    words = "\n".join(f'<dt>{e(p["name"])}</dt><dd>{e(p["connect"])}</dd>' for p in P)
    body = head("Side Quest of Herd: ten perps research repositories",
                "Ten preregistered tests of whether Hyperliquid's top traders can be copied, with the real numbers and the honest verdicts. Research, not advice.")
    body += f"""
<div class="col">
<p class="eyebrow">Personal research project · Hyperliquid perpetuals</p>
<h1>Side Quest of Herd</h1>
<p class="lede">Herd of Top Traders finds the few real traders among 1,871,953 Hyperliquid addresses. This side quest adds {add} projects that each ask one narrow question about those traders or their wallets, and this site puts all ten in one place with the numbers each README gives.</p>
<p>Every project writes its test down before the results exist. Where a list or a rule is chosen on early data, it is hashed with SHA-256 and pushed to GitHub before the test window is read. The answers are mostly no: {counts["no edge"]} say no edge, {counts["no edge claimed"]} claim no edge and describe wallets instead, and {counts["no verdict yet"]} has no verdict yet.</p>
{pic("negatives", "Mostly honest negatives.")}
<h2 id="rules">Rules every project keeps</h2>
<ul>
<li><strong>Written first.</strong> A <code>PREREGISTRATION.md</code> (or a preregistration file in the Herd docs) states the question, the pass rule and the costs before any result is read.</li>
<li><strong>Public data only.</strong> No keys, no wallet connection, no orders, ever.</li>
<li><strong>Wallets by short address.</strong> First 6 and last 4 characters.</li>
<li><strong>Negative results stay.</strong> A failed test is written up in the same words and the same place as a passed one.</li>
<li><strong>Not advice.</strong> No project here claims a profit.</li>
</ul>
<h3>What a verdict means</h3>
<p><strong>No edge</strong>: the preregistered rule did not pass. <strong>No edge claimed</strong>: the repo reports a finding about wallets (who they are, how long a record lasts) and makes no profit claim. <strong>No verdict yet</strong>: the sample is too small to say.</p>
<p>The few things that did pass describe wallets and do not predict profit. A wallet's trading style identifies it among 100 candidates 53.5% of the time (Trader Fingerprint). Leaders get followed (Leader Graph, p 0.0002), yet copying one a minute late still loses. Lost-charm and one-hit-wonder flags predict later failure better than a random flag (Skill Half-Life).</p>

<h2 id="live-herd">Live from Herd</h2>
</div>
<div class="col">
<div class="live" id="live" data-src="{HERD_METER}">
<span class="label">Herd meter, read in your browser from the Herd site</span>
<div id="live-out"><p class="small">This strip needs JavaScript to read the Herd site's public data file. Without it, open the <a href="https://prafullj0shi.github.io/herd-of-top-traders/">Herd live page</a>.</p></div>
</div>
<p class="cap">Source: <a href="{HERD_METER}">data/meter.json</a> on the Herd site. Paper and untested, not advice. If the file cannot be fetched this strip says so; it never shows a stored reading.</p>
</div>

<div class="wide">
<h2 id="table">The ten projects</h2>
<div class="tw"><table class="stack">
<caption>One row per repository. Each headline is copied from the repository's README (read 4 Dec 2026).</caption>
<thead><tr><th>No.</th><th>Project</th><th>Question</th><th>Headline result</th><th>Verdict</th><th>Links</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></div>
</div>

<div class="wide">
<h2 id="connect">How they connect into Herd</h2>
<figure class="fig">
<div class="dgw">
{D.svg()}
</div>
<figcaption class="cap">Figure 1. Arrows point from the repo that produces a file to the repo that reads it. Leader Graph, Copy-Lag Lab and Skill Half-Life each write a weight file for Herd, shown dashed because Herd does not use any of them yet. Crowd Crack, the three fill studies and the sentiment meter read what Herd collects. Blind Test Arena grades calls from the Herd meter and the sentiment meter, and has inboxes for Crowd Crack and Copy-Lag Lab. The same facts in words are below; the diagram scrolls sideways on a phone.</figcaption>
</figure>
<dl class="words">
{words}
</dl>
<p class="cap"><a href="figures/connections.html">Open the diagram on its own page</a></p>
</div>

<div class="col">
<h2 id="limits">What none of it shows</h2>
<ul>
<li>Most tests use one 30-day window of public fills (19 Oct to 17 Nov 2026) and one market regime.</li>
<li>Costs are assumptions of 10 to 15 bps for a round trip, not measured fills. Funding, depth and real latency are mostly ignored.</li>
<li>Nothing was traded with money. There is no forward verdict yet: Blind Test Arena needs 30 independent blind calls in a cell, and Herd's edge v6 is a forward test with its first read on 15 Jan 2027.</li>
<li>Some locks are retrospective: the data already existed, so the lock proves the order of work inside a repo, not a live test.</li>
</ul>
{pic("first", "Written down first.")}
<p class="small">Each project page repeats its own limits.</p>
</div>
"""
    body += foot()
    body = body.replace('</body>', '<script src="live.js" defer></script>\n</body>')
    return body


def project(i):
    P = C.PROJECTS
    p = P[i]
    prev = P[i - 1] if i > 0 else None
    nxt = P[i + 1] if i < len(P) - 1 else None
    local = LOCAL / p["slug"]
    body = head(f'{p["name"]}: Side Quest of Herd', p["question"], p["slug"] + ".html")
    method = "\n".join(f"<li>{e(m)}</li>" for m in p["method"])
    nums = "\n".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in p["numbers"])
    cannot = "\n".join(f"<li>{e(m)}</li>" for m in p["cannot"])
    links = [("Repository", p["repo"]), ("README", p["repo"] + "/blob/main/README.md")]
    if (local / "PREREGISTRATION.md").exists():
        links.append(("Preregistration", p["repo"] + "/blob/main/PREREGISTRATION.md"))
    if p["live"]:
        links.append(("Live page", p["live"]))
    for k, v in p["extra"]:
        links.append((k, v))
    lis = "\n".join(f'<li><span>{e(k)}</span><a href="{v}">{e(v.replace("https://", ""))}</a></li>' for k, v in links)
    live_note = "" if p["live"] else '<p class="small">This repository has no live page. The README, results folder and figures are on GitHub.</p>'
    note = pic(*p["note"]) if p["note"] else ""
    pn = '<nav class="pn" aria-label="Projects">'
    pn += f'<a href="{prev["slug"]}.html">&larr; {e(prev["name"])}</a>' if prev else '<a href="index.html">&larr; All ten</a>'
    pn += f'<a href="{nxt["slug"]}.html">{e(nxt["name"])} &rarr;</a>' if nxt else '<a href="index.html">All ten &rarr;</a>'
    pn += "</nav>"
    body += f"""
<div class="col">
<p class="eyebrow">{e(p["role"]) if i == 0 else e(p["role"]) + " of " + str(len(P) - 1)}</p>
<h1>{e(p["name"])}</h1>
<div class="verdict"><span class="label">Verdict</span><p>{e(p["verdict"][1])}</p></div>

<h2>Question</h2>
<p>{e(p["question"])}</p>

<h2>Method</h2>
<ol>
{method}
</ol>

<h2>Headline result</h2>
<p>{e(p["headline"])}</p>
</div>
<div class="col">
<div class="tw"><table class="kv">
<caption>Numbers copied from the repository README (read 4 Dec 2026).</caption>
<thead><tr><th>Measure</th><th>Value</th></tr></thead>
<tbody>
{nums}
</tbody></table></div>
<p class="cap">{e(p["numbers_note"])}</p>
</div>
<div class="col">
{note}
<h2>What it cannot show</h2>
<ul>
{cannot}
</ul>

<h2>Where it connects</h2>
<p>{e(p["connect"])} See the <a href="index.html#connect">diagram on the home page</a>.</p>

<h2>Links</h2>
<ul class="links">
{lis}
</ul>
{live_note}
{pn}
</div>
"""
    body += foot()
    return body


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "style.css").write_text(FONT_CSS % {"p": ""} + CSS)
    (OUT / "index.html").write_text(home())
    for i, p in enumerate(C.PROJECTS):
        (OUT / f'{p["slug"]}.html').write_text(project(i))
    (OUT / "figures").mkdir(exist_ok=True)
    (OUT / "figures" / "connections.html").write_text(D.standalone(FONT_CSS % {"p": "../"}))
    (OUT / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#F6F2EA"/>'
        '<rect x="4" y="4" width="24" height="24" fill="none" stroke="#1B1A18" stroke-width="2"/>'
        '<circle cx="16" cy="16" r="5" fill="#A3123A"/></svg>')
    (OUT / "404.html").write_text(head("Not found: Side Quest of Herd", "Page not found.") +
        '<div class="col"><h1>Page not found</h1><p>That page does not exist. Go to the <a href="index.html">home page</a>.</p></div>' + foot())
    (OUT / ".nojekyll").write_text("")
    print("built", len(list(OUT.glob("*.html"))), "pages")


if __name__ == "__main__":
    main()

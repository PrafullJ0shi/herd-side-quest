<p align="center"><a href="https://prafullj0shi.github.io/herd-side-quest/"><img src="docs/banner.png" alt="Side Quest of Herd: ten projects, each a preregistered test of whether top traders can be copied" width="100%"></a></p>

<p align="center">
  <a href="https://prafullj0shi.github.io/herd-side-quest/"><img alt="Live site" src="https://img.shields.io/badge/site-live-A3123A"></a>
  <img alt="Ten repositories" src="https://img.shields.io/badge/repositories-10-1B1A18">
  <img alt="Edge shown: none" src="https://img.shields.io/badge/edge-none%20shown-5D5A53">
  <img alt="Data: public only" src="https://img.shields.io/badge/data-public%20only-5D5A53">
  <a href="LICENSE"><img alt="Licence: MIT" src="https://img.shields.io/badge/license-MIT-5D5A53"></a>
</p>

# Side Quest of Herd

One static site that presents my ten Hyperliquid perps research repositories in one place: [Herd of Top Traders](https://github.com/PrafullJ0shi/herd-of-top-traders) and the nine projects built next to it. Each project asks one narrow question about top traders or their wallets, writes the test down before looking at results, and reports what it found. Most answers are no.

**Live site:** https://prafullj0shi.github.io/herd-side-quest/

It reads public data only. No keys, no wallet connection, no orders. Wallets appear by short address. Nothing here is advice.

## What is on the site

| Page | What it holds |
| --- | --- |
| [Home](https://prafullj0shi.github.io/herd-side-quest/) | What the side quest is, the rules every project keeps, a live strip from the Herd meter, a table of all ten projects with verdicts, a diagram of how they connect into Herd, and what none of it shows |
| One page per repository | Question, method, headline result with the README's own numbers, verdict, limits, links to the repo and to its live page where one exists |
| [Diagram on its own page](https://prafullj0shi.github.io/herd-side-quest/figures/connections.html) | The connection diagram as a single self-contained HTML file |

| Repository | Verdict |
| --- | --- |
| [Herd of Top Traders](https://github.com/PrafullJ0shi/herd-of-top-traders) | No edge (0 of 15 completed tests) |
| [Perps Sentiment Meter](https://github.com/PrafullJ0shi/perps-sentiment-meter) | No edge (0 of 18 combinations passed) |
| [Blind Test Arena](https://github.com/PrafullJ0shi/blind-test-arena) | No verdict yet |
| [Trader Fingerprint](https://github.com/PrafullJ0shi/trader-fingerprint) | No edge claimed (identifies wallets, says nothing about profit) |
| [Leader Graph](https://github.com/PrafullJ0shi/leader-graph) | No edge (leaders get followed, copying does not pay) |
| [Sweep Radar](https://github.com/PrafullJ0shi/sweep-radar) | No edge after costs |
| [Capitulation Clock](https://github.com/PrafullJ0shi/capitulation-clock) | No edge in the main cell |
| [Skill Half-Life](https://github.com/PrafullJ0shi/skill-half-life) | No edge claimed (faint signal, no profit claim) |
| [Copy-Lag Lab](https://github.com/PrafullJ0shi/copy-lag-lab) | No edge (no copyable group) |
| [Crowd Crack](https://github.com/PrafullJ0shi/crowd-crack) | No edge in the backtest, live detector untested |

Every number on the site is copied from the README or results file of the repository it describes (read 4 Dec 2026). Nothing is computed or rounded up on the site.

## Design

The look is written first in [DESIGN.md](DESIGN.md): a Tufte and NASA technical-report sheet, Source Serif 4 and IBM Plex Sans, one accent colour, a fixed type and spacing scale, light and dark through the system setting, no shadows, glows, gradients or emoji. The one diagram is hand-laid editorial SVG that follows the diagram-design rules.

The handwritten margin notes are rendered with [Ductus](https://github.com/PrafullJ0shi/ductus) in my own hand. Only the finished images are in `docs/hand/`. The photos and style profile they came from are private and are not in this repository.

## Live strip

The home page reads `data/meter.json` from the Herd site in the browser and prints the label, score and build time it finds. If the file cannot be fetched, the strip says so. It never shows a stored reading.

## Build

```bash
python3 scripts/build_site.py      # writes docs/ from scripts/content.py and scripts/diagram.py
python3 -m http.server -d docs     # preview at http://localhost:8000
```

`scripts/hand_notes.py` renders the margin notes and needs a local Ductus install and a private style folder, so it is not part of the normal build. GitHub Pages serves the `docs/` folder of `main`.

## Files

| Path | What it is |
| --- | --- |
| `DESIGN.md` | The look, written before any page |
| `scripts/content.py` | All words and numbers, one place |
| `scripts/diagram.py` | The connection diagram |
| `scripts/build_site.py` | Builds `docs/` |
| `docs/` | The published site |

MIT licence. See [LICENSE](LICENSE).

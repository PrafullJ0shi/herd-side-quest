# Design

Side Quest of Herd is one static site that presents ten perps research repositories in one place. This file is the look. It was written before any page, and every page and figure follows it.

## Direction

A technical report that happens to be public. Think Tufte's plain sheet and a NASA technical memo: a narrow column of serif text, thin rules, numbers in a tabular sans, no ornament. A reader should see in ten seconds which projects exist and what each found, and in two minutes how they connect and how much to trust them (mostly: not much, and the pages say so).

This is my personal research look, the same family as Herd of Top Traders, the sentiment meter and Blind Test Arena. It is not the college "My Style Format".

Rules the whole site keeps:

1. One accent colour. Everything else is ink, grey or paper.
2. Two typefaces only.
3. A fixed type scale and a fixed spacing scale (below). No other sizes or gaps.
4. No shadows, glows, gradients, emoji, rounded cards, card grids or taglines.
5. Every number on a page is copied from the README or the results file of the repo it describes, and the page says which. Nothing is invented, rounded up or typed from memory.
6. A negative result is written in plain words and given the same weight as a positive one. A verdict is one of: no edge, no edge claimed, no verdict yet.
7. Wallets appear by short address only.
8. Handwritten margin notes are the only decoration. They are rendered with Ductus in my own hand, say something a reader needs (a warning, a caveat, a pointer), and are images, never fonts. At most one per section. The photos and style profile they came from are private and are not in this repository.
9. Nothing hides in a hover. Every fact is in the default view and the pages read without JavaScript, except the live strip, which is optional and says so when it cannot load.

## Colour

| Token | Light | Dark | Job |
| --- | --- | --- | --- |
| `paper` | `#F6F2EA` | `#141311` | Page ground |
| `paper-2` | `#EDE7DA` | `#1E1C19` | Table header band, node fill |
| `ink` | `#1B1A18` | `#EFEAE0` | Text, data marks |
| `muted` | `#5D5A53` | `#A9A398` | Secondary text, axes, connectors |
| `rule` | `#D2CBBC` | `#3A3731` | Hairlines |
| `accent` | `#A3123A` | `#E2486E` | Links, the focal node of a figure |
| `accent-tint` | `#F2E0E0` | `#3A1D26` | Fill of a focal node |

Dark follows the system setting (`prefers-color-scheme`). There is no toggle. Verdicts are told apart by words and position, never by a second colour, so every page reads in greyscale. Text on paper is at least 4.5:1.

## Type

| Role | Family | Weight | Size |
| --- | --- | --- | --- |
| Title | Source Serif 4 | 600 | 40 px (32 px under 640 px) |
| Section | Source Serif 4 | 600 | 24 px |
| Lead | Source Serif 4 | 400 | 17 px, line height 1.55 |
| Body | Source Serif 4 | 400 | 17 px, line height 1.55 |
| Table, caption, figure labels | IBM Plex Sans (tabular figures) | 400/500/600 | 13 px |
| Small label | IBM Plex Sans | 500 | 11 px, letter spacing .06em, upper case |

The scale is 11, 13, 17, 24, 32, 40. Nothing else is used. Both families are SIL Open Font License and are served from `docs/fonts/` with safe fallbacks. Inter, Roboto and Space Grotesk are not used. Numbers use tabular figures.

## Spacing

An 8 px base. Allowed steps: 4, 8, 16, 24, 40, 64. Hairlines are 1 px. The reading column is 40rem. Tables and the diagram may be wider than the column, up to 64rem.

## Figures

- The one diagram follows the diagram-design rules: editorial inline SVG, accent on one or two elements, no shadows, at most nine nodes, right-angle connectors only, a mask behind every connector label with a visible gap to the stroke, a 4 px structural grid, a legend as a strip under the figure. It works in light and dark through the same tokens. Under 960 px it scrolls inside its own wrapper instead of shrinking, and the summary table underneath carries the same facts in words.
- The diagram has a text equivalent: the summary table and each project page.

## Pages

`index.html` is the home page. Order: what this is and the rules every test follows; the live strip; the ten projects in one table with verdicts; how they connect; what none of it shows. Then one page per repository, all with the same order: question, method, headline result, verdict, what it cannot show, links. The page for a repository uses only the numbers in that repository's README.

## Live strip

On the home page, a small strip reads the Herd meter from the public data of the Herd site (`data/meter.json` on GitHub Pages) in the browser, and prints the label, score and build time it finds. If the file cannot be fetched, the strip says so and links to the live page. It never shows a stored or made-up reading.

## Wording

Plain sentences. No em dashes. No claim of an edge. No slang, no swearing, no emoji. "Nothing here is advice" in the footer and on the home page. Where the repos disagree on a figure (the Herd README is rebuilt on every publish), the page gives the date the figure was read.

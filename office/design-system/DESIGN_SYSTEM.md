# The site's design system

Adopted in the site-wide redesign of December 2026. Jacob, 30 Nov 2026: Start here was "extremely unsightly and
messy"; he chose direction A (a grouped portfolio with cover cards), asked for it site-wide, and asked for the
colours to change ("this colour makes me tired") using the best sites as a benchmark.

Code: tokens in `assets/css/extended/00-tokens.css`; the scale, labels and components in
`assets/css/extended/zz-system.css` (named to load last); the card in `layouts/partials/work_card.html`; the record
in numbers in `layouts/partials/record_tally.html`.

## Why it exists (the diagnosis, in one paragraph)
The pages grew one block at a time, each answering a reader's comment, and every review read sentences, not pages.
By 30 Nov 2026 the stylesheets held 50 different font sizes; a project was listed four different ways (Start here,
Projects, Lessons, the record); every block carried a small uppercase label; and Start here had been fitted to one
phone screen by shrinking all of it. A page reads fast when one thing leads and the rest is grouped, not when
everything is small.

## Colour: three jobs, one token each
| Job | Token | Light | Use |
|---|---|---|---|
| Identity | `--navy` | #1f3a5f | The masthead band only (both themes). |
| Action | `--accent` | #1d5c9c | Links, buttons, focus. Rare on any screen. |
| Grouping | `--tint` | #f3f6fa | A cool near-white well behind a grouped block (the published miss, panels). |

Ground and ink: `--paper` #ffffff, `--ink` #0f1d2e (17.0:1), `--ink-2` #33475c (9.6:1), `--ink-3` #55667a (5.9:1;
5.4:1 on `--tint`), `--line` #cfd7e1 (hairlines, decorative). Greys are tinted toward the navy, never warm.
Data colours are not brand colours: the pillar glyph is ink (no red); the covers' last ridge is `--cover-red`.

Benchmarks, read live on 30 Nov 2026 (computed colours): Anthropic (#faf9f5 page, #141413 ink), OpenAI (#ffffff,
#000000), Stripe (white, navy ink #061b31, slate #50617a, one vivid accent), Google DeepMind (#ffffff, #121317 ink,
#f8f9fc tinted wells), Our World in Data (white, navy text). Every one reads on white or near-white with hue-tinted
ink and spends colour on a few jobs. The old page (#f6f3ec) was about 10 per cent darker than white and yellow.

## Type: six sizes
| Token | Size | Face | For |
|---|---|---|---|
| `--fs-display` | 34 to 46px | Newsreader 600 | Page titles |
| `--fs-h2` | 22 to 26px | Newsreader 600 | Section headings, sentence case |
| `--fs-h3` | 19px | Newsreader 400/600 | Card titles, sub-heads |
| `--fs-lead` | 19 to 22px | Newsreader 400 | Standfirsts |
| `--fs-body` | 18px | Newsreader 400 | Reading text on landing pages |
| `--fs-meta` | 14px | Inter 400 | Method, score, dates, labels |

Newsreader for anything read; Inter for anything scanned (labels, numbers, navigation). Only the 400 and 600 files
ship. No uppercase or tracked labels anywhere (hallmark rule 9 and impeccable's craft floor both ban the small
capital label above a heading; the words were already typed in sentence case).

## Components
- **Work card** (`work_card.html`): cover, title, then method, score, facts. The whole card is the link; the title
  underlines on hover. Used on Start here, Projects and Lessons. A page with no cover shows none.
- **The record in numbers** (`record_tally.html`): the total large, four results with their pillar glyphs, one bar in
  the same order. Read from `content/scorecard.md`; the build stops if the parts do not add up.
- **Groups and rows** (`group.html`, `row.html` shortcodes): sections of a landing page; two side by side on a
  desktop, one column on a phone.
- **Page button** (`page-button.html`): a link to another page, labelled with that page's own title.

## Layout
- Landing pages (Start here, the record, Projects, Lessons) carry the class `landing`: a 1040px frame on a desktop,
  prose inside it kept to 68 characters a line. Reading pages keep the 660px measure.
- Spacing has two speeds: tight inside a group (8 to 16px), generous between groups (48 to 64px); more space above a
  heading than below it.

## The page check (before any layout or public-page change is shown to Jacob)
1. Screenshot the changed pages at 375px and 1280px, light and dark (`checker_tools/page_shots.py` in the WEBSITE
   folder; `THEME=dark` for dark).
2. Squint test: can you name the first, second and third thing on the first screen? If every block weighs the same,
   it fails.
3. Count: no new font size outside the six tokens; no uppercase label; no new colour outside the tokens above.
4. Contrast: text 4.5:1 or more against its own background (computed, not by eye).
5. Words: titles, numbers and sentences match the live pages unless Jacob approved a change.

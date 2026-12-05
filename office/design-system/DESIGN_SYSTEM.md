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

Digits in tables and strips: the figures 0 to 9 come from JetBrains Mono (`--font-figures`, a unicode-range face
over Inter), Jacob's choice B of 12 Nov 2026 (`office/type-lab/DESIGN_NOTE.md`). It is part of this system, not an
exception: fixed-width digits line up in columns. Added 1 Dec 2026; the first version of this file left it out.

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

## Where the source stands, and the ratchet
The rendered pages follow this system because `zz-system.css` loads last. The older rules are still in the
stylesheets underneath. At the redesign's merge (29f208a, 1 Dec 2026), outside the tokens: 58 font-size values,
66 colours, 7 uppercase rules (in `custom.css`, `open.css`, `ichart.css`: article strips and charts), counted by
`scripts/design_ratchet.py`. The check runs on every pull request (`lint.yml`, job `design`) and fails on any new
value; `office/design-system/BASELINE.json` holds what exists. A pull request that removes old values lowers the
baseline with `--update`, so the counts only go down. Raising it needs Jacob's approval named in the pull request.

After the layout pull request of 4 Dec 2026 (Jacob's six look choices of 2 Dec, L1 to L6): 54 font-size values,
66 colours, 6 uppercase rules. It removed 47 selectors that matched nothing on any built page in either theme and
whose class no template, content file or script names; `open.css` held nothing else and was deleted.

Seen on the live site on 1 Dec 2026 and changed by that pull request: the home page's phone margin (14px, now the
landing pages' 28px; the home page takes the landing frame, its words kept to the 660px measure); the record
table's figures on a phone (13.44px, now `--fs-meta`); "13 min read" breaking in the three-column grid (now a
no-break span); the tally bar's "failed" segment (the page colour, now `--ink-3` with a diagonal hatch); reading
text in PaperMod's #1f1f1f (now `--ink`, light theme); Projects on a phone (4,680px for 12 projects, now a list
without covers, 3,218px); the two Lessons notes dated 26 Nov (now ordered by a stated rule, front-matter `weight`
on a date tie).

## The page check (before any layout or public-page change is shown to Jacob)
1. Screenshot the changed pages at 375px and 1280px, light and dark (`checker_tools/page_shots.py` in the WEBSITE
   folder; `THEME=dark` for dark).
2. Squint test: can you name the first, second and third thing on the first screen? If every block weighs the same,
   it fails.
3. Count: no new font size outside the six tokens; no uppercase label; no new colour outside the tokens above.
4. Contrast: text 4.5:1 or more against its own background (computed, not by eye).
5. Words: titles, numbers and sentences match the live pages unless Jacob approved a change.
6. The ratchet passes (`python scripts/design_ratchet.py`), and the counts in the pull request are not higher.
7. Whoever shows Jacob the change has looked at the first-screen pictures themselves and says in one line what
   leads, what follows, and what they changed after looking. A pass from a script is not a look.

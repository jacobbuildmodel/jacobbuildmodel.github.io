# The anti-slop standard and the idea list

28 December 2026. `DESIGN_SYSTEM.md` says which colours, sizes and parts exist. This file says how to tell when a page
starts to look like every other AI-made page, and what to build so it never does. Outside pages were read as text on
that day, not seen rendered.

## 0. What was wrong with this standard, and what changed (28 December 2026, later the same day)

Three attacks: Fable wrote what makes the site forgettable before reading this file, then read it; four of the ideas were built; and
a second Fable attacked the drafts from pictures alone.

**The main fault.** Nearly every limit read "today 0" on a site a stranger would still forget. The limits measure tidiness.
They stop a page looking careless; they cannot make it worth remembering. So the review below now starts with memory, and
an idea is kept only on a reader test, never on a count.

| Where | What was wrong | Now |
|---|---|---|
| Section 2, limit 17 | Called the pillar "the best thing on the site" and let it off every size limit as an icon. On Home it was 5 by 12px: held could not be told from failed | A pillar is a data mark. 6 by 20px or more in a row that says its result in words, 16 by 32px where it is a link |
| Limit 8 | Banned a small label above a heading and claimed 0, while "The question:" stands above every project title | Allowed by name. Where a title is sealed, it is the only plain sentence on the first screen, so make it larger, not fewer |
| Limit 9 | Counted a title's letters | Length stays for new titles; the test is that a reader can repeat the finding after one look |
| Limit 10 | Covered new pages only, so the longest paragraph on the site was exempt twice: old, and sealed | Covers every page. Sealed wording is never cut; it is laid out as a form, so the result can be read from the filled-in words |
| Limit 15 | Asked where a picture came from, not what is in it. The COE quota picture passed with a sun, grey blocks and a cartoon man | Every object in a picture carries a number or names a thing in the finding |
| Limit 18 | Weighed pages uncompressed, so the corrections log failed for admitting one more error | Weighs pages as GitHub sends them, against 200 KB (pull requests 114 and 120). Heaviest page: 165 KB |
| Idea 2 | Put sealed words in the tinted well that notes, quotations and the flats banner already use | Uses the seal slip's mark, reserved for sealed words. The paragraph prints plain and tints the words the data filled in only on a tap: marked all the time, 13 of them read as 13 links |
| Idea 3 | Placed the board under the record, but let it mix promises with news | Promises only, one line each, above the pictures. At three lines each it pushed the first finding off two screens |
| Idea 5 | Planned to use `verdict.html`, which these pages do not use | `bet.html`, reading each result from the scorecard |
| Idea 6 | Judged by height (under 3,000px) | Judged by whether a reader finds a project faster. Newest first, with no theme headings: grouped by theme, the numbers ran 01, 02, 03, 05 and looked broken |

## 1. The five-minute review, before any layout pull request

0. **Say tomorrow's sentence.** What would a stranger repeat tomorrow from this screen? If it is a colour or a car, start again.

1. **Cover the name.** Could this first screen belong to another site? If yes, it is not finished.
2. **Name the reason.** For each new visual element, say which piece of evidence it carries. No answer means delete it.
3. **One thing leads.** Say the first, second and third thing a reader sees. If they weigh the same, start again.
4. **Run the counts.** `python scripts/design_ratchet.py` for the source, then `python tools/design_limits.py --root <built site>`
   for what a reader gets. Counts may fall, never rise.
5. **Look at it** at 390px in light and dark, and once on paper.

Rules alone do not stop slop: a ban on one tired look pushes the next page towards another. Only things no other site
could have will do it. Here those are the seals, the pillars and the place.

## 2. The idea behind the design

**One sentence: a void deck is where a block does its business in the open, so the site should work like its notice board and its tables, and never look like a drawing of a block.**

What the real place gives, with sources:

- **Columns define the space** ([NLB Infopedia](https://eresources.nlb.gov.sg/infopedia/articles/SIP_2015-01-27_191959.html)). Keep the pillar as the one counting unit, drawn large enough that its five states differ (section 0).
- **Bare white-washed walls and cement floors** were the norm up to the 1980s ([NHB e-book, p. 5](https://roots.gov.sg/-/media//Roots/Images/resources/e-books/nhb_ebook_void_decks)). White paper, ink, no ornament is true to the place.
- **Letterboxes and chess tables** (1970s and 1980s, same page): numbered doors and a grid. Use them for the project index and for tables.
- **Polling stations since the 1980 general election** (NLB). Sealed paper, counted in public, is this site's method. This is the strongest link.
- **The notice board** is framed and glazed, and its header names who keeps it ([National Archives, Bedok North, 1986](https://www.nas.gov.sg/archivesonline/photographs/record-details/4327f349-1162-11e3-83d5-0050568939ad)). A sign on common property needs the town council's written permission and can be ordered down ([Model By-laws 2026](https://sktc.sg/pdf/Town-Councils-(Model-By-laws)-Rules-2026.pdf), 16 and 20). A posting date or an approval stamp was not verified, so nothing is built on either.
- **Letterbox numbers** run in order without repeats, with room left so that a new unit moves no other ([SingPost guidelines](https://www.singpost.com/dam/files/documents/2026-07/letterbox_specifications_guidelines-v20091002.pdf), 2.7 and 2.12). The directory's numbers work the same way.
- **Painted block numbers** tell near-identical buildings apart from far off. Projects are not identical, so large numerals were considered and dropped.

Cliches to refuse: block skylines, kopi cups, the Merlion, dragon playgrounds, Singlish labels, a red and white palette, nostalgia pastels, a cartoon uncle. Kontinentalist, the Singapore data studio, states the same rule: local motifs, no stereotype shorthand ([Nieman Lab, 21 Jul 2025](https://www.niemanlab.org/2025/07/charting-myths-debt-and-monkey-farms-how-kontinentalist-is-reimagining-data-journalism-in-asia/)).

## 3. The limits

Status: **R** = the ratchet script enforces it today. **D** = already a rule in DESIGN_SYSTEM.md or CLAUDE.md, checked by eye. **N** = new.

| # | Area | Limit | Check | Status | Why |
|---|---|---|---|---|---|
| 1 | Colour | 0 colours outside the tokens | `design_ratchet.py` | R | Drift made 66 colours once |
| 2 | Colour | Colour does three jobs plus topic; a result is never a colour: yes or no | eye | D | Held and failed must survive colour blindness |
| 3 | Colour | 0 gradients on text, buttons, cards or the page; patterns for data states allowed by name | script on built CSS | N | The best-known tell. Today: 4, all hatches |
| 4 | Contrast | Text 4.5:1 or more (3:1 at 24px and up), both themes: 0 failures | script, rendered | D, new as a script | Phones in daylight. Today: 0 |
| 5 | Type | 0 font sizes or faces outside the tokens in source | `design_ratchet.py` | R | 43 old sizes remain underneath |
| 6 | Type | Rendered sizes per page: 8 or fewer on a landing page, 12 or fewer on an article, charts excluded | `tools/design_limits.py` | N | Source can pass while the page drifts. Today: 0 pages over |
| 7 | Type | 0 HTML text under 12px; 0 chart text under 11px at 390px | `tools/design_limits.py` | N | Small grey text is where trust leaks |
| 8 | Type | 0 uppercase or tracked labels rendered; 0 small label above a heading, except "The question:" | script, then eye | R at source | Listed tell in [hallmark](https://github.com/Nutlope/hallmark). Today: 0 rendered |
| 9 | Wording | New titles 60 characters or fewer, and a reader can repeat the finding after one look | script, then a reader | D, new as a script | The hook must share the first screen, and length alone proved nothing |
| 10 | Wording | 0 paragraphs over 600 characters; sealed wording is laid out as a form instead of cut | script | N | 600 is about 16 phone lines |
| 11 | Wording | `aitell.py --strict` passes; 0 marketing verbs; 0 emoji; no line that explains the interface | script, then eye | R for economics and process; N for other pages | Today: 0 emoji, 0 marketing verbs |
| 12 | Spacing | New CSS spacing uses `--s1` to `--s8` only | script | N | Today 124 off-scale literal uses, 50 distinct values |
| 13 | Shape | Radius 6px or less except circles and pills; 0 box shadows; 0 cards inside cards | script, eye | N | Soft shadowed cards are the template look |
| 14 | Motion | Only the picture moves, once: 2.4s or less, 0 infinite loops, 0 scroll-triggered fades, every animation off under reduced motion | script | N | Motion that is not the finding is noise. Today passes |
| 15 | Pictures | Every picture is drawn by code from the article's numbers and credited; every object in it carries a number or names a thing in the finding; 0 stock or generated images; every `<img>` has alt, width and height | eye, script | D | A picture that is not data is decoration. Today: 0 missing |
| 16 | Charts | Title states the finding; 3 colours or fewer; labels on the lines, not in a key; 0 rotated text; source and date under it | eye | N | [Reuters Graphics guide](https://reuters-graphics.github.io/newsroom-datawrapper-guide/next-steps/dos-and-donts) and Datawrapper, above |
| 17 | Icons | Only the pillar set and the theme toggle; 0 icons above headings; pillars at the sizes in section 0 | eye | N | An icon tile over each heading is a listed tell ([impeccable](https://github.com/pbakaus/impeccable)) |
| 18 | Weight | Any page 200 KB or less on first load, compressed; CSS 75 KB or less; 0 third-party requests except analytics | `tools/design_limits.py` for the page | N | Today: largest 165 KB compressed, CSS 70 KB |
| 19 | Touch | Stand-alone links and buttons at least 24 by 24px, and 44px tall in navigation and tables | `tools/design_limits.py`, then eye | N | Thumbs. Was 53 under 24px; now 0 |
| 20 | Dark mode | Every changed page photographed in dark; limit 4 passes; pictures have a dark cut | eye, script | D, picture part N | Today pictures are the same in both themes |

**Two tiers.** Limits 4, 7, 14 and 19 never ship broken. The rest can be overruled with a reason written in the pull request.

**Counts on 28 December 2026** (28 pages at 390px, `LIMITS.json`): text under 12px, 0. Chart labels under 11px, 0.
Links and buttons under 24px, 0. Pages with too many text sizes, 0. Pages over 350 KB, 0. Chart labels started at 508,
nearly all of them at 10.6px: just under the line, not unreadable. Text sizes started at 15 pages. `/corrections/` was
almost at 350 KB until the hidden copy of its text was removed (`layouts/partials/templates/schema_json.html`).

## 4. Eight ideas, best first

Each carries its own test. Build one at a time, on one page first, and show it at 390px in light and dark. Keep it only if three
people who do not study economics understand the page faster with it than without.

**1. The seal slip. BUILT, 28 December 2026** (`layouts/partials/project_strip.html`).
- *Three seconds:* one ruled line with three steps: predictions sealed, data opened, published. Each date links to its commit.
- *Changed while building it:* the first design was a ruler scaled in days. Of the seven scored projects, four opened the data on the day they were sealed, one opened it five days later and two have no opened date on file. A ruler would have drawn no gap for most, so the slip shows the ORDER, which is what the commits prove, and says "Later that day" or "No date recorded".
- *In a month:* three people outside economics can say when a piece was sealed within five seconds.

**2. Sealed words look sealed. DRAFT, pull request 115**, on the CDC vouchers page. Section 0 says what changed from the plan below.
- *Three seconds:* words fixed before the data was opened sit in a `--tint` well with a small tab, "Sealed 4 Dec 2026, unchanged". Everything written after sits on white.
- *Why:* type carries provenance. The reader no longer has to trust a sentence saying "the paragraph above is the sealed result".
- *Build:* a shortcode `sealed.html` wrapping the verbatim text. The build compares its md5 with the entry in `data/open_seals.yaml` and stops on a mismatch. CSS: `background: var(--tint); padding: var(--s4); border-radius: var(--radius-card)`. No side stripe.
- *Size:* 3 hours plus one pass per article. *Fails if* anything not word-for-word sealed is ever wrapped.
- *In a month:* a reader asked "which part was written before the data?" points to it without reading.

**3. The board. DRAFT, pull request 117.** Section 0 says what changed from the plan below.
- *Three seconds:* three dated notices, newest first, including what is due: "23 Mar 2027: January hawker bet due", "31 Jan 2027: flats answer due", "27 Dec 2026: correction".
- *Why:* a public due date is a promise that can be checked. It also shows a returning reader that the site is alive.
- *Build:* a partial reading `data/dated_events.yaml`, three rows, date in `--font-figures`, text in `--fs-body`, hairline rules. A date that has passed with no answer shows the word "overdue" in ink.
- *Size:* 3 hours. *Fails if* it becomes a news feed: three rows, no more.
- *In a month:* no notice on the board is past due without an answer.

**4. A phone cut of every chart. FIRST STEP BUILT, 28 December 2026** (`layouts/partials/phone_chart_labels.html`).
- *What it does:* on a phone every chart label is drawn at 11px or more. No mark moved: 1,223 positions were compared before and after.
- *Second step, DRAFT, pull request 113:* the hardest charts redrawn; no label touches a mark on any page, and each chart keeps one reading line with the rest one tap away.
- *Was open, in the drawings themselves:* several charts carry eight lines of "how to read" text that a phone reader has to pass. Fixed 28 December 2026, by moving labels only: "1.02%" no longer touches "0.97%" in the GST water chart, and no line crosses a label in the two HDB affordability charts (years of income, grant ceiling) or the two COE quota charts (index, supply and demand).
- *Next:* for each chart, ask which labels the finding rests on, keep those, and move the rest to the caption. Datawrapper's advice is to hide lesser labels on small screens, not shrink them ([Muth, 28 Sep 2022](https://www.datawrapper.de/blog/text-in-data-visualizations)).

**5. Pillars in place. DRAFT, pull request 116**, on the wage page. Section 0 says what changed from the plan below.
- *Three seconds:* the row of pillars under the title is a set of links. Each jumps to the paragraph that answers that bet, where the same pillar stands beside the first line.
- *Why:* it maps 13,000px of text to the four things that were at stake.
- *Build:* give each verdict an `id` in the existing `verdict.html` shortcode; wrap each pillar of `deck.html` in an anchor of at least 24 by 44px; place `pillar.html` at the target.
- *Size:* 4 hours. *Fails if* an anchor lands on the wrong paragraph: the build must stop when a bet has no target.
- *In a month:* anchor taps in Umami; fewer exits before the first verdict.

**6. The block directory. DRAFT, pull request 118**, on a phone. Section 0 says what changed from the plan below.
- *Three seconds:* a numbered list, 01 to 11 in fixed-width digits, grouped under five theme headings, each row showing the plain question first, then the pillars.
- *Why:* rows become distinct by number and question, and the theme is a heading, so the edge stripe can go.
- *Build:* in `layouts/economics/list.html`, group by theme from `data/projects.yaml`; number by seal date and say so; theme heading at `--fs-h3` with a 12px square of the topic colour.
- *Size:* 4 hours. *Fails if* the numbers read as a ranking.
- *In a month:* the page is under 3,000px tall at 390px (3,693 today); clicks spread beyond the first three rows.

**7. The printed page. BUILT, 28 December 2026** (print rules in `scholarly.css`, `00-tokens.css`).
- *What it does:* a printed or saved page drops the menu, the reply box and the BibTeX block, sets the text near 11pt, keeps headings with their text, and always uses the light colours. Before this, a reader in dark mode printed pale grey text. The CDC vouchers article went from 9 pages to 6.
- *Still open:* the one-sheet version with only the question, the finding, one chart and the bets.

**8. The night deck.** *Page:* project pictures in dark mode.
- *Three seconds:* the same scene after dark: deep sky, the lit ground floor, same numbers.
- *Why:* today a bright blue panel glares on the dark page and pulls the eye from the finding.
- *Build:* a second palette in `tools/pictures/parts.py`, switched by `[data-theme="dark"]` on the inline SVG. No new drawing, no new number.
- *Size:* 5 hours. *Fails if* any label drops under 4.5:1.
- *In a month:* dark screenshots pass the squint test with the title leading, not the picture.

## 5. Three changes to propose to DESIGN_SYSTEM.md

Nothing above contradicts that file. These would change it, so each needs Jacob's yes.

- *Topic colour "a bar down the row's edge" on a phone.* Replace with the theme heading of idea 6. Reason: the bar is a named tell, and colour alone carries the grouping.
- *The picture's drop easing* (`cubic-bezier(.3,1.3,.5,1)`, an overshoot). Reason: bounce is a listed tell and adds nothing to the finding. Use the ease the other moves use.
- *Six sizes.* Keep them, but add limit 6, because the rendered pages show 44 distinct sizes site-wide.

## 6. Never

- Scroll animations, parallax, a hero image, gradients, glass, glow, or shadowed cards.
- Stock or generated images, skylines, kopi cups, Singlish labels, nostalgia palettes.
- A chart library, a web font beyond the three, a counter that ticks up, a badge that says "verified".
- Colour to mean held or failed.
- Rewording a sealed title or sealed text to fit a design.
- Returns, holdings or any buy language as a design element.

## 7. Where this came from

**Open rule sets worth reading, not installing.** All figures from GitHub, 28 Dec 2026.

| Repository | Stars | Licence | Last push | Use |
|---|---|---|---|---|
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 131,799 | Apache-2.0 | 28 Dec 2026 | A 63-rule detector that needs no model |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 134,306 | MIT | 28 Dec 2026 | README not opened: UNKNOWN |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 73,222 | MIT | 11 Nov 2026 | Three tiers: never ships, default to resist, finish |
| [Gesso-Build/skills](https://github.com/Gesso-Build/skills) | 99 | MIT | 27 Oct 2026 | 73 exact guards with numbers; best source for script rules |

Take the tier idea from hallmark: limits 4, 7, 14 and 19 never ship broken; the rest may be overruled with a written reason in the pull request.

**Sites read, and the one technique from each**

| Site | Technique to learn |
|---|---|
| [Our World in Data](https://ourworldindata.org/grapher/life-expectancy?tab=chart) | Under each chart: source, last update, next expected update, and "what you should know about this data" |
| [Gwern](https://gwern.net/about) | A line under each title: created, last meaningful change, status, and certainty in fixed words |
| [Maggie Appleton](https://maggieappleton.com/garden-history) | "Planted" and "last tended" dates and a growth stage on every note |
| The Pudding, via [Storybench](https://www.storybench.org/?p=8613) | The shape of the story changes as it goes: narrow to one case, then widen |
| Kontinentalist, via Nieman Lab (above) | Local motifs, no stereotype shorthand |
| [Datawrapper blog](https://www.datawrapper.de/blog/text-in-data-visualizations) | At most two label sizes in a chart; hide, do not shrink |
| Reuters Graphics guide (above) | Three colours at most, used to point at the finding |
| [Distill](https://distill.pub/2017/momentum/) | Controls sit beside the figure they change; a DOI in the page head (first half of page read) |
| [Cold Takes](https://www.cold-takes.com/prediction-track-records-i-know-of) (21 Jul 2021) | What makes a track record credible: stated odds, many of them, no later edits, misses in view |

Not opened, so not claimed: Bartosz Ciechanowski's articles, Metaculus's track record page, The Pudding's and Kontinentalist's own pages.

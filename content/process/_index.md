---
title: "How I work"
description: "I seal predictions before I open the data, have every scored number recomputed, grade each result and publish the misses."
layout: howiwork
ShowRssButtonInSectionTermList: false
# One place for the method (SMU week, PR A, November 2026). This page now holds
# what four pages held: "How the scorecard works" (this address), "How the
# economics research works" (/process/economics/), the scorecard (/scorecard/,
# printed below from content/scorecard.md by the record shortcode, so no sealed
# line is retyped) and the old brief page. Their addresses redirect here.
aliases:
  - /process/brief/
  - /process/economics/
  - /process/page/1/
  - /scorecard/
---

I pick each question, set the rules and decide what counts as evidence. AI models write the code
and the first drafts, and a separate AI checker recomputes every scored number from a fresh copy.
So far {{< record-counts >}}
([the record](#record)).

## Commit before the data

Every piece here except
[the first four on COEs](#before-the-rule-existed) commits to its predictions before the data is
opened, in a form I cannot quietly change later.

{{< aside title="The seven steps, from an argument to a sealed bet" >}}
1. **Start from an argument.** A question people in Singapore already disagree
   about, both sides at full strength, and a list of every data series each test
   will need. If a series does not exist, the test is dropped.
2. **Write the tests down.** A file called `THESIS.md` states each prediction,
   the line it has to clear and what counts as failing, in plain words.
3. **Write the code blind.** The analysis scripts are written and tested on
   invented data, so no real number can shape them.
4. **Seal it.** One commit records a fingerprint (an md5 hash) of the thesis and
   of every script that scores a test. Any later change breaks the match.
5. **Publish the bet.** An open question page goes up with the predictions and
   a link to the sealed commit, on the day of the seal or soon after.
6. **Then open the data.** Only once that page is live does a separate commit
   add the small file the scripts look for before they will read the raw data.
7. **List every later change.** `THESIS_ADDENDUM.md` records anything touched
   after the seal, dated, with fingerprints before and after. Wording and
   layout can change there. A test, a threshold or a score cannot.

Steps 2 to 7 have applied since the Progressive Wage Model piece, sealed on 28
September 2026. The data check in step 1 was added after that piece (see Lapses
on record). The earlier pieces, except the first four on COEs, sealed a thesis
before opening the data, without all of these steps.

A commit date can be faked. The open question page is one outside
record of when a bet was made. The car-gradient thesis is also registered on
OSF, an independent research archive whose time stamp I cannot edit
([osf.io/rntsk](https://osf.io/rntsk), 12 October 2026, 21 minutes after its
data key). The next piece, on CDC vouchers, was not registered there.
{{< /aside >}}

{{< aside title="What a seal contains" >}}
From the Progressive Wage Model piece on, a seal is a dated commit with md5 fingerprints of every
sealed file; earlier seals cover THESIS.md alone. Each seal records the md5
fingerprint of THESIS.md, the predictions with their pass and fail lines, in the piece's public
repository: [coe-analysis](https://github.com/jacobbuildmodel/coe-analysis),
[hdb-affordability](https://github.com/jacobbuildmodel/hdb-affordability) or
[gst-passthrough](https://github.com/jacobbuildmodel/gst-passthrough).
A checking tool, [research-checks](https://github.com/jacobbuildmodel/research-checks), re-checks
every seal on the main branch on every change there.

The first two scored pieces, GST and HDB affordability, were sealed before their public repositories
existed; their seal dates rest on the header of THESIS.md.
{{< /aside >}}

## Separate the builder from the checker

Checks sit between a draft and publication, and none of them is done by the
draft's author.

{{< aside title="The checks in detail" >}}
**The numbers.** A separate checker starts from a fresh copy of the code,
confirms the seal and every fingerprint, and recomputes every scored number from
the raw files with its own code. If its answer differs at the published
precision, the piece stops. The checker gets checked too: on the Singapore
dollar piece, the checker's own instructions listed one robustness result the
wrong way round, and the researcher wrote it correctly instead of copying it.

**The reading.** An editor reviews how a piece reads: the title alone, then the
opening alone, then the whole, against written rules. It cannot change a number
or how strongly a claim is made, and anything it rewrites goes back to the
checker.

**Real readers.** In October and November 2026 friends who are not economists read titles before they
were used. For the Singapore dollar question page they turned down the editor's favourite and chose
"Tokyo got cheaper. Did Singapore get richer?"

The checker, the editor and the researcher are AI models from the same family,
so they can share blind spots. That is why outside readers with economics training are invited to
review pieces.
{{< /aside >}}

### Who does what

| Step | Who |
|---|---|
| Picks the question | Jacob |
| Decides the prediction and its confidence | Jacob |
| Approves the seal before the data is opened | Jacob |
| Research, code, first drafts and the seal commit | Claude (an AI model by Anthropic), under rules Jacob sets |
| Recomputes every number from a fresh copy | a separate AI checker |
| Reviews how a piece reads | a separate AI editor |
| Reads some drafts before publication | outside readers, not named |
| Edits, approves and publishes every page, and merges every change | Jacob |

No one pays for this work. Mistakes that reach publication are mine.

{{< aside title="What a script checks on every draft" >}}
Drafts run through a script before publication, against a house style that machine drafts tend to break.

| Check | Threshold |
|---|---|
| Em dashes per 1,000 words | warns from 6, blocks the build at 8 |
| Sentence length variation | flags below a standard deviation of 7 |
| Sentences opening with The, This, It, In, There, These or That | flags above 42% |
| Hedge preambles, boilerplate closers, borrowed vocabulary | flags any |
| "Significant" used without a p-value nearby | flags any |
| Six characters that break the build | blocks the build; other non-ASCII characters are flagged for review |

The word "significant" carries only its statistical meaning in a piece containing
regressions. Where the point is size rather than a p-value, the piece says large, or sharp,
or gives the number.

A second checker, Vale, holds the house wording: no first-person plural and no instructions to the reader.
{{< /aside >}}

## Grade everything

A prediction that carries a confidence can be shown to be overconfident, not only wrong.

{{< aside title="How each confidence is set and scored" >}}
So, from the COE or ERP piece (sealed 26 September 2026) on, every scored
prediction carries a number, set before the seal. I decide those
numbers. AI gives me context and information; I review it, direct it and confirm the final number.
On [CDC vouchers](/economics/2026-12-12/), AI suggested the four numbers, and I adopted
them before the data was opened; the page did not say so at the time. The researcher may propose a number with a reason, and it is printed
beside mine, so anyone can see where the two numbers differed. The checker may raise
considerations but never suggests a number. If a debate moves one of my numbers
before the seal, both values are published.

The record below counts every sealed prediction that has been answered or ruled void, and
sets the number that held against the number my confidences expected. It also
reports a Brier score: the average squared gap between each confidence and what
happened. Always saying 50 per cent scores 0.25, and lower is better. A
confident miss costs far more than a cautious one. A result in between counts as not held.

A failure can be the right call. On the Singapore dollar piece I gave one
prediction 8 per cent, because I expected it to fail. It failed.
{{< /aside >}}

A test sees only what its data measures: a prediction that held is not proof, and one that failed
may have failed for reasons the data does not show. A prediction that could not be scored stays on
the record with its reason. The record covers the economics projects only.

{{< record >}}

## Publish the misses

A test I set up in advance gets reported whichever way it comes out. Where a test turns out to have
no power to detect anything, the piece says so and shows the placebo check that established it.
Pieces also mark which findings were predicted before the analysis ran and which turned up along
the way.

{{< aside title="When something is wrong, in the source or in something published" >}}
**In the source.** Government files contain errors. Checking the COE bidding results
against internal consistency turned up two in August 2026: a motorcycle premium recorded as $20,090 when
the correct figure was $852, and a quota recorded as 1,154 when it was 693. Both were
values copied from the row above. Neither was corrected until it had been matched against
an independently published figure for the same day, and both corrections are stated in the
piece that uses them. I reported them to data.gov.sg on 27 December 2026, with a third that a
comparison with LTA's PDFs found in December. All three were corrected in its file the next day.

**In something I published.** A correction note goes at the end of the piece and on the corrections page, dated, saying
what the figure was, what the correct figure is, and how the error happened. The original
wording stays visible on the corrections page. Nothing gets quietly edited, because a site whose whole claim is
that the numbers were checked cannot also be a site where numbers change without notice.
{{< /aside >}}

{{< aside title="Lapses on record" id="lapses" >}}
Two lapses that changed the rules:

**A confidence that moved.** On the COE and ERP piece, after a debate with the
checker, two of my numbers changed before the seal: 20 to 35 per cent, and 80
to 65. My first numbers would have scored a Brier of 0.153; the ones I sealed
scored 0.194. Two outcomes do not prove the first numbers were better, but no new
evidence had come in: I changed them because I lost an argument. Since then the checker can raise considerations but never puts
a number on the table, and any change after outside input is published with both
values.

**A test with no data behind it.** On the Progressive Wage Model piece, a
prediction about jobs was designed before anyone confirmed that a public count
of cleaners and security guards existed. It did not, so the prediction could not
be scored. Every test now names its exact data series, and that series is
confirmed to exist before anything is designed around it.
{{< /aside >}}

Replies to public consultations are published too: the
[reply to LTA on COE categories](https://github.com/jacobbuildmodel/coe-analysis/blob/main/lta-ab/SUBMITTED_REPLY.md)
and its [one-page summary](/decisions/lta-coe-categories/). Every correction to a published page, and every change to an article's words, is
listed on the [corrections page](/corrections/).

## What counts as evidence

Every causal claim or correlation here is one of three kinds.

**A causal claim with a stated strategy.** Something in the world holds one side of the
market still, so the movement can only be coming from the other side. Within one
exercise, the COE auction is the clean case: the Land Transport Authority fixes the quota before bidding opens, and no
matter how high the price climbs, not one extra certificate appears. Supply is a vertical
line, and the price that clears the auction is therefore a point on the demand curve. From one
exercise to the next this holds only in part: the quota follows the number of vehicles
deregistered, and LTA can adjust it.

**A conditional claim.** The relationship holds once something is held constant, and the
piece says what and why. Year fixed effects, for example, mean the comparison runs between
bidding exercises inside the same year, so anything that stays the same within each year
cannot be producing the result. A trend inside a year still can.

**A correlation, called a correlation.** Two series move together and nothing in the data
separates cause from effect. The piece says so, and says what evidence would settle it.

Each project keeps its detail in a closed block under the reading, and one has a separate
appendix. Nothing there changes the project's conclusion.

{{< aside title="The residual has a size, not a name" >}}
When an analysis shows that supply explains none of a price rise, it has measured how
large the unexplained part is. It has not measured what is inside it. Incomes, population,
credit conditions, foreign buyers, changing preferences and my own omissions all sit in
there together, and the same data cannot separate them.

So pieces here report the size of a residual and refuse to name its contents. "Demand rose"
is a description of the gap. "Demand rose because incomes rose" is a different claim,
needing different data, and it does not appear unless that data is in the piece.
{{< /aside >}}

{{< aside title="Where the numbers come from" >}}
Primary sources only. For Singapore economics that means data.gov.sg, the Department of
Statistics, LTA, HDB, MAS and MOM, and for exchange rates the Bank for International
Settlements. News reporting is used to find out that something happened, never as the
source of a figure.

Every figure in a piece is listed in a manifest alongside the draft, and every raw file's
source and retrieval date are listed in RETRIEVED.txt (for the four COE pieces, in the
repository's README); each line is ticked against the original before the draft flag
comes off. A number that cannot be sourced is reported as unavailable rather than
estimated.

Where a number is computed rather than read off, the piece says what was divided by what,
so the arithmetic can be repeated.
{{< /aside >}}

{{< aside title="Replication" >}}
Every piece links to a directory containing the raw file as downloaded, the cleaning script
with its corrections, the analysis scripts in the order they run, and the exact
specifications reported. Running them in order, and then the scripts
named below, reproduces the calculated figures in the piece.

On 2 January 2027 the calculated figures in the twelve pieces were traced to a script that prints or
saves them. About 120, in ten of the pieces, had none. Scripts that print them are now in each
repository: their names end in `page_figures.py`, and the COE repository has two more,
`12_era_pvalues.py` and `timing_update/three_results.py`. They were written that day, after the results
were known. Each compares its results with the page's figures, typed into the script, and stops with an
error if they differ. The one for [million-dollar flats](/economics/2027-01-02/) reads that study from a
separate branch, so it needs a full clone. The check left out numbers drawn inside the charts and about
50 figures that are simple arithmetic.

Two pieces have later figures in a separate script. On
[HDB affordability](/economics/2026-09-19/), the results file is still the first version's;
the corrected figures come from `09_correction_2013.py`. On
[the wage ladders](/economics/2026-10-31/), most of the figures added on 27 December 2026 come from
`16_later_checks.py`. Both scripts were written between 28 and 30 December 2026, after the
results were known.
{{< /aside >}}

## Two market models

I also direct two private systems for my own investing ([My two models](/process/models/)).
[DRIVE](/process/drive/), my portfolio model, studies listed companies: each decision is written down
before its outcome is known and graded once the outcome is in. My research model studies news,
sentiment and macro events, and looks for strategies worth testing. Both are personal research, not advice.

## Scope and limits

I am not licensed by the Monetary Authority of Singapore and nothing here is financial
advice.

**No securities work in the economics pieces.** COE premiums, housing affordability and
labour statistics are not investment products. Where an economic finding might lead
somewhere investable, the piece stops at the economics.

**Nothing tailored to one person.**

{{< scope view="The site tests popular arguments against public data. In each 'My view' section I say where I land and why." >}}
**No policy recommendations.** These pieces explain what the data shows. What a government
ought to do about it is a different question, involving trade-offs the data does not
contain, and I do not answer it.
{{< /scope >}}

{{< aside title="Why this is not financial advice" >}}
Under Singapore's Financial Advisers Act, a communication is generally treated as financial advice
when it expresses an opinion on whether to buy, sell or hold a specific investment, *and* a reasonable
reader could expect to rely on it. That turns on whether it's tailored to your circumstances, whether
it tells you to do something, and whether the writer holds themselves out as a professional adviser.
Naming a company isn't the deciding factor. Personalisation is. So on this site:

- **Nothing here is tailored.** Every reader sees the same page, whatever their goals, holdings,
  income or risk tolerance.
- **Nothing here tells you to act.** Never a buy, a sell, a price target or a position size.
- **I don't claim to be a professional.** No analyst title, no research house, no implied credential.
- **If you ask what to do with your own money, the answer is always the same:** I can't comment,
  because I'm not a licensed financial adviser. If you're weighing a real decision, a licensed adviser
  can account for your actual situation in a way a public page never can.

I'm not licensed by the Monetary Authority of Singapore. See the [disclaimer](/disclaimer/) for the
full statement.
{{< /aside >}}

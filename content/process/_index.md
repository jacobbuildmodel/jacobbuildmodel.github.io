---
title: "How I work"
description: "Four habits behind the scored projects here, who does what, and the full record of every answered prediction sealed before the data was opened."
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
Four habits hold the work together; each section below says from which piece its rules apply.

## Commit before the data


It is easy to explain a result after seeing it. Every piece here except
[the first four on COEs](#before-the-rule-existed) commits to its predictions before the data is
opened, in a form I cannot quietly change later.

{{< aside title="The seven steps, from an argument to a sealed bet" >}}
1. **Start from an argument.** A question people in Singapore already disagree
   about, both sides at full strength, and a list of every data series each test
   will need. If a series does not exist, the test is dropped there, before
   anything is built on it.
2. **Write the tests down.** A file called `THESIS.md` states each prediction,
   the line it has to clear and what counts as failing, in plain words.
3. **Write the code blind.** The analysis scripts are written and tested on
   invented data, so no real number can shape them.
4. **Seal it.** One commit records a fingerprint (an md5 hash) of the thesis and
   of every script. Change a comma afterwards and the fingerprint no longer
   matches.
5. **Publish the bet.** The same day, an open question page goes up with the
   predictions and a link to the sealed commit.
6. **Then open the data.** Only once that page is live does a separate commit
   add the small file the scripts look for before they will read the raw data.
7. **List every later change.** `THESIS_ADDENDUM.md` records anything touched
   after the seal, dated, with fingerprints before and after. Wording and
   layout can change there. A test, a threshold or a score cannot.

Steps 2 to 7 have applied since the Progressive Wage Model piece, sealed on 28
September 2026. The data check in step 1 was added after that piece (see Lapses
on record). The earlier pieces, except the first four on COEs, sealed a thesis
before opening the data, without all of these steps.

A commit date on its own can be faked. The open question page is one outside
record of when a bet was made. The car-gradient thesis is also registered on
OSF, an independent research archive whose time stamp I cannot edit
([osf.io/rntsk](https://osf.io/rntsk), 12 October 2026, 21 minutes after its
data key). From the next piece on, the registration comes before the data is
opened.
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

A number is not right because the person who produced it says so, and that
includes me. Three checks sit between a draft and publication, and none of them
is done by the draft's author.

{{< aside title="The three checks between a draft and publication" >}}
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

**Real readers.** Since October 2026, titles go to friends who are not economists before they ship,
and when they disagree with the editor, they win. For the Singapore dollar
question, the editor's favourite was "Japan felt cheap. Was it our dollar, or
their yen?" My friends said it felt weird. They chose "Tokyo got cheaper. Did
Singapore get richer?" Every test is logged.

The checker, the editor and the researcher are AI models from the same family,
so they can share blind spots. That is why real readers get the last word on
titles, and why outside readers with economics training are invited to review
pieces.
{{< /aside >}}

### Who does what

| Step | Who |
|---|---|
| Picks the question | Jacob |
| Decides the prediction and sets its confidence | Jacob |
| Approves the seal before the data is opened | Jacob |
| Research, code, first drafts and the seal commit | Claude (an AI model by Anthropic), under rules Jacob sets |
| Recomputes every number from a fresh copy | a separate AI checker |
| Reads some drafts before publication | outside readers, not named |
| Edits, approves and publishes every page | Jacob |

No one pays for this work, and no one but Jacob approves it before it is published.

Most of the work on this site is done by AI models (Anthropic's Claude), each in
its own session with its own job: one researches, writes the code and drafts;
one checks; one edits. They work inside written rules, and most of those rules
exist because an earlier version produced something fluent and wrong.

Some parts are mine alone:

- choosing each question, and deciding it is worth asking;
- setting every confidence before the data is opened;
- approving each sealed thesis, each title and each page before it goes live;
- running the reader tests;
- merging every change. Nothing reaches the site or the code without my
  approval.

That split is deliberate. A model writes a regression in seconds. It
cannot decide which argument matters to people here, or put its name to a bet.

Mistakes that reach publication are mine.

{{< aside title="What a script checks on every draft" >}}
Drafts run through a script before publication. It enforces a house style that machine drafts
tend to break: plain sentences, varied length, no filler, and no characters that break the build.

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

A prediction without a confidence cannot be graded. "The yen fell" and "I am 90
per cent sure the yen fell" are different claims, and only the second can be
shown to be overconfident.

{{< aside title="How each confidence is set and scored" >}}
So, from the COE or ERP piece (sealed 26 September 2026) on, every scored
prediction carries a number, set before the seal. I set those numbers
alone. The researcher may propose a number with a reason, and it is printed
beside mine, so anyone can see where the two numbers differed. The checker may raise
considerations but never suggests a number. If a debate moves one of my numbers
before the seal, both values are published.

The record below counts every sealed prediction that has been answered or ruled void, and
sets the number that held against the number my confidences expected. It also
reports a Brier score: the average squared gap between each confidence and what
happened. Always saying 50 per cent scores 0.25, and lower is better. A
confident miss costs far more than a cautious one, so the score rewards knowing
what I don't know.

A failure can be the right call. On the Singapore dollar piece I gave one
prediction 8 per cent, because I expected it to fail. It failed. That is the
system working.
{{< /aside >}}

Predictions with a confidence count toward the calibration line, a check of how well those
confidences matched the results (a prediction that landed in neither counts as not held). Its Brier
score, where 0 is perfect and a flat 50 per cent on everything scores 0.25, is in the record below. A prediction that could not be scored stays on the record with its reason.

The scorecard covers economics only, tested with public data. A test sees only what its
data measures: a prediction that held is not proof, and one that failed may have failed for reasons
the data does not show.

{{< record >}}

## Publish the misses

Most write-ups appear only when the data agreed with the author. That selection is
invisible to a reader and it makes every published result less trustworthy than it looks.

So the rule here is that a test I set up in advance gets reported whichever way it comes
out. A hypothesis that fails is written up as a hypothesis that failed. Where a test turns
out to have no power to detect anything, that gets said too, and the piece shows the
placebo check that established it rather than quietly dropping the section.

Pieces also mark which findings were predicted before the analysis ran and which turned up
along the way. Both are worth having. They are not worth the same amount, and pretending
otherwise is the most common way research writing misleads.

{{< aside title="When something is wrong, in the source or in something published" >}}
**In the source.** Government files contain errors. Checking the COE bidding results
against internal consistency turned up two: a motorcycle premium recorded as $20,090 when
the correct figure was $852, and a quota recorded as 1,154 when it was 693. Both were
values copied from the row above. Neither was corrected until it had been matched against
an independently published figure for the same day, both corrections are stated in the
piece that uses them, and the cleaning script asserts the original wrong value so it will
fail loudly if the source is ever fixed.

**In something I published.** A correction note goes at the end of the piece and on the corrections page, dated, saying
what the figure was, what the correct figure is, and how the error happened. The original
wording stays visible on the corrections page. Nothing gets quietly edited, because a site whose whole claim is
that the numbers were checked cannot also be a site where numbers change without notice.
{{< /aside >}}

{{< aside title="Lapses on record" id="lapses" >}}
Most rules on this site were written after something went wrong. Two that shaped
how it works now:

**A confidence that moved.** On the COE and ERP piece, after a debate with the
checker, two of my numbers changed before the seal: 20 to 35 per cent, and 80
to 65. My first numbers would have scored a Brier of 0.153; the ones I sealed
scored 0.194. Two outcomes do not prove the first numbers were better. The
problem is why they moved: no new evidence had come in. I changed them because I
lost an argument. Since then the checker can raise considerations but never puts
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

Two things moving together is not evidence that one causes the other. Most of the work in
a research piece is not the arithmetic. It is explaining why a causal reading is allowed
at all.

Every piece says which of three situations it is in.

**A causal claim with a stated strategy.** Something in the world holds one side of the
market still, so the movement can only be coming from the other side. Within one
exercise, the COE auction is the clean case: the Land Transport Authority fixes the quota before bidding opens, and no
matter how high the price climbs, not one extra certificate appears. Supply is a vertical
line, and the price that clears the auction is therefore a point on the demand curve. From one
exercise to the next this holds only in part: the quota follows the number of vehicles
deregistered, and LTA can adjust it. When
a piece claims cause, a paragraph like that one exists and is specific.

**A conditional claim.** The relationship holds once something is held constant, and the
piece says what and why. Year fixed effects, for example, mean the comparison runs between
bidding exercises inside the same year, so anything that moved slowly across the whole
period cannot be producing the result.

**A correlation, called a correlation.** Two series move together and nothing in the data
separates cause from effect. The piece says so, and says what evidence would settle it.

A claim that fits none of the three does not get published.

Each project keeps its detail in a closed block under the reading, and one has a separate
appendix. Nothing there changes the project's conclusion. If the argument does not stand
without it, it is not detail, it is a paragraph I hid.

{{< aside title="The residual has a size, not a name" >}}
When an analysis shows that supply explains none of a price rise, it has measured how
large the unexplained part is. It has not measured what is inside it. Incomes, population,
credit conditions, foreign buyers, changing preferences and my own omissions all sit in
there together, and no amount of staring at the same data separates them.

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
estimated. Saying a figure could not be obtained is a real finding and it gets written
that way.

Where a number is computed rather than read off, the piece says what was divided by what,
so the arithmetic can be repeated.
{{< /aside >}}

{{< aside title="Replication" >}}
Every piece links to a directory containing the raw file as downloaded, the cleaning script
with its corrections, the analysis scripts in the order they run, and the exact
specifications reported. Running them in order reproduces every figure in the piece.

If a result cannot survive someone else running the same code on the same file, it is not a
result.
{{< /aside >}}

## Two market models

I also direct two private systems for my own investing, told together as a football club on
[My two models](/process/models/). My portfolio model, DRIVE, studies listed companies: a
decision is written down before its outcome is known, the roles run in separate sessions,
and every decision is graded once its outcome is in ([How DRIVE works](/process/drive/)).
My research model studies news, sentiment and macro events, and looks for strategies worth
testing. Both are personal research, not advice.

## Scope and limits

I am not licensed by the Monetary Authority of Singapore and nothing here is financial
advice.

**No securities work in the economics pieces.** COE premiums, housing affordability and
labour statistics are not investment products. Where an economic finding might lead
somewhere investable, the piece stops at the economics.

**Nothing tailored to one person.** No content responds to an individual's situation.

{{< scope view="The site tests popular arguments against public data. In each 'My view' section I say where I land and why." >}}
**No policy recommendations.** These pieces explain what the data shows. What a government
ought to do about it is a different question, involving trade-offs the data does not
contain, and I do not answer it.
{{< /scope >}}

**Reasoning, not recommendations.** The point of the site is the argument and the evidence
behind it. A reader who disagrees with a conclusion can find the exact point where the
disagreement starts, and check it there.

{{< aside title="Why this is not financial advice" >}}
Under Singapore's Financial Advisers Act, a communication is generally treated as financial advice
when it expresses an opinion on whether to buy, sell or hold a specific investment, *and* a reasonable
reader could expect to rely on it. That turns on whether it's tailored to your circumstances, whether
it tells you to do something, and whether the writer holds themselves out as a professional adviser.
Naming a company isn't the deciding factor. Personalisation is.

So these aren't a workaround, they're what keeps this a research record rather than an advisory
service:

- **Nothing here is tailored.** Every reader sees the same page, whatever their goals, holdings,
  income or risk tolerance.
- **Nothing here tells you to act.** Mechanism, evidence, and what would prove it wrong. Never a buy,
  a sell, a price target or a position size.
- **I don't claim to be a professional.** No analyst title, no research house, no implied credential.
  One person's documented reasoning, published under his own name.
- **If you ask what to do with your own money, the answer is always the same:** I can't comment,
  because I'm not a licensed financial adviser. If you're weighing a real decision, a licensed adviser
  can account for your actual situation in a way a public page never can.

I'm not licensed by the Monetary Authority of Singapore. See the [disclaimer](/disclaimer/) for the
full statement.
{{< /aside >}}

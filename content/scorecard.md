---
title: "41 sealed predictions: 20 held, 11 failed, 6 in between, 4 void"
question: "How often has this site been wrong?"
date: 2026-10-03
draft: false
showToc: false
hidemeta: true
summary: "Every answered prediction this site wrote down and sealed before opening the data, and what happened to it. Failures included, and never removed."
# Read by the home page band (layouts/partials/track_record.html). Keep these
# equal to the counts this page states. brier and brierN stay empty until the
# page states a Brier score; the band then adds its calibration line.
sealed: 41
held: 20
failed: 11
neither: 6
void: 4
brier: 0.168
brierN: 17
# SMU week, PR A (November 2026): this file is no longer a page of its own.
# Its body is printed, unchanged, inside "How I work" (/process/) by
# layouts/shortcodes/record.html, and /scorecard/ is an alias of that page
# (content/process/_index.md). Edit the record here, as before.
build:
  render: never
  list: never
---

## The count

| Piece | Held | Failed | Neither | Void |
|---|---|---|---|---|
| [Million-dollar flats](/economics/2027-01-02/) | 1 | 1 | 0 | 1 |
| [CDC vouchers](/economics/2026-12-12/) | 2 | 0 | 0 | 1 |
| [The Singapore dollar](/economics/2026-11-14/) | 4 | 1 | 0 | 0 |
| [Minimum wage or PWM](/economics/2026-10-31/) | 3 | 1 | 0 | 1 |
| [COE or ERP](/economics/2026-10-17/) | 1 | 2 | 1 | 0 |
| [HDB loan vs bank loan](/economics/2026-10-03/) | 4 | 3 | 0 | 0 |
| [HDB affordability](/economics/2026-09-19/) | 4 | 0 | 4 | 0 |
| [GST rises](/economics/2026-09-08/) | 1 | 3 | 1 | 1 |
| **Total** | **20** | **11** | **6** | **4** |

**Held** means the sealed prediction survived. **Failed** means it did not, and the
article says so. **Neither** means the result landed between the pass and fail lines
written in advance, met both of them, or no verdict was recorded, and it is not rounded to
either side.
**Void** means the test could not be scored as sealed, for example because the data series
broke. A void is not a miss: it is a missing observation, and it counts neither for nor against
the record.
Each prediction counts once, as its seal numbers it. Two extra results, on the HDB pieces, are
kept below as details of the prediction they belong to.
Each piece is scored again against newer data about twelve months after it is published.

One sealed prediction is not in the count yet: the fourth CDC vouchers bet, scored on 23 March 2027.

**Calibration.** From the COE or ERP piece on, each scored prediction also carries
a confidence, written before the data was opened. On CDC vouchers, AI suggested the
numbers and I adopted them before the data was opened. The first seventeen: 11 of 17 held,
against 8.69 expected from those confidences. Brier score 0.168, where 0 is perfect
and a flat 50 per cent on everything scores 0.25.

{{< calibration >}}

## Million-dollar flats came with $100,000 COEs. Coincidence?

[COE prices and HDB flats near town since 2016: the main test found no link](/economics/2027-01-02/).
Sealed 12 October 2026. Revisit 2 January 2028.

- **Failed.** From 2016 to 2026, when COEs cost more, HDB flats near Raffles
  Place would gain relative to flats further out. Confidence 40%. Result:
  7.626e-05 dollars per square metre, per km, per dollar of COE premium (95 per
  cent interval -1.519e-04 to 3.044e-04); a held bet needed an interval wholly
  below zero.
- **Held.** The same, from 2002 to 2015. Confidence 70%. Result: -9.663e-04
  (-1.370e-03 to -5.624e-04).
- **Void.** After growth in the car quota was cut to zero in February 2018, the
  link would weaken: not scored, as sealed, because there was no link before
  2018 to weaken (1.181e-03, 9.486e-04 to 1.414e-03, the opposite sign). I gave
  it 15 per cent; a bet that is not scored is left out of the Brier score.

## CDC vouchers and hawker food prices: did prices step up at the launches?

[Hawker prices did not average 0.5 points above usual against restaurants at 5 CDC voucher launches](/economics/2026-12-12/).
Sealed 4 December 2026. Revisit 12 December 2027.

- **Held.** At the five CDC voucher launches outside January, hawker prices
  would average less than 0.5 percentage points above usual against restaurant
  prices, from the month before each launch to the month after. Confidence 70%.
  Result: 0.2378 percentage points above usual, a rise of 0.26 per cent against
  a usual 0.02.
- **Held.** That average would not be in the top 5 per cent of what the same
  months of the years before the scheme give. Confidence 55%. Result: p = 0.0835.
  Set against each window's own earlier pace, 0.221 points and p = 0.0709.
- **Void.** The third bet, that the two January launches without a GST rise
  would average less than 0.5 percentage points above usual: not scored, as
  sealed, because the test would catch a step of that size only 45 per cent of
  the time (0.453), short of the 80 per cent required. I gave it 60 per cent; a
  bet that is not scored is left out of the Brier score.

Still open: the fourth bet, that January 2027 will not be the largest January
on record. It fails only above 0.8438 percentage points, a line published on 12
December 2026, and is scored on 23 March 2027. I gave it 90 per cent.

## Tokyo got cheaper. Did Singapore get richer?

[Nearly three-quarters of the Singapore dollar's 2021-25 rise against the yen was the yen's own fall](/economics/2026-11-14/).
Sealed 3 October 2026. Revisit 14 November 2027.

- **Failed.** At least half of the Singapore dollar's rise against the ringgit
  from January 2021 to December 2025 would be the ringgit falling against
  everyone, and more of it the ringgit falling than the Singapore dollar rising.
  Confidence 8%. Result: as shares of the rise, the Singapore dollar rising
  2.5386, the ringgit falling -1.7058 and neither 0.1672.
- **Held.** The split would close: for both currencies, on both windows, the
  broad indices would account for at least 80 per cent of the move between the
  two currencies, and the BIS cross rate would sit within 0.5 per cent of MAS's
  rate on average. Confidence 55%. Result: residual shares -0.0392 for the yen
  and 0.1672 for the ringgit from January 2021 to December 2025, and -0.0782 and
  -0.0663 from August 2005, all within 0.20; BIS against MAS 0.0003 to 0.0007,
  within 0.005.
- **Held.** At least half of the Singapore dollar's rise against the yen from
  January 2021 to December 2025 would be the yen falling against everyone, and
  more of it the yen falling than the Singapore dollar rising. Confidence 90%.
  Result: as shares of the rise, the yen falling 0.7321, the Singapore dollar
  rising 0.3070 and neither -0.0392.
- **Held.** The Singapore dollar's broad index would be the steadiest or second
  steadiest of the 11 in the set. Confidence 80%. Result: the steadiest, with a
  monthly swing of 0.0047 against 0.0100 for Hong Kong's dollar, the next, and
  0.0216 for the yen.
- **Held.** The broad path would line up with MAS's decisions clearly better
  than with growth. Confidence 35%. Result: a correlation of 0.4653 with MAS's
  decisions and 0.1127 with growth, a difference of 0.3526 against a line of
  0.20, over 61 intervals.

## Minimum wage or the Progressive Wage Model: which actually lifts Singapore's lowest pay?

[Landscape workers' bottom pay rose about a quarter more than in low-paid jobs without a wage ladder](/economics/2026-10-31/).
Sealed 28 September 2026. Revisit 31 October 2027.

- **Failed.** Before the ladders, bottom pay in each covered job would track
  comparison jobs, drifting by less than 0.010 a year on the log scale in either
  direction. Confidence 28%. Result: cleaners drifted -0.0308 a year and security
  officers 0.0244, so both were dropped from the pay tests; landscape workers
  drifted 0.0010 and passed.
- **Held.** Bottom pay in covered jobs would rise at least 0.10 on the log scale
  (about 10.5 per cent) more than in comparison jobs, and by more than zero in
  every group scored. Confidence 40%. Result: 0.2201 for landscape workers, the
  only group scored (90% interval 0.1579 to 0.2822).
- **Held.** Low-paid jobs without a ladder would keep pace, their pay growth
  falling short of the middle's by less than 0.05 on the log scale. Confidence
  58%. Result: a shortfall of 0.0450, growth of 0.2466 against the middle's
  0.2916.
- **Held.** In every year after the ladder, pay at the one-in-four mark would be
  at least 0.97 of the ladder's first rung. Confidence 50%. Result: landscape
  workers' lowest ratio was 1.000 (2017 1.000, 2018 1.000, 2019 1.038, 2022
  1.000).
- **Void.** The fourth bet, that employment in the covered industries held up: no
  public series qualifies (THESIS section 4), so it could not be scored.

## COE or ERP: which one actually keeps Singapore's roads moving?

[COE or ERP? The data cannot say: from 2005 to 2017 cars per lane rose about a quarter and peak speeds changed by less than 3 km/h](/economics/2026-10-17/).
Sealed 26 September 2026. Revisit 17 October 2027.

- **Failed.** Every scored year's average peak speed would sit inside the Land
  Transport Authority's target band: 45 to 65 km/h on expressways, 20 to 30 km/h
  on arterial roads. Confidence 35%. Result: arterial roads ran above the band in
  2016 (30.4 km/h) and 2023 (31 km/h). No year fell below either band.
- **Held.** Once road space is allowed for, peak speed would barely move as cars
  per lane-kilometre changed. Confidence 65%. Result: from 2005 to 2017 cars per
  lane rose 22 per cent on expressways and 25 per cent on arterial roads; expressway
  speed did not move with it, and arterial speed rose.
- **Failed.** Cars would be driven no more than 3 per cent less in the seven
  dearest COE years of 2005 to 2018 than in the seven cheapest. Confidence 20%. Result: 11.0 per
  cent less, 17,600 km per car against 19,772.
- **Neither.** Once the number of cars is known, the COE premium would add nothing
  to explaining peak speed. Confidence 70%. Result: true on expressways; on
  arterial roads the premium still carried information, which is neither the pass
  nor the fail line.

## Was the HDB loan really cheaper than a bank's?

[The HDB loan's 2.6% sat above compounded SORA for over a decade, then below it for 28 months](/economics/2026-10-03/).
Sealed 17 September 2026. Revisit 3 October 2027.

- **Held.** Borrowers who started in 2010-2015 needed a bigger bank margin to break
  even than those who started in 2020-2023. Result: lowest 2010-2015 figure 1.64,
  highest 2020-2023 figure 1.52.
- **Held (the headline).** Every 2010-2015 start needed more than 1.0 point over the
  benchmark for a bank to lose. Result: 1.64 to 2.05. A pass here is weak evidence,
  because the one bias in the design favours it.
- **Held.** No 2010-2015 borrower's bank advantage flipped before 2022 at margins up
  to 0.75. Result: none did.
- **Failed.** Every 2020-2023 start would flip to an HDB advantage within three
  years. Result: 15 of 24 cases did not, 10 of them never flipped at all.
- **Failed.** Refinancing whenever it paid would matter most for 2010-2015 starts
  and hardly at all for 2022-2025. Result: the reverse, 0.30 against 1.26 points.
- **Failed.** Switching from HDB to a bank in 2021 would leave every borrower worse
  off, and switching early, in 2012 or 2015, would pay for 2010-2011 starts at margins
  up to 0.75. Result: in 2021, 31 of 66 cases
  worse, 35 not. The seal fails it if either half fails. *Detail, not counted:* the early switch paid in 12 of 12 cases.
- **Held.** The finance-company housing rate stayed above 2.6 per cent in every
  published month. Result: 150 of 150 months.

## Is an HDB flat really harder to afford than it used to be? {#is-an-hdb-flat-really-harder-to-afford-than-a-decade-ago}

[A four-room resale flat takes fewer years of income than in 2013, and more than in 2019](/economics/2026-09-19/).
Sealed 11 September 2026. Revisit 19 September 2027.

- **Neither.** From 2013, years of income for a four-room flat would rise by more
  than 0.5. Result: it fell 0.39, outside both the pass and the fail line.
  *Detail, not counted:* from 2017, a comparison the seal also promised, it rose 0.76.
- **Held.** The HDB concessionary rate would move 0.1 points or less. Result: no
  move, a decade apart.
- **Held.** Grants would cover more than 40 per cent of the price rise for a
  lower-income buyer. Result: measured from 2013, 51.6 per cent.
- **Neither.** Lower-income buyers' repayment burden would rise at least 5 points less
  than higher-income buyers'. Result: measured from 2013, both fell, the lower-income
  buyer's by 10.3 points more: heterogeneity without sign divergence.
- **Held.** Grants would fully offset the price rise for lower-income buyers. Result:
  measured from 2013, their repayment share fell from 60.4 to 47.1 per cent.
  *Note, 28 December 2026:* by 2025 the loan-to-value cap set the loan, so that share would
  be 47.1 per cent with no grant at all. The result stands as the bet was worded.
- **Neither.** Correcting for which flats sold would change the answer by more than
  3 points. Result: 2.2 points.
- **Neither.** Two correction methods would agree within 2 points. Result: 4.8 points
  apart with method B built as sealed, between the pass and fail lines; most other
  reasonable cell choices put it past the 5-point fail line.
- **Held.** Median income would cross the frozen grant ceiling within the window.
  Result: it crossed between 2022 and 2023 (8,904 then 9,646 dollars a month).

## Where did the GST rises actually show up in prices?

[The 2023 and 2024 GST rises reached water prices in full; headline CPI is too noisy to show either](/economics/2026-09-08/).
Sealed 4 September 2026. Revisit 8 September 2027.

- **Failed.** Taxed and untaxed prices moved in parallel before the rises, so they
  could be compared. Result: they did not, and the main design was declared invalid
  before it produced a number.
- **Failed.** The national index would show a January step close to the tax rise.
  Result: neither year did.
- **Void.** The 2023 and 2024 estimates would agree within 0.3 points. Result: not
  scored, because the current index changed its basket in January 2024, so that year's
  step mixes the tax rise with the basket change. On All Items, which includes
  GST-exempt rents, they were 0.45 apart, which would have been Neither; on All Items
  less accommodation, 0.086 apart (not a re-run, not scored).
- **Held, with a caveat.** The 2007 mid-year rise would show a step of at least 1.4
  per cent. Result: it did, but most of it was the 2007 property boom.
- **Neither.** Some, but fewer than half, of price categories would over-shoot the
  tax. Result: 6 of 162 did; no verdict was recorded against the sealed wording.
- **Failed.** Januaries with no tax change would show no step. Result: the five sealed
  Januaries without a tax change (2019, 2020, 2022, 2025 and 2026) moved by amounts
  similar to 2023 and 2024, so the tax years could not be told apart from them, and no
  national figure for how much of the GST reached prices could be published.

## Before the rule existed

The four COE pieces were written before this site sealed predictions in advance.
They are not scored here, and they are not retrofitted with predictions after the
fact.

## What this page will not do

It will not gain a prediction written
after the data was seen. When a piece is re-scored against newer data, the result
is added here whichever way it comes out.

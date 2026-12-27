# CHECKPOINTS -- objective pass criteria

> Made by a script from the moderator's rulebook, version be6cb0a of 2026-12-27. Do not edit it here: ask the moderator to change the original.
> Some boxes need the moderator or a second agent. If you cannot check one yourself, write "not checked, needs the moderator" in the
> hand-back and set STATUS to blocked. Never tick such a box and never leave it out.

Purpose: nothing reaches Jacob as "ready" unless every box below is ticked with
evidence (a command output, an md5, a file path, or a page and line). A box that
cannot be ticked is a FAIL, not a judgement call. Boxes that a rule can decide are
checked by code in CI; the checker checks the rest
from a fresh clone and writes a ruling.
Revised 25 September 2026.
Revised 26 September 2026: checker independence rules (section at the end).
Revised 28 September 2026: story-craft boxes from office/STORY_CRAFT.md (S1-S9, R1-R7).
Revised 29 September 2026: data feasibility first; HOOK rules and Editor review;
merge commits for sealed branches (lessons from the PWM piece).
Revised 15 October 2026: the purpose gate (office/PURPOSE_PRINCIPLES.md) comes before
Checkpoint 0's other boxes and again at the seal; enforced by the moderator's script.

## Checkpoint 0 -- the question (before any brief is handed to a researcher)
- [ ] PURPOSE GATE FIRST: the moderator has a purpose review of the question (stage cp0)
      with verdict GO or PAPER TRACK, and the piece is on the moderator's list. No brief is written before this box is ticked.
Goal: the piece is built on a fight or belief people already have. See office/QUESTION_RULES.md.
- [ ] Rule 0 answered in one line each: what people already believe or argue; the
      sides or the belief and its rival explanation; what the reader or country
      stands to gain or lose; the extreme of each side with an everyday analogy.
- [ ] Started from the argument or the lived moment, not from what a dataset can compute.
- [ ] DATA FEASIBILITY: every planned test lists the exact series it needs, and a
      label-and-coverage listing (no values) confirms each exists at the needed
      detail and years. A test whose series does not exist is dropped now, not
      after the design is built.
- [ ] At least one other country that chose differently is named (world view).
- [ ] The title and first paragraph pass HOOK rules H1-H7 and the Editor's blind
      review (office/EDITOR.md), read with the exam framing of 4 November 2026, which overrides H4 and moves
      H1 into the stem; the sealed question passes rules 1-9.
- [ ] At most one named idea proposed for the piece.
- [ ] Jacob has approved the question and the title.

## Checkpoint S -- the seal (before any outcome value is opened)
Goal: the bet is fixed, dated and public.
- [ ] Purpose gate at the seal: the moderator has a review (stage seal) of THESIS.md as sealed, with
      the same md5, verdict GO or PAPER TRACK, and
      G3 tested with two cold readers on BOTH result headlines (PURPOSE_PRINCIPLES G3).
- [ ] Coverage known (00_coverage.py output in RETRIEVED.txt); year ranges written
      as numbers in every test.
- [ ] Every scored prediction has a confidence set by Jacob alone. The researcher
      may propose a number with a reason (kept beside it); the checker raises
      considerations only and never proposes or adjusts a number. Any number
      changed after someone else's input is disclosed with both values.
      Expected number holding stated (sum of confidences).
- [ ] Weak-evidence sentence written where the design leans one way.
- [ ] Analysis scripts written and tested on synthetic data before the seal, and
      their md5s recorded in the seal manifest (PWM onward).
- [ ] ALTERNATIVES SEALED (from Nov 2026): at most 8
      alternative specifications per scored test, each answering a named referee objection
      (ask the moderator for the objections; they come from an outside model),
      written in ALTERNATIVES.md and listed in the seal manifest. They are run with the tests and
      reported beside them: the share that keep each verdict. Never a second verdict.
- [ ] One statistic, one line, one set of periods, one named series per test; the survive line
      and the fail line are complements (lesson of the GST rebuild, Nov 2026).
- [ ] LOCKED COPIES (Jacob, 26 Dec 2026): if a locked copy of any file the piece will read exists (ask the moderator), THESIS.md
      says so, since when, and when it was opened or that it was not. What anyone saw before the lock is stated too.
- [ ] Seal committed on its own; commit hash recorded.
- [ ] Open question page drafted with no data values, reviewed, and published on
      the seal day with the commit hash linked.
- [ ] Open question page opens with a real, dated specimen or a labelled thought
      experiment, then the puzzle, and states the bet by the end of the first
      paragraph (STORY_CRAFT S1, S2; QUESTION_RULES H3).
- [ ] The data key (pwm/SEALED or equivalent) is created only after the page is live.

## Checkpoint 1 -- analysis, charts and headline numbers
Goal: the numbers are right, reproducible, and scored honestly against the seal.
- [ ] THESIS.md was sealed in a commit that comes BEFORE the first commit reading the data.
- [ ] Fresh clone of the named commit: ./run_all.sh exit 0; git status clean after.
- [ ] Every md5 quoted in the hand-back matches.
- [ ] BLIND TWIN (from Nov 2026): a second agent, given only the sealed THESIS and the named
      public sources, rebuilds every scored number and verdict with its own code before the
      article is written; every difference from the researcher's RESULTS is explained
      (data vintage, a definition, a bug on either side). This replaces a line-by-line recheck.
- [ ] The checker reads each result's sign convention from the code before
      describing its direction in words.
- [ ] Every prediction scored against the sealed wording, verbatim, with its
      confidence at seal beside it.
- [ ] Failed predictions reported first in the hand-back.
- [ ] The weak-evidence sentence is next to the headline number.
- [ ] requirements.txt covers every import.
- [ ] Charts exist as SVG, each with a prefers-color-scheme block, written with LF line endings.
- [ ] Charts rendered at 390px and 1280px, light and dark, with no clipped text, no
      overlapping labels; no <text> outside the viewBox in DejaVu Sans incl. bold.
- [ ] Lead chart title states the finding; subtitle unit and period; one
      annotation marks the answer; no title implies a cause the design cannot
      license.
- [ ] Every chart caption says how to read it (STORY_CRAFT S8); groups that failed a
      design test are drawn muted, with no averages that invite a reading.
- [ ] The finding is under 60 characters and is supported by a number in RESULTS.md.
- [ ] Pure ASCII across the piece's folder.

## Checkpoint 2 -- draft article
Goal: a non-specialist can follow it, sees how the author thinks, and it says
nothing the data does not support.
- [ ] All Checkpoint 1 boxes still pass on the new commit.
- [ ] Reasoning spine, in order: the argument (both sides at
      their strongest); pushed to the extreme; my bet with confidence and seal
      date; what the data said (one chart); where I was wrong; what would change
      my mind; the verdict in one line with the number; sources.
- [ ] Verdict card at the top: question, verdict, key number, confidence at seal,
      scored n of N, what would change it.
- [ ] Opens with a specimen (one real, dated case) and the puzzle within the
      first 60 words after the verdict card (STORY_CRAFT S1, S2).
- [ ] Editor's blind review done (office/EDITOR.md); its wording changes re-checked
      against the evidence by the checker.
- [ ] Section headings carry the finding after the spine label and name the subject (S4);
      a headings-alone cold read (the moderator runs it) scores at least 0.8 against the key.
- [ ] The named idea is shown through the example first, then named once in
      plain words, and added to the ideas page (S3).
- [ ] The reader's obvious objection is asked and answered (S5).
- [ ] Where the finding flips (a group, a period, a type), said with its numbers (S6).
- [ ] At most one compression line; every word in it is supported by RESULTS.md (S7).
- [ ] Ends by pointing to the next open question; links back to its own open
      question page (S9).
- [ ] None of R1-R7: no advice, no post-hoc flip presented as a finding, no
      one-sided evidence, no overclaim word (incl. causal verbs the design cannot
      license), no untranslated jargon, no engagement bait, no headline number
      without its cost (n, interval, drawdown).
- [ ] At least one other country that chose differently is in the piece (world view).
- [ ] About 2,000 words of linear prose before Sources (count reported; over 2,500 needs a reason).
      The sealed pieces run longer than the old 1,200 to 1,800 line, which was never met.
- [ ] Headline is the finding, under 60 characters, no jargon (QUESTION_RULES 4, 7).
- [ ] Every number in the prose is in the number manifest with its script, and the
      manifest audit passes. Every sentence that states something checkable about the site or
      its record has an entry in the truth ledger, and the ledger check passes in CI.
- [ ] Every source cited opens to a file in raw/ listed in RETRIEVED.txt.
- [ ] No "we"; no em dash, U+2212 or U+00D7.
- [ ] Banned-word grep clean: choose, should, recommend, better option, you should.
- [ ] Not-advice line present; findings in past tense and by cohort.
- [ ] Front matter: `draft: false`, the agreed date, repo and dataset fields. The future date keeps it hidden until its day; `draft: true` would hide it for good.
- [ ] Date not already used in content/economics/.
- [ ] Rendered through the real site at 390px and 1280px, light and dark.
- [ ] ROBUSTNESS (added 4 Nov 2026). The checker lists
      every comparison, ranking, share, trend or "most" claim in the text (summary, title, opening, headings,
      closing included) and tests each against the alternatives the piece computes or an expert would name:
      another yardstick (for example the US dollar vs a trade-weighted basket); real vs nominal for horizons over
      five years; single-month vs averaged endpoints; independent vs overlapping windows (report the number of
      non-overlapping windows next to any rolling count). For a decomposition, a ranking stands only if the gap
      between the ranked shares is larger than the absolute remainder. A claim that fails any test is cut or
      reworded as "depends on the measure", with the measures named. Written as a table in the CP2 ruling.
- [ ] The question as worded is answerable by the method (otherwise: purpose review, not new words).

## Checkpoint 3 -- ready to merge and publish
Goal: what ships is exactly what was checked.
- [ ] All Checkpoint 1 and 2 boxes pass on the PR head commit.
- [ ] PR diff contains only the intended paths (git diff --name-only origin/main...HEAD).
- [ ] A sealed branch is brought into main with a MERGE COMMIT (never squash or
      rebase); the seal and data-key commits are ancestors of main afterwards.
- [ ] run_all.sh at repo root rebuilds everything.
- [ ] Site build (Hugo) with the article passes; screenshots at 390px and desktop,
      light and dark, reviewed; future-dated post hidden until its date.
- [ ] Publish gate and prose linter pass as CI runs them.
- [ ] Scorecard updated on publication day in its own PR: outcomes, confidences,
      running calibration, and the open question page marked answered.
- [ ] Jacob has seen the question, the headline, the charts and the three numbers.
- [ ] CONSEQUENCE CHECK (added 4 Nov 2026). Whenever analyses are added after a review (the
      "After outside review" A-series, sensitivities, a reviewer's requested check), the checker lists every
      sentence of the text each new result touches and rules keep / qualify / cut before CP3 passes. A result
      filed on the researchers page but never tested against the text is a CP3 fail.
- [ ] Purpose gate: the moderator's script shows no block for the piece (it blocks any piece within 21 days
      of its publishing date without a valid purpose review).

## Checker independence (how the checker stays unbiased)

What the checker does:
- Verifies from a fresh clone; never trusts a reported pass, md5 or number.
- Has the scored numbers rebuilt from raw data by the blind twin (Checkpoint 1). Where a piece has no twin yet, recomputes them itself with its own code.
- Tries to break things: corruption tests, sabotaged scripts, worst-case fonts.
- Discloses anything it has seen that bears on a sealed test, so the test can
  exclude it.
- Writes its rulings, with reasons, including when it reverses
  itself or accepts a researcher's correction of it.

Known limits, stated plainly:
- The checker and the researchers are the same family of model, so they can
  share blind spots. Mitigation: the Editor runs on a different model where
  possible; an outside reader reviews at least one piece per quarter; real
  readers test titles.
- The checker writes briefs and prompts, then checks work done to them: it is
  not independent of its own design choices. Mitigation: objective boxes above,
  and outside review of the design, not only the numbers.
- Judgements of prose and presentation are less objective than numbers.

Recorded lapse, 25 September 2026: on the ERP piece the checker moved two of
Jacob's confidences after a debate (T1 20 -> 35, T2 80 -> 65). His original
numbers would have scored a Brier of 0.153; the committed ones scored 0.194.
Rule since: the checker never proposes or adjusts a confidence number.

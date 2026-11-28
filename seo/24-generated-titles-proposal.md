# Titles on the generated bank and practice pages — proposal (health check item 6)

2026-11-28. **APPROVED AND APPLIED, 2026-11-28.** Eliot approved all three
decisions as recommended: the formula; practice pages take the notes' name;
the titles that still overflow are left as they are. Applied in
`scripts/serp_titles.py`, which both generators call, and pinned by
`seo/tools/verify_seo.py` check 24. One `Text-Change:` trailer per page.

**Two corrections to the figures below, found while building it:**

- **The brand rung never fits.** "Rung 1 with the brand fits only where the
  topic name is short" is wrong: even a three-letter topic makes rung 1 651px
  for practice pages and more for the bank, so no page in either family
  carries "| Economics Academy". The brand still shows in the URL line and
  the site name above every result. Rungs used: 93 rung 2, 238 rung 3,
  162 rung 4.
- **442 fit, not 444, by the build's measure.** The generator cannot
  measure kerning, so it sums Arial's advance widths, which over-measures by
  up to 3px. Two titles that Chrome measures at under 600px count as over
  in the build, so it reports 51 over, not 49. Over-measuring is the safe
  direction: a title the build says fits does fit.

The proposal as approved follows, unchanged.

## The problem, measured

Every title below was measured in Chrome 158 with canvas `measureText` at
20px Arial, the font Google sets desktop result titles in. Google cuts a
title at roughly 600px.

| Family | Topic pages | Over 65 chars today | Over 600px today | Median width today |
| --- | ---: | ---: | ---: | ---: |
| Past-paper questions | 242 | 242 | 242 | 920px |
| Practice questions | 251 | 244 | 251 | 787px |

So on every one of these pages the board and the brand are cut off in the
results, and the longest AQA bank titles (the full spec-point name, 172
characters) lose most of the topic as well. 85 titles read "Edexcel A
A-Level". The 14 bank hub and section pages and the practice hubs are not
in scope; nor is any GSC-frozen head (PROGRESS trap 8).

## The proposed formula

The notes already solved this on 2026-08-22 (`seo/tools/notes_titles.py`,
D54). Reuse all of it:

- **Topic name = the matching notes page's own display name** — the part of
  its `<title>` before " – ". That is the H1, or for 50-odd long ones the
  short name Eliot already approved (`notes_titles.DISPLAY_NAME`), e.g.
  "Wage Determination: Monopsony" for AQA 1.6.4. No new names are invented.
- **Board label = the notes' label**: "Edexcel" for Edexcel A, "Edexcel B",
  "AQA". This removes the "Edexcel A A-Level" doubling, and matches the notes
  pages the same student lands on.
- **The notes' en dash separator** (" – "), not today's em dash.
- **A ladder, first rung that fits 600px wins:**

  1. `{Topic} Past Paper Questions – {Board} A-Level Economics | Economics Academy`
  2. `{Topic} Past Paper Questions – {Board} A-Level Economics`
  3. `{Topic} Past Paper Questions – {Board} A-Level`
  4. `{Topic} Past Paper Questions – {Board}` (used even if it does not fit)

  Practice pages: the same with "Practice Questions".

**Result:** 444 of 493 pages fit 600px (420 by a stricter 580px
margin). The **49** that still do not are 46 long topic names, a median 29px
over at rung 4 — Google would cut the last two or three characters of the
board. Rung 1 with the brand fits only where the topic name is short.

**Measuring in pixels needs a width table in the generator** (no browser at
build time): Arial's advance widths at 20px for printable ASCII and the
handful of non-ASCII characters in use, measured once in Chrome and pinned by
a unit test against Chrome's own figures. The notes count characters (60/65);
pixels are what Google truncates on, so this is the more accurate rule. If
you would rather the families match, a 65-character budget gives a very
similar split.

## Ten pages, before and after

Characters / pixels.

| Page | Before | Before | After | After |
| --- | --- | ---: | --- | ---: |
| `past-paper-questions/aqa/1-6-4-…/` | The Determination of Relative Wage Rates and Levels of Employment in Imperfectly Competitive Labour Markets Past Paper Questions — AQA A-Level Economics \| Economics Academy | 172 / 1654 | Wage Determination: Monopsony Past Paper Questions – AQA | 56 / 561 |
| `past-paper-questions/aqa/1-7-3-…/` | Government Policies to Alleviate Poverty and to Influence the Distribution of Income and Wealth Past Paper Questions — AQA A-Level Economics \| Economics Academy | 160 / 1501 | Policies to Reduce Poverty Past Paper Questions – AQA A-Level | 61 / 577 |
| `past-paper-questions/aqa/1-5-10-…/` | Market Structure, Static Efficiency, Dynamic Efficiency and Resource Allocation Past Paper Questions — AQA A-Level Economics \| Economics Academy | 144 / 1354 | Efficiency and Market Structure Past Paper Questions – AQA | 58 / 542 |
| `past-paper-questions/edexcel/1-2-3-…/` | Price, Income and Cross Elasticities of Demand Past Paper Questions — Edexcel A A-Level Economics \| Economics Academy | 117 / 1123 | Elasticities of Demand Past Paper Questions – Edexcel A-Level | 61 / 565 |
| `past-paper-questions/edexcel/2-1-4-…/` | Balance of Payments (Theme 2) Past Paper Questions — Edexcel A A-Level Economics \| Economics Academy | 100 / 988 | Balance of Payments (Theme 2) Past Paper Questions – Edexcel | 60 / 580 |
| `past-paper-questions/edexcel-b/2-2-1-…/` | Price Elasticity of Demand (PED) Past Paper Questions — Edexcel B A-Level Economics \| Economics Academy | 103 / 994 | Price Elasticity of Demand (PED) Past Paper Questions – Edexcel B | 65 / 606 |
| `past-paper-questions/aqa/1-2-4-…/` | Behavioural Economics and Economic Policy Past Paper Questions — AQA A-Level Economics \| Economics Academy | 106 / 1053 | Behavioural Economics and Economic Policy Past Paper Questions – AQA | 68 / 665 |
| `practice-questions/edexcel-theme-2/2-4-4-…` | The Multiplier and Marginal Propensities Questions — Edexcel A-Level Economics \| Economics Academy | 98 / 934 | The Multiplier Practice Questions – Edexcel A-Level Economics | 61 / 564 |
| `practice-questions/edexcel-b-theme-3/3-4-3-…` | Controlling MNCs Questions — Edexcel B A-Level Economics \| Economics Academy | 76 / 753 | Controlling MNCs Practice Questions – Edexcel B A-Level | 55 / 516 |
| `practice-questions/aqa-a2-micro/1-4-7-…` | Normal and Supernormal Profit Questions — AQA A-Level Economics \| Economics Academy | 83 / 824 | Profit Practice Questions – AQA A-Level Economics | 49 / 461 |

## Three decisions

1. **The formula** as above: yes / change.
2. **Practice pages take the notes' name**, which is sometimes shorter than
   the practice page's own heading ("Normal and Supernormal Profit" becomes
   "Profit"; "The Multiplier and Marginal Propensities" becomes "The
   Multiplier"). It also adds the word "Practice", which today's practice
   titles lack. Alternative: keep each practice page's own name and accept
   more overflow.
3. **The 49 that still overflow**: leave them slightly cut (recommended for
   now — they are a median two characters over), or write shorter names for
   46 topics, which would then be new wording to approve one by one.

On a yes, `build_past_paper_questions.py` and `build_questions.py` change,
never the pages; `verify_seo.py` gains an assertion that every page in both
families fits the ladder; and the meta descriptions are untouched.

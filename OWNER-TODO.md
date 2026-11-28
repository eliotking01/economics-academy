# Owner To-Do — things only Eliot can do

**Do next: 4 items. Soon, before the spring term: 8 items.**
**The most important: Request indexing on the ten AQA notes pages Google
still reports as `noindex`** — the tag came off in August and Google has not
been back since May–July, so ten real pages are out of the index for a
reason that no longer exists. One day's manual quota.

Kept out of the published site via `_config.yml`. **One prioritised list**,
consolidated 2026-08-16 at the end of the site-wide overhaul,
**re-consolidated 2026-08-22**, when it absorbed the three lists the 21 August
audits left behind — `seo/13-gsc-manual-todo-2026-08-21.md`,
`seo/15-notes-seo-manual-todo-2026-08-21.md` and
`seo/18-notes-content-approval-2026-08-21.md` (SUPERSEDED banners; nothing
still open lives only there) — **again 2026-08-26** in the September
clean-up, when the finished build logs (now `_archive/FLASHCARDS_PROGRESS.md`,
`_archive/PAST-PAPERS-PROGRESS.md`, `_archive/QA_FIXES_PROGRESS.md`) and the
audit handover in `docs/audit/PROGRESS.md` gave up their open items to this
file, and **again 2026-11-28** in the November health check, item by item
with Eliot: done items moved to "Done", dropped ones to the dated note under
"Dropped", and everything kept re-dated. Items are in priority order within
each group.

**Things that are already *wrong* still go in `docs/REVIEW-NOTES.md` (site) or
`docs/CONTENT_ISSUES.md` (flashcards), not here.** This file points at the
decisions waiting in those logs; it does not repeat them.

## Do next — this week (re-dated 2026-11-28)

- [ ] **Request indexing for the ten AQA notes pages still under "Excluded by
      'noindex' tag" — 10 minutes.** You said you would at the health
      check's Gate A (2026-11-27). The tag was removed in August; their
      `Last crawled` dates run from 24 May to 13 July 2026, so the verdict
      describes pages that no longer exist and there is nothing to fix in the
      repo (`seo/23-health-check-2026-11-27.md` §2). Check first whether the
      August validation is still open — if it is, let it finish rather than
      starting another. The ten, from the 2026-11-27 export:

      1. `/revision-notes/aqa-a2-macro/2-5-2-supply-side-policies.html`
      2. `/revision-notes/aqa-a2-micro/1-4-8-technological-change.html`
      3. `/revision-notes/aqa-a2-micro/1-6-6-the-national-minimum-wage.html`
      4. `/revision-notes/aqa-a2-micro/1-4-7-profit.html`
      5. `/revision-notes/aqa-a2-micro/1-3-5-the-determination-of-equilibrium-market-prices.html`
      6. `/revision-notes/aqa-a2-micro/1-1-3-economic-resources.html`
      7. `/revision-notes/aqa-a2-micro/1-8-10-government-failure.html`
      8. `/revision-notes/aqa-a2-micro/1-1-5-production-possibility-diagrams.html`
      9. `/revision-notes/aqa-a2-micro/1-2-2-imperfect-information.html`
      10. `/revision-notes/aqa-a2-micro/1-5-2-the-objectives-of-firms.html`

- [ ] **Request indexing for the three question-bank pages still not indexed
      — 5 minutes, the next day's quota.** This was seven pages in August;
      four are indexed in the 2026-11-26 export. The three left, in the
      original priority order:

      1. `/past-paper-questions/aqa/1-3-4-price-elasticity-of-supply/`
      2. `/past-paper-questions/edexcel/3-4-6-monopsony/`
      3. `/past-paper-questions/aqa/1-8-5-merit-and-demerit-goods/`

- [ ] **One 30-second check in Kit**: confirm "double opt-in" (the
      confirmation email) is ON for form 9803307 — it's Kit's default, and
      the home page already promises "You will get a confirmation email
      first".
- [ ] **Send yourself a test signup** on the live home page and confirm the
      confirmation email arrives and you appear as a subscriber in Kit. This
      is the only thing that proves the form works end to end.

## Soon — before the spring term (re-dated 2026-11-28)

- [ ] **Fix the Open Graph image — 30 minutes.** `og-image.png` is the logo at
      1200×1200, but every page declares `twitter:card = summary_large_image`,
      which wants ~2:1, so shared links render as a cropped logo. Make a
      1200×630 image — site name, "A-Level Economics Revision Notes", the
      board names, clean background (Canva will do it) — save it as
      `og-image-wide.png` and Claude Code wires it in and bumps the
      cache-busting `?v=`. Item 7 of the November health check is waiting
      on this file. Per-topic OG images are a generator job for later and
      need your design call first.
- [ ] **Backlinks** — realistic, white-hat only: tutor directories (First
      Tutors, Tutor Hunt), university alumni pages; when emailing schools or
      teachers, link the notes hub, not the tutoring page. With the Google
      Business Profile dropped (2026-11-28), this is the one authority lever
      left for the tutoring queries.
- [ ] **Optional, alongside the backlinks line above: The Tutors'
      Association.** Membership has a fee and gives a directory listing
      and a badge — your call whether the badge earns it. First Tutors
      and Tutor Hunt free listings are already named above.
- [ ] **OCR A Level Paper 3, June 2023 — the question paper is missing.** Both
      PDFs at that path are the mark scheme, byte-identical (re-checked
      2026-11-28: still identical). Download H460/03 June 2023 from OCR and
      save it over the existing question-paper filename. No URL, link or
      sitemap change.
- [ ] **Check the economics of the glossary's authored definitions.**
      `_working/glossary/authored-review.md` lists the 138 definitions written
      *for* the glossary rather than lifted from the notes — the only wording
      on the site that is not the notes' own. Correct anything wrong in
      `glossary-data/authored.json`; Claude Code re-runs the extractor and
      builder.
- [ ] **URL-inspect two or three of the PDFs in "Duplicate without
      user-selected canonical" — 10 minutes, before the next Search Console
      read.** 81 PDFs sit there (August: 8), 64 of them crawled in November;
      Google has decided they duplicate some other URL and the export does
      not say which. The inspection's "Google-selected canonical" line will.
      (`seo/23-health-check-2026-11-27.md` §2, the `pdfs.xml` decision.)

- [ ] **A Lessonspace screenshot for the tutoring page — 10 minutes.** One
      image of a lesson whiteboard, no student name visible. It shows a
      parent what "online lesson" actually means; no ranking claim. Claude
      Code places it in How It Works with proper sizing and a WebP twin.
      Kept by Eliot, 2026-11-28.
- [ ] **The audit's five held items — their gate has passed.** Wave 3.4,
      4.7, 4.8, PH05-019/020/021 and PH03-049 step 2 were held from
      2026-08-14 on the day-45 Search Console re-measure (D45 — a
      measurement-integrity hold, not a risk hold). That read is done: the
      November read in `seo/23-health-check-2026-11-27.md` §2 answers it.
      Kept by Eliot, 2026-11-28: tell Claude Code to pick them up, one at
      a time. The list and its reasoning:
      `docs/audit/PROGRESS.md`, the 2026-08-14 handover ("What is left, and
      there is nothing else").

## Content work — your judgement, at your pace

Everything here changes a word a student reads, so each page needs your
explicit yes and the wording is yours. Claude Code does the markup, the
rebuild and the checks. All kept on 2026-11-28.

- [ ] **Expand the seventeen thin pages.** None expanded as of 2026-11-28;
      kept by Eliot the same day.
      Under 500 words in `<main>` against a site median of 741 and
      competitor pages of 1,200–2,000. Twelve are AQA micro, which makes it
      a section-level project rather than seventeen decisions. Per page:
      expand, merge into a neighbour, or leave it because the spec point
      genuinely is that small — **do not pad for word count**; a longer bad
      page ranks worse than a short good one. Thinnest first (words in
      `<main>`, measured 2026-08-21 by `seo/tools/notes_baseline.py`):

      | Page | Words |
      | --- | ---: |
      | `aqa-a2-micro/1-1-2-the-nature-and-purpose-of-economic-activity` | 300 |
      | `aqa-a2-micro/1-4-1-production-and-productivity` | 345 |
      | `aqa-a2-micro/1-5-1-market-structures` | 367 |
      | `aqa-a2-micro/1-2-2-imperfect-information` | 368 |
      | `aqa-a2-micro/1-4-8-technological-change` | 372 |
      | `aqa-a2-micro/1-1-4-scarcity-choice-and-the-allocation-of-resources` | 390 |
      | `edexcel-theme-1/1-3-3-public-goods` | 399 |
      | `aqa-a2-micro/1-1-3-economic-resources` | 404 |
      | `edexcel-theme-4/4-2-1-absolute-relative-poverty` | 432 |
      | `edexcel-theme-1/1-2-1-rational-decision-making` | 442 |
      | `edexcel-theme-4/4-4-1-role-of-financial-markets` | 448 |
      | `edexcel-theme-1/1-1-2-positive-normative-statements` | 450 |
      | `aqa-a2-micro/1-5-8-the-dynamics-of-competition-and-competitive-market-processes` | 451 |
      | `edexcel-theme-4/4-1-3-pattern-of-trade` | 453 |
      | `aqa-a2-micro/1-2-4-behavioural-economics-and-economic-policy` | 465 |
      | `aqa-a2-micro/1-6-6-the-national-minimum-wage` | 477 |
      | `edexcel-theme-1/1-1-3-the-economic-problem` | 485 |

      Four pages will visibly improve the moment you do, because they have
      only one section and so a one-item "On this page" list:
      `aqa-a2-micro/1-6-3-wage-determination-perfectly-competitive-labour-markets`,
      `aqa-a2-micro/1-6-6-the-national-minimum-wage`,
      `edexcel-theme-4/4-4-1-role-of-financial-markets`,
      `edexcel-theme-4/4-4-3-role-of-central-banks`. After each page:
      `python3 scripts/build_notes_pages.py`, then
      `python3 seo/tools/rewrite_notes_meta.py --apply` (refreshes its
      `dateModified`), then `python3 scripts/extract_glossary.py && python3
      scripts/build_glossary.py`.

- [ ] **Place the diagrams.** 72 of the 166 topic pages carry no image or
      inline SVG, and diagram/graph queries are 7–9% of your impressions — the
      third-largest pattern in your Search Console data. The 72-row table —
      page, matching diagram already on disk, suggested action — is §7 of
      `seo/17-notes-seo-audit-2026-08-21.md`: **43 to place** (the PNG already
      exists in `images/diagrams/`), **9 to draw** (consumption function,
      accelerator, total/average/marginal product, competition spectrum, a
      discriminating employer's MRP, bond price v yield, terms of trade v
      export revenue, unit labour costs, monetary transmission mechanism),
      **20 need none**. Start with the 43; `comparative-advantage.png` first —
      it exists, it is drawn, and it is on no page at all (Edexcel 1.1.5 and
      4.1.3, AQA 1.4.2 would all use it). Work down in theme order marking
      each "place", "draw" or "not needed". Convention in
      `revision-notes/CLAUDE.md`: `diagram-figure` / `-image` / `-caption`, a
      caption opening `Figure N:`, real alt text, `width` and `height`, and
      the first image on a page never `loading="lazy"`;
      `verify_image_dimensions.py` and `verify_diagram_geometry.py` catch a
      wrong dimension.
      The audit kept its own gap list for the flashcard SVG set:
      `docs/audit/findings/PH08-047b-missing-diagrams.md` — 21 diagrams /
      43 panels, reviewed via `_archive/working/diagram-review/`; six of
      the panel counts are inferred rather than viewed (flagged red on
      the sheet), so confirm those before pricing any drawing work.
- [ ] **Ten spec-required topics the notes never cover** — found while
      writing the flashcards, where the cards had to stay notes-grounded
      (full context: `_archive/FLASHCARDS_PROGRESS.md`, "Candidate notes
      additions"): national happiness (2.1.1); the Bank of England MPC and
      the Great Depression/2008 responses (Edexcel 2.6.2); maximum wages,
      public-sector wage setting and current labour-market issues (Edexcel
      3.5.3); advantages of wage discrimination (AQA 1.6.7); the L-shaped
      LRAC (AQA 4.1.4.5); saving determinants (AQA 2.2.3); UK income/wealth
      distribution data (AQA 1.7.1); cooperation vs collusion (AQA 4.1.5.5);
      exchange rates and FDI (Edexcel 4.1.8g); the Single European Market
      (AQA 2.6.2). New economics prose, so each is yours to write or
      commission; several overlap the thin-pages list above.
- [ ] **Decide the open economics findings in `docs/REVIEW-NOTES.md`.** Each
      needs an explicit instruction before a page is touched. **Read the log,
      not a list here:** the list this item used to carry was written
      2026-08-22 and went stale — findings N-Q22 to N-Q26 have been logged
      since, and several have been resolved, each with its own status line
      under its ID. As of 2026-08-22 the open ones were N-Q7, N-Q8 (AQA
      `2-2-2`), N-Q11, N-Q12–N-Q14, N-Q16–N-Q20, C4, C5, G4 and G1
      (`/contact.html` not indexed — a content decision); check each
      against the log's current status before deciding. `docs/CONTENT_ISSUES.md`
      (flashcards) is the other log — in August its one open item was
      **#37**, five flashcard alt texts still describing single-panel
      versions of two-panel SVGs.
- [ ] **Fourteen definitions you have already written are invisible to the
      glossary — optional, about an hour.** Five pages carry a definition
      under a plain `<strong>Term:</strong>` rather than a `key-definition`
      chip, so `extract_glossary.py` cannot see it: `aqa-a2-micro/1-1-2-…`
      (Needs, Wants), `1-1-3-economic-resources` (Goods, Services, Renewable
      and Non-renewable resources), `1-6-4-…` (Monopsony power, Trade unions),
      `edexcel-theme-2/2-4-2-injections-withdrawals` (Investment, Government
      Spending, Exports, Savings), `2-4-3-…` (Short-run and Long-run
      equilibrium). Converting them is markup, not wording, and lets
      `Monopsony` come out of `authored.json`; several need a `rewrite` rule
      in `curation.json` because they open "These are…", which is the
      judgement part. Improves the glossary rather than search, so the smaller
      prize.
- [ ] **Skim what the notes audit applied without asking, and veto anything
      that reads wrong** — items 2, 4–6 and 10–12 of
      `seo/18-notes-content-approval-2026-08-21.md`: the 36 titles that use a
      page's own short display name; the nine chrome strings ("Updated", "On
      this page", "Related topics", "Studying AQA instead?", "Written by",
      "About the author", …); the two Edexcel "Balance of Payments" titles
      (kept distinct by theme label — recommended leave); the 20 descriptions
      that run 159–168 characters (recommended leave — the only fix is 20
      hand edits); the trimmed Theme 3 hub title; the seven rewritten hub
      descriptions, which are Claude's sentences on your facts. Each is a
      one-line change if you want it different.

## Newsletter, ongoing

- [ ] Decide a realistic sending rhythm — even one email per half-term is
      fine; the page promises "occasional", so anything beats silence. When
      you do, the 166 topic pages have a ready slot for a one-field signup
      (a comment in `scripts/notes_extras.py`, `tail_blocks()`, between the
      author and the services sentence) — say the word and it can be built.
- [ ] First email idea: new-resource roundup (flashcards, question finder,
      glossary) — the six home-page cards are effectively the draft.
- [ ] Optional, ~5 minutes: a one-email welcome automation in Kit (Automate →
      Visual Automations → trigger "Joins a form" → Send email). The free
      plan includes exactly one automation. Not required.

## Ongoing habits (the maintenance routine)

- **New or reworked page goes live → request indexing** for it in Search
  Console (paste URL in the top bar → "Request indexing"). The sitemap
  updates automatically at build time; the manual request just speeds Google
  up.
- **Note the date whenever you rank-check** — in the "Rank-check log" at the
  bottom of this file, ten seconds. Every Search Console figure in the August
  audits carries a caveat because nobody wrote down when the site was being
  searched by the people building it; brand queries were 2.7% of impressions
  but 51% of clicks. A line here is what lets an October export be read
  rather than second-guessed.
- **Glance at Search Console monthly**: Performance for clicks/position
  trends, and Pages → "Why pages aren't indexed" for anything unexpected.
  When something there looks wrong, **check the `Last crawled` date on the row
  before believing the verdict** — the report lags by days and routinely
  describes a version of a page that no longer exists. Exporting the CSVs into
  a dated folder under `seo/gsc-exports/` and running
  `python3 seo/tools/gsc_reconcile.py <folder>` does that check for you, and
  will say plainly which verdicts contradict the repo. Read `revision-notes`
  and `practice-questions` separately (Indexing → Sitemaps → the per-sitemap
  "See page indexing" icon) and ignore the site-wide total, which the 283
  exam-board PDFs drag down.
- **Never request a validation until the fix is live and you have checked it
  live yourself.** A failed validation costs a fortnight. And **never validate
  "Not found (404)"**: all ten URLs correctly return 404 and the validation is
  guaranteed to fail.
- **Never edit generated pages by hand** (Claude knows which are which — if
  in doubt, ask before editing anything under revision-notes/, flashcards/,
  practice-questions/ or the glossary).
- **Content mistakes you spot** go in docs/REVIEW-NOTES.md (site) or
  docs/CONTENT_ISSUES.md (flashcards) rather than being fixed on the spot,
  so every wording change stays deliberate.

## Already scheduled

Every dated read the August audits set (the ~20–22 September reads, the
1 October re-export and `pdfs.xml` decision, the early-November term-time
export) was answered by the one November read — see "Done", 2026-11-27.

- [ ] **The next Search Console read — no date set yet; pick one.** Same
      method as the November read (`seo/23-health-check-2026-11-27.md` §2:
      export into a dated folder under `seo/gsc-exports/`, then
      `python3 seo/tools/gsc_reconcile.py <folder>`). Two things are already
      waiting on it: **re-decide `sitemaps/pdfs.xml`** (kept on 2026-11-27
      because its trigger was not met — 23 of the 283 indexed, not 11), and
      read the URL-inspect results from "Soon" against the 81 duplicate PDFs.
- [ ] **Spring 2027 — the URL question.** `seo/16-url-structure-and-redirect-options.md`
      sets it out: the URLs are frozen because GitHub Pages cannot issue a
      301, the gain from renaming is small, and you were mid-way through an
      indexing recovery. Revisit after a full term of data on the new titles.
- [ ] **Optional — a year-on-year Search Console comparison, 4 minutes**
      (`13-…` task 7a): Performance → Compare → Last 28 days v same period
      last year, Page tab filtered to `/past-papers/` and `/revision-notes/`.
      Settles whether August's hub-page losses were seasonal. Skip if the
      property has no 2025 data.
- [ ] **Optional — a keyword tool.** Skip for now: 166 pages are not yet
      ranking for the terms you already know about. If ever: Google Keyword
      Planner (free, banded), Google Trends (seasonality), or Ahrefs/Semrush
      at ~£99/month only if you would use it monthly.

## Dropped — 2026-11-28

Taken off the list in the November health check. Kept here, with the reason,
so a dropped item is not mistaken for a forgotten one.

- **Google Business Profile** — dropped by Eliot. It was the "most
  important" line from August: an online-only "service area" profile, for
  Google reviews on brand searches. The tutoring queries it was meant to help
  are recorded in `seo/21-tutoring-baseline-2026-08-25.md`.
- **Collect Google reviews** — dropped by Eliot, with the profile it
  depended on. The tutoring page's trust line therefore stays without a
  Google review count.
- **"Search Console, after the notes push"** (URL-inspect one Edexcel and
  one AQA topic page, re-submit `sitemaps/revision-notes.xml`) — overtaken:
  128 of the 179 August notes pages are indexed in the 2026-11-26 export.
- **Validate "Alternate page with proper canonical tag"** (was scheduled
  ~20 September) — not worth validating. The bucket holds 68 URLs on
  2026-11-27, every one a query-string URL (`?topic=`, `?board=…&topic=`)
  or an old `…/index.html` twin, each correctly pointing at its canonical.
  That is the report working as intended, not an error to clear.
- **Four of the seven question-bank indexing requests** — those pages are
  indexed; the other three are in "Do next".

## Rank-check log

Note the date whenever you search for the site yourself; a spike in Search
Console is then explainable rather than alarming.

- **18–21 August 2026** — heavy, during the GSC and notes audits (Claude and
  Eliot both). Brand queries were 2.7% of impressions and 51% of clicks in
  the 28 days to 21 August: treat that window's click and CTR figures as junk.
- **22 August 2026** — the six UK-IP SERP checks for the title formula
  (`seo/14-notes-keyword-brief.md` §2).
- **23 August 2026 — analytics consent went live (merge `83ae353`, PR #17).**
  From this day GA4 counts ONLY visitors who clicked "That's fine" on the
  cookie bar. Every GA4 figure after it is a different population from every
  figure before it: the drop is expected and permanent, not a traffic fall.
  Read the September/October Search Console and GA comparisons against this
  line; Search Console itself is unaffected (it measures Google, not the
  page). No GA4 admin change was needed.

- **24 August 2026 — the question bank's page gate fell 4 → 2 (merge
  `fc2400a6`, PR #27, D60).** 46 new topic pages went live at once, taking the
  bank from 81 to 127, and the sitemap was re-submitted the same day. Two
  things follow for the **October Search Console read**, and both are easy to
  misread:
  - **Impressions on `/past-paper-questions/` should RISE from around this
    date** as the 46 index. That is new inventory, not improved ranking on the
    pages that already existed — count the two separately.
  - **Average position for the family may FALL while clicks rise.** 46 pages
    entering at low positions drag the mean down; it is arithmetic, not a
    demotion. Compare like for like by filtering to the 81 pre-existing URLs.
  - The 24 one-question topics are still pageless by design, so a topic
    missing from the family is not a bug.

- **25 August 2026 — the tutoring-page SEO pass tried to fetch the two
  tutor SERPs by machine** (curl and headless Chrome against google.co.uk,
  from this household's IP). Google blocked every attempt at the consent
  wall, JS shell or CAPTCHA **before any results rendered**, so no
  impressions should have registered; noted here so a blip is explainable.
  The pass's SERP evidence came from the autocomplete API and a non-Google
  index instead — `seo/21-tutoring-baseline-2026-08-25.md` Part 3.

- **Week of 23–28 November 2026 — Eliot searched the two tutor queries**
  ("a level economics tutor", "online a level economics tutor") in a clean
  browser profile: **the site is on the first page for both.** Read the
  next Search Console export's tutoring figures against this week. One
  person's search is not Search Console's average position, but for
  scale: in August "online a level economics tutor" averaged position 23
  (the notes audit's figures, quoted in the dropped Business Profile item).

## Done — kept only where the DATE matters to a later measurement

- **2026-11-28 — the health check's OWNER-TODO pass, item by item.** Done by
  Eliot: the **Rich Results Test** on the live tutoring URL; the
  **twin-board map** read; the **two tutor queries** searched in a clean
  profile in the week of 23–28 November — first page for both (see the
  Rank-check log); the **About page sentences**. Checked by Claude: `/tutoring.html` and `/about.html` are
  both indexed (2026-11-26 export), closing the "tutoring SEO pass went
  live" item; **no published page preconnects to Google Fonts** (the 14
  hits the September note counted are all under `_archive/`), and the
  privacy page's Google Fonts and jsDelivr wording comes out in PR #62,
  together with the last jsDelivr load — closing both halves of the "two
  Google Fonts leftovers" item.
- **2026-11-27 — the November Search Console read**
  (`seo/23-health-check-2026-11-27.md` §2, exports in
  `seo/gsc-exports/27-11-2026/`). One read answered every dated item the
  August audits scheduled: "Excluded by 'noindex' tag" 26 → 10 (all ten
  stale, see "Do next"); revision-notes indexed 128 of the 179 old URLs
  plus 70 of the 90 new; `/revision-notes/` recovered to position 5.96;
  `sitemaps/pdfs.xml` **kept** (Eliot, 2026-11-27 — 23 of 283 indexed, so
  the stop trigger was not met); and the `seo/14` §1 pattern analysis
  re-run for term time. This is the baseline for the next read.
- **2026-11-27 — live web vitals re-measured** (`seo/lh-live-2026-11-27/medians.json`,
  same script and flags as August, plus four new sample pages). The record
  and the before/after for the fixes it led to are `seo/23` §1 and Phase B.
- **Checked by Eliot, 2026-10 — each exam board's licensing terms for
  hosting past papers** (recorded in D67, 2026-10-24). It covered both
  questions it asked: hosting the paper PDFs, and the question bank
  reproducing Pearson and AQA question text verbatim on the site's own
  pages. Closed 2026-11-17, in Phase 4 Step 3 of the Edexcel B bank.
- **2026-08-26 — live web vitals re-measured after the notes redesign**
  (Claude, `seo/lh-live-2026-08-26/medians.json`, the same script and flags
  as the performance pass, so the comparison holds). The answer the old
  "Soon" item predicted: **no change worth seeing** against the 2026-08-23
  live after-run, and **CLS is 0.000 on all eight samples** — the
  contents-list/byline worry is closed. The MathJax notes sample is still
  bimodal at 0.70 / ~4.8 s LCP, exactly as `seo/20` recorded; the homepage's
  +0.6 s LCP wobble at score 0.99 is three-run noise — an eye at the next
  read, not an action. This file is the baseline for the next live read.
- **2026-08-23 — Google Analytics is consent-gated (merge `83ae353`, PR #17,
  D57).** gtag.js is not loaded and no analytics cookie is set until a
  visitor says yes on the bottom-of-page bar; "No thanks" is never asked
  again; the only way to change the answer is the button on privacy.html.
  GA4 numbers drop from this date — see the Rank-check log entry.
- **2026-08-22 — the revision-notes on-page SEO pass is live** (merge
  `ee24918`): topic-first titles and descriptions on 166 topics and 7 hubs,
  spec codes off both boards' titles and the AQA headings, a spec sub-label,
  contents list, related topics and twin-board link on every topic page, four
  definitions, and **Eliot named as author** on every topic page and in the
  `LearningResource` schema (D53–D55). Google's recrawl of the 166 starts from
  this date; the ~21 September read above measures it. The UK-IP SERP check
  confirmed the title formula the same day.
- **2026-08-21 — Search Console index audit.** Full reconciliation in
  `seo/11-gsc-index-audit-2026-08-21.md`. Dates that matter to a later reading:
  - **Two validations confirmed *Started*** — "Excluded by 'noindex' tag" (26
    URLs) and "Redirect error" (1). Both were begun around 8 August, so they
    are due to finish between now and early September. **Do not restart
    either** — Google's own guidance is to let a cycle complete.
  - **Indexing requested for 6 pages whose Search Console verdict was older
    than the page**: `/about.html`, `/contact.html` and four Edexcel Theme 1
    notes pages (`1-1-6`, `1-2-3`, `1-2-4`, `1-3-2`). All six had been edited
    since Google last crawled them; `/about.html` and `/contact.html` were
    last crawled in **April**, before the August rewrite of both.
  - **Crawl stats read**: PDF 15% of requests, HTML 57%, JS 12%, CSS 9%,
    other 3%. **Average response time 108 ms** — which means Googlebot is not
    being held back by the hosting, so the low crawl rate is Google's choice,
    not a capacity limit. PDF detail: 491 requests / 379 MB / 211 ms over
    90 days, with a spike to ~128 a day on 8–9 August and nothing since.
  - **Performance exported** to
    `seo/gsc-exports/21-08-2026/performance-28d-compare/`. Site clicks
    206 → 248 (+20%), impressions 13,612 → 25,851 (+90%). This is the
    pre-October baseline.
- **2026-08-21 — indexing requested for the last 3 URLs** (`/practice-questions/aqa-a2-macro/`,
  `/about.html`, `/contact.html`), closing out the 2026-08-16 indexing round.
- **2026-08-21 — phone skim done**, all looks fine: marking (packages, enquiry
  box, the two real example panels), home (photo, wording, form), About and
  Contact.
- **2026-08-16 — marking examples live** (merge `fca6d93`): the two real
  anonymised PDFs replaced the "coming soon" panels — the marking page's
  journey is now complete end to end, from example to payment to
  confirmation.
- **2026-08-16 — indexing requested** for the 9 pages that already rank:
  `/revision-notes/`, `/revision-notes/edexcel-theme-4/`,
  `/revision-notes/aqa-a2-micro/`, `/revision-notes/aqa-a2-macro/`,
  `/past-papers/` and the four board pages (`edexcel`, `aqa`, `ocr`,
  `edexcel-b`). Same ~22 September clock as the entries below — and these
  are the pages whose baselines that check compares against, so a recrawl
  landing this week is what makes the comparison meaningful.
- **2026-08-16 — three verification loops closed**, all previously
  unverifiable from outside: **Formspree dashboard** checked on both forms
  (`xblapyky` contact, `mqadgbbw` tutoring pop-up — **both retired
  2026-09-15**, see the form spam hardening below) — notification address
  and spam filtering confirmed; **Stripe dashboard** checked — all 8 payment
  links confirmed redirecting to `confirmation.html` after payment, which
  closes the last open question on the marking journey; **LinkedIn link**
  on the About page clicked and confirmed landing on the right profile.
- **2026-08-15 — indexing requested** for 7 redesigned/new pages:
  `/flashcards/`, `/practice-questions/`, `/past-paper-questions/`,
  `/revision-notes/glossary/`, `/revision-notes/edexcel-theme-1/`, `-2/`,
  `-3/`. Same ~22 September clock as below.
- **2026-08-14 — re-indexing requested** for `/`, `/privacy.html`,
  `/tutoring.html`, `/faq.html`. This is the clock the ~22 September check
  reads from: movement before roughly late August is noise, not a result.
- **2026-08-14 — Tutorful profile updated** to £65/hour; **tutoring agreement
  updated** with group billing detail; **other profiles checked** for the old
  £80 price; **Kit account, form and form ID** (9803307) wired into
  index.html and verified live.

## Ideas and someday — not scheduled, not promised

Absorbed from `ROADMAP.md` on 2026-08-20. These are things worth building, not
things that are wrong; anything already broken belongs in `docs/REVIEW-NOTES.md`
or `docs/CONTENT_ISSUES.md` instead.

- [ ] **Macro-application onto the notes reading design — blocked on a
      rendering fault, not on design work.** The family-consistency pass
      (D62, 2026-08-25) built the move three ways and reverted it on your
      instruction: whatever the filter's markup, the panel intermittently
      painted squashed in your Chrome AND Safari, its painted size varying
      with scroll while its measured geometry stayed correct — and no
      headless engine (Chromium, WebKit, Firefox) could reproduce it. The
      full record is `_archive/working/notes-family-consistency/PROPOSAL.md` and
      the record branch `record/macro-application-attempts` (pushed, kept unmerged). A future attempt should start by
      reproducing the paint fault on your machine (is it this page, this
      machine, or an extension?), not by iterating the markup again.
- [ ] **The diagram galleries' past-papers panel — your say-so needed.** Both
      galleries' closing panel deliberately kept the all-boards `/past-papers/`
      link rather than pointing at a board page; D62 pinned every destination
      unchanged and left the upgrade — a one-line change per gallery — waiting
      on you. Record: PROGRESS.md "Notes family consistency" and
      `_archive/working/notes-family-consistency/PROPOSAL.md` §2.
- [ ] **The combined-market price-discrimination card.**
      `images/diagrams/svg/price-discrimination-combined-market.svg` is
      drawn and stored but on no card and no page — your own call, 2026-08-14:
      "Leave the combined-market flash card for now, but keep the diagram
      stored so I can implement this into flashcards and notes in my own
      time." Its single price of 272.5 deliberately sits between the two
      sub-market prices of `price-discrimination.svg`, so the pair read
      together. (Source: `_archive/FLASHCARDS_PROGRESS.md`; D46.)
- [ ] **The deferred SVG-diagram cluster from the audit** — three linked
      decisions, all yours, parked 2026-08-14 (`docs/audit/PROGRESS.md`,
      the final handover): the **grid-canvas question** (three diagrams
      need 4–5 panels, which the locked 800×600 canvas cannot hold — a
      second canvas size in `DIAGRAM_STYLE.md` means re-checking all 84
      shipped SVGs); whether **`ppf-long-run-growth`'s superset SVG** is
      acceptable coverage; and **Wave 5.3, the PNG→SVG swap** on 231 img
      tags across 85 pages — gated on the first two, and the honest case
      is consistency with the flashcards, not weight. Five SVGs also have
      no ground-truth PNG at all, so the verification method needs
      deciding first.
- [ ] **Edexcel Papers 1–2 Section A into the question bank.** You
      confirmed it wanted "at a later date"; no new mechanism needed —
      extract, tag, re-run, and the volume gate mints the pages itself.
      (Source: `_archive/PAST-PAPERS-PROGRESS.md`, "deliberately left
      out".)
- [ ] **Revisit the written-response pilot.** Built on five topics
      (schema, generator, stylesheet, ten questions) and reverted on your
      review; recoverable in one command from commit `be4d7b8`. If the
      marking service ever wants a feeder, this is the shelved prototype.
      (PROGRESS.md §8.)
- [ ] **Consider a short "meet the tutor" video** on the tutoring page.
      Both strong individual-site competitors lead with video
      (`seo/22-tutoring-seo-proposals-2026-08-25.md` Group B); once a file
      exists Claude Code adds a lazy-loaded, poster-first embed that does
      not touch the Lighthouse score. An afternoon, whenever.
- [ ] **Two sentences on how you run a first lesson — never decided.** The
      tutoring pass found the page doesn't describe the first-lesson shape
      (Part 2 gap 5) and asked for two sentences from you; every other item
      in that pass was decided yes or no, this one was left. (Source:
      `seo/22-tutoring-seo-proposals-2026-08-25.md`, Group B item 6.)
- [ ] **Decide how premium content is delivered — no decision yet, and none
      due.** Researched in the November health check:
      `docs/PAID-CONTENT.md` (2026-11-28) sets out where paid files can
      live (never in this public repo) and five ways to sell them, with a
      recommendation. Eliot read it on 2026-11-28 and will decide later;
      re-check its fees and providers before acting, as both move.
- [ ] **A downloadable PDF glossary per board.** Deliberately not in v1 — it
      needs a headless browser or a PDF library in a repo with no build
      dependencies, and becomes a second artefact that drifts from the page.
      The print stylesheet already covers Cmd+P. Revisit if students ask.
- [ ] **A small photo in the "About the author" box** on the 166 topic pages
      (Save My Exams has one). It is an `<img>` on 166 pages, so it wants a
      decision on weight first.
- [ ] **Per-topic Open Graph images** with the topic name on them — a
      generator job once the 1200×630 site image above exists.
- [ ] **A maskable icon for `site.webmanifest`.** The performance pass
      (2026-08-23) gave the manifest `id`, `start_url`, `scope`, `lang` and a
      description and set its `theme_color` to the brand red, but left
      `"purpose": "maskable"` out on purpose: it needs artwork with the logo
      inside the safe zone (the middle 80% of a 512×512 square), which only
      you can supply. Android crops a non-maskable icon into a circle with
      the edges lost. Ten minutes in any image editor from the existing
      `android-chrome-512x512.png`; then add a third entry to `icons` with
      `"purpose": "maskable"`.
- [ ] **Retire the Dopetrope 12-column grid in `css/main.css`** (the `.row`
      / `.col-*` block, lines ~480–1693, ~15.9 KB raw, plus
      `#main .row > div[class*="col-"]` — the (1,2,1) specificity trap in
      PROGRESS trap 7). Deliberately NOT done in the performance pass: five
      hand-written pages (404, contact, about, marking, tutoring — ~30 rows)
      use it, `contact.css` carries its own bare `.row`/`.col-*` that
      main.css is currently beating, and `.profile-highlight`/
      `.teaching-methods` in main.css re-style the same classes, so the
      conversion to `.resource-grid`/flex is a page-by-page job with
      `computed_style_diff.py` before/after on each, not a deletion. Worth
      ~2 KB gzipped and the trap; a session on its own.

**Shipped, from ROADMAP's "Now" list** — both were the reason that file existed
and both are live, so it had nothing left to say:

- Glossary and formulae merged 2026-08-09 — 325 terms, 34 formulae, three pages.
- Interactive flashcards live — six decks with Leitner spaced repetition.

**Shipped from this list since:**

- The notes moved from MathJax to KaTeX in the November health check (PR
  #62): formulae are pre-rendered at build time, as the glossary's already
  were, so they match across the site, render with JavaScript off, and no
  page loads anything from a CDN.

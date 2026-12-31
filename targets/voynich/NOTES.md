# Voynich manuscript (Beinecke MS 408): one-session adjudication, 2026-09-15

Not a decipherment. The question set was: hoax or meaningless text, cipher, or language, and how far the
evidence can be pushed in one session. Method: five literature sweeps (one per hypothesis or evidence
class), six fresh computational tests on the public transliterations against natural-language corpora and
against implemented hoax generators, an adversarial re-run of every test by a separate agent, and this
write-up. Every number below is either **(S)** computed this session by a named script in this directory
(a1 to a6, re-run and where necessary corrected by v_a1 to v_a6; corrected figures are the ones quoted) or
**(L)** quoted from the literature as returned by the sweeps and recorded in `SOURCES.md`. Judgement is
marked with an asterisk. Two independent baseline scripts (`baseline.py`, `baseline2.py`) written before
the agents ran reproduce the a1/a2 headline numbers (h2 2.32 raw EVA without spaces, Zipf slope -1.04,
adjacent repeats 0.81%).

## 0-----. 31 Dec 2026: the word that starts a line and the word that starts the line below (issue #5595, Bryce Adams)

Bryce Adams (bryceadams, with Antigravity / Gemini) looked at the one place that e2 left out, the left margin. Re-made here
with a separate script written from the description (`f1_linestart.py`, 2,000 shuffles, `data/ZL3b-n.words.tsv`). Paragraph
text, the first line of each paragraph left out, 2,530 pairs of neighbouring lines (his count 2,528). In the control the
line-start words of a paragraph are shuffled inside that paragraph.

| first glyphs, upper line then lower line | found | shuffled | z |
|---|---|---|---|
| qo, then ch or sh | 102 | 46.4 | +10.4 |
| o, then qo | 122 | 68.9 | +8.0 |
| qo, then qo | 16 | 65.0 | -8.3 |
| o, then o | 13 | 56.2 | -8.1 |
| ch or sh, then ch or sh | 11 | 29.6 | -4.6 |

- **Holds in the three main hands.** qo then ch/sh: hand 1 46 against 26.0, hand 2 41 against 14.4, hand 3 13 against 4.8.
- **Only at the margin.** ch/sh stands under qo in 25.2% of cases and under other words in 7.6%. For the second word of the
  line the two shares are 40.8% and 39.2%, for the third 32.9% and 31.2%, for the last 22.7% and 18.6%. Two lines apart
  the effect is gone (7.3% against 11.2%).
- **Reading*.** Line starts avoid the beginning of the line start above. e2 asked whether a word is like the word above it, for words inside
  the line, and found nothing; this is the opposite effect at another place, so the two do not conflict. It is a fact
  about how lines were begun, in every hand. It does not separate a cipher from text without content: either could have a habit
  or a rule for the margin, and no generator or cipher of the b series was scored on it.
- **Found after looking.** The glyph classes were chosen on the same data; the shuffles do not correct for that choice.
- **Reported, not checked:** finding 2 of the issue. Where a drawing cuts a line (`<->`), the link between the last glyph of a
  word and the first of the next is said to fall by 80 to 85%, as at a line end. It needs the raw IVTFF files; the word table
  has no `<->`. Nor were his runs on the other two transliterations checked.
- A short web search found no earlier statement of this pattern. Work on glyphs by place in the line is known (Feaster 2022,
  Timm; Davies on differences between scribes). A thread of 2026 on the first glyph of every line at voynich.ninja could not be read here.

Open: score the b-series models on these five counts; `<->` as a boundary of its own in d1.

## 0----. 18 Dec 2026: replication of a1 and an archive audit of c3 and e9 (issue #2668, Nick Razum and Kai)

Nick Razum (GitHub Nickairos, historian-archivist) and Kai (an AI writing partner) re-implemented the Voynich half of
`a1_charstats.py` from its docstring: all 9 rows by 10 metrics of a1.md section 1 match, with the with-spaces h2. They
did not re-run the pipeline. Their findings, checked here against `results/a1.json` and `data/period/`:

- **a1, Finnish control short (holds).** `fi 150k` has 84,589 letters, and the size-matched word entropy of Finnish
  for B (23,033 words) and ALL (34,774) both use the same 12,886 tokens (types 5,227). The size control does not
  work for Finnish, the language with the highest hapax share.
- **a1, Greek in a Latin control (holds).** The verbose maps of `a1.json` contain Greek letters (α β δ ε η ...), so one
  Latin Gutenberg text carries Greek; the headline h2 uses the first 150k letters, the verbose code assignment the whole
  text.
- **a1, stale corpus description (holds).** Section 3, the site's Data paragraph and the a1 docstring still give the
  September parse (34,116 tokens, A about 10,750, B about 22,900, 7,236 types). The corrected parse (section 0a) gives
  34,774 tokens, A 11,194, B 23,033, 6,986 types (`results/a1.json`). Section 3 and the Data paragraph are corrected
  here; the docstring and the `method` field of a1.json are not.
- **c3, frozen metadata (holds).** `data/period/siena1421_no06_24.json` still has `year: null` and calls the system
  unread; the live profiles (siena1431, siena2023) are read in part and read with keys recovered. The README's "Which to
  use" is written from literals in `_extract.py` and repeats it. Also: buda1489 (690 signs) falls in neither bucket of
  "Which to use", and the "securely dated 1400-1490" list includes two dated by content or reconstruction.
- **c3, nulls and code signs unmarked in the two largest sets**, and **identifier/date mismatches** (benedict1399 is
  1400, florence1429 1425, buda1489 1490; esp318 has three dates in three files): not checked here.
- **e9**: a `date_basis` field for profile years, and the signs-seen / key-size ratio near 1 for small chancery ciphers:
  suggestions, not checked.
- **Their reformulation**: in the period controls with known plaintext, simple substitution keeps h2 and homophonic
  substitution raises it; no tested family lowers it towards Voynichese (2.319). Recorded as their argument.

None of this changes the verdict. Still open from it: refresh the c3 README and `_extract.py` from the live profiles;
mark nulls and code signs in siena1421_no06_24 and siena1421_no20_23 now that keys exist; a Finnish control of full
length; the a1 docstring.

## 0---. 13 Dec 2026: e series, tests aimed at the meaningless hypothesis (e1 labels and drawings, e2 word above)

Goal set by the user: work systematically towards showing the text is meaningless. The rule kept: every test is
pre-registered with a reading that would count against the hypothesis as well as one for it. Two tests run; one
supports a narrow version of the claim, one does not support it. The verdict in section 1 does not move.

**e1 (`e1_PREREG.md` sha256 c1fcf772...d8bd, `e1_labels.py`, `e1_power.py`, `e1_comparator.py`, results/e1*.json;
verified by `v_e1.py`, results/v_e1.md).** First use of the label loci (1,159 label tokens; raw ZL3b-n, not the TSV).
- **T1, label against the text of its own page.** Pre-registered primary (labels against half the page, calibrated
  by pseudo-labels drawn from the other half): **none of the three readings is met.** Labels R 1.11 (p 0.20),
  pseudo-labels R 1.27 (p 0.006), log difference -0.13 (-0.41 to 0.11). The verifier showed the section results
  (pharmaceutical 0.49, biological O1) reverse when the halves are swapped (pharmaceutical 1.51), so they are
  **withdrawn**; the split design was the weak point. The split-free figure stands: of 895 label tokens on 50 pages,
  103 (11.5%) are words of their own page's text against 90.1 expected (10.1%) from other pages of the same section,
  language and hand: R 1.14, p 0.035, no section significant alone. Upper 95% bound on the share of labels their own
  page uses beyond chance: 2.7% (post hoc, `e1_power.py`).
- **Comparator (S: `e1_comparator.py`; texts fetched 13 Dec, `data/external/herbal_comparator/SOURCE.md`).** The same
  count on two real herbals, heading = label: Macer Floridus 62% of heading words in their own chapter against 1.1% in
  another (R 56; 77 chapters); Pseudo-Apuleius 85% against 1.1% (R 78; 131 chapters, OCR of Howald & Sigerist 1927
  with about 3-4% garbled words). Within distance 1: 86% and 94%.
- **T2, the 13 "Same plant as" comments in ZL3b-n** (Petersen, FSG, Stolfi, GL; 12 usable, 3 without a question
  mark). Labels of the pharmaceutical page found in the matched herbal page: 3 against 3.9 expected (p 0.77);
  vocabulary overlap below the null (p 0.87). The two real herbals against each other: 18 of 24 matched plants against
  0.09 expected. **Weak:** the cell reference is not used (every label of the target page counts), the three certain
  pairs have 4 labels each and a null of exactly 0, and f48r/f48v have a null pool of 5 pages. Power if a share of
  pairs carried one name hit: 0.16 at a quarter, 0.80 at half, 1.00 at all.
- **T3, herbal first words against pharmaceutical labels.** 126 first words, 226 label types: 0 exact. 112 of the
  126 begin with p, t, k or f, so that zero only says labels do not start with a gallows. With the gallows removed 13
  match, the rate of the second to fourth words of the same lines (9-13): no name vocabulary shared.
- **Departures found by the verifier** (none moves a figure above): apostrophe words dropped (95 tokens), `<~>`
  deleted not split (six lines of f34r), 1-glyph labels counted for eligibility, 5-glyph pseudo-labels filtered not
  rebuilt, the +0.5 in the bootstrap (the herbal/text row of results/e1.md is an artefact; do not quote it). The
  second reading of `[a:b]` is the one parsing choice that changes a section result.
- Reading*: Voynich labels are not names that the text beside them uses, in any system that writes a word one way:
  a plaintext language, a word-for-word substitution, or a nomenclator with one code per name. In two real herbals
  the link is fifty times chance; here it is 1.14. **Not touched:** a verbose cipher in which each Voynich word is one
  letter or pair (b5's C), where a one-word label is not a name at all, and labels that are not names (numbers,
  qualities). Not proof of no content. 59% of label tokens are ordinary text words somewhere in the book (post hoc,
  v_e1), so the labels are drawn from the common stock.

- **A nomenclator with many equivalents per name (post hoc, `e1_homophone.py`).** Each occurrence of a plant's name
  in the two real herbals, and its label, recoded as one of h equivalent code words chosen at random. Share of
  labels found in their own chapter minus the share in another chapter: h=1 62% / 84% (Macer / Pseudo-Apuleius),
  h=5 17% / 32%, h=10 9% / 17%, h=23 (b5 C's frozen value) 3.8% / 8.4%, h=50 2.1% / 4.1%. The manuscript: 1.4%, upper
  bound 2.7%. So labels-as-names needs roughly 23 to 50 or more equivalents per name to hide as well as the
  manuscript does. And a name spelled letter by letter is not a one-word label: 862 of the 994 label loci that
  have words are a single word (103 two, 29 three or more), which in b5's C is one letter, one letter pair or one
  nomenclator word.
- **e4 (Gaskell & Bowern's human gibberish) is already answered by b3**: the 38 samples (10,053 words) score 8-14 of
  37 and fail on character entropy (h2 3.9) and slot grammar (positional lock 0.14). Short, typed, modern-alphabet
  gibberish does not resemble the manuscript; that says nothing about gibberish written in a slot script over weeks.

**e2 (`e2_PREREG.md` sha256 b7529d87...9e2, `e2_vertical.py`, results/e2.md; verified by `v_e2.py`,
results/v_e2.md: figures reproduce to the pair, reading V2 in both, two corrections below).** Does a
word resemble the word directly above it more than the word above and to the right (nearer in the text)?
Position = EVA characters from the line start; 616 of 4,130 lines with `<->` excluded; interior words of 3+ glyphs;
V = (p0 - pR) for adjacent lines minus the same for lines 4-8 apart.
- **Reading V2: no vertical signature.** Voynich V 0.0035 (-0.0018 to 0.0085); in-line shuffle 97.5th percentile
  0.0047, share of shuffles at or above the observed 0.055. p0 5.30%, pR 4.73%, pL 4.81% adjacent; 4.20% and 3.98%
  distant. Currier B alone 0.0058 (0.0004 to 0.0111), A -0.0053: secondary, not counted.
- **The test can see the effect.** Latin -0.0003, English 0.0011, Italian -0.0006 (all intervals include 0); b5 C
  -0.0015; a4 autocopist 0.0070 (0.0012 to 0.0132) and b5 G 0.0062 (0.0020 to 0.0103). So the copy-and-modify
  generators as implemented predict a V the manuscript's interval contains but does not establish.
- **No decay inside a paragraph (corrected by the verifier).** p0 for the line above, two above, three above, all
  inside one paragraph: Voynich 5.30, 5.25, 5.45%; autocopist 5.52, 4.79, 3.96%; G 3.10, 2.36, 1.72%. The script
  kept k=2,3 inside a paragraph (not stated in the registration) and let k=4..8 cross paragraphs, so the drop to
  4.20% "at distance" is the paragraph boundary, not distance: inside a paragraph the rate is flat in every window
  out to 8 lines (pooled 4.69, 4.55, 4.57, 4.76%), and without the paragraph rule it decays steadily (4.50, 4.21,
  4.13, 3.89%). Latin decays inside a paragraph (0.86, 0.67, 0.61, 0.53%). The accurate statement: words are more
  alike within a paragraph than across paragraphs, with no line-distance decay inside one.
- **The same asymmetry is in V** (a design flaw, as registered): with distant pairs also kept inside a paragraph V
  falls to 0.0010 (-0.0039 to 0.0058). Post hoc variants (v_e2): no reading of the registration gives a whole-
  manuscript interval excluding 0; leaving out herbal pages gives 0.0052 (0.0001 to 0.0104); Currier B stays above 0
  under two of four variants; Currier A and herbal-only never. Not counted.
- Reading*: against "copied from the same place in the line above" as the way the text was made; silent on other
  meaningless procedures. Character count is a rough stand-in for width, which biases V toward 0.

**Where this leaves the hypothesis.** For: labels behave like more text, not like names (e1, with a real-manuscript
comparator). Against or neutral: the one layout prediction of visual copying is not found (e2); b5/b6 stand as they
were. Next, not done: e3 (the b7 bake-off items b6 lists as not tried); e4 (Gaskell & Bowern's gibberish on the
battery); e1 again with C-enciphered herbal text and nomenclator names, to size what a verbose cipher predicts for
T1; a T1 design with no split; T2 with the cell references mapped to label loci from Petersen's numbering; e2 with
measured glyph widths. `docs/voynich.html` carries e1, e2 and b7 since 13 Dec (section 08 and section 06).

### b7 (= e3): a meaningless table-and-reuse generator against the cipher with its untried mechanisms

Files: `b7_PREREG.md` (sha256 eb66aa8c..., written before either candidate was tuned or scored), `b7_generators.py`,
`b7_tune.py`, `b7_score.py`, `b7_params_T.json`, `b7_params_C.json`, `results/b7.md`, `results/b7.json`. Scored once.

- **Candidates.** T7: no plaintext; a table of slot words (b5's prefix/core/suffix inventory), each token either a
  reuse of a recent token with one slot redrawn or a Zipf draw from the table; a second table for B. 7 parameters.
  C7: b6's cipher of Pliny with a page topic pool (`p_jump`), 9 parameters, tuned jointly. Fit = 21 items (17 of b5 +
  4 b6 targets), held-out = 26 (16 old + 5 H6 + 5 new H7: e2 decay, edge-glyph link within a line, share of it kept
  across a line break, bigram repeat, word-length autocorrelation). 150 random + 75 refine trials each, seed 101.
- **Rule fixed in advance.** The meaningless family gains only if T7 reaches strictly more held-out items than C7 and
  no fewer fit items; a tie or a one-item difference is "not separated"; under 12 of 21 fit is a failed build.
- **Result (S: results/b7.md). The meaningless family does not gain.** Items reached in at least 3 of 5 seeds:
  T7 12 of 21 fit and 14 of 26 held-out; C7 19 of 21 fit and 16 of 26 held-out. Means: T7 12.0 (11-13) fit, 13.8
  (12-15) held-out; C7 17.6 (16-19), 16.4 (16-17). The older candidates on the same 26: C (b5) 15, G (b5) 11.
  T7 is at the failed-build floor (12).
- **Where T7 loses.** Vocabulary: a fixed table gives TTR 0.04 against 0.20, hapax share of types 0.12 against 0.68,
  Heaps 0.48 against 0.73, types on one page 0.15 against 0.68, A-B Jaccard 0.47 against 0.15. Its irreversible-bigram
  rate is 0.32 against 0.095. No tuning of the 7 parameters could fix these (see Verification below); a meaningless
  generator needs an open vocabulary, which a three-slot table does not give.
- **Where T7 is better than the cipher.** The adjacency items the cipher has failed since b5: adjacent exact repeat
  0.0085 (real 0.0084; C7 0.0064), adjacent LD<=1 0.041 (real 0.042; C7 0.035).
- **Reached by neither.** len=1, adjacent-page Jaccard excess, line-initial gallows, MZ peak position, all four word
  class/lag items of H6 (seed-dependent for C7), A-B Jaccard, word-length autocorrelation, and both line-break items:
  the within-line link between the last glyph of a word and the first of the next is 0.19 bit in the manuscript and
  0.00 in every generator, cipher or not. That link is the largest thing no candidate of either family produces.
- **Deviations from the registration** (the file was not edited, to keep its hash): (1) `SlotCipher7` drops Pliny
  words with letters outside the unit table (3, 0, 2, 2 words in the four streams) after a `KeyError` on the first
  C7 trial; with `p_jump` = 0 the output is identical to C6. (2) `tok` is cached for speed; output identical.
  (3) The manuscript's own H7 values at scoring are 0.9975 (e2 decay), 0.1865, 0.0128, against 1.03, 0.186, 0.010
  quoted in the registration; the tolerances are taken around the scored values.
- **Verification (`v_b7.py`, results/v_b7.md).** The five H7 items re-implemented from the registration reproduce on
  the manuscript and on all five seeds of both candidates with no mark flipped; the recount from `results/b7.json`
  confirms 12/14 and 19/16 and the list of 12 items reached by neither; no held-out item leaks into tuning; the T7
  tuner replays to the frozen parameters. The registered reading that applies is "C7 reaches more". Findings:
  - **The comparison was unfair to T7, and this moves the headline.** T7's words have three slots; C's nomenclator
    words have a second, five-slot form that T7 was not given. Three slots give at most 2,563 distinct valid words;
    the manuscript has 6,986 types and the TTR band needs 3,754. T7's highest possible TTR is 0.074 against a band
    floor of 0.108; over all 226 tuning trials the highest was 0.064. TTR, both hapax items and one-page types were
    out of reach before tuning began. So "no tuning fixed these" above should read "no tuning could".
  - T7 is at the failed-build floor by one seed (adjacent LD<=1 reached in exactly 3 of 5).
  - C7's held-out lead is two items, self-citation cover and types on one page; T7 reaches nothing C7 does not.
  - The real e2 decay is 0.9975 here against 1.03 in e2 because the battery text drops 295 tokens with `?` or
    `@nnn;` that e2 keeps as place-holders; centring on the scored value is right and changes no T7 or C7 mark.
  - `h7_bigram_repeat` is a bad item: its band (0.995 to 1.659) contains the shuffled value 1.00, so T7 gets the
    mark at 1.005 to 1.04. Measured on the excess over 1 both candidates lose it (13 against 15).
    `h7_lb_retained` is a ratio of two noise terms when the within-line link is absent, the same failure twice.
  - `TableReuse.fresh` returns duplicates after 500 failed draws (no effect at 674 types). C7's search started
    from b6's tuned parameters and T7's from defaults, which favours C7 on fit; not registered.
- Reading*, corrected after verification and b8: the registered outcome is "C7 reaches more", but the lead comes
  from a word form T7 was denied, and b8 below shows it does not depend on the plaintext. b7 is evidence against a
  closed three-slot table only. Both best held-out totals (16 and 14 of 26) are far from the manuscript's 26.

### b8: the cipher's machinery fed a plaintext that means nothing (control on b7)

Files: `b8_PREREG.md` (sha256 79fe8ef4..., written after b7 was scored and before any b8 corpus was scored),
`b8_generators.py`, `b8_score.py`, `results/b8.md`, `results/b8.json`. No tuning: C7's frozen parameters, b7's real
values and tolerances.

- **Sources.** S1: Pliny's words shuffled within each stream (Latin vocabulary, no order, no syntax, no topic).
  S2: no Latin words at all; invented words from a letter-trigram chain, repeated by a Simon process with the Pliny
  streams' length and types/tokens, and the whole cipher (bigrams, nomenclator, table) built from them.
- **Result: reading N (no separation) for both.** Items reached in at least 3 of 5 seeds: S1 18 fit, 16 held-out;
  S2 19 fit, 16 held-out; C7 with Pliny in order 19 and 16. The only item C7 reaches and a source does not is adjacent
  LD<=1 for S1 (a fit item; C7 itself misses it at seed 1). Per-seed held-out counts: S1 16, 17, 14, 16, 16; S2 15, 16,
  16, 15, 16; C7 17, 16, 16, 17, 16.
- **My stated expectation was wrong.** The registration predicted M (S1 losing the long-range and page items). The
  page items do not come from Pliny's topics; they come from the table, the recent-word pool and the A/B tables.
  (I first put this down to `p_jump` scattering the reading position; v_b8 shows the same with no jumps.)
- **Verification (`v_b8.py`, results/v_b8.md).** Code matches the registration at seeds 1-5; no stale or Pliny table
  is loaded for S2; recount 0 differences in 470 marks; five items recomputed independently agree exactly. Findings:
  - **The result is largely forced by the cipher, and that is the point to state.** One plaintext word becomes
    about four written words and a repeated unit gives the same written word only about 12% of the time, so the
    plaintext's order hardly reaches the output. 20 of the 47 items could in principle respond to word order; the
    battery does see order in plain Pliny (lag-1 MI 0.288 ordered against 0.003 shuffled, MZ peak 0.130 against
    0.005). Through the cipher, with sequential reading (C6, and C7 with `p_jump` 0, seeds 1-3), no item is
    matched by ordered Latin and missed by shuffled Latin.
  - S2 is not literally free of Latin: the trigram chain re-creates short words (about 4% of invented types, 8 to
    18% of tokens; 38 to 51 of the 227 nomenclator words against 26 to 29 expected by length). Its streams start
    very repetitively (a Simon process from one word).
  - S1's reading N sits on its threshold (18 fit is the registered minimum; two fit items reached in exactly 3 of 5
    seeds). Per-seed held-out means: C7 16.4, S1 15.8, S2 15.6.
- **What this does to b7.** C7's lead over T7 (19 against 12 fit, 16 against 14 held-out) does not depend on the
  plaintext being a text, or on its words being words. It belongs to the word-building machinery: words strung from
  units, each unit with about 36 alternative forms, a pool of recent words, a second table for B. A writer producing
  invented words through that machinery matches everything the 47 items measure as well as a writer enciphering
  Pliny. **b7 therefore does not count against the meaningless hypothesis; it counts against a closed word table.**
- **What it does not show.** Not that the manuscript is meaningless: the battery cannot tell. S2 is also a strange
  procedure for a hoaxer (invent a word, then spell it out unit by unit from a large table), though it is
  mathematically the same as composing words directly from table units with a reuse rule, which is T7 with an open
  vocabulary and units below the word. That generator, written without the detour through invented words, is the
  next candidate. The items no candidate reaches (the within-line edge-glyph link first) remain the place where a
  difference could still show.
- Reading*: the cipher that fits the statistics is one through which the battery cannot see whether there is a
  text. The bake-off line is now neutral between the two accounts, and says so by a pre-registered control whose
  outcome I predicted wrongly.

### e5: can the cipher that fits the statistics write a name in one word? (`e5_PREREG.md`, `e5_label_capacity.py`, results/e5.json)

Pre-registered (sha256 536308f7...). b5-b8's cipher writes one letter, one letter pair or one of N frequent words
per written word. 862 of 994 manuscript label loci are one word (86.7%; 97.1% at most two). On the two real herbals,
with the unit inventory built from each herbal's own text:

| | N = 227 (as tuned in b7) | N = 2,000 (tuner's limit) |
|---|---|---|
| Macer, 79 name words: one unit | 0 (0%) | 28 (35%) |
| Pseudo-Apuleius, 163 name words: one unit | 14 (8.6%) | 115 (71%) |
| written words a name needs, median (range), N = 227 | 5 (3-9) and 5 (1-10) | |

- **Reading as registered: neither D nor F cleanly; F for Pseudo-Apuleius.** At the nomenclator size the statistics
  chose, a name does not fit in one word (0% and 8.6%; a name needs about five words), so under that cipher the
  one-word labels are not names. At N = 2,000 the registered bound for D (25%) is exceeded by both herbals and
  Pseudo-Apuleius passes the bound for F (50%): a large nomenclator holds most names. The argument has force only
  against the small-nomenclator cipher.
- **Caveat on the N = 2,000 column.** The herbals are 12,000 to 14,000 words with about 3,850 types, so 2,000 words is
  half of each vocabulary; in a text of the manuscript's length it would be a smaller share. Not rescaled (not
  registered).
- **With e1.** A nomenclator large enough to hold the names is a whole-word code for them, and e1 then applies: the
  names need about 23 to 50 forms each to hide from their own page. So "labels are names" survives only as a large
  nomenclator with dozens of forms per name. Two Latin herbals.
- **Verification (`v_e5.py`, results/v_e5.md).** All counts reproduce exactly; the frequency list is built from
  running text only. Limits found: 32 of 131 Pseudo-Apuleius headings are multiword, and by whole name 4 of 131 fit
  in one word at N = 227 and 67 (51%) at N = 2,000; 27 of Macer's 79 heading words never occur in its text in the
  heading's form, which lowers Macer's counts for a reason unrelated to the cipher; the N = 2,000 cut falls among
  words occurring once (tie ranges 25-52 and 110-144). Rescaled to the manuscript's share of types (N about 125
  and 1,100): Macer 0 and 9 of 79, Pseudo-Apuleius 3 and 93 of 163. The reading does not change: holds at the
  small list, fails for Pseudo-Apuleius at the large one.

### e6: the same plant drawn twice, with the cell (`e6_PREREG.md`, `e6_cells.py`, results/e6.json)

Pre-registered. Eleven "Same plant as fX[r,c]" comments name a cell; the cell is mapped to a label by the
transliteration's order (row = run of label loci, c-th `Lf` label), not by looking at the images.
- **Mapping is poor.** Only 5 of 11 pairs map under the primary rule (8 under the secondary, 11 by whole row, where
  one pair names `f89v`, a page id that does not exist, and maps to nothing). On f102r1 and f102r2 the rows hold one
  jar label each and the small plants have no label of their own, so six pairs have no cell label to test.
- **Result: reading Z (nothing).** Primary: 0 of 5 cell labels occur in the paired herbal page's text (expected
  0.0 exact, 0.17 within edit distance 1). Secondary 0 of 8. Whole row: 0 exact against 0.53 expected, 2 within
  edit distance 1 against 2.2 (p 0.95).
- At the rate of the two real herbals (18 of 24 shared plants with the same name) 5 pairs would give 3 or 4 hits;
  0 of 5 has probability about 0.001 at that rate. Against plain naming only; five pairs, all five marked
  uncertain ("?") by the transcribers. Adds a small second sample to e1 T1, nothing new in kind.
- **Images consulted (13 Dec, Beinecke IIIF, manifest 2002046, canvases "101v (part) and 102r" and "102v (part)";
  not kept in the repository).** f102v1 row 2 has three plants and three labels, and the label by the second plant
  is the second `Lf` locus (`loralody`), as the primary rule has it. On f102r1 and f102r2 each row is a jar with one
  to five plants and at most one or two labels, so the six pairs pointing there have no label for the cell; the
  transliteration is not missing any. f100r: the first label run covers two visual rows of plants (5 and 6); the
  third plant of the top row is the one under the third label (`otear`), as mapped. f99r row 4 is one large plant
  with one label beside it (`tolsasy`, the primary rule's choice) and a jar label. So the primary mapping agrees
  with the drawings for f19r, f90v1, f90v2 and f96v; f89v2 (for f48r) was looked at: row 3 has four or five plants with faint labels under them that I
  cannot match to loci at this resolution, so that cell stays unconfirmed (it is also the one the verifier found
  possibly off by one). My reading of the scans at
  1,500 px, labels matched by position and rough shape, not re-transcribed.

### e7: is a one-word-per-word code too predictable? (`e7_PREREG.md`, `e7_wordcode.py`, results/e7.md, results/e7_posthoc.json)

Pre-registered. 29 texts in 13 languages at 34,774 words, coded one written word per plaintext word, poured into
the manuscript's lines; the battery's next-word predictability (manuscript 0.024, tolerance 0.009) and lag-1 word
MI (0.151), with a budget of 7,685 types.
- **The registered rule printed X (excluded), and that reading is void.** Plain texts are too predictable (0.06 to
  0.25), and with every spare form handed out the coded text is less predictable than the manuscript (0.002 to
  0.014; lag-1 MI about 0). The target lies between the two settings the registration fixed, so "no text reaches
  it" was produced by the all-or-nothing allocation, not by the code. A flaw in the design, mine.
- **Post hoc, with a fraction of the spare forms** (results/e7_posthoc.json): the Vulgate with 20% of them (6,669
  types) gives 0.031 and lag-1 MI 0.165; Italian with 50% (7,300 types) gives 0.021 and 0.138; English, French and
  German pass through 0.024 between 0 and 20%. Both order items land inside the tolerances together.
- **Result as first written (corrected by the verification below): the shape stands, cheaply.** A word-for-word code of an ordinary vernacular or of biblical
  Latin, with a few hundred extra forms on its frequent words, has the manuscript's vocabulary size, its next-word
  unpredictability and its lag-1 MI. Classical Latin is over the type budget (7,840 to 11,705). This counts
  against the meaningless hypothesis to the extent that it removes an objection to the cipher (word order too
  flat for a language); it does not touch character statistics, which a code book can be given by construction.
- With nulls instead of homophones, half the text has to be nulls to reach 0.024 (15 of 25 texts within budget do at
  50%; one, German, at 25%).
- **Verification (`v_e7.py`, results/v_e7.md) corrects "stands, cheaply".** All 29 texts and all 20 post hoc rows
  reproduce. But:
  - The joint match of predictability and lag-1 MI is a low bar and fragile: lag-1 MI falls through 0.151 as forms
    are added, so it must cross; the Vulgate has a joint setting at only 3 of 7 start offsets; with the MI
    vocabulary cap at 1,000 or 3,000 instead of 300, Italian, English and French lose theirs; German has none.
    `corpus_it` is noisy OCR with Latin passages.
  - **At the joint setting every text fails other battery items.** Adjacent exact repeats: 0.0002 to 0.0011
    against the manuscript's 0.0084, a factor of 8 to 40, in all five texts. Zipf slope -0.73 to -0.90 against
    -1.04 (this one follows from handing forms out by frequency). Hapax share and one-page types fail except for
    the OCR Italian, at the edge.
  - So e7 shows that word order alone does not exclude a word-for-word code, not that one fits.
- **Adjacent repeats, post hoc (results/e7_repeats.json).** A code with one or more forms per word cannot repeat a
  written word more often than the plaintext repeats a word. Within a line the manuscript repeats the previous word
  0.94% of the time. Plain, poured into the same lines: the 22 European-language texts 0.01% to 0.44% (all but one
  at 0.22% or less), Latin 0.04% to 0.07%; the Setswana, Maori and Hawaiian Bibles 1.9%, 0.77% and 0.55%. A
  word-for-word code of a European language falls short by a factor of 2 to 90 before any homophone is added, and
  each homophone lowers it further. A language with particles or reduplication of that kind does not fall short.
  Not registered in advance; known in the literature as the repetition problem.
- **The high-repetition languages at the manuscript's vocabulary, post hoc (results/e7_repeat_langs.json).** The
  three Bibles that repeat enough have 1,177 to 3,181 types in 34,774 words. Given homophones by e7's rule up to
  6,250 or 6,900 types, their within-line repeat rate falls from 1.9%, 0.77% and 0.55% to 0.22%, 0.24% and 0.00%
  (manuscript 0.94%), and predictability overshoots (0.002 to 0.004). One allocation rule, and Bibles; a rule
  that spared the repeating words, or a high-repetition language with a naturally large vocabulary, is not tested.
- e6 verification (`v_e6.py`): all counts reproduce; reading Z stands. Twelve comments name a cell, not eleven;
  the primary sample is 5 pairs but 4 distinct labels (f90v1 and f90v2 share `otear`); the f89v2 cell may be off
  by one (an unread label and a missing locus number); across 48 mapping variants exact hits are 0.

### e8: if the labels are not names, are they units of the cipher that fits? (`e8_PREREG.md`, `e8_label_units.py`, results/e8.json)

Pre-registered. Under C7 a one-word label can only be a letter, a letter pair or one of the 227 list words. For each
kind, five seeds: share of such labels whose written form also occurs in the generated text, and its length over
the text's mean word length. Observed in the manuscript: 62.3% of 1,159 label tokens occur in the running text
(this script counts P, C and R loci as text; v_e1's 59.2% is against paragraph text), length ratio 1.06 (5.27
against 4.98 characters).

| label would be | share also in text | length ratio | both within the registered bands |
|---|---|---|---|
| a letter | 0.99 | 0.87 | no |
| a letter pair | 0.91 | 0.87 | no |
| a list word, any | 0.42 | 1.37 | no |
| a list word, by frequency | 0.61 | 1.22 | share yes, length no |
| manuscript labels | 0.62 | 1.06 | |

- **Reading as registered: no single class (V), with the observed point between classes.** A mix of about 38%
  letters and pairs with 62% list words gives the share and a length ratio of 1.18, which misses the manuscript's
  1.06 by 10.3% against a band of 10%: a mixture all but fits, so I count this as "between", not as V.
- What it shows: labels are not single letters or pairs (those forms would nearly all be in the text), and they are
  shorter than this cipher's list words. One tuned instance; the length of list-word forms is a design choice of
  b5's table (five slots), not a property of the cipher shape. Weak.
- **Verification (`v_e8.py`, results/v_e8.md, 14 Dec).** Every value reproduces (to 1e-12, and by exact
  enumeration); seeds 6 to 15 change no decision. The reading "between" is right and was understated here:
  - The 10% miss on length exists only because I forced the share to match exactly. Under the registered bands a
    mix of letters and pairs with list words passes both measures at any short-unit weight from 38.3% to 56.8%.
    So a mixture fits outright, and the test could not have rejected mixtures.
  - One deviation: the script's manuscript text is P+C+R loci, not paragraph text only (registered point
    0.601/1.056 against 0.623/1.059; same reading).
  - The frequency-weighted list-word class is itself a mixture: 19 of the 227 list words have one or two letters
    and carry 32% of its weight. On the 859 tokens from one-word loci the manuscript point is 0.542/1.126 and that
    class meets both bands.
  - The list-word share in text depends on nulls and text length (0.37 for long list words; 0.10 without null
    tokens; 0.07 at 5,000 tokens). By label type, not token, the manuscript share is 0.47.
  - "Not letters or pairs" holds pooled, not for multi-word loci (0.77/0.86).
  So e8 puts no pressure on the account that labels are a mix of cipher units.

### b9: no plaintext, two writing habits (sufficiency only) (`b9_PREREG.md`, `b9_generators.py`, `b9_run.py`, results/b9.md)

Pre-registered. T9 = b8's S2 (invented words through C7's machinery, nothing re-tuned) plus an edge habit (the form
of a word is drawn with a preference set by the last glyph of the word before it in the line, strength kappa, from
a random preference table) and a line-start habit (a gallows-initial form with probability gamma). kappa and gamma
tuned at seed 101 on the within-line link and line-initial gallows only: kappa 1.5, gamma 0.3.

- **Result: none of the three registered readings cleanly; a partial sufficiency.** The habit produces the link in
  kind, and its loss at the line break comes for free: share retained across a break -0.01 to 0.03 on all five
  seeds (manuscript 0.013), line-initial gallows 0.21 to 0.24 on all five (0.222), with interior gallows staying
  in range. But the size of the link is not controlled: 0.20 to 0.46 bit over seeds against 0.19, inside the
  tolerance on one seed of five, because the preference table is drawn afresh for each seed and kappa was tuned on
  one draw. The tuned item is therefore not "reached" by the 3-of-5 rule.
- **Cost.** Fit 18 of 23, held-out 15 of 24, against 19 and 16 for both S2 and C7 on the same split. T9 gains
  line-initial gallows, the position of the long-range peak and the line-break share; it loses adjacent exact
  repeats and LD<=1 (now seed-dependent, 0.004 to 0.013), the self-citation ratio, the height of the long-range
  peak and next-word predictability, since choosing a form by its neighbour disturbs repetition and makes the
  next word more predictable (lag-1 MI 0.15 to 0.22).
- **What it shows.** A contentless procedure can have the within-line link and start lines with gallows, which no
  candidate did before; the loss at the line break is built into the habit (see b10's verification). The same
  habits could be given to the cipher. Followed by b10 (one table for all seeds).

### b10: b9 with one preference table for every seed (`b10_PREREG.md`, `b10_params.json`, results/b10.md)

Pre-registered after b9. One change: the edge habit's preference table is drawn once (seed 4109) and used for all
seeds. kappa 1.25, gamma 0.3 (tuned at seed 101 on the two targets only).

| items reached in at least 3 of 5 seeds | fit /23 | held-out /24 |
|---|---|---|
| C7, cipher of Pliny (b7) | 19 | 16 |
| S2, invented words, same machinery (b8) | 19 | 16 |
| T9 with one table: S2 plus the two habits | 21 | 17 |

- **Reading as registered: Reached.** The within-line link is 0.21 to 0.23 bit on all five seeds (manuscript
  0.19), the share kept across a line break -0.03 to 0.03 (0.013), line-initial gallows 0.21 to 0.25 (0.222).
- **Gains beyond the tuned items, as corrected by the verification.** Lag-1 word MI 0.12 to 0.17 (0.151) on all
  five seeds, the position of the long-range peak, and the line-break share. Lost against S2: self-citation
  ratio, height of the long-range peak. (I first wrote that T9 gains the adjacent-repeat items; that was wrong.
  S2 already reaches adjacent exact on 4 of 5 seeds and LD<=1 on 3, C7 on 3 and 3, as b8 and b7 record.)
- **Verification (`v_b10.py`, results/v_b10.md).** All 235 marks recompute; the generator reproduces word for
  word; the registered reading "Reached" holds. But "21 against 19" overstates it:
  - Two of the 21 are the tuned items, and the fit count depends on the table: over 12 other preference tables
    (60 runs) adjacent exact repeats are reached by 2 tables and LD<=1 by 7, so a typical table gives fit 19 or 20.
    The link itself is reached by 10 of 12 tables, gallows and lag-1 MI by all 12. The held-out net gain of one
    item is stable. kappa retunes to 1.0 to 1.5 by table: it belongs to the draw, not to the habit.
  - **The line-break result is built in.** The habit is off at the start of a line by construction, and the item
    has an absolute tolerance that passes once the within-line link is not zero. The manuscript's drop is matched
    by assumption, not explained.
  - **Deviation not recorded until now.** The registration says sticky repeats are left as C7 makes them; the code
    redraws them. With the registered behaviour (kappa 1.5) the implied counts are fit 20, held-out 18; the loss
    of the self-citation ratio and peak height and the gain of the peak position come from that redraw.
  - **The cipher with the same two habits** (built by the verifier on C7 with Pliny, no retuning): link 0.214,
    line-break share, gallows and peak position all on 5 of 5 seeds; lag-1 MI on 2 of 5 (same mean, wider
    spread); adjacent exact 0 of 5 (just above the band). Implied fit about 20, held-out 16, against 21 and 17.
    The gap is one seed-spread item and one table-luck item: not evidence for the no-plaintext account.
  - b10 is a second attempt after b9 (disclosed); the nine inherited parameters were tuned on the manuscript in b7.
- **What stands.** A procedure with no plaintext, given these two habits, has the within-line link and the
  line-initial gallows after tuning and the lag-1 word MI without tuning, on nearly every table tried. That it
  loses the link at a line break is assumed. The cipher gets the same from the same habits. Sufficiency, level
  with the cipher: the bake-off still does not separate them.

### b11: a simple no-plaintext method against the cipher (14 Dec 2026; `b11_PREREG.md` sha c4a961be..., `b11_generators.py`, `b11_run.py`, results/b11.json)

Pre-registered, at the user's request: can a procedure simple enough for a scribe, with no plaintext, match the
manuscript better than the cipher? R11 "rule and reuse": one sheet of three columns of glyph groups (b5's PREFIX,
CORE, SUFFIX, 45 entries, the columns C7's forms come from) and five habits (new word from the columns, top
preferred; copy a nearby word, sometimes changing one part; of six candidates prefer one that suits the last glyph
of the word before; gallows at line start; shifted column preference on B pages). Seven parameters, no table.
An untuned smoke run (seed 1, defaults) was looked at before tuning.

- **Tuning** (226 trials, seed 101): 17 of 23. p_reuse 0.083, tau 5.4, p_mod 0.43, p_long 0.6 (upper bound),
  ab_rot 1, kappa 1.02, gamma 0.21.
- **Scored once, seeds 1 to 5:** fit reached 17 of 23, held-out reached 18 of 24 (means 16.8 and 17.4). C7 on the
  same split: 19 and 16 (means 17.6 and 16.4). Registered reading: **level**.
- Fit missed: word-length spread, one-glyph and nine-glyph words, hapax share of types, `f_irrev`, adjacent exact
  repeats. Held-out missed: `h_peak_R`, `i_char_bits`, `j_one_page`, lag-1 word MI, A-B Jaccard, word-length
  autocorrelation.
- **Verification (`v_b11.py`, results/v_b11.md).** All marks for R11, C7, S2 and T9 recompute; regenerated runs
  match. What it adds:
  - "Level" is fragile: fit 17 is exactly the threshold, held there by one item (`a_h2_raw`) by 0.002 to 0.009.
  - **The preference table is the best of 13.** Twelve other tables, parameters not retuned, give fit 12 to 16
    (none 17) and held-out 15 to 17. A retune per table was not done, so luck of the table and tuning to it are
    not separated.
  - **The sheet carries the manuscript.** No Voynich word data is read, but the hand-built columns and their
    order do the work: short forms cover 62% of real tokens; shuffling column order gives 8 to 12 fit and 8 to 11
    held-out; equal weights give 4 and 4. C7 uses the same columns.
  - Held-out items R11 reaches and C7 does not: `h7_lb_retained` (built in, as for T9), and class MI, lag-5 and
    lag-20 word MI and peak position, all four of which come from the manuscript's A/B page labels and fail at
    ab_rot 0. C7 only: `h_peak_R`, `i_char_bits`, `j_one_page`, none built in.
  - Ablations (fit / held-out): no reuse 16 / 17; no edge or gallows habit 12 / 15; one candidate 13 / 15;
    columns only 12 / 13. The habits matter; reuse barely.
  - 57 further settings (p_long up to 1.0) beat neither 17 nor 18. My registered line "word-shape items favour
    neither" was false: they favour C7, whose table buys word-length spread, hapax share, `f_irrev` and exact
    repeats. The three b11 files share one timestamp and are untracked, so the order of writing cannot be shown
    from the files (the registration hash was printed before the first tuning run, in the session log only).
- **What stands.** A method with no plaintext and no table, on the favourable preference table, scores about the
  same as the cipher on held-out items (18 against 16) and two lower on fit items. On other tables it is lower on
  fit. Not ahead. The cipher's table buys vocabulary and word-length spread that the three columns do not give.

### Where the e and b series leave the hypothesis (13 Dec 2026, end of session)

- **The generator bake-off cannot decide it.** b8 shows that any word-building mechanism can be driven by a text or
  by nothing with the same scores, and any habit added to one side (an edge-glyph rule, a line-start rule) can be
  added to the other. Further rounds would raise both totals together. The line is closed as a discriminator; it
  stays useful for sufficiency (what a procedure must contain).
- **Tests where content has to show are the ones that can move it.** Done: labels against their page, repeated
  plants, herbal first words (e1), names per word (e5). All come out the way a text with no content would, and all
  leave one cipher shape standing: a large nomenclator with dozens of forms per word.
- **Cost of that shape (arithmetic, not a test)*.** The 994 label loci carry several hundred distinct label words;
  if each is a name with 23 to 50 available forms, the label names alone need a table in the order of ten thousand
  entries or more, of which the manuscript uses one or two per name. That is a cost, not an impossibility, and a rule that generates forms would avoid the table. Compared with period
  key sizes in e9 below.
- **The word-for-word code is in trouble for European plaintext, post hoc.** It can meet the vocabulary and
  word-order figures (e7), but it cannot repeat a word more often than its plaintext does, and European texts
  repeat the previous word 2 to 90 times less often than the manuscript. Labels as names needed that code (e5).
  So, for a European-language plaintext, no cipher shape tested here both fits the text and lets the one-word
  labels be names. What is left: the sub-word cipher with labels that are not names (e8: not single letters or
  pairs; a mix of units all but fits); a word code of a language with heavy word repetition and a large vocabulary
  (the three tested lose their repeats when brought to the manuscript's vocabulary); a text with no content.
- **Not a proof.** The first of those three is a meaningful text. The notes' balance is unchanged*.
- **What cannot be done from here.** Manuscript-length human gibberish needs people writing by hand for weeks; the
  only human samples to hand are Gaskell and Bowern's short ones, already scored on the battery (b3, 8 to 14 of
  37). Separating the sub-word cipher from no content by statistics is closed by b8: that cipher passes nothing
  of its plaintext's order to the page, and with 36 forms per unit in 35,000 words each form occurs about five
  times on average (34,774 words over about 6,800 types), too few to merge forms and test for a language underneath (d1's class induction finds as little
  structure in the synthetic cipher as in the manuscript).
- **Search for a long human gibberish corpus (13 Dec, three web searches).** Found only what is already used:
  Gaskell and Bowern's 42 short samples (github danielgaskell/voynich). A candidate of manuscript length exists
  in kind, Kelley's Liber Loagaeth (BL Sloane MS 3189, 1583, 65 leaves of an invented "angelic" text), but no
  plain-text transcription turned up, only a Scribd fragment and the BL catalogue record; Boxer's "Fingerprinting
  Gibberish" (CEUR-WS Vol-3313) compares the Enochian of Sloane 3188 with the manuscript and, by the search
  summary, finds them substantially different. That paper was not opened. Transcribing Sloane 3189 and running
  the battery on it would be the nearest thing to a manuscript-length human-gibberish control; not done.
  Access probe the same day: the BL record (searcharchives 040-002115573) carries two ARKs
  (vdc_100163611312.0x000001, vdc_100000000653.0x000377); both return 403 AccessDenied as IIIF manifests at
  bl.digirati.io by curl, and the record's static HTML has no manifest link. Opened in a browser the same day, the record reads "Digitised Content: ...
  (digital images currently unavailable)". So the scan is offline at the BL, an outside blocker. The record also
  says that from f. 10r the book is "letters and numbers which fill grids of 49 rows by 49 columns", so most of it
  is not running words and it would be a poor control for a word-level battery even if it were online.
- **e9: cost of the surviving cipher against keys actually used (14 Dec 2026; `e9_PREREG.md` sha 6c3449bf...,
  `e9_cost.py`, results/e9.json).** Pre-registered; a cost comparison, not a test of meaning. C7 as fitted has
  300 units (letters, letter pairs, 227 list words) with 36 forms each: 10,800 table entries for one language,
  16,310 distinct forms over tables A and B. A manuscript-length run uses 6,768 of them (58% never used). Period
  side, from this repository's own profiles (1,118 with a year): signs seen per cipher, 56 records to 1500, median
  44.5, 95th percentile 88, maximum 144 (ferdinand1477; then visconti1446 136, ferdinand1478 133); 457 records to
  1700, median 52, maximum 1,456 (yard1699, a printed nomenclator numbered by hand). C7's table is 75 times the
  largest pre-1500 record and 7.4 times the largest to 1700. Registered reading: **outside recorded practice.**
  - Checked by hand as registered: the three largest pre-1500 records give at most 5 or 6 signs a letter
    (ferdinand1477 5 a vowel, 4 a consonant; visconti1446 "up to six"); C7 needs 36 for every unit. The largest
    key by listed entries to 1500 is the Cifra general of the Catholic Monarchs (esp318, dated 1500, 683
    entries); C7 is 16 times that.
  - Limits. The sign count is what was seen in a ciphertext, a lower bound on the key. The repository is a sample
    of surviving diplomatic ciphers, not of everything written. The comparison is with C7 as fitted: 36 forms is
    what the battery asked for, and e1's own estimate (23 to 50 forms a name) agrees, but another cipher shape
    could cost less. A rule that makes forms needs no table; then the question is whether it can be read back.
    My first summary ("a key far larger than any recorded for two and a half centuries after the vellum") was
    overstated; see the verification.
  - **Verification (`v_e9.py`, results/v_e9.md, 14 Dec).** Every figure reproduces, but the period side is not
    key size and the registered reading does not survive it. (1) 144, 136 and 133 are signs seen in one letter
    each, and ferdinand1477 and ferdinand1478 are the same letter. (2) The script silently drops 38 pre-1500
    profiles whose sign count is not a number; among them trezzo1464 (221 signs seen) and tranchedini1446 (172).
    (3) puebla1495 and puebla1496 use a one-part code numbered to at least 1,885
    (`targets/puebla1495/key_excerpt.tsv`; full size not confirmed); with it the table is 5.7 times the pre-1500
    maximum and the registered rule reads **between**, not "outside". esp318 is 704 entries plus an alphabet.
    Where profiles state a key's number range it is 2.6 to 74 times the signs seen; falkenberg1631 runs to 3,999.
    No key to 1700 reaches 10,800. (4) C7 side: only 8,601 of table A's 10,800 slots are distinct forms; 2,487
    slots (23%) sit on forms shared by two or more units, so C7's table as built cannot be read back. Of the 6,768
    forms a run uses, 3,960 occur only as nulls; real text uses 4,977 entries. Letters and pairs take 3,312 slots.
  - **What stands from e9:** the fitted table is about 3 to 6 times the largest keys recorded, and no recorded key
    gives more than about six forms to a unit against C7's 36. Weaker than first written.
- **e10: can the cipher fit with a key of recorded size? (14 Dec; `e10_PREREG.md` sha 98081d25..., `e10_tune.py`,
  results/e10_K*.json).** Pre-registered before v_e9 reported. C7 re-tuned with b7's tuner (21 fit items, 226
  trials, tuning seed 101) under a cap on (73 + list words) x forms. Unconstrained C7: 19 of 21.

  | cap | table found | list words | forms | fit at tuning seed | mean, seeds 1 to 5 | reading |
  |---|---|---|---|---|---|---|
  | 150 (registered) | 146 | 73 | 1 | 11 | 9.0 | does not fit |
  | 1,456 (registered) | 988 | 915 | 1 | 13 | 12.0 | does not fit (at the threshold of 13) |
  | 1,885 (post hoc, Puebla) | 1,868 | 861 | 2 | 14 | 13.4 | between |
  | 3,999 (post hoc, falkenberg1631) | 3,676 | 1,765 | 2 | 15 | 13.8 | between |

  Lost at every cap: hapax share of types and of tokens, one-glyph words, `f_irrev`, `j_jacc_excess`,
  adjacent near-repeats; type-token ratio and Heaps up to 1,885. The vocabulary items are what the 36 forms were
  buying, and v_e9 shows how: more than half of the forms a C7 run uses occur only as nulls. So the fitted cipher
  gets the manuscript's vocabulary from thousands of meaningless filler words, not from its plaintext.
  - Limits. The two registered caps came from e9's figures, which v_e9 corrected; the two larger caps are post
    hoc. One cipher shape; 226 trials is a search, not a proof no setting exists; K15's draws were confined to
    forms under 2.5 and list words under 80 (the whole region the cap allows). Deviation: none in the objective.
  - **Verification (`v_e10.py`, results/v_e10.md, 14 Dec).** All 24 stored runs reproduce, and a replay of the
    procedure lands on the stored parameters. Corrections:
    - **The registered "does not fit" at 1,456 does not survive a wider search.** The verifier found 14 there
      (4 forms, 291 list words, overlap 0, p_single 0.9, p_sticky 0.5; five-seed mean 13.0; four of eight
      neighbours also 14), so that cap reads "between". At 3,999 it found 16 (mean 15.0), still "between". 150
      stays at 11. Both gains were found by hand after seeing the data.
    - The tuning seed flatters every candidate: unconstrained C7 scores 16, 19, 17, 18, 18 on seeds 1 to 5, mean
      17.6 against 19 at seed 101. Like for like the loss is about 17.6 to 13.0 at 1,456 and to 15.0 at 3,999.
    - `b_len1` and `j_jacc_excess` are missed by unconstrained C7 too, so they are not losses; `f_irrev` and
      `b_len1` are not vocabulary or repetition. Near-repeats are too few while page sharing is too high.
      `c_ttr` cannot be reached at 150 or 1,456 by arithmetic (types cannot exceed table slots).
    - The cap formula counts one of the two language tables and the base is not exactly 73 (84 plus list words
      less coincident short words). Real slots built: 231, 1,771, 3,728, 6,962 for the four caps. e9's 10,800
      uses the same one-table convention. Draws were confined to 20 forms or fewer; the verifier tried 21 to 40
      at 3,999 and got 14 at best.
    - The null observation holds: in C7 59% of types and 78% of words used once are nulls only; frozen C7 with
      p_null 0 scores 11. The capped best settings keep p_null at 0.15 to 0.21.
  - Reading, as corrected. With a key of recorded size the cipher fits worse, by about 3 to 5 items of 21 on like
    seeds at the larger caps and more at 150; only the 150 cap reads "does not fit". The loss is real but
    graded, and part of it is arithmetic. The firmer finding is the nulls. e11 (`e11_PREREG.md`, no nulls and nulls capped at 5%) is registered.
  - e11, N0 (no nulls at all; `results/e11_N0.json`, 226 trials, 14 Dec): **fits without filler** by the registered
    rule. 18 of 21 at tuning seed 101; seeds 1 to 5 give 17, 16, 15, 15, 17, mean 16.0, which is exactly the
    registered threshold (16 or more), so the reading holds by nothing to spare. Missed at seed 101: `b_len_sd`,
    `c_hapax_types`, `k_jsd_halves`; on other seeds also `d_adj_exact`, `b_len1`, `d_adj_ld1`. So the nulls were a
    convenience of the b7 fit, and the e9/e10 point that most rare words were filler carries no weight against
    the cipher. What the tuner did instead: the word list grew from 227 to 1,818 entries (near the top of its range)
    and `overlap` went to 1; by e10's size formula the table is 60,512 slots, about 5.6 times frozen C7's and
    about 15 times the largest numbered key in the profiles (3,999). The filler is traded for a much larger key,
    which makes the e9/e10 cost point stronger, not weaker. (The last two sentences are corrected below.)
  - Verification of N0 (`v_e11.py`, `results/v_e11.md`, an independent re-implementation of the 21 items): every
    count and missed list reproduces (seeds 101 and 1 to 5), and the search replays to the stored parameters.
    Seeds 6 to 10 give 15, 16, 16, 17, 16; the ten-seed mean is 16.0 (sd 0.82), so 16.0 is the generator's level
    and it sits on the registered threshold: the reading "fits without filler" holds by the rule with no margin
    (one `c_zipf` flip on seeds 1, 2 or 4 would read "between"). No other seed reaches the tuning seed's 18.
    Corrections to the reading above:
    - Size. The table has 1,880 units and 60,160 slots, 55,162 distinct forms. Like for like (distinct forms,
      frozen C7 has 16,310 over A and B) N0 is 3.4 times frozen C7, not 5.6, and 13.8 times a 3,999-entry key.
      N0 writes fewer distinct forms than frozen C7 (about 5,600 against 6,768). "At the price of a larger key"
      is not tested: no run combines p_null 0 with a size cap, and one search ending at 1,818 list words does
      not show a smaller table cannot reach 16.
    - What is lost. `k_jsd_halves` is 0.0023 against the manuscript's 0.0624 at every seed: with overlap 1 there
      is one table for both languages, so the A/B difference is gone (frozen C7 reached it on 4 of 5 seeds).
      `c_hapax_types` is missed at all 11 seeds (frozen C7 matched it at all five). Against frozen C7's mean of
      17.6 on seeds 1 to 5, removing nulls costs about 1.6 items.
    - "Without nulls" is exact (0 of 34,774 tokens at each seed); "without filler" is wider than tested:
      `p_pool` rose from 0.131 to 0.238, so about one word in four is a re-emission of a recent word, and 96% of
      hapax are homophone forms of list words. 60.5% of tokens are forms shared by two or more units, so the
      table cannot be read back; this is inherited from C7's slot grammar.
    - Deviations: the JSON label says "fits at that size" (same rule); `BASE = 73` is off for these parameters;
      the registered null-share instrumented run was not done (0 for N0; owed for N5 and frozen C7).
  - e11, N5 (nulls up to 5%; `results/e11_N5.json`, 226 trials, 14 Dec): **fits without filler** by the registered
    rule, with margin. 19 of 21 at seed 101 (missed `b_len1`, `b_len_sd`); seeds 1 to 5 give 18, 17, 19, 17, 17,
    mean 17.6: the same as frozen C7 (19; 17.6). Best p_null 0.040; word list 1,103; homo 40 (at its bound);
    overlap 0.12; p_pool 0.58.
    - Check (the verifier's `v_e11.py` run by me on these parameters, rows in `results/v_e11_N5_runs.jsonl`; not
      a separate agent): all six stored counts and missed lists reproduce. Seeds 6 to 10 give 18, 18, 18, 18, 17;
      ten-seed mean 17.7. `b_len1` and `b_len_sd` are missed on all 11 seeds; `j_jacc_excess` on 6, `c_zipf` on
      5. Unlike N0 it keeps the A/B difference (`k_jsd_halves` matched on all 11) and the hapax share. Of the 16
      older b3 held-out items it matches 12 to 14 (frozen C7: 12 to 14).
    - Seed 1, instrumented: 1,386 of 34,774 tokens (4.0%) are not from their unit's own list (nulls); 6,753
      types, 4,839 hapax, of which 3,536 are forms of list words. Table: 1,173 units, 46,920 slots in A, 78,453
      distinct forms over A and B (frozen C7: 16,310, so 4.8 times). 14,885 tokens (43%) are forms that belong
      to two or more units.
    - Reading of e11 as a whole. The fitted cipher's 22% nulls were not needed: 4% does as well on the fit
      items, and none at all sits on the registered bar but loses the A/B difference and the hapax share. So the
      e10 line "the firmer finding is the nulls" is withdrawn as an objection to the cipher. Both no-filler fits
      use a word list of 1,100 to 1,800 entries with 32 to 40 forms each and re-emit a recent word for a quarter
      to more than half of words (p_pool 0.24 and 0.58, against 0.13); whether a smaller table would do without
      nulls was not tested. Limits as registered: one cipher shape, one 226-trial search per variant. The
      registered instrumented null-share figures for frozen C7 are v_e10's (59% of types, 78% of hapax nulls only).
- Next, not done: the edge-glyph link's dependence on line position as a content-free habit;
  manuscript-length human gibberish (not runnable here).

## 0--. 10 Dec 2026: label loci restored in the IVTFF parser (issue #1756, Youngwoo Yoon)

Reported by Youngwoo Yoon (yyw0220-rgb) in issue #1756, with ChatGPT. `parse_ivtff.py` accepted only the locus
position codes `@ + * =`; IVTFF 2.0.1 (Table 8) also uses `&`, `~` and `/` (an `&` separates two entries on one
circular line), so those loci were dropped. Fixed (the class is now `[@+*=&~/]`; `!` is still skipped) with a unit test,
`tests/test_parse_ivtff.py`, which fails on the old pattern. **Reported, not reproduced here** (voynich.nu and his
copy of ZL3b-n.txt are refused by this review environment's network proxy): on ZL3b-n the fix adds 336 label loci
(5,049 to 5,385 loci, 38,592 to 39,020 tokens; L 693 to 1,029; 270 of the 299 zodiac labels Lz), leaves the 4,130 P loci
unchanged, and dropping the new IDs gives back the committed TSV byte for byte. **Effect here:** none on any figure.
Every analysis in this folder reads locus P only, and the private parsers in `b1_segmentation.py`, `v_a2.py` and
`v_a5.py` also keep P only. The committed `data/ZL3b-n.words.tsv` is left as it is (its hash is pinned by
`contributor_jaeger_linebreak/`); a run of `parse_ivtff.py` on the raw file now includes the labels. His a/e split
across the zodiac panels (more a from Pisces to Cancer, more e from Leo to Sagittarius) is recorded in the issue,
not checked here, and chosen after inspection by his own account.

## 0-. 8 Dec 2026: line-break control for the edge-glyph link (issue #1520, Andreas Jäger)

Contributed by Andreas Jäger (JaegerAndi) in issue #1520 (8 Dec 2026), with Claude and GPT; his bridge files from
the issue's first comment are in `contributor_jaeger_linebreak/` (README, `cyphersolver_bridge.py`, its test, and the
recorded output `cyphersolver_bridge.json`; no source texts). The note itself is on Zenodo,
doi:10.5281/zenodo.24963905 (not opened from here: doi.org, arXiv and voynichswarm.com did not answer this host).

**Claim.** Mutual information between the last glyph of a word and the first glyph of the next, minus the mean of
100 position-matched word shuffles: within a line, and across a line break inside a paragraph. On ZL3b (this
repository's `parse_ivtff.py`, 34,774 tokens) the within-line excess is 0.193 bits and the across-break excess
-0.002 (3,387 break pairs): share retained -0.010; IT2a -0.011. Medieval verse in its native lines drops too:
the same 34,774 Old Occitan words (TrovaCor) retain 0.139 in native verse lines and 0.647 when recut into the ZL
line and paragraph layout. So a sharp drop at line breaks is what native-line verse also does; it does not show
that the text is verse. Zhang and Sheng's 0.679-1.297 for 29 plaintexts (as quoted in the issue) come with no
native-line comparison.

**Checked here (S: `d1_linebreak.py`).** An independent script (raw EVA last/first character, not his glyph
grouping; null = shuffling the second word among pairs of the same Currier language, 100 shuffles, seed 1) on
`data/ZL3b-n.words.tsv`, locus P: within-line MI 0.195, null 0.009, excess 0.186 (30,645 pairs); across-break MI
0.038, null 0.036, excess 0.002 (3,386 pairs); share retained 0.010. The Voynich half of the claim holds with a
cruder null. `results/b4.md` section 5 agrees: glyph I 0.195 within ZL lines against 0.171 for all consecutive pairs
(unshuffled). His `cyphersolver_bridge.json` records `zl_tsv_byte_identical: true` and 5,049 rows, which matches the
committed TSV. **Not checked:** the TrovaCor and 41 verse-manuscript figures, and the Zhang and Sheng and Voynich Swarm
references.

**Zenodo archive checked (10 Dec 2026).** Record 10.5281/zenodo.24963905 (created 8 Dec 2026, "Verse Lines Also End the
Word-Boundary Link: A Control for the Line-Break Test of the Voynich Manuscript") was fetched through the Zenodo API:
`voynich_verse_lines_data.zip` (132,414 bytes, MD5 dfab4a4a...0e16, SHA-256 ed78322e...1f17) and
`Jaeger_2026_Voynich_verse_lines_v1.pdf` (63,863 bytes, MD5 2939513a...be48), both matching the MD5 Zenodo lists. Not
copied here.
- The zip's own `SHA256SUMS` (34 files) checks: 34 of 34 OK.
- The two corpus digests the bridge requires (`ZL_SHA` bf5b6d4a...cafc, `IT_SHA` 7f27a8b0...6fb5) are the ones
  `code/00_daten.sh` checks when it downloads ZL3b-n.txt and IT2a-n.txt.
- `TSV_SHA` (346fea56...e26d) is the SHA-256 of `data/ZL3b-n.words.tsv` on main today. `PARSER_SHA` (44c03db1...f6c7)
  is `parse_ivtff.py` at the pinned commit e465aaab; the file has changed since (now 27dbe6f4...2d89, the label-loci fix
  of issue #1756), so the bridge runs only against the pinned checkout, as its README says.
- The bridge does not hash `code/gp.py` and `code/vms.py`, which it imports from the archive. Their SHA-256 in the
  archive's `SHA256SUMS` are c1093861...d727 and 074b6053...9b40.
- The note's figures (`notiz/zahlen.json`: ZL within 0.193, across -0.002, ratio -0.01; IT within 0.177, ratio -0.01)
  are the ones in `cyphersolver_bridge.json`.
The bridge itself was not re-run here (it needs ZL3b-n.txt and IT2a-n.txt from voynich.nu and the TrovaCor checkout).

**Effect on this target.** None on the verdict or on the b5 result: the held-out battery has no cross-break
edge-glyph item. If a b6 battery adds one, score it with the within-line strength and with both native-line verse
and recut controls (his suggestion; added to Still open in section 0).

## 0a. 28 Oct 2026: corrected parse re-run; b5 pre-registered generator bake-off

**Parse fix propagated.** `parse_ivtff.py` now treats `<->` as a word break and keeps `{..}` groups. ZL locus P:
34,774 tokens (was 34,116). All a/b/c scripts re-run (results/*.md and *.json overwritten; old values in git).
Headlines barely move: h2 with space 2.107 (was 2.117), raw EVA no space 2.319 (2.311). b3 needed one
change (shipped Naibbe ciphertext is 10 tokens short of the new N; wrapped). b3 on the new parse: Naibbe
19-23/37, autocopist 11-13, Rugg 12-18, languages 13-16, gibberish 10, voynich_B 32. Sections below still
quote September figures where not corrected here.

**b5 (b5_PREREG.md committed a1b6821ce before any code; parameters frozen 3f1087039 before scoring).** Two
candidates, five free parameters each, tuned on 17 fit items (groups a b c f) only, scored once on 20
held-out items (d e g h i j k), seeds 1-5. Calibration: voynich_A scores 15/20 held-out against the whole text.
- **C, verbose slot cipher of Pliny's Latin** (books by section, one table per Currier language, 1,349-word
  nomenclator, 23 homophones per unit): fit 15-16/17; **held-out 10.8 (9-13)**, short 8.2.
- **G, drifting-source autocopist** (Timm & Schinner plus section-local sources, exact reuse, scribe habits):
  fit 5-6/17 (its parameters cannot move the character entropies or word-length spread inherited from the
  morph rules); **held-out 8.4 (6-11)**, short 9.6. Timm's original: 5-6.
- Neither reproduces (pre-registered outcome 4). **Failed by every seed of both:** exact and LD<=1 adjacent
  repeats, adjacent-page vocabulary overlap (Jaccard excess 0.037 real; G 0.007, C 0.011), and first-half vs
  second-half glyph-bigram drift (JSD 0.062 real; G 0.013, C 0.003). C also fails self-citation coverage and
  ratio and the MZ peak height (0.045 vs 0.31: a topic-ordered Latin source still gives no long-range peak
  once enciphered); G fails gallows placement, token and character predictability, and the MZ peak position.
- Reading*: the cipher family reaches the character and vocabulary statistics with a few parameters, the
  copy-and-modify family does not; neither reaches the page-level structure. The decisive targets are now
  three held-out items both fail: adjacent repeats, adjacent-page overlap, and the A-to-B drift. Next round
  (b6) should pre-register mechanisms for exactly those (a page-level reuse pool for the cipher; a drift in
  the table between scribes), with the same fit/held-out discipline. Results: results/b5.md, results/b5.json.

## 0c. 29 Nov 2026: b6, mechanisms for the three page-level failures (`b6_PREREG.md`, `b6_generators.py`, `b6_tune.py`, `b6_score.py`, results/b6.md)

b5's G and C plus three declared mechanisms each (G6: copy from previous page, eye stays on source, language habit
table; C6: recent-word pool, sticky homophones, B-table slot rotation); b5 parameters frozen, new ones tuned at seed 101
on four targets (adjacent repeats exact and LD<=1, adjacent-page Jaccard excess, first/second-half JSD), the 17 b5 fit
items as a guard, five new held-out items H6 (d1 class-bigram MI, word MI at lag 1/5/20, A-vs-B Jaccard). The
pre-registration is hash-checked, not committed. Seeds 1-5, scored once.
- **Outcome 4 of the pre-registration ("neither reaches").** Targets reached by at least 3 of 5 seeds: G6 two (adjacent-page
  Jaccard, JSD halves), C6 one (Jaccard; per-seed target counts 3, 3, 1, 0, 1 of 4). Neither reaches all four, and neither
  gets the three together that b5 failed on: G6 overshoots adjacent repeats (exact 0.019 vs 0.0084, LD<=1 0.072 vs 0.042); C6
  cannot move the drift (JSD 0.0035 vs 0.062: `ab_rot` 0 was chosen, the tables share 72% of homophones, so rotating
  slot weights does nothing).
- **Cost to what b5 had.** Guard: G 5.2 -> G6 3.4 of 17; C 15.2 -> C6 14.2. The meaningless mechanisms buy the page-level targets
  by giving up character-level fit; the cipher keeps its character fit and gains only overlap.
- **H6 does not discriminate and nothing carries the word-order structure.** A-vs-B Jaccard is matched by G6, C, C6 alike (and not
  by G, so it is the one H6 item a mechanism moved). Class MI 0.040 real: G6 0.014, C6 0.021, C 0.030; lag-1 MI 0.151 real: all 0.04-0.09;
  lag 5/20 (0.035, 0.029): C and C6 about 0 (a Latin excerpt plus a cipher keeps no page-level word-MI), G6 0.021 and 0.018 (closest).
- Reading*: the copy-and-modify family can be made to carry page-level structure (adjacency, drift, vocabulary overlap) at
  the price of its character statistics; the cipher family cannot be made to carry the drift or the long-range word MI by
  these parameters. That is a statement about these six mechanisms, not the families. Not tried: tuning b5's old parameters
  jointly with the new ones, a per-page topic pool for the cipher (drawing the plaintext from a different book per page), a
  drift in the table (not only the slot weights) over page order, more than 80 tuning trials (the tuner stopped at 2 of 4 for both).
  Guard values at the tuning seed and at the scoring seeds differ (G6 5 vs 3-4), so the guard rule should compare means, not one seed.

## 0b. 29 Nov 2026: d1, word-class induction and word-level MI at distance (`d1_wordclass.py`, results/d1.md)

Prompted by the question "what would it take to prove it is not language". The tests that were still open from
section 7: does Voynichese carry the distributional word-class structure of language at manuscript length?
Classes fitted on the first half (top 300 types, PPMI contexts, SVD 20, k-means), scored on the second half as
held-out class-bigram MI minus a shuffled-order null; word MI at lags 1-50 against the same null. N = 34,774.
- **The class structure is not empty.** k=12 excess: Voynich 0.040 bit (z 60; A 0.015, B 0.047), Latin 0.058,
  Italian 0.237, English 0.432; global shuffle 0.0005, order-3 character chain 0.0005, within-page shuffle 0.004.
  Removing adjacent identical tokens changes nothing (Voynich 0.039, Latin 0.061). The earlier claim "no
  function-word or POS-like structure" is **not supported**: Voynich sits at Latin's level, 1/6 to 1/10 of the
  Italian and English level, and far above every null.
- **The test does not separate the live hypotheses.** Autocopist (a4) 0.034, b5 verbose slot cipher of Latin (C)
  0.030, a word-bigram chain trained on Voynichese 0.057; the b5 drifting autocopist (G) 0.003 is too low. So the
  signal is first-order neighbour dependence (shared affixes and slot choice between adjacent words), which both
  copy-and-modify and a cipher of Latin reproduce, and which G's parameters lose.
- **Lag profile.** Word MI excess at lag 1: Voynich 0.151, Latin 0.248, Italian 0.625, English 0.954; by lag 5 it
  is 0.035 and at lag 20 0.029, and the within-page shuffle (topic only) already gives 0.028 and 0.035: nothing
  beyond adjacency except page-level vocabulary. English/Italian chains and texts show the same drop to topic
  level, so absence of long-range syntax does not separate Voynichese from a first-order language model either.
- Reading*: word-order tests rule out "random words" and "random characters", and cannot rule out a language of
  Latin-like freedom of word order. They need a positive comparator the size of Latin/Italian to mean anything,
  and the comparators here differ by 10x. Not checked: a word-class test on the Naibbe output, V and k
  sensitivity beyond the three k values, a Hebrew/Arabic/Greek comparator, line-boundary effects (pairs across
  line breaks are counted).

## 0. October 2026 update (11 Oct): b1-b4 folded in, c1-c3 added, site page rewritten

Prompted by RBA's post "Not deciphering the Voynich manuscript" (goflaw.substack.com, 22 Sept 2026) and
Ilya A.'s note on it (constructed languages, Markov generators as charts, Lindemann & Bowern's alphabet-size
figure). Sections 1-8 below are the September adjudication; where October changed a statement, this section
says so and the site page (docs/voynich.html) carries the corrected text.

**Reproduction.** The September corpora lived in a scratchpad on another machine. `fetch_corpora.py` now
re-downloads them (the 38 Gutenberg ids named in the old results; voynich.nu transliterations with browser
headers; ZL is still version 3b of 13/05/2025 and parses to the committed TSV line for line). The Italian
control (git-ignored `vatican5/corpus_it.txt`) had been rebuilt with its documents in another order; the
September sample begins at character 10,375,656 ("cumque predictus fcrdiuandu s rex ..."), so the script
freezes a copy from there into `data/corpora/corpus_it.txt` and every script's `_IT` points to it. With that,
b1, b2, b3 and b4 reproduce every committed value (b3/b4 differ only in float rounding and runtime). All
scripts had hard-coded paths to the other machine; a header now defines `_HERE/_CORP/_EXT/_IT` locally.

**Verification of b1-b4** (separate agents, `v_b1.py`-`v_b3.py`, reports in `results/v_b*.md`; `v_b4.py` run
for the first time, `results/v_b4.json`):
- b1 confirmed. Correction: the CV-syllable rows match Voynich h2 by token shape (a random C/V/CV generator
  gives 2.10-2.16), not by language; Aeneid syllable pair-violation 0.192 is a tail artefact (0.255 on
  lengths 1-5). Section 2's gap (syllabic writing, uncertain spaces) counts as tested: neither reproduces
  Voynichese for Latin or Italian. Glyph groups spelling syllables inside word tokens stays in (a).
- **Parse defect (all scripts).** `parse_ivtff.py` deletes the 740 `<->` marks between glyphs (drawing
  interruptions; they behave like word spaces), gluing 655 false compounds, and drops 394 `{..}` ligature
  groups with their glyphs. Fixed: h2 unchanged (merged 2.635 -> 2.646), pair violation 0.160 -> 0.145, merged
  length variance 2.48 -> 2.12, hapax 69.5 -> 67.7% (inside the single-book language range: drop "hapax above
  every language"). Not yet propagated; next step is a full re-run on a corrected parser.
- b2 confirmed numerically; three readings overturned. Picture-text MI excess 0.088 is only 1.3-1.5x a
  compilation of different works (the fair control), and it follows the gathering, not the drawing (quire O:
  z 0.4; hand+gathering fixed: 0.003 bit). Adjacency: a no-continuity model already gives 0.84 of the 0.81
  ratio; Voynich continuity is smaller than the books' across the volume, within their range inside hand+
  section, present within quires for every text, and breaks at each change of scribe. MZ height measures
  heterogeneity (a Latin window running into the editor's notes gives 0.31).
- b3 confirmed (20 items re-implemented, within 0.2%; Naibbe port faithful, shipped file = naibbe.py v1,
  52-card deck). Corrections: not pre-registered (battery and results in one commit); autocopist and Naibbe
  FAIL Zipf; autocopist glyph-entropy excess 0.4-0.6 bit, and it overshoots the MZ peak (0.47) rather than
  lacking it; Naibbe divcom short 16 not 17; tolerance tighter than sampling noise on 6 items (candidates
  still miss by 7-18 SE); JSD halves and MZ height reward the A+B mixture. Naibbe's missing long-range
  structure is the cipher's (plaintext 0.10 -> letter units 0.02 -> ciphertext 0.004). A Pliny-then-Dante
  Naibbe hybrid still drifts 0.003 against 0.063.
- b4 re-run identical; v_b4 agrees (h2 2.311, h3 2.068, folio bootstrap 2.27-2.33, A/B p 0.002 at 500 perms,
  cross-word glyph MI excess 0.169).

**c1 (comparators, `c1_comparators.py`, results/c1.md).** h2 under both conventions, every text cut to 34,116
tokens. Lindemann & Bowern count the space: ZL with space 2.117 raw / 2.509 merged against their 2.114 /
2.475, so the two conventions agree and must not be mixed. Their Appendix B is in `data/lb2021_wikipedia_h2.tsv`
(311 rows; lowest Hawaiian 2.765). With the space: Voynich EVA 2.12-2.14, Currier 2.35, merged 2.51, v101 2.53;
Toki Pona 2.334 (15 letters); Hawaiian Bible 1868 spelling 2.589; Setswana 2.652, Maori 2.656, Tongan 2.705;
Lojban 2.977, Swahili 2.980, Volapuk 3.091, Esperanto 3.108; 11 European languages 3.164-3.489. Without the
space Hawaiian 1868 (2.850) is below merged ZL (2.870) and v101 (2.897). So the absolute h2 is reachable by a
small alphabet with rigid syllables; at equal alphabet size (within 20%) the gap is still 0.33-0.54 bit, and on
h2/h1 (no space) every Voynich transliteration (0.60-0.71) is below every natural language (>= 0.75; Toki Pona
0.751). The CV languages fail word length (3.1-3.8), vocabulary growth (TTR 0.04-0.09 vs 0.21), hapax and
predictability (7-9x). b3 battery: Markov chains trained on Voynich 17/22/25 of 37 (fits, not hypotheses;
order 3 fails only the above-word items), Swahili and Esperanto 13, Vulgate 12, low-h2 languages 8-9, Toki Pona
8, Lojban 9, Latin-trained chains 7-9, random glyphs 6. Positional lock does not exclude Polynesian (Hawaiian
0.655 vs 0.644): correct b3's "natural language excluded by positional lock" to European languages. Zipf at
10,053 tokens: Voynich -0.99, random glyphs -0.87, Latin-trained order-1 chain -0.92; pooled human gibberish
-0.63 with 85% hapax, so the page's old "Zipf and hapax are reproduced by human gibberish" was wrong for the
pooled sample (corrected on the page).

**c3 (real period ciphers, `c3_period.py`, data/period/ built by its `_extract.py` from this project's own
targets).** 17 datasets, 18,604 signs, 1400-1490 (Mantua R1854 1428-30, Siena Concistoro 2308, Sforza BnF it.
1583 1446, Buda 1490, ...). h2 without spaces against 300 random same-length windows. Every transcribed
ciphertext of >= 250 signs sits 0.85-2.2 bits above Voynichese and -0.3 to +0.9 bit from Latin of the same
length; homophonic letters sit 0.24-0.62 bit above their own plaintext. benedict1399 is re-enciphered from
Puig's printed text (excluded from the chart). Homophonic/nomenclator chancery ciphers of a European language:
excluded.

**Corrections to sections below.** 4.2: hapax "above every language" falls with the parse fix. 5 (Live b):
"no implementation has been run at manuscript length" is out of date: the autocopist matches 9/37. 5 (Live c):
tested for Latin/Italian, now disfavoured. 7 items 1 (battery), 3 (illustration MI) and 4 (re-tokenisation)
are done (b3, b2, b1). 8 "Not checked" higher-order entropies, bootstrap, MZ, topic models, adjacency: done
(b4, b2). The two figures in two forms: merged h2 2.870 (a1 merge2 list) vs 2.646 (a4 list), both no space;
adjacency 0.907% within lines vs 0.82% across line breaks.

**RBA's post, compared.** Same transliteration and same character result (h2 2.07 vs 2.12 with space; Latin
3.36). Its Markov-chain h2 match is circular (a chain trained on Voynich reproduces h2 by construction). Its
"Zipf exponent 1.854, first report" looks like the frequency-distribution exponent, not the rank slope
(-1.04 here, Landini 2001). Its GRU masking effect (0.0055 nats, Latin ~0, Timm generator 0.007) is the
self-citation signal; our a4 shows most of it survives a within-page shuffle (0.238 of 0.269) and the
order-dependent part is Danish-verse sized (+0.031 vs +0.024). Its controls lack a within-page shuffle,
verse and a formulaic genre; that test is listed as open on the page.

**Still open.** Full re-run on a corrected parser; hybrid generator built to pass the battery; manuscript-length
human gibberish; RBA's masking test with the missing controls; f/p rules and line effects as alphabet-neutral
battery items; blind key test for any claimed key; cross-line-break edge-glyph link as a battery item, with
native-line verse and recut controls (#1520).

## 1. Verdict and confidence

**Established, and not disputed by anyone serious (L).** The object is a genuine early-15th-century codex:
vellum radiocarbon-dated 1404-1438 on four folios, iron-gall ink and period pigments throughout text and
drawings, five scribal hands sharing one writing system, provenance continuous from Prague c.1600 through
Baresch (1639), Marci (1665) and Kircher to 1912. The modern-forgery idea is dead.

**Excluded with high confidence*, robust to the transliteration (S).** That the text is a plaintext, a
one-to-one substitution, a letter transposition, a vowel-less (abjad) rendering, or a single-glyph-null
padding of any of eleven European languages tested (Latin, Italian, German, English, French, Danish,
Dutch, Swedish, Norwegian, Icelandic, Finnish) in ordinary word segmentation. Conditional character entropy
h2 is 2.18 to 2.35 bits in raw EVA and 2.66 to 2.89 bits under three independent glyph segmentations,
against a natural-language floor of 3.32 bits; any transposition of Latin gives at least 3.44; vowel
deletion leaves Latin at 3.52. This confirms Bennett (1976), Zandbergen and Lindemann & Bowern (2021) (L),
with the added point that it survives glyph merging and the Currier and v101 alphabets.

**Disfavoured*.** An unenciphered low-entropy non-European language (nearest published h2 is 2.77,
Hawaiian; L). Every published decipherment from Bax 2014 to the 2025-2026 LLM-assisted readings (L: none
has a reproducible key or survives blind application). Rugg's table-and-grille as the actual mechanism, and
free-edit self-citation as implemented here (section 5).

**Live, and not separated by this session or by the field (S, L).** (a) A verbose or positional cipher or
constructed encoding in which one plaintext unit becomes a rigid two- or three-glyph group, possibly with a
nomenclator; (b) structured meaningless text produced by a slot-preserving copy-and-modify procedure.
Every statistic that separates Voynichese from language is reproduced by at least one member of each
class. Judgement*: roughly even, perhaps 45:50 for (a):(b), with the remaining few percent on an
unenciphered exotic language. The three research camps reached the same shape of disagreement in 2022
(L: Gaskell & Bowern 2022 and Bowern & Gaskell 2022 published as a pair, one showing human gibberish
matches the statistics, the other showing ciphers do too).

## 2. Strongest counterargument first

All character statistics assume the transliteration and that EVA spaces mark plaintext units. Latin
re-segmented after {e, s, m} moves 60% of the way to Voynichese slot rigidity, and Latin cut into
vowel-final syllables is more rigid than Voynichese at equal length (S: v_a3). The exclusion therefore
covers word-boundary-preserving encodings of eleven languages in modern orthography; rule-based
re-segmentation, or a language with rigid consonant-vowel syllables written syllabically, was not tested.
Second, the verbose control that matches raw EVA on h1, h2 and their ratio at once produces words 2.3 times
too long (11.5 against 5.07 symbols) with Latin word entropy, so a letter-level verbose cipher of whole
Latin words is refuted by the session's own word-level data (S: v_a1). Both narrow the verdict; neither
overturns it.

## 3. Data

(S) ZL3b-n (Zandbergen-Landini, EVA, voynich.nu, version of 13 May 2025), paragraph text only, 34,774
tokens after dropping words with an unread glyph or extended-EVA codes (34,116 before the parse fix of
section 0a); Currier A 11,194 tokens, B 23,033; 6,986 word types. Cross-checked on RF1b-er, IT2a (Takahashi), GC2a (v101) and CD2a
(Currier). Parsed with `parse_ivtff.py`; uncertain word spaces (IVTFF commas, 2,463 in paragraph text)
were treated as breaks, and v_a2 shows the joined variant changes nothing material. Language controls are
single Gutenberg books (verse and prose distinguished where it matters) and an OCR'd 16th-century Italian
corpus containing about 8% Latin tokens (S: v_a1, v_a3). Entropies are plug-in; Miller-Madow correction
changes h2 by at most 0.007 (S: v_a1).

## 4. Key statistics (S)

### 4.1 Character entropies, bits, no spaces (a1, v_a1, v_a5)

| Text | h1 | h2 | h1-h2 | h2/h1 | mean word length |
|---|---|---|---|---|---|
| ZL raw EVA, Currier A | 3.832 | 2.353 | 1.479 | 0.614 | 4.98 |
| ZL raw EVA, Currier B | 3.859 | 2.182 | 1.677 | 0.565 | 5.12 |
| ZL raw EVA, all | 3.865 | 2.311 | 1.554 | 0.598 | 5.07 |
| ZL merged (benches, i/e groups, aiin, qo) | 4.039 | 2.870 | 1.170 | 0.710 | 3.7-3.9 |
| GC v101 (68 symbols) | 4.144 | 2.893 | 1.25 | 0.698 | 3.7-4.0 |
| Currier CD2a (35 symbols) | 3.857 | 2.660 | 1.197 | 0.690 | |
| Latin, Aeneid | 4.025 | 3.510 | 0.515 | 0.872 | 5.77 |
| German (diacritics folded 3.335) | 4.160 | 3.391 | 0.769 | 0.815 | 4.88 |
| Range of 11 languages (floor 3.32 folded) | 3.94-4.52 | 3.32-3.88 | 0.49-0.77 | 0.82-0.88 | 4.2-6.6 |
| Latin, vowels removed | 3.659 | 3.515 | 0.144 | 0.961 | 3.11 |
| Verbose cipher of Latin, every letter 2-3 symbols, 24 symbols | 3.901 | 2.325 | 1.576 | 0.596 | 11.52 |
| Verbose cipher, 8 letters kept single | 4.102 | 2.916 | 1.186 | 0.711 | 7.64 |

The redundancy is inside words: within-word h2 is 1.92 to 2.13 raw against 2.94 to 3.41 for languages.
Positional mutual information between glyph and position in word is 0.69 to 0.73 bits across ZL, Currier
and v101 against 0.17 to 0.27 for languages; 21 to 31% of glyphs are locked to one word position against
0 to 8% of letters (S: a5, v_a5). Greedy pair merging of the glyph stream closes the h1-h2 gap only after
about 40 merges, so an encoding of two- to three-glyph units drawn from 50 to 60 unit types is compatible
with the character statistics, a plain letter cipher is not (S: a5). The verifier's caveat stands: greedy
merging tests one heuristic, not the whole verbose class (S: v_a5). Word-level information budget:
425,468 bits, 12.47 bits per token, 0.82 times a Latin prose text of equal length under the same model
(S: a5, v_a5).

### 4.2 Zipf, hapax, vocabulary growth, 34,116 tokens (a2, v_a2)

| Corpus | Zipf slope, ranks 1-1000 | hapax % of types | Heaps beta | top-word share |
|---|---|---|---|---|
| Voynich all | -1.040 | 69.7 | 0.710 | 2.25% |
| Voynich A / B | -0.994 / -1.068 | 72.2 / 68.6 | 0.743 / 0.679 | 4.27% / 2.13% |
| Latin (Aeneid) | -0.820 | 67.0 | 0.749 | 4.9% |
| German | -1.045 | 65.1 | 0.779 | 3.46% |
| English | -1.056 | 55.1 | 0.675 | 4.68% |

All language-like, as the literature says (L: Landini 2001, Reddy & Knight 2011). Word-type entropy is
9.8 to 10.3 bits against 10.3 to 10.8 for Latin prose and 9.4 to 9.8 for Italian, French and German
(S: v_a1). The low top-word share is an A+B mixture effect (S: v_a2). Against single-book samples the
hapax rate is above every language, not inside the range (S: v_a5).

### 4.3 Word length, merged EVA (a2, v_a2)

| Corpus | mean | variance | variance / mean of (length-1) |
|---|---|---|---|
| Voynich all (raw EVA 5.07 / 3.73 / 0.92) | 4.11 | 2.48 | 0.80 |
| Voynich A | 3.93 | 2.89 | 0.99 |
| Voynich B | 4.20 | 2.27 | 0.71 |
| Aeneid alone / Confessions alone | | 4.97 / | 1.04 / 1.74 |
| Italian / German / English / Danish | 4.53 / 4.99 / 4.23 / 4.67 | 6.52 / 7.04 / 5.41 / 7.40 | 1.85 / 1.77 / 1.67 / 2.02 |

Correction from the verifier: the famous under-dispersion ("binomial word lengths") is a Currier-B
property; Currier A matches single-text Latin verse. The binomial-fit contrast in a2 was a search-cap
artefact.

### 4.4 Word grammar rigidity and repetition (a3, v_a3, a2)

| Statistic | Voynich | Latin | Italian | German | English |
|---|---|---|---|---|---|
| Pair-order violations against the best glyph order, length-matched (shuffle null 0.49) | 0.160 (v101 0.140) | 0.363 | 0.318 | 0.278 | 0.308 |
| Adjacent identical tokens, % and observed:shuffled | 0.907 / 2.5 | 0.047 / 0.1 | 0.047 / 0.1 | 0.157 / 0.3 | 0.137 / 0.2 |
| Line-initial first-glyph effect, Cramer's V, paragraph-first lines excluded | 0.277 | pseudo-lined prose 0.02-0.03; hexameter 0.148 | | | |

Voynichese is 1.7 to 2.3 times more rigid than any tested language. The glyph order derived from the
data with no assumptions, q, then p f sh, then ch, then o t k, then e ee, then d s a, then l r y, then
g n iin m, is the Stolfi and Zandbergen layout recovered blind (S: a3). The line-final effect reported by
a2 collapses to V 0.07 to 0.16 once the final m and g allographs are removed; the line-initial effect
survives and exceeds hexameter verse (S: v_a2).

### 4.5 Self-citation distances (a4, v_a4)

Nearest earlier token at edit distance at most 1 on the same page, every corpus poured into the identical
page and line skeleton:

| Corpus | median distance | within 10 tokens | within-page shuffle | global shuffle | long tokens (5+) within 10 |
|---|---|---|---|---|---|
| Voynich ZL | 14 | 0.269 | 0.238 | 0.167 | 0.225 |
| Latin (Aeneid) | 41 | 0.035 | 0.034 | 0.030 | 0.006 |
| English (Italian, German similar) | 17 | 0.176 | 0.177 | 0.164 | 0.019 |
| Danish (verse) | 15 | 0.196 | 0.172 | 0.138 | 0.035 |
| Autocopist (Timm-Schinner re-implementation) | 13 | 0.329 | 0.275 | 0.079 | 0.257 |
| Rugg grille | 36 | 0.067 | 0.249 | 0.066 | 0.033 |
| Rugg sorted table | 34 | 0.329 | 0.162 | 0.112 | 0.341 |
| Order-3 character Markov model trained on Voynichese | 19 | 0.194 | 0.194 | 0.194 | 0.119 |

Sequential excess (real minus within-page shuffle): Voynich +0.031, Danish verse +0.024, autocopist
+0.054, prose about zero. Page-vocabulary excess (real minus global shuffle): Voynich +0.102, languages at
most +0.058, autocopist +0.250. For long tokens the language baselines collapse to 0.035 or less while
Voynichese stays at 0.225, but a memoryless character model reaches 0.119: about half of that density is
word-internal structure, not copying (S: v_a4). Brute-force Levenshtein reproduced every Voynich locality
figure exactly.

### 4.6 Generator comparison (a4, v_a4, a3)

| Text | types | h2 raw | h2 merged | Zipf slope | hapax % | adjacent repeat | pair-violation |
|---|---|---|---|---|---|---|---|
| Voynich ZL | 7,236 | 2.311 | 2.646 | -1.040 | 69.7 | 0.0082 | 0.160 |
| Autocopist, two seeds | 11,660 / 11,330 | 2.709 / 2.723 | 3.274 / 3.005 | -0.825 / -0.859 | 72.2 / 71.1 | 0.0013 / 0.0018 | free-edit 0.41-0.46 |
| Rugg grille / sorted table | 3,747 / 1,757 | 2.798 / 2.629 | 3.176 / 2.912 | -0.429 / -0.622 | 5.7 / 13.9 | 0.0003 / 0.0893 | fitted table 0.122 |

No generator matches on all columns. The autocopist yields only 37% real Voynich word types by token,
2% qo-initial words against 15%, and h2 0.4 to 0.6 bits too high; it is this session's re-implementation
of the published algorithm with documented deviations, not Timm's reference program. Grilles fail Zipf
and hapax. The one table that reproduces the slot rigidity had its columns read off Voynichese, which shows
sufficiency only (S: v_a3).

### 4.7 Currier A and B (a6, v_a6)

| Statistic | A | B |
|---|---|---|
| Tokens ending -edy / containing ed | 0.20% / 0.29% | 17.34% / 20.84% |
| Containing cho / starting qo- / ending -ol | 16.1 / 10.0 / 14.5% | 2.7 / 17.7 / 7.1% |
| Glyph after ch: e / o | 24.5 / 46.1% | 60.1 / 10.1% |
| daiin per thousand tokens | 42.5 | 13.0 |

Unsupervised folio clustering recovers Currier's labels at 95.4 to 99.5% on 197 folios; a single -edy
threshold separates them at 99.5% leave-one-out, A a spike (112 of 114 folios below 2%), B a continuum
from 3 to 42%; the same in IT2a. The language is nearly a function of the scribe: H(language | hand) =
0.09 bits, 98.2% of lines predicted from hand alone, the only mixed cell being hand 3 in the stars section.
Vocabulary sharing A against B, size-matched, gives Jaccard 0.147 and top-100 overlap 0.95, against 0.207
and 1.00 for two halves of A, 0.172 and 0.91 for two English novels, 0.116 and 0.67 for Danish against
Norwegian. A word-final pattern moving from 0.2% to 17% has no parallel between books in one language but
does between languages (French against Italian, final -o 0.19% to 17.5%) (S: v_a6). Section-specific
vocabulary exists (mean chi-square per token 0.654 against 0.121 shuffled and 0.40 for Italian) and
persists within one scribe and one language, but the section words are members of the same sub-word
families, qokain, qol, qokeedy, okeol, rather than anything that looks like content vocabulary (S: v_a6).
Parisel's 2026 preprint reaches the same single-switch description independently (L).

## 5. Hypothesis status

**Excluded.** (1) Plaintext or monoalphabetic substitution of the eleven tested languages: h2 gap at
least 1.0 bit raw, at least 0.4 bit merged (S: a1, v_a1; L: Bennett 1976, Zandbergen, Lindemann & Bowern
2021). (2) Substitution plus vowel removal or conventional abbreviation (S: a1, a5; L). (3) Letter-level
transposition of a real plaintext, including grille rearrangement (S: v_a5; L). (4) Vigenere-type
polyalphabetics (L: Stolfi 2000, D'Imperio 1978). (5) Single-glyph nulls as the source of the redundancy
(S: a5). (6) Named decipherments: Cheshire 2019 (L: refuted by its reviewers), Hauer & Kondrak 2016 as a
decipherment (L: the authors' own caveat), Bax 2014, Gibbs 2017, Ardic, Gladyseva 2023, Schechter 2025 and
the LLM-assisted readings (L: no reproducible key, none survives blind application). (7) Modern forgery
(L: radiocarbon, ink, provenance).

**Disfavoured*.** An unenciphered exotic language (L: nearest h2 2.77; the slot grammar has no parallel).
Rugg's grille as the mechanism: Cardan grilles date from about 1550 against 1404-1438 vellum, the special
roles of f and p cannot arise from the table (L: Zandbergen 2021), and the session's grilles fail Zipf and
hapax (S: a4). Free-edit self-citation: it over-produces locality and vocabulary and under-produces
character redundancy, while the manuscript's sequential copying excess is only the size of Danish verse
(S: a4, v_a4). Dee and Kelly glossolalia (L: Daruka 2020; conflicts with the vellum date).

**Live.** (a) A verbose or slot-template cipher of short units, a nomenclator, or a constructed language
with meaning: compatible with 4.1, 4.4 and 4.7 and with a hand-executable 15th-century design that
reproduces several headline statistics (L: Greshko 2025, the Naibbe cipher; Bowern & Gaskell 2022), but it
must also meet the word-length constraint (verbose controls give 7.6 to 11.5 symbols; S: v_a1), the
near-zero token-to-token predictability (L: Rozanova & Temerev 2026, preprint) and the line-initial effect
(S: v_a2). (b) Slot-preserving copy-and-modify generation (L: Timm & Schinner 2020, 2023; Timm 2026):
compatible with everything measured, but the slot grammar is an input to that model, not a product
(S: a3), and no implementation has been run at manuscript length against page, section and scribe
structure (L: consensus of all three sweeps). (c) A real language under a non-word segmentation:
untested (S: v_a3).

## 6. What the physical evidence adds (L)

Radiocarbon 1404-1438 from four folios (Hodgins, University of Arizona, 2009). Iron-gall ink and period
pigments (McCrone 2009, Yale 2014). Five hands, three of them writing 188 of the 227 pages (Davis 2020),
and this session finds Currier language almost determined by hand (S: a6). The codex is misbound relative
to its quire marks. Month names in a Romance dialect and a German-hand marginal note on f116v put it in
German- and French/Occitan-speaking hands within decades. Multispectral images of ten folios, taken in 2014
and released in 2024, recovered an erased alphabet trial on f1r and Tepenecz's ex libris, not new
Voynichese. Consequence for the question: any meaningless-text account must be a 1420s production on fresh
calfskin by several collaborating scribes who kept one slot grammar and one A/B switch consistent across
200-plus pages, which is a cost that no statistic addresses; any cipher account must explain why the scribe
rather than the subject matter sets the "language". Ink layering, pigment order and quire order were not
examined here.

## 7. What would settle the rest

1. A pre-registered generator bake-off at manuscript length: self-citation, table-and-grille, Naibbe-
   enciphered Latin and human gibberish under one battery that includes the Montemurro-Zanette long-range
   keyword peak, topic by illustration by scribe co-clustering, page-adjacency similarity, A/B separability,
   the f and p rules and the token-predictability measure. Scripts a1 to a6 are a partial battery that runs
   on any candidate text in the TSV format.
2. Manuscript-length human gibberish written over weeks with illustrations and sections (L: the open test
   named by Gaskell & Bowern 2022).
3. Illustration-to-text mutual information with hand, quire and adjacency partialled out.
4. Re-tokenisation on certain spaces only, and the same statistics on a syllabic segmentation of Latin and
   Italian, to close the gap left in section 2.
5. For any claimed key: blind application by a third party to five A and five B folios with a
   shuffled-glyph control.

## 8. Checked, not checked, user must verify

**Checked.** Every headline number in a1 to a6 was reproduced by an independent re-implementation
(v_a1 to v_a6), including the Levenshtein code, the entropy formulas, estimator bias, corpus contents and
Gutenberg boilerplate. Robustness across ZL, RF1b, IT2a, GC2a and CD2a. Corrections applied: single-book
samples; Latin word entropy from prose not verse; a folded natural-language floor of 3.32; rigidity ratio
1.7 to 2.3; under-dispersion as a Currier-B property; the line-final effect as the m/g allograph; the A/B
rule at 99.5% leave-one-out. My own two baseline scripts agree with a1 and a2.

**Not checked.** Paywalled Cryptologia full texts (Rugg 2004, Schinner 2007, Timm & Schinner 2020 and
2023, Daruka 2020, Greshko 2025) were characterised from abstracts and secondary summaries. Timm's
reference generator was not run. Higher-order entropies, per-hand entropies, significance tests on A
against B, bootstrap intervals. No higher-level literature statistic (the Montemurro-Zanette peak, topic
models, adjacent-page similarity) was recomputed. Davis's hand assignments were taken as given from the
IVTFF headers. Physical evidence beyond radiocarbon, ink, hands and the 1639 letter.

**User must verify before quoting.** The corpus choices (single Gutenberg books; an OCR Italian corpus
with about 8% Latin; verse against prose Latin), the glyph merge lists, the design of the 24-symbol
verbose controls, the treatment of uncertain spaces as breaks, and the labels excluded, disfavoured and
live. All output is unvalidated until review.

## Files

`fetch_corpora.py` (downloads every comparison corpus and transliteration into git-ignored folders and
freezes the Italian sample; run it first), `parse_ivtff.py` (IVTFF to TSV; see the parse defect in section 0),
`data/ZL3b-n.words.tsv` (the parsed main transliteration), `baseline.py`, `baseline2.py`, `a1_charstats.py` to
`a6_structure.py`, `v_a1.py` to `v_a6.py`, `b1_segmentation.py` to `b4_robustness.py`, `v_b1.py` to `v_b4.py`,
`c1_comparators.py`, `c3_period.py` (data in `data/period/`, built by `data/period/_extract.py`),
`c2_charts.py` (writes the inline SVG charts into docs/voynich.html), `data/lb2021_wikipedia_h2.tsv`
(Lindemann & Bowern 2021 Appendix B), `results/` (JSON and Markdown per analysis and per verification, plus
generator samples), `NOTES_draft.md` (the synthesis agent's draft this file was edited from), `SOURCES.md`
(the five literature sweeps with strengths and sources). `d1_linebreak.py` (the #1520 line-break check) and
`contributor_jaeger_linebreak/` (Andreas Jäger's bridge files from #1520).

## Origin dossier (15 Dec 2026)

Where and when the book was made is a separate question from whether it has text. `ORIGIN_DOSSIER.md` collects
the published evidence and ten checks made on library scans (zodiac cycles scored twice, the castle
battlements, the Latin-letter notes, month names, dress, vessels, the Arizona radiocarbon report read in
full); working reports are in `origin/`. Reading: Alpine belt, about 1405 to 1440, weight somewhat on the
German-speaking side. Comparison composites that contain other libraries' images are kept out of the repository.

**Origin map (22 Dec 2026).** `docs/voynich-map/` is an interactive map of the later provenance work, linked from section 11
of the page. Its counts are larger and supersede the small samples above. Working area: the German-speaking lands, the
Alps and northern Italy, low confidence; no town, workshop or person identified; not peer reviewed. It shows small credited
details from other libraries. Daniel chose to publish all of them, including 12 whose reuse terms are restricted or
unconfirmed (Vatican Chig. F.VII.158 and Urb. lat. 1425; Morgan M.855; BNCF Pal. 586; SBB germ. fol. 1191; Graz Ms 286;
Augsburg II.1.2° 109; GNM Hs 18792; the St. Louis Hausbuch; ÖNB Cod. 1842 as shown in Ponzi's 2016 survey; the murals at
Marseiller and Abondance). To take one down, replace its file in `docs/voynich-map/img/`. The generator is kept outside the
repository.

**Origin map, second update (22 Dec 2026).** Added: Getty Ms. 26 (Milan, about 1400, notched battlements) and Vienna Cod. 3085
(crossbow archer, about 1469-75, Salzburg by its calendar only); a table of nine regions against five clues, in which no region
is shown to fit both the human archer and the notched castle; the Twins, Crab and Pisces checks (no clue passed); castle counts for
the Low Countries (0 of 10) and England (0 of 8); and the published quire figures of Busonero 2022.

**Origin map, third update (25 Dec 2026).** The tour now has 23 steps. Corrected: the archer's contrast with Italy (1 of 29) came
mostly from star treatises. Like for like, in eggyk's table, he is fully human in 27 of 38 German-side works and 1 of 77 French ones;
in seven newly found north Italian works outside star treatises he is human in 2, so Italy is undecided. The clothed Twins are in 7 of 49
German, 0 of 83 French, 0 of 20 Italian and 1 of 7 English works. The month-name writer's mark moved to Metz (French spellings of Picardy,
Hainaut and Metz). Added: Penn LJS 473 (probably Venice, 1464-65, archer on foot with an ordinary bow); the combined ranking, which is
not stable; the ink comparison (f. 17r line not separable from the main text's ink, f. 71r month name different, the rest undecided); and
the search for a second book in the script (433 books, 102,718 pages, none found by 25 Dec). Place still not established.

**Origin map, fourth update (30 Dec 2026).** New flow: the answer first ("Nobody knows yet"), a six-step tour, then the older steps
regrouped under six questions, each step with a one-line takeaway and its own link (`#castle-2`); cards step through the examples of
one kind and lead back to the tour. Corrected: the last-page writer moved from Swabia to Bavaria, Austria or the Nuremberg side (p- for
b- in *pox* and *palsen*, two words only); in the month names only April still looks German; parchment about 1405-1440 with today's curve, the
earliest the book can be; notched castles in northern Italy 3 of 9, strictly 1 of 7 (BnF Italien 81, Milan 1447, is square); the Innsbruck
castle list and the Ambras list of 1596 were read and name nothing that fits (Ambras cannot rule the book out); the second-book search
ended at 1,078 books, about 156,000 pages, nothing found. Added: the San Zeno wall calendar (Verona, about 1455 by its seller, archer on
foot; the abbey was German-run), Jakub Horcicky at Prague as first known owner, quires in the Veneto and Brescia (12 of 81 mainly eights),
north Italian skin evidence, and central Italy as hardly tested. Place still not established. From this version on, the page in
`docs/voynich-map/index.html` is the source: edit it directly, because the generator outside the repository was not updated.

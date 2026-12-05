# Robert Walpole (Paris) to Sir John Goodricke (Stockholm), 8 October 1769: numerical code with an interlinear English text

Status: in progress

Catalogue entry 1541; archive request ar-683. Shelfmark: Chicago History Museum Research Center, Small Manuscripts,
CHS MSS Alpha Walpole, Robert B0020C (Gunther Estate Purchase 1923.1000); Primo record alma991000655679709882.

## Source and access

- Scan from the CHM, received 4 Dec 2026 (`ref66888_ms.pdf`, 3 JPEG pages, 2106x3548, 4179x3555 and 4234x3554 px,
  produced by "BookChanger 4.6.3" on 3 Dec 2026; no text layer), extracted unchanged as `page_1.jpg`,
  `pages_2-3.jpg` and `pages_4-5.jpg`. Committed at the user's direction (public record, 4 Dec 2026).
- Page 1: the date "Paris. 8. Oct: 1769.", "Sir", and a clear paragraph (the correspondence was interrupted by a false
  newspaper report; Walpole has not left his post since Lord Harcourt went away), then the coded part begins.
  Addressee at the foot: "S.r J. Goodricke." A later docket at top left reads "America / Canada Papists / France &c."
- Pages 2-3 (two openings): coded lines continue, followed by the subscription and signature "Rob Walpole".

## What is on the page

- 45 lines of numerical code groups (1 to 4 digits, separated by full stops), usually 9 or 10 to a line, 419 groups
  as transcribed (416 without the three repeated catchwords). Measured: 419 tokens, 328 distinct
  (`python docs/_check_profile.py --measure targets/walpole1769/ciphertext.txt`).
- **A full English text is written above the code, line by line**, in a hand like the clear opening. So the
  catalogue's "Cypher for portion of letter", with no decipherment noted, is incomplete: the meaning of the coded
  part is on the leaf. `transcription.tsv` gives each English line with the groups under it.
- Catchwords at the page and column turns: "which" with 2972 (foot of p. 1), "at" squeezed in above 2849
  (p. 2 right column, last line), "refined" with 2030 (foot of p. 3 left).
- Markings by another pen: tick marks under some groups (1606, 2924, 3172, 2647, 750, 2384, and under 219 963 496),
  "(M)" under 1799, a bracket at 303, and a boxed cross at 3466 / 3527 (p. 2 left, lines 16-17). Their purpose is
  not known.
- Groups outside the range of the others (7 to 3581): 6280 and 4419 (line 1) and 5700 (line 2; the first figure might
  be a 3). Unexplained: misreadings, nulls or special signs.

Contents of the English: the "pacific disposition" of the French court towards England; the conversion of the
Canada paper settled; the Corsica affair blown over; French finances and the expense of Corsica; the Swedish
minister's report; no reform under the controller general; Choiseul might seek war to save himself (bankruptcy
"and its parallel of a war"); Walpole will watch those in power and report any change.

## The English does not fit the groups word for word

The English is the obvious crib, but every test so far fails to tie it to the groups (scripts in `tools/`).

1. **Line by line.** The same group stands under unrelated words: 3518 under business / papists / might / received
   (lines 12, 13, 15, 23), 1730 under towards / Court / be / reduction, 2633 under of / but / General. Readings
   checked on full-resolution crops. The ratio of English words to groups runs from 0.6 to 2.9 per line: lines
   40-45 carry two lines of English per line of code, and the last English line ("may be observed either in one
   or the other") has no code under it.
2. **One-part order.** Spearman correlation of group value against the alphabetical place of the word under it
   (lines 1-39): -0.06, inside the 95% band of shuffles (-0.10, +0.10). No sign of a one-part code (`onepart.py`).
3. **Repeated words.** Line pairs sharing a content word share a group in 8 of 57 cases, against 11% for random
   line pairs (no signal). A windowed version (`linktest.py`) scores below the shuffled median.
4. **Per-line additive.** Repeated within-line differences: 43 against a shuffled median of 39 (97.5%: 51).
   No sign of a code plus a per-line constant.
5. **Global alignment.** Laying the whole group stream along the whole English stream (about 1.1 words per group),
   repeated groups meet the same content word 12 times against a shuffled maximum of 9 at the 95th percentile
   (hints: 1146 near "war" twice, 34 near "Power" twice, 1854 "such", 706 "Expence"). Weak.
6. **EM alignment** (`em_align.py`): 17 consistent repeats against 2-11 in 12 shuffles, mostly function words.
7. **Span model** (`span_align.py`: monotone DP, each group 0-3 words, hard EM over a codebook): 16 consistent
   repeats with 0 on content words, against 0-16 (content 0-3) in 20 shuffles. No signal: the hints of step 5
   do not survive.

So either the English is not a group-for-group decipherment of these numbers (part of it may have been sent in clear,
or it is a free version), or the code has so many homophones that one letter cannot show the mapping.

## A clue that the English is a decipherment

"the English Proprietors of Canada papists have depending here" makes no sense; "Canada paper" does. Walpole to
Weymouth, 20 Sept 1769 (TNA SP 78/279/16, Discovery C7345427), "rejoices at the conclusion of the dispute about the
conversion of the Canada reconnaissances", the same business. "papists" looks like a misreading of a group by
whoever wrote the English, which points to a decipherment made with a key, errors included. The docket "Canada
Papists" copies the error.

## Remaining gaps

- The code itself: no key, and no tie between groups and the English could be shown from this letter alone - blocker: no-key-material
- Walpole's decoded cipher despatches to Weymouth, TNA SP 78/278/57 (8 Jun 1769, "Part decoded cipher") and SP 78/278/92 (16 Aug 1769), to test whether the same code was used and check groups such as 3518 and 1730 - blocker: needs-physical-access; SP 78 is not digitised, order copies from The National Archives
- Bodleian MS. Eng. hist. c. 62, letters to Goodricke "some in cypher with transliteration", possibly in this code - blocker: needs-physical-access
- The out-of-range groups 6280, 4419 and 5700 and the tick marks - blocker: no-key-material

## Escalation

- Siblings: Benjamin Langlois to Goodricke, Vienna, 15 Nov 1769 (catalogue 2111, Beinecke OSB MSS FILE 8640), "part in
  code", not seen. Walpole's 1770 cipher despatches in TNA SP 78/281 (63, 64, 81, 83, 84, 85), catalogued as decoded.
- Clear pages: the opening paragraph is clear but gives no crib beyond the English already on the leaf.
- Known keys: none in the repo for British diplomatic codes of 1769 (repo tree searched 4 Dec 2026).
- Print: Michael Roberts, *British diplomacy and Swedish politics, 1758-1773* (1980) uses the Goodricke papers; not
  read. The Camden volume on Goodricke not opened.
- Key rebuild from this letter: tried (steps 1-7 above), no signal.
- Not tried: a model with nulls (only ticked groups significant, or out-of-range groups as nulls), and a model in
  which only some English lines are coded.

## Files

- `page_1.jpg`, `pages_2-3.jpg`, `pages_4-5.jpg`: the CHM scan (page 1; the two openings).
- `transcription.tsv`: line, English above the code, groups (from the CHM scan, 4 Dec 2026).
- `ciphertext.txt`: the groups only, one code line per line.
- `tools/`: `onepart.py`, `linktest.py`, `anchors.py`, `em_align.py`, `span_align.py` (tests 2-7 above).

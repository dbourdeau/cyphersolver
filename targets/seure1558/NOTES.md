# Michel de Seure (Lisbon) to de Fresne and Henri II, December 1558 (BnF fr. 3151 nos. 39-41, 43-44): catalogue no. 10

Status: read. Key recovered and the five letters deciphered by Angus Robinson (GitHub AngusRobinson, PR #40,
16 Oct 2026), from cribs on an adjacent deciphered leaf plus simulated annealing and manual correction; checked
here 18 Oct 2026. Outcome method: key recovered based on adjacent plaintext (contributed).

His files, kept verbatim and not edited here: `SOLUTION.txt` (summary), `KEY.svg` (the sign shapes) and
`KEY_AND_DECRYPTION.txt` (the key and every transcribed position with its output, by manuscript row). His
walkthrough, with continuous French readings and English translations:
https://angusrobinson.github.io/historical-decipherment/seure

Split on 14 Oct 2026 from `../guiche1551/` under the one-key rule (George Lasry, 14 Oct 2026). Catalogue item 10
had grouped these letters with La Guiche's Rome letter of 1551 (`../guiche1551/`) and Noailles's Venice letter of
1558 (`../noailles1558/`), each a different cipher with its own page. Surveyed 21 Sept 2026 (Claude Opus 5) as
part of the joint entry.

## The letters

Michel de Seure, commandeur (Knight of Malta), was Henri II's ambassador in Portugal. Five of his letters in the
volume carry cipher (Gallica btv1b9059865k):

| No. | To | Views | Cipher sections | Positions | Key values / signifying |
|---|---|---|---|---|---|
| 39 | Florimond Robertet, sieur de Fresne | 72-73 | one passage, 20 rows | 405 | 365 / 366 |
| 40 | Henri II | 74-75 | opening, continuation, postscript | 1,474 | 1,380 / 1,385 |
| 41 | Henri II | 77-78 | main, continuation, postscript | 1,921 | 1,792 / 1,799 |
| 43 | Henri II | 81-83 | opening, long continuation, postscript | 3,622 | 3,440 / 3,464 |
| 44 | Henri II | 85-87 | A, B, C | 1,983 | 1,842 / 1,843 |

Measured here from the sign rows of `KEY_AND_DECRYPTION.txt` (scratch script, counts include nulls and
cancellations): 9,405 positions in 397 rows, as Robinson states. "Signifying" = positions less nulls and cancelled
signs.

Correction to the survey of 21 Sept: no. 42 is not Seure's. View 79 is headed "Lettre du Mareschal de Brissac au
Roy Henry second", so the Seure letters are nos. 39-41 and 43-44; view 88 begins a letter of the duc de Guise. The duplicate
pairs were also misstated: measured on the decipherment, no. 41's three passages are the same text as no. 44's
A, B and C (1,295, 449 and 427 letters in common), and no. 43's long continuation and postscript carry that text
again (1,341 letters shared with 44A, 404 with 44C). No. 40 is different. Dates from Robinson's readings (closing
lines; some dockets disagree): no. 39 12 Dec, no. 40 27 Dec, nos. 41, 43, 44 12 Dec 1558 (no. 44 docketed
"Dupplicata"), so 41, 43 and 44 are three copies of one letter. No. 39's address panel names the duc de Guise, its
heading de Fresne. Not re-checked here against the scans.

## The cipher (Robinson's key)

118 sign types: 55 letter signs, up to three homophones each (a = H#, o, ss; e = 3bar, ff, q ...), 18 syllable
signs for 16 values (au, ce, co, con/com, de, est, et x3, il, le, luy, moy, on, par/per, que, qui, si), 22 word signs (argent,
arme, castille, dict, dire, escuz, espaigne, faict, faire, la royne marye, l'empereur, mais, nauires, nous, perou,
portugal, pour, roy de portugal, roy d'espaigne, sire, vostre, vous), one unassigned word sign (N10_4), 21 nulls (among them the numerals 7, 12, 13,
14, 23, 30, 40 and 100 that looked like codes in the survey) and a cancellation sign (`tri`) that voids the sign
before it. No word division. Several signs are secretary-hand Roman or Greek letters.

## How it was recovered (from Robinson's walkthrough and SOLUTION.txt)

- A leaf inserted mid-sentence in the volume holds three short deciphered paragraphs labelled A, B, C, which
  overlap no. 44's cipher sections A-C. These were the cribs.
- Best-effort transcription, then simulated annealing (four parallel runs). Look-alike signs first taken as one
  were split by repeated comparison with the scans: about 230 proposed characters reduced to 118.
- No. 43's postscript repeats no. 44 C; no. 40's enciphered passages have surviving clear copies.
- A held-out section was deciphered with the final key. He estimates at least 18 scribal errors in 9,405
  positions (for example a "p" sign written for g, five times).
- He reports that his AI collaborator ("Sol"), asked to transcribe one section, back-filled signs from a parallel
  plaintext rather than reading the scan (68 of 360 signs wrong, about 19%), and that this was corrected.

## Checks here (18 Oct 2026)

- Language: `lm.best_language` on each letter's decipherment puts fr-1600-letters first (-1.99 to -2.13 per
  letter, fr-modern next at -2.36 to -2.65).
- Statistical validation (`docs/_validate.py`, fr-1530-despatches, `validation.tsv` built from his rows): 9,367
  read tokens, 121 types; reading -2.269 per letter, random keys -5.406 (z 13.0), key annealed onto shuffled text
  best -3.653 (z 56.0); verdict pass.
- Images: rows 1-9 of no. 39 compared with Gallica view 72 (main checkout `research/gallica_sweep/hi/k72full.jpg`):
  the numerals 14, 13, 30, 12, 100 and the 55 sign fall where his rows put them; the clear text before the cipher
  ends "a estimer selon la facon".
- Content: Spanish treasure from Peru and the Indies fleet, the money held at the Medina fairs ("huict cens mille
  escuz"), Queen Mary's death and Philip II, the Portuguese court, and Seure's own debts and pleas for funds.

## Verification 3, 23 Oct 2026

The v3 sweep flagged nos. 40, 41, 43 and 44 (0.0 to 0.125 on the explicit-hole measure; no. 39 unscored): their
`decryption` files are Robinson's letter-level rows, unspaced, so no sentence can be scored. His word-divided edition
(<https://angusrobinson.github.io/historical-decipherment/seure/readings.html>) was fetched, parsed
(`research/reading_audit/v3b_seure_extract.py`) and saved as `texts/noNN_reading.md` (French, cipher passages quoted
with `>`) and `texts/noNN_en.md` (his English) for all five letters. Scores, whole letter / cipher passages alone,
explicit holes (plain): no. 39 0.776 (0.633) / 1.0 (0.778); no. 40 1.0 (0.733) / 1.0 (0.743); no. 41 0.979 (0.701) /
0.979 (0.574); no. 43 0.97 (0.576) / 0.955 (0.5); no. 44 1.0 (0.773) / 1.0 (0.783). All stay read. His edition supplies
the word spaces and the doubled letters the cipher does not write, and writes consonantal u as v; this is recorded in
each file's header.

## Remaining gaps
- N10_4, one occurrence in no. 39 row 10 - blocker: no-key-material; unassigned word sign, contributor proposes vostre from context
- 27 damaged or unidentified signs, mostly no. 43 views 82-83 - blocker: illegible; left [...] by the contributor, 10 more read only from context

## Escalation
- [x] siblings: the five Seure letters found in fr. 3151 (no. 42 is Brissac's); 41, 43 and 44 share one text
- [x] clear-pages: the deciphered A/B/C leaf supplied the cribs; no. 40's clear copies reported by the contributor
- [n/a] known-keys: the key was recovered in full by the contributor; no other Seure key is known
- [n/a] print: not needed for the reading; printed sources for Seure's embassy not searched
- [x] key-rebuild: done by the contributor (annealing from cribs, manual correction)
- [n/a] retry: the contributor's held-out section and the three witnesses of one text already cross-check the key; the remaining unread signs are damaged

## Collation of clipped rows, 12 December 2026

Run `python collate.py` in this directory (Python 3.10+). The script checks 397 rows
against Robinson's transcription, key and published output choices, regenerates
[parallel.tsv](parallel.tsv) and tests the comparison on known positions.
The table gives the row and one-based sign index of each gap and where the matching
text starts in both other copies. These are proposed **textual supplements**.
All 27 damaged positions remain open at the symbol level.

| View and row | Local reading with proposed supplement | Minimum emitting signs for supplement |
|---|---|---|
| 78L 4 | ius[?ques] a Seuille | 2 |
| 78L 5 | du ro[?y] Philipe | 1 |
| 78L 15 | ne uou[?la]nt poinct | 2 |
| 78L 24 | puis[?que ce] nest pas | 2 |
| 82L 25 | aporte [?a] Seuille | 1 |
| 82L 38 | les ans pase[?z] mais | 1 |
| 83L 17 | deux m[?es]chans nauires | 2 |
| 83L 23 | de grande ualle[?u]r | 1 |

The clearest warning about counting gaps is no. 41 row 24. In no. 43 view
82R row 18 positions 17–18 and no. 44 A row 40 positions 8–9 the sequence is
`P|s`, giving `que|ce`. No single known sign gives `quece`. The clear copy
on [86R](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f086.jpg)
also has *puisque ce* near the foot of the first paragraph. A single placeholder in
no. 41 could cover multiple signs or a different spelling. The table's minimum
assumes the exact supplied letters and only known key values.

Conversely, the only assigned sign for *z* is `n`. Both parallel rows have it
after *pase*, and the clear copy on 86R has *passez*. At the end of 82L row 38
there is a short stroke beyond `q`, insufficient to identify `n`. The next row
begins `P|tri` (cancelled), followed by `ff_curl` (*mais*). On
[87L](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f087.jpg)
the opening lines support *meschans* and *valleur*. These checks use the clear
copy of the same letter and do not constitute independent testimony to events.

### Method and controls

I inspected the gutter of [78L](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f078.jpg),
[82L](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f082.jpg)
and [83L](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f083.jpg)
(BnF fr. 3151, Gallica btv1b9059865k). Mirroring and enhancing show-through
on the reverse views 77R, 81R and 82R reproduced nearby strokes but did not
recover whole missing shapes. The paired text can still constrain the readings.

Compare exact deciphered letters across rows. Ignore nulls and cancellations,
block matches through bracketed outputs and require a unique span of 1–6 letters
in each other copy with identical text between matching flanks. Try 10 down to
7 letters per side. Six admitted a misleading parallel for 82L 6 (*ilz pensoient*
in the Oran passage instead of the earlier naval report), so the cutoff is exploratory.
For each known emitting position, hide its entire output and apply the same test.

| Copy | Exact | Different | No proposal |
|---|---:|---:|---:|
| 41 | 748 | 38 | 1,006 |
| 43 | 753 | 36 | 2,651 |
| 44 | 750 | 3 | 1,089 |

Variants and omissions remain possible. These counts describe overlapping passages
and cannot estimate the probability that a clipped row has a particular spelling.
The input has 9,405 positions, 8,857 signifying, 8,819 assigned without brackets
(99.57% before and after), 28 unread including N10_4 and ten contextual.
The replay retains Robinson's zero output for `P` at 39 row 4 position 19.
The sign is visible in view 72 and there is no following `tri`. The printed key
would give *que* there. I left this editorial exception and all source files intact.

## Six labels supplied by Robinson's online edition, 12 December 2026

[Robinson's annotated rows](https://angusrobinson.github.io/historical-decipherment/seure/decryption.html#43mid)
identify six positions left as question-mark IDs in the deposited transcription.
These are Robinson's identifications. The web edition and deposit are two versions
of the same work. [edition_labels.tsv](edition_labels.tsv) preserves both readings
without replacing the original files. To reproduce from the target directory run

```sh
curl -fLsS https://angusrobinson.github.io/historical-decipherment/seure/decryption.html -o /tmp/seure-decryption.html
python compare_edition.py /tmp/seure-decryption.html
```

The HTML used here had SHA-256 `a811d432f43104d51ba75c151d0b6af5f04af2b4689765e8b8efaaff448de5dd`.
The script checks the 397 row names, all 9,405 positions and the occurrence IDs of
the placeholders. It ignores labels still written as `?` or `UNK_...`.

- [83L row 29](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-29.jpg).
  The four indexed positions read `R | tri | 14 | 7`. Compare the loop and foot of
  `R` with [row 28](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-28.jpg)
  sign 3. The triangle cancels *de*, and 14 and 7 are nulls. The output remains
  `∅ | ⌫ | ∅ | ∅`. The last ID ends in .5 although this is slot 4. Neither
  version indexes the intervening 2-shaped mark. Its status is open.
- [82L row 13](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-82L-13.jpg)
  sign 20 has a visible cluster of short strokes with a central loop. The online
  label is `mon`, proposed value *[?France]* in *tout emene en ...*. It occurs
  once and has no independent key confirmation. Keep the bracketed reading.
- [83L row 5](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-5.jpg)
  sign 20 preserves a tall curved stroke compatible with `brace` (*[?par]*,
  compare row 9 signs 3 and 7). [Row 6](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-6.jpg)
  sign 20 shows the left part of a low horizontal mark compatible with `eq`
  (*[?n]*, compare row 21 signs 10 and 13). The fold prevents full comparison.
  These three contextual readings and three non-emitting positions change
  neither the 27 unread damaged positions nor the assigned count.

For the exceptional [39 row 4](https://angusrobinson.github.io/historical-decipherment/seure/rows/39--4.jpg)
the online title explicitly gives `N4.19 · P = null`. Of 140 occurrences of `P`,
132 emit *que*, seven precede `tri` and only this one is silent without `tri`.
That resolves whether the omission occurs in both editions. Its reason remains
unknown. In [39 row 10](https://angusrobinson.github.io/historical-decipherment/seure/rows/39--10.jpg)
the fourth sign has a curved upper stroke and a lower hook. It differs from the
D-shaped *vostre* at 41.77R.1.13, 41.77R.5.10, 43open.16.3, 43mid.82L.15.22,
43mid.82L.19.15, 44A.1.8 and 44A.5.2. A second homophone is possible.

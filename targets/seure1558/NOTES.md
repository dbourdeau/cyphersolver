# Michel de Seure (Lisbon) to de Fresne and Henri II, December 1558 (BnF fr. 3151 nos. 39-41, 43-44): catalogue no. 10

Status: read. Key recovered and the five letters deciphered by Angus Robinson (GitHub AngusRobinson, PR #40,
16 Oct 2026), from cribs on an adjacent deciphered leaf plus simulated annealing and manual correction; checked
here 18 Oct 2026. Outcome method: key recovered based on adjacent plaintext (contributed).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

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
D-shaped *vostre* at 41.77R.1.12, 41.77R.5.10, 43open.16.3, 43mid.82L.15.22,
43mid.82L.19.15, 44A.1.8 and 44A.5.2. A second homophone is possible.

## Comparing plain and cipher passages, 12 December 2026

The strongest new identification is **[?N] giving [?qui]** at
[82L row 12, sign 22](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-82L-12.jpg).
Read across the line break as *mesmes qui y estoient [?qui]lz eusent*.
The first *qui* is the clear N at slot 14. At the right edge, after
`2stem`, a much narrower pair of strokes with a diagonal survives.
Compare x=2198–2217, y=816–859 on [the full view](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f082.jpg).
Both [77R](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f077.jpg)
and [85R](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f085.jpg)
have *qu'ilz* in ordinary writing just above the cipher, after the account
of Dieppe and La Rochelle. This also distinguishes row 6 *pe[?n]soient*
from the similar phrase in the later Oran passage.

[N review](n_review.tsv) gives each occurrence in its row. All 74
uncancelled N signs emit *qui*, and six others precede a cancellation.
The proposed occurrence is followed by `c_h | n` (*lz*). No other single
entry gives *qui*. A sequence of separate letters is possible. The two
plain copies establish the wording much more securely than the shape.

### Image check

Compare all 849 edition boxes on 82L. The uncorrected nearest boxes
are other row ends affected by the fold. To suppress this band, subtract
each column's 80th percentile and add 200, clipping to 0–255. Scale
each box from its 85th percentile (background) to its second (ink).
Trim to pixels at or above the stated fraction of this contrast, resize
to 24 × 32, then correlate the grey values. At .50 the nearest signs
are 8.5, 21.8, 12.14 and 28.11, all N (.804, .780, .744 and .717).
21.8 is cancelled but supplies a shape. At .65 and .80 an N still
ranks first. With no trim or .35 the nearest box is unresolved 9.23.

Among the 842 edition boxes with labels, using each as a query against
the others at .50 retrieves N for five of eight known N signs and for
three other signs. At .65 and .80 the counts are five and one. These
settings were explored after seeing the expected word. The method also
stretches narrow remnants. Keep the proposed identification provisional.

### Seventeen further comparisons

[mixed_rows.tsv](mixed_rows.tsv) records the hand-selected contexts,
the key's minimum sign counts and the two corresponding readings.
Nine use ordinary writing in nos. 41 and 44. Eight use sign positions
in the parallel ciphers. The vertical bar before the gap at 83L row 5
stands for the already bracketed *par*. The script verifies each
context in the edition. This is a collation, with no claim of a blind
prediction. The earlier masking results apply only to parallel.tsv.

| View | Row ends and suggested text |
|---|---|
| 78L | 2 *uiro[?y]*, 3 *[?is]les*, 22 *neu[?st] iamais* |
| 82L | 6 *pe[?n]soient*, 7 *sub[?i]ectz*, 8 *Ro[?c]helle*, 9 *troy[?s]*, 12 *[?qui]lz* |
| 83L | 3 *entendeme[?n]t*, 4 *dura[?n]t*, 5 *[?l]a princese*, 7 *bie[?n] entendu*, 10 *[?ce]la*, 20 *e[?n] Galice*, 24 *a[?ssi]ege*, 25 *[?au]oient*, 26 *ho[?m]es* |

* At 78L 3 both parallels have `cc | vb` after *esdictes*. No. 43
  then has *s* where the others have *les*. The exact fit is with 44.
* The ordinary copies give *subiectz*. No. 43 itself has *subgectz*
  at 81R 19, making **g** a real alternative at 82L 7.
* Compare the appointment passage at the foot of [78L and top of 78R](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f078.jpg)
  with the first four lines of [87R](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f087.jpg).
  Both add *bon* before *entendement*. The month determiner differs.
  At 83L 10 both cipher copies use `s` for *ce*, followed by *la*
  in 41 and *le* in 44. At row 20 the locations read *palice* and *galice*.
* In the Oran passage both parallels use `hash_s | beta` for *ssi*.
  A single `beta` would allow *asiege*. At row 25 both split *au*
  into two signs although `mw` could do it alone. At row 26 both
  write *homes* with one m.

Together the tables propose text at 25 of 27 damaged positions.
At [83L](https://angusrobinson.github.io/historical-decipherment/seure/scans/fr3151-f083.jpg)
12 the parallels give *despiceries* against *desg[…]ceryes*. At
13 they give *uauldroit* and *uauldroient* against *uauldro[…]ct*.
Neither site can be restored exactly by insertion alone. The two
tables preserve all readings as proposals. The verified count remains
8,819/8,857, including no new unbracketed assignments. N10_4 in 39
is a different sign and remains open.

### Reproduction

Run from this directory. The first command also runs collate.py.
The image test uses OpenCV and NumPy with Robinson's public edition.

~~~sh
python mixed_rows.py
base=https://angusrobinson.github.io/historical-decipherment/seure
work=$(mktemp -d)
curl -fsSL "$base/decryption.html" -o "$work/decryption.html"
for i in $(seq 1 38)
do
    name=43mid-43mid-82L-$i.jpg
    curl -fsSL "$base/rows/$name" -o "$work/$name"
done
python gutter_n.py "$work"
~~~

## Two remaining row ends on 83L, 12 December 2026

The comparison above failed to insert either parallel spelling exactly.
Two period spellings give a more useful test. [The four aligned passages](spices.tsv)
show each emitting sign with its deposited output. Brackets in the
passage column mark the two new proposals.

### 83L 13.22 · uauldro[?i]ct bien

At the end of [row 13](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-13.jpg)
the last identified sign is `ne` for o. A narrow stroke remains near
the fold. [Row 14](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-14.jpg)
begins with the looped `p` and `inf3`, giving **ct**. All 82 occurrences
of the sign labeled `p` give c. Copy 41 gives *uauldroit bien* and 44
gives *uauldroient bien*. Both put i immediately after o.

**Vauldroict** is attested in a different text. See Laure Le Moal's
transcription of the Breton chancery remission for Jehan Cheval,
[Loire-Atlantique B 29, no. 56, PDF p. 103](https://criminocorpus.org/media/filer_public/b3/7b/b37b9eac-5052-4718-8ead-a4567677d21a/b_28-29_1523_lm.pdf#page=103),
*il te vauldroict myeulx*. Thus one i gives a documented singular form
without suppressing the initial c of row 14. This spelling is unusual
in this material. There is no other uninterrupted *oict* in the
unbracketed cipher streams. The example supports the spelling only.

### 83L 12.21 · desg[?i]ceryes

Copies 41 and 44 both give *despiceries*. The visible y in 43 is
consistent with *espiceryes* in the [1526 shipping agreement for the
Verrazzano voyage, Moreau 770, ff. 60–62, excerpt p. 15](https://www.duboysfresney.fr/downloaddocu/docu4034.pdf#page=15)
and [another edition of that agreement](https://www.gutenberg.org/cache/epub/5252/pg5252.html#id00270).
Supplying i places it between the disputed g and `s` giving ce.
The likely sense is *d'espiceryes*. This requires a local g/p
discrepancy in addition to the missing letter.

There are two other g/p disagreements in the same report. At the
escort passage, 41 has *nauires de guere* while 43 and 44 give *de
puere* with different p signs. For the location, 41 has *palice*
against *galice* in 43 and 44. These are differences between copies,
not proof that a single cipher sign can take either value.

On [row 12](https://angusrobinson.github.io/historical-decipherment/seure/rows/43mid-43mid-83L-12.jpg)
the deposit has `x_r` at 20. The small mark to its right might be
part of a doubled `x2`. Compare 12.15, 18.20 and 23.12 for `x_r`
with 8.17, 18.8 and 22.4 for `x2`. Those are all the other examples
on 83L. The five letters give 48 g outputs for `x_r` and 71 p outputs
for `x2`. Preserve the original label.

For a sensitivity check crop x=1324 to 1336, 1340, 1344 or 1346,
y=45 to 70 in Robinson's row JPEG, upper endpoints excluded. The
edition box ends at 1340. Stretch each crop's grey range to 0–255
ink intensity. Trim to the bounding rectangle at each cutoff,
resize to 32 × 24 and compare by Pearson correlation. The controls
are manually cropped. Each is also tested against the other five.

| Cutoff | Correct controls | Nearest class for increasing right edge |
|---|---|---|
| 64 | 5/6 | x_r, x_r, x_r, x2 |
| 96 | 4/6 | x_r throughout |
| 128 | 5/6 | x_r throughout |
| 160 | 5/6 | x_r throughout |

The one reversal includes the faint mark next to the gutter. These
are repeated measurements of the same image, with imperfect controls.
Neither row end identifies a particular i sign. The key permits
`cc`, `hash_i` and `longs`. All 27 damaged positions now have at least a
contextual proposal across the three tables. All remain open for
confirmation. The replay still gives 8,819/8,857, with N10_4 separate.

Run `python spices.py` to check the passages and regenerate spices.tsv.
For the optional image check use Python 3.10+ and Pillow with the
following rows from [Robinson's edition](https://angusrobinson.github.io/historical-decipherment/seure/decryption.html#43mid).

~~~sh
base=https://angusrobinson.github.io/historical-decipherment/seure/rows
work=$(mktemp -d)
for i in 8 12 18 22 23
do
    name=43mid-43mid-83L-$i.jpg
    curl -fsSL "$base/$name" -o "$work/$name"
done
python spices.py "$work"
~~~

## Testing the possessive in no. 39, 12 December 2026

Run `python contexts.py` to print the one-based sign positions and surrounding
letters in the five replayed streams. The first D on 77R is sign 12 in the
deposited transcription. Sign 13 is a silent bow.

Four D tokens precede forms of *majesté* and three precede *enemy*. The
second group rules out restricting D to the royal title. All three repeat
one passage. None supplies *vostre amy*. The other three apparent matches
for *amy* split across *à la my [oc]tobre* in 41 and *à la my octobre* in
43 and 44. Only 39.10.5 actually gives the noun.

The same letter pairs *acheué ses deux ans* (39.10–11) with *acheuer mes
deux ans* (39.17–18) and closes in clear with *certain amy*. Seure himself
is a plausible referent. In a later letter dated 12 February 1559 he asks
for recall, a successor and payment to settle debts. See Falgairolle,
[letter IV, printed p. 82](https://communication.academiedenimes.org/wp-content/uploads/2016/11/M%C3%A9moires-1895-web.pdf#page=125).
That supports the personal circumstances only. Keep N10_4 unassigned and
*[vostre]* conjectural. The Paris copies of other correspondence are
already under study in [#1656, B2](https://github.com/dbourdeau/cyphersolver/issues/1656).

A control for repeated reports is the Azores sum. The exact string
`huictouneufcensmilleescuz` starts at 41.77R.14.11, 43mid.82L.29.22 and
44A.14.14. These parallel passages give one estimate of 800,000–900,000
écus. Keep it separate from the description in no. 40, where the estimate
of nearly a million in gold is in clear and *tercera* (40O.7.6) occurs in
cipher in the discussion of recovery.

### 13 December 2026 — Cross-letter check on N10_4

Run `uv run --no-project --with opencv-python-headless python amy.py /tmp/seu`
after saving the edition's [decryption.html](https://angusrobinson.github.io/historical-decipherment/seure/decryption.html)
in that directory. The script fetches missing JPEGs for all 20 rows of 39
and the seven other rows containing D. It scales each image to the displayed
SVG dimensions and subtracts its own vertical offset before cropping.
For instance 43open row 16 displays a 1416 × 126 image at 2520 × 223.

There are 576 labelled crops and the unknown. Across the ten settings of
`gutter_n.vector`, the nearest D to the unknown ranks 33–121 among all
labelled crops and 10–34 when excluding letter 39. The crucial control is
to ask the same question of known D signs. Excluding only the query crop
recovers 2/7 by nearest neighbour at each setting. Excluding the whole
query letter recovers 0/7, with 6–21 false D calls per setting. The test
cannot reliably recognize D across letters. Its failure at N10_4 carries
little weight either way. Keep *[vostre]* as a contextual suggestion.

For the Azores parallel above, distinguish the separate unregistered sum
hidden amongst sugar and other goods in [40, clear opening](https://angusrobinson.github.io/historical-decipherment/seure/readings.html#text-40.open).
The encrypted continuation reports a confiscation of 200,000 écus from
a churchman before turning to Terceira. [44](https://angusrobinson.github.io/historical-decipherment/seure/readings.html#letter-44)
gives the reason for unloading the larger sum in the islands, fear of
seizure at Seville. The sugar passage supplies no hiding place for that sum.

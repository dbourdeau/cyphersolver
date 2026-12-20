# A second cipher in Francia 32 · catalogue 881

Status: attempted, open (key partial, ciphertext-only; both excerpts decoded, not read).

**17 December 2026 · Key recovered from ciphertext only, partial key.
Both excerpts are decoded, not read.** The July figures differ from the
Meister 65 material in [sega1590](../sega1590/NOTES.md). The strongest finding is a series
of two-digit homophones shared by the two pages. For instance, 14, 62 and
73 all give *i*. The word groups 06 *che*, 08 *non* and 09 *et* explain
several breaks in the automatic output.

| Source | Supplied extent | Sure words / positions | Groups in sure words / counted groups |
| --- | --- | ---: | ---: |
| [R5618](https://de-crypt.org/decrypt-web/RecordsView/5618) · 184v | C01–02, 143 digits | 4/11 (36.4%) | 13/73 (17.8%) |
| [R5620](https://de-crypt.org/decrypt-web/RecordsView/5620) · 190r | C01–29, 2,101 digits and 73 q signs, plus two spans of unknown length | 116/241 (48.1%) | 326/1,148 (28.4%) |

These figures measure editorial positions in [words.tsv](words.tsv). They
cannot establish the extent of either whole document. In particular, an
undivided gap gets a minimum of one word, even if it could hide several.
Treat the word percentages as upper bounds for this division. Of the
groups, 3 and 18 respectively are stand-alone possible nulls excluded
from both counts. Including those as unresolved gives 13/76 and 326/1,166.
Each unknown span is represented once. The denominator includes all the
figures in doubtful words, even when some of their letters are secure.

## Check a passage

Compare [transcription.txt](transcription.txt) and [decryption.txt](decryption.txt)
at 190r C05. The sequence `08 44 54 52 43 72 84 42 38 87` gives
`non h a u n s o l d o`. Independently of word division, 08 also precedes
44 84 and 44 31 in C15 and C18, both giving *non ho*. C11 gives another
test of the letter values. The string `94 36 27 14 52 58 16 24 55 43 57 06 73 87`
reads *scriue Umena che io*. In 184v C02, skipping the doubtful separator,
`28 37 92 [9|8?] 14 36 31 42 87 94 37` gives *pericolose* using the
same letter pairs. The word remains doubtful because of the separator.

Read [the fragments and English translation](reading.md) alongside the
[ledger](words.tsv) for gaps and proposed repairs. The two line files share
row labels and word boundaries (`|` outside brackets). A group in square
brackets in the decryption has no assigned value. The literal pass uses
the left alternative of each doubtful sign, retains unknowns and renders
a proposed q null as a dash. A bracketed digit in the original remains
visible in the transcription. The source text has precedence over every
interpretation here.

[Key table](key.tsv) gives evidence by row. I means inferred consistently
in context. M marks a tentative value or null. A doubtful sign, an M value,
a correction or an uninterpreted stretch makes the whole word a hole.
The two possible 8/9 readings on 184v stay unresolved wherever they occur.
There is no established nomenclator of names here. The candidate names
are spelt out. The table records proposed values even where they fail,
e.g. 40 gives *l* in the candidate *Orleans* but *titubalti* at the end of
190r. Do not use the conjecture *titubanti* to silently turn 40 into *n*.

## Reproduction

Run in this directory with Python 3, NumPy and g++ with C++17 support.
The first command uses the published rows and this table offline.
The other two use the project's shared Italian models and can fetch their
registered corpora at first use.

```sh
python3 replay.py
python3 solve.py
python3 compare.py
```

1. [replay.py](replay.py) checks every sign of Gupta’s [source rows](../sega1590/francia32/transcription/)
   against [divisions.txt](divisions.txt), then writes the two line files
   and the ledger. A space divides words, a dot restarts pairing, a plus
   carries the preceding word across a line, and a minus isolates a
   suspected null. A label before an equals sign marks a doubtful word
   (`?` for no proposed reading). No label requests literal reading
   throughout. The script rejects an unmarked doubtful group.
2. [solve.py](solve.py) starts from 190r alone. It counts overlapping pairs,
   gives q its own starting weight and fits a path through singles and
   pairs eight times by dynamic programming. This first pass joins the
   lines, encoding each unresolved span as a single placeholder. Its
   local results at those joins are unreliable. The final divisions retain
   both gaps. The [annealer](search.cpp) uses anonymous group indices,
   scoring runs with order-four unspaced `it-cinquecento` plus a reward
   for letter diversity. Moves swap values or assign one letter, allowing
   homophones. Rare groups break context. Ten starts per setting, 22,000
   proposals per start. Five settings agree on much of the opening, seed 1
   fails. [Search output](search.txt) gives the seed 5 proposal in full.
   Contextual repairs include 33 = a for *la* and *asai*, 44 = h for *ha*
   and *ho*, and multi-letter groups beyond the search alphabet. The
   editorial divisions and these changes are separate from the search.
3. The control uses the beginning of [Morosini R18](../morosini1588/texts/R18_reading.md)
   stripped of bracketed text. It uses the candidate table for encipherment
   only, drawing homophones with seed 881. The long sample has 1,050 groups
   plus 74 nulls to match 2,174 visible signs. The automatic seed 5 run
   recovered 996/1,050 at the correct offsets. The next 67 groups plus
   nine marked separators give 143 signs. Transferring the automatically
   recovered table across the known separator positions recovered 64/67.
   This tests a proposed system under clean conditions. There is no
   synthetic handwriting damage, and the short test assumes the separators.
   The controls were designed after discovery. Neither manuscript is a
   held-out test. Values suggested by 184v, especially 45 and 48, are M.
4. [compare.py](compare.py) uses the repository’s [Morosini decoder](../morosini1588/decrypt.py)
   and its order-five Italian model. See [results](comparison.txt) for
   Meister 40 and Lasry’s F22b reconstruction. Clean same-length controls
   built from R18 give 0.962–0.992 character sequence similarity
   (Python SequenceMatcher, autojunk off). Unsupported characters and those
   that do not fit at the end are skipped and counted. No comparable
   Italian emerged on the July material, either treating q as 9 or skipping
   it. This tests two specific tables, not the entire papal key collection.
   The earlier [Meister 65 test](../sega1590/francia32/check.md) is Gupta’s.

The shared language model built here used 13,824,688 normalized characters
from the registered Renaissance and nunciature sources. Corpus availability
can change the optimization. The literal pass has no model dependency.

## Sources and credit

Archivio Apostolico Vaticano, Segreteria di Stato, Francia 32.
DECODE database of the DECRYPT project, Héder and Megyesi (2022),
[database description](https://doi.org/10.3384/ecp188397). Prabal Gupta
[contributed the image transcriptions](https://github.com/dbourdeau/cyphersolver/pull/823).
Only the published rows were available for this work. They select runs
of at least ten digits. The signed-in viewer showed thumbnails but denied both full scans. No images are reproduced. See the [DECODE terms](https://de-crypt.org/termsofuse.php).
Dates follow Gupta, including the doubtful day and year of 190r. The
findings here do not confirm attribution to Filippo Sega. New work by
[BenHammersley](https://github.com/BenHammersley) with Codex (GPT-6).

## Scope and prior art

The [catalogue brief](https://cyphersolver.com/solve/881.html) predates some
of the evidence. Checked R5612–R5621 record descriptions, the signed-in
listings, the repository and contributions, [Cryptiana](https://cryptiana.web.fc2.com/code/crypto.htm),
the [papal cipher study](https://doi.org/10.1080/01611194.2020.1755915)
through search results, and searches for Francia 32, Filippo Sega, Caetani,
Paris, 2 July 1591 and editions of the nunciature correspondence. No prior
July decipherment was located. The full papal article remains an open check.
The [1593 study](https://doi.org/10.1080/01611194.2018.1503207) concerns
later documents.

The maintainer review of 18 December 2026 confirmed that DECODE lists both
R5618 and R5620 as status **N/A**, not public, created in 2023, with no
decipherment attached.

- R5613 has an existing decipherment on 46r and a Paris witness already
  treated in [sega1591](../sega1591/NOTES.md). R5621 has one on 230r.
  [The two clerk texts](../sega1590/francia32/decifrato/) settle those
  passages for this search. No new solution is claimed for them. Check the
  discrepant references to 228v and 229v against the volume before changing
  either.
- [R5614](../sega1590/francia32/r5614.md) and
  [R5617](../sega1590/francia32/r5617.md) already have fragmentary key-65
  output. The rough figures need comparison with the images and the clear
  passages. No July values were imported there.
- [R5619](https://de-crypt.org/decrypt-web/RecordsView/5619) lists five
  pages but the signed-in record showed no thumbnails or attached text.
  R5612, R5615 and R5616 are outside this target.
- The reader showed previews for [R5618](https://de-crypt.org/decrypt-web/RecordsView/5618)
  and [R5620](https://de-crypt.org/decrypt-web/RecordsView/5620). Full
  images of R5618 P2 and R5620 were denied. The previews are approximately
  200 pixels wide. They cannot settle digits, marginalia or dates. No
  image is included. [DECODE conditions](https://de-crypt.org/termsofuse.php).

## Transcription doubts

Positions count source signs from 1 within each Gupta row, including q, with
one placeholder per unknown span. All doubts were checked against the literal
output. No full-size image or independent second transcription was available
to settle them. Each keeps its mark.

- 184v C01 positions 13, 34, 39, 62 and 71, C02 positions 9, 24, 59 and
  72. All alternate 9 and 8. Skipping them restores pair alignment, e.g.
  in *pericolose*, but their shapes and null function remain open.
- 190r C02–04, C06 and C08–14 position 1. Eleven doubtful 1s at the left
  edge. Several occur at broken words. No blanket deletion.
- C03 position 16 (4/1), C10 positions 26–28 (3/8, 3/8, 9/3). Broken
  passages around the proposed *disordini* and before *dupo*.
- C15 positions 9 (3/9), 12 (lost span), 15 (9/7), 48 (3/9). The last
  gives 31 = o inside *risponderli* on the first reading. Still doubtful.
- C21 positions 17 (3/8), 41 (1/9), 53 (3/9), 60 (8/7). The last two
  affect *progreso*. C23 position 28 (3/7) remains within a long gap.
- C25 position 68 is the other lost span. C29 positions 1 (1/q) and 26
  (8/1) affect the join from C28 and the proposed *stare*.
- All 73 q marks on 190r are retained. The null hypothesis works in
  *guarnigi–one* but leaves other passages broken. Alternative groupings
  in the search output have no independent confirmation.

## Remaining gaps

- R5618 and R5620, each hole in [words.tsv](words.tsv) — blocker:
  needs-physical-access or authorized full-resolution scans to check the
  transcription. The lengths of the C15 and C25 losses and of undivided
  runs marked [?] are unknown. No values inferred from a single name
  or damaged sum have been promoted.
- Rare pairs, possible nulls and unidentified groups — blocker: open-codes.
  A parallel witness or another July message would test them. The end of
  184v and omitted short or clear passages require a complete image review.
- R5614, R5617 and R5619 — the first two need clear context and sign
  checks, the third still lacks accessible source material here.

## Escalation

- [x] siblings: compared existing Francia 32 rows and the January witness.
- [ ] clear-pages: two clerk texts located, full July pages unavailable.
- [x] known-keys: reviewed and replayed Meister 65, tested Meister 40
  and Lasry F22b with controls.
- [ ] known-keys, full article: George Lasry, Beáta Megyesi and Nils Kopal,
  “Deciphering papal ciphers from the 16th to the 18th Century,”
  *Cryptologia* 45(6), 479–540 (2021; published online 2020),
  [DOI 10.1080/01611194.2020.1755915](https://doi.org/10.1080/01611194.2020.1755915).
  Only search results were checked; the full article and all its tables remain
  to be checked for a July reading or matching key.
- [ ] known-keys, remaining Meister tables: the other papal-cipher tables in
  Aloys Meister, *Die Geheimschrift im Dienste der Päpstlichen Kurie* (1906),
  remain to be transcribed and tested; only nos. 40 and 65 were checked here.
- [x] print: searches above, no July text identified; this does not close the
  full-article check above.
- [x] key-rebuild: two-digit homophones and function words proposed.
- [x] retry: tested q handling and frequency cutoffs, revised segmentation,
  checked the disputed groups, retained gaps and replayed the final files.

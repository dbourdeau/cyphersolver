# DJIM / Dshin · Berlin to Moscow, February and March 1921

**Status: read in part. Key recovered from ciphertext-only.** In no. 1314
the writer describes acting on Moscow’s instructions. The clearest
sequence, *нам делать все необходимое для* (“for us to do everything
necessary for”), comes just after the reference to horses. The Kopp
block without a serial number says work is held up and mentions a
bureau, a newspaper, Russia and a hospital.
In no. 91 Kopp mentions marks and the Berlin cash office. No. 74 gives
only a thin partial decode.

| Document | State | Columns × rows | Sure words | Holes |
|---|---|---:|---:|---:|
| [1314 · 6856](https://cyphersolver.com/solve/6856.html) | read in part | 21 × 19 | 21/58 | 37 |
| [Kopp block · part of 669](https://cyphersolver.com/solve/669.html) | read in part | 16 × 26 | 9/50 | 41 |
| [74 · 9126](https://cyphersolver.com/solve/9126.html) | decoded, not read | 26 × 25 | 6/89 | 83 |
| [91 · part of 669](https://cyphersolver.com/solve/669.html) | read in part | 17 × 25 + 5 pairs | 15/67 | 52 |

The three readings give **45/175** words (25.7%). Including no. 74 for
comparison gives 51/264. Word divisions are estimates. The possible
**first modern reading** claim covers only 1314 and the undated Kopp
block, subject to the [limits of the search](PRIOR_ART.md). Period
decrypts may survive.

## Documents and interpretation

**18 February, Dshin 1314.** [CAW-WBH I.301.8.663/2, pp. 12–13](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=12).
Toruń 1178, Berlin relay 250. The clear closing reads *Brodowski*.
The apparent denial of having raised sensitive questions, an explanation
of restrictions on courier baggage and the protection of property are
interpretations of damaged clauses. The name following the possible visa
reference is conjectural. The docket and the ending support the catalogue
attribution to Brodovsky. Encrypted names earn no credit.

[Figures](1314/cipher.txt) · [Pairs](1314/pairs.tsv) · [Literal](1314/literal.txt) · [Russian](1314/ru.txt) · [English](1314/en.txt)

**Sheet dated 22 March, DJIM.** [NARA RG 59, 861.00, M316-041-0544, digital copy RG 64](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0544.jpg).
The second block runs from *Tchicherine Moscou* through *Kopp*.
No separate date or serial survives on this block. Kopp is the
clear outer signature. The inner address to Tomsky and a trade-union
body, a possible closing by Grebelskaya and the references to Heckert
and *Der Kommunistische Gewerkschafter* are candidate interpretations.
The sense may be that a dispute over the bureau’s independence is holding
up work and the paper needs an editor. The health notice is also tentative.

[Figures](Kopp/cipher.txt) · [Pairs](Kopp/pairs.tsv) · [Literal](Kopp/literal.txt) · [Russian](Kopp/ru.txt) · [English](Kopp/en.txt)

**12 March, Dshin 74.** [CAW-WBH I.301.8.663/1, pp. 73–74](https://web.archive.org/web/20200703151708id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_1.pdf#page=73).
Received 17 March, Berlin relay 206. The whole interpretation is
tentative. A contrast between the Rhine occupation and wider moves in
the Ruhr might explain the references to cities and plans. Lapinsky as
sender, the French press, a change of government, America, Lloyd George
and Briand are conjectures. No signature survives. The possible
continuation notice gives no warrant for appending the next page.

[Figures](74/cipher.txt) · [Pairs](74/pairs.tsv) · [Literal](74/literal.txt) · [Russian proposals](74/ru.txt) · [English proposals](74/en.txt)

**15 March, Kopp no. 91.** The third block on the same NARA sheet
addresses Chicherin in Moscow. The address gives the number and date.
The indicator appears to read *DJIM23*. The clear signature is *KOPP*.
Catalogue 669 covers a larger file. Only these two blocks belong here.

**Candidate interpretation.** Kopp may be reporting a payment in marks.
The wording around *нынешнем … берлинской кассы … невозможно* suggests
that the Berlin cash office cannot extend credit in its present state.
A request to replenish it may follow. The sum, account and assignment
remain open. In a second appeal beginning *Умоляю вас* (“I implore you”),
he may ask that everyone leave for Berlin. Rostov-on-Don, Spielrein,
Karakhan and Hilger are proposed identifications only. A fragment after
the possible addressee could be part of an address. The destination
needs a supplied preposition, and the text does not establish who held
the visas. All connections beyond the strict words are conjectural.

[Figures](91/cipher.txt) · [Second transcription](91/second.txt) · [Pairs](91/pairs.tsv) · [Literal](91/literal.txt) · [Candidate Russian](91/ru.txt) · [Candidate English](91/en.txt)

## Correcting the typescript

The earlier transcription confused 3 and 5. The top of a 3 tends to
pinch inward on the left. A 5 has a straighter left edge. Its larger
lower opening begins higher on the page. Dated headings on
nearby frames provided examples. The [comparison](tests/digits.tsv)
locates disputed digits on the scan and records all 32 changes in 31
groups. Block 2 has 18 changed groups, including 36944 → 36144 and
77535 → 77333. No. 91 has 13, including both copies of 73928.

Gemini Carbon transcribed the sheet before comparison. Claude Opus 5.5
read individual figures in random order, without locations or surrounding
text, with 40 hidden repeats. All repeats agreed. Claude had worked on
the messages before. The initial rule took two votes among the earlier
transcription, Carbon and Claude, with low-confidence calls abstaining.
A separate check compared aligned shapes, using the dates to identify
the clusters and a classifier trained on agreed examples. The revised
edition takes Claude’s call when the shape check agrees and falls back
to the initial rule otherwise. That combination was chosen after
decoding. Both versions give the same strict words.

OpenAI Codex checked fresh shuffled crops before seeing the comparison.
All three readers agreed on 28 changed digits. On the other four,
Claude and Codex agreed against Carbon at 43615 and 39391 in block 2
and 03140 and 37718 in no. 91. Of those four, the last Codex call was tentative.
These are internal checks of one image. The [earlier second copy](91/second.txt)
also confused 3 and 5 and remains unchanged.

With the old table and column orders fixed, both messages improved
on the DVP III–V score (sum of log ratios of contextual to single-letter
probabilities, with up to three preceding letters and gaps scoring zero).
Arbitrary changes usually damage clear digits.
Restricting the comparison to prior disagreements and matching earlier
hints gave 5/80 and 196/2,475 arrangements at least as good as the
initial rule, respectively. A prior dispute means a difference on either
Carbon pass, its final call or the old second copy. Hints are the twelve
53/54 starts in block 2 and a proposed 3/5 switch in the old second copy
of no. 91. Among disputed 5s, choose seven of eight hinted and nine of
ten other positions in block 2, eight of eleven hinted and two of six
others in no. 91. Count only digits in complete routed pairs and hold
36144 fixed. This comparison is exploratory. No forecast changed. The
original planned test of no. 91 still failed.

## What counts as a word

The literal files give the corrected key output, including errors, service
marks, stops, address and closing. Sign 39 appears to mark a separation,
especially around names. The literal replay retains its original х token.
All 40 occurrences in the first three dispatches fall in service
spans. No. 91 adds 24, including four doubled runs. Sign 20 supplies
lexical х, as in *необходимое* and *всех*.
A question mark takes one position for an absent, incomplete or
unassigned pair. Word spaces and punctuation in
the readings are editorial. Angle brackets enclose clear matter,
abridged and normalised. The Russian keeps *лошадеи* with и for й.
Every [?word] is a hole, including a proposed name, a repair, a short
word or a literal word too weak to count. […] leaves one proposed word
open. The English brackets follow the uncertain spans, sometimes in a
different order. No. 74 uses the joined form *повидимому* of the proposal.

The [extent table](extent.tsv) aligns every span, including service
material, to zero-based positions. Only estimated prose spans enter the
denominators. A counted word has at least three letters, agrees exactly
with the proposal and the unedited key output, and uses only signs seen
at least twice in that dispatch’s development figures. It must still
read after withdrawing its own votes and rebuilding the relevant table.
The test excludes two February proposals (07, 32) and two Kopp
proposals (60). Neither 53 nor 54 earns credit on the typescript.
Both instances of *что* on 1314 retain 54 = ч, supported across the
handwritten copies. In block 2, *Работа* and *Россию* now have 33 = р
in place of 53 and 35. In *больницу*, 34 gives и in place of 54 = ч.
The resulting nine words are *Работа, тормозится, даже, бюро, газеты,
Россию, шлите, больницу, пока*.

No. 91 supplied no votes. In addition to the frequency test, both
transcriptions must yield the same word. Fold й to и when comparing
*берлинской* with literal *берлинскои*. Withhold every word with 53 or
54 and retain the original exclusions for weak source assignments
07, 32, 35 and 60. Sign 35 has disappeared. The exclusions cover *если*
and the proposed names
*Шпильрейну* and *Гильгера*. The two copies give *имеются* and *имсются*,
so neither gets credit. The 15 accepted words, in order, are *выдал,
марок, нынешнем, берлинской, кассы, невозможно, быстрое, исполнение, важным,
вас, кассы, умоляю, вас, всех, для*. The blocked gaps allow a partial
reading at this share. The basis is the connected cash-office passage
and appeal, with every supplied word marked in both languages.

## How to reproduce the order

The [partial table](key.tsv) has 35 initial values for 1314 and seven
additions for March. The 42 assigned signs comprise 40 letter assignments
spanning 27 letters, the apparent separator 39 (shown as `|`) and stop 28.
I denotes inference and an underscore no assignment. The historical
column preserves the old table for the tests. Use the expanded column
for the corrected March texts. Counts refer to current complete pairs.
Rows with all counts zero allow reconstruction of earlier results.
The [orders](orders.json) give physical column numbers in transmission
order. After the following cuts, take pairs in sequence, inserting the
listed losses. Fill each column top down and read across rows. No key
phrase, rule for generating the orders or complete paper table is known.

- **1314.** Number fields from zero, including both 87399 checks. Omit
  the checks and the second 10143 (field 72). Allow five unknown digits
  each at 100, 109 and 110. Drop two terminal zeros. At plaintext
  position 335 the pair at transmitted index 34 is 42 = н. The next
  two come from indices 54 and 301, giving 68 = а and 30 = м.
- **Kopp.** Number fields from one in each strip S1–S4. Split at the two
  dotted interruptions and the space after 97183. Omit the stray final
  3 on S1, the first and last digit on S2, and 000 plus the 86416 check
  on S4. The strips give 110, 54, 55 and 146 pairs. Insert 13, 33 and 5
  missing pairs at the three breaks.
- **74.** Number fields from one. Omit the initial ?2650 and split at
  field 61, 080750, omitting that field and one unpaired edge digit per
  strip. Keep 147 and 362 pairs with three missing between them and
  138 missing at the end.
- **91.** Number the 188 typed fields from zero. Omit fields 14–28,
  the first copy of a repeated run. Renumber from zero and take 31403
  as payload and 29430 as an indicator. Pair all digits from the
  start of 31403 up to but excluding 29430. Give each of the six irregular fields
  five unknown places. Mask every pair touching one of them. This gives
  430 pairs, including 18 masked positions. Fill physical columns 0–4
  with 26 pairs each and the others with 25. Reading from left to right,
  the transmission ranks are `1 0 6 14 3 9 10 4 13 7 15 11 8 5 2 12 16`.
  Position 263 is a conjectured break in a damaged field. No word relies
  on restoring it.

In each pair file, pt, row, col, rank, wire and received start at zero.
Rank is transmission order, wire includes losses and received skips
them. A lost pair has received index −1. The first and last digit
addresses give the field and one-based digit within it. In no. 91
these refer to the renumbered fields, with nominal places for damaged
digits. Its two edge pairs were masked in the fit and left unscored.

## Search and ambiguities

The earlier six directed contacts (13→22, 80→44, 36→01, 34→20,
68→02, 14→42) suggested provisional homophones. Four more (34→57,
45→07, 48→87, 66→32) came from inspection. The search joined each
set in turn, taking the 29 most frequent classes and fitting the
substitution and column order together. It used the SIRIUS column
solver with Russian four-letter scores from *Документы внешней политики
СССР* (DVP) III–V. Context separated 34 = и from 20 = х. A strict
majority of at least two development votes per sign in the proposed
1314 text gave the first table. The Kopp proposal originally added ten values by
the same rule. No. 74 used that table unchanged. With the same proposals
and corrected figures, 35 and 59 vanish. All three р votes for 53 become
33. A single ф vote cannot assign 53. The two 53s on no. 74 now give
question marks. Sign 54 keeps its February value. The original vote gave
39 the token х. Its position around *москвы* in 1314 and *рурск?и* in 74
suggests a separator. This later interpretation leaves the votes intact.

The choice of **16** for Kopp is editorial. At 32 columns the initial
table scored better (−1.730896 against −1.746816), but interleaved the
editor discussion with the opening. At 16 the delay and bureau clauses
run across row joins. The first column is wholly missing and moving it
to the end shifts all the surviving text one place.

On **74**, a half-row rotation preserves the immediate neighbours at
all 22 tested positions. Longer joins and the apparent continuation
formula favour the printed layout. Five missing columns cannot be
ranked. Moving one missing column into the middle gives a 28-pair gap
and 113 missing at the end. This can leave every surviving position
unchanged or shift them all one place. Replay checks both arrangements.
These tests support local letter order more strongly than absolute placement.

## Evidence and limits

The [prediction record](tests/README.md) lists every counted word with
a successful forecast in the first three dispatches. The locally fixed
output-symbol predictions matched 18/24, 18/22 and 21/22 for 1314,
Kopp and 74. Excluding hits on
39 with the same guesses and denominators gives a letter-only sensitivity
of 17/24, 16/22 and 21/22. There was no public registry freeze. The internal
blind copy resolved no testable figure on 1314 or Kopp. On 74 it gave
six hits, one miss and two unassigned signs in nine resolved positions.

### No. 91

The saved grid and order comparisons below describe the earlier figures.
At position 172 the corrected 31 gives ы in *быстрое*, as does the
earlier second transcription. The old 51 had no value.

**Historical lead.** The corrected text gives *от | со?ии || аи?к?ехт*
before the appeal and *ростовдон* and *шпильреину* later. Sophie
Liebknecht asked for help with travel for Jan Spielrein in a
[published letter](PRIOR_ART.md#no-91-and-the-possible-family-appeal).
Reading her name would require a different initial, two unassigned
signs in the surname and 53 = ф. The recipient’s name depends on weak
60. The wire gives no first name for that person. Neither identification
counts.


**The planned transfer test failed** (p = .70 for shuffled refits, .06
for randomized tables, 1.00 for dictionary coverage). The raw score per
letter favoured the sparser pairing at 45 columns. That pairing won on
all 198 controls too. Only after the failure was the pairing that starts
at 31403 selected. It covers 92.7% of the complete development pairs
including stops, against 54.8% for the other pairing.

A post hoc comparison standardized each of the 152 settings separately,
then ranked the maximum over all settings. The 17-column fit gave
p = .01 under each null, the resolution of 99 replicates. Comparing
width maxima and applying Bonferroni for the four pairing/table choices
gives .04 under each null. Neither replaces the failed test.
An independently written solver in the internal review recovered the
same 17-column order from both transcriptions, with no starting order
supplied. In 40 starts per transcription it reached that order eight
times on the first and four on the second. Removing the six disputed
assignments also gave that order on both. Both transcriptions are of one impression.

**The in-message reserve was not fully blind.** Earlier analyses had
exposed both digit runs. Removing the three pairs touching the previously
quoted 33014 and preserving adjacent equalities gives **7/11, p = 1/2,700**
as a sensitivity check. It cannot establish blindness. See the
[forecasts and exact enumeration](tests/README.md#masked-positions-and-prior-exposure).

### Fixed-order validation

[Full validation](validation.json) uses every routed pair, including
service signs and conflicts, retaining the historical х for 39. Unassigned
positions and message boundaries interrupt four-letter windows. The
four-stream score is −2.658 versus −3.721 for the best shuffled refit.
The [pooled artificial control](control.json) is underdetermined
(−3.769, refit z = 0.4). [Separately](separate.json), all four real
dispatches pass. The controls fail for 1314, Kopp and 91 and are
underdetermined for 74.

The original three-stream score was −2.628 against −3.595. Its
artificial control **also passed** (−3.681, z = 3.1). The validator
removes gaps in a control and uses only six shuffled refits. Its verdict
alone cannot establish a reading.

## Transcription doubts

- 1314 opening (p. 12, row 1) - read: 80147 and 60123. Checked: image, decode, transcription. Both first readers give 80147. The catalogue has 80747 and 60129. The long diagonal 7 differs from the central 1, and the final digit of 60123 resembles the 3 of 13793.
- 1314 fields 16 and 22 - read: 4?271 and ?6668. Checked: image, decode, transcription. The first contains a dot. At the second, one copy reads 06668 and the blind reader saw 0668. The crowded line leaves the leading digit uncertain. The strict readings лошадеи and нам depend on the 66 and 68 of this cut. The blind copy supplies no confirmation there.
- 1314 repeated 10143 and fields 100, 109, 110 - read: keep both copies in the transcript and mask the three short fields for replay. Checked: image, decode, transcription. The forms 1807., 8440 and .9?41 have no secure placement of all digits. .9141 and .9241 have both been proposed.
- Kopp 27?40 and interruptions - read: keep the overstrike and all three breaks. Checked: image, decode, transcription. The blot could hide 4, giving an unassigned 74. The word “interference” below 14080 75548 does not give a loss count. The slight space in 0 1328 is closed.
- Kopp 53 and 54 - read: [twelve positions rechecked](Kopp/alternatives.tsv). Checked: image, decode, transcription. Seven initial 5s become 3s. The third digit of 75548 at line 4 group 4 could be 3. The readers split and the shape score is nearly tied. Keep 54 at position 129 with 34 open even though и fits. The clear 54 at 305 also stays, although the proposal has и.
- 74 p. 73 - read: retain ?2650, ?1661, 442??, ?0894, 573?7, 080750 and ?0145. Checked: image, decode, transcription. The opening is a check. The blind copy favours 91661, 44280, 80894 and 57137. The last contradicts a forecast. A dot precedes 0145. The anomalous six figures do not establish the size of the gap.
- 74 p. 74 - read: retain ?0683, 0?480, 713?6, 844?2 and 8?342. Checked: image, decode, transcription. The blind copy favours 80683, 01480, 71376, 84462 and 81342. A joined 14, an overwritten 9 and a possible 4 under 6 explain three doubts. See the [first calls and alternatives](tests/blind.tsv). The literal replay preserves the earlier masks.
- 91, repeated run - read: 55132 through 17121, then 55132 through 17122. Checked: image, decode, transcription. Both transcriptions give the different final digit. Replay keeps the second run. The second 55132 is over-inked. The first copy is clear, including both 5s. Without that support, losing one of the two development occurrences of 55 would cost *невозможно* and *важным*.
- 91, retained fields 60, 91, 92, 122, 137 and 150 - read: 1313, 18??0, 7?156, 163, 423391 and 681420. Checked: image, decode, transcription. The second copy gives 7?136 and 681490. Missing digits, an overstrike, a blank after 163 and the two long fields prevent certain placement. The possible з of *визы* does not restore the word.
- 91, two readings of the type - read: keep both copies separately. Checked: image, decode, transcription. After revision 14 retained groups differ, ten by 3 versus 5. The third digit of 14365 (line 6 group 9) is a tentative 3. Three readers favour it, with weak shape support for 5. No word depends on this choice. Field 67 reads 33429 or 33489 at an abstention. Fields 50–51 give 13 or 15 at position 415. Field 131 gives 34 or 54 at position 423. Neither repair counts.

## Remaining gaps

- 1314, short fields and repeated 10143 - blocker: illegible. The dots do not locate every missing digit. No second reception settles the duplicate.
- Kopp, three breaks and 27?40 - blocker: illegible. No complete copy fixes the gaps or the empty column.
- Kopp, 75548 at line 4 group 4 - blocker: illegible. Joined strokes leave the third digit uncertain. No parallel resolves it.
- 74, broken sequence and ending - blocker: illegible. Lost columns leave equivalent layouts. No complete continuation or secure signature was identified.
- 91, damaged fields and disputed digits - blocker: illegible. No other reception fixes the missing, extra and overstruck figures or distinguishes every typed 3 and 5.
- 91, unassigned signs and proposed connections - blocker: no-key-material. No original table or parallel text resolves the amount, rare signs, short words, address, names or travel instructions.
- Unassigned pairs, weak signs and identifications - blocker: no-key-material. No historical key or clear copy resolves the rare signs, inner address, names, newspaper or wider interpretation of 74.

## Escalation

- [x] siblings — Compared the Berlin intercepts, adjacent Polish sheets and M316 group runs. Dshin 1305 failed the contact test. The next Nauen page after 74 carries PALLADA.
- [x] clear-pages — Checked the clear wrappers, nearby sheets, Polish translation inventories and the Constantinople file. No parallel prose located.
- [x] known-keys — Checked the Bureau’s I.301.8.631/1–5 key books and related Soviet systems. None supplied this table or an order.
- [x] print — Compared wording, dates and correspondents in [the editions and catalogues](PRIOR_ART.md). The 16 and 18 March telegrams to Kopp do not answer no. 91. The actual British and American cryptanalytic files remain unexamined.
- [x] key-rebuild — Rebuilt majorities without each word’s own votes and transferred the expanded table to 74 and 91.
- [x] retry — Compared widths, gap placements, rotations, short fields, blind copies and typed 3/5 alternatives. The new figures give four more words.

## Reproduction and credit

Run from the repository root with Python 3.10 or later. Validation uses
NumPy. The control command deliberately exits 1 when an artificial
example passes. All three validator commands use docs/_validate.py
with a Russian scorer adapted from [SIRIUS](https://github.com/dbourdeau/cyphersolver/pull/2454)
and [ANCHAR](https://github.com/dbourdeau/cyphersolver/pull/2438).
The compact counts can be rebuilt with validate_ru.py --build and
the pdftotext -layout extraction of [DVP VI](https://dvp.sssr.su/VI.pdf).
The adapter checks the extraction digest.

~~~sh
python3 targets/djim1921/replay.py
python3 docs/_replay.py djim1921 --check
python3 targets/djim1921/validate_ru.py
python3 targets/djim1921/validate_ru.py --control
python3 targets/djim1921/validate_ru.py --separate
~~~

Replay first checks the Cyrillic directly. For the shared ASCII comparator
it codes each letter by two characters and masks every bracketed word
in full. The comparator reports 51 exact words, 172 unread and 41 open
codes. All 213 holes remain in the word counts. SHA256SUMS.txt covers the fixed files except the editable
profile and generated shared replay reports.

Credit Craig Vander Galien for the readings and Daniel Bourdeau for the
catalogue identifications. Thanks to CAW-WBH, the Internet Archive,
NARA, the DVP editors and the Cyphersolver contributors. The earlier
transliteration comparison used the conventions of [Stomoniakov](../stomoniakov1921/NOTES.md)
by Gemini 4 Carbon via tttzqw. No Stomoniakov key was used. OpenAI Codex
recovered the table and solved 1314, the undated Kopp block and 74.
Claude Opus 5.5 transcribed doubtful fields blind and reviewed those
three internally. Claude Opus 5.5 found the reading of no. 91. OpenAI
Codex made the second transcription, wrote a separate solver for the
internal review and prepared the revised package.

Gemini Carbon, Claude Opus 5.5 and OpenAI Codex made the internal
digit checks described above. Craig Vander Galien reviewed the earlier
readings of 1314, the undated Kopp block and 74. His review of the
new corrections and no. 91 is pending.

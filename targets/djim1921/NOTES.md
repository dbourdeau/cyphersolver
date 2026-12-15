# DJIM / Dshin · Berlin to Moscow, February and March 1921

**Status: read in part. Key recovered from ciphertext-only.** In no. 1314
the writer describes acting on Moscow’s instructions. The clearest
sequence, *нам делать все необходимое для* (“for us to do everything
necessary for”), comes just after the reference to horses. The Kopp
telegram mentions a delay, a bureau and a newspaper. The third telegram
gives only a thin partial decode.

| Document | State | Columns × rows | Sure words | Holes |
|---|---|---:|---:|---:|
| [1314 · 6856](https://cyphersolver.com/solve/6856.html) | read in part | 21 × 19 | 21/58 | 37 |
| [Kopp block · part of 669](https://cyphersolver.com/solve/669.html) | read in part | 16 × 26 | 6/50 | 44 |
| [74 · 9126](https://cyphersolver.com/solve/9126.html) | decoded, not read | 26 × 25 | 6/89 | 83 |

The two readings give **27/108** words (25%). Including the third text
for comparison gives 33/197. Word divisions are estimates. The claim is a
possible **first modern reading** of the two messages, subject to the
[limits of the search](PRIOR_ART.md). Period decrypts may survive.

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
Only the second block, from *Tchicherine Moscou* through *Kopp*, belongs
here. No separate date or serial survives on this block. Kopp is the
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

## What counts as a word

The literal files retain the original output, including errors, service
marks, stops, address and closing. Sign 39 appears to mark a separation,
especially around names. The literal replay retains its original х token.
All 36 occurrences already fell in service spans. Sign 20 supplies lexical
х, as in *необходимое*. Sign 59 may also mark a break. A question mark takes one position for an
absent, incomplete or unassigned pair. Word spaces and punctuation in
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
This removed two February proposals (07, 32) and three Kopp proposals
(35, 60). A further Kopp word relies on disputed 53. Neither 53 nor 54
earns credit on the typescript. Both instances of *что* on 1314 retain
54 = ч, supported across the handwritten copies. No word has been added
from an alternative digit or a restored name.

## How to reproduce the order

The [partial table](key.tsv) has 35 initial values for 1314 and ten
additions for March. The 45 assigned signs comprise 43 letter assignments
spanning 27 letters, the apparent separator 39 (shown as `|`) and stop 28. I denotes inference, M a disputed value, and an
underscore no assignment. The expanded table retains the original 35.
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

In each pair file, pt, row, col, rank, wire and received start at zero.
Rank is transmission order, wire includes losses and received skips
them. A lost pair has received index −1. The first and last digit
addresses give the field and one-based digit within it.

## Search and ambiguities

The earlier six directed contacts (13→22, 80→44, 36→01, 34→20,
68→02, 14→42) suggested provisional homophones. Four more (34→57,
45→07, 48→87, 66→32) came from inspection. The search joined each
set in turn, taking the 29 most frequent classes and fitting the
substitution and column order together. It used the SIRIUS column
solver with Russian four-letter scores from *Документы внешней политики
СССР* (DVP) III–V. Context separated 34 = и from 20 = х. A strict
majority of at least two development votes per sign in the proposed
1314 text gave the first table. The Kopp proposal added ten values by
the same rule. No. 74 used that table unchanged. The original vote gave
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

The [prediction record](tests/README.md) names every counted word touched
by a successful forecast. The locally fixed output-symbol predictions
matched 18/24, 18/22 and 21/22 for 1314, Kopp and 74. Excluding hits on
39 with the same guesses and denominators gives a letter-only sensitivity
of 17/24, 16/22 and 21/22. There was no public registry freeze. The internal
blind copy resolved no testable figure on 1314 or Kopp. On 74 it gave
six hits, one miss and two unassigned signs in nine resolved positions.

[Full validation](validation.json) used every routed pair at fixed orders,
including service signs and conflicts. It scored 39 as х in the historical
encoding. No score with separator boundaries is claimed. Unassigned positions and message
boundaries break the four-letter windows. The pooled score was −2.628,
against −3.595 for the best shuffled refit. **The artificial
[control](control.json) also passed** at −3.681 (refit z = 3.1).
The validator removes gaps in this artificial case. Its pass threshold
therefore cannot establish the reading on its own. A [follow-up by
dispatch](separate.json) kept the same model and seed. Each real
dispatch passed. The artificial controls failed for 1314 and 74 and
were underdetermined for Kopp.

## Transcription doubts

- 1314 opening (p. 12, row 1) - read: 80147 and 60123. Checked: image, decode, transcription. Both first readers give 80147. The catalogue has 80747 and 60129. The long diagonal 7 differs from the central 1, and the final digit of 60123 resembles the 3 of 13793.
- 1314 fields 16 and 22 - read: 4?271 and ?6668. Checked: image, decode, transcription. The first contains a dot. At the second, one copy reads 06668 and the blind reader saw 0668. The crowded line leaves the leading digit uncertain. The strict readings лошадеи and нам depend on the 66 and 68 of this cut. The blind copy supplies no confirmation there.
- 1314 repeated 10143 and fields 100, 109, 110 - read: keep both copies in the transcript and mask the three short fields for replay. Checked: image, decode, transcription. The forms 1807., 8440 and .9?41 have no secure placement of all digits. .9141 and .9241 have both been proposed.
- Kopp 27?40 and interruptions - read: keep the overstrike and all three breaks. Checked: image, decode, transcription. The blot could hide 4, giving an unassigned 74. The word “interference” below 14080 75548 does not give a loss count. The slight space in 0 1328 is closed.
- Kopp 53 and 54 - read: retain the original figures with [all twelve alternatives](Kopp/alternatives.tsv). Checked: image, decode, transcription. The heavy ribbon closes the tops of 3 and 5. There are eleven starting fields, as S4.52 contains two 54s. Changing 53 to 33 still gives р in the frozen table. The newspaper and two passages of 74 suggest ф for 53. In five of eight 54 contexts, 34 = и fits the proposal better than 54 = ч. The scan cannot settle those cases. No extra words count.
- 74 p. 73 - read: retain ?2650, ?1661, 442??, ?0894, 573?7, 080750 and ?0145. Checked: image, decode, transcription. The opening is a check. The blind copy favours 91661, 44280, 80894 and 57137. The last contradicts a forecast. A dot precedes 0145. The anomalous six figures do not establish the size of the gap.
- 74 p. 74 - read: retain ?0683, 0?480, 713?6, 844?2 and 8?342. Checked: image, decode, transcription. The blind copy favours 80683, 01480, 71376, 84462 and 81342. A joined 14, an overwritten 9 and a possible 4 under 6 explain three doubts. See the [first calls and alternatives](tests/blind.tsv). The literal replay preserves the earlier masks.

## Remaining gaps

- 1314, short fields and repeated 10143 - blocker: illegible. The dots do not locate every missing digit. No second reception settles the duplicate.
- Kopp, three breaks and 27?40 - blocker: illegible. No complete copy fixes the gaps or the empty column.
- Kopp, pairs 53 and 54 - blocker: illegible. The type does not reliably distinguish every 3 from 5.
- 74, broken sequence and ending - blocker: illegible. Lost columns leave equivalent layouts. No complete continuation or secure signature was identified.
- Unassigned pairs, weak signs and identifications - blocker: no-key-material. No historical key or clear copy resolves the rare signs, inner address, names, newspaper or wider interpretation of 74.

## Escalation

- [x] siblings — Compared the Berlin intercepts, adjacent Polish sheets and M316 group runs. Dshin 1305 failed the contact test. The next Nauen page after 74 carries PALLADA.
- [x] clear-pages — Checked the clear wrappers, nearby sheets, Polish translation inventories and the Constantinople file. No parallel prose located.
- [x] known-keys — Checked the Bureau’s I.301.8.631/1–5 key books and related Soviet systems. None supplied this table or an order.
- [x] print — Compared wording, dates and correspondents in [the editions and catalogues](PRIOR_ART.md). The actual British and American cryptanalytic files remain unexamined.
- [x] key-rebuild — Rebuilt majorities without each word’s own votes and transferred the expanded table to 74.
- [x] retry — Compared widths, gap placements, rotations, short fields, blind copies and typed 3/5 alternatives. No further credit.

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
in full. The comparator reports 33 exact, 135 unread and 29 open codes
(words beginning with an unvalued pair). All 164 holes remain in the
word counts. SHA256SUMS.txt covers the fixed files except the editable
profile and generated shared replay reports.

Credit Craig Vander Galien for the readings and Daniel Bourdeau for the
catalogue identifications. Thanks to CAW-WBH, the Internet Archive,
NARA, the DVP editors and the Cyphersolver contributors. The earlier
transliteration comparison used the conventions of [Stomoniakov](../stomoniakov1921/NOTES.md)
by Gemini 4 Carbon via tttzqw. No Stomoniakov key was used. OpenAI Codex
conducted the search, recovered the table and orders, and prepared
the texts, translations and replay. Claude Opus 5.5 transcribed the
doubtful fields blind and reviewed the readings internally.

Human review: Craig Vander Galien reviewed this reading.

# The States General to Baron van Keppel, Berlin, September and October 1728: two letters in one numbered code

Status: decoded, not read. **Both letters were already deciphered at the time.** Keppel's secretary in Berlin wrote the
decipherment beside each copy he received (Nationaal Archief 1.01.02 inv. 8727, "Ontcyffert"). The States General's own minute
and secret register, in the same archive, keep the clear text as well (inv. 4266 scan 13; inv. 4663 scans 122-123). Those clear
texts are the source of the table given here; the code was not broken from the cipher alone.

**The letters.** Two secret letters to the Dutch minister at the court of Frederick William I of Prussia:

- **A, resolution of 9 September 1728** (529 groups; inv. 8727 scans 172-173, register copy inv. 4265 scans 154-155). Keppel is
  to find out, quietly, what Prussia means to do about its claim to the Jülich and Berg succession when the ailing Elector
  Palatine dies, and whether Prussian or other troops are being moved towards the Lower Rhine.
- **B, Griffier François Fagel, 8 October 1728** (240 groups; inv. 8727 scans 188-189, file copy inv. 4266 scan 13). The Prince
  of Bevern has come from Vienna to Berlin, presumably to negotiate about the disputes in the house of Wolfenbüttel; Keppel is to
  report what he can learn.

## The code

- **Words:** an alphabetical list of three-figure numbers from about 200 to 990 (418-420 *dat*, 421-422 *de*, 482 *eenigen*,
  667 *komen*, 914-916 *te*, 942-948 *van*). Frequent words have two or three numbers.
- **Names and titles:** a second list, marked with a caret over the figure (255^ *Syne Majesteit van Pruissen*, 317^ *Ceurfurst
  van de Paltz*, 346^ *het huys van Wolffenbuttel*, 541^ *Griffier Fagel*; 12^, 14^, 15^, 19^ forms of *werden*).
- **Letters:** numbers 1 to 172. A base table gives each run of three consecutive numbers one letter. A **switch number** placed
  before a spelled stretch moves every following letter on by a fixed number of places in the 24-letter alphabet
  `abcdefghiklmnopqrstuwxyz` (i = j, u = v), until the next switch: a Vigenère-type shift laid over a homophonic table. The switch
  numbers fill gaps in the base table and are never letters: 19 (shift 4), 21 (6), 49 (7), 50 (8), 51 (9), 70 (10), 72 (12),
  73 (13), 100 (16), 101 (17), 102 (18), 117 (21), 143 (23), 168 (3). From 19 to 102 the shift rises by one per switch number in
  order; 117, 143 and 168 fit that rule only if switch numbers that do not occur here lie between them, so their shifts are fitted,
  not seen.
- One table with a shift per switch fits 429 of the 430 letters of the training passages. A single fixed table without switches
  reads the other letter at chance (27 of 161 letters).

## The held-out test (letter A, groups 338-529)

The table was built from letter B and groups 1-337 of letter A with their clear texts, and hashed (`key_frozen_before_test.tsv`,
sha256 `c312a683217ae198f8c0bd3bb542393f5ee072e9de1cf8d66fbd9b3b712c309d`) before the clear text of the last 192 groups of A was
opened. Applied unchanged:

| A 338-529 (192 groups) | against the Berlin decipherment (8727 scan 174) | against the register (4663) |
|---|---|---|
| right | **150** | 152 |
| wrong | 6 | 4 |
| no value in the table | 36 | 36 |
| 200 shuffled tables, right | mean 9.9, maximum 18 | mean 10.0, maximum 17 |

Five of the six wrong groups are spelling: the cipher spells *trachten*, *oock*, *gemaeckt*, *pruysse*, *weeten*, where the
decipherer wrote *tragten*, *ook*, *gemaakt*, *Pruisse*, *weten*. The one real error is number 105: the table had it from a single
training word, and the test shows it belongs with 104. A second agent that did not build the table recounted the test from the
frozen files and got the same figures.

**A glimpse before the freeze.** While checking training alignments, a decode of the whole of letter A by a training-only table
(before the frozen one) was displayed, so the test passage was seen decoded, though not its clear text. That earlier table alone
scores 113 right, 5 wrong and 74 without a value on the same 192 groups, so the result does not rest on what changed afterwards. Of
the later changes, the word values all come from numbers seen in training; one letter value (121, c to e) and the letters inferred
from their block of three (9 right, 1 wrong) are what the glimpse could at most have touched. The freeze is local only: there is no
outside time stamp.

## The count

No value is counted on the letter it was learned from. Letter A is decoded with `key_B.tsv` (the numbers letter B shows) and
letter B with `key_A.tsv`; `key.tsv` is the combined table, for reference. `count.py` counts a word as read only when every group
has a value in the other letter's table and the result is the word as the cipher spells it.

| | A, 193 words | B, 72 words |
|---|---|---|
| given by the other letter's table | 41 (0.212) | 35 (0.486) |

The other words stand in brackets in the readings, from the combined table and the clear texts of the time. Counted with the
frozen test instead, the table gave 150 of the 192 groups of A's last passage right.

## A shared word list: goslinga1730

The word values agree with those of `goslinga1730` (Goslinga's letters of 1730, another catalogue entry): 11 numbers occur in both
tables, and 10 have the same word (418 *dat*, 421 *de*, 582 and 585 *het*, 623 *ick*, 639 *in*, 669 *konnen*, 866 *seer*,
881 *sijnde*, 947 *van de*); the eleventh, 942, is *van* here and *die van* there. Shifting this table's numbers by 15 to 60 places
gives no agreement at all. The letter part does not carry over: this table's letters with their shifts give no Dutch on the
Goslinga pages. So the two use the same word list with a different letter system. Nothing is changed in that target here.

## Transcription

Read from the images (inv. 8727 and the second copy of each letter, inv. 4265 and 4266), figure by figure on both copies. A
second agent transcribed letter A again from the images without opening the first transcription: 508 of 528 groups agreed, and
every difference was settled on the image in favour of the first transcription. That clerk writes 80 as a tilted 8 with a small
round 0, which the second reader at first took for 88. Two
places where the copies differ in a figure (B: 566 in 8727, perhaps 568 in 4266) or in a mark (520^ in 8727, no caret in 4265) are
kept as in 8727. Line ends of inv. 8727 scan 173 lost in the binding are read on inv. 4265 and marked [g].

## Who read it before

The clerks of the Griffie enciphered both texts from the minutes. In Berlin, Keppel's secretary deciphered both on the copies he
received. No later reading or edition was found; nothing on these letters is in this repository.

## Files

`A_transcription.txt`, `B_transcription.txt`; `key.tsv` (combined), `key_A.tsv`, `key_B.tsv`, `key_frozen_before_test.tsv`;
`decode.py` (writes `A_decryption.txt`, `B_decryption.txt`), `count.py`, `replay.py` (for `docs/_replay.py`); `A_words.txt`,
`B_words.txt`; `A_clear_copy.txt`, `B_clear_copy.txt`; `A_reading.md`, `B_reading.md`; `A_translation.md`, `B_translation.md`.
No images are included; the scans are open on the site of the Nationaal Archief.

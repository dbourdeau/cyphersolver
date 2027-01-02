# SIRIUS · Chicherin to Kerzhentsev, Moscow to Stockholm, March 1921

**Status: read in part. Key recovered from ciphertext-only.** Chicherin
favours holding negotiations in Stockholm. Five days later he asks whether
the Soviet side can press Norway for better terms.

| Dispatch | Visible groups | Letters | Sure body words | Holes |
|---|---:|---:|---:|---:|
| [25 March, no. 643](https://cyphersolver.com/solve/7098.html) | 178 | 430 of 462 positions | 38/69 | 28 |
| [20 March, S25](https://cyphersolver.com/solve/669.html) | 98 | 226 of 275 positions | 18/47 | 29 |

The two intercepts have different openings and dates. They share the same
substitution. Only frame 0543 of the Constantinople series is included here.

## The messages

**25 March.** [CAW-WBH I.301.8.655/4, pp. 79–81](https://web.archive.org/web/20200703143502id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_4.pdf#page=79).
The last strip on p. 79 starts a relay of no. 35. The transmission line
gives 10 April. The signature dates the text to 25 March. It begins
mid-list, with provisions for consular work, post, trade, shipping and
notice of withdrawal. Aschberg agreed to buy a steamer. The words
*за счёт* run straight into a paragraph signal with no payer named.
The last paragraph concerns Russian workers in Denmark.

[Figures](7098/cipher.txt) · [Literal](7098/literal.txt) · [Pairs](7098/pairs.tsv) · [Russian](7098/ru.txt) · [English](7098/en.txt)

**20 March.** [NARA RG 59, 861.00, M316-041-0543, digital copy RG 64](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-041/M316-041-0543.jpg).
The typescript is headed 21 March. The closing gives 20 March. Chicherin
appears to ask about copies of Litvinov’s draft from the Christiania talks.
The warning about a possible embarrassing departure is partly supplied.
Only и and к survive in *риска*. The proposed *купцы* has four letters
out of five. The interpretation of *норпра* as the Norwegian government
is conjectural.

[Figures](S25/cipher.txt) · [Literal](S25/literal.txt) · [Pairs](S25/pairs.tsv) · [Russian](S25/ru.txt) · [English](S25/en.txt)

## How to read the texts

Angle brackets enclose clear matter, abridged and normalised in the readings.
The literal texts preserve every output in order, including the continuation
signal, stops, paragraph instructions and errors. A question mark means a
lost or obscured digit pair, an underscore a complete unassigned pair.
Spaces and punctuation are editorial. The Russian restores й, ё, э and ъ
where appropriate. Square brackets enclose the whole affected word and the
corresponding English. The [?word] form marks conjectures and makes
capitalised supplies explicit for the word counter. […] leaves the notice period open. The reconstructed
table gives *признанию* with a single occurrence of 74. The list favours
nominative *признание*. Either ending is doubtful.

[Extent](extent.tsv) counts all 116 estimated prose words, including short
words and the unassigned 96. Each supplied, repaired or doubtful word counts
as one hole. The 56 sure words give 48.3%. The headline counts 7098 alone,
38 of 69 (55.1%): S25 (18 of 47) is decoded, not read. Service signals become paragraph
breaks in the readings. The first possible stop 67 stands alone after
*основе*. The second stays attached to the uncertain abbreviation *норпра*.
The shared comparator counts 115 words and reports 96 separately as a code
without a value. The profile includes it as a hole.

## Recovering the table and orders

A repeated set of ten check digits suggested how to start the pairs.
An initial search restricted to small pair values lost too much text.
Including 40, 63, 75 and 97 allowed a substitution and ragged column
search scored on one- to four-letter Russian sequences from *Dokumenty
vneshnei politiki SSSR* (DVP), volumes III–V. Simulated annealing gave
the same 20-column order on 7098 alone and in a joint trial. Context
on 7098 supplied homophones. The provisional S25 layouts failed.

The [partial table](key.tsv) has 47 assignments for 29 letters and a stop.
Values are inferred (I), with 74 tentative (M). Using this table on S25
required varying the loss and the end of the message. A restart that let
some exploratory fits vary the table was corrected and the search repeated
with the table fixed. A 23-column layout scored better per letter by
leaving extra holes. Only 19 columns joined the rows at all three tested
phrases, including *лучше вести переговоры в Стокгольме чем*. That was a
choice made with the words in view.

[Orders](orders.json) lists physical columns in transmission order, from
zero. Put intact pairs down the listed columns and read across the rows.
Groups and digits in the scans start at one. In each pair table, pt and ct
are zero-based positions in plaintext and transmission order. The two
digit columns identify the exact source figures.

* **7098.** Omit groups 6 and 12 and the first digits of the other ten
  groups in the opening twelve. These repeat 02506 40682. After group 81
  insert 55 lost digits, the difference between 178 visible groups and
  the stated 189. Omit the last zero. The first two columns have 24
  positions each and the other 18 have 23.
* **S25.** Omit groups 1 and 2 and the last digits of groups 3–12.
  These read 30215 82750 and 30915 82750 respectively. Keep the first
  125 pairs, leave 38 pairs after group 54, add the remaining 110 pairs
  and allow two further missing pairs. This loss estimate exceeds the
  operator’s two or three groups. The first nine columns have 15 positions
  each and the other ten have 14. Ranks 9 and 10, columns 16 and 18, are
  wholly empty. Exchanging them changes nothing. A 276-position layout
  adds an initial blank. At 277 the final и moves to the beginning between
  two blanks. Replay checks these alternatives. The 275-position reading
  fits the proposed endpoints, but the absolute length is uncertain.

## Tests

The [test record](tests/README.md) distinguishes the prospective predictions
on 7098 from the blind retranscription on S25. Both are internal checks.
[Validation](validation.json) uses the repository validator on both complete
routed texts at the stated orders, including every conflict. The real score
was −2.072 per character, against −3.475 for the best shuffled refit.
The [artificial control](control.json) failed. This checks the substitution
at fixed orders. It cannot choose the length of S25 or confirm a restoration.

## Transcription doubts

- Clearance between 15161 and 04062 (7098 p. 80, strip 6) - read: gap after group 81. Checked: image, decode, transcription. The strip has its widest space here. The speck in 20232 and the faint 8 in 05860 leave both groups legible.
- 26?15 (7098 p. 80, strip 10) - read: retain ?. Checked: image, decode, transcription. The blot hides digit 155.3. The expected ц in абзац would allow 69. The strip splice between 28612 and 45141 hides no group.
- Four anomalous pairs (7098) - read: keep 14, 21, 21 and 12 at positions 124, 204, 237 and 304. Checked: image, decode, transcription. The words would need т, м, м, в in place of е, е, е, а.
- Opening checks (S25) - read: 16009 and 22758. Checked: image, decode, transcription. Group 5 ends in 9 despite the check 2. The final 8 of group 8 is outside the payload.
- Overtyped figures (S25) - read: 73716, 51533, 10822 and 21131. Checked: image, decode, transcription. See [all 42 digit changes](S25/changes.tsv), with coordinates on the 2936 × 5008 frame. The four corrected digits give 37, 33, к in копии and м in необходим.
- Raised 92 (S25 group 34) - read: 92111. Checked: image, decode, transcription. The normal line reads 29111. The raised pair centred near (1455,1311) gives с and е instead of а and a blank.
- Six conflicting pairs (S25) - read: keep 55, 17, 12, 69, 05 and 31 at positions 17, 33, 49, 52, 57 and 76. Checked: image, decode, transcription. The type gives ш, н, а, ц, р, м where the reading supplies к, с, в, с, п, т. The stage of the error is unknown.
- Clear serial (S25) - read: 305/C or 505/C. Checked: image, decode, transcription. The first figure is doubtful. The serial falls outside the cipher.

## Remaining gaps

- 7098, eleven missing groups and 26?15 - blocker: illegible. No other reception supplies the lost digits or resolves the blot.
- 7098, four anomalous pairs, 74 and 96 - blocker: no-key-material. No parallel settles the intended words or the length of notice. The payer is absent from the surviving clause.
- S25, interference, tail and clear serial - blocker: illegible. The lost figures leave two orders interchangeable and the length uncertain. No clearer copy settles the serial.
- S25, six anomalous pairs and 33, 37, 43, 52, 60, 67, 88 - blocker: no-key-material. The two occurrences each of 33 and 67 suggest о and a stop. Both remain unassigned. No key or parallel settles the abbreviation.

## Escalation

- [x] siblings — Compared the two receptions with adjacent sheets, the M316 rolls 40–48 index, the CAW group index and Stockholm traffic in 663/1. The nearby PERUN messages have different openings.
- [x] clear-pages — Checked clear reporting, the adjacent Zvezda annotations and Polish translation inventories. No clear copy identified.
- [x] known-keys — Checked CAW 631/1–5, related five-figure systems and 52 earlier orders in both conventions. None supplied either order or a SIRIUS table.
- [x] print — Compared dates, addressees and phrases against the [editions and catalogues](PRIOR_ART.md).
- [x] key-rebuild — Added homophones from 7098 and compared an automatic alphabet. The rare readings still lack confirmation.
- [x] retry — Replayed the revised digits, the lower line at group 34 and the alternative endpoints. All conflicts remain marked.

## Reproduction and credit

Run from the repository root with Python 3.10 or later. NumPy is needed
for validation. The Russian adapter and the ASCII encoding used by the
shared comparator follow [ANCHAR](../anchar1921/NOTES.md).
The local replay first checks Cyrillic directly. SHA256SUMS.txt covers
fixed files, excluding the editable profile and the shared replay reports.

~~~sh
python3 targets/sirius1921/replay.py
python3 docs/_replay.py sirius1921 --check
python3 targets/sirius1921/validate_ru.py
python3 targets/sirius1921/validate_ru.py --control
~~~

To rebuild the compact four-letter counts, extract [DVP VI](https://dvp.sssr.su/VI.pdf)
with Poppler pdftotext -layout, then pass the text to validate_ru.py
with --build. The adapter verifies the text digest.

Credit Craig Vander Galien for the solution and Daniel Bourdeau for
distinguishing the Stockholm intercepts. Thanks to the editors of DVP,
CAW-WBH, the Internet Archive, NARA and the Cyphersolver contributors.

OpenAI Codex recovered the table and orders, prepared the readings,
translations and replay, and applied the scan corrections. Google Gemini
transcribed the scans blind and checked the key and readings. All model
reviews were internal.

Human review: Craig Vander Galien reviewed this reading.

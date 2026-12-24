# SWET · German and French in Soviet radio traffic, 1921

**Read in part.** On 14 July Thomas gave 22 August as the date of the German party congress. He asked for the delegates to return immediately after the congress, except for Paul Froelich. On 2 August he asked whether the Greek delegation would pass through Berlin or could still be reached in Moscow. These two messages, 649b and 731, were withheld when assigning the letters and syllables.

The same [80 cell values](key.tsv) give German and French passages in 15 dispatches. Thirteen are represented by their complete bodies. The other two are the German endings of 604 and 684. The [Russian SWET reading](../swet1921/NOTES.md) covers their opening passages. The two tables share the decimal indicators and the transposition procedure. No assignment agrees at the same address across the two tables. Even the stop moves from 90 to 97. An even opening group occurs on two German messages, 202 and 407.

## Documents

The Polish Cipher Bureau copies are in CAW-WBH, Warsaw, NDWP Division II, I.301.8.660 and 663. Pages count from the beginning of each PDF. The US High Commission in Constantinople supplied the American copies in NARA RG 59, Central Decimal File 861.00, M316, digitized as RG 64. [Catalogue 669](https://cyphersolver.com/solve/669.html) covers the film. The [index](catalogue.tsv) gives PDF pages, film frames, indicator readings, widths and lengths. [Source links and transcription decisions](wires.json) list the primary reception first. The other numbers below are the individual Polish catalogue records. These are statements in the radiograms, with no presumption that the events occurred as reported.

| Dispatch | Catalogue | Order | Literal words | Content |
|---|---|---|---:|---|
| [649b](texts/649b/reading.txt) · [EN](texts/649b/en.txt) · [digits](texts/649b/cipher.txt) | 669, 9038 | 096 | 18/24 | Thomas gives 22 August for the German party congress and asks the delegates to return except for Paul Froelich. |
| [731](texts/731/reading.txt) · [EN](texts/731/en.txt) · [digits](texts/731/cipher.txt) | 669 | 090 | 28/32 | A delegate asks whether the Greek delegation is on its way home through Berlin or can still be reached in Moscow. |
| [291](texts/291/reading.txt) · [EN](texts/291/en.txt) · [digits](texts/291/cipher.txt) | 669 | 064 | 14/23 | The writer reports obtaining a visa and asks for a telegram about sending people on. The names and role of Riga are uncertain. |
| [347](texts/347/reading.txt) · [EN](texts/347/en.txt) · [digits](texts/347/cipher.txt) | 669 | 053 | 8/27 (decoded, not read) | A message for Jukov apparently advises sending someone with a passport. The refusal of responsibility and intervening words need restoration. |
| [289](texts/289/reading.txt) · [EN](texts/289/en.txt) · [digits](texts/289/cipher.txt) | 669, 9224 | 099 | 70/93 | A declaration objects to the attempted suspension of parliamentary work. The press reported a related text. |
| [290](texts/290/reading.txt) · [EN](texts/290/en.txt) · [digits](texts/290/cipher.txt) | 669, 9075 | 035 | 77/107 | The continuation of 289 concerns Levi’s pamphlet on the March Action and suppression of party debate. |
| [353](texts/353/reading.txt) · [EN](texts/353/en.txt) · [digits](texts/353/cipher.txt) | 669 | 009 | 72/96 | Radek reports duplicate newspapers and a lack of notice of three couriers. He asks for regular post and sealed packets. |
| [604](texts/604/reading.txt) · [EN](texts/604/en.txt) · [digits](texts/604/cipher.txt) | 669 | 031 | 17/20 | German ending only. Josef has arrived. The writer asks whether the delegation for Vienna has left. |
| [605](texts/605/reading.txt) · [EN](texts/605/en.txt) · [digits](texts/605/cipher.txt) | 669, 9178 | 031 | 67/93 | Instructions about Unger precede news for Koenen about dismissal by the Leuna works and staying at the congress. |
| [655](texts/655/reading.txt) · [EN](texts/655/en.txt) · [digits](texts/655/cipher.txt) | 6330 | 049 | 43/52 | The writer complains of unclear congress reports, asks about two delegates and requests manuscripts sooner. |
| [684](texts/684/reading.txt) · [EN](texts/684/en.txt) · [digits](texts/684/cipher.txt) | 669 | 048 | 25/43 | German ending only. The writer requests Youth Day material, congress news and two people for Berlin. |
| [723](texts/723/reading.txt) · [EN](texts/723/en.txt) · [digits](texts/723/cipher.txt) | 669, 9185 | 099 | 76/111 | Mail, film business, operating funds and a Swiss visitor. The sum in francs and the proposed journey are uncertain. |
| [202](texts/202/reading.txt) · [EN](texts/202/en.txt) · [digits](texts/202/cipher.txt) | 6275 | 091 | 26/59 | Brandler gives a report on the last action. A minority alleges that orders came from Moscow. The place and several names need repair. |
| [407](texts/407/reading.txt) · [EN](texts/407/en.txt) · [digits](texts/407/cipher.txt) | 6534 | 095 | 10/21 | A budget goes to Tomski. A payment decision is requested. The amount, currency and organization are uncertain. |
| [475](texts/475/reading.txt) · [EN](texts/475/en.txt) · [digits](texts/475/cipher.txt) | 669 | 003r | 33/74 | A French request to send a woman on without delay mentions Riga. A damaged German passage follows. |

[376](parallel/376/cipher.txt), a published Zetkin radiogram to Lenin, is supplied only as a check on the table. It is excluded from the 15 readings, word totals and whole-text validation. [Earlier work](PRIOR_ART.md) also describes a press parallel to 289–290, the unresolved May dates and the limits of the archive search.

## From the intercepted groups to the text

1. Read the five-digit fields including the opener. Running counters such as 00025 are outside this sequence. A question mark masks a digit. The two new page transcriptions retain the counters and line breaks separately. Apply the recorded edits from right to left. Field numbers start at 1 **including the opener**. D deletes at that field, I inserts after it, + gives the number of fields, and = introduces supplied digits. An unspecified insertion has five unknowns per field.
2. Set aside the opener. Take the middle digit from each of the next ten fields and remove the two whole fields immediately before the final field. Keep the final field. Remove the recorded number of fill digits from the right.
3. The ten extracted digits and two late fields give four five-digit indicators. For each quintet, decode the first two pairs through the [decimal rows](decimal.txt), numbered 0 through 9, and keep the last digit. In the index a and c are the early halves, e and b the late halves, before edits. Usually a and b are the order family, c and e the digit count. The late halves switch in 347. In 353 the first estimate is 309 and the second 009. Read the selected order and length separately from these observations.
4. For width w take each zero-based column c in [the listed order](orders.tsv). Place successive digits in positions c, c+w, c+2w and so on below the specified digit count. Read row by row in pairs. The pair files give both original field.digit locations, or an insertion label, and the table output. Re-emitting the columns must reproduce the trimmed stream. A dash reserves a Russian pair, 1–405 in 604 and 1–289 in 684. Complete transcriptions and pair addresses are given for both. The Latin reading begins at the next pair.
5. Read the [frozen grid](alphabet.txt) by tens and units from 00. A question mark in the literal output means one unknown pair, possibly several letters. No guess at the 20 remaining cells enters the key. Later proposals include 27 PH, 35 C, 51 AI, 56 X, 62 FI, 70 OU, 72 QU, 75 SU, 91 PE and 98 Y. Compare the same 98 in envo?ez and envo?er in 291 and 347. Some contexts conflict.

In the readings ⟨ ⟩ mark the clear envelope or the extent assigned to the other table. The headings normalize dates, direction and serials. The cipher body is unspaced. Word division, case and punctuation are editorial. German retains AE, OE and UE. French retains the unaccented spelling. Russian forwarding instructions in 291, 347 and 475 and continuation numbers appear in Latin script. The English gives their sense. The reports contain spelling slips and telegram conventions such as *zpt* for a comma and *Absatz* for a paragraph.

The source of each word is in its division file. A tilde separates the literal span from an editorial replacement. A leading question mark in the replacement gives [?guess], otherwise [repair]. An empty replacement gives […] and a bare gap counts as one word, extent unknown. A vertical bar consumes a transmitted stop omitted in the reading. A replacement can consume an empty span, as in the possible preposition before Welti in 723. English brackets may cover a phrase. Neither editorial guesses nor words depending on disputed readings of the handwriting count as literal. These estimates give **646 of 848 words** with **202 holes** in the 14 counted dispatches. No. 347 (8 of 27) is decoded, not read, and is not counted. The denominator includes all other Latin passages, even the last fragment of 475. It excludes duplicate receptions, clear matter and Russian prefixes. The two endings are partial readings of the same dispatches as in the Russian contribution.

## Key recovery and checks

**Key recovered from ciphertext-only.** The related Russian work gave the transposition structure and orders. The Russian text of 604 announces German. Direct use of the Russian alphabet and earlier multilingual fits had failed. Trying 19 11 26 11 24 06 as SOFORT with 11 O led to ANTWORT, FORT and FOLGT at the end of 723. The sequence 21 48 29 59 19 19 reads K–ON–G–RE–S–S in 605, 655 and 684. Repeated ABSATZ in 605 and contacts across the [nine development passages](development.tsv) allowed extension by hand. These include the earlier cut of 655 and the ciphertext of 376. The print parallel for 376 was located later.

### Substitution transfers

The split, then the 80 assignments, were sealed locally before applying the substitution to 649b, 731, 291 and 347. The SHA-256 of the LF grid is `73f9d967d77cd4911bbd863e52bc4e079c29c6656a639776a9e52020537bad89`. No public registry timestamp establishes that chronology. Earlier work had examined transpositions, distributions and some language fits. 347 shares a frame with 353. The reserve concerns only the new assignments. The expectation of German failed on 291 and 347. Both turn to French, and the previous Russian expectation for 347 also failed. The French test is retrospective.

The fixed German messages resolve 251 of 257 pairs. In 649b the complete date, *alle Delegierten nach Beendigung*, *Kongresses sofort* and *nur Paul Froelich da bleiben* are direct. In 731 the question from *bittet Nachricht* through *treffen kann* is literal. The executive committee wording is damaged.

The [control replay](controls.py) uses the [period corpora](books.json). Each comparison makes 9,999 draws. The token shuffle preserves ends, unknowns, punctuation, expansion lengths and exact adjacent repeat locations. A second version also matches both digit slots in their source fields. Two key shuffles exchange values of like length among used cells or across the full table. The reduced test masks every position in four-pair runs shared with development. Unknowns, stops and masks break four-letter windows. The score is mean conditional log probability of a letter after three others. Higher is better. The last column is the best of all four control sets.

| German transmission | Mask | Windows | Observed | Best shuffled |
|---|---|---:|---:|---:|
| 649b | full | 153 | −2.095 | −3.074 |
| 649b | 56 pairs omitted | 65 | −2.253 | −2.812 |
| 731 | full | 164 | −2.316 | −3.267 |
| 731 | 42 pairs omitted | 94 | −2.542 | −2.908 |

The [footer-trimmed results](controls-trim.tsv) and [replication of the review samples](controls.tsv) each give zero ties or exceedances in all 88 comparisons. These include the Polish copy, both languages on 291 and 347, and earlier and revised 202 and 407. Copies and later rechecks add no blind messages. A strong score in both languages cannot identify the language by itself. The stage that selected orders or repairs is outside this substitution test.

The German books are from 1916–1922 and the French sample follows the 1917–1920 review collection. The original development reference included an English book under a German filename and supplies no scores here. The review’s original extraction retained short portions of Gutenberg footers because it took two consecutive slices using offsets from the uncut file. [Stream counts and hashes](streams.txt) show both versions. The main test uses the fully trimmed version. Only counts are distributed. [Rebuild](period.py) from the listed UTF-8 Gutenberg texts, named pg followed by ID, underscore and de or fr, with a .txt extension. The script checks file hashes and language headers.

The [whole-text validation](validate.py) uses the repository validator with combined German and French counts on all 3,970 Latin pairs. It scores 3,782 alphabetic pairs, treating 203 unknowns, stops and dispatch boundaries as breaks. The score is −2.401 against a best of −4.548 for 200 shuffled keys and −3.626 for six shuffled refits (rerun 24 December 2026). This tests the shared table conditional on the recorded routes. Word coverage is lower because any doubtful word counts in full against the reading.

## Transcription doubts

Field numbers include the opener. Each transcription retains its uncertain figures. [The collation](collation.tsv) shows earlier figures, the first native pass where available, and editorial choices. No images are redistributed.

- 649b (M316-043-1199, second 649) and 644 (660/3 p. 14) - read: 73579 in both. Fields 8, 11, 12, 25, 26, 29 and 32 differ or are incomplete. The Polish [copy](texts/649b/644.txt) gives Komintern, Zentrale and deutscher but damages Delegation and Kongresses. It has short 6814 and 9371, and a counter resembling 00059. Positions of missing digits follow the American alignment. The first digit of 61976 at field 19 could be 0. The [separate decode](texts/649b/644-literal.txt) leaves the fixed US test unchanged. Checked: image, decode, transcription.
- 202 (660/3 pp. 109–110) - read: 86240, with a clear 9 April header to Chicherin and Kopp at the end. The evidence includes both native images extracted by pdfimages, the [first pass](texts/202/page-lines.txt), [earlier copy](texts/202/earlier.txt) and decode. The page break is after the ninth cipher line. The mark resembling 00700 is in the 100 counter position. Short rising strokes can be 1 or 7. The late 31900 19881 supports 580 and 091. The early indicators disagree. Readings of 1 at fields 11, 27, 22, 43, 23 and 35 depend on context. Both occurrences of Aktion, Korreferat, erfolgte and folgt stay bracketed. The overstrike at 29 and the third digit at 59 remain troublesome. The earlier 38 open pairs fall to 15. This is an editorial pass with the text in view. Checked: image, decode, transcription.
- 407 (660/5 pp. 3–4) - read: relay 274, 20 May, 60842, signed Lutowinoff. Checked both native images, [page lines](texts/407/page-lines.txt) and decode. The page changes after four cipher lines. The first field after the opener is only 9797 and is fully masked. The dotted fields before 1997, between 02 and 91 and after 0166 stay unknown at those places. On p. 4 the first stroke of 01172 looks like a crossed zero. This reduces nine unknown pairs to eight but does not settle the currency. Checked: image, decode, transcription.
- 289 and 290 (663/2 p. 61 and 660/4 pp. 30–31) - read: 31578 on 289, including the mixed final digit, on both copies. The first 14 fields match. The US day is incomplete. The Polish date is 23 April. The upper message on the same sheet is another 290 with 19357. The initial number in 290 spells out 289 across the order change from 099 to 035. Do not fill names from the newspaper. Checked: image, decode, transcription.
- 347 and 353 (M316-044-0493) - read: the repeated 347 is dated 16 July and 353 the 17th. Checked the film and two distinct decodes. 291 on the next frame has service 4746/S and date 29 July. Identities in the French texts remain uncertain. Checked: image, decode.
- 605 (M316-043-1094 and 660/1 p. 31) - read: US 601, dated 4 July, Polish 605 with reception 7 July. Checked the sequences beginning 13597 28674 and ending 45090 15401 02510. The intervals after counters 75 and 125 are long. D88 and D137 omit 10011 and 150??. Both are fitted choices. Checked: image, decode, transcription.
- 655 (660/2 p. 8) - read: 13957, against catalogue 13997. Native image and decode support separating fields 76 and 77, but 107–108 are overstruck. The two omissions D97 D111 account for surplus fields. The first ties with D96 in 57632 57630. At the line break 62169 precedes 61269. The placement is uncertain. Checked: image, decode, transcription.
- 604 and 684 (M316-043-1095 and 044-0191) - read: switch after pairs 405 and 289 respectively. Checked against the Russian text and the film. In 684 one group before counter 25 is missing. Its position after field 22 was fitted. The partial groups 260?? and 70?44 and three missing groups after 45562 remain marked. Checked: image, decode.
- 723 (M316-044-0499 and 660/2 pp. 74–76) - read: Polish relay 26 has a short serial resembling 73. The first 15 corresponding groups and the supplies after 62269 and before 21754 link it to 723. The Polish copy supplies 15369 and the run 63806 ?9403 84373 46782 92669 11488. The four missing groups after field 83 are fitted. A six-group echo starts at field 140. Checked: image, decode, transcription.
- 475 (M316-042-1271) - read: remove the second 71499 41746 06047 34039 and allow four missing groups near the end. Both indicators give 003 and 650. The gap after original field 132 was selected by fitting. An initial order from Russian 528 gave French fragments. Exchanging column labels 17 and 23, then 1 and 0 gives 003r in both. A further 25/24 exchange improves the French score but harms 528. This was a joint choice. The name, location of the gap and German close remain uncertain. Checked: image, decode.

## Remaining gaps

- Unassigned pairs across the Latin table - blocker: no-key-material; Twenty values lack a secure assignment. The French endings and proper names are especially sensitive to short groups.
- Damaged groups and names - blocker: illegible; Missing strokes, overstrikes and inconsistent copies obscure 202, 407, 655 and 649b. The amounts in 407 and 723 are provisional.
- 475, 605, 684 and 723 - blocker: illegible; Missing or surplus fields leave competing placements. No parallel fixes the four-group gap in 475 or its last words.

## Escalation

- [x] siblings — compared receptions by successive groups across CAW 660, 663 and NARA M316, including both serials of the July congress message.
- [x] clear-pages — checked neighbouring material, the CAW 631 solved books and the coverage of 632 translations. No Latin key or parallel clear copy identified there.
- [x] known-keys — applied the Russian table to the same traffic, including 347. It failed to supply these readings.
- [x] print — identified the published Zetkin radiogram and the press parallel. See [earlier work](PRIOR_ART.md) for unchecked collections.
- [x] key-rebuild — used the recurrent congress, telegram and paragraph formulas to extend the key. Compared later French proposals across the other contexts and left ambiguous values unassigned.
- [x] retry — re-extracted the cursive sheets, revisited surplus fields and tested the substitution against both period samples.

## Reproduction and credit

From the repository root, with Python 3.10+ and NumPy, run

```
python targets/swet1921_latin/replay.py
python docs/_replay.py swet1921_latin --check
python targets/swet1921_latin/controls.py
python targets/swet1921_latin/controls.py --trim
python targets/swet1921_latin/validate.py
```

The replay verifies every divided source span, reading, pair trace, count and checksum. The shared comparer masks the exact span of a restoration. It groups some gaps and separates open codes. Its word denominator differs from the profile. Checksums protect the English files but cannot test an interpretation.

Credit Craig Vander Galien for the decipherment. Daniel Bourdeau and the catalogue contributors identified the intercepts. Thanks to the Polish intercept staff, CAW-WBH, the Internet Archive and NARA for the sources and to Project Gutenberg and the [authors and editors](books.json) of the reference texts.

AI disclosure. OpenAI Codex recovered the key, transcribed and read the messages, prepared the translations and packaged the tests. Google Gemini independently re-decoded the messages and reviewed the sources, method and controls. These model reviews were internal. The final editorial readings of 202 and 407 postdate that review.

Human review: Craig Vander Galien reviewed this reading.

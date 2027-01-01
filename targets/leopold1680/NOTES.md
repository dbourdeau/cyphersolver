# leopold1680: Emperor Leopold I to Charles II of Spain, Prague, 14 April 1680 (catalogue 1599)

**Outcome (16 Dec 2026): read in part, open avenues. A key for about 94 percent of the groups (a syllabary with homophones and a separate unbarred series) was proposed by prinz-ai with GPT-6.3 Astra (issue #2501), from this project's transcription; the reading is continuous seventeenth-century Spanish. Nine unbarred word codes (seven guessed from context, two open), four silent signs and three cancellations are conjectural or inferred; three transcription doubts (181, 104, 120) are unresolved; the others were settled on the BNE image on 23 Dec 2026 (last section). Earlier outcome (4 Nov 2026): not solved; transcribed, one control failed.**

Status: read in part, open avenues (95 of 107 word slots, 88.8%, since the blind re-reading of 23 Dec 2026, last section; 94 of 107 before it) (16 Dec 2026). Was "attempted, open"; page docs/leopold1680.html rewritten 16 Dec 2026 (claims review owed).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source

Madrid, BNE, RES/261/58, "Carta cifrada del Emperador Leopoldo I a Carlos II de España. Praga, 14 abril 1680".
- BNE Digital viewer: https://bnedigital.bne.es/bd/es/viewer?id=29736cc9-91f0-4f84-b38e-93bb5f93f932 (10 pages,
  CC BY 4.0). Page 5 is the letter, 6 its verso, 7-8 seal and address panels, the rest blank.
- Card: https://bnedigital.bne.es/bd/es/card?id=29736cc9-91f0-4f84-b38e-93bb5f93f932
- Images are kept in `img/` (git-ignored). BNE Digital opened in Chrome without a Cloudflare challenge on 4 Nov 2026;
  a single page is fetched as `/bd/es/pdf?id=<id>&page=5` from inside the viewer session.

## The document

An autograph letter by Leopold I, in Spanish, to the young Charles II, written from Prague (where the court had gone
from the plague in Vienna). Clear opening: "Ser.mo [Rey?] ... He recibido la carta de V. Magd. de 8 de febrero y
holgado de veer en ella"; then about 20 lines of number groups; clear closing: "Guarde Dios a V. Magd. como deseo.
Praga 14 de Abril. Buen tío y hermano de V. Magd. Leopoldo." (The year is not written in the closing; 1680
comes from the BNE title. Checked on the image 7 Dec 2026.) No interlinear decipherment, no margin gloss, no
key sheet, no claro on any of the 10 pages.

## The cipher

`transcription.txt`: 250 number groups in 20 lines, 86 distinct tokens (85 distinct values) by `_check_profile.py
--measure`. Values run from 10 to 224 and fall in blocks (10-17, 30-67, 72-105, 108-154, then 181, 202, 224 alone);
none in the 20s. The commonest are 39 (13), 50 (11), 62 (9), 123 (9), 30 (8), 114 (8). The pair 62 39 occurs six
times, 59 129 104 twice. IoC 0.0165, 35 values appear once. Leopold writes 1 as `i` in the hundreds (i23 = 123).

Most groups carry a long pen-stroke through them. The original full-page notes reported gaps at all four instances of 224 and at several other numbers. Two of those four 224 gaps can be independently checked in the saved crops. The transcription of visible stroke states is in [strokes.txt](strokes.txt). The purpose of the stroke remains open.

Spanish-language cipher letters of this period from the imperial court use numeric ciphers (Auer, Tomokiyo
habsburg.htm), but no table is held, so letter, syllable and nomenclator structure are all still possible.

## Prior art

Nothing found (4 Nov 2026): known.py and the DECODE ledgers; Tomokiyo habsburg.htm (Leopold I used cipher
personally, Auer p. 158; no decipherment of any letter to Charles II); SNAC mirror of the BNE title; web searches in
English, Spanish and German. A Huntington record that surfaced in the vetting search was not opened.

## What was tried

- **Letter-level homophonic annealing** (`solve_homophonic.py`, es-golden-age-nospace order 5): on the letter, six
  restarts give pseudo-Spanish at -488.6. On two controls (own Spanish text, 250 letters, random 81-82-symbol
  homophonic key) the same code gets 4-22% of letters and scores -487 to -540 against a true plaintext at about
  -380, so the search does not reach the answer at this size. The output on the letter is not evidence of anything.

## Transcription doubts

Checked 7 Dec 2026 on the 1654-px scan, enlarged, and against the decode of 16 Dec 2026 (`key.tsv`, `decode.py`); all five stay marked.
- 181? (line 6, group 4) - read: 181; checked: image, decode; heavy stroke through the group, 181 or 111 possible; the key has no value for 181 and treats the group as cancelled (x); unresolved
- 45 (line 11, last group) - read: 45; checked: image (two blind copies, 23 Dec 2026), decode, independent transcription (full_page.tsv); read 75? before, struck through at the line end; the only group of its value, O in MIO, so key.tsv follows the sign
- 46 (line 14, group 6) - read: 46; checked: image (two blind copies, 23 Dec 2026), decode, independent transcription (full_page.tsv); read 45? before; the only group of its value, Q in QUIEN, so key.tsv follows the sign
- 104? (line 15, group 3) - read: 104; checked: image, decode; overwritten by the stroke; the key treats the group as cancelled (x); the blind copies of 23 Dec 2026 give 141 and 101, so the word around it (semeiante) is counted a hole; unresolved
- 120? (line 19, group 2) - read: 120; checked: image, decode; the middle figure is blotted; 120 = RI fits CONCURIR; unresolved
- 43 (line 17, group 11, position 214) - read: 43; checked: image (two full-page model passes, fauxnatty; two blind copies and a person, 23 Dec 2026), decode, independent transcription (full_page.tsv; hammarlind's reading, issue #2686, kept 13); read 13 before; 43 = R gives YR
- 123 (line 13, group 14, position 162) - read: 123; checked: image (two blind copies and a person, 23 Dec 2026), decode; copy A and the person 123, copy B, full_page.tsv and the earlier transcription 128; 123 = RE gives NEGOCIARE
- 104 (line 18, group 3) - read: 104; checked: image (two blind copies and a person, 23 Dec 2026), decode; copy A and the person 104, copy B 124; unchanged

### Full-page comparison, 14 December 2026

Please check **17.11 (group 214).** Both passes favor `43` where [transcription.txt](transcription.txt)
has `13`. A faint diagonal meets a short lower bar. Compare the dotted `13` at 17.7 and the
`43` at 11.10 and 15.11 on [BNE RES/261/58, scan 5][leopold-scan5]. This is the only
unflagged group where both passes agree on a different number. Keep both possibilities open.

fauxnatty used OpenAI Codex and Python to compare two separate runs of the same AI model.
Each run saw the page and enlargements without the project transcription or the other run's
answers. Both can make the same error. [full_page.tsv](full_page.tsv) records their first
choices in page order. Count lines and groups from 1, beginning at `224` after the Spanish
opening. The two runs agree on 246 of 250 numbers. No decipherment is available to resolve
the remaining doubts.

| Line.group | Project | A | B | What to check on the enlarged page |
|---|---|---|---|---|
| 1.2 | 108 | 108 | 109 | The last loop has a narrow waist and no long tail. 100 is also possible. |
| 3.5 | 100 | 108 | 100 | The final oval narrows at the crossing. |
| 6.4 | 181? | 181 | 181 | Two bars obscure the middle digit. Compare 111 and 101. |
| 11.14 | 75? | 45 | 45 | A short lower bar favors 4. The upper loop also allows 95. |
| 14.6 | 45? | 46 | 46 | A faint rising arc favors 6. Compare the end of 146 at 13.1. |
| 15.3 | 104? | 141 | 141 | Two high dots favor 141. Overwriting also allows 14, 101 or 144. |
| 16.13 | 102 | 152 | 102 | Ink loss interrupts the middle loop. 112 and 172 remain possible. |
| **17.11** | **13** | **43** | **43** | Compare the first digit with 17.7 on the same line. |
| 18.3 | 104 | 124 | 104 | Both an oval and a foot survive. The repeated `59 129 104` depends on this digit. |
| 19.2 | 120? | 120 | 120 | A long base favors 2, though the ink could cover a 0. |

Other doubts where both runs kept the project number include 10.12 (17 or 77, a raised dot),
13.1 (146 or 140, a faint arc), 13.14 (128 or 123, two apparent loops), 14.10 (101 or 191,
no clear tail) and 19.10 (14, 141 or 74, an undotted first digit and a possible final stroke).

Both passes agree on all 250 stroke labels using the [strokes.txt](strokes.txt) convention.
There are 237 crossed groups (`x`), 12 uncrossed (`.`) and one uncertain (`?`). The apparent
double bars at 6.4, 15.3 and 19.10 each count as one crossed group. At **20.5** the bars of
the two fours in `44` meet. A separate crossing cannot be distinguished, so the earlier
`.` becomes `?` in this comparison only.

Of 74 definite crop readings, 73 agree and one becomes uncertain. The full page supplies
176 more definite labels (163 positions outside the crops and 13 previously marked `?`),
bringing the total to 249. All four `224` groups lack a crossing, as previously reported.
Both numbers are crossed at **all six** occurrences of the previously identified `62 39`
pair, starting at 2.5, 15.12, 16.7, 17.13, 18.5 and 18.13. The function of the strokes is open.

Run `python3 targets/leopold1680/check_full_page.py` from the repository root to compare
the [two passes](full_page.tsv) with both existing files. The [script](check_full_page.py)
checks alignment and counts. It cannot decide which digit was written.

[leopold-scan5]: https://bnedigital.bne.es/bd/es/viewer?id=29736cc9-91f0-4f84-b38e-93bb5f93f932&page=5

## Remaining gaps

- Unbarred word codes 36 (line 2.4), 44, 48, 72, 119, 139, 150, 154, 202: nine distinct expansions are conjecture from context or open (72 and 154 have no value). Blocker: no-key-material (no nomenclator sheet; [three candidate sheets and places to seek copies](key_search.md)).
- The unbarred 224, four times: treated as silent; function unknown. Blocker: no-key-material.
- Three cancellations (181? line 6.4, 104? line 15.3, 14 line 19.10), and the open 83 and 120? (one use each): 15.3 was re-read on the BNE image on 23 Dec 2026 and stays unsettled. Blocker: no-key-material (83, 120), illegible (15.3).

## Escalation

The November leads record the starting position; the [December checks](key_search.md) and the key of 16 Dec 2026 update them.

- [x] siblings: none known. RES/261/73 (lead 1600, not catalogue 1600) is a different item in the same BNE series: a cipher letter of Diego Hurtado de Mendoza to Cardinal Granvelle from Rome, a century earlier, so not a sibling; the candidate Vienna sheets R1673, R1687 and R1688 (DECODE) have not been compared with the proposed key. mikaelhammarlind-spec (issue #2686, 13 Dec 2026) applied R1688 (f. 29), the only one with a DECODE transcription, unchanged to the 250 groups: by his count it covers 62 groups and 15 of the 85 values (50, 62, 114, 123 and 224 absent) and gives isolated German word codes, so it is not this letter's key in direct use; the transcription is behind the DECODE login and was not rechecked here. The public DECODE records (read 18 Dec 2026) date all three sheets 1650-1699 with no author, and R1687 and R1688 each call themselves a copy of the other; his 1599-1609 / Archduke Leopold V dating is not on the public view. R1673 and R1687 stay untested.
- [x] clear-pages: the clear opening and closing of the letter itself carry the only plaintext ("Guarde Dios ..." fixes 37 = G, 126 = AR and supports 44); no other page of RES/261/58 is a decipherment.
- [x] known-keys: the 1664 Grana excerpt, the Spanish general codes Cg.51/52, the Dörffler and Charles XI keys and the Balbases margins were tested and fail (11-12 Dec 2026, key_search.md, check_candidates.py); the Reichskanzlei tables of 1668 are untested (no table online).
- [x] print: Tomokiyo habsburg.htm, the DECODE ledgers and web searches found no decipherment (4 Nov 2026); Auer's chapter and the Spain chapter (Kryptologie im fruehneuzeitlichen Europa) were not seen.
- [x] key-rebuild: a key for the letter, syllable and homophone series was proposed by prinz-ai with GPT-6.3 Astra (16 Dec 2026, issue #2501); what remains is the nomenclator series (nine codes) and the function of 224, for which a nomenclator sheet of the imperial court or a second letter in the same cipher (OeStA Spanien, AHN Estado) would be needed.
- [x] retry: the five transcription doubts, position 214 and the three cancellations were re-read blind on the BNE image on 23 Dec 2026 (last section): 11.14, 14.6, 13.14 and 17.11 changed, 6.4, 19.2 and 19.10 copied again as they stood, 15.3 open.

## 16 Dec 2026: the key of prinz-ai (issue #2501)

`prinz-ai` (credit asked: "prinz and GPT-6.3 Astra"; OpenAI ChatGPT / Codex, Python, PyTorch, NumPy, a C++ search program) sent a
working key and a reading of the whole letter. It uses this project's `transcription.txt`, stroke observations and notes, and says so.
Files: `key.tsv` (75 numbers), `decode.py` (regenerates the interlinear), `reading.md` (Spanish and English).

- **Key.** Syllable blocks CV: 59-63 = CI CU CE CO CA, 89-93 = MA MO MI ME MU, 100-104 = TA TI TU TE TO, 10-17 PE PA PU SI SA SE SU,
  55-58 VA VE VI, 73 FE, 84-87 LI LA LO ..., plus letters 30 A, 36 E, 37 G, 39 N, 40 I, 42 P, 43 R, 45 Q, 50 S, 51 U, 52 Y, 53 A.
  Several numbers share a value (30 and 53 A, 36 and 153 E, 64, 147, 148 DE, 123 and 128 RE, 145 and 146 QUE): homophones. A single
  horizontal stroke normally marks a letter or syllable; an unbarred number is a separate entry (the unbarred 36 at line 2, group 4).
- **Reproduced.** `decode.py` applied to `transcription.txt` reproduces the 20 interlinear rows of the issue exactly (PR review, an AI
  agent, 16 Dec 2026). The text reads, for example, "Estimare mucho si ... encargara a su [embajador] en Venecia de dar parte al mio
  que reside en la misma villa ..." and ends with "Guarde Dios a V. Magd. ... Buen tio y hermano ... Leopoldo": continuous
  diplomatic Spanish (support: the statistical test, not fluency; a key fitted to shuffled text scores -2.10 against -1.91).
- **Measured.** 236 of 250 groups carry a key value (94.4 percent, by our count from `key.tsv`); 85 distinct numbers. The 14 unkeyed
  groups: 224 four times (treated as silent, function unclear; one falls inside INTENTO), the unbarred 36 at line 2, group 4 (decode.py override [36]), and 154, 181, 72, 202, 48, 119, 150, 139, 44
  once each. Nine unbarred word codes: seven are expanded only from context and marked ? by the submitter (cuidado, Dios, embajador, materia,
  noticia, orden, V. Magd.), 72 and 154 are left open. 44 = Dios is supported by the clear "Guarde Dios" that follows. Three groups
  (181? line 6.4, 104? line 15.3, 14 line 19.10) are treated as cancelled because of apparent double strokes, to make the text fit; a
  43 (R) is proposed for the 13 at line 17, group 11 (position 214). The submitter's own count: 230 of 250 groups with a proposed unit outside four
  disputed positions (28, 162, 214, 233); 94 of 107 word slots with no word-code gap or disputed unit (88 percent). Not recounted by us.
  By the README read bar (95 percent, no guesses) this is not yet "read"; by the open-avenues tier it is "read in part".
- **How the key was reached.** The submitter chose "from plaintext beside the ciphertext" on the form: that is exact for 37 = G, 126 = AR
  and 44 in the closing; most of the key came from the structure of the syllable blocks and Spanish language statistics. We record
  "key recovered based on adjacent plaintext" (the form's choice, the conservative one); a stricter reading would be ciphertext-only
  with a crib. Daniel Bourdeau decides.
- **Doubts carried over.** The reading builds on our transcription with its five doubtful places (181?, 75?, 45?, 104?, 120?) and the
  proposed change at position 214. None has been looked at again on the BNE image (viewer page 5, CC BY 4.0). The submitter's
  "full-page reproduction" is a twimg URL: not used here; the BNE page is the source.
- **Overtaken.** The December checks and `solve_homophonic.py` (a key is needed first) are not wrong, but the key is now proposed. The
  stroke observations of `strokes.txt` cover lines 1-6, 20 and three groups of line 19 by hand; `full_page.tsv` (fauxnatty, PR #2407, 14 Dec 2026) adds
  stroke labels for all 250 groups from two model runs that agree (237 crossed, 12 uncrossed, 1 uncertain), so the claim that unbarred numbers are separate
  entries is checked by hand only for 36 (line 2, group 4, against the barred 36 elsewhere) and not yet against the 12 uncrossed groups of the full-page labels.

## Files

`transcription.txt`, `key.tsv`, `decode.py`, `reading.md`, `profile.json`, `WORKLOG.md`, `solve_homophonic.py`, `check_candidates.py` and `key_search.md` (11 Dec 2026, PR #1783), `img/` (images, git-ignored).
Catalogue 1599 and the DECODE queue (skip: no record) were updated the same day. `validation.tsv` is the reading aligned with the key; `python docs/_validate.py leopold1680 --write` gave a pass on 16 Dec 2026 (-1.91 per letter against -3.29 for random keys, best fit on shuffled text -2.10), and again on 23 Dec 2026 on the corrected text (236 tokens: -1.93 against -3.27, best fit on shuffled text -2.10). No replay.py yet.

## 11 Dec 2026 — the 1664 Grana excerpt, two Spanish general codes and the Vienna key collection

Cg.52 starts at 100. The letter contains 160 certain groups below 100, ruling out direct use of that general code. The 1664 Grana excerpt gives *F G CA* and *I F CA MA* on certain digit runs, both absent in two Spanish comparison texts. No reading is proposed from it or from the isolated Cg.51 title. [Key comparisons and source references](key_search.md) · [Reproduce the counts](check_candidates.py)

Láng locates Leopold I's key collection in Kt. 16, fasc. 23. Three DECODE sheets (R1673, R1687, R1688) have variable-length, digits-only descriptions in both relevant fields. The assignments remain untested. The source note identifies a same-year letter from Charles to Leopold, both directions of the 1680 Grana correspondence, and where royal letters were copied for the Spanish Council of State. No clear copy of this letter has been found.

## Repeated pairs within the written lines

`python targets/leopold1680/check_pairs.py` finds six occurrences
of **62 39**, counting only adjacent certain groups on the same
written line. Every other pair occurs at most twice. The reverse
pair **39 62** never occurs in the same-line tally. All six left
neighbors differ, as do all four visible same-line right neighbors.
The pair ends two written lines and occurs within four others.
On the published opening crop, the first instance at line 2,
positions 5–6, lies under the crossing stroke like the adjacent
groups. That instance has no visible line break or gap in the stroke
to identify it as a separator.
[Opening crop](../../docs/leopold1680_lines.jpg)

In 10,000 seeded trials, the script shuffles certain groups within
each written line, keeping the line's inventory and all uncertain
positions fixed. No shuffle produced six occurrences of any pair.
This controls for the commonness of 62 and 39 and for selecting the
most frequent pair after looking at the data. The comparison
supports a recurring sequence worth testing against candidate keys.
It leaves open whether the sequence encodes letters, syllables,
words or another cipher function.

## 12 Dec 2026 — a number with both ink treatments

The published opening and closing crops show that the stroke
treatment can vary for the same number. Coordinates below are
one-based line and group numbers from `transcription.txt`.

| Number | Position | Stroke visible on the number |
| --- | --- | --- |
| 224 | 1.1, 3.8 | No |
| 36 | 2.4 | No |
| 62 39 | 2.5–6 | Yes on both |
| 154 | 3.11 | No |
| 36 | 5.13 | Yes |
| 44 | 20.5 | No |

In line 2 the stroke stops before **36** and resumes across
**62**, then also crosses **39**. The other **36** visible in
the opening crop has the same digits and is crossed by a
stroke at the end of line 5. The last **44** is followed by a
period and the clear closing. These observations rule out
assigning a fixed stroke class to each number. A convention
marking individual occurrences is still possible. Keep both
occurrences of **36** in the transcription pending evidence
for the purpose of the stroke.
[Opening crop](../../docs/leopold1680_lines.jpg)
· [Closing crop](../../docs/leopold1680_close.jpg)

For visual replay, on the 1100 × 404 opening image use the
rectangle (45, 120)–(1070, 235) for lines 2–3 and
(575, 270)–(1097, 347) for the crossed **36** in line 5.
The other occurrences of **36** are at 13.7 and 17.8, beyond
these crops. The full viewer returned HTTP 403 on this pass.

## 12 Dec 2026 — do the number ranges alternate?

The observed ranges 10–17, 30–67, 72–105, and 108–154 contain
22, 104, 54, and 60 certain groups respectively. The five groups
above 154 form a final bin. For each ordered pair of ranges,
`check_pairs.py` compares the observed adjacent count with its
expectation under shuffling within the written lines. The
expectation is computed from each line's counts by sampling two
different positions without replacement. Uncertain groups stay
in place and interrupt adjacency.

The summed squared discrepancy, weighting each cell by the
inverse of its expectation, is **14.911**. In the same set of
10,000 shuffles used for the repeated-pair check, **4,301** give
a discrepancy at least that large. The unusually frequent exact
pair **62 39** sits entirely inside the 30–67 range. At the
coarser level the range transitions show no clear departure
from the line-preserving control. This test cannot distinguish
different cipher functions whose codes occur in similar contexts,
and the rare highest bin has little evidence.

## 12 Dec 2026 — where the repeated sequences begin

The six **62 39** occurrences start at folio positions
**9, 188, 197, 216, 222, and 230**. A fixed division into
two-number units, starting at either of the first two groups,
would split at least two of the occurrences. Counting afresh
at each written line gives five odd starts and one even start,
at line 15, group 12. Thus a uniform division into pairs
cannot make all six occurrences one unit, whether aligned
to the folio or restarted at each line. This test retains
every written group, including uncertain readings. It leaves
variable-length units, intervening nulls and sequences that
cross a cipher boundary open.

With line endings joined, **59 129 104** is the only repeated
certain triple, beginning at folio groups **218 and 227**
(both on line 18). Its following groups are **52** and **62**.
It also has different left contexts, since the first instance
follows **39** across the line break and the second follows
**30** within the line. So the transcription shows two
distinct recurring fragments but no exact recurring run of
four or more certain groups. This limits the amount of
unchanged material a candidate key can use as a repeated
phrase. Run `python targets/leopold1680/check_pairs.py`.

## 12 Dec 2026 — repeated groups in contemporary comparison letters

Run `python targets/leopold1680/compare_period_samples.py`.
It compares 250 written groups at a time. Uncertain groups
occupy a position but do not contribute to a count of
certain values, pairs or triples. The Balbases windows stay
within a letter's transcribed cipher stream, and the Charles
XI windows stay within a continuous cipher passage. The
numbers in each column give the minimum and maximum across
the overlapping windows.

| Cipher | Overlapping windows | Distinct certain groups | Largest count of any pair | Largest count of any triple |
| --- | ---: | ---: | ---: | ---: |
| Leopold, Prague 1680 | 1 | 81 | 6 | 2 |
| Balbases–Fuenmayor, Spanish, 1677–78 | 4,767 across 13 letters | 65–105 | 2–7 | 1–3 |
| Charles XI, Latin, 1677 | 68 in one passage | 112–120 | 4–5 | 2 |

The mixed-sign Balbases syllabic cipher has a pair occurring
six or more times in **314 windows across three letters**.
Leopold's repetition is exceptional under a shuffle of his
own groups, but it is within the range of exact repetition
in that historical comparison. The windows overlap, and
the two samples differ in key, language or document type.
These counts demonstrate that such a repeat can occur in
period diplomatic cipher. They leave open whether **62 39**
is a word, a recurrent sequence of syllables or a different
cipher function.
[Balbases cipher](../balbases1677/NOTES.md)
· [Charles XI full power](../charles1677/NOTES.md)

### What the six-repeat pairs encode in Balbases

The replay now lists the three exact pairs that reach six
occurrences in at least one Balbases window, along with their
key values and contexts. The contemporary margins of R995
and R987 give checks on how the same cipher groups combine.

| Balbases pair | Reconstructed values | Context checked against a margin |
| --- | --- | --- |
| 58 28 | *lo* + *s* | In R995, groups 37–38 finish *recelos*, and groups 50–51 form the whole word *los* before *Duques*. |
| 28 46 | *s* + *de* | In R995, groups 284–285 cross the word boundary in *Embaxres del*. The next cipher group supplies the *l* of *del*. |
| 13 8 | blank entry + *l* | In R987, groups 345–346 occur between *novedad* and *haver*. The contemporary margin has *el haver* and the preceding alignment does not by itself tell us how to interpret the blank entry. |

A pair as frequent as Leopold's **62 39** can thus occur
inside a word, stand as a word, or cross a word boundary.
Even occurrences of the same pair can differ in segmentation,
as R995 shows. A Prague reading that requires a word break
at every instance of **62 39** would need independent support.
[Balbases R995 margin](../balbases1677/read/R995.txt)
· [Balbases R987 margin](../balbases1677/read/R987.txt)

### 2026-12-12 — Stroke transcription from the published crops

[strokes.txt](strokes.txt) records the visible horizontal strokes against
the numeric transcription for lines 1–6 and 20. Of the 73 groups on
those lines, 66 show a crossing, five show no crossing and two are
uncertain near the right end of line 6. The visible gaps occur at
1.1 (224), 2.4 (36), 3.8 (224), 3.11 (154) and 20.5 (44).
The numeric uncertainty at 6.4 is independent of the visible crossing.
Line 19 is cropped through its upper edge, and lines 7–18 are outside
both published crops. The full page remains needed to compare the markings
at the six occurrences of 62 39.
[Opening crop](../../docs/leopold1680_lines.jpg) ·
[Closing crop](../../docs/leopold1680_close.jpg)

### 2026-12-12 — The repeated pair in Dörffler's correspondence

The Dörffler key assigns 62 to *w* and 39 to *z*. In the seven
published Dörffler transcriptions, the two numbers occur three
times each and never together as 62 39. This adds a direct
comparison to the earlier key-coverage test. Prague uses the
pair six times. Dörffler's own 18 June 1683 passage has another
pair, 33 16, six times, so a frequent pair also occurs in a
document whose key is known. The comparison gives no reading
for Prague's pair.

Run `python targets/leopold1680/compare_period_samples.py` from the
repository root. The Dörffler counts join consecutive cipher
lines and break at clear passages, clipped groups and page
separators. [Dörffler correspondence and key](../dorffler1682/NOTES.md)

### Treating the crossed groups as nulls

On the opening crop, 62 of 68 groups have a visible crossing.
Taking every crossing as a null would leave four unmarked
groups and two uncertain groups, with a run of 36 consecutive
groups omitted across line wraps. In the 14 Balbases letters,
the share of groups explicitly listed as null in the key
ranges from 27/1216 to 27/354. The longest run of listed nulls
is four. Unassigned groups interrupt runs in this comparison.

This is a comparison with one reconstructed contemporary key.
It makes the all-crossed-null interpretation a poor fit to that
example. The Vienna R1686 rule specifies a line below a group
for a null. The Prague marks visibly cross the digits. The
comparison leaves the meaning of those crossings open.

Run `python targets/leopold1680/compare_period_samples.py`.
[Balbases validation table](../balbases1677/validation.tsv) ·
[Vienna instructions, pp. 422–423](https://uu.diva-portal.org/smash/get/diva2%3A1997149/FULLTEXT01.pdf#page=8)

### Where 62 and 39 occur outside the repeated pair

The six written occurrences of **62 39** account for six
of the nine occurrences of 62 and six of the thirteen
occurrences of 39. Joining ordinary line ends adds **62 15**
at the transition from line 2 to line 3. The other two
successors of 62 outside the repeat are 90 and 93. Across
all nine occurrences, every predecessor of 62 differs.
The number 39 also occurs after 100, 122, 57, 86, 138 and
twice after 103. Thus the two numbers each occur outside
the pairing in varied settings. A key that treats the
pair as one unit would still need to explain their other
uses. The counts concern numeral groups, and the repeated
pair remains unread.

Replay from the target directory.

~~~python
from collections import Counter
from pathlib import Path
from check_pairs import pairs

lines = [line.partition(":")[2].split()
         for line in Path("transcription.txt").read_text().splitlines()
         if line[:1].isdigit()]
for label, sample in (("physical", lines), ("joined", [sum(lines, [])])):
    counts = pairs(sample)
    print(label)
    for value in ("62", "39"):
        before = Counter({a: n for (a, b), n in counts.items() if b == value})
        after = Counter({b: n for (a, b), n in counts.items() if a == value})
        print(value, before, after)
~~~

### Sensitivity of the most frequent pair to doubtful digits

Treating each of the five doubtful groups as a wildcard
gives an upper bound for how often any ordered pair can
occur. Count every edge that could match the pair, even
if two overlapping edges would require different readings
of the same doubtful group. The bound is six for **62 39**,
all from certain positions. Every other pair can occur at
most three times, both within the physical lines and with
their ends joined. The frequency lead therefore survives
any readings of the five doubtful groups as single numerals.

The separate absence of the reverse pair is less secure.
Line 15, groups 2–3, reads **39 104?**. If the second
group were 62, the reverse pair would occur once.
The current image reading favors 104 and no alternative
62 has been established there. The bounds do not cover
changes to group boundaries or a revised reading of a
currently unmarked position.

Replay from the target directory.

~~~python
from itertools import product
from pathlib import Path

lines = [line.partition(":")[2].split()
         for line in Path("transcription.txt").read_text().splitlines()
         if line[:1].isdigit()]
values = sorted({group.rstrip("?") for line in lines for group in line} | {"new"})
for label, sample in (("physical", lines), ("joined", [sum(lines, [])])):
    edges = [(a, b) for line in sample for a, b in zip(line, line[1:])]
    bounds = {
        (a, b): sum((x == a or x.endswith("?")) and (y == b or y.endswith("?"))
                    for x, y in edges)
        for a, b in product(values, repeat=2)
    }
    print(label, bounds["62", "39"], bounds["39", "62"],
          max(n for pair, n in bounds.items() if pair != ("62", "39")))
~~~

Here `new` represents any numeral absent from the written
inventory. The edge bound does not distinguish different
unseen numerals because none can match a certain group.

### Bounds on longer repeats with doubtful digits

Allow every question-marked group to match any one
numeral. Pairs of windows can then be compared without
settling those readings. Within written lines there
are two compatible pairs of three-group windows.
One is the established **59 129 104** on line 18.
The other would require reading **181?** as 43 and
**120?** as 55. The existing image notes offer no
support for either substitution.

Joining lines adds two candidate matches. They
share a start at folio group 178, which contains
**39 104? 103**. One requires reading **104?** as
111, and the other requires reading it as 60 and
**120?** as 103. Those two matches cannot both
apply to the same transcription. There are **no
compatible four-group repeats** under either line
treatment. This also excludes every longer exact
repeat under the same fixed group boundaries.

Replay from this directory.

~~~python
from itertools import combinations
from pathlib import Path

lines = [line.partition(":")[2].split()
         for line in Path("transcription.txt").read_text().splitlines()
         if line[:1].isdigit()]
for label, sample in (("physical", lines), ("joined", [sum(lines, [])])):
    for size in (3, 4):
        windows = [(row, start + 1, line[start:start + size])
                   for row, line in enumerate(sample, 1)
                   for start in range(len(line) - size + 1)]
        matches = [(left, right) for left, right in combinations(windows, 2)
                   if all(a == b or a.endswith("?") or b.endswith("?")
                          for a, b in zip(left[2], right[2], strict=True))]
        print(label, size, matches)
~~~

### Exact orientation test for 62 and 39

The earlier shuffle moves all certain groups within
each line. A stricter comparison fixes every slot
occupied by either **62** or **39**, fixes every other
group in place, and reallocates only these two labels,
preserving their counts on each line. This isolates
the direction of their observed adjacency from the
fact that the two values cluster in the same places.

There are **432** equally weighted allocations. In
**128**, all six neighboring slots contain different
labels, allowing a mix of both directions. Only **four**
allocations give the same direction at all six edges,
two for **62 39** and two for **39 62**. The observed
folio gives **62 39** at all six. The exact fraction
for either direction is **1/108** under this comparison.
The pair was selected for being the most frequent, so
this fraction is specific to the chosen pair and is
not adjusted for searching all pairs. It supports
testing a directional sequence. It supplies no
plaintext values or word boundaries.

Replay from the target directory.

~~~python
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

lines = [line.partition(":")[2].split()
         for line in Path("transcription.txt").read_text().splitlines()
         if line[:1].isdigit()]
total = Counter({(0, 0): 1})
for number, line in enumerate(lines, 1):
    slots = [i for i, group in enumerate(line) if group in {"62", "39"}]
    neighbors = [(i, i + 1) for i in slots if i + 1 in slots]
    outcomes = Counter()
    for chosen in combinations(slots, line.count("62")):
        first = set(chosen)
        outcomes[sum(a in first and b not in first for a, b in neighbors),
                 sum(a not in first and b in first for a, b in neighbors)] += 1
    if neighbors or len(outcomes) > 1:
        print(number, [i + 1 for i in slots], outcomes)
    combined = Counter()
    for (a, b), x in total.items():
        for (c, d), y in outcomes.items():
            combined[a + c, b + d] += x * y
    total = combined
print(total)
print('direction', Fraction(sum(n for (a,b),n in total.items() if a>=6), total.total()))
print('either', Fraction(sum(n for (a,b),n in total.items() if max(a,b)>=6), total.total()))
print('mixed', Fraction(sum(n for (a,b),n in total.items() if a+b>=6), total.total()))
~~~

### One inserted group links the two strongest repeats

Line 18 contains **59 129 104 52 62 39** at groups
1–6 and **59 129 104 62 39** at groups 10–14.
Thus the only repeated exact triple and the most
frequent exact pair occur together twice, separated
by 52 in the first instance and adjacent in the
second. Neither passage shares the neighboring
material on both sides.

Compare every two disjoint windows of five or six
written groups, allowing at most one extra interior
group across both windows combined. Treat each
doubtful numeral as a wildcard. The line 18 pair
is the **only** compatible five-group repeat,
whether or not line breaks are joined. The match
gives a test for proposed keys. Its optional 52
could mark a boundary, represent an inserted
cipher group, or carry content in one occurrence.
The pattern alone does not establish a null.
The value 52 appears five other times.

Replay from the target directory.

~~~python
from check_candidates import read_groups

rows = read_groups()
for same_line in (True, False):
    matches = []
    for i in range(len(rows) - 4):
        for j in range(i + 5, len(rows) - 4):
            for a, b in ((5, 5), (5, 6), (6, 5)):
                x, y = rows[i:i+a], rows[j:j+b]
                if i + a > j or len(y) != b:
                    continue
                if same_line and (x[0][0] != x[-1][0] or y[0][0] != y[-1][0]):
                    continue
                for d in range(1, 5) if max(a, b) == 6 else (None,):
                    u = x[:d] + x[d+1:] if a == 6 else x
                    v = y[:d] + y[d+1:] if b == 6 else y
                    if all(t[3] or s[3] or t[2] == s[2] for t, s in zip(u, v, strict=True)):
                        matches.append((x[0][:2], y[0][:2], a, b, d))
    print(same_line, matches)
~~~

### Does 52 behave like a silent group elsewhere?

Remove all instances of each certain numeral in turn,
leaving the doubtful groups as barriers to exact
matching. Among the **81** candidate numerals, only
**52** creates an exact repeat of four or more groups.
Its longest result is the five-group match already
identified on line 18. This holds with physical
line boundaries and with those boundaries joined.

To check whether the result generalizes, keep the
discovery instance at line 18, group 4, and remove
the other five occurrences of **52**. The five new
adjacencies are `87 36`, `100 36`, `50 42`,
`123 95` and `66 13`. Each occurs only once in the
resulting stream, and no new exact repeat of three
or more groups appears. The two occurrences with
visible stroke transcriptions, line 2 group 3 and
line 5 group 12, are both crossed. The available
crop gives no stroke reading for the line 18 case.
The only repetition evidence for omitting **52**
therefore comes from the case that suggested it.
Its function remains open.

Replay from the target directory.

~~~python
from collections import Counter
from itertools import groupby
from check_candidates import read_groups, read_strokes

rows = read_groups()
values = sorted({row[2] for row in rows if not row[3]})

def counts(lines, size):
    return Counter(
        tuple(row[2] for row in window)
        for line in lines
        for i in range(len(line) - size + 1)
        for window in (line[i:i+size],)
        if not any(row[3] for row in window)
    )

physical = [list(g) for _, g in groupby(rows, lambda row: row[0])]
for lines in (physical, [rows]):
    for value in values:
        reduced = [[row for row in line if row[2] != value or row[3]] for line in lines]
        repeats = {window: n for window, n in counts(reduced, 4).items() if n > 1}
        if repeats:
            print(value, repeats, {w: n for w, n in counts(reduced, 5).items() if n > 1})
    held_out = [[row for row in line if row[2] != 52 or row[3] or row[:2] == (18, 4)]
                for line in lines]
    print(counts(held_out, 2) - counts(lines, 2))
    print({w: n for w, n in counts(held_out, 3).items() if n > 1})

marks = read_strokes()
print([(line, col, marks[line][col-1]) for line, col, value, doubtful in rows
       if value == 52 and not doubtful and line in marks])
~~~

### A test for one pair of homophones

Treat at most two certain numerals as interchangeable
everywhere and leave doubtful numerals as wildcards.
With the transcription intact, no such single
equivalence creates a five-group repeat, whether or
not line breaks are joined. In particular the line 18
passages cannot be aligned to five groups merely by
treating two numerals as homophones. This is a bound
for one equivalence, with all group boundaries fixed.

If **52** is omitted, the known five-group match can
extend one group to the left by equating **30** with
**39** and joining lines. It can instead extend one
group to the right by equating **60** with **89**.
A second group to the right then matches only if
the doubtful **120?** at line 19, group 2, can match
**50**. The latter is the sole seven-group match
under one equivalence after removing 52, and it
crosses a line boundary. These are conditions to
check against an independent key or scan. The
repeats provide no independent grounds to impose
any of those equivalences.

Replay from the target directory.

~~~python
from itertools import combinations
from check_candidates import read_groups

rows = read_groups()
for omitted in (None, 52):
    stream = [row for row in rows if row[2] != omitted or row[3]]
    for same_line in (True, False):
        for size in (5, 6, 7):
            hits = []
            windows = [(i, stream[i:i+size]) for i in range(len(stream) - size + 1)
                       if not same_line or stream[i][0] == stream[i+size-1][0]]
            for (i, a), (j, b) in combinations(windows, 2):
                if i + size > j:
                    continue
                pairs = {tuple(sorted((x[2], y[2]))) for x, y in zip(a, b, strict=True)
                         if not x[3] and not y[3] and x[2] != y[2]}
                if len(pairs) <= 1:
                    hits.append((a[0][:2], b[0][:2], pairs))
            print(omitted, same_line, size, hits)
~~~

### Restricting the doubtful group at line 19, position 2

The published closing crop preserves most of the
body of this group, though it cuts through the tops
of some neighboring digits. Compare x104–183,
y0–43 (origin at upper left) with the clear **50**
in the same line at x480–559, y0–43. The doubtful
group has a short initial upstroke before the ink
mass and a separate final oval. The visible **50**
has a 5 with a descending leftward turn followed by
the oval. The crop favors retaining a leading 1 in
the doubtful group, with the middle digit obscured.
It gives no positive support for replacing the
group with 50. The diplomatic reading stays
**120?**.
[Published closing crop](../../docs/leopold1680_close.jpg)

For a sensitivity test, permit any of **100, 110,
120, …, 190** at that position and keep the other
four doubtful groups as wildcards. The candidate
matches that require 55 or 103 at line 19,
position 2 then disappear. The physical-line
search leaves only the original exact triple.
Joining lines adds one possible match,
line 8 group 13 versus line 15 group 2, which
does not depend on 120? at all. No four-group
repeat emerges. The proposed seven-group extension
of the line 18 repeat still needs evidence for
its final group in addition to the equivalence
of 60 and 89. The BNE page endpoint returned
HTTP 403 on this check, so the crop supplies
the image evidence here.

Replay from the target directory.

~~~python
from itertools import combinations, groupby
from check_candidates import read_groups

rows = read_groups()

def labels(row):
    if row[:2] == (19, 2):
        return set(range(100, 200, 10))
    return None if row[3] else {row[2]}

physical = [list(g) for _, g in groupby(rows, lambda row: row[0])]
for sample in (physical, [rows]):
    for size in (3, 4):
        windows = [line[i:i+size] for line in sample
                   for i in range(len(line) - size + 1)]
        print(size, [(a[0][:2], b[0][:2]) for a, b in combinations(windows, 2)
                     if all(x is None or y is None or x & y
                            for x, y in zip(map(labels, a), map(labels, b), strict=True))])
~~~

### Restricting the doubtful group at line 6, position 4

In the 1100 × 404 opening crop, the window
x107–418, y358–404 contains the four groups
**101 55 181? 30**. The uncertain group has
dotted sloping strokes at both ends, like the
initial and final **1** in the neighboring **101**.
Its darker middle has an upper curve and a lower
return. That favors **181** over **111**, while the
crossing obscures the junction of the curves.
The independently clear **43** at line 4, group 6
(x431–516, y240–288) has the open angular **4**
and curved **3**, with no comparable pair of dots.
The crop gives no support for the earlier wildcard
alignment that needs **43** at the doubtful site.
The transcription keeps **181?**.
[Published opening crop](../../docs/leopold1680_lines.jpg)

Permit either **181** or **111** at line 6 group 4
and a three-digit number of the form **1?0** at
line 19 group 2. Allow any numeral at the other
three doubtful positions. The only compatible
three-group repeat within a line is still
**59 129 104** on line 18. Joining lines adds
the same one candidate as the previous restriction,
line 8 group 13 versus line 15 group 2. It would
require reading **104?** as **111**. There is
still no compatible four-group repeat.

To replay, add this first branch to `labels` in
the preceding comparison.

~~~python
    if row[:2] == (6, 4):
        return {111, 181}
~~~

### 12 December 2026 — Testing the remaining repeat across line breaks

The full BNE page still returns HTTP 403. With the two
previous image restrictions in place, the unrestricted
comparison allows a three-group repeat beginning at line
8 group 13 and line 15 group 2. Its reading of **104?**
as **111** requires changing two digits. Test each of the
three remaining uncertain numerals with at most one digit
substitution, insertion, deletion or adjacent transposition.
This is a sensitivity test for transcription mistakes.

Under that rule the only compatible triple is the exact
**59 129 104** at line 18 groups 1 and 10, even when
physical line breaks are joined. There is no compatible
four-group repeat. The unrestricted result still applies
if two or more digits of **104?** have been misread.
The scan is needed to settle that numeral.
[BNE page viewer](https://bnedigital.bne.es/bd/es/viewer?id=29736cc9-91f0-4f84-b38e-93bb5f93f932)

Replay from the target directory.

~~~python
from itertools import combinations
from check_candidates import read_groups

def choices(row):
    line, column, value, uncertain = row
    if (line, column) == (6, 4):
        return {111, 181}
    if (line, column) == (19, 2):
        return set(range(100, 200, 10))
    if not uncertain:
        return {value}
    written = str(value)
    digits = "0123456789"
    nearby = {written}
    for i in range(len(written)):
        nearby.add(written[:i] + written[i+1:])
        nearby.update(written[:i] + d + written[i+1:] for d in digits)
    for i in range(len(written) + 1):
        nearby.update(written[:i] + d + written[i:] for d in digits)
    for i in range(len(written) - 1):
        nearby.add(written[:i] + written[i+1] + written[i] + written[i+2:])
    return {int(n) for n in nearby if n and not n.startswith("0")}

rows = read_groups()
for size in (3, 4):
    windows = [rows[i:i+size] for i in range(len(rows)-size+1)]
    print(size, [(a[0][:2], b[0][:2]) for a, b in combinations(windows, 2)
                 if all(choices(x) & choices(y) for x, y in zip(a, b, strict=True))])
~~~

### Testing two omitted numeral values

The single-value test identified 52 as the only numeral whose
removal creates a new exact repeat of four or more groups.
As a further check, try all 3,240 pairs of certain numeral
values. Join ordinary line endings, stop at doubtful groups,
and require both omitted values to fall inside the matched
windows between the first and last surviving group. No pair
creates a match of five, six, or seven groups meeting that
criterion. The five-group correspondence on line 18 still
has a one-numeral explanation. This leaves the status of 52
open and supplies no second candidate null from these runs.

Replay from this directory:

~~~python
from collections import defaultdict
from itertools import combinations, groupby
from pathlib import Path

groups = [token for line in Path("transcription.txt").read_text().splitlines()
          if line[:1].isdigit() for token in line.partition(":")[2].split()]
runs = [list(run) for known, run in groupby(groups, lambda item: "?" not in item) if known]
values = sorted({token for run in runs for token in run})
for width in (5, 6, 7):
    hits = []
    for omitted in combinations(values, 2):
        matches = defaultdict(list)
        for run in runs:
            retained = [i for i, token in enumerate(run) if token not in omitted]
            for start in range(len(retained) - width + 1):
                indices = retained[start:start + width]
                pattern = tuple(run[i] for i in indices)
                removed = set(omitted).intersection(run[indices[0]:indices[-1] + 1])
                matches[pattern].append(removed)
        hits.extend((omitted, pattern) for pattern, windows in matches.items()
                    for a, b in combinations(windows, 2) if len(a | b) == 2)
    print(width, hits)
~~~

### Three crossings visible on the clipped final full line

The full page download again returned HTTP 403. The saved
closing crop starts below line 18, so it cannot establish
whether the inserted-looking **52** is crossed. Its upper
edge does preserve enough of line 19 to score the final
**103**, **39**, and **104**. At each, a thin, nearly
horizontal stroke continues beyond the digits, in addition
to the sloping digit strokes. The intervening **224** sits
closer to the edge, so its crossing status remains open.
The crossed **39** is preceded by **103**, outside the
recurring **62 39** pair. The stroke thus occurs on **39**
in both contexts. See x750–1096, y0–37 in the published
1100-pixel-wide crop. [Closing crop](../../docs/leopold1680_close.jpg)

### Visible crossings by numeral range

Across the 73 positions with both a certain numeral and a
legible stroke state, 68 are crossed and five sit in gaps.
Using the same bands as `check_pairs.py` gives these counts:

| Numeral range | Crossed | In a gap |
| --- | ---: | ---: |
| Below 30 | 5 | 0 |
| 30–71 | 36 | 2 |
| 72–107 | 16 | 0 |
| 108–154 | 11 | 1 |
| 155 and above | 0 | 2 |

The two legible high-band positions are both **224**. If
the visible gap marks were assigned at random within
their lines, keeping the number of marks per line fixed,
the chance both positions would fall in gaps is
(1/4) × (2/12) = 1/24. This is a descriptive comparison
because the high band stood out in the same crops.
The other two copies of **224** and the isolated **202** have no independently scored crossing state. The group transcribed as **181?** is visibly crossed at L6:4 and was left out of the table because its digits remain doubtful. If it is **181**, the highest band contains at least one crossed group.

~~~python
from collections import Counter
from check_candidates import read_groups, read_strokes
from check_pairs import band

strokes = read_strokes()
print(Counter(
    (band(number), strokes[line][column - 1])
    for line, column, number, doubtful in read_groups()
    if not doubtful and line in strokes and strokes[line][column - 1] != "?"
))
~~~

### Immediate contexts of 224

The four occurrences are followed by **108**, **60**,
**115**, and **104**, respectively. The first opens the
cipher and the others follow **30**, **86**, and **39**.
All four successors and all three available predecessors
differ. The known gaps at L1:1 and L3:8 therefore occur
both at the start of the cipher and inside a line. The
text does not supply an invariant two-group sequence
containing **224**.

| Position | Previous | Following | Crossing in saved crop |
| --- | ---: | ---: | --- |
| L1:1 | — | 108 | Gap |
| L3:8 | 30 | 60 | Gap |
| L9:10 | 86 | 115 | Open |
| L19:13 | 39 | 104 | Open |

### Using 224 as a separator or a silent group

The four copies of **224** are at folio positions
1, 26, 105, and 244. If each is a separator, the
following blocks contain 24, 78, 138, and 6 written
groups. All block lengths are even. Within the third
block, however, five copies of **62 39** start at
block positions 83, 92, 111, 117, and 125. The mixed
parity still rules out putting them all into fixed
two-group units starting afresh at each **224**.

If **224** is removed instead, one new repeated pair
appears. **30 60**, already adjacent at L2:8–9, now
also spans **30 224 60** at L3:7–9. No new exact
triple or longer run results. Removing **202** as well,
or also removing the tentative **181?**, adds no
further repeated pair. These results leave open both
the reason for the even block lengths and the value
of **224**.

Replay from this directory:

~~~python
from collections import Counter
from check_candidates import read_groups

rows = read_groups()
separators = [i for i, row in enumerate(rows) if row[2] == 224]
for first, stop in zip(separators, separators[1:] + [len(rows)]):
    block = rows[first + 1:stop]
    print(len(block), [i for i, (a, b) in enumerate(zip(block, block[1:]), 1)
                       if (a[2], b[2]) == (62, 39)])
for omitted in (set(), {224}, {224, 202}, {224, 202, 181}):
    stream = [row for row in rows if row[2] not in omitted]
    for size in (2, 3, 4):
        windows = (stream[i:i + size] for i in range(len(stream) - size + 1))
        counts = Counter(tuple(row[2] for row in window) for window in windows
                         if not any(row[3] for row in window))
        print(sorted(omitted), size, sorted(pair for pair, count in counts.items() if count > 1))
~~~

### How unusual are the even gaps between copies of 224?

An even number of intervening groups means that successive
occurrences alternate between odd and even folio positions.
Among the 25 certain numeral values appearing at least four
times, two alternate throughout. **224** occurs at
1, 26, 105, and 244. **86** occurs at 16, 93, 104, 141,
164, and 199. Only **224** also brackets the entire folio
into even-length blocks because it starts at the opening
and leaves six groups after its last occurrence.

For a comparison, randomly assign each numeral to the
245 certain positions while preserving its frequency.
Keep the five doubtful positions fixed. The exact
expected number of alternating values among the 25 is
**1.69**, compared with the two observed. A particular
four-occurrence value alternates in about 12.8% of its
possible placements. The even gaps by themselves give
little evidence that **224** is a separator.

~~~python
from collections import Counter, defaultdict
from math import comb
from check_candidates import read_groups

positions = defaultdict(list)
slots = []
for index, (_, _, value, doubtful) in enumerate(read_groups(), 1):
    if not doubtful:
        positions[value].append(index)
        slots.append(index)
frequencies = Counter(len(sites) for sites in positions.values() if len(sites) >= 4)
ending = [[0] * (max(frequencies) + 1) for _ in range(2)]
for index in slots:
    side = index % 2
    for count in range(2, len(ending[side])):
        ending[side][count] += ending[1 - side][count - 1]
    ending[side][1] += 1
print([(value, sites) for value, sites in positions.items() if len(sites) >= 4
       and all((b - a) % 2 for a, b in zip(sites, sites[1:]))])
print(sum(freq * (ending[0][n] + ending[1][n]) / comb(len(slots), n)
          for n, freq in frequencies.items()))
~~~

### Immediate neighbors of the sixfold pair across line ends

Join the written lines, leaving doubtful groups in place.
All six copies of **62 39** still have distinct immediate
predecessors and distinct immediate successors. Two of
the successors are on the next written line.

| Start | Preceding group | Following group |
| --- | ---: | ---: |
| L2:5 | 36 | 145 |
| L15:12 | 43 | 108 |
| L16:7 | 146 | 86 |
| L17:13 | 147 | 59 |
| L18:5 | 52 | 89 |
| L18:13 | 104 | 60 |

Joining the lines also produces **39 59** across
L17–18, a second occurrence of the pair at L8:2–3.
The written line end may therefore hide genuine
adjacencies, but it hides no exact three-group
extension of the sixfold pair. The longer match
on L18 still depends on allowing the intervening
52 in one of its two occurrences.

~~~python
from check_candidates import read_groups

rows = read_groups()
values = [None if doubtful else value for _, _, value, doubtful in rows]
for i in range(1, len(values) - 2):
    if values[i:i + 2] == [62, 39]:
        print(rows[i][:2], values[i - 1], values[i + 2])
    if values[i:i + 2] == [39, 59]:
        print("39 59", rows[i][:2], rows[i + 1][:2])
~~~

### One local omission at a time

Test a local omission at each of the **245** certain
positions, leaving every other occurrence of that numeral
in place. Join written lines and keep doubtful groups as
barriers. Only one omission creates a new exact repeat of
four or five groups: **52 at L18:4**. No omission gives a
new six-group repeat.

At length three, only four positions create a new repeat.
In addition to the L18 case, omitting **36** at L2:4
creates a second `52 62 39`, omitting **10** at L6:13
creates a second `123 50 104`, and omitting **14** at
L19:10 creates a second `111 103 39`. The result isolates
the L18 alignment even when each proposed omission is
local. It supplies no confirmation that **52** is a
general null.

~~~python
from collections import Counter
from check_candidates import read_groups

rows = read_groups()

def repeated(stream, size):
    counts = Counter(
        tuple(r[2] for r in span)
        for start in range(len(stream) - size + 1)
        for span in [stream[start:start + size]]
        if all(not r[3] for r in span)
    )
    return {group for group, count in counts.items() if count > 1}

for size in (3, 4, 5, 6):
    baseline = repeated(rows, size)
    for i, row in enumerate(rows):
        if not row[3]:
            new = repeated(rows[:i] + rows[i + 1:], size) - baseline
            if new:
                print(size, row[:3], sorted(new))
~~~

### One substituted numeral instead of an omission

Compare disjoint, equally long windows of certain
numerals, joining written lines and requiring exactly
one differing group. There are **67** pairs at length
three and **four** at length four. No fifth or sixth
group can be included at that edit cost.

| Starts | First window | Second window |
| --- | --- | --- |
| L7:4 and L7:10 | 50 53 42 123 | 50 52 42 123 |
| L8:6 and L12:12 | 148 72 146 16 | 148 87 146 16 |
| L17:14 and L18:9 | 39 59 129 104 | 30 59 129 104 |
| L18:1 and L18:10 | 59 129 104 52 | 59 129 104 62 |

Two of these comparisons extend the existing exact
triple by an unequal neighbor. The L8–L12 comparison
crosses a line ending in the second window. These
are comparisons of numerals and do not establish
scribal corrections or homophones. The five-group
alignment on L18 still requires an omission to fit
at one edit.

~~~python
from itertools import combinations
from check_candidates import read_groups

rows = read_groups()
for size in range(3, 7):
    windows = [
        (i, tuple(row[2] for row in span))
        for i in range(len(rows) - size + 1)
        for span in [rows[i:i + size]]
        if not any(row[3] for row in span)
    ]
    matches = [
        (rows[i][:2], rows[j][:2], a, b)
        for (i, a), (j, b) in combinations(windows, 2)
        if i + size <= j and sum(x != y for x, y in zip(a, b)) == 1
    ]
    print(size, len(matches))
    if size >= 4:
        print(*matches, sep="\n")
~~~

### Single omissions in dated cipher controls

Run `python targets/leopold1680/compare_period_samples.py`.
Within each 250-group window, compare disjoint stretches of
six and five certain groups. Drop one interior group from the
longer stretch and count windows where this creates a
five-group repeat absent from the original window.

| Cipher | Windows with a new five-group repeat |
| --- | ---: |
| Leopold | 1 / 1 |
| Balbases | 459 / 4,767 |
| Charles XI | 0 / 68 |

The Balbases hits come from two letters, R990 (26 windows)
and R995 (433). These windows overlap. In R990, groups
184–189 match 79–83 after dropping **ic**, which the key
reads as *mi*. In R995, groups 466–471 match 516–520
after dropping **46**, keyed as *de*. These examples
show how the alignment can arise with a group carrying
plaintext. The Leopold repeat alone cannot determine the
function of **52**.

The [contemporary decipherment of R995](../balbases1677/read/R995_reading.md)
identifies the recurring text around those groups. The six-group
stretch at 466 includes *los de Brunswick* and the five-group
match at 516 is part of *los Brunswiques*. The manuscript's
deciphered text preserves the preposition. The same alternation
also occurs at group 579, where a different sign (**p+**) writes
*de*, and at 724, another occurrence of *los Brunswiques*.

A separate R995 alignment drops **oc** (*mo*) from groups
483–488 to match 310–314. The decipherment gives *el mismo
tratamiento* and *estos tratamientos* at the corresponding
passages. This time the omitted group belongs to a word
that ends just before *tratamiento*. The positions here
are one-based within the cipher stream, counting every
group on the `C:` lines of
[`R995.txt`](../balbases1677/tx/R995.txt).

The script also prints the distinct omission positions and the
window counts for each key reading. The **459** Balbases windows
come from just **six** omission positions. R990 contributes
one position (`ic`, *mi*). R995 contributes three spellings
of the preposition in context (two `46` groups and one
`p+`, all *de*), one `16` (*g*) in the same Brunswick
passage, and the `oc` (*mo*) in the treatment passage.
The three *de* positions account for **401** of R995's
433 windows. All 197 windows from **g** already occur in
that set. The *mo* position accounts for the other **32**
windows and shares 40 with the *de* positions. Thus the
window counts are driven by a few repeated phrases. Every
qualifying Balbases omission has a plaintext value in the
reconstructed key.

### Two omissions or one adjacent swap

Compare disjoint spans of certain groups across written line
ends. Allow the five retained groups to include the first
and last group of each span. At five versus six groups,
the only match is still the L18 alignment. At five versus
seven or six versus six, there are no matches. Thus allowing
a second internal omission does not reveal another five-group
repeat. Swapping a single pair of unequal adjacent groups
within either span produces no matches at lengths three
through six.

~~~python
from collections import defaultdict
from itertools import combinations
from check_candidates import read_groups

rows = read_groups()

def spans(size):
    for start in range(len(rows) - size + 1):
        block = rows[start:start + size]
        if not any(row[3] for row in block):
            yield start, tuple(row[2] for row in block)

for lengths in ((5, 6), (5, 7), (6, 6)):
    occurrences = defaultdict(list)
    for size in sorted(set(lengths)):
        for start, span in spans(size):
            for omitted in combinations(range(1, size - 1), size - 5):
                retained = tuple(value for i, value in enumerate(span) if i not in omitted)
                occurrences[retained].append((start, size, omitted))
    for retained, matches in occurrences.items():
        for (i, n, a), (j, m, b) in combinations(sorted(matches), 2):
            if i + n <= j and tuple(sorted((n, m))) == lengths:
                print(lengths, rows[i][:2], rows[j][:2], retained, a, b)

for size in range(3, 7):
    occurrences = defaultdict(list)
    for start, span in spans(size):
        occurrences[span].append(start)
    hits = set()
    for span, starts in occurrences.items():
        for k in range(size - 1):
            if span[k] != span[k + 1]:
                swapped = span[:k] + (span[k + 1], span[k]) + span[k + 2:]
                hits.update((a, b) for a in starts for b in occurrences.get(swapped, ())
                            if a + size <= b)
    print(size, len(hits))
~~~

### Letting doubtful numerals match any value after omissions

Repeat the five-group search with doubtful numerals free.
There is still no unedited five-group repeat. The sole
one-omission match uses only certain numerals, and no two
omissions in the same span produce a match. Allowing one
omission in each span gives one additional alignment:

| Start | Written groups | Omit |
| --- | --- | --- |
| L18:2 | 129 104 52 62 39 89 | 52 |
| L18:11 | 129 104 62 39 60 120? | 60 |

This preserves four groups of the known L18 match and
depends on reading **120?** at L19:2 as **89**. The
[closing crop](../../docs/leopold1680_close.jpg) shows an
initial upstroke and final oval at that location, supporting
the existing doubtful three-digit reading over an assignment
based solely on the alignment. Keep **120?** in the transcription.

~~~python
from itertools import combinations
from check_candidates import read_groups

rows = read_groups()
values = [None if doubtful else value for _, _, value, doubtful in rows]

def candidates(size):
    for start in range(len(values) - size + 1):
        block = values[start:start + size]
        for omitted in combinations(range(1, size - 1), size - 5):
            retained = [v for i, v in enumerate(block) if i not in omitted]
            yield start, omitted, retained

for first, second in ((5, 5), (5, 6), (6, 5), (5, 7), (7, 5), (6, 6)):
    right = list(candidates(second))
    for i, a, left_values in candidates(first):
        for j, b, right_values in right:
            if i + first <= j and all(
                x == y or x is None or y is None
                for x, y in zip(left_values, right_values)
            ):
                print(rows[i][:2], rows[j][:2], a, b, left_values, right_values)
~~~

## Blind re-reading of 23 Dec 2026

By Claude Opus 5.6 (AI agent) for Brice Dudout, who read three contested signs himself (column "Person").

- **Method.** Eleven lines (3, 6, 10, 11 and 13 to 19) were cut from the BNE page image, enlarged, shuffled under neutral names and
  copied whole by two new model readers (Claude Opus 5.6). They were told neither the document, the language, the key, the reading nor
  which groups were in doubt, and did not see each other. The rule was hashed before the strips were made: a value both copies give is
  kept, even against this folder; a word is read only if the key gives it whole; read words can become holes.
- **Control.** On the 134 groups not under review both copies agree with `transcription.txt` on 134.
- **Picture sheet.** Brice Dudout then chose, among example signs from the same hand, the one matching each contested sign, without
  seeing the wanted reading. The sheet mixed signs of three letters; its four counted control signs were all right. When the copies
  differ, his answer decides if it equals one of them.

| Line.group | Before | Copy A | Copy B | Person | Now | Effect |
|---|---|---|---|---|---|---|
| 11.14 | 75? | 45 | 45 | - | 45 | key row follows the sign (O, "mio"); no gain |
| 13.14 | 128 | 123 | 128 | 123 | 123 | "negociare" read |
| 14.6 | 45? | 46 | 46 | - | 46 | key row follows the sign (Q, "quien"); no gain |
| 15.3 | 104? | 141 | 101 | - | open | "semeiante" becomes a hole |
| 17.11 | 13 | 43 | 43 | 43 | 43 | "yr" read |
| 18.3 | 104 | 104 | 124 | 104 | 104 | unchanged ("cierto") |

- **Result: 94 to 95 of 107 word slots (88.8%), 12 holes.** Two gained, one lost. The loss follows from the rule: a group inside the word,
  which the key treats as cancelled, was read three ways. If a cancelled group is held to be outside the word, the count is 96 of 107 (89.7%).
- **Not counted.** 83 ("cuio") and 120 ("concurir") are copied again as they stand, but each value rests on its single use.
- **Limits.** The two copies come from the same model, so they are not fully independent. 13.14 is divided: copy A and the person 123; copy B,
  both passes of `full_page.tsv` and the earlier transcription 128. "negociare" is counted by the rule fixed in advance; with 128 it is a hole.
- **What this changes elsewhere.** The counts in the December sections above (pairs, bands, single-omission tests) were made on the earlier
  digits; `check_pairs.py` now gives a band discrepancy of 17.857 (2209 of 10,000 shuffles) instead of 14.911 (4301), still no structure.
  `validation.tsv` follows the new digits, but `docs/_validate.py` was not run again: the score in `profile.json` is that of 16 Dec.
- **Files.** `review/blind2/copy_a.txt`, `copy_b.txt`.

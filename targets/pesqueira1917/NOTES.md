# Pesqueira to Carranza, 27 April 1917 · catalogue 4202

Status: read in part. Sheet 2 reads as running Spanish with one unread stretch: 18 of 25 cipher words. The closing report says that someone will ask to retire or be relieved on arrival. The name is probable.

> … ⟦lo [rodea] lo hace [ver]⟧ como [¿una?] ⟦[amenaza]⟧ la [¿gente?] para esta ⟦[…] para⟧ la que tiene ⟦tremenda [mala] [voluntad] ya se ha exteriorizado⟧ bastante este Estado ⟦de cosas⟧. Me manifiesta ⟦[?Villa] que llegando a esa pedirá su retiro⟧.

The subject of *pedirá* is implicit. The passage gives no basis for identifying this person with Francisco Villa, naming a destination, or inferring a negotiated withdrawal.

## Witness

The [Museo Soumaya facsimile](https://www.museosoumaya.org/multimedia/2004/2004-12Diciembre/2004-12Diciembre.pdf#page=3) (December 2004, pp. 2–3) shows one signed Telégrafos Nacionales form with a circled 2. The museum identifies Roberto V. Pesqueira Morales, Venustiano Carranza, Ciudad Juárez to Chihuahua and the date, shortly before Carranza took office under the new constitution. It cites the Centro de Estudios de Historia de México, CONDUMEX, Fondo MXV, *Miscelánea de noticias*. I could not locate the original online. The photograph used here matches the embedded spread in the public PDF pixel for pixel. Image reuse rights have not been established. No image is included.

[Transcription](transcription.txt) and [mechanical decryption](decryption.txt) have the same physical lines. Within ⟦ ⟧ each pair yields one letter, a question mark flags a doubtful pair, an underscore stands for an unread digit or its missing output, and a slash represents a pen stroke. In [Spanish](reading.md) and [English](translation.md) the brackets ⟦ ⟧ mark the cipher. Punctuation, accents and most word breaks are editorial. The fragment quoted from the unpictured opening has no secure word ending. It is outside the reproduced form and carries no credit.

## Recovery and checks

[fit.py](fit.py) scores all four cyclic shifts of A–Z jointly. The rows start at 01, 27, 53 and 79. [key.tsv](key.tsv) extends the rule through 99. No 00 occurs. I marks inferred cells, M the doubtful last row. No archival key or parallel decipherment was used.

For each adjacent pair of figures in the first four runs (lines 1–8), the score adds the log of the corresponding within-word bigram count plus 0.5. Counts come from the eight Spanish reading files in [carranza1916](../carranza1916/), [castro1916](../castro1916/) and [trevino1916](../trevino1916/). The search skips pairs touching missing figures. Both before and after the image recheck, EMCA comes first among 456,976 tables and EMCK third. Only 83, 98 and 98 sample the last row above. Replacing A with K gives 83 → O and 98 → D there and changes the lower 80 from B to L. The name changes from VILBA to VILLA. This inference uses the lower text. All 26 settings of row four give the same nine other words.

This is a retrospective comparison. All the images and excerpts were available together. There was no registered freeze or independent reference plaintext. The following checks show the sensitivity to the transcription. The test scores mechanical output, including the unread upper passages, and cannot decide a doubtful digit.

| Input to docs/_validate.py | Treatment of the five pairs in line 2 | Result |
|---|---|---|
| [conjectures.tsv](conjectures.tsv) | First-pass guesses, cipher runs concatenated | weak |
| [runs.tsv](runs.tsv) | Same guesses with breaks for interspersed clear | fail |
| [validation.tsv](validation.tsv) | Image recheck, five incomplete pairs left in place, cipher runs concatenated | pass |
| [runs_rechecked.tsv](runs_rechecked.tsv) | Same recheck with breaks for interspersed clear | pass |

Treating every doubtful sign as completely unread instead left too little continuous text for the test. The final transcription retains every legible pair including doubtful ones. Of 115 positions, 110 have a provisional or better value. The printed excerpt alone would give a different result at the start of the fifth run.

From the repository root run `python targets/pesqueira1917/fit.py`, `python targets/pesqueira1917/replay.py`, `python docs/_replay.py pesqueira1917 --check` and `python docs/_validate.py pesqueira1917`. To repeat a comparison add `--pairs targets/pesqueira1917/runs.tsv` or the other filename. The Spanish model is es-modern.

## Word division of the upper runs (write-up, 15 December 2026)

The mechanical output of lines 1-8 was divided into words at the write-up (Claude). The earlier reading had left the four upper runs unread although parts of the output spell words. No new digit was read from the scan, which was not reopened.

- Run 1: LORODEALOHACEVE_ = *lo rodea lo hace ve[r]*. R needs the last pair to be 14 (one digit, 4, survives).
- Run 2: AM____A = *[amenaza]*. The surviving second digits _5 _8 _7 _0 agree with 45, 28, 77 and 40 (E, N, A, Z). Conjecture, not counted.
- Run 3: CONURTHA PARA. Only *para* is taken; the first eight groups stay unread.
- Run 4: TREMENDAYALAVOLUNTADYASEHAEXTERIORIZADO = *tremenda [mala] voluntad ya se ha exteriorizado*. *Mala* needs the faint ?39 (Y) to be a group for M. *Ya se ha exteriorizado* joins the clear *bastante este Estado* and the next cipher words *de cosas*.

*Lo rodea* uses 83 and 98 from the fourth row, which gives O and D only with K, the value proposed from the name. The D of *voluntad* is the 98 of line 6, also from that row. Since the row (grade M in key.tsv) was chosen from context, *rodea* and *voluntad* are counted as holes. Several counted upper words also rest on faint digits.

## Word count

The six cipher runs span lines 1-2, 2-3, 3-4, 4-8, 9-10 and 10-14. [replay.py](replay.py) measures 18 of 25 cipher words (72.0%). The holes are *[rodea]* and *[voluntad]* (grade-M fourth row), *[ver]*, *[amenaza]*, the unread stretch of run 3 (**extent unknown**, counted as one), *[mala]* and the probable name. Clear text is excluded. Before the word division of 15 December the count was 9 of 27.

## Transcription doubts

Checked the form enlarged without overlays. Line numbers start at the first line of handwriting below the printed fields.

- 32, 83, 98, 52, 04 (line 1) - read: ?32 ?83 ?98, ?52 and ?04, checked: image, decode. Light strokes and ticks over the line. The two high figures affect the choice of fourth row.
- 18, 45 and final pair before Como (line 2) - read: ?18 ?45 _4, checked: image, decode. The third pair was first taken for 32. Enlargement suggests a terminal 4 with crossing strokes. Neither 34 nor 44 is secure. No final letter supplied.
- 09 and following four figures (line 2) - read: ?09 _5 _8 _7 _0, checked: image, decode. The descending stroke supports 9. Ticks, the printed rule and pale strokes make the leading digits of the next pairs unsafe. The initial guesses 75 38 37 40 give YXWZ. No contextual replacements.
- 23, 11, 32, 70 (line 3) and 48, 41 (line 4) - read: ?23, ?11, ?32, ?70, ?48, ?41, checked: image, decode. The left edge is dark and the thin strokes cross the ruling. The third run still gives CONURTHAPARA.
- 09, 39, 62, 28 (line 5), 98 (line 6) and 59 (line 7) - read: ?09, ?39, ?62, ?28, ?98, ?59, checked: image, decode. Faint pencil and a tick over 59. The words the upper letters spell were admitted to the reading on 15 December; supplied or changed letters are bracketed there.
- 44 and 15 (line 9), 69 (line 10) - read: 44 55 25 11 15 77 69, checked: image, decode, transcription. The first two forms match each other and the 4s in line 13. The last 15 is visible before the line break. The loop of 9 is faint but both printed excerpts support 69. See [the collation](PRIOR_ART.md).
- 80 (line 11) - read: 80, checked: image, decode. The two loops and round zero are visible. Its letter depends on the weak row, so the name remains marked.
- 28 44 (line 12) and 49 (line 14) - read: 28 44 and 49, checked: image, decode. Dark left edge. The 8 and paired 4s agree with the shapes elsewhere. The descending 9 differs from the last 2 in the following pair.
- Clear words (lines 2, 3 and 17) - read: [¿una?], [¿gente?], [¿de?], checked: image, decode, transcription. These remain uncertain. The museum omits the possible de in the closing formula.

## Remaining gaps

- *ver* and *amenaza*, lines 1-3 - blocker: illegible. One digit of the last pair in run 1 and four in run 2 are lost in the reproduction.
- Run 3, first eight groups, lines 3-4 - blocker: illegible. CONURTHA from faint digits; no division makes sense.
- *mala*, line 5 - blocker: illegible. A faint group transcribed ?39 would have to stand for M.
- Name, lines 10-11 - blocker: too-short. The fourth row is sampled at four places only (83 and 98 in line 1, 98 in line 6, 80 in the name).
- Opening of the message - blocker: needs-physical-access. Sheet 1 is not reproduced or located online.

## Escalation

- [x] siblings - Checked CEHM index entries, the Carranza sweep and the other dated Mexican targets. The physical neighbours remain unavailable. No identified sibling clear.
- [x] clear-pages - Checked the adjacent magazine text and the February 2017 version. Both print numbers where the cipher occurs.
- [x] known-keys - Compared the numerical settings from 1915, 1916 and PR #1883. None gives the closing clause. The catalogue supplies no key in the volume.
- [x] print - Checked Spanish publications, index searches and the limits recorded in [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild - Enumerated the shifts and compared every fourth row. No extra code assignments introduced.
- [x] retry - Rechecked the physical lines, reran the search and applied the table to every group. On 15 December the upper output was divided into words (18 of 25 after the two words resting on the fourth row were marked).

## Credit and AI disclosure

Craig Vander Galien directed the work. Google Gemini proposed the transcription, shifts and reading. OpenAI Codex performed the internal review, image recheck, replay, translation and preparation. No outside verification or human sign check is claimed. Credit CEHM and Museo Soumaya for the witness, Daniel Bourdeau with Codex for the catalogue record, Prabal Gupta for the [1915 family](../carranza1915/), and impossiblebearclaw and Craig Vander Galien for the 1916 comparison readings.

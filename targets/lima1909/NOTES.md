# Venceslau de Lima to King Manuel II, eight code telegrams of November-December 1909 (ANTT PT/TT/CAM/M09, catalogue 409)

Status: contributed by WAINUT (27 Oct 2026). The eight coded telegrams are read from the decodes of the time that the
receiver pencilled above the groups; nine of 409 code items stay open. One rule for all eight: a telegram is read
when at least 95% of its words read as sense. Counted on the words of the readings (14 Nov 2026, see "Read bar recount"
below), seven telegrams are at 96.3% or above and m0011 is at 93.7%, so seven are classed read and m0011 read in part,
and the target read in part; the earlier figure (each at 95.7% or above, 400 of 409, 0.978) was a share of code items.
The open items are listed under Remaining gaps. Pairing the glosses with the groups gives 261
values of a two-part (randomised) Portuguese code. The site page and the ledger rows are left to the maintainer.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 409. Contributed by WAINUT (https://github.com/WAINUTAI). The work was done with AI language-model agents;
the transcriptions were made with a vision-capable language model from the DigitArq images. A reviewing agent re-read
six of the eight coded telegrams against the full-resolution scans (m0005, m0009, m0014 and m0018+m0016 group by group
with every gloss; m0011+m0012 and m0020 in part) and corrected five readings of the first pass (listed under 3); the
corrections are applied here. m0001 and m0007 have had one reading.

## 1. The unit

- **Source.** Arquivo Nacional Torre do Tombo, *Documentos de D. Carlos, D. Amélia e D. Manuel II*, maço 9,
  PT/TT/CAM/M09, [DigitArq record](https://digitarq.arquivos.pt/documentDetails/43db7e2e319d472a996dd926fcc6c5c1),
  21 images, downloadable through DigitArq's JSON backend. The images carry the ANTT watermark and are not copied here.
- **What is in it.** Telegrams of Venceslau de Lima, head of the government, to King Manuel II during the King's
  state visit of November-December 1909 (Madrid, Paris, London). Two are on Spanish palace forms ("Real Palacio",
  Lisbon -> Madrid, by hand): m0001, with four code groups, and m0003-m0004, all in clear (`related_clear.md`). Seven
  are on French receiving forms with printed strips (Lisbon -> Paris, Hotel Bristol); two of these run over two forms
  (m0011+m0012, m0018+m0016). So the unit holds 9 telegrams on 11 forms; the even-numbered images are mostly backs.
- **The decode.** The receiver wrote the meaning in pencil above nearly every group. He also marked his doubts: a
  circled group with "(? uma palavra indecifravel)" (m0007) and underlined groups that came through garbled.

## 2. The telegrams

| images | route and date (header) | code items | state |
|---|---|---|---|
| m0001 | Lisbon -> Madrid, no. 6625, 12 Nov 1909, 2.50 pm | 4, in a clear text | read |
| m0011 + m0012 | Lisbon -> Paris, no. 105, 113 words, 27 Nov, 5.25 pm | 101 | read (one clause unclear) |
| m0018 + m0016 | Lisbon -> Paris, no. 24, 110 words, 28 Nov, 12.25 pm | 91 | read |
| m0014 | Lisbon -> Paris, no. 25, 49 words, 28 Nov, 12.30 pm | 31 | read |
| m0009 | Lisbon -> Paris, no. 141, 68 words, 30 Nov, 10.30 am, via Eastern | 47 | read |
| m0005 | Lisbon -> Paris, no. 425, 48 words, 30 Nov, 12.30 am | 30 | read |
| m0020 | Lisbon -> Paris, no. 325, 93 [83] words, 30 Nov, 12.30 pm | 65 | read (one clause unclear) |
| m0007 | Lisbon -> Paris, no. 43, 122 words, 2 Dec, 12.55 am, via Eastern | 40, among clear text | read |

The French form says that the first number after the place of origin is the serial number and the second the taxed
words, so every Paris strip runs Lisbon -> Paris (the first pass listed some as "Paris" telegrams). The year is not on
the strips; the stamps read 27 NOV 09, and the dates fit together: m0011 is dated the 27th, a Saturday in 1909; m0009
(30th) complains of no answer to "Saturday's telegram" and says the King leaves "the day after tomorrow" (2 Dec);
m0007 (2 Dec) thanks him for agreeing.

**Word count.** On four of the seven Paris forms (m0005, m0007, m0011, m0014), code items + clear words + a constant
9 for the address equal the taxed count of the header (`groups.py`, part 2). m0020 gives 83, the figure the receiver
pencilled over the header's 93. m0009 is one short, and the office noted "(Correction suivra pour mot qui manque)".
m0018 is one short although its 91 groups were checked one by one against the scan; the missing word is not found.
The address constant is the only free figure. So five transcriptions agree with the count, and m0009 and m0018 may
each lack one word, m0009's probably in transmission.

## 3. The readings

The full texts are in `m*_reading.md` (Portuguese) and `m*_en.md` (English), group by group in `m*_decryption.txt`.
In short:

- **m0001** (12 Nov, to Madrid): thanks for the welcome in Spain; "Tudo continua sem novidade. Escrevo Windsor."
- **m0011** (27 Nov): Lima, with Porto and Serpa, proposes the return route: the 7.40 pm night train from Paris to
  Medina del Campo, then a special train to Lisbon, so as to drop the stop at Luso, "incommoda e de mau effeito".
- **m0018** (28 Nov): he edits the King's reply toast for the President's dinner: "e amizade" after "sympathia",
  thanks for the welcome "na sua intellectual Paris", "maior estreitamento das suas relações".
- **m0014** (28 Nov): since the President has given the Grand Cross of the Legion of Honour to Bocage, the King
  should be friendly to Briand, with no inequality against what was done in England and Spain.
- **m0009** and **m0005** (30 Nov): no answer yet about the return trains; departure is the day after tomorrow;
  a stop at Bussaco would be awkward; Vasconcellos Porto presses for an answer.
- **m0020** (30 Nov): the King should go only to São Carlos on the evening of his arrival and receive at the station.
- **m0007** (2 Dec): arrival in Lisbon at 1.15 pm; greetings at Vilar Formoso; lunch between Santarém and Lisbon.

**Corrections to the first pass** (from the review, applied): m0011 opens "Em combinação [?] com o Porto e Serpa
assentámos", not "Em Coimbra, como Porto e Serpa" (margin gloss "Em combina[ção]" over 01748 78853; 68173 = "com
o"); m0014 93186 = "G.C. Legião"; m0018 69958 + 66931 = "tend-" + "-es", i.e. "tendes feito", the words of the King's
draft; m0020 51443 = "contar com" and 19864 = "isso" (one value, not two), 05068 "inconveniencia" [?], 19313 "posso"
or "pouco" [?]; m0011 48696 = "Hen.." (Hendaye?), and 43243 left open there (see 4). Our own addition in this pass:
10231 + 01021 are glossed "medi" + "na" and spell Medi-na in both places, so m0011 reads "vir até Medina, onde" and "em
Medina para o trem especial" (the first pass had "Medina, na onde").

## 4. The code (`code_values.tsv`, `python groups.py`, output in `groups_output.txt`)

- **261 groups, 409 code items**, values from the glosses. Five-figure groups, sent with leading zeros
  (00327, 04184), and two-figure punctuation groups: 06 = full stop, 04 = comma. Words, phrases ("com toda
  urgencia", "depois de amanhã", "dar ordens", "resposta ao telegramma"), and syllables or endings for words not in
  the book (insis- / -to, Bri- / -and, estreit- / -amento, chega- / -ria, tornar- / -á).
- **Two-part (randomised).** The rank correlation between group number and the alphabetical order of the value,
  over 227 cleanly glossed groups, is 0.068; 30% of 2000 shuffles reach it. Every first figure carries values from
  almost the whole alphabet. So the code is not alphabetical, and it cannot be extended by bracketing.
- **Repeated groups agree.** Seven groups recur with two forms of one word or phrase (Em/em, teve/tem, terá/teria,
  comboio/comboios, relação/relações, 1 hora/uma hora, Pres. Republica/do P. Republica). The one open point is 43243: "da" four times (m0005, m0007, m0009, m0020),
  but in m0011 line 7 its gloss looks like "dep.."; it is not read there.
- **Not the code of the sibling folders.** No group is shared with King Carlos's code of 1903
  (`targets/carlos1903`), Sabugosa's (`targets/sabugosa1910`), Manuel II's of August 1910 (`targets/manuel1910`) or
  Hintze Ribeiro's of 1903 (`targets/hintze1903`). In this unit 38% of a telegram's groups recur in the other seven,
  and the ten commonest groups (e, a, que, na, V. M., em, de, no, da, mais) alone make up 22% of the groups; a
  telegram of 54-106 groups in the same code would share some of them by chance with P(none) below 2e-6 for each
  folder. (Most of carlos1903's coded text is French, so the test is weaker there.) Manuel II's 1910 telegrams also
  put "06" between groups, as here; whether that is a shared punctuation convention or more is open.

## 5. Prior work

- The decodes of the time are on the forms, so the readings are not new. No printed decipherment was found in one web search
  (Venceslau de Lima, telegrams to Manuel II, the 1909 journey, Medina, Bussaco); editions of Manuel II's or Venceslau
  de Lima's papers were not searched.
  What is new here is the transcription, the dating and direction, the word-count check, the 261 code values, and
  the corrected readings.

## Corrections to catalogue entry 409

- "ten telegrams, some in cipher": nine telegrams on eleven forms; eight carry code (one of them only four groups),
  one is in clear.
- "no decipherment noted": the receiver's pencil decode stands above nearly every group.
- "Government-to-king telegrams in the 1909 cabinet crisis": they concern the King's state visit to Spain, France and
  England of November-December 1909 and his return journey (route, toast, decorations, reception in Lisbon).
- Place "Lisbon": Lisbon -> Madrid (Palacio Real) and Lisbon -> Paris (Hotel Bristol).

## Read bar recount and check of PR #570 (14 Nov 2026): m0011 read in part

Brice Dudout (`VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`) re-ran the decode from `code_values.tsv` and the
eight transcriptions: 409 code items in the order of the decryption files, 409 of 409 values equal to the glosses.
Re-run here: the same.

He also showed that the `read_share` values recorded on 27 Oct 2026 (0.957 to 1.0) were shares of code items with a
gloss (m0011: 97 of 101), not shares of words, and that the pass which applied the README read bar to every reading
was never run on this target. `research/reading_audit/v10_relabel.py` on the reading files gives 0.868 to 0.973, but it
counts as holes the 31 words the readings supply in brackets for readability and which stand for no code group:
articles and prepositions the telegraphic style leaves out (`[o]`, `[a]`, `[da]`, `[vá]`), the signature place `[Lima]`,
and the expansions of abbreviated code values (`Pres[idente da]`, `G[rã-]C[ruz da]`, `[de Honra]`; the code book has
"Pres. Republica" and "G. C. Legião"). Those are not words of the telegrams, so they are left out of both the words
and the holes. What remains as holes are the unread groups and the doubt marks `[?]`:

| telegram | words | holes | share | recorded before (items) |
|---|---|---|---|---|
| m0001 | 36 | 0 | 1.0 | 1.0 |
| m0005 | 37 | 0 | 1.0 | 1.0 |
| m0007 | 110 | 1 | 0.991 | 0.975 |
| m0009 | 65 | 2 | 0.970 | 0.957 |
| **m0011** | 104 | 7 | **0.937** | 0.96 |
| m0014 | 49 | 0 | 1.0 | 1.0 |
| m0018 | 103 | 2 | 0.981 | 0.989 |
| m0020 | 79 | 3 | 0.963 | 0.985 |

Re-run here: the same figures. **m0011 is under the 95% bar and is now read in part** (three groups with no usable
gloss, the open gloss of 43243, the doubtful *Hen[daya?]* and two doubt marks on glossed words); the other seven stay
read, and the target as a whole is read in part. `read_share` now holds the word figures of this table. Counted with
the supplements as holes (the unchanged v10 measure), m0009 (0.926), m0014 (0.868), m0018 (0.935) and m0020 (0.878)
would fall under the bar as well; that reading of the rule is not applied here, because the supplied words answer to
no group of the telegram.

Not checked: the DigitArq scans (the faint glosses of m0009, m0011 line 7 and m0020). The decryption files mark more
glosses as doubtful (`?`) than the readings carry as `[?]`, for example *Tudo ?* and *Escrevo ?* in m0001 and six
in m0020; the readings were not re-marked from them.

## Remaining gaps

- m0007: 50667 - blocker: no-key-material. Circled by the receiver, who wrote "uma palavra indecifravel"; single
  occurrence, and the code is two-part, so no bracketing.
- m0011: 595191 - blocker: no-key-material. Garbled six-figure group, underlined, no gloss.
- m0018: 33125 - blocker: no-key-material. Underlined, no gloss; single occurrence.
- m0011 line 7: 85178, 70706, and the gloss of 43243 - blocker: illegible. Faint pencil ("Tratando", "rendoso",
  "dep.." [?]); the scan does not show more.
- m0009: 18703, 10586 - blocker: illegible. Faint pencil ("comp..são", "Th.." [?]).
- m0020: 83636 - blocker: illegible. Gloss read "o Rojo", "o Rozo" or "o Bojo"; 05068 and 19313 are read with doubt.

## Escalation

- [x] siblings: all 21 images of M09 examined; the clear telegram m0003-m0004 is transcribed in related_clear.md
- [x] clear-pages: the decodes are on the forms themselves; no separate decode cards in M09
- [x] known-keys: the codes of carlos1903, sabugosa1910, manuel1910 and hintze1903 compared; no group shared
- [x] print: one web search (Venceslau de Lima, telegrams to Manuel II, 1909 journey, Medina, Bussaco): nothing on these
  telegrams; the published correspondence of Manuel II was not searched
- [x] key-rebuild: 261 values from the glosses; the code is two-part (order test), so no bracketing of the open groups
- [x] retry: every open group was looked up among the 261 values; none recurs with a gloss elsewhere except 43243,
  which is "da" in four telegrams but carries a different gloss in m0011 and stays open there

## Files

- `m0001_*`, `m0005_*`, `m0007_*`, `m0009_*`, `m0011_*` (with m0012), `m0014_*`, `m0018_*` (with m0016), `m0020_*`:
  transcription, group-by-group decryption with the pencil glosses, reading (Portuguese) and translation (`_en.md`)
- `groups.py`: every group with its gloss and flag, strip line by strip line, and the controls; `groups_output.txt`
- `code_values.tsv`: the 261 values with occurrences, telegrams, flags and notes
- `related_clear.md`: the clear telegram of 9 Nov 1909 (m0003-m0004)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Sidónio Pais, Portuguese minister, Berlin, to Gonçalo de Vasconcellos, in charge of the Portuguese consulate, Hamburg, 28 February 1916](https://www.ww1ciphers.com/m/7443). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.
- [Sidónio Pais, Portuguese minister, Berlin, to Gonçalo de Vasconcellos, in charge of the Portuguese consulate general, Hamburg, 29 February 1916](https://www.ww1ciphers.com/m/7444). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.

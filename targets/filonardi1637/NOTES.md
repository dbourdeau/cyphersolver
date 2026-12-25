# Cardinal Francesco Barberini to Mario Filonardi, nuncio in Poland, 1637: papal cipher, system A (Carpentras, Inguimbertine, Ms 437)

Status: already solved, key UNVALIDATED (Brice Dudout, 2 Dec 2026). Every letter carries its contemporary decipherment, so the content is existing. Our key v2 FAILED its one pre-registered held-out test (character agreement 0.693 < 0.85; margin over the best of 200 controls +0.294 < +0.30). It is recorded as an **unvalidated reading**, at Brice Dudout's request. Reading sheet v3 (3 Dec 2026: key v2 plus the proposals of an independent reading by Fable, Anthropic API, and decoder v3; no new measure): **57.3 % of the cipher words are sure** (654/1,141; v2 55.6 %; spent f. 188: 60.5 %), under the 95 % rule. For reference only, sure + probable letters: 79.4 % (v2 72.8 %). System B (ff. 200-201r, 219-221r) is not read.

Maintainer review (round 12, 5 Dec 2026): filed as **decoded, not read** (class `not read`, key work recorded, unvalidated). The sense of every letter comes from the contemporary decipherments pasted with it, not from a validated key, and 57.3 % of the cipher words are sure (probable words are holes). The conditions of use of the photographs are still unanswered (see Remaining gaps).

Update, 22 Dec 2026: key v4, rebuilt by full alignment, failed a new test on the spent f. 188 (0.808 < 0.85); key v5
gives 76.7 % of the words letter for letter. Still unvalidated (section "Keys v4 and v5").

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Images: **Bibliothèque-musée Inguimbertine, Carpentras.** Working photographs were ordered from the library (order
SBM/26.[261], received 2 Dec 2026, paid by Brice Dudout). The library's reuse form has not been signed, so **no image,
crop, thumbnail or image link is in this repository**. View file names in the frozen notes only say which photograph
was read.

## The documents
Carpentras, Bibliothèque-musée Inguimbertine, **Ms 437** (Peiresc-circle holdings): original letters of Card. Francesco
Barberini, nephew of Urban VIII and head of the Secretariat of State, to **Mario Filonardi**, nuncio in Poland,
March-December 1637. Ciphered passages inside clear letters; for several letters a contemporary decipherment is pasted
with the cipher. Four letters in **system A** are used here:

| letter | cipher | contemporary decipherment | role |
|---|---|---|---|
| 12 May 1637 | ff. 87r-87v | f. 88r (abridged, begins mid-sentence) | v1 test, then construction of v2 |
| 16 May 1637 | ff. 92r-92v | f. 93r | construction (v1 and v2) |
| 10 Oct 1637 | f. 174r | f. 174v | construction of v2 |
| 7 Nov 1637 | f. 188r | f. 188v | **held out**, measured once with v2 |

Content (from the contemporary decipherments): Władysław IV's wedding of 1637 and his request that the Archbishop of
Gniezno be made a cardinal to bless it (ff. 87/88, 92/93); the protectorship of Sweden after Cardinal Magalotti's death,
with Cardinal Sant'Onofrio put forward (f. 174); the nuncios' claim to precede the King's brothers, citing the Danish
ambassador, and the request to keep heretics out of the royal chapels, referred to the Holy Office (f. 188). English
translations or summaries in `reading.md`.

## Prior work: the content is EXISTING
- The contemporary decipherments are on the pieces themselves (ff. 88r, 93r, 174v, 188v).
- Not checked: DECODE (RecordsView not opened), the edition *Acta Nuntiaturae Polonae* vol. XXV (Marius Filonardi),
  which probably prints these letters from the clear minutes, and the minutes in BAV, Barb. lat.
- This repository (catalogue.json, research/leads.json, unsolved.htm, targets/, open pull requests and issues, main of
  2 Dec 2026): nothing on Carpentras, Inguimbertine, Peiresc or Filonardi. Nearest: `ceva1632` (Barberini to Ceva,
  Paris, 1632-34, Lasry's key), catalogue no. 880 and lead no. 2204 (Bichi): same Secretariat, other nunciatures. The
  Ceva key does not read system A as it is.

We claim **no new text**. The only possible contribution is the key, and it is not validated.

## The key (`dudout/cle/KEY-SYSA-v2.json`), UNVALIDATED
- Continuous digits, no separators. **The digit 6 is a null** (removed before decoding).
- **75 two-digit tokens**: 64 letters (with homophones), syllables and digraphs (de, di, del, ne, per, con, non, che, re,
  io/tio, st, se/sse, si, in, mi, ma, qu, al, car, il, no, to) and 11 nulls (10-15, 17, 18, 31, 81, 83).
- **7 three-digit nomenclator codes**: 337 cardinal, 529 legato, 294 arcivescovo, 853 Sua Maestà, 934 Vostra
  Signoria, 339 Card. Antonio, 477 chi.
- Decoder: dynamic programming over two- and three-digit tokens with log-frequency weights (`dudout/tools/v2/m3.py`,
  `decode3`).
- Built on ff. 92/93 (whole), 87/88 and 174 by alignment with the contemporary decipherments; f. 188 was frozen before
  the build and never decoded before the measure.

## Protocol and the two failed tests (everything in `dudout/`, see `dudout/README.md`)
1. **Blind transcription** of ff. 92r-92v by two agents with no key and no clear, frozen (freetsa 17:51:52 GMT); clear of
   f. 93r frozen (18:09:40 GMT). A first EM attack failed (`ANALYSE-SYSTEME-A.md`, superseded once the null 6 was
   found).
2. **v1**: key of 66 tokens, no nomenclator, built on ff. 92/93 only. PREREG stamped 18:43:22 GMT; one measure on
   ff. 87 → 88r: **0.564**, controls max 0.219 → **FAIL** (bar 0.85). Declared deviation: a repeat statistic had first
   run over the whole f. 92 stream, held-out part included, and showed that "Sigismondo" recurs there; no value was taken
   from it. The PREREG says 72 tokens for 66 (writing error).
3. **v2**: held-out f. 188r (blind transcription, agent E) and its decipherment f. 188v (agent R) frozen and stamped
   **19:40:57 GMT**, before key v2. Key v2 and tools stamped in the PREREG at **19:59:41 GMT**. Metric adapted and
   declared in advance: clear passages inside the cipher reinserted, abbreviations expanded. One run
   (`tools/v2/run_f188.py`):

| | value | criterion |
|---|---|---|
| character agreement | **0.693** | ≥ 0.85 → **no** |
| 200 permuted keys (seed 1637) | max 0.399, mean 0.313 | |
| margin over best control | **+0.294** | ≥ +0.30 → **no** (by 0.006) |
| verdict | **FAIL** | |

The controls are high because long nomenclator codes ("cardinalantonio", "uostrasignoria") and the reinserted clear
(about 90 letters) are shared by key and controls; this effect of the declared metric was not tuned after the fact.
**No untouched system-A pair is left** in the photographs, so no further independent test is possible here. Brice
Dudout decided to record the result as an unvalidated reading rather than run anything else.

## Keys v4 and v5 (22 Dec 2026): rebuilt by full alignment, test failed again
The earlier keys were weak because the alignment was partial. Aligning every digit of ff. 92, 87 and 174 with the
contemporary decipherments (`dudout/v4/tools/al.py`, `al2.py`; photographs not opened) shows a more regular system:
- the groups 10-19 are nulls and mostly **fall between words**;
- 87 = et, 77 = chi, 78 = gli, 83 = dal, 85 = nel, 62 = men;
- three-digit codes stand for whole words: 775 Re, 777 Re di Francia, 779 Re di Polonia, 785 Regina, 787 Regno,
  335 Cardinalato, 294 Arcivescovo di Gnesna (not only "arcivescovo"), 730 Sua Santità / Nostro Signore, 499 Imperatore,
  833 Signor (so 341 / 314 are not codes), 257 quanto, 255 quando, 254 questo/a, 253 quel, 250 qualche, 249 quale/i,
  247 poiché, 237 mentre, 225 fatto/a, 222 essere, 208 come, 205 bene.

**Test.** Key v4 (no value from f. 188) and its decoder were hashed locally before one run on f. 188, with the metric, the
controls and the bar of v2. The page was **not untouched**: v2 had been measured on it, and the notes above quote it.
Agreement **0.808** (v2: 0.693), best of 200 permuted keys 0.491, margin +0.318. Bar 0.85: **FAIL**. The key stays
unvalidated.

**After the test**, ten codes were read on f. 188 (282 Ambasciatore, 385 Congregatione, 498 heretici, 550 Ministri,
577 negotiato, 578 negotio, 702 Offitio, 807 Roma, 848 stato, 203 ancora) and added as key v5, never measured. Words that
the key gives letter for letter: **871/1,135 = 76.7 %** (sheet v3: 57.3 %), in-sample; f. 188 with v4 alone 116/163 =
71.2 %. Still under 95 %, and filed as before: decoded, not read. The f. 87 cipher is fuller than its abridged
decipherment, so part of its missing words are differences of wording. Files: `dudout/v4/README.md`.

## Reading sheet v3 (3 Dec 2026): Fable's proposals integrated, decoder v3 (no new measure)
At Brice Dudout's request (3 Dec 2026), the proposals of the independent reading by Fable (Anthropic API, run of
2 Dec 2026, below) are taken as inputs and integrated wherever they improve the reading, without a new measure and
without changing the status. Letters that only a Fable value gives are classed **{probable}**, never sure ("independent
reading by Fable (Anthropic API), not checked by a person"). Files: `dudout/cle/KEY-SYSA-v3.json`, `dudout/tools/v3/`
(`m4.py` decoder, `fiche3.py` sheet, `build_key3.py`, `LISEZMOI-v3.md` method note written before computing, with one
declared deviation), `dudout/fiche/LECTURE-notee-v3.md`, `.json`, `dudout/DECODE-v3.txt`.

- **Key v3** = key v2 + 70 = la, 72 = da, 78 = gli, 71 = a (weak), 62 = men (the 6 is not a null before this 2),
  338 = Cardinal S. Honofrio (spelling of 174v), 282 = Ambasciatore, and **both** 341 and 314 = Signor.
- **Set aside**: Fable's view that one of the two Signor transcriptions (341 / 314) must be wrong. The blind plate
  (4/4 controls) confirmed both as transcribed, so both codes get the value (a writer's slip). Nothing else contradicts a
  sure sign or a contemporary gloss.
- **Decoder v3**: the stream was already continuous across lines; the fault was the parity choice. Decoder v3 adds a
  character trigram model (as a ratio to the unigram model, λ = 1, beam 40) learnt on the contemporary decipherments of
  the construction pages only (93r, 88r, 174v; not 188v), and reads 62 on the raw stream. Declared deviation: the first
  try with the raw trigram score lowered coverage (it favoured nulls); one fix (ratio form), no other variant tried.
  Fixed: 853 taken for 338, Signor, Ambasciatore, syllables 70/72/78. Still wrong: 337 inside "evento" (174r.12-13),
  477 not taken in "richiesta", 339 taken inside "Cappelle Regie", 62 read "men" where the clear has "bene" (f. 188).

Counted by the owner's rule of 19 Nov 2026 (a probable word is a hole; `dudout/tools/v3/mots_surs.py`,
`dudout/fiche/MOTS-SURS-v3.json`):

| page | role | cipher words | **sure words v3** | sure words v2 | for reference only: sure + probable letters v3 (by a Fable value alone) |
|---|---|---|---|---|---|
| ff. 92r-92v → 93r | construction | 369 | **222 = 60.2 %** | 217 | 82.0 % (35 letters) |
| ff. 87r-87v → 88r | construction; abridged reference | 418 | **215 = 51.4 %** | 202 | 73.6 % (55) |
| f. 174r → 174v | construction | 187 | **116 = 62.0 %** | 120 | 85.5 % (71) |
| f. 188r → 188v | held out in v2, spent | 167 | **101 = 60.5 %** | 95 | 80.9 % (47) |
| all | | 1,141 | **654 = 57.3 %** | 634 = 55.6 % | 4,381/5,521 = 79.4 % (208) |

Sure letters: 3,976/5,521 = 72.0 %. On f. 174 the sure words drop (120 → 116): letters now given only by a Fable value count as probable. No page reaches 95 %; the key stays UNVALIDATED. f. 188 is outside
key v2 and the language model but already spent, and 282 (and 72 through "Danimarca") come from it: its figure is no
evidence. Indicative character agreement on f. 188 (not a measure): 0.693 (v2) → 0.722 (decoder v3, key v2) → 0.787
(decoder v3, key v3).

## Reading sheet v2 (after the measure) and Daniel Bourdeau's 95 % rule
`reading.md` (from `dudout/fiche/LECTURE-notee-v2.md`, rules fixed before counting): each letter of the contemporary
decipherment over the cipher runs is classed sure / {probable} / [restored] / ‹unresolved› by how key v2 reads the
cipher. ‹unresolved› text comes only from the contemporary decipherment.

| page | role | letters | read by sense (sure + probable) |
|---|---|---|---|
| ff. 92r-92v → 93r | construction | 1,813 | 77.6 % |
| ff. 87r-87v → 88r | construction; abridged reference | 1,997 | 67.6 % |
| f. 174r → 174v | construction | 904 | 77.0 % |
| **f. 188r → 188v** | **held out, read after the test** | 807 | **70.0 %** (545 sure, 20 probable, 80 restored, 162 unresolved) |
| all | | 5,521 | **72.8 %** (words fully read: 686/1,141 = 60.1 %) |

No page reaches 95 %. Construction pages are in-sample, so optimistic. Most losses: names and terms missing from the
rebuilt nomenclator (Nostro Signore, Gnesna, Ambasciatore, Ministri, Congregatione, Sant'Onofrio, Santa Sede), rare
tokens without value, and segmentation drift after a doubtful digit.

## After the measure: Fable proposals (2 Dec 2026; integrated in sheet v3 on 3 Dec, NOT measured)
One advisory run of Claude Fable 5.2 by API ("advanced image analysis" module), 2 Dec 2026, on the system-A texts and
16 private thumbnails of ff. 174r and 188r (system B not sent; no held-out text exists any more). Its image analysis was
very partial; its input is mostly textual alignment. Key v2 and its measure are unchanged; the proposals are integrated in key v3 and sheet v3
(above), as probable readings; the status is unchanged.

| value | proposal | support given by Fable | strength |
|---|---|---|---|
| 70 | la (v2: l) | coverage +0.021 on 92+87+174; 40 permuted controls max +0.001 | several letters |
| 72 | da (v2: d) | with 70; "Danimarca" = 72 59 04 99 34 53 02 (188r.03) | several letters |
| 62 | men (the 6 is not a null before this 2) | "espressa-62-te" (f. 92), "destra-62-te" (f. 87) | two letters, no own control |
| 78 | gli | "e-78 stette" = egli (174r.02) and one f. 92 context | probable |
| 338 | Card. Sant'Onofrio | 3 times in f. 174 | one letter |
| 282 | Ambasciatore | 2 times in f. 188 (spent) | one letter |
| 341 or 314 | Signor | 174r.01 "…8334133…" vs 174r.04 "…8331433…" | see the plate below |
| 71 | a | f. 87 only, no gain | weak |

Still unknown: 41 (12 times in 4 letters), 01, 51, 91, 19. Fable's indicative coverage gains (f. 188 0.693 → 0.751)
are **not a measure**: f. 188 was already spent. Decoder faults it noted (not key faults): tokens across line ends,
three-digit codes taken inside words (337 in "evento", 529 in "proposito", 853 for 338), 477 not chosen in "richiesta".

## Sign checks
Blind sign plate `dudout/planche-0212/` (2 Dec 2026), answered by Brice Dudout. Rule v1 hashed 22:49:55 CET before any
thumbnail; rule v2 (five boxes re-cut) hashed **22:50:52 CET** before any answer (`REGLE-SELECTION-v2.sha256`,
`98be59b6…85d5`); answers exported 21:58:12 UTC (22:58 CET). Options were digit shapes (1/4/7, 5/8/3, б/0/5) cut from
sure readings of the same hand; one boxed digit per question; no value or reading shown.
- 9 target digits: 14/41 of 174r.01 (ranks 39-40) and 174r.04 (ranks 55-56); the extra 5 of 188r.02 (rank 45); the
  lone 4 of 188r.10 (rank 76); the 6 of "6 2" at 188r.12 (rank 3), 174r.05 (rank 12), 188r.08 (rank 5).
- 4 hidden controls, **4/4 passed**.
- Result: **all 9 as transcribed**. Signor is spelt 341 once and 314 once (a writer's slip), so the plate does not
  decide between them; the 5 and the 4 are real (null or writer's error); the 6 of each "6 2" has the same shape as the
  null 6, which neither supports nor refutes "62 = men".
- **Nothing changes** on the plate's own account: the v2 sheet stays at 72.8 %, the status stays unvalidated (sheet v3,
  above, is a separate step).

## Transcription doubts
- 174r.01 ranks 39-40 and 174r.04 ranks 55-56 (14/41) - read: as transcribed; checked: blind plate (above); two real
  spellings of one word.
- 188r.02 rank 45 (a 5 after 77 = Re) and 188r.10 rank 76 (a lone 4) - read: as transcribed; checked: blind plate;
  null or writer's error.
- 188r.12, 174r.05, 188r.08 "6 2" - read: 6 as null; checked: blind plate (same shape as the null); value of "62" open.
- Other doubtful digits are marked `{a|b}` or `(?)` in the frozen transcriptions; the decoder took the first reading.

## Remaining gaps
- Keys v2 and v4 failed their tests and no untouched system-A pair is left - blocker: no-key-material; a new system-A letter
  of this nunciature with its decipherment would allow one new pre-registered test.
- Nomenclator names and titles (Nostro Signore, Gnesna, Ministri, Congregatione, Santa Sede), rare tokens 41, 01, 51,
  91, 19 - blocker: open-codes; Fable's proposals now in key v3 as probable values.
- System B (ff. 200-201r, 219-221r; decipherments probably on 201r and 221r) - blocker: not-attempted.
- Decoder v3 done (3 Dec 2026, reading aid, not a test); left: 337 in "evento", 477 in "richiesta", 339 in
  "Cappelle Regie" - blocker: not-attempted.

- Conditions of use of the Inguimbertine photographs (order SBM/26.[261]) - blocker: not-attempted. At the 4-day mark
  (3 Dec 2026) the maintainer had asked, twice, for the conditions that came with the order and whether analysis with an
  AI service falls within them (CONTRIBUTING, "Conditions of use of the images"), because 16 thumbnails of ff. 174r and
  188r went to Fable by API while the reuse form is unsigned. No answer was given. No image is in the repository; until
  the conditions are quoted, no page, image or further API run on these photographs.
- DECODE and *Acta Nuntiaturae Polonae* XXV (a surviving key or a printed text would change the picture) - blocker:
  not-attempted; DECODE to be searched by the maintainer before any write-up.
- Local file paths (`/Users/...`, `/Volumes/...`) remain in frozen, hashed scripts and specs (`tools/segs.py`,
  `tools/cvit.py`, `tools/v2/data.py`, `planche-0212/`); they were left unedited so that the stamped manifests still
  verify. They point to files that are not in the repository.
  The v4 tools have none: one line was changed after the run (`dudout/v4/README.md`).

## Escalation
- [x] siblings: `ceva1632` (same Secretariat, 1632-34) checked; its key does not read system A as it is.
- [x] clear-pages: the contemporary decipherments on the pieces were used to build the key and as the reference.
- [ ] known-keys: Barberini-era nunciature keys in the BAV or the Archivio Apostolico not searched.
- [ ] print: *Acta Nuntiaturae Polonae* vol. XXV not checked.
- [x] key-rebuild: v1, v2 and v4 failed their tests (declared; v4 on the spent f. 188).
- [n/a] retry: no untouched pair left in the photographs.

## Credits
Bibliothèque-musée Inguimbertine, Carpentras (photographs ordered and paid for by Brice Dudout; images not reproduced).
Contemporary decipherments on the pieces. Brice Dudout chose the target, set the rules (blind transcription, key frozen
and stamped before a single measure, Daniel Bourdeau's 95 % rule, images kept private), decided to record the failed key
as an unvalidated reading, and answered the blind plate; the transcription, keys, measures, reading sheet and write-up
were done by Claude Opus 5.5 agents; an independent reading by Fable (Anthropic API, one run) gave the proposals above,
integrated as probable readings in sheet v3.

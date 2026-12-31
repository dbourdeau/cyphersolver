# agad130: a turning-grille (Fleissner) letter to Father Betański?, 22 October 1766? (AGAD 1/338/0/1/130, scans 5-6)

Status: read in part (14 Dec 2026). Contributed by Brice Dudout (with Claude Opus 5.5 agents). The turning grille is
recovered from the letter itself (its verso shows the holes) and confirmed by a pre-registered test on the uncorrected 86-mark grille (p < 0.001
against 1,000 control grilles). The reading builds coherent French sentences: 388 of 407 letters (0.953) are read as sure or
probable, but by the README read bar (words; probable words and supplied letters are holes) the share is 50/81 = 0.617.
No image is in this folder.

## The document

AGAD Warsaw, fonds 338 (Zbiór Anny z Potockich Ksawerowej Branickiej), unit 1/338/0/1/130, scans 5 and 6 (one leaf,
recto and verso): https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/28223837. Catalogue 1580 ("Letters to
Father Betański, partly in cipher") lists 130 among the units with no decipherment noted. The unit has 7 scans: 1 and 7
are archive covers, 2-3 another letter (see below), 4 blank, 5-6 this leaf.

- **Heading** (clear, above the grid of the recto): "22 me Octob. 17?2". The month is written out; the last digit is
  a 2 (both transcription passes and the first hostile review); the third digit is a looped figure, read 0 by pass A
  and 6 by pass B, not legible.
- **Date from the content: 1766 probable.** The King imposes *pluralité* (majority vote) against Petersburg and
  Berlin, which admit it only for economic matters and reserve war, taxes, army, treaties and alliances to unanimity.
  That is the reign of Stanisław August (from 1764): 1762 (Augustus III) and 1702 are excluded; the Sejm of 1766
  (opened 6 October 1766), where the Russian and Prussian envoys (Repnin, Benoît) fought the extension of plurality,
  fits best; the Sejm of 1767 (opened 5 October 1767) is not excluded. The heading's "2" and the content do not agree;
  either the heading is a slip, or the third and fourth digits are misread. Not settled.
- **Writer: unknown. Addressee: probably Father (abbé) Betański**, the person of the unit. Not stated on the leaf.
  The clear letter of scans 2-3 ("mon cher Abbé") names M. Benoît (Gédéon Benoît, Prussian minister at Warsaw) and a
  M. Szuszkowski; nothing makes either of them the writer of this leaf.

## What it says

The Courts of Petersburg and Berlin grant plurality only in economic cases; declarations of war and all other political
matters must have unanimity. Despite these prescriptions the King persists in using plurality without exception and
"will accept no old taxes, but the new ones, the increase in the army, the treaties, the alliances" (not fully
understood). On the verso, after a gap: "... restriction; and [l']on knows that since the 15th many votes have been
bought at the rate of 500 ducats one ...". `reading.md` (French) and `translation.md` (English).

## The cipher

A **turning grille** (Fleissner) of 18 x 18 cells with 81 holes, one in each orbit of the square under rotation by 90
degrees (`key.tsv`). The recto is filled through the four positions; the verso was written through one position only,
so its filled cells show the holes. The recto is read in the order 0, 2, 1, 3 (the measurement found the cycle
[2, 1, 3, 0]); this is not a simple sequence of quarter turns (180, then 270, then 180 degrees) and is not explained.
`decode_grille.py` reads `transcription.txt` and `key.tsv`, rebuilds the grille from the verso as a check and writes
`decryption.txt` (unedited).

**The corrected grille G0.** The verso has 86 marks. Six are outside the grille: e (0,17), u (1,16), l (2,15), e. (3,2),
a blue-grey stroke (11,16) and an oval (15,11). All six fall in position 3, and the four letters e, u, l, e. are exactly
the first four holes of position 3 in reading order, as if the writer began the verso with the grille still in the last
recto position (a false start); their text "e u l e." is not explained. One hole, (15,15), has no visible letter on the
verso (a faint hairline at most). G0 = the 86 marks - the 6 + (15,15) = 81 holes, one per orbit (checked by the script).
Each of the six choices is fixed by the recto, independently of the verso: swapping any of them for its orbit partner
spoils 3 or 4 recto cells (first hostile review).

**Not the key of letter 446.** The key of letter 446 (the reciprocal alphabet with which Prabal Gupta read no. 131, issue
#331, `targets/agad131/`) was tested on all four cipher blocks of units 130 and 143 and rejected (H1 below). No. 130 is a
transposition of plain French letters, not a substitution; it does not depend on that key.

## Measurement (pre-registered)

The pre-registration (PREREG, in French) was written before any systematic transcription and before any key was applied.
Its SHA-256 manifest (PREREG.md `a7bcfc12…182a`, key446.tsv, the French bigram corpus, measure.py; manifest
`b0a632eb…bc27`) was timestamped by DigiCert (RFC 3161) at 08:05:06 GMT, 14 Dec 2026. It was not posted on the freeze
registry #1023. One run of measure.py, 14 Dec 2026. The PREREG, its manifest, the DigiCert .tsr/.tsq files and measure.py are not in this folder, so the p < 0.001 result below cannot be checked from the repository (maintainer note, 14 Dec 2026); only the decryption is reproducible (`decode_grille.py --check`):

- **H1, key 446 unchanged** (French bigram score per letter, against 1,000 random 12-pair reciprocal keys, seed 1412):
  rejected on 130 v.2-3, 130 v.5, 130 v.6 and 143 v.3 (decrypted score below the raw text and below the 99th percentile
  of the controls in every block).
- **H2, turning grille taken from the verso**, the 8 orientations and 24 orders chosen by the bigram score: score
  -2.659 per letter against 1,000 random grilles (one hole per orbit, each with its best of 8 x 24 variants, seed
  1412): control maximum -2.949, median -3.108; **p < 0.001** (no control reached the grille's score). H2 retained
  (rule p < 0.01).
- The motive for H2 is declared in the PREREG: before the freeze, the filled cells of the verso had been seen to give
  French ("que depuis le 15...").

## Deviations from the pre-registration

1. **Arbitration of the two passes was mechanical**, not a third look at the image before the measure (rule: same
   letter kept; else the pass without "?"; else pass A).
2. **A third blind look at 67 cells** (the A/B divergences and the cells where the reading breaks; a fresh Claude Opus
   5.5 agent, cell crop and the two readings, no plain text) was made **after** the measure; its results enter the
   reading as marks, not the transcription.
3. **The reading by sense was made by the agent of the thread**, who knew the score, not by a fresh agent as the PREREG
   required.
4. **The control grilles had 81 holes** (one per orbit), not "the same number of holes" as the grille measured (86).
5. **The read share is computed on the corrected grille G0** (81 holes), fixed after the measure; the measure itself used
   the uncorrected 86-hole grille, as the PREREG forbade hand corrections. The p-value is therefore conservative for G0.
6. Counting rule declared after the measure: a blank hole counts as a letter only where the sense needs one ((3,0),
   (15,0), (15,1), (16,0) are counted as restored; (0,0) and (17,0) are not counted).

## Reading and counts

Notation (letter by letter): sure / `{probable}` / `[restored]` / `‹unresolved›`.

- **Letters (the PREREG measure):** 407 letters: 365 sure, 23 probable, 16 restored, 3 unresolved; **388/407 = 0.953**.
  The threshold is crossed narrowly: **387/407 = 0.951 without the human sheet AG1**; 0.946 if the
  two blank holes are counted (387/409) or if {et} (17,10) is dropped (385/407); 0.949 with the sheet and the blank holes (388/409).
- **Words (README read bar):** 81 words: 50 sure, 14 with a probable letter, 17 with a restored or unresolved letter;
  **50/81 = 0.617** (0.790 with probable words). This decides the class: **read in part**.

## Human sign check (sheet AG1, 14 Dec 2026)

Brice Dudout answered a blind shape sheet of 4 questions: one boxed cell per question, thumbnails of shapes only (from
this leaf and from the sister letter 129), no reading shown. Selection rule, thumbnails and the answer key of the
controls were frozen before any answer (SHA-256 manifest). Controls: (5,13) P and (6,7) d, **both answered correctly**.
Target cells: (2,8), answered "cursive R" (from 129): [R] becomes {R}, 387 -> 388 letters; (17,10), answered "et" (the
"et" of the clear text of 130 v.3): {et} confirmed. Limit: for (2,8) no thumbnail of the "2-shaped Q" that all three
transcription readers saw, nor of the legged R of the isolated cipher letters, was offered (only "other"). With 2 target
signs (fewer than 8), this sheet is recorded as a solution step and here, not as a `sign_check`.

## Transcription doubts

Every marked cell, with the reading kept and the ground. A = pass A, B = pass B, C = third blind look. Checked: image
(A, B, C), decode; no independent outside transcription exists.

- (2,8) recto - read: {R}; checked: image, decode, sheet AG1; A, B, C all read Q ("2-shaped capital Q"); the sense wants
  "le Roi"; Brice Dudout picked the cursive R of letter 129 blind (Q not offered as a thumbnail).
- (17,10) - read: {et}; checked: image, decode, sheet AG1; A d, B et?, C d (doubtful, "e+t ligature possible"); an e-loop
  and a crossed t-stem; the seven other d's of the grid are ∂-shaped with no crossbar; Brice Dudout picked "et" blind.
- (0,1) {L}, (0,6) {p}, (9,1) {p}, (1,13) {r}, (0,9) {r}, (5,10) {r}, (4,5) {s}, (11,11) {l} - read as marked; checked:
  image (A, B, C), decode; the z-shaped sign is the writer's round r (C read r blind each time); (0,6) A P?, B l, C P;
  (9,1) A R?, B P?; (4,5) A r, B s?; (11,11) A e, B l, C l; (0,1) a blotted capital, A L?, B C?.
- (14,1) o, (14,7) r, (17,5) r, (2,7) g, (7,16) l, (12,4) a, (14,5) r, (8,8) x, (11,14) t, (0,14) s, (0,16) c, (13,2) é -
  read: probable; checked: image (A, B, C); one pass or C disagrees (B a, x?, n, q, t, d?, x?; A z?, 4?, r?; C ç, no
  accent on (13,2)).
- (3,0) [e], (15,0) [c], (15,1) [t], (16,0) [l] - restored; checked: image; holes at the damaged left edge, empty or
  faint at the third look ((15,0) transcribed r, (15,1) i, (16,0) lost).
- (5,1) [o], (6,0) [g], (6,2) [e] - restored; checked: image; clear letters s, o, a written in holes the verso confirms:
  slips of the writer in "Petersbourg et".
- (2,0) [s] - restored; checked: image; A r?, B s?, C "neither r nor s by shape", a b-like compound sign.
- (4,6) [x] - restored; a clear a in "e[x]e.rcer"; the point after the next e is in the cell.
- (16,1) [n] - restored; C saw the cell empty (the n of the passes belongs to the next column).
- (16,7) [a] - restored; a d read by all three readers, in "[a]lliances".
- (3,2) ‹X›, (8,16) a‹e› - unresolved; a clear X (C: sure) in "anc‹X›iens"; the ligature a+e in "nouvea‹e›ux".
- verso (1,9) [i] - restored; a clear l in "restr[i]ction".
- verso (3,11) ‹U› - unresolved; A b?, B U; the sense wants "l'on".
- verso (5,1) [c] - restored; A z?, B q, C q; the writer spells "scai(s)" without a cedilla in his clear text (130 v.3,
  129 v.3), so c, not ç.
- verso (14,1) [é] - restored; a b (A, B) in "achet[é]es".
- verso (15,12) [d], (15,15) [e] - restored; a θ-like sign (B; A Q?) and a hole with no visible letter.
- verso (17,17) ‹?› - unresolved; a faint trace at the torn edge.
- (9,11) - written à in "l'àugmentation", read a (stated normalisation, not a hole).

## Remaining gaps

- The probable and restored letters above (14 probable words, 17 words with a restored or unresolved letter, of 81) -
  blocker: illegible; slips of the writer and damaged edges; the third look and the human sheet have been used.
- The link between "le." (end of recto) and "restriction" (start of verso), and the four false-start letters "e u l e."
  - blocker: illegible; nothing on the leaf supplies it; a lost sheet is possible.
- The order 0, 2, 1, 3 of the positions - blocker: no-key-material; found by the score, not explained.
- The year of the heading ("17?2" against a content of 1766-67) - blocker: illegible.
- No. 128: 3 of 71 words (*contente*, *Bialystok*, *Rosen*) - blocker: illegible (slips and look-alike signs; the old sheet does not settle them). By the grille alone 11 words are open.
- No. 143: 22 of 134 words with a marked letter, and the closing figures - blocker: workable (a second blind copy from the scan).

## Not in this target (open)

- **130, scans 2-3**: another letter in the same unit (clear French with a block of spaced cells of 1-3 letters, about
  38 lines, before "mon cher Abbé"); not read; no key candidate; key 446 rejected (H1).
- **143, scan 3** and **128, page 1**: open here until 28 December 2026; both are now read in part with the grilles of this folder, see
  "Letters no. 128 and no. 143" below. Before that, Jakub Frąckiewicz (issue #2732, 12 Dec 2026, with Grok 4.7) had made the first
  transcription of no. 128 (17 lines, 312 letters), found French letter statistics and so a probable transposition, and made a provisional
  copy of 12 of the 18 lines of no. 143 (378 letters, not filed). The earlier negative tests of the grilles on no. 128 took one letter
  per cell; the cells hold one to four letters, so those tests could not find the right grille.
- The sister letters 132-136, 138, 140-142 (marked solved in catalogue 1580) were not retrieved (the archive's site refused
  scripted access); 129 was downloaded by Brice Dudout and used only for letter shapes.

## Escalation

- [x] siblings: 129 compared for letter shapes (R, "et", "scais"); 131 (key 446) tested and rejected; 132-142 not
  retrieved.
- [x] clear-pages: the clear text of 130 scans 2-3 and 129 used for letter shapes only; no page is a decipherment of this
  leaf.
- [x] known-keys: key 446 (`targets/branicki1757`, `targets/agad131`) tested on all blocks, rejected.
- [ ] print: not done, kept as an open avenue: the diplomatic correspondence of the 1766 Sejm (Repnin, the King's use of plurality) has not been searched for this letter.
- [x] key-rebuild: the grille is rebuilt from the verso and corrected to G0 (81 holes, one per orbit).
- [x] retry: third blind look at 67 cells; human shape sheet AG1 on the two cells the threshold depended on.

## Credits

- Brice Dudout (L'Europe chiffrée, https://bdudout.github.io/europe-chiffree/): downloaded the scans, set the rules
  (pre-registration, blind passes, hostile reviews, images kept private) and answered the blind shape sheet AG1.
- Claude Opus 5.5 agents run by Brice Dudout: the two blind transcription passes, the third blind look, the
  pre-registration and the measurement, the reading (made by the thread's agent, who knew the score), and two hostile
  reviews by fresh agents that had not made the reading.
- Context: Prabal Gupta read no. 131 of the same series with his key of letter 446 (issue #331, `targets/agad131/`).
  That key does not apply to no. 130 (H1); this reading does not use his work.

## Files

| File | Content |
|---|---|
| `transcription.txt` | the recto and verso grids, 18 x 18, cell by cell (two blind passes, merged) |
| `key.tsv` | the grille G0: the 81 holes of position 0 |
| `decode_grille.py` | rebuilds and checks the grille, writes `decryption.txt` (`--check` compares) |
| `decryption.txt` | the cells under the holes, position by position, unedited |
| `reading.md` | the French reading with letter marks, and the counts |
| `translation.md` | English translation |
| `nr128_*`, `nr143_*`, `nr128_143_decode.py` | letters no. 128 and no. 143: transcriptions, decryptions, readings, translations, and the script that makes the decryptions |
| `nr128_clear_pages.md` | no. 128: the old decipherment (page 3) and the clear end of the letter (page 2) |
| `contributor_readme.md` | the contributor's summary |
| `profile.json` | the target profile |

## Scans 2-3: the 17 x 17 grille (follow-up to the scans 5-6 target)

**What it is.** Another letter of the unit (scans 2-3: clear opening, a block of 38 rows of 17 spaced cells, clear end
with "mon cher Abbé"). The block is a turning grille of 17 x 17 cells, 72 holes plus an unused centre. Grid 1 is on
scan 2 (rows 0-13 only), grid 2 on scan 3 left (full), grid 3 on scan 3 right (rows 0-6 only). The blank cell at
(8, 8) on scans 2 and 3 left is the unused centre.

**Where the key comes from.** Sister letter no. 129 of the same series holds three 17 x 17 grids and, on a separate
leaf in another hand, their period decipherment ("Vous n'ignorez point sans doute le sort du vizir culbuté par la
faction des Russes à Constantinople… le Roi je sçais cela de bonne part", 969 letters). One blind pass of the three
grids (a Claude Opus 5.5 agent, no plaintext) and the plaintext gave the grille by hill climbing on the 72 orbits,
scored by the longest common subsequence with the plaintext. Turn order (0, 1, 2, 3) fails (LCS 162-191 of 300 on
grid 1); (0, 3, 2, 1) fits (268 of 300). The three grids give the same grille independently, 72 of 72 orbits; every
orbit holds by a margin of at least 3 (total LCS 855 of 965 letters). The centre is blank in all three grids. 129 is
not part of this PR (its images are not ours to publish; its reading is the period one).
This step is not reproducible from the repository: only the resulting `s2-3_key.tsv` is shipped, and the derivation from 129, `measure2.py` and the PREREG2 files are not in the folder. The key of scans 2-3 comes from adjacent plaintext (the period decipherment of 129); the key of scans 5-6 is from the ciphertext alone.

**Pre-registration and measurement.** PREREG2 (frozen before the key touched scans 2-3 and before their new
transcription passes; SHA-256 manifest timestamped by DigiCert, RFC 3161, 12:27:24 GMT, 14 Dec 2026; not posted on
#1023). Measure: best French bigram score over 19 pre-declared ways to cut the 38 rows into grids of 17 rows x 4
starting turns: -2.543 per letter; 1,000 random one-hole-per-orbit grilles with the same maximisation: max -2.894,
median -2.986; **p < 0.001**. The same test on no. 143 scan 3 does not apply: that block is not laid out on columns
(another hand, 3 March 1771); it stays unread.

**Declared choices after the measure.**
1. The score chose starting turn 1; this only rotates the four 72-letter slices of each grid. The reading uses turn 0,
   the order of 129, the only order that joins the grids ("deja | a' parler", "mieux que de | brouiller"). PREREG2
   foresaw this choice.
2. Grids 1 and 3 are partial (14 and 7 rows): the writer used only the top rows, in all four turns. The text runs on
   without a break at all step and grid joins.
3. The reading was made by a fresh agent that had not run the measure; a hostile review by another fresh agent
   downgraded 8 sure letters and 7 probable ones and put three dropped cells back in the count; then one rule was set
   for all letters read otherwise than written (restored), which moved the four "f-like glyph = t" letters from
   probable to restored.
4. The two blind passes are by the same model and agree closely; their agreement is not two independent witnesses.

**Transcription doubts (scans 2-3).** 60 of 646 positions differ between the passes (both readings in
`s2-3_passes.txt` and in the A|B lines of `s2-3_decryption.txt`). Cells read otherwise than written are listed in
`s2-3_reading.md` (Weak points).

## Letters no. 128 and no. 143 (issue #4499, added 29 December 2026)

Krzysztof Atlasiewicz, with Claude (Opus 5.6), found that Brice Dudout's two grilles open two more letters of the series, unchanged:
the 17 x 17 grille (`s2-3_key.tsv`, turns 0, 3, 2, 1) no. 128, page 1, and the 18 x 18 grille (`key.tsv`, turns 3, 2, 1, 0) no. 143, scan 3, right-hand page.
`nr128_143_decode.py` gives the decryptions.

| Letter | Words | Holes | Share | Score per letter | Best of 200 random grilles | z |
|---|---|---|---|---|---|---|
| no. 128 | 71 | 11 | 0.845 | -2.173 | -5.255 | 19.3 |
| no. 143, copy made before the key | | | | -3.083 | -4.312 | 12.9 |
| no. 143, corrected copy | 134 | 22 | 0.836 | -2.509 | -4.252 | 17.3 |

The test is the review's own: model `fr-1750-nospace`, random grilles with one hole per orbit (seed 45), each with its best of the 24 orders of the turns.
The author's test with a trigram model gives the same result (-2.38 against -3.27; -2.56 against -2.98 for the copy made before the key).

**No. 128 was already deciphered in its time.** The author reports that page 3 of the unit, a separate sheet in another hand, is a full
decipherment of page 1. The author saw it only after the reading was made and posted. So this is not a first reading, and the sheet is an independent check: 309 of
the 326 letters of the output stand in it in the same order (recounted by the review from the author's copy of the sheet). Two places differ: the cipher has "Mr de Rosen" and "ses esprits", the sheet "Mr Rosen" and "les esprits".

**No. 128, count with the old sheet (31 December 2026).** By the answer to #4889 a word that stands in a clear copy of the same message counts as read. With the sheet on page 3, 68 of 71 words are read (95.8%), 60 by the grille alone. *contente* and *Bialystok* stay open (two letters differ), and *Rosen*, which a blind copy of the sheet marks as doubtful. Rule, word table and limits: `count_2026-12-31/README.md`.

**No. 128, what it says.** The writer, a woman, was very pleased with the news; Mr de Rosen has told the commission all that he saw at Białystok; reasonable people
side with the Grand General. Undated. The author thinks that the writer is Maria Radziwiłłowa, niece of Hetman Jan Klemens Branicki, from a comparison by eye with letters
1/338/0/1/1964 and 1965, which the archive gives to her; probable only, not checked here. The clear pages 2 and 3 and the author's grounds are in `nr128_clear_pages.md`.

**No. 143, what it says.** News of early March 1771 on the Bar Confederation: a protest of the Generality at Vienna about Prussian artillery used against Częstochowa,
French officers with "Mr Murier" (probably Dumouriez), hopes after the fall of Choiseul. No old decipherment was seen; scans 1-2 of the unit were not looked at. The identifications of persons are the author's.

**Limits.** One transcription of each letter, by one AI reader; about seven cells of no. 128 and 42 of 324 of no. 143 were corrected after the text was known.
The scans were not opened by the review. No person has checked the transcriptions or the readings.

The texts are under CC BY 4.0 (licence of 28 and 29 December 2026 in issue #4499). Credits: Krzysztof Atlasiewicz (matching of the keys, transcriptions, readings, translations); Brice Dudout (both grilles); Jakub Frąckiewicz (first transcription of no. 128).

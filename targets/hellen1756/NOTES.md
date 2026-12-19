# hellen1756: W. B. von der Hellen to Frederick II, The Hague, 7 September 1756 (dispatch 72; DECODE R1049; catalogue 214)

Status: in progress (18 Dec 2026: read in part from prinz-ai's issue #2666, about 83% of the cipher words read, not written up; the escalation below is workable)

**Outcome so far (18 Dec 2026): read in part. A partial key (493 written forms) was rebuilt by prinz-ai with GPT-6.3 Astra
(issue #2666) by aligning Hellen's numbered postscript of 12 October 1756 with two contemporary French copies of it,
then transferred to the 7 September dispatch. Key recovered from external plaintext. No 1756 key sheet and no
decipherment of the 7 September cipher has been found.**

Split from `targets/hellen1752` on 18 Dec 2026 under the one-key rule (George Lasry, 14 Oct 2026): hellen1752's notes
said to split the letters per code once a code was identified. The 1756 code is now partly identified; it is not
shown to be the 1752 (R1953) or 1763 code, and the 1751 vocabulary (BL Add MS 32276 f. 44, R4369) does not decode this
letter directly. R1049 leaves hellen1752; catalogue 214 still lists it (see "Catalogue" below).

## Sources

- **KHA copy.** Koninklijk Huisarchief, Prins Willem V, inv. 196; DECODE R1049 (images restricted, not seen by prinz-ai;
  this project's DECODE transcription is `../hellen1752/audit/R1049.txt`, 516 items).
- **Fagel register copy (the reference copy here).** Nationaal Archief, The Hague, 1.10.29 Familie Fagel, inv. 5184,
  scans 94 (right page: "No 72, Dat. 7 Septembre 1756", clear opening, then 11 lines of figures) and 95 (left page,
  31 lines of figures, ending "935. 1085. 60." and a long stroke; the right page starts No 216 of 10 September).
  Public IIIF images: https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/5184/file/NL-HaNA_1.10.29_5184_0094
  and ..._0095.
- **Key source: the 12 October 1756 postscript to dispatch 82.** The figures are in Fagel 5184 scan 159 (left and right
  pages, 659 groups; the French "Le Colonel Lentulus passa ici hier" follows the last figure). The same passage is in
  French in Fagel 5183 scans 109-110 and Fagel 5181 scans 430-431 ("Ayant prié le Duc de Wolffenbuttel ...", the
  warning to Wesel, ending at "congé en forme").

`sept_fagel5184.txt` and `oct_fagel5184.txt` are prinz-ai's transcriptions of the two number passages (one line per
manuscript line, 94R then 95L; 159L then 159R). `oct_french_5183.txt` and `oct_french_5181.txt` are the two French
copies. `key.tsv` is the working key with grades; `positions.tsv` gives every one of the 1,173 positions (514 September,
659 October) with its basis; `R1049_alignment.tsv` aligns this project's KHA transcription with the register;
`reading_fr.md`, `reading_marked_fr.txt` and `reading_en.md` are the reading (`word_evidence.tsv` ties each unit to
its groups); `october_fr.txt` and `october_en.txt` are the 12 October text with its enclosure. All are from prinz-ai's edition
(github.com/prinz-ai/historical-ciphers, commit 206e07733d357a73da349f6e0418ca2801ac084b, folder hellen-1756),
copied unchanged.

## The two copies of 7 September

The register (514 positions) and the KHA transcription (516 items with a closing mark) are the same report: reading
the KHA items 143-516 then 1-142 gives 472 identical legible groups in order (344 in the printed order), 29 with
different legible digits, 8 uncertain. Our hellen1752 audit therefore carries R1049's two runs in the wrong order (the
DECODE page order, presumably); the content is the same letter.

## The key

The October passage was divided against the French copies (507 ordinary alignments, 75 local decisions, 62 weak,
13 conflicts, 2 open). Values were transferred to September by majority of unmarked October uses; a stroke under a
group is taken, provisionally, to drop one final letter per stroke (`961****`, *passe* -> *p*). Grades of the 493 forms:
C (an ordinary October alignment) 275, I (inferred) 100, M (local, weak or tentative) 97, ? (unassigned) 21. A
syllabic nomenclator: letters, syllables, words and titles (e.g. `1451` *défen*, `427` *se*, `112` *cependant*).

## Counts (reproduced 18 Dec 2026)

- `python3 verify.py` in prinz-ai's folder (run here with `python -I`): 514 September groups, 659 October groups,
  493 forms; 472 R1049 matches after reordering; 328 transfers + 137 proposals + 1 restoration = 466 working positions
  (0.907), 31 tentative and 17 open. These are group coverage, not words read.
- `_check_profile.py --measure`: September 514 tokens, 290 distinct; October 659 tokens, 352 distinct.
- **Words read (read bar).** In the edited French of the cipher passage (`reading_fr.md`), counting every word inside a
  bracket with `?` or `…` as unread and every other word as read: 294 of 355 words, **0.828**. This counts as read the
  unbracketed words that rest on I or M values. The stricter layer (`reading_marked_fr.txt`) flags 174 of 339 reading
  units as resting on a non-C value or an editorial change: only 165 of 339 units (0.487) are carried by C values alone.

## Checked against the scans (18 Dec 2026, review of issue #2666)

- Fagel 5184 scan 94 (image hash equal to prinz-ai's `images.tsv`): the clear opening matches their transcription; all
  11 lines of figures (141 groups) read at full resolution agree with `sept_fagel5184.txt`, including `2061` with three
  strokes, `1381`, `1297` and `1103` with one stroke each, and the doubtful `1561` (S70) and `547` (S74).
- Scan 95, lines 1-5 at reduced size agree (including `2028` at S197 and `3113`); the last line is `935. 1085. 60.`.
- Scan 159, left page, last two lines: `1433 929 1115 1153 61 324 55 1480 960 1471 839 622 710 / 541 205 1451 88 1140 112
  902 427 766 214 565 1245 312 / 541`, and the French in 5183 and 5181 "ou j'ai joint le dit Extrait en Original, en
  defendant cependant expressement au Porteur d'alarmer le Païs": the alignment *ou · j'ai · join·t · le · dit ·
  ex·trait · en · or·ig·in·al · en · défen·da·nt · cependant · expres·se·ment · au · port·eur · d'·al·la·r·mer · le ·
  pais* holds word for word (about 20 words).
- The transfer works at the very start of September: S1-S6 `59 1117 1332 197 312 541`, all C values, give
  *et je compte d'al[ler]*, continuing the clear sentence about Wassenaer; S394-395 `1451 427` give *défense*.

## Prior art

DECODE R1049 is "Non-decrypted"; DECODE's description calls the letter unsolved. Fagel 5206 holds plain copies of
1752-53 reports only (Brice Dudout, 27 Oct 2026). The Fagel French registers 5183 and 5181 skip the 7 September report
(prinz-ai). Politische Correspondenz prints Frederick's side, not this report. No continuous reading of the September
cipher was found by prinz-ai or in this project (grep of targets/ and research/, DECODE harvest). The Prussian
recipient's decipherment (GStA PK, I. HA) and the Stadhouderlijke Secretarie (NA 1.01.50 inv. 160) are unchecked leads.

## Remaining gaps

- 17 open and 31 tentative positions of 514; 61 of 355 words unread in the edited French; 174 of 339 units rest on
  non-C values. Blocker: none outside; more aligned plaintext would close many (see Escalation).
- The speaker at S197 (`2028`, once): Grimaldi or Hendrik Fagel; `3113` (the Empress-Queen?) and `2125` (Reischach?)
  are once-only codes. Blocker: once-only name codes; needs another dispatch using them.
- S238-279 and S299-327 resist a consistent division; S430-437 fragmentary. `144` and `1394` have conflicting values.
- The text stops at *guerre heureu[se]* in both copies; the ending is lost (outside blocker: not in either copy).
- The KHA copy's 29 different and 8 uncertain digits are not resolved against the KHA images (restricted on DECODE;
  this project has them through DECODE).

## Escalation

1. **Other aligned pairs (workable, cheap).** Fagel 5184 holds Hellen's 1756 dispatches in figures and 5183/5181 hold
   French copies of some of them; every further pair (as 12 October was) adds C values. Only one pair has been used.
2. **The KHA images.** Re-read the 29 differing and 8 uncertain digits of R1049 on the DECODE images
   (`../hellen1752/audit/`), and the 17 open positions.
3. **The recipient's decipherment.** GStA PK, I. HA Rep. 96 / Rep. 34 no. 7062 (Berlin) and NA 1.01.50 inv. 160:
   not online as far as checked; not requested (online scans only).
4. Sibling codes: test whether the 1763 letters (hellen1752) share any C values; the 1751 vocabulary R4369 does not
   decode this letter directly (prinz-ai).

## Credits

prinz-ai ("prinz and GPT-6.3 Astra", as asked in issue #2666, 18 Dec 2026): the identification of R1049 with the Fagel
register copy, the October alignment, the key and the reading. This project: the DECODE transcription of R1049
(hellen1752 audit), used by prinz-ai.

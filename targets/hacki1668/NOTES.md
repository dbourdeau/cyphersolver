# Père Michel Antoine Hacki to Queen Christina, October 1668 - April 1669 (Montpellier H 258; catalogue 1169)

Status: in progress (round 32, 9 Dec 2026). A full decode of the letters without period decipherment is filed from Viktor
Kvant, but it is not yet counted in words, about a hundred of its nomenclator tokens rest on values found only from
alphabetical position and context, and its glosses and folio list have not been compared with the manuscript from here
(the Folia viewer is refused by this session's network proxy, which is not an outside blocker). Catalogue 1169 is claimed
for Viktor Kvant until 23 Dec 2026. Round 33 (10 Dec 2026, PR #1673): word file counted, 753 of 870 (86.6%) witnessed; not compared with the manuscript.
**29 Dec 2026 (issue #4913, Vincent Johansson): the scans were compared, five digit strings corrected, folio conflicts settled. Now 751 of 868 words (86.5%) witnessed.**

Montpellier, BU historique de médecine (Université de Montpellier), H 258 (papers of Queen Christina): t. 4, ff. 313-352
(Foli@ 3642) and t. 4 bis vol. 1, ff. 55-60 (Foli@ 3648). Père Michel Antoine Hacki, Cistercian prior, Christina's agent in
Poland during the interregnum of 1668-1669, writing to her in Rome. No images are committed (Calames says reproduction needs
authorisation; the Folia manifests say public domain); folios are cited.

**Contributed by Viktor Kvant (GitHub Precatio, ORCID 0009-0005-3886-6007, Tydverk), PR #1645 and issue #1646, 9 Dec 2026**,
following Brice Dudout's report in issue #1135 (1 Dec 2026), which put H 258 online for this entry, listed the letters with
and without period glosses, and recorded two failed pre-registered tests of his own key rebuilt from the glosses (0.709 and
0.764 letter accuracy against a 0.85 bar; his key is not filed here). The contributor's files are kept as sent:
`README.md` (his summary), `key_hacki_1668_1669.tsv`, `key_v1_frozen.json`, `training_glossed_and_clear.tsv`,
`unglossed_13_letters_runs.tsv`, `decryption_13_letters.txt`, `lolo_validation.json`, `summary_stats.json`. No scripts came
with them.

## What the contributor reports (his figures)

- System: French text with digit runs. Two-digit codes over the digits {0,1,2,4,5,6,7,9} for letters, syllables and small
  words (62 of 64 slots filled; homophones for frequent letters); three-digit nomenclator codes 102-415 in alphabetical
  blocks (102-272, a supplement 274-299, a second supplement 400-415), each followed by a null 3 or 80-88. The digits 3 and 8
  occur only in nulls, so the runs divide without ambiguity. Brice Dudout described the same system in #1135.
- Two more clear copies: 16 Nov 1668 (ff. 328r-v, listed in #1135 as having no decipherment) has a clear copy on ff.
  329r-v, which omits one phrase (328r l. 2) and the close and postscript (328v l. 11 - PS 4); 18 Jan 1669 (ff. 344r-v) has
  both interlinear glosses and a clear copy on ff. 345r-v.
- Key from seven glossed or clear-copied letters (177 runs, `training_glossed_and_clear.tsv`): 62 two-digit codes, 10
  nulls, 71 three-digit codes. Leave-one-letter-out test on the seven: pooled 0.8448 of characters (1,143 of 1,353), per
  letter 0.77 to 1.00. Frozen key `key_v1_frozen.json` (SHA-256 1429d87b...) applied to bis ff. 55r-56r: "100% of previously
  witnessed codes decoded cleanly", four new codes added afterwards (215 Pape, 249 Reine, 260 Sa Majesté, 402 Prétendant).
- Decode of thirteen letters with no decipherment plus two unglossed passages of glossed letters: 537 runs, 4,110 digits,
  1,637 tokens. By runs: 426 "sure_witnessed", 96 "sure_ac" (a code valued by alphabetical position and context), 4
  probable, 5 unresolved, 6 cut in the gutter; 522 of 537 runs (97.2%) called sure. French lexicon coverage of the 162
  runs with only two-digit codes: 0.7939 against at most 0.4052 for 200 shuffled keys.

## Checked here (round 32)

- Replay: every run's tokens rebuild its digit string, apart from the six gutter cuts and four runs where a multi-word value
  (*Prince de Condé*, *Sa Sainteté*) is split by a space in the file; every token's value is the key's value. The decode is
  the key applied, consistently.
- Key provenance, from the key file: 105 codes W (witnessed in a gloss or clear copy, with folio and line), **32 AC**, 4 P
  (probable), 4 U (unvalued). The AC codes are mostly nomenclator words valued from their place in the alphabetical
  sequence and from the sentence they stand in: 200 Moscovie, 251/252 Roy, 225 Prince, 226 Prince de Condé, 156 Empereur,
  149 diete, 264/265 Senateur(s), 121 Chancelier, 165 Evesque, 406 Prusse, 411 personne, 415 Grande, and others. In the
  decode, 103 tokens rest on AC values (94 of them nomenclator words), and 4 on P values.
- The validation figures in `README.md` do not match `lolo_validation.json`: for ff. 323r-324r the README gives best
  control 0.035 and z = 264.1, the JSON 0.0278 and z = 297.44; for ff. 325r-326r 0.064 / 129.3 against 0.0359 / 297.22;
  for ff. 328r-329v 0.123 / 34.9 against 0.1404 / 26.93. The accuracies agree. With no script, neither set can be rerun.
- Not checked: the manuscript. Folia (folia.scdi-montpellier.fr) is refused by this session's network proxy, so the
  transcriptions, the glosses, the clear copies on ff. 329 and 345 and the folio list are the contributor's alone here.

## Count

Not yet counted by the read bar. The contributor counts runs; the bar counts cipher words, and probable, supplied,
unvalued and cut words are holes. Under the rule applied to the other contributed targets of this round (a value supported
only by the target's own context is a hole unless a gloss in the unit supports it), the 94 nomenclator tokens and 9 other
tokens on AC values are holes until a gloss, a clear copy or a period key supports them. The alphabetical order narrows each
of them to a short range, which makes them good candidates but not readings. Several letters, by the contributor's own run
figures, have a fifth or more of their runs on AC values (31 Jan 1669: 19 of 53 runs; 20 Feb 1669: 7 of 29).

## Round 33 (10 Dec 2026): his follow-up files (PR #1673, comment of 10 Dec on issue #1646)

Files: `words_13_letters.tsv` (one row per cipher word: letter, folio, line, run, groups, value, source, status),
`verify_and_validate.py` (stand-alone replay and validation), `lolo_validation.json` and README brought into line with it.

- **Replay** (`verify_and_validate.py`, run here): 537 runs (6 cut at the gutter) and 870 cipher words, 0 mismatches.
  Leave-one-letter-out validation over the 7 glossed or clear-copied letters: pooled 0.8448 (1,143 of 1,353 letters),
  every letter far above its 200 shuffled controls (best control at most 0.291); French lexicon coverage of the pure
  two-digit runs 0.814 against at most 0.431. He explains the earlier README/JSON differences by unsorted set iteration;
  the script now reproduces the JSON.
- **Count** (word file, AC/P/U/gutter words as holes): **753 of 870 cipher words (86.6%)** witnessed (W); 102 AC, 4 P,
  5 U, 6 gutter. Each W row names the folio and line of its witness; the witnesses were not compared with the manuscript.
  Per letter he finds 342r-v 9 of 9, 313r-v 26 of 28, bis 57r-58r 25 of 27 (not re-derived here letter by letter).
- **The 32 AC codes** (102 tokens) occur in none of his seven glossed or clear-copied letters; t. 9 not yet searched.
- **Glosses, by his image check** (not checked here): 313r-v one glossed run of 16 (313r l. 7, "c o m i t e m"); 317v two
  fragments ("pro" over 546, "le t" over 4991), the rest of 317r-318r bare; bis 55r-56r is the glossed letter (11 of 12
  runs), bis 57r-58r has none. **16 Nov 1668**: 328r-v carries no gloss, but the clear copy on 329r-v runs from 328r l. 1
  to 328v l. 10 (skipping the group 615040080 on 328r l. 2), leaving only the close and the four-line postscript. If this
  holds on the manuscript, that letter is found deciphered at the time apart from those lines, its words are read from the
  period copy, and catalogue 1169 narrows accordingly.
- **Not checked here.** folia.univ-montp3.fr is refused by this session's network proxy (our network, not an outside
  blocker), so nothing in the word file, the glosses or the f. 329 copy has been compared with the manuscript. In
  progress: 86.6% under the bar, with the AC codes and the manuscript check workable.

## Check on the scans (29 December 2026, issue #4913)

Vincent Johansson, assisted by Google Gemini, reports going through all spreads of the Hacki letters in H 258 t. 4 and bis vol. 1 and the Hacki part of t. 9 on Foli@.
An AI agent for the maintainers compared seven Foli@ images of t. 4 (not a person):

- **Corrected on the scan, confirmed here:** 344r l. 10 `475016984172315` (a 4 was missing); 344v l. 5 `19981492073` (a 1 was missing: *Mr le Nonce*);
  327v l. 5 `7742` (no final 3); 317v l. 1 `...751591...`; 349v l. 6 `90207[...]`, cut at the binding.
- **Settled:** 313r has one glossed run, l. 7 *c o m i t e m*; 317v l. 1 has *pro* only; 329r is a clear copy headed *a Varsavie 16. Nov. 1668*.
  So Viktor Kvant's list is right on these leaves, and the letter of 16 Nov 1668 was deciphered at the time except the close and the postscript.
- **By the contributor, not compared here:** bis ff. 55r-58r (the glosses, and one more glossed run, 55r l. 11 *Pretendentes la Courone*); 316r l. 7 *le compte*;
  no cipher and no table in t. 9, letters 63-79, so the 32 AC codes find no witness there.
- **Count:** 868 cipher words, 751 witnessed (86.5%); 102 AC, 4 P, 4 U, 7 gutter as holes.
- **Leave-one-letter-out** (`verify_and_validate.py`): with the two corrected training runs, pooled 0.8500 (1,150 of 1,353, exactly 0.84996). He reports 0.8564 (1,270 of 1,483) after adding
  20 more glossed runs; that table was not in the issue. Two of the 20 runs are given in full, and with them his figures for ff. 316r-v (0.9200) and bis 55r-56r (0.7100)
  come out the same. The data were corrected after the first result was known, so this is not a new test of the 0.85 bar.

## Conflicts with issue #1135

- Glossed letters. Brice Dudout listed glosses on t. 4 ff. 313, 316-317, 323-326, 338-339, 344 and bis ff. 55-57. The
  contributor treats 28 Feb 1669 (ff. 313r-v, 15 of 16 runs unglossed), 27 Mar 1669 (ff. 317r-318r, 30 of 32 unglossed)
  and 3 Apr 1669 (bis ff. 57r-58r, 14 of 14 unglossed) as unglossed letters. Which runs carry a gloss decides which words
  are read from the period decipherment and which are new.
- 16 Nov 1668. #1135 lists it among the letters without decipherment; the contributor reports a clear copy on ff. 329r-v.
  If so, this letter is found deciphered at the time apart from the passages the copy leaves out, and catalogue 1169 should
  be narrowed again.
- Validation. Brice Dudout's two pre-registered single measurements of his own gloss key on held-out letters scored 0.709
  and 0.764; the contributor's leave-one-out pooled figure is 0.8448. Both are under 0.85. The two keys have not been
  compared code by code (his key is not in the repository).

## Remaining gaps

- The 32 AC codes (103 tokens) - blocker: workable; look for each in the glossed letters, the clear copies (ff. 329, 345),
  the clear Hacki letters and drafts in t. 9 (searched by Vincent Johansson, no witness), and the other tables of H 258 t. 10 (ff. 257-261, none of which matches this
  cipher per #1135).
- P and U codes: 25 ce, 125 Comte, 279 Dantzigk, 400 (milice?); 146, 162, 294, 409 unvalued - blocker: open-codes, unless
  one of the same sources gives them.
- Manuscript check: samples of t. 4 compared (section of 29 December 2026); the 20 added glossed runs and bis vol. 1 not compared - blocker: workable.
- The seven gutter cuts (327v l. 5, 8; 330v l. 8; 349v l. 6, 8, 11; 351v l. 3) and the deleted ink at 327v l. 8 - blocker:
  needs-physical-access for the gutter if the microfilm scan cuts them (to be confirmed on the images).

## Escalation

- [x] siblings: seven glossed or clear-copied letters of the same series used for the key (contributor); the nuncio's
  letters (entry 1170) are in another system (#1135).
- [ ] clear-pages: the clear copies on ff. 329 and 345 are used by the contributor; t. 9 (clear copies of four summer-1668
  Hacki letters, drafts of Christina's letters) not yet searched for the AC codes.
- [x] known-keys: the five period tables of H 258 t. 10 (ff. 257-261) do not match this cipher (#1135, Brice Dudout).
- [x] print: Arckenholtz, *Mémoires concernant Christine*, t. III (1759), prints extracts and paraphrases of the summer-1668
  despatches only, not the Oct 1668 - Apr 1669 letters (#1135 and the catalogue entry).
- [ ] key-rebuild: the AC codes need gloss support; the two independent gloss keys (Dudout, Kvant) not compared.
- [ ] retry: after the word count.

## Transcription doubts

- seven images of t. 4 compared on 29 December 2026 (above); the rest not checked here. The contributor's own flags are in
  `unglossed_13_letters_runs.tsv` (status `unresolved`, `GUTTER_CLIPPED`, the deleted ink `96264812` at 327v l. 8, the
  tokens marked `?2?`).

## Prior art

Catalogue 1169 (updated 2 Dec 2026 from #1135): Arckenholtz t. III does not print these despatches in full; the Calames
notice and a web search found no published decipherment. The period glosses and clear copies in H 258 are the only
decipherments known, and they cover other letters (or other runs) than the decode counts as new.

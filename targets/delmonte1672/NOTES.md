# Queen Christina to the marquis del Monte and Texeira, Rome, 16 July - 8 October 1672 (Montpellier H 258 t. 9; catalogue 1172)

Status: read in part, open avenues. Read with the period key found in the same collection. 70 cipher words: 61 sure, 7 probable,
2 unresolved (sure share 0.871). The pre-registered lexical test **failed** (0.505 against a bar of 0.567). Brice
Dudout, with Claude agents; written up 15 Dec 2026 as asked in issue #1135.

## Sources

- Montpellier, BU historique de médecine (Université de Montpellier), **H 258** (papers of Queen Christina), t. 9
  ("Negoziati"), letters no. 87 (f. 110, 6 Aug 1672), 90 (f. 113, copy of 16 Jul 1672), 100 (ff. 130-131, Oct 1672)
  and 102 (f. 133, 8 Oct 1672). Foli@ 3647 (https://folia.scdi-montpellier.fr/recherche-folia/3647), views 128, 131,
  149, 151. Calames: https://calames.abes.fr/pub/ms/Calames-201912315123998119.
- The key: **H 258 t. 10** ("Cifre", nos. 354-358), Foli@ 3634, f. 261r (view 263): a small Italian table; f. 259r
  (view 260): an alphabetical Italian nomenclator 101-552.
- The scans are of a microfilm. The IIIF manifests say "Domaine public", but Calames says reproduction needs
  permission, so no image or crop is committed here.

## System (table f. 261r, nomenclator f. 259r)

- Two-digit codes: letters with homophones (a 21/24, e 91/14, … z 67) and syllables or short words (al 00, che 01,
  … to 25). Nulls 3 and 80-88; full stop 38; start of chapter 83.
- Three-digit nomenclator in alphabetical order (106 Amb.re di Francia, 111 Amici, 200 Fiandra, 202 Francia, 257
  Ministri, 405 Prencipe, 419 Re, 420 Religione Cattolica, 429 Roma, 452 Texeira …).
- Every nomenclator code in these letters is followed by a null (80-88 or 3).
- Key file: `key.tsv` (155 entries, the two tables as transcribed; last column = uses in the four letters).
  `dudout/nomenclator_f259.json`: `[..]` = letters lost in the binding, `?` = doubtful.

## What was done (1 Dec 2026)

1. The four letters were transcribed digit by digit by a Claude sub-agent that did not have the table
   (`dudout/test/RELEVE-AVEUGLE-delmonte.tsv`, column headers in French: view, folio, letter, run, clear word
   before, digits, separators seen, clear word after, doubts). 29 runs, 467 digits.
2. Pre-registration before any decoding of that transcription (`dudout/test/PREREG-delmonte-v1.md`, a French working
   note kept as frozen). Declared in it: the main agent had seen, while surveying the volume, that the first run of
   f. 110 gives "alle gioie" with the table; no other run was decoded.
   - Metric: Italian lexical coverage of words of 4 letters or more, frozen lexicon `dudout/test/LEX-it.txt`
     (6 130 words). Calibration on clear Italian fragments: 0.667; shuffled letters: 0.091.
   - Bar: coverage >= 0.85 x 0.667 = 0.567 **and** >= best of 200 permuted tables + 0.30.
   - Frozen files: `dudout/test/MANIFEST-v1.sha256` (note, table, transcription, lexicon, scripts), RFC 3161
     token from freetsa, **1 Dec 2026 17:46:43 GMT** (`MANIFEST-v1.tsq`, `.tsr`). All six hashes still match.
3. One measurement (`dudout/test/RESULTAT-v1.json`): **coverage 0.505**, best of 200 permuted tables 0.197 (mean
   0.088). The margin holds (+0.31), the level does not: **fail**, reported as it is.
   Our reading of the failure, after the fact: the runs are short fragments, many words are names, and the
   nomenclator (18 three-digit tokens) was not in the measured key. This is an explanation, not a new test; no
   second measurement was made.
4. Decoding with the table and the nomenclator (`dudout/scripts/lire.py`, output `dudout/decryption.txt`, unedited)
   and reading by sense (`dudout/reading_1672.md`, translation `dudout/translation_1672_en.md`).

Reproduce (from `targets/delmonte1672/dudout/test`):

    shasum -a 256 -c MANIFEST-v1.sha256
    python3 -I tools/cov.py KEY-f261.json LEX-it.txt RELEVE-AVEUGLE-delmonte.tsv --mesure
    # from dudout/scripts:
    python3 -I lire.py ../test/KEY-f261.json ../nomenclator_f259.json ../test/RELEVE-AVEUGLE-delmonte.tsv

## The two digit corrections made after the measurement

Both were made by the main agent (Claude Opus 5.5, session of 1 Dec 2026), who was **not** blind: it knew the table
and the expected sense. The transcription file is left as frozen; the corrections live only in the reading, where
the words they give are marked probable.

1. f. 113, run 9: transcribed 9142691, the first sign taken as the i of a clear "portari". The transcriber itself
   noted the alternative 19142691. Read 19 14 26 91 = "mele" (portarmele).
2. f. 130v, run 1: transcribed ... 11 59 11 91 45 ...; re-read on the image as 11 15 91 19 14 5[9] ("et temer"),
   the last digit in the binding.

## Transcription doubts

- 9142691 (f. 113, run 9) - read: 19 14 26 91 = mele; checked: image (by the main agent, not blind), decode; the blind transcriber had noted 19142691 as the alternative. Counted probable.
- 11 59 11 91 45 (f. 130v, run 1) - read: 11 15 91 19 14 5[9] = et temer; checked: image (by the main agent, not blind), decode; last digit in the binding. "temer" counted probable.
- 55 47 (f. 113, run 4) - read: as transcribed ("Brunesles"), Bruxelles by sense; checked: decode, the original f. 110 run 2 (71 91 = xe), and the image of f. 113 (19 Dec 2026: Brice Dudout, blind sheet DM1-1912, one digit per question with shape options, control digit right; he read 5 5 4 7, as transcribed). The copy really has 55 47: a copyist's slip, so the hole stays and xe is restored from the original. Counted probable.
- 420 (t. 10 f. 259r, nomenclator) - read: 420 Religione Cattolica; checked: image of the table (third digit under a blot), decode (f. 133 runs 1 and 4, "contro la nostra"), alphabetical place; 424 possible. Counted probable (f. 133 runs 1 and 4).
- 221 (t. 10 f. 259r, nomenclator) - read: "[..]landa"; checked: image of the table, decode (f. 113 run 3, "ridotta l'"), first letters in the binding. Unresolved.
- Struck-out run (f. 130v, run 1) - read: struck "agli nemici" replaced by 111 82 written above the line; checked: image, decode; the final form is transcribed.

## Remaining gaps

- Nomenclator 221 "[..]landa" (f. 113, run 3): first letters lost in the binding of the microfilmed table - blocker: illegible; the original volume (not the microfilm) might show them.
- "de" (07 88) at the end of f. 133: decoded, no sense with the clear words we have - blocker: workable; a full transcription of the clear text of f. 133 may settle it.
- Bru{xe}lles (f. 113, run 4): the copy has 55 47 where the original f. 110 has 71 91 - checked on the image of f. 113 on 19 Dec 2026 (Brice Dudout, blind sheet DM1-1912): the copy does read 5 5 4 7, so this is a copyist's slip, not a misreading; xe restored from the original. No blocker left.
- The two digit corrections made after the measurement by the main agent, who was not blind ({mele}, {temer}) - blocker: workable; a second blind reading of these two runs (a shape sheet) would settle them.
- Nomenclator 420 Religione Cattolica, third digit under a blot (424 possible) - blocker: illegible.
- The clear text of the four letters is not transcribed in full; no second transcription of the digits; no person has checked the transcription or read the reading - blocker: workable.
- No decipherment of the time and no clear copy of these letters was found - blocker: no-key-material (for a held-out test on clear text).

## Escalation

- [x] siblings: the other cipher letters of H 258 (Hacki 1668-69, the nuncio, Terlon 1670-71, Christina to Rosenbach 1668) were tried with this table: none is in it.
- [x] clear-pages: no period decipherment or clear copy of these four letters found in H 258 t. 9 (the clear copies there are of 1668 Hacki and nuncio letters).
- [x] known-keys: the five period tables of t. 10 (ff. 257-261) were tried; only f. 261 with f. 259 fits.
- [x] print: Arckenholtz t. III-IV (catalogue 1172 vetting): the four letters are not printed.
- [n/a] key-rebuild: the key is the period table, not rebuilt.
- [x] retry: unread runs retried with the nomenclator f. 259r added after the measurement; all three-digit groups but 221 now have a value.

## Prior art

- Catalogue 1172 (Daniel Bourdeau, vetting of 2 Dec 2026): not on DECODE, nothing on Cryptiana or in Lasry's
  papers; Arckenholtz, *Mémoires concernant Christine*, t. III prints Christina's instruction for del Monte for the
  Diet of 1672 but not these four letters (OCR search of t. III and IV).
- Checked 15 Dec 2026 on dbourdeau/cyphersolver main (a63efde): no target on H 258 t. 9; `targets/texeira1670` is
  another letter (Riksarkivet K 419, 1670, a two-digit simple substitution); `targets/hacki1668` is catalogue 1169.
  No open pull request on del Monte 1672 or Montpellier.

## Credits

Images found online on Foli@, the table of t. 10 matched to these letters, transcription, pre-registered test,
reading and translation: Claude agents (Anthropic, Opus 5.5) run by Brice Dudout (`dudout`), issue #1135.
Catalogue entry and its prior-art checks: Daniel Bourdeau's catalogue (1172).

# Queen Christina to the marquis del Monte and Texeira, Rome, 16 July - 8 October 1672 (Montpellier H 258 t. 9; catalogue 1172)

Status: read in part, open avenues. Read with the period key found in the same collection. 70 cipher words: 61 sure, 7 probable,
2 unresolved (sure share 0.871; recounted by the strict word rule on 24 Dec 2026, unchanged). By letter: f. 110 28/28 and
f. 130v 7/8 are read (f. 130v under the short-text floor), f. 113 13/16 and f. 133 13/18 are read in part. The
pre-registered lexical test **failed** (0.505 against a bar of 0.567). Brice Dudout, with Claude agents; written up
15 Dec 2026 as asked in issue #1135; escalation pass by this project 24 Dec 2026 (below).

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
  … to 25). Nulls 3, 80-82 and 84-88; full stop 38; start of chapter 83.
- Three-digit nomenclator in alphabetical order (106 Amb.re di Francia, 111 Amici, 200 Fiandra, 202 Francia, 257
  Ministri, 405 Prencipe, 419 Re, 420 Religione Cattolica, 429 Roma, 452 Texeira …).
- Every nomenclator code in these letters is followed by a null (3, 80-82 or 84-88).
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
- 55 47 (f. 113, run 4) - read: as transcribed ("Brunesles"), Bruxelles by sense; checked: decode, f. 110 run 2 (71 91 = xe, but f. 110 is another letter, no. 87 of 6 August, which uses the same formula, not the original of this copy), and the image of f. 113 (19 Dec 2026: Brice Dudout, blind sheet DM1-1912, one digit per question with shape options, control digit right; he read 5 5 4 7, as transcribed). The copy really has 55 47: a copyist's slip, so the hole stays and xe is restored from f. 110. Counted probable.
- 420 (t. 10 f. 259r, nomenclator) - read: 420 Religione Cattolica; checked: image of the table (third digit under a blot), decode (f. 133 runs 1 and 4, "contro la nostra"), alphabetical place; 424 possible. Counted probable (f. 133 runs 1 and 4).
- 221 (t. 10 f. 259r, nomenclator) - read: "[..]landa"; checked: image of the table, decode (f. 113 run 3, "ridotta l'"), first letters in the binding. Unresolved.
- Struck-out run (f. 130v, run 1) - read: struck "agli nemici" replaced by 111 82 written above the line; checked: image, decode; the final form is transcribed.

## Remaining gaps

- Nomenclator 221 "[..]landa" (f. 113, run 3): first letters lost in the binding of the microfilmed table. Tried 24 Dec 2026: key rebuild from the order of the name list (220 Hamburgo < 221 < 224 [?] < 225 Imperio: H or early I) and the sense in July 1672 point to (Ho)llanda, but 212 is transcribed Hollanda out of alphabetical place (between 211 Governo and 217 [Gu]erra), so one of the two table readings is wrong. Stays unresolved - blocker: illegible (the table image, Foli@ 3634 view 260, could not be fetched in this session; the original volume, not the microfilm, might show the letters).
- "de" (07 88) at the end of f. 133: both values sure, no sense with the clear words we have ("con Francia amici de ... per impedire"). Tried 24 Dec 2026: the transcriber's doubt (the fourth 1 of 1111 short and slanted) gives 11 07 = "et de" if that sign is not a 1, no better - blocker: workable; the clear text of f. 133 (Foli@ 3647 view 151) may settle it; the host was refused in this session.
- The two digit corrections made after the measurement by the main agent, who was not blind ({mele}, {temer}) - blocker: workable; a second blind reading of f. 113 run 9 and f. 130v run 1 (a shape sheet, or a blind copy by an agent with no repository access) would settle them. Not made on 24 Dec 2026: the images could not be fetched; requested from the coordinator.
- Nomenclator 420 Religione Cattolica, third digit under a blot (424 possible). Tried 24 Dec 2026: no other entry between 419 Re and 425 Regno is transcribed, and the letters use 420 twice and 424 never, which favours 420; the blot itself is not read - blocker: illegible.
- The clear text of the four letters is not transcribed in full; one blind transcription of the digits (with the review agent's comparison of f. 110 runs 1-8 on view 128 and Brice Dudout's check of f. 113 run 4); no person has read the reading - blocker: workable.
- No decipherment of the time and no clear copy of these letters was found, and no other letter in this key, so there is no fresh material for a held-out test - blocker: no-key-material.

## Escalation

- [x] siblings: the other cipher letters of H 258 (Hacki 1668-69, the nuncio, Terlon 1670-71, Christina to Rosenbach 1668) were tried with this table: none is in it.
- [x] clear-pages: no period decipherment or clear copy of these four letters found in H 258 t. 9 (the clear copies there are of 1668 Hacki and nuncio letters).
- [x] known-keys: the five period tables of t. 10 (ff. 257-261) were tried; only f. 261 with f. 259 fits.
- [x] print: Arckenholtz t. III-IV (catalogue 1172 vetting): the four letters are not printed.
- [x] key-rebuild: the key is the period table; on 24 Dec 2026 the two doubtful name-list entries (221, 420) were rebuilt from the alphabetical order of the list as far as it goes (see Remaining gaps); neither is settled.
- [x] retry: unread runs retried with the nomenclator f. 259r added after the measurement; all three-digit groups but 221 now have a value. On 24 Dec 2026 the 9 holes were retried in context (221, de, mele, temer, Bru{xe}lles, 420 twice): no value changes without the images.

### Escalation pass, 24 Dec 2026 (this project)

1. **Strict recount** by the README word rule (19 Nov 2026: probable and unresolved words are holes): 61 of 70 stands
   (0.871). By letter, f. 110 is 28 of 28 and f. 130v 7 of 8 (one hole, within the short-text floor of 2 holes for a
   text under 40 words): both now have state `read` in `profile.json` (`floor_used` on f. 130v). f. 113 (3 holes of 16)
   and f. 133 (5 of 18) stay read in part. The class of the target does not change.
2. **Blindness of the transcription.** There is one blind transcription of the digits (sub-agent, 1 Dec 2026). Checks
   since: the review agent of PR #2479 compared f. 110 runs 1-8 with view 128 (match), Brice Dudout read f. 113 run 4
   on the image (DM1-1912). The two post-measurement corrections ({mele}, {temer}) have no blind second reading. A blind
   second copy of the 29 runs by an agent with no repository access is asked of the coordinator; it was not made here.
3. **Images.** `folia.scdi-montpellier.fr` (Foli@) is refused by this session's network allowlist, so no view could be
   read (t. 9 views 128, 131, 149, 151; t. 10 view 260). Every image-dependent gap stays as it was.
4. **Language-model check** (descriptive, not pre-registered, not a held-out test; `tools/lm_check.py`): the unedited
   table decode (20 runs of 4 letters or more, 238 letters, names and nulls removed) scores -2.054 per letter with
   `it-modern`, against -4.761 for the best of 50 letter-shuffled controls (mean -5.718). The period model
   `it-cinquecento` could not be built (archive.org download hosts refused).
5. **Key rebuild from the name list's order** for 221 and 420: see Remaining gaps. Neither moves to read.
6. **Retest.** Not run. The failed test of 1 Dec 2026 is not shown to be mis-specified in a way that a new measurement
   on the same four letters could fairly repair (its three-digit tokens were already cut out of the denominator), and
   there is no fresh material in this key for a held-out test. The failure stands as reported.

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

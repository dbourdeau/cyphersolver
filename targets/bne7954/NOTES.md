# Pedro Ronquillo, London, 1689 (Madrid, BNE MSS/7954)

Status: in progress (key only, partial; not read). Every passage used here already has a period decipherment, in the margin (ff. 2r-2v) or on the leaves headed *Descifrado* (ff. 176r-177r), so this adds no new content. No person has checked the signs or the reading.

Source: Biblioteca Nacional de España, MSS/7954, letters of Pedro Ronquillo (London) to the Marquis of Villagarcía (January 1689) and to the Count of Fuensalida (23 December 1689). A Villagarcía volume; the images are private BNE images and are not in the repository.

## System (as far as seen)
A nomenclator with a regular syllabary, not letter homophones. A letter pair gives a clear consonant plus the vowel (ab = la, eg = ve, ej = es, ez = el, ef = er). Two-figure numbers run in fives for syllables (35-39 ca-cu, 80-84 ma-mu, 85-89 pa-pu, 90-94 ta-tu, 95-99 an-un) and also give single letters. Three-figure numbers are words and names (188 rey, 268 príncipe, 391 Francia, 436 Italia).

## Result
- [key_v3.tsv](key_v3.tsv): 164 signs, with provenance and status per sign (19 predicted and not seen, two of them doubtful; 13 doubtful in all; 1 unread). Earlier versions: key.tsv (v1, f. 2v), key_v2.tsv, key_ext_predicted.tsv.
- Thirteen tables from this repository (r1645, r1646, r1675 with its 4027 and b-K1/K2 variants, r1676, r1687, balbases1677, falces1678, falces1680, medinaceli1682, vienna1681, taken from the folders ronquillo1645 to 1687, balbases1677, falces, medinaceli1682 and borgomanero1681) do not fit f. 2v: best score 0.362 against 0.85 required. The 1687 and Vienna 1681 tables had been opened before the criterion was written.
- Two held-out tests, criteria hashed before each run, both **failed** the 0.85 threshold: f. 2r (M2 0.766, best shuffled 0.426) and ff. 174r-v (M1 0.676, M2 0.723). See RESULTAT-*.txt.
- Table v3 reapplied to the same pages agrees at 0.977, 0.952, 0.927. This is descriptive only: v3 was built partly from these texts.
- RESULTAT-4b-posthoc-v3.txt is the valid post hoc run (an earlier run loaded the wrong table and was dropped).

## Files
Transcriptions: img008_*, p7_*, f174*_chiffre*, f176_descifrado.txt. Alignments: alignement_*.tsv. Frozen criteria and hashes: CRITERION*.md, SHA256-GEL-1..5.txt, SHA256-FINAL*.txt (the last two also list HANDOFF.md and PR-BODY.md, which are not committed here). Scripts: lib.py, build_key*.py, align_f174.py, measure2.py, measure3.py, measure_posthoc*.py; they read the files next to them. The measure scripts also need `es.json.gz`: copy `lang/lexicons/es.json.gz` into this folder (same SHA-256 as the file used). LECTURE.md is a short reading note in French.

## Limits
One transcription per page, one model per page. f. 2v was transcribed with its gloss in view; ff. 2r and 174r-v were read from tiles by agents without the key. Not studied: ff. 175r-179r with the Descifrado (a fair test for v3), ff. 254r-256r (June 1690), the three-figure number system of the volume. No printed edition, Maura or Simancas search.

## Credits
Lead 1605 (the Villagarcía volumes): Daniel Bourdeau. coforfe (Carlos Ortega): issue #4743 names MSS/7954 for that lead (an issue, not a PR, without the cipher leaves located) and targets/ronquillo1687. fauxnatty: targets/borgomanero1681, falces1678, falces1680 and medinaceli1682, from the same Villagarcía papers. Worked with Claude agents for Brice Dudout.

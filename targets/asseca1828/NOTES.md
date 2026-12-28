# The Visconde de Asseca, London, to the Visconde de Santarem, 15 October 1828 (catalogue 13090)

Status: read in part (key partial; the preset test was failed, see Measure)

Source: Correspondencia do 2.o Visconde de Santarem, vol. I, pp. 419-420 (Internet Archive, correspondenciac01sant, images n448-n449). 191 number groups, checked on the page images. The edition prints no clear text and no key ("Indicifravel").

## Reading

See `reading.md` (Portuguese) and `translation.md`. 34 of 41 words (82.9%) are read; "prince" is doubtful and counted as open, as a doubtful word is a hole. Six signs stay open (32, 15, 100, 132, 105, 155), plus 190, alone in the clear text.

- 24, 44, 84 and 240: probable nulls, each between two doubled letters.
- 117 stands for t (3 times) and h (twice): not explained. 18 is s once ("aos"); "parcer" for parecer and "obedececesse" are probable slips.
- "consideracao" (276 = c-cedilla) replaces the "consideravam" one might expect; 9 is v everywhere else.

## Measure (CRITERION.md, hashed before, one pass)

The solver's key was learned on lines M1-M10 (133 groups) alone; portion B has 58 groups (56 count, 2 excluded).

- Measure 1 (letters agreeing with the reading): 43/56 = 0.768; best of 200 permuted keys 0.375. FAILED (threshold 0.85).
- Measure 2 (letters covered by words of the volume): 0.155; best control 0.138. Passed, narrowly.
- The best solver score came out once in 200 starts.
- Exploratory, after the measure (EXPLORATORY.json): the key completed by reading portion A alone gives 51/56 = 0.911 (control 0.304) and 0.466 on words (control 0.069). It does not replace the failed test.

## Support outside the cipher

The same volume, pp. 439-440, has Asseca's reserved letter no. 23 of 29 October 1828 in clear: the Princess stays in spite of the "conselhos do Duque de Welington", and Barbacena is decided to wait. Captain Johnson: pp. 306-307.

## Prior work

A draft of the repository's hunt of 23 December 2026 (print_runs2) found the key in outline and was not written up; it is credited. No target folder and no pull request were found. No web search was made here; the Franca edition the repository mentions was not seen.

## Remaining gaps

- The six open signs, and 190: no further evidence in the passage (workable only with a second reader or the letter of 30 May 1829, catalogue 2265, not scanned).
- The original was not seen; a second reader of the page images is needed.

## Escalation

Siblings and clear pages: the reserved letter of 29 October 1828 gives the context only. Key of catalogue 2265 (30 May 1829) not tried: not scanned. Other volumes were not searched.

## Files

Frozen with SHA-256 manifests (FREEZE-*.sha256): CRITERION.md, transcription.txt, keyA.tsv (portion A key), R.txt (the reference reading written before the measure). `A.txt` is portion A's groups; `key.tsv` is the final key; `decryption.txt` is its mechanical application.

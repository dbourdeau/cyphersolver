# Bernardo O'Higgins to Jose de San Martin, Valparaiso, 10 April 1823 (catalogue 13093)

Status: read (short text: 12 words; the rule was noticed before the test, so the test was not blind)

Source: Documentos del Archivo de San Martin, V, p. 522 (Internet Archive, archivodesanmartin, volume 5, image 0529). 43 groups, checked on the page image (the OCR had 30 for 50 and 34 for 24). Neither a clear text nor a key is printed.

## Reading

See `reading.md` and `translation.md`: "Es cierto lo que dijo a usted el sujeto acerca de los consabidos reales y hare como usted me encarga: por mitad, y la otra la tomare para mi viage." Twelve cipher words, all read.

## Key

One rule: value = 16 + 2 x rank in a b c d e f g h i j k l ll m n ntilde o p q r s t u v x y z (a 16, b 18 ... y 66, z 68). 14 of the 15 signs used follow it. The one exception is 36 in "los", probably a misprint for 56 (s). The letters not used (b, c, f, h, j, k, ll, n, ntilde, q, u, x, z) are deduced from the rule, not attested.

## Measure (CRITERION.md, hashed before, one pass)

The rule was taken from "los reales" (9 groups); portion B is 34 groups.

- Measure 1: 34/34 = 1.000; best of 200 permuted keys 0.265. Passed.
- Measure 2 (words of the volume): 0.529; best control 0.118. Passed.
- Limit: the rule had been seen on the whole passage before the criterion was written, so B was not blind. The text is short.

## Prior work

A draft of the hunt of 23 December 2026 (print_runs) read "los consabidos reales ... por mitad" and is credited; this adds the end of the sentence and the rule. Pull request #4657 (agp1p7, same catalogue entry, `targets/ohiggins1823`) was opened on 28 December 2026 at 16:47 UTC, 9 minutes before this one (16:56 UTC). It has the same 43 numbers, the same 12 words, the same rule and the same typo (36 for 56); #4657 came first. We add a separate test (34/34 against 0.265), not blind, and credit the hunt draft of 23 December, which #4657 does not credit (its NOTES.md, profile.json, reading.md and description do not mention it). Not checked: whether #4657 had earlier commits or discussion elsewhere. "San Martin, su correspondencia" was not consulted; no web search was made here.

## Remaining gaps

- None in the passage. A second reader is needed.

## Escalation

The rule could be tried on piece 1511 (Rodriguez Aldea to O'Higgins, Santiago), not scanned. The catalogue says "place not checked": the printed letter is dated from Valparaiso.

## Files

Hashed (FREEZE-*.sha256): CRITERION.md, transcription.txt, R.txt. `key.tsv`: key; `decryption.txt`: its mechanical application.

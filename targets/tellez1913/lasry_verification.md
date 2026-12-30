# Verification of George Lasry's readings, tellez1913 (30 December 2026)

Checked: his three messages of the list of 30 Dec 2026, DLXXIII.1.29.12-30 (ww1ciphers.com/m/3444), DLXXIII.1.32.3-41 of 8 Oct 1913 (m/3449) and DLXXIII.1.30.17-49 of 19 July 1913 (m/3446). Each of his number groups was looked up in unified_bravo_key.tsv, and his groups were aligned with our run files where we have them (sib_1-29-12-30.runs; oct8.consensus + sib_1-32-3-41_p2.runs; for the July draft we have the pencil glosses, JULY_GLOSSES.md, not a run file).

None of the three is a counted text of this target: they are the outside sources from which the key was built (the July glosses and the 8 Oct sheets in part), and fraction_read counts the cipher words of the 14 and 15 October telegrams only. So nothing here changes fraction_read (0.6739) or the class (read in part).

| message | ours before | his claim | his groups with a value | same value as our key | not in our key (plausible) | our run file has the group |
|---|---|---|---|---|---|---|
| 1.29.12-30 | key evidence, no reading | 35 of 35 | 32 | 31 | 1 (191 = coronel) | 32 of 33 |
| 1.32.3-41 (8 Oct) | key evidence, no reading | 114 of 118 | 106 | 103 | 3 (13 = d, 237 = seis, 167 = ve) | 105 of 109 |
| 1.30.17-49 (19 July) | pencil glosses only | 86 of 88 | 83 | 82 | 1 (193 = ya, in parentheses) | no run file |

No value of his contradicts our key (the four apparent differences are spellings: gral./gral, ción/cion, and the clear figures 8 and 14). The values he adds are one-off: 191 coronel, 237 seis and 167 ve fit the alphabetical order of the syllabary (165 va, 169 vi) but occur once, so they stay plausible. 13 = d, one of the three target-only codes of the 15 October gaps, is not supported: in his own reading of 8 Oct the group stands inside *re(or)ganizaran*, where d gives no sense.

For the maintainer: the three sheets could be added as texts with readings under unified_bravo_key.tsv (their groups decode to his readings), but for the July draft and the 8 Oct sheets that is circular, since the key was built from them, and it would change the counting rule of this target.

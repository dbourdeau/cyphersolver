# Puente Nacional parte, 6 June 1832 (catalogue 1466)

Outcome: read in part, key recovered from the ciphertext alone. 124 of 149 cipher words read (83.2%, recounted 16 Nov 2026; was about 86%, 127 of 147).

CEHM-Carso, Fondo I-2 (Manuscritos de Luis Gutiérrez Cañedo), I-2.5.340.1: one page, 22 cipher lines and a dateline,
"Puente Nacional, 6 junio 1832, a las siete de la noche", unsigned (CEHM: "En clave", "Parte manuscrito").
Image: https://visor.cehm.org.mx/assets/docx/fondos/jzd/I-2/5/340/1/I-2.5.340.1.0001.jpg (1290x2278; curl needs
`Referer: https://www.cehm.org.mx/`; the older `/jzd/...` path in the catalogue 404s). The image is git-ignored
(`img/`); the crops used are described in the profile.

## System
Spanish, consonants written plain, vowels replaced by marks: a = dash, e = i, i = x, o = dot, u = u (see `decode.py`).
Found from word shapes alone (comunicacion = c.munxc-cx.n, recibido = ricxbxd., Jalapa = J-l-p-, cinco o seis dias =
cxnc. . sixs dx-s). A written x and a real letter x look alike (proximo is pr.Xxm.). The dateline is in clear.
No key or decipherment is known; none was used.

## Files
`transcription.txt` (signs as read), `decode.py` + `decode_out.txt` (mechanical decode), `reading.txt` (sentences),
`translation.txt` (English), `fuzzy.py` (skeleton lookup against the Spanish corpora in `lang/`).

## Reading
A report to a general ("V.E."): the enclosed note will say that at daybreak next day the section he commands was to
leave; V.E.'s notes of the 2nd arrived this evening; no movement has been made or planned on the road, he hopes V.E.
will combine his force with those leaving Jalapa so as to act with decision; the enemy's sudden movement makes the
retreat difficult; supplies for only five or six days.

## Read share over cipher words only (16 Nov 2026)

Old figure 0.86 (127 of 147 words of `transcription.txt` without a [?]). Recounted by hand and with `v10_relabel.py` on
`reading.txt`: the 22 lines are all cipher; the dateline ("Puente Nacional, 6 de junio de 1832 ...") is in clear and is
now marked with angle brackets in the file (markup only, no word changed; entry declares `clear_markup` as ⟨⟩) so that it stays
out of both numerator and denominator. Holes by words, as `v10_relabel.py` counts them: 15 bare [?] (one word each; line 4 shows five), five part-words
(oc[?], c[?], pr[?], [?]s, and c[?]m[?], which has two holes) and four supplied letters (S[r], dificulta[d], d[a], r[ecurs]os) = 25 holes; "149 words" is v10's unit (read words plus hole count); **0.86 -> 0.832 (124 of 149)**.
The class stays read in part. Remaining gaps and Escalation unchanged.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py puente1832` apply `decode.py`'s vowel-mask KEY (- a, i e, x i, . o; u and
the consonants as written; capital X a real x) to `transcription.txt` and compare the result with `reading.txt`. The
page is one run (the reading's sentences do not follow the 22 lines); V.E. is clear and kept as an anchor; the dateline
is left out on both sides. A [?] and a bracketed group of the transcription ([r], [-], [icurs]) are open; in the reading
[?] is a hole. Words are counted over the 132 cipher words that carry a value.

123 of 132 cipher words are exactly the key's output (93.2%); 4 differ with a mark, 5 fall in unread stretches, and 15
[?] signs are open; units 511 of 513 valued signs exact. Two differences had no mark: *impondrá a V.E.*, where the
cipher has no *a* after *xmp.ndr-*, and *r[ecurs]os*, whose first *r* the alignment puts in the bracket. Marks added in
`reading.txt`, no letter changed: impondr[á] [a] (the alignment takes the cipher's final *-* for the inserted *a*, so
the bracket covers both) and [recurs]os, with a header and a "## Reading" heading above the text (v2_score reads only
the body, so its word count stays 148). The replay now finds every difference marked. The two new holes take the
v10 count from 124 of 149 to 122 of 149 (0.819; read_share in the profile not yet re-run). The check is weak: only the
vowels are enciphered, so the consonants of the transcription are the plaintext's own letters, and the key was
recovered from this page.

## Second look at the scan (issue 2224, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all model work internal; he reports having reviewed the check himself, so it is an AI-assisted check, not counted as a second human reader) compared the heading, L1-22 and the dateline of the single sheet (1290 x 2278) with `transcription.txt` and the vowel key of `decode.py`. L1, L2, L6 and L13 agree with his reading (a possible dash under the L1 watermark aside). **His other readings were not checked against the scan here**; they are recorded as proposals and doubtful. `transcription.txt`, `reading.txt`, the key and the count (124 of 149 cipher words, 83.2%) are unchanged.

- **L9-11.** *por esa Division, me he resuelto de acuerdo con el S. [R?]incon, a esperar que V.E. dicte una combinacion* for the reading's *por la direccion, sin [?] usted de acuerdo con el S[r] [?], con esperanza que V.E. dara una combinacion*. His grounds: a capital and three crosses in `Dxvxsx.n`, the short `mi` and `hi risuilt.`, a separate dash before `ispir-r` with no room for `nz-`. Applying `decode.py` to his signs gives exactly these words.
- **L14-15.** *pues* for `p.r`, *en Laja* for the unread sign, a dash closing `fxcult-`, and *saber el movimiento* (b, final r and a separate tall l) for *subito movimiento*.
- **L17.** `privxini` = *como V.E. previene* for *con V.E. proximo*: the single x is the ordinary i-sign and the final point is low, unlike the o-marks of `c.m.`. `decode.py` turns `privxini` into *previene*.
- **Smaller points.** L3-5 (*devia*, *ocuparia*, *a Palo Gacho o la Laja*), word breaks at L7-8, L11-12, L16-17 and L20-21, singular *se ha* on L8, the h of *emprehendido*, *sea pronto* and *y perecemos* on L18-22, and the tentative names *S. [R?]incon* and *[Duran?]* (signature after the equals sign). The dateline fades after *a*.

**Doubt on the literal x.** The System section says a written x and a real letter x look alike, with *proximo* = `pr.Xxm.` as the case. That L17 group is the only place the transcription reads a literal x (capital X). If his L17 reading holds, no literal x remains and the five vowel values stand unchanged; he asks that `pr.Xxm.` be withdrawn as evidence. It is **doubtful here, not withdrawn**: the scan has to be compared first.

## Remaining gaps
- line 4 (five words) and the end of line 3 ("que oc...") - blocker: illegible; cursive vowel marks run together, single scan
- words in lines 5, 8, 10, 14, 17, 19 and the Sr. named in line 10 - blocker: illegible; single scan
- lines 18-22 (several words) and the signature - blocker: illegible; single scan

## Escalation
- [x] siblings: CEHM 33468-33472 opened; I-2.5.339.1 and I-2.5.341.1 (Facio, 15 June 1832) are clear documents, no sibling cipher in the legajo's neighbours
- [x] clear-pages: none; the neighbours are clear letters
- [n/a] known-keys: no keys are known for Mexican 1832 military correspondence (Narvaez's cases are 1860 and later)
- [x] print: one web search (Plan of Veracruz 1832, Jalapa, Facio): no cipher literature; Narvaez 2008/2022 not accessible here
- [n/a] key-rebuild: the key is a five-vowel substitution already fixed; nothing to anneal
- [x] retry: every gap re-looked at in 2x crops; the unread words stayed ambiguous

## Next
A second scan or a higher-resolution image from CEHM; a Spanish palaeographer for lines 4, 10 and 18-22; the
correspondent: the Facio letter of 15 June 1832 in the same legajo suggests government officers on the Veracruz road.

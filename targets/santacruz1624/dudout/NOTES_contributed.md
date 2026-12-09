# santacruz1625 — Philip IV to the 2nd Marquis of Santa Cruz, 1625: D.28, D.86 and D.94

Catalogue 5485 (D.28), 5450 (D.86), 5451 (D.94). Archivo Histórico de la Nobleza (Toledo), SANTA CRUZ, C.49 (PARES 12820500, 12821088, 12874290). Images viewed on PARES; none is reproduced here.

## Summary
| cat. | piece | date | finding | state |
|---|---|---|---|---|
| 5485 | D.28 (12820500 fr. 3) | Aranjuez, 4 May 1625 | D.29 is its complete decipherment of the time (PARES calls D.29 the "probable descifrado de D.30"; D.30 is a partly enciphered duplicate whose cipher passage is part of D.28) | already solved |
| 5450 | D.86 (12821088 fr. 51-53) | Madrid, 11 Aug 1625 | same letter as D.92, enciphered again with other homophones; D.93 is the decipherment of D.92 | already solved |
| 5451 | D.94 (12874290 fr. 13) | Madrid, 11 Aug 1625 | §1 = the cipher of D.90 (same day), deciphered in D.95 ("descifrado parcial"); §2 (142 tokens) was never deciphered and is read here in part | read in part (55/72 words sure) |

## The cipher and the key
The 1624-26 cipher of Philip IV's letters to Santa Cruz: a homophonic syllabary (two- and three-letter groups: fre = que, san = la, xor = po, sen = le …), numbers of one to three digits for letters and syllables (8 = a, 36 = r, 37 = s, 10 = e …), single signs (Q = n, barred p and q), and a nomenclator (112 = duque de Feria, 120 = duque, 207 = Nápoles, 213 = navío, 221 = orden, 229 = para que …). It differs from cipher A of 1630-32 (santacruz1630) and from key B of 1632.

key.tsv (K8) was rebuilt in October 2026 by monotone EM alignment of 20 cipher/decipherment pairs of the same fonds (1624-25: D.9/10, D.11/15, D.30/29, D.51/52, D.53/54, D.55/56, D.72/73, D.77/78, D.79/80, D.81/82, D.83/84, D.92/93, D.94§1/95, D.102/103, D.106/107, D.112/113, D.115/118, D.125/127 …); only values with ≥ 2 attestations and ≥ 60% agreement are kept (220 groups). Method: key recovered based on adjacent plaintext (decipherments of other letters in the same file).

Held-out tests, each one measurement on a pair never used before (words whose letters are all recovered): K3 0.80 (D.79/80), K4 0.715 (D.72/73), K6 0.717 (D.115/118), K7 0.756 (D.125/127), K8 0.537 (D.120/121, another hand), and, pre-registered and timestamped on 9 Dec 2026, K8 0.781 on D.28/D.29 (controls max 0.301): the threshold 0.85 is missed, the margin over controls is met. See validation/validation.txt. The ceiling comes from homophones that are not separated (7 = h/∅, 9 = e/i, barred p = u/b) and rare nomenclator codes, not from the reading of the signs.

## D.28 = D.29 (catalogue 5485)
key.tsv decodes the first line of D.28 as "por la vía de Barcelona se [h]a tenido [aviso] de [vuestra] llegada con las [galeras] de [Sicilia] a esa ribera …", which is the first line of D.29 ("Por la vía de Barcelona se ha tenido aviso de vuestra llegada con las galeras de Sicilia a esa ribera y hasta entenderlo por cartas vuestras se estará con cuidado …"). D.28's middle passage is the cipher passage of D.30 ("pues Francia y Saboya proceden tan declaradamente contra la república …"), and its end decodes as D.29's end ("he querido advertiros dello y encargaros como lo hago lo dispongáis y executéis … fiando de vos que será todo con mucho acierto"). So D.29 deciphers D.28 entirely. decryption.txt gives the decoding of all 447 transcribed tokens.

## D.86 = D.92 (catalogue 5450)
D.86 and D.92 have the same clear opening ("He visto vuestras cartas de 21 y 22 del pasado que vinieron con las seys galeras que llegaron a Barcelona") and the same cipher text with other homophones. First two cipher lines: 42 of 51 tokens identical and in order, 48 decoded values agree ("la causa de no haber podido salir a hacer la diversión por la Provenza … lo que el duque de Feria os embió a decir"). Last three to four cipher lines: 51 of 64 tokens identical, 57 decoded values agree ("… y las galeras que embiare … se detendrán … lo menos que fuere posible …"). The differences are homophones (62/30 = u, 14/10 = e, 11/10 = e, C/Fp). scripts/duplicates.py reproduces the counts. D.93, "Descifrado de D.92", is therefore the decipherment of D.86 as well. Only the opening and the closing of D.86 were transcribed; the middle was not.

## D.94 (catalogue 5451)
§1 (after "y deziros que por los despachos que os lleva vereys") is the cipher of D.90 of the same day (same sequence "glu 76 … xar el 94 on … 92 per 15 …") and is deciphered in D.95, which also gives the first words of §2 ("El duque de Feria ha ofrecido por medio del gran canciller Antonio Ferrer que daría"). The rest of §2 was not deciphered at the time. Reading (reading.md): Feria offered, through Antonio Ferrer, Grand Chancellor of Milan, to give artillery pieces for the ships; the King orders Feria to hand them to ‹the captain?› Martolosi, who is to receive them and carry them to [Spain] in his ships. 72 words: 55 sure, 11 probable, 3 restored, 3 unresolved = 76.4% sure.

## Remaining gaps
- D.94 §2: ‹tes›, ‹47›, ‹cro› (single codes, no value); 11 probable words rest on ambiguous signs (7, 9, barred p) and on D.95.
- D.86: only the first two and last three cipher lines are transcribed (enough to identify the text, not a full edition).
- key.tsv: held-out tests stay below 0.85 (best 0.80).

## Related pieces (not claimed here)
- Catalogue 5487 (C.51, D.76, 16 Jul 1632): D.76 is the cipher triplicate of D.68, deciphered in D.69, as the santacruz1632 page already says ("D.76, the triplicate of D.68"); we found the same on 28 Oct 2026 (D.76 used as a training pair of key B). The catalogue row can be closed as already solved.
- D.75 (28 Jul 1625) = D.72 (deciphered in D.73), D.76 (1 Aug 1625) = D.77 (D.78), D.133 (21 Nov 1625) = D.129 (D.130) are fully enciphered duplicates of deciphered letters (not in the catalogue).
- D.108 (17 Sep 1625, 4 pages, 1,317 tokens) has no decipherment in the unit and is not in the catalogue; our working reading with key.tsv is not filed here.

## Credits
Brice Dudout (contributor): identification of the decipherments of D.28 and D.86, reading of D.94 §2, key K8, held-out tests. Analysis by Claude Opus 5.5 (Anthropic) agents run by Brice Dudout, from PARES images.

# doria1572: Juan Andrea Doria to Philip II, Genoa, 3 January 1572

Status: **read** (111 of 116 cipher words, 95.7%, strict count)
Key state: recovered; one word sign open

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 745, one of its 30 letters. Simancas, Archivo General, EST,LEG,1402,259, [PARES 4638894](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/4638894). Clear words and cipher are mixed in the same sentences: 15 lines with cipher. The back says "descifrada": it was deciphered in 1572, but that text has not been found.

Method: key recovered from ciphertext-only (the rule came first; the letter of 1571 with its decipherment then filled the gaps).

## The key

A number is a consonant, in alphabetical order: 5 b, 6 c, 7 d, 8 f, 9 g, 10 h, 11 l, 12 m, 13 n, 14 p, 15 qu, 16 r, 17 s, 18 t; np is v. The mark on it is the vowel; with no mark the consonant stands alone. Other signs are single vowels (T, B, h a; Q, o-, -o e; zp, z+ i; V, n+, up o; X y), pairs of consonants (S tr, L ch, oT x, f br, E z, n fr, Eb bl, G gr, r pr, q pl) and doubles (P ll, Mp rr, M_ ss, M+ ff). Words: 39 embaxador, 41 Francia, 42 franceses, 50 hombre, 64 officio, 83 tierra, 87 Vuestra Magestad; they are in alphabetical order too. 75 has no sure value: from the sense and the order it may be *rey de Francia*. N. cancels the sign before it. key.tsv says for each sign where its value comes from.

M+ rests on two words (officios, effecto), q on one (platicar).

## The letter of 10 December 1571

EST,LEG,1401,106, [PARES 3551445](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551445): Doria to Philip II in the same cipher, with its decipherment of the time on the same page. letter1571_control.txt has the contributor's copy of both. The key gives 830 of the 851 letters of that decipherment (97.5%): 419 of 436 on the first page and 411 of 415 on the second. Most of the word signs and pairs were learnt from this letter, so this is a check of the whole and not of each sign.

## Count

111 of 116 cipher words are sure (95.7%; 110 until 1 January 2027). Holes: *demostrándole* (a doubtful sign), *platicar* (q, from the sense), *Señoría* (the key gives sezoria), *servimos* (the key gives sertrimos), and 75. `python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- The rules, in our own script, over all signs; the letter of 1571 as above.
- The key tables of this repository were searched for the same order of numbers: none has it. DECODE itself was not searched.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the photographs; the contributor's sealed test. No person has checked the reading.

## Who and what

Juan Andrea Doria (Giovanni Andrea Doria), admiral in the service of Spain. The ambassador is Sancho de Padilla. Julio Centurión had come to Genoa on behalf of France. The contributor points to PARES records on his arrival in December 1571 (3550981) and his expulsion (3661219); we have not opened them.

## Transcription doubts

- 1.03 `11'` (*los*) - read: 11 with a stroke above; checked: image, decode; settled by the contributor, who looked again and measured the ink (issue #5947): the stroke above is as dark as the other marks (130 against 117 to 122), what is below is pale (169 and 201). The reader knew the text; the review could not open the image
- 1.07 `11*?` (*demostrándole*) - read: 11 with a dot above; checked: image (contributor), decode
- 1.04 `E'` (*Señoría*) - read: E, zo; checked: image (contributor), decode; ño is needed
- 1.11 `S.` (*servimos*) - read: S, tri; checked: image (contributor), decode; vi is needed

## Remaining gaps

- the word sign 75, perhaps rey de Francia - blocker: no-key-material; it stands once; the decipherment of 1571 does not have it
- 4 words with a slip or a doubtful sign: Señoría, demostrándole, platicar, servimos - blocker: needs-physical-access; a sharper image, or the decipherment of 1572 that the back mentions, would settle them

## Escalation

- [x] siblings: the letter of 10 December 1571 has its decipherment and is used.
- [x] clear-pages: the clear words of this letter were the way in.
- [x] known-keys: 131 tables compared by the contributor, and the key files searched in the review; none fits.
- [x] print: a web search by the contributor; no edition found.
- [x] key-rebuild: all signs but 75 have a value.
- [x] retry: the doubtful signs were looked at again by the contributor at five times the size.

## Credit

Carlos Ortega (coforfe), with Claude: copy, key, reading and translation (issue #5458, https://github.com/coforfe/carta-doria-1572, texts CC BY 4.0). Strict count and check of the key: the review (AI agent).

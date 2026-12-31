# oviedo1571: Miguel de Oviedo to Philip II, Genoa, 2 June 1571

Status: **read** (158 of 161 cipher words, 98.1%, strict count). The text is not new to the archive: a decipherment of 1571 exists.
Key state: recovered

Catalogue 754, one of its 58 letters. Simancas, Archivo General, EST,LEG,1401,225, [PARES 3552745](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552745), 2 images. All in cipher but the closing. The decipherment of 1571 is EST,LEG,1401,137, [PARES 3551791](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551791); its title does not mention cipher. The contributor found it after he had made the key.

Method: key recovered from ciphertext-only.

## The key

A number is a consonant, in alphabetical order: 2 b, 3 c, 4 d, 6 g, 7 h, 8 l, 9 m, 10 n, 11 p, 12 qu, 13 r, 14 s, 15 t, 16 x; the sign E is v. The mark on it is the vowel; with no mark the consonant stands alone. 17, 18, 19 are a; 20 e; 23, 24 i; 26, 27 o; A y. With a mark: 18 br, 19 ch, 21 cr, 23 fr, 25 gr, 26 pl, 28 tr, Z ll, e rr, t ss; Np is ju and Mp ff. Words are numbers with a line above: 62 negocio, 80 duque de Florencia, 93 reyno, 96 rey de Francia; or letters: cor franceses, cur Francia, li Vuestra Magestad. .N. cancels the sign before it. 5 and 22 do not occur. key.tsv says for each sign where its value comes from.

62 and 23 (fr) are not in this letter. They come from three lines of cipher of 1 July 1571, EST,LEG,1401,142, with the decipherment in the margin.

It may be the Spanish general cipher of the time. On 9 June 1571 Francés de Álava asked the ambassador to give up "la cifra general" (EST,LEG,1401,224, as cited by the contributor). That it is this cipher is his inference. Devos (1950) has not been seen.

## Count

158 of 161 cipher words are sure (98.1%). The holes: *compañía* (the key gives compamia), *de* (do), *tratado* (trasado; the contributor keeps trasado in his text). `python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- The rules, in our own script, over all signs.
- The decipherment of 1571 (period_decipherment.txt, the contributor's copy): without the four words taken from it, the key's output agrees with it at 0.943 of the letters; with them at 0.991. What is left are spellings (advirtiría, advertiria) and the three slips.
- The key tables of this repository were searched for the same order of numbers: none has it. DECODE itself was not searched.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the photographs. No person has checked the reading.

## Transcription doubts

- 1.03 `9*` (*compañía*) - read: 9, m; checked: image (contributor), decode; 10, n is needed
- 1.08 `4+` before CUR (*de*) - read: 4 with +, do; checked: image (contributor), decode; de is needed
- 1.13 `14'` (*tratado*) - read: 14, sa; checked: image (contributor, "a clear 14"), decode; 15, ta is needed

## Remaining gaps

- three words with a slip in the cipher: compamia, do for de, trasado for tratado - blocker: illegible; the cipher has another sign than the word; the decipherment of 1571 has the right words

## Escalation

- [x] siblings: letters of 13 May, 1 July and 6 July 1571 in the same cipher have their decipherment in the margin.
- [x] clear-pages: the decipherment of 1571 was found.
- [x] known-keys: the key files of the repository were searched; none fits.
- [x] print: no edition found by the contributor; Devos not seen.
- [x] key-rebuild: complete for this letter.
- [x] retry: the three slips were looked at again by the contributor.

## Credit

Carlos Ortega (coforfe), with Claude: copy, key, reading and translation (issue #5468, https://github.com/coforfe/carta-oviedo-1571, texts CC BY 4.0). Strict count and check of the key: the review (AI agent).

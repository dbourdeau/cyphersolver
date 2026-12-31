# brook1841: two letters signed Brook, Madrid, September and October 1841

Status: **read** (162 of 168 cipher words, 96.4%, strict count; 64 of 67 and 98 of 101)
Key state: known, kept in the same file; its last 22 values counted on here

Not in the catalogue before issue #5264. Madrid, Archivo Histórico Nacional, DIVERSOS-TITULOS_FAMILIAS,3359,LEG.21,Exp.2, papers of Queen María Cristina, 24 images, [PARES 1352533](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/1352533). Letter no. 3 is image 14; the letter of 7 October is images 23 and 24. The year 1841 is inferred from the people and the plot; the PARES record says 1840.

Method: read with known key.

## The key

A sentence in a letter from Bordeaux (image 5): *Las mamarrachadas y bestialidades del zafio de tu cuñado me han puesto al borde del precipicio y si no me sacas de este apuro no sé lo que va a ser del alma de mi abuela gobernada por el tío vivo y Zaraicejo*. Its letters are numbered in order; ch, rr and ñ are one letter each. Image 6 has the numbers 1-141. 142-163 are the end of the sentence, by counting on; 17 of these values are used, 91 times, in the letter of 7 October. A dot parts letters and a long dash parts words. Common words may be in clear.

## Count

162 of 168 cipher words come whole from the key (96.4%): 64 of 67 in no. 3 and 98 of 101 on 7 October. The six holes: organizados (a number missing), acuerdo (one too many), recibido (two wrong), nosotros (one missing), trabajamos (61 for an a), desmayen (131 for an n). The last number of *aunque* is blurred (30, 2 or 3); all three are e in the key, so the word stands. `python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- The sentence, in our own script, over all numbers: the same output as the contributor's.
- Letter no. 1 of the series (images 18-19, letter1_glosses.txt) has a letter written above each number: 272 of 275 agree.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the photographs. No person has checked the reading.

## Who and what

Both letters are signed Brook. PARES takes Brook for Eugenio de Aviraneta; the contributor could not confirm it and has doubts. The recipient is not named. On the night of 7 October 1841 generals Diego de León and Manuel de la Concha attacked the Royal Palace in Madrid against the regent, Espartero, and failed. The contributor cites Fernando Mikelarena, *Historia Contemporánea* 38, pp. 241-244, for the rising; we have not read it. Herrera, Vento and Durana are not identified.

## Transcription doubts

- 23.22, last number - read: 30?; checked: image (contributor), decode; 30, 2 or 3, all three are e in the key
- 23.18, number 5 - read: 61; checked: image (contributor, two copies), decode; the word needs an a
- 23.24, last number of the second word - read: 131; checked: image (contributor, two copies), decode; the word needs an n

## Remaining gaps

- six words with a wrong, missing or extra letter - blocker: illegible; slips of the writer, or letters that cannot be told apart in the photograph; the words are clear from the sentence

## Escalation

- [x] siblings: letter no. 1 of the series, with its letters above, confirms the key. Nos. 2 and 4 are in the same file.
- [x] clear-pages: the key sentence and the numbered table are in the file.
- [x] known-keys: the key is in the file.
- [x] print: a web search and two articles by the contributor; no reading found.
- [x] key-rebuild: the sentence is complete.
- [x] retry: the six words were looked at again in both copies.

## Credit

Carlos Ortega (coforfe), with Claude: find, copy, end of the key, reading and translation (issue #5264, https://github.com/coforfe/carta-brook-1841, texts CC BY 4.0). Strict count and check of the key: the review (AI agent).

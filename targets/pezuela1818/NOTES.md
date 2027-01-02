# Viceroy Pezuela to the Conde de Casa Flores, Lima, 26 August 1818: a letter printed wholly in cipher, with its plain text

Status: already solved (the plain text is printed under the cipher); key recovered here

Page: https://cyphersolver.com/pezuela1818.html

The Viceroy of Peru, Joaquín de la Pezuela, to the Conde de Casa Flores, Spanish ambassador
at Rio de Janeiro. *Documentos del Archivo de San Martín*, tomo V (Buenos
Aires, 1910), prints the letter in cipher on p. 211 and under it, pp. 211-212, a "Significación de la antecedente". It gives no key.

- Images: Internet Archive item `archivodesanmartin`, file `Volumen 5`, leaves n218 and n219
  (https://archive.org/details/archivodesanmartin). The item carries the Public Domain Mark 1.0; its pages are stamped
  "© Biblioteca Nacional de España". They are not copied here.
- Files: `transcription.txt`, `key.tsv`, `decryption.txt` (key output, unedited), `reading.md`, `decipherment_1818.txt` (the
  printed plain text), `translation.md`, `control.py`.
- Replay: `python targets/pezuela1818/replay.py`.

## What it says
Two years before San Martín landed, the viceroy reports a conspiracy discovered in Lima and Callao, and expects an attack from
Chile by sea and land. He cannot muster five thousand men, mostly recruits and many without arms. His only hope is the troops due from
Cádiz. He also fears that the letters are not safe in the hands of Portuguese chiefs and looks for another way to send them.

A clear letter of the same day to the same man, printed just before it (pp. 209-211), explains the last lines. Pezuela proposes a regular
correspondence by way of Santa Cruz and has ordered its governor, Francisco Javier de Aguilera, to send an express from there to Cuyabá with "estas
cartas", under cover to the Portuguese captain general there, Colonel Oyenhausen.

## System
One letter for one letter, words divided as in clear. 24 cipher letters occur; a, p and w do not. z = n and ñ = z are two signs. The key has no order that we could find.

## Extent

| Count | Words |
|---|---|
| **Every letter given by the key for the letter as printed** | **139 of 206 (0.675)** |
| With the holes filled from the printed plain text | 206 of 206, but see the next line |
| of these, one word (*y* before *del país*) is not in the printed plain text and rests on the sense | 1 |

- By letters: 867 of 943 (91.9%).
- The print is worn but clear, and the two copies differ in one letter, so the count from the image alone is the same.
- 67 words have at least one wrong letter in the print. The commonest fault is one g where the sense has *-os-* (cipher ej): 14 words,
  as *belg* for *todos*. Others are single wrong letters, as *uch* for *por* (four times) and u for n as the word *y* (five times).
- We cannot say whether these faults are the cipher clerk's or the printer's.

## The cipher and the printed plain text are not the same text
The printed plain text has words the cipher lacks: *de*, *hay*, *muy*, *aquí*, *hasta hoy*, *dos*, *tocaremos*, *cartas*, *los*, *ahí*, and a whole
sentence on Chile's naval forces and ten thousand men. The cipher has one *y* that it lacks, and *V.* for *usted*. The edition marks the
piece "B. aut.", perhaps *borrador autógrafo* (autograph draft). If so, the plain text may be the draft and not a decipherment.

## How the key was found, and the check
The printed plain text had been seen before any work on the cipher, so this is not a solution from the ciphertext alone.
`control.py` was then run without it: a search on the cipher, with the repository's Spanish model, reaches one and the same key from 8 of 8
random starts (-2.627 per 4-gram). The same search on shuffled letters reaches -5.633 at best. That key agrees with the printed plain text
throughout and is `key.tsv`.

## Transcription doubts
Two independent copies from the page images. They differ in one letter: the single-letter word in line 4, *n* in the first copy and
*u* in the second. The image shows u. A third copy, made later by another agent without sight of these, has the same 943 letters.
Independent AI check; no person has compared the readings with the scans.

- Line 3, *Jk*: clear in the print, but the key gives "su", which makes no sense. We read *he* (*Iq*), from shape and grammar; *aquí*
  would be four letters, *ofkt*. The printed plain text has both (*Aquí he descubierto*), so *aquí* is then missing from the cipher. This is an inference and the word is counted as a hole.
- Line 15, *zkq jbhoj*: one word (*nuestras*) divided in the print, counted as two. Counted as one, the share is 138 of 205.

## Who read it before
The editors of 1910, or the writer of the plain text they print. No printed key and no other edition of the cipher was found.

## Remaining gaps
- 67 words with a wrong or missing letter in the print: only the manuscript can show whether the fault is the printer's (San Martín's
  papers, Museo Mitre, Buenos Aires, as the preface to tomo I says; not seen).

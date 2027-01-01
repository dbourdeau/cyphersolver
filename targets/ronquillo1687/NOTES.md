# Pedro Ronquillo to the Count of Oropesa, London, December 1687 (BNE Mss/9400)

Status: read in part, open avenues. 484 of 529 words (91.5%); one sign has no value and several code words rest on the sense.
Key state: recovered for syllables and letters; partial for the code words.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11988. Madrid, Biblioteca Nacional de España, Mss/9400, ff. 20-26v ([scan](https://bnedigital.bne.es/bd/card?id=3b15ff3d-8865-4419-910d-b51a1308a08d), images 22-29). The cipher is on ff. 20v-22v (passage A, 67 lines) and 23r-23v (passage B, 24 lines); the rest is in clear. Ff. 24-25 are a separate sheet of news. The printed inventory gives 22 December; on f. 26v only the first "2" can be seen.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md)

## What it says

Ronquillo has begun to suspect a rebellion in England and doubts that the army will follow James II in matters of religion. The writer fears that the French want king and kingdom divided, and is suspicious of the quick departure of the marquis of Albeville. The second passage proposes to win over the queen through the marquis Cataneo, and to write to her about her pregnancy.

## Key

- Syllables stand for other syllables with the same vowel, in rows: b=c, c=d, d=f, f=g, g=h, l=r, m=n, n=p, p=qu/c, r=s, s=t, y=m, z=v; barred h = l.
- Two-figure numbers are letters or closed syllables; three-figure numbers are words, mostly in alphabetical order.
- A bar through a group changes its value. `pe` is both *que* and *ce*, `pi` both *qui* and *ci*.

## How it was found

Carlos Ortega (coforfe), with Claude Code, from the signs alone. The Ronquillo key of December 1675 published by Miguel Vázquez-Prada Baillet goes in rows of five; it does not fit this letter, but a search restricted to rows did work. The table was completed on passage A, frozen, and tested once on passage B: it kept 0.90 of its advantage over 999 shuffled tables (contributor's record; not repeated here).

## What was checked

- The review applied the key to all 91 lines: 1,161 groups, 161 different, the same output as the contributor's.
- Lines 23r.01-05 agree with a crop of the scan published by the contributor. The rest was not compared: the library's site refused the review's script.
- Words were counted again. The contributor counts 28 of 530 as marked (94.7% read). Here the words from codes known from the sense alone are holes too, and so is *reino* (B_ with #): 45 of 529.

No person has checked the signs or the reading.

## Prior work

No reading found by the contributor (web, GitHub, Zenodo, 25 December 2026). Simancas, the Archivo Histórico Nacional and Maura's *Correspondencia entre dos embajadores* were not checked.

## Transcription doubts

- *reino* (B_ with #) - read: Reina and a doubtful l; checked: image, decode (the contributor's reading; the sense asks for *reino*); open
- the other marked words are doubtful as values, not as signs - read: as in key.tsv; checked: image, decode (by the contributor)

## Remaining gaps

- code words that rest on the sense (*Francia, franceses, reino, guerra, Holanda* and others) - blocker: workable (see Open avenues)
- 72-, once - blocker: no-key-material
- letters left out, or cut off at the line ends - blocker: illegible

## Open avenues

Other cipher letters of Ronquillo from London of 1686-88, if they use this table, would settle the code words.

## Escalation

- [x] siblings: our catalogue, the research folders and a web search (26 Dec 2026) show no other cipher letter of Ronquillo of 1686-88; the letters of 1675 and 1676 are in other keys. Simancas was not searched
- [x] clear-pages: the clear part of the letter does not repeat the cipher
- [x] known-keys: the key of December 1675 does not fit
- [x] print: a web search (26 Dec 2026) found no printed text of this letter; Maura's edition was not seen
- [x] key-rebuild: all syllables have values
- [x] retry: code words tried in their places in the alphabet

## Provenance and licence

Transcription, key, reading and translation: Carlos Ortega (coforfe) with Claude Code, issue #3943, CC BY 4.0 (https://github.com/coforfe/carta-londres-1687). The review marked more words as doubtful and counted again.

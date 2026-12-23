# Giovanni Battista Gondi, Venice, 6 July 1644 (lead 1559): key only

Status: already solved. A gloss of the time covers all the cipher of 1r-2v. This folder adds the key taken from it; no reading is claimed.

## Document
Biblioteca nazionale centrale di Firenze, Autografi Palatini IV/77, 2 leaves, 4 written pages, on Internet Culturale. BNCF allows links only: no image is included.

**Corrections to lead 1559.** The letter is signed "Giob. Gondi" and the library's own metadata names Giovanni Battista Gondi (1589-1664) as sender and Leopoldo de' Medici as addressee, not Cosimo Minerbetti and an unnamed recipient. It has four pages, not one leaf.

## System (`key.tsv`)
Contiguous figures, several letters to a value: 3 a, 4 u/v, 5 o, 6 e, 7 i, 8 d, 9 p (key.tsv), 1 f/g, 10 b/c, 30 l/r, 40 n/s, 50 m/h, 60 t. An accent doubles the letter; a bar marks a word (4 et, 5 che, 7 non, 8 per); 80 is con; numbers from 209 to 288 are words, names and pauses. A figure followed by 0 is one unit, so the cutting is not ambiguous. The gloss can run up to a line ahead of or behind the cipher.

## Test
`frozen/` is the set as run (protocol in French). Key fixed on 1r-1v, then compared once with the gloss of 2r-2v (542 cipher units): agreement 0.880, best of 200 permuted keys 0.557, mean 0.212 (thresholds 0.85 and best control + 0.30). `python3 mesure.py`, run in that folder, gives the same figures. Hashed locally with no outside time stamp, and the pages had been seen at full-page size before: not a held-out test under PR #1014.

## Limits
- One transcription by an AI reader who could see the gloss; no person has checked it. Only 2r-2v is transcribed (`transcription_2r2v.txt`, `gloss_2r2v.txt`); the key was read directly on 1r-1v.
- Abbreviations of the gloss were expanded.
- Open: barred 6; 288 (probably a pause); 253 *questo* is probable.

## Prior work (searched 22 December 2026)
- `research/leads.json`: lead 1559 only. HCPortal AI register (2,184 entries): two other Gondi, of 1594.
- DECODE public list (10,106 rows): no Gondi. It has Tuscan keys dated 1643-1644 in the Archivio di Stato di Firenze (records 6440-6443, 6600 and others): not opened, so this key may be among them.
- Cryptiana: index, Italian page, "Polyphonic Substitution in Italian Numerical Ciphers", "Variable-Length Symbols in Italian Numerical Ciphers", unsolved page: this letter is not mentioned.
- No edition was found; an earlier one cannot be excluded.

# silva1552: Diogo da Silva, Trent, to João III, 31 March 1552

Status: read, 26 of 27 cipher words (96.3%).
Contributed by Dragynrain (issue #5579, December 2026). Catalogue 13154.
Method: key recovered from ciphertext-only.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/lencastre1553.html)

The page is shared with `lencastre1553`, which has another key.

## The letter

Lisbon, Torre do Tombo, [Gaveta 2, maço 5, n.º 48](https://digitarq.arquivos.pt/documentDetails/ebba605a7011435c8c2e5a6d283b9582), image 0007. Printed in *Corpo Diplomatico Portuguez* VII, [p. 130](https://archive.org/details/corpodiplomtic07acaduoft/page/n141/mode/1up): "Por nenhuma das cifras
que conhecemos podemos traduzir esta passagem". Five lines of figures at the end of a clear letter. Printed again as bare figures in *Gavetas* I (1960), p. 713 (contributor).

## The key

One or two figures for a letter, run together inside a word. 17 letters, 18 numbers; m has two (32, 53).

## What was checked

- All 143 figures against the manuscript image and the print (review, 31 December 2026). The print lacks one: the manuscript has 40, a small 9 above the line, then 5970. A crossed-out group stands after 26349.
- The key over all figures by script (decode.py --check).
- The statistical test (docs/_validate.py) passes.
- Not checked: the contributor's solver and its tests; Castro, *Portugal no Concílio de Trento* (1944-46), which could hold an earlier reading.
- No person has checked the reading.

## Transcription doubts

- 4095970 (*todo[s]*) - read: 4095970; checked: image, decode; the small 9 stands above the line; the print has 495970.

## Remaining gaps

- 70 (last number of *todo[s]*) - blocker: too-short

## Escalation

- [x] siblings: no other cipher of Silva's is known.
- [x] clear-pages: the rest of the letter is in clear.
- [x] known-keys: the key of `lencastre1553` is another one.
- [x] print: two editions, both with bare figures.
- [x] key-rebuild: done.
- [n/a] retry: one number is open.

## Credit

Dragynrain, with Claude Opus 5.6 (issue #5579).

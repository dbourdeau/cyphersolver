# Het Utrechts Archief sweep (2026-12-24): HUA 215 (Port-Royal) inv. 3051

Run by Claude agents (Claude Sonnet 5.6) for Brice Dudout. A lead, not a reading.

## The item
Copies of letters of 1664-66 to Mère Angélique de Saint-Jean, which the inventory gives to Le Maistre de Sacy
(attribution not checked). Numbers stand for persons (the copyist's note, p. 140). On p. 133 the writer states a
small cipher: vowels a e i o u = 1 2 3 4 5, extra figures (read by us as covering 6-9) for e, and for a consonant
the letter before it in the alphabet (A for B, B for C). A few words in it follow on pp. 139-140. No long
enciphered letter was found.

## What the key gives
Protocol, words and script were hashed before the measurement (`FREEZE.sha256`, `PREREG.md`); output in
`RESULT.txt`. It was not blind: the measurer had seen quick readings from the first pass.

| page | written | key gives | status |
|---|---|---|---|
| 140 | 01q3r | paris | read |
| 140 | L1q37 Bk13q7 | marie claire | read |
| 139 | S24c4q7 | teodore (Théodore) | read |
| 140 | C4q4... | doro... | Dorothée is a conjecture |
| 140 | Bg1l ... qc | cham...rd | Chamillard is a conjecture |
| 139 | Bimc3cq | not a word as written | unread (Candide would need two characters changed) |
| 139 | G1...397 | not a word as written | unread |
| 140 | (31t37 | not a word as written | unread |

## The test, and its limit
- Words as read on the page images: trigram score -3.580; the best of 200 random keys is -3.714 and the best other
  letter shift -4.072. Pass.
- Words as in the raw machine transcription (made without a key): -4.765; 72 of 200 random keys do as well. **Fail.**

The machine transcription confuses the figures and letters of these words, so the support rests on image readings
made by someone who already had the key in mind. A fresh reading of pp. 139-140 from the images, without the key,
is needed.

## Search and prior work
No earlier reading found in this repository (files, issues and pull requests searched on 24 Dec 2026), nor in three
web searches by the first pass. **Not seen:** Sacy, *Lettres chrétiennes et spirituelles* (1690), the editions of the
letters of Angélique de Saint-Jean and of Arnauld, and the work of the Société des Amis de Port-Royal. Specialists
may well know these letters and names.

## Access
Page text: the public API of openarchieven.nl (HUA 215 inv. 3051, document 5588393). Images: viewed by the first
pass in the Transkribus viewer of Het Utrechts Archief; none is stored or reproduced here. To rerun, save the page
texts in one file with a line `=== p. N ===` before each page and give it to `measure.py` from this folder (the
file we used is not committed; its SHA-256 is in `FREEZE.sha256`).

## Left
Read the numbered words on the images; compare with the printed editions; build the table number -> person
(12 and 13 appear to be the Archbishop of Paris and M. Chamillard from pp. 140-141).

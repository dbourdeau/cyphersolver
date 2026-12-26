# madrid1628: Madrid newsletters to Urbino, partly in cipher, April to June 1628

Status: finished (key rebuilt from a decipherment in the same volume; write-up `docs/madrid1628.html`)

Vatican Library, Urb. lat. 1114 pt. 3 ([viewer](https://digi.vatlib.it/view/MSS_Urb.lat.1114.pt.3/0443)), a volume of newsletters from the library of the dukes of Urbino. Four Spanish newsletters from Madrid
have passages in cipher:

| Letter | Cipher | Decipherment of the time | Signs |
|---|---|---|---|
| 22 April 1628 (f. 695r-) | f. 695r (image 409) | f. 696r (image 411) | 208 |
| 29 April 1628 (f. 711r-) | f. 712r (image 443) | **none found** | 315 |
| 6 May 1628 (f. 713r-) | f. 714r (image 449) | slip 713a (image 447) | 218 |
| not dated, after 6 May 1628 (f. 715r-v) | f. 715r, two passages, and f. 715v (images 451, 452) | f. 716r (image 453) | 413 |

Writer and recipient are not named. The undated letter says that the Count of Monterrey will leave two days after St John's day (24 June), so it was written before that; the letter of 6 May already speaks of his leaving.
Stornajolo's catalogue (Codices Urbinates Latini III) marks the letters of ff. 695, 711 and 713 "litteris secretioribus". It mentions neither the decipherments nor the cipher on f. 715.

At the foot of f. 712r a pencil note says "v. cifre p. 613": see the cipher, p. 613. That is the old number of f. 696r, the decipherment of the first letter. So somebody had already
seen where the key to f. 712r is. No reading of f. 712r was found in the volume (all of part 3, ff. 496-776, was paged) or in print.

Found on 26 Dec 2026 in the sweep `research/sweep_2026-12-26_vatican_early/`.

## Result

Simple substitution, one sign for each letter, 20 signs, plus a small ring that is a second sign for o on f. 715r. 1,154 signs in all. The key comes from f. 695r laid on f. 696r (207 signs and one under a blot; no sign has two values).

- **f. 712r, the passage without a decipherment.** The courier from Paris brought only a letter for the French ambassador, who went to the king. He is said to have protested that France must help the Duke of Mantua in any
  case, even if it had to come to terms with the Huguenots. Since then Olivares sends for him two and three times a day, and an agreement is thought possible.
- f. 695r: the Mantuan ambassadors offer to pull down the fort of Casale. The king sends them to the Emperor and says he knows nothing of the wars in Italy.
- f. 714r: Spinola is reproached by the king and council for not relieving Grol. He says the place mattered little; they produce his own letters, which called it most important.
- f. 715r-v: libels against the king and Olivares in Toledo and Madrid; talk of exchanging Monferrato; a secret envoy leaves "tomorrow" for the talks on a long truce with the Dutch.

Files: `cipher.txt`, `key.tsv`, `decrypt.txt` (mechanical), `reading.txt`, `translation.txt`, `contemporary.txt` (the three decipherments of the time), `decode.py`, `replay.py`.

## How it was checked

- The key made from f. 695r alone gives the text of the two decipherments at slip 713a and f. 716r when it is applied to ff. 714r and 715r-v (631 signs). The words agree except where the decipherer turned the spelling
  towards Italian (mortification, Spinola, Cremoneso) or slipped ("dunque" for "duque"). The transcriptions of ff. 714r and 715 were made with the key known and the decipherments seen, so this was not a blind test.
- f. 712r gives connected Spanish with one wrong sign in 315.
- Replay: 1,151 of 1,153 signs exact, two marked corrections; one sign more is under a blot (f. 695r).
- Letter-model test: see `profile.json`, `outcome.validation`.

Measured by words (258 words in cipher): 22 April 45 of 46, 29 April 71 of 72, 6 May 44 of 45, the undated letter 95 of 95.

## Earlier work

DECODE keyword search "Urb.lat.1114": no record. `known.py`: only our own sweep. Web searches of 26 Dec 2026: nothing on these letters. Not opened: editions of Spanish avvisi, the Urbino papers in Florence
(Archivio di Stato, Ducato di Urbino).

## Remaining gaps

- none in the cipher. Three words have a letter corrected or supplied: m[i]nistros, menes[t]er, pla[z]a.

## Transcription doubts

- i (f. 695r, ministros) - read: ?; checked: image, decode, transcription; under a blot; the decipherment has "hinistros".
- small ring (f. 712r, menester) - read: O, so o; checked: image, decode; a ring where the reversed c for t is expected; taken as the writer's slip.
- small ring (f. 715r, "salido" and "Monferrato") - read: o; checked: image, decode, transcription; both words stand in the decipherment.
- fourth sign of "plaza" (f. 714r) - read: F, so f; checked: image, decode, transcription; an f sign, thickly inked; the decipherment has "Plasa".
- blot before "aquella" (f. 714r, line 5) - read: a cancelled sign, left out; checked: image, decode, transcription; one a stands before the blot and one after; the words are "que a quella" in the decipherment.
- blot after "correo" (f. 712r, line 1) - read: a cancelled sign, left out; checked: image, decode; the sentence is complete without it.
- "le saccaron" (slip 713a) - read: le(?); checked: image, decode; the cipher has le.

## Escalation

- [x] siblings: all four letters transcribed; the rest of part 3 has no more cipher. Urb. lat. 1111-1113, 1115-1119 and parts 1 and 2 of 1114 were not paged.
- [x] clear-pages: ff. 696r, 713a and 716r are the decipherments of the time.
- [x] known-keys: not needed.
- [x] print: see Earlier work.
- [x] key-rebuild: every sign has a value.
- [x] retry: the doubtful signs looked at again at full size.

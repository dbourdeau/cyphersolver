# Des Mottes to the Duke of Villahermosa, Madrid, 19 April 1679 (BNE Mss/2408, ff. 518r-521r)

Status: read in part, open avenues. 236 of 372 cipher words (63.4%). The text was known before: a French translation of 1679 stands in the same volume.
Key state: recovered from adjacent plaintext, 105 signs (63 firm, 39 probable, 3 doubtful).

| Part | Words the key gives in full | Share |
|---|---|---|
| ff. 518r-520r, from which the table was made | 170 of 256 | 66.4% |
| ff. 520v-521r, set aside before | 66 of 116 | 56.9% |
| All | 236 of 372 | 63.4% |

[Signs](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [words with marks](words.txt) · [French](reading/letter.md) · [English](translation/letter.md) · [translation of 1679](source/period_translation.txt)

Contributed by Carlos Ortega (coforfe), with Claude, issue #6048, 1 January 2027. Contributor's repository: https://github.com/coforfe/carta-desmottes-1679 (text CC BY 4.0; commit e640dc6 seen in the review).
Write-up: https://cyphersolver.com/desmottes1679.html

## Source

Madrid, Biblioteca Nacional de España, Mss/2408, the first volume of the letters to the Duke of Villahermosa, governor of the Spanish Netherlands. No. 202 of the printed *Inventario general*, vol. VII ("Des Mottes").

- The letter, in French, partly in clear: ff. 518r-521r, images 521 (right) to 524. https://bnedigital.bne.es/bd/es/viewer?id=c8c4fef0-4231-43f0-9270-c8a6f84a4215&page=521
- The translation of the time, all in clear, by another hand: ff. 516r-517v, images 519 (right) to 521 (left).
- The writer is the baron Des Mottes and de La Berlière (Inventario and subscription, by the contributor). The date is on f. 521r.

No image is kept here, and the review opened none.

## What it says

- If Marmol leaves, the council has only Bergeyck and the abbot of Bellevaux, and Bergeyck will be the master. The cipher has *Belvaux*, the translation *Vellebaux*.
- Don Balthasar de Molinet has a plan. The bishopric of Namur is vacant. Propose the abbot, and the duke can put a man of his own in the council.
- The country would save nine thousand florins a year. Even a refusal would show that the duke means well.
- The abbot does not speak Flemish. That does not matter, because Namur is a Walloon country.
- Keep it secret from the Council of State. Bergeyck is for councillor Pochet, and the chief president could block it.
- The abbot is high dean of Besançon and was sent to Regensburg.

## System

- Numbers of one or two digits stand for French syllables (53 *de*, 64 *le*, 75~ *po*) and for letters (21 *n*, 18 *a*).
- A bar changes the value: 57 is *ni*, 57~ is *re*. So does a line under the number: 14 is *l*, 14_ is *p*.
- Some letters are signs: *f* is *se*, *y* is *s*, *g* is *er*, + is *ur*.
- u and v are one letter: 80 is *ve*, and *ue* in *langue*.
- 564 is *dt*, short for *dit* ("the said"); 94 is *faire*.
- 947 signs in the copy, 84 of them marked as doubtful.

## How the key was found (contributor's record)

1. Nine tables and key sheets from Mss/2408-2415 were tried. None gives French ([source/comparacion_claves.txt](source/comparacion_claves.txt)).
2. Ff. 520v-521r were set aside ([source/parte_apartada.md](source/parte_apartada.md), commit 48c1ffa of the contributor's repository).
3. The cipher of ff. 518r-520r was set against the translation. This gave the table (commit a76f1f2).
4. Then the part set aside was copied and tested.

## Evidence for the key

- Ff. 520v-521r, the closed table against the translation of 1679. Contributor: 403 of 429 letters agree (93.9%), doubtful signs left out; best of 1,000 shuffles 52.2%. Our own script, doubtful signs counted: 418 of 462 (90.5%); best of 100 shuffles 48.5%.
- Our test ([validation.tsv](validation.tsv), model of French of the 17th century): the key scores -2.413 for each letter; the best of 200 random keys -3.508; the best table made for shuffled signs -2.610.
- Cipher and clear text make one sentence many times, for example *il sera apropos de* | tenir la chose secrete | *et de ne le pas mesme* | faire cognetre.

**The copy is not blind.** The translation was at hand. F. 517v, the translation of the part set aside, shows through on f. 518v, and a few of its words were seen by accident.

## Counting

`python scripts/count.py` counts [words.txt](words.txt). The review divided the cipher into 372 words. A word is a hole when a part of it is in the fold, has no value or is not what the key gives (107), when one of its signs is marked "?" in the copy (25), or when the letters differ from the key output (5; three of these only in spelling: *conseilier* twice, *pousser*). One word is in the last two groups.

- The number of words in the fold is an estimate from the translation of 1679.
- Without the "?" rule the share is at most 71%. The state does not change.
- The contributor gave no count of words.

## What was checked

- The maintainers repeated the test with their own script, divided and counted the words, and read the letter from start to end. The French is connected.
- The English and the marking of the cipher words were made in the review.
- Not checked: the images, the comparison with other tables, and whether the letter is printed.

## Prior work

- The French translation of 1679, in the same volume. So the text is not new. The table is the new part; we found no earlier one.
- Issue #6043 (the same contributor) names this letter as no. 202 of the Inventario.
- [targets/borja1675](../borja1675) has letters of Francisco de Borja to the same duke, in another cipher.

## Transcription doubts

- 26 - read: a in *abbe* (519v.02), no sense in 518v.11; checked: image (by the contributor, not opened in the review), decode; open
- t - read: ir in *scavoir*, r in *bourgogne* (518v.12); checked: image (by the contributor), decode; open
- barred 47 - read: go in *bourgogne*, *en* in 519r.16 (perhaps a wrong copy of barred 43); checked: image (by the contributor), decode; open
- on~ - read: ro, but *florins* (519r.19) and *fois* (519r.07) want another value; checked: image (by the contributor), decode; open
- ff. 520v.19 to 520v.24 - read: in pieces, several signs seem wrong; checked: image (by the contributor), decode; open
- h~ at 518r.12 and the first sign of 518r.10 - read: no value; checked: image (by the contributor), decode; open
- the 84 signs marked "?" in transcription.txt - read: as given; checked: image (by the contributor), decode; open

## Remaining gaps

- Line ends in the binding, most of the 107 words that the key does not give in full - blocker: needs-physical-access
- 25 words with a doubtful sign - blocker: workable; look at the images again
- The signs that clash: 26, t, barred 47, on~ - blocker: workable
- Ff. 520v.19 to 520v.24 - blocker: workable; copy these lines again

## Open avenues

1. Copy the letter a second time, without the translation at hand, and compare the two copies.
2. Look again at the 84 doubtful signs, and at every 47~, *t* and *on~*.
3. Look for other letters of Des Mottes or Molinet in this cipher in Mss/2408-2415. They would have words that are not in the fold.

With 43 more words the letter would reach 75%.

## Escalation

- [x] siblings: no other letter in this cipher is known here; the volumes were not searched for one in the review
- [x] clear-pages: the clear parts are copied and run on into the cipher
- [x] known-keys: nine tables and key sheets of these volumes, none fits (contributor)
- [x] print: the printed Inventario names the letter; no printed text known, no search made in the review
- [x] key-rebuild: table from ff. 518r-520r with the translation of 1679
- [ ] retry: a second copy of the doubtful signs is the next step

## Files

| file | what |
|---|---|
| `transcription.txt` | the signs, with the clear text |
| `key.tsv` | the key: sign, value, grade, words where it is seen |
| `decryption.txt` | key output, nothing corrected |
| `words.txt` | every cipher word with its mark |
| `reading/letter.md`, `translation/letter.md` | French and English |
| `scripts/decode.py`, `scripts/count.py`, `replay.py` | decode, count, compare |
| `source/` | the translation of 1679, and the contributor's plan, test and key comparison (Spanish) |

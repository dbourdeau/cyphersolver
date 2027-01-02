# Prospero Colonna to Charles V, Milan, 24 December 1522 (BNE MSS/20210/36/3)

Status: read. 1,311 of 1,447 cipher words (90.6%). A decipherment of the time existed (seen by Bergenroth before 1866) but is not found.
Key state: recovered from the ciphertext; twelve code words have their value from the sense only.

| Page | Words read | Share |
|---|---|---|
| f. 1r | 267 of 291 | 91.8% |
| f. 1v | 238 of 266 | 89.5% |
| f. 2r | 263 of 283 | 92.9% |
| f. 2v | 177 of 198 | 89.4% |
| f. 3r | 205 of 224 | 91.5% |
| f. 3v | 161 of 185 | 87.0% |

[Signs](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [words with marks](words.txt) · [Italian](reading/letter.md) · [English](translation/letter.md)

Contributed by Carlos Ortega (coforfe), with Claude, issue #6042, 1 January 2027. Contributor's repository: https://github.com/coforfe/carta-colonna-1522 (text CC BY 4.0, programs MIT; commit d69e51d seen in the review).
Write-up: https://cyphersolver.com/colonna1522.html

## Source

Madrid, Biblioteca Nacional de España, MSS/20210/36/3. Original letter, signed, in Italian. Six pages (ff. 1r-3v) almost wholly in cipher, 146 lines; f. 4r is in clear. Viewer, images 5-8: https://bnedigital.bne.es/bd/es/viewer?id=5723ed06-52c3-4ab5-8f63-21113be6823e

No image is kept here, and the review opened none.

## What it says

- Colonna's messenger Ioan Vincenzo Cossa is back. In France he was taken to Paris, held for two days, and his papers were looked at.
- The pope (Adrian VI) hesitates to enter the league and to give Modena and Reggio back to the duke of Ferrara. Colonna asks for a man whom the pope knows, to move him, and for the help of the datary Henchuort.
- The Swiss are being courted by both sides.
- The states of Milan and Genoa are exhausted. The landsknechts had to be dismissed, because there was no money. More money is needed, also from the king of England.
- Don Ioan Manuel wanted to march on Siena and Lucca for money. Colonna and the marquis of Pescara almost agreed; the duke of Sessa was against it. They wait.
- Postscript: news from Rome is better. Cardinal Petrucci is dead; Colonna has left the matter of Siena to the viceroy of Naples and the duke of Sessa.

## System

- **Syllables.** A large letter gives the group of consonants: *f* for b, c, d; *L* for g, m, n; *s* for l; *d* for p, q, r, s; *m* for t, u, x, z; *g* and *q* for two consonants (*sta, tra, pra, fra*). A small raised letter gives the syllable. The small letters follow no order.
- **Letters.** Single letters have their own signs, a frequent letter up to four. *cc*, *ff*, *ll* and *ss* have one sign each.
- **Code words.** 18. Fifteen are Latin words: *gloria* is *per*, *genus* is *che*, *delectatio* is the pope.
- **Fillers.** Seven signs mean nothing: *roma*, *Iuppiter*, *bacchus*, *fulgores* and three small marks. At the end of the letter they stand on both sides of a few words in cipher inside the clear text.
- 3,470 signs, 227 code words and 76 fillers; 166 different. Of the 141 signs for letters and syllables 124 are firm and 17 are used once.

In the files a sign is written as base letter and raised letter together (`f11` is f with a raised 11). `key.tsv` gives the printed form.

## How the key was found (contributor's record)

1. Ff. 1r-3r were copied from the viewer. F. 3v was set aside.
2. A program looked for the table that gives the best Italian, with a four-letter model from Sanuto's *Diarii* and letters of Guicciardini and Castiglione.
3. One letter for each sign failed. A control text in such a cipher was solved, so the system had to be another one.
4. With letters and syllables two independent runs reached the same partial table. The rest was found by hand, with the photograph for each doubt.
5. The table and a prediction were stored before f. 3v was copied (commit 58e504d by the contributor's record; the copy of the repository seen in the review did not have the old commits).

**What was known before.** The contributor had seen a few lines of Bergenroth's summary: Cossa stopped at Narbonne and taken to Paris, the divided Swiss, the vessels between Barcelona and Genoa, the thanks. The search did not use them, but they helped to recognise the first phrases.

## Evidence for the key

- F. 3v, the page set aside: 441 of 444 signs had a value. The score for each letter is -1.945; the best of 999 shuffled tables reaches -3.195 (contributor; not run again, see [source/](source/)). The copyist of f. 3v knew the table.
- Clear text and cipher make one sentence on f. 3v: *scripto qua che se mandasse un homo ad* | Siena | *per usar alcuni modi et persuasioni ad* | quella cità | *in nome de V. M.ta*.
- Bergenroth's summary has the same matters in the same order (contributor). One point differs. By Bergenroth the pope insists that the duke of Ferrara give Modena and Reggio back; the letter says that the pope is reluctant to have them given back to the duke.
- Our test ([validation.tsv](validation.tsv), model of Italian 1490-1620): the key scores -2.033 for each letter; the best of 200 random keys -3.222; the best table made for shuffled signs -2.667. Code words from the sense and signs used once are left out.

## Counting

`python scripts/count.py` counts [words.txt](words.txt). A word is a hole when it is corrected, supplied, doubtful or not understood, when it is a code word whose value comes from the sense, or when it rests on a sign used once. Words in clear are left out.

- 136 holes: 73 words from the sense (*Sua Santità* is two words, *re de Inghilterra* three), 46 with a corrected or unresolved sign, 17 with a sign used once.
- The contributor has 1,328 of 1,418. A code word counts as one word there, and signs used once are not holes.

## What was checked

- The maintainers put the contributor's 52 corrections into the sign copy and applied the table with their own script. The result is the contributor's Italian text in all 146 lines; every difference is marked there.
- The Italian was read from start to end.
- Not checked: the images, the contributor's programs and shuffle figures, and whether the letter is printed somewhere.

## Prior work

- Gustav Bergenroth, *Calendar of State Papers, Spain*, II (1866), no. 512: "Italian. Holograph in cipher. Contemporary deciphering, pp. 5", with an English summary. The contributor looked at images 1 to 17 of this item and did not find that decipherment.
- The contributor found no full text in print.
- Our key files were searched for the Latin code words (*tenuit*, *misceri*, *extulit*, *interea*): no match.
- Two other letters of Colonna in cipher, 10 and 28 January 1523, are catalogue entry 2871 (Real Academia de la Historia, Salazar A-27, ff. 61-62 and 93-94). They are not online. This key may open them; not tried.

## Transcription doubts

- 1r.04 *lo relatirno* - read: [?relaxorno], "let him go"; checked: image (by the contributor, not opened in the review), decode; open, kept as a hole
- 2r.10 *mipo* - read: [?impono]; checked: image (by the contributor), decode; open, kept as a hole
- 3r.08 *stava fiti* - read: [?fixo]; checked: image (by the contributor), decode; open, kept as a hole
- single *e* without sense at 2r.03, 2r.04, 2r.07, 2r.25, 3v.17, and *et* at 2r.27 - read: as written; checked: image (by the contributor), decode; open, kept as holes
- *numine* (2r.14) and *tantas* (2r.06) - read: landsknechts and Milan, from the sense; "Germans" is possible for the first; checked: image (by the contributor, the words are plain), decode; open, kept as holes

## Remaining gaps

- 73 words in twelve code words known from the sense - blocker: no-key-material; the decipherment of the time would settle them
- 46 words with a corrected or unresolved sign - blocker: illegible; looked at again by the contributor on the photograph
- 17 words that rest on a sign used once - blocker: open-codes; no second place tests the sign

## Escalation

- [x] siblings: catalogue 2871 (two letters of January 1523) is not online; no other letter in this cipher is known here
- [x] clear-pages: the clear parts of ff. 2v, 3r, 3v and 4r are copied; they run on into the cipher
- [x] known-keys: the Latin code words searched in the key files of the repository, no match
- [x] print: Calendar of State Papers, Spain, II, no. 512 (summary only); no full text found by the contributor
- [x] key-rebuild: table from the ciphertext, closed before f. 3v was copied
- [x] retry: 52 places looked at again on the photograph ([source/decisiones_v1.tsv](source/decisiones_v1.tsv), [v2](source/decisiones_v2.tsv))

## Files

| file | what |
|---|---|
| `transcription.txt` | the signs, 146 lines, with the 52 corrections |
| `key.tsv` | the key: sign, printed form, value, kind, grade, count |
| `decryption.txt` | key output, nothing corrected |
| `words.txt` | every cipher word with its mark |
| `reading/letter.md`, `translation/letter.md` | Italian and English |
| `scripts/decode.py`, `scripts/count.py`, `replay.py` | decode, count, compare |
| `source/` | the contributor's list of corrections, prediction and test results, in Spanish |

# Jean de Monluc, two letters from Konin, 5 February 1573 (BnF fr. 4735, ff. 84-87)

Status: read (2 Jan 2027). To Charles IX 130 of 140 cipher words (92.9%); to Brulart 102 of 106 (96.2%). Key state: S. Tomokiyo's "Monluc's Cipher 1" with added jargon words.

Contributed by Alex4DB, [issue #6130](https://github.com/dbourdeau/cyphersolver/issues/6130). The contributor's line on tools: Claude Opus 5.6, Python scripts.

**Not a first solution.** The letters were deciphered when they arrived: the decipherment stands between the lines and in the margins, and part of it is lost in the binding. S. Tomokiyo published the key and lists both letters.

`targets/lanssac` is a letter of Lanssac from the same volume in another cipher.

## The letters

BnF, Français 4735 ([Gallica btv1b9060724s](https://gallica.bnf.fr/ark:/12148/btv1b9060724s)), two letters of one dispatch. Jean de Monluc, bishop of Valence, was in Poland to win the crown for Henri, duke of Anjou, the brother of Charles IX.

| Letter | Leaves | Cipher |
|---|---|---|
| A, to Charles IX | 84r-86r (views 169-173) | f. 85r-v, 557 signs in 11 passages |
| B, to Brulart, secretary of state | 87r-v (views 175-176) | f. 87r-v, 439 signs in 21 passages |

Both are mostly in clear. The sign counts include 7 and 14 written words used as nulls or jargon.

## The key

S. Tomokiyo, [Cryptiana, henryiii.htm](https://cryptiana.web.fc2.com/code/henryiii.htm), "Monluc's Cipher 1": signs for letters with several signs for most of them, nulls that look like words, and jargon.

Two files, `key_A.tsv` and `key_B.tsv`, because the contributor named the shapes anew in each letter: *r* is e in both, but *g* is n in A and a in B. It is one key.

Additions by Alex4DB: *mares* = nous, *Juillet* = tous, *Sep.bre* = jours, *Quintus* = aux estatz de Pologne, *Tertius* = diette, *Cur* = l'Empereur. Nulls: *sit*, *totum*, *donec*, *perfectum*, *subsistet*.
*Mares*, *Juillet*, *Sep.bre*, *Quintus* and *Tertius* stand once each. They rest on the decipherment of the time and on the sense.
Tomokiyo already had *Juno* = vous. He gives "mais" = nous and "Tertieur" = ladite, mostly from f. 132, and marks them as uncertain. The contributor takes them for the same two words, *mares* and *Tertius*.

## Count

Words of the cipher passages, split at spaces and apostrophes. A word with any part in [ ] is a hole. `python replay.py` prints the numbers; `counts.tsv`.

| Letter | Cipher words | Holes | Read |
|---|---|---|---|
| A | 140 | 10 | 130 (92.9%) |
| B | 106 | 4 | 102 (96.2%) |
| Both | 246 | 14 | 232 (94.3%) |

Holes in A: *gentilh[o]mme*, *Sendom[i]re*, *q[u]'ung*, *se[i]gneur*, *tesmo[i]gnage* (a letter is missing in the cipher), and two line ends lost in the binding, *empesch[er qu'il]* and *negocie[r rien]*.
Holes in B: *te[smoign]er* (temo, a blot, oignner), *[l]e Roy* (cipher: ne), *religi[o]n* (religiun), *[B]alany* (dalany).
The review had 131 of 140 for A; the lost line end *[er qu'il]* is three words, not two.

`python docs/_replay.py monluc1573 --check` reproduces: 210 words exact, 9 marked, none unmarked.

## What the letters say

- **A.** Great Poland was all for the Emperor when Monluc came; now only the captain general is not won. Lithuania is for Anjou. The coming of La Noue would be worth a million in gold: he could testify that Anjou went to La Rochelle only to prevent cruelty. He should have no other charge.
- **B.** If La Noue can come, he is to say that Anjou wanted to reconcile people with the King and saved his life, and to put the blame for the massacre on the house of Guise. Then "nous emportons les deux partz". (The sign `t=` is z, not y as in S. Tomokiyo's table: corrected by Alex4DB on 2 January 2027 from the letter of 26 April 1573, f. 132, which we have not seen.)

**What came of it** (from the contributor, not checked here): E. de Noailles, *Henri de Valois et la Pologne en 1572*, III (1867), pp. 224-226, prints two letters of Brulart to Anjou. On 13 March 1573 he says that a dispatch of Monluc of 5 February had been held back because it spoke of sending La Noue. On 16 March he says that Their Majesties did not find the journey to the purpose. Tamizey de Larroque identified the man as François de La Noue.

## Earlier prints

The contributor did not find these letters in Noailles, vol. III (it prints those of 20 and 22 January 1573), nor in Tamizey de Larroque, *Notes et documents inédits* (1868). Other editions were not searched.

## Transcription doubts

- o~ (f. 87r.4, before the blot) - read: o; checked: decode; *temo* before the blot and *oignner* after it give one o too many
- D w mu t n9 t- (f. 87r.32) - read: dalany; checked: decode; the name is *Balagny*, written *alany* after a b at 87r.18; D = d in its two other uses
- Totum / totum - read: one null word; checked: decode; the capital is the contributor's

## Remaining gaps

- two line ends of f. 85v lost in the binding - blocker: needs-physical-access
- five jargon words with one use each - blocker: no-key-material; the other letters in this key (ff. 132, 136, 138, listed by Tomokiyo) may confirm them

## Escalation

- [x] siblings: ff. 132, 136 and 138 have the same cipher (Tomokiyo); their signs are not in the issue
- [x] clear-pages: the marginal decipherment of the time, used by the contributor
- [x] known-keys: Monluc's Cipher 1
- [x] print: Noailles III and Tamizey de Larroque, by the contributor
- [x] key-rebuild: six jargon words and five nulls added
- [x] retry: both key tables applied to every sign by the review

## Not checked

The scan, the marginal decipherment, Noailles III and Tamizey de Larroque. No person has checked the signs or the reading. No image is in the folder.

## Files

`key_A.tsv`, `key_B.tsv`, `transcription.txt`, `decryption.txt`, `reading.txt`, `translation.txt`, `counts.tsv`, `replay.py`, `replay.tsv`, `replay.json`.

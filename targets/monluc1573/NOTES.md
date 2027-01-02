# Jean de Monluc, four letters from Poland, February and April 1573 (BnF fr. 4735, ff. 84-87, 132, 135, 138)

Status: read (2 Jan 2027). 1,866 of 2,203 cipher words (84.7%) in four letters, each over 75%. Key state: S. Tomokiyo's "Monluc's Cipher 1" with added jargon words.

Contributed by Alex4DB, issues [#6130](https://github.com/dbourdeau/cyphersolver/issues/6130) (letters A and B) and [#6138](https://github.com/dbourdeau/cyphersolver/issues/6138) (C and D). The contributor's line on tools: Claude Opus 5.6, Python scripts.

**Not a first solution.** The letters were deciphered when they arrived: the decipherment of A and B stands between the lines and in the margins, and part of it is lost in the binding; that of C is on ff. 133r-134r, that of D on f. 140r-v. S. Tomokiyo published the key and lists the letters.

`targets/lanssac` is a letter of Lanssac from the same volume in another cipher. `targets/monluc1573b` is Monluc's letter of July 1573 (f. 209), in another key.

## The letters

BnF, Français 4735 ([Gallica btv1b9060724s](https://gallica.bnf.fr/ark:/12148/btv1b9060724s)), four letters: A and B are one dispatch, C and D were written on the eve of the election. Jean de Monluc, bishop of Valence, was in Poland to win the crown for Henri, duke of Anjou, the brother of Charles IX.

| Letter | Leaves | Cipher |
|---|---|---|
| A, to Charles IX | 84r-86r (views 169-173) | f. 85r-v, 557 signs in 11 passages |
| B, to Brulart, secretary of state | 87r-v (views 175-176) | f. 87r-v, 439 signs in 21 passages |
| C, to Charles IX, 26 April (date from the endorsement) | 132r-v, 135r-v (views 257-258, 263-264) | 4,996 signs; the end is missing |
| D, to Catherine de' Medici, Warsaw, 28 April | 138r-139v (views 268-271) | f. 138r-v, 1,999 signs |

A, B and D are mostly in clear. The sign counts include the written words used as nulls or jargon: 7, 14, and 93 in C and D together.

The two leaves of C are one letter, now separated by its decipherment. A postscript on ff. 140v-141r is known only from the decipherment of the time; its cipher was not found. It is in `postscript_old_decipherment.txt` and is not counted.

## The key

S. Tomokiyo, [Cryptiana, henryiii.htm](https://cryptiana.web.fc2.com/code/henryiii.htm), "Monluc's Cipher 1": signs for letters with several signs for most of them, nulls that look like words, and jargon.

Three files, `key_A.tsv`, `key_B.tsv` and `key_C.tsv` (for C and D), because the contributor named the shapes anew: *r* is e in A and B, but *g* is n in A and a in B. It is one key.

Additions by Alex4DB: *mares* = nous, *Juillet* = tous, *Sep.bre* = jours, *Quintus* = aux estatz de Pologne, *Tertius* = diette, *Cur* = l'Empereur. Nulls: *sit*, *totum*, *donec*, *perfectum*, *subsistet*.
In A and B *mares*, *Juillet*, *Sep.bre*, *Quintus* and *Tertius* stand once each and rest on the decipherment of the time and on the sense. C and D confirm *Mares* (24 uses), *Juillet* (6) and *Sep.bre* (8). *Tertius* has one more use there, *Quintus* none.
Added in C and D: *Apuril* = nostre (4 uses), *may* = vostre (2), *No.bre* = quant (4), *Aost* = estre (1), *adhuc* = le Moscovite (2), *venim* = le Roy de Suede (2), *plus* = le Turc (1), *Et* = le Palatin Lasqui (2). *Juing* = mais (13) is Tomokiyo's; *Juno* = vous has 9 uses, *Cur* = l'Empereur 5. Nulls: *Nihil*, *melius*, *Donec*, *perfectum*. Doubtful, one use each, in brackets in the reading: *Satius* (le sieur?), *Jan..* (Ma[jesté]?).
Tomokiyo already had *Juno* = vous. He gives "mais" = nous and "Tertieur" = ladite, mostly from f. 132, and marks them as uncertain. The contributor takes them for the same two words, *mares* and *Tertius*.

## Count

Words of the cipher passages, split at spaces and apostrophes. A word with any part in [ ] is a hole. `python replay.py` prints the numbers; `counts.tsv`.

| Letter | Cipher words | Holes | Read |
|---|---|---|---|
| A | 140 | 10 | 130 (92.9%) |
| B | 106 | 4 | 102 (96.2%) |
| C | 1,406 | 246 | 1,160 (82.5%) |
| D | 551 | 77 | 474 (86.0%) |
| All | 2,203 | 337 | 1,866 (84.7%) |

Holes in A: *gentilh[o]mme*, *Sendom[i]re*, *q[u]'ung*, *se[i]gneur*, *tesmo[i]gnage* (a letter is missing in the cipher), and two line ends lost in the binding, *empesch[er qu'il]* and *negocie[r rien]*.
Holes in B: *te[smoign]er* (temo, a blot, oignner), *[l]e Roy* (cipher: ne), *religi[o]n* (religiun), *[B]alany* (dalany).
Holes in C and D: mostly line ends lost in the binding, and letters that the key gives wrong or not at all. The review put brackets round 129 single letters that the thread had corrected without a mark. With the author's own marks only, the shares would be 86.6% and 90.7%.
The review had 131 of 140 for A; the lost line end *[er qu'il]* is three words, not two.

`python docs/_replay.py monluc1573 --check` reproduces: no unmarked difference.

## What the letters say

- **A.** Great Poland was all for the Emperor when Monluc came; now only the captain general is not won. Lithuania is for Anjou. The coming of La Noue would be worth a million in gold: he could testify that Anjou went to La Rochelle only to prevent cruelty. He should have no other charge.
- **B.** If La Noue can come, he is to say that Anjou wanted to reconcile people with the King and saved his life, and to put the blame for the massacre on the house of Guise. Then "nous emportons les deux partz". (The sign `t=` is z, not y as in S. Tomokiyo's table: corrected by Alex4DB from the letter of 26 April 1573. In C and D the sign, called `zw` there, has 36 uses, and only z fits: *telz*, *folz*, *filz*.)
- **C.** Laski and the Lithuanian lords are won again, by night visits of Lanssac and 22,000 florins. Monluc had his first speech printed in secret and gave away 900 copies in five days. Of three parts of the country two are for Anjou; the third is divided between the Emperor, the Muscovite, the King of Sweden and those who want a Pole. He fears a Polish king of the Protestants, and a civil war. He puts his hope in an election by acclamation and in the many poor nobles of Mazovia.
- **D.** The Emperor's servants attack the King's honour. If Anjou wins, he must be at Danzig within thirty days and bring ready money. Monluc is "beaten down by fear and consoled by hope".

**Where the old decipherment of C differs** (from the contributor): it leaves out the end of f. 132v and the top of f. 135r, and after the middle of f. 135v it is a short version in other words. It says that Monluc gave "neuf cens escuz", 900 crowns, to draw people away from a party. The cipher has "en cinq jours j'en donnis neuf cens": 900 copies of the speech.

**What came of it** (from the contributor, not checked here): E. de Noailles, *Henri de Valois et la Pologne en 1572*, III (1867), pp. 224-226, prints two letters of Brulart to Anjou. On 13 March 1573 he says that a dispatch of Monluc of 5 February had been held back because it spoke of sending La Noue. On 16 March he says that Their Majesties did not find the journey to the purpose. Tamizey de Larroque identified the man as François de La Noue.

## Earlier prints

The contributor did not find these letters in Noailles, vol. III (it prints those of 20 and 22 January 1573), nor in Tamizey de Larroque, *Notes et documents inédits* (1868). Other editions were not searched.

## Transcription doubts

- o~ (f. 87r.4, before the blot) - read: o; checked: decode; *temo* before the blot and *oignner* after it give one o too many
- D w mu t n9 t- (f. 87r.32) - read: dalany; checked: decode; the name is *Balagny*, written *alany* after a b at 87r.18; D = d in its two other uses
- Totum / totum - read: one null word; checked: decode; the capital is the contributor's

- q (d) against n9 (n), in *jeune* (f. 132r), *tenu* and *ne* (f. 135v) - read: n; checked: decode; the contributor says that the two shapes are alike; the key gives d, so these letters stand in brackets
- et en [..] couchent (f. 135v) - read: open; checked: decode; the line end is lost and the sense is not clear
- zw (36 places in C and D) - read: z; checked: image, decode; compared with the t= of f. 87r.10 by the contributor

No sign of C and D was compared with the image by us.

## Remaining gaps

- two line ends of f. 85v lost in the binding - blocker: needs-physical-access
- many line ends of ff. 132v, 135v and 138v lost in the binding - blocker: needs-physical-access
- *Quintus*, *Tertius*, *Satius*, *Jan..*, with one or two uses each - blocker: no-key-material
- the end of letter C, after f. 135v - blocker: needs-physical-access; the next leaf was not found

## Escalation

- [x] siblings: ff. 132 and 138 (Tomokiyo's list) are letters C and D. He also lists f. 136; nobody has transcribed it here and we do not know whether it has cipher
- [x] clear-pages: the decipherments of the time, used by the contributor
- [x] known-keys: Monluc's Cipher 1
- [x] print: Noailles III and Tamizey de Larroque, by the contributor
- [x] key-rebuild: fourteen jargon words and seven nulls added or corrected
- [x] retry: the key tables applied to every sign by the review

## Not checked

The scan, the decipherments of the time, Noailles III and Tamizey de Larroque. No person has checked the signs or the reading. No image is in the folder.

## Files

`key_A.tsv`, `key_B.tsv`, `transcription.txt`, `decryption.txt`, `reading.txt`, `translation.txt` (A and B); `key_C.tsv`, `transcription_`, `decryption_`, `reading_`, `translation_C.txt` and `_D.txt`; `postscript_old_decipherment.txt`; `counts.tsv`, `replay.py`, `replay.tsv`, `replay.json`.

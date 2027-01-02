# Marshal de Villars to Louis XIV, camp of Gundelfingen, 21 June 1703 (Esnault, *Michel Chamillart*, I, no. LXVII)

Status: read in part (2 Jan 2027). 140 of 196 cipher words (71.4%), strict count; 39 more words are doubtful and 17 are holes. 362 numbers, 197 different. Key state: partial, recovered from two sister letters. The text of this letter was already in print (1784).

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5919](https://github.com/dbourdeau/cyphersolver/issues/5919). Not a catalogue entry.

## The letter

G. Esnault (ed.), *Michel Chamillart, contrôleur général des finances et secrétaire d'État de la guerre (1699-1709). Correspondance et papiers inédits*, vol. I (1884), no. LXVII, pp. 267-269 ([archive.org](https://archive.org/details/michelchamillart01cham), pp. 268-269 on leaves n281-n282). The letter is in clear French with eleven passages in numbers. The editor prints the numbers without a decipherment. The manuscript was not seen, and its present shelfmark is not given on these pages.

## Earlier work: the text was in print

The contributor found both prints after the first post and said so in the thread.

- *Vie du maréchal duc de Villars*, vol. I (1784), pp. 206-208 ([archive.org](https://archive.org/details/viedumarchaldu01vill)): the whole letter in modernised spelling, dated 21 June.
- Vogüé (ed.), *Mémoires du maréchal de Villars*, vol. II, appendix no. 47, pp. 303-304 ([archive.org](https://archive.org/details/mmoiresdumarchal02vill/page/n312/mode/1up)): an extract with nine of the eleven passages, "Dépôt de la guerre, vol. 1676, no. 127", dated 22 June.

So this is not a new text. New are the key, the numbers set against the text, and the English. No earlier key was found.

## The key

A code with no visible order: letters, syllables, words and endings; numbers up to about 860. It is not the code of [villars1710](../villars1710/NOTES.md), which has the numbers 1 to 493.

Nos. LXVIII (to the King, 25 June 1703) and LXIX (to Chamillart, 26 June 1703) of the same volume are in the same code. Their clear text is in *Campagne de Monsieur le maréchal de Villars en Allemagne l'an 1703* (Amsterdam, 1762), vol. I, pp. 339-347 ([Google Books](https://books.google.com/books?id=F0ZBAAAAcAAJ)). Alex4DB cut the two letters into 36 cipher/clear pairs (`pairs.tsv`, 1,506 numbers), aligned them by program and corrected the values by hand. Then they used the two prints of no. LXVII for the numbers that were left.

`key.tsv` has the 197 numbers of this letter in three groups:

| Basis | Numbers | Uses | What it rests on |
|---|---|---|---|
| A | 158 | 314 | the letters of 25 and 26 June, so apart from this letter |
| B | 32 | 41 | only this letter and its two prints: doubtful (22 *M.* also stands in the pairs, "S. M.", but stays doubtful) |
| C | 7 | 7 | not settled |

25 of the A values stand only once in the pairs, so they rest on one place: 119 *celle*, 153 *ni*, 180 *par*, 231 *va*, 269 *ve*, 286 *camp*, 290 *he*, 296 *quel*, 384 *difficile*, 388 *asseur*, 405 *sui*, 470 *an*, 474 *b*, 502 *soixante*, 531 *me*, 562 *ega*, 578 *jour*, 606 *per*, 609 *ayant*, 665 *eux*, 695 *et*, 750 *lu*, 779 *combat*, 839 *siege*, 844 *depuis*.

**Changed in the review: 150 and 103.** The post had 150 *pass* and 103 *age*, so that the last passage read "tous les passages du Danube" where both prints have "ponts". In the pairs 150 103 is *po-nt*: "rompre les ponts" (150 103 11), "le pont au pouvoir" (150 103 105); and 103 alone is *nt* in "trouvent" (12 103). So the numbers give *ponts*, and this difference from the prints is gone. The count does not change.

## Count

The words are divided as in `reading.txt`; an elided article counts with its word. The passages are in `counts.tsv`.

- Sure, 140 (71.4%): every number has an A value.
- Doubtful, 39: no letter is changed, but one number or more has a B value.
- Hole, 17: a letter is missing, corrected or contradicted by the key, or the group is not divided.

With the 39 doubtful words the figure is 179 of 196 (91.3%). It does not decide the class.

## Where the numbers and the prints differ

- *Luningen* (750 153 171 79 60, lu-ni-n-g-en): both prints have *Huningue*. 750 is *lu* in "lumieres" (letters of 25 and 26 June).
- After *telle* the prints have *résolution*; the cipher has only 448, a stop elsewhere.
- *ou marche au Necre*: *ou* is in the 1784 print, not in Vogüé.
- *ne rappelle son armée*: both prints add *pas*.
- *M. de Vendosme*: Vogüé has *M. le duc de Vendosme* the first time.
- Passages 1 and 2 (1784 print only): *asseurement*, print *certainement*; and before *Nuremberg* the print has more, "celui d'aller au Comte de Stirum, et de là à Nuremberg, étoit ...".

*Bihel* = Bühl, *Filingen* = Villingen.

## Transcription doubts

- 156 180 (passage 11, "tous ses pays") - read: 156 180; checked: image (print), decode; the key gives qu-par. 256 is *ses*, so 156 is perhaps a misprint. Counted as two holes.
- 40 (passage 11, "prets") - read: 40; checked: image (print), decode; the key gives *puis*; 49 is *t*. Counted as a hole.
- 77 529 (passage 7, "d'une") - read: 77 529; checked: image (print), decode; the key gives do-ne; 7 is *du*. Counted as a hole.
- 670 12 (passage 6, "trouve") - read: 670 12; checked: image (print), decode; 670 is *estre* in every other place. Counted as a hole.

"Image (print)" is the page image of the 1884 print, pp. 268-269, compared in the review of 1 January 2027: no wrong number. P. 267 was not compared. Whether a slip is the writer's or the printer's cannot be told without the manuscript.

## Verification

- `python docs/_replay.py villars1703 --check` reproduces: every place where the reading is not the output of the key is marked. `decryption.txt` was made again from `key.tsv` and `transcription.txt`: the same.
- The review aligned the 36 pairs again: 909 of 989 uses of the A values fit the clear text exactly.
- `docs/_validate.py` gives "underdetermined": 188 numbers in 353 places are too many for a test on letter frequencies, so it neither confirms nor refutes the key. The evidence is the sister letters and the two prints.
- Not checked by us: the *Campagne* of 1762, the two prints of this letter, the manuscript. No person has checked the reading.

Images opened in the review: archive.org michelchamillart01cham, pp. 268-269. No image is in the folder.

## Remaining gaps

- the 39 doubtful words (32 values of basis B) - blocker: no-key-material; only three letters in this code are known to us
- 10 733, 323 269, 380, 483, 101, 827 - blocker: no-key-material; the prints give the sense of the first four, 101 (*homme* in the sister letters) does not fit, 827 is perhaps a stop
- trouve, à, pays, ses, prets, Huningue and the other words where the key and the prints disagree - blocker: needs-physical-access; the manuscript (Dépôt de la guerre, vol. 1676, no. 127, by Vogüé) was not seen

## Escalation

- [x] siblings: nos. LXVIII and LXIX of the same volume gave the key
- [x] print: the 1762 Campagne for the sister letters; the 1784 Vie and Vogüé for this one (contributor)
- [x] key-rebuild: 158 values from the sister letters, 32 from this letter and its prints
- [x] retry: the key was applied again after the prints were found; seven numbers stay open
- [n/a] known-keys: no published key for this code was found; villars1710 is another code
- [n/a] clear-pages: the edition gives no decipherment

# Jean de Monluc to Charles IX, Leipzig, July 1573 (BnF fr. 4735, ff. 209-210)

Status: read (2 Jan 2027). 197 of 199 cipher words (99.0%). Key state: S. Tomokiyo's "Monluc's Cipher 2", the alphabet written backwards.

Contributed by Alex4DB, [issue #6139](https://github.com/dbourdeau/cyphersolver/issues/6139). The contributor's line on tools: Claude Opus 5.6, Python scripts. The page is that of `targets/monluc1573`, [monluc1573](https://cyphersolver.com/monluc1573.html).

**Not a first solution.** The letter was deciphered when it arrived, by another hand: in the margin of f. 209v and below the cipher on f. 210r. S. Tomokiyo published the key and lists the letter.

## The letter

BnF, Français 4735, ff. 209r-210r ([Gallica btv1b9060724s](https://gallica.bnf.fr/ark:/12148/btv1b9060724s), views 388-390). Four short cipher passages on f. 209v and fourteen lines on f. 210r, 784 signs, plain letters. The day of the month looks like xiij and is not certain.

It is a separate folder because the key is not that of Monluc's letters of February and April 1573 (`targets/monluc1573`).

## The key

S. Tomokiyo, [Cryptiana, henryiii.htm](https://cryptiana.web.fc2.com/code/henryiii.htm), "Monluc's Cipher 2". Alex4DB saw the rule: the alphabet of 23 letters, without j, v and w, is written backwards, and it works both ways.

```
a b c d e f g h i k l m n o p q r s t u x y z
z y x u t s r q p o n m l k i h g f e d c b a
```

Tomokiyo has *g* and *x* in brackets, as uncertain. The rule settles them: *g* is written r (4 uses: *d'argent*, *aygres*, *passage*, *guerre*), *x* is written c (2 uses: *principaux*, *peux*).

## Count

199 cipher words, split at spaces and apostrophes; 2 holes; 197 sure (99.0%). Holes: *de[s]* (the cipher has *de charitez*) and *[P]olonye* (cipher *lolonye*, a slip of the writer). The name *Gorka* on f. 209v is from the old decipherment and is not counted.

`python docs/_replay.py monluc1573b --check` reproduces.

## What the letter says

Monluc is at Leipzig, on his way home. In clear he reports on the help for Lithuania against the Muscovite. In cipher he names houses of Great Poland that are "fort suspectes", first that of the counts of Górka, and says that he has the marshal Opaliński watch them. Then he says why he left: people believed that the King had sent him 100,000 crowns for them, and nothing drove him out of Poland so much as their demands for money.

Names and the sense of "charitez" (ironic) are the contributor's identifications. Alex4DB did not find the letter in Noailles, *Henri de Valois et la Pologne en 1572*, III (1867), as far as a search of the OCR can show.

## Transcription doubts

- none: the contributor names no doubtful sign in the cipher, and all 784 signs follow the rule of the key. No sign was compared with the image by us. The word division in the transcription is the contributor's.

## Remaining gaps

- none in the cipher. The day of the month and the word before "majestez" on f. 209v, both in clear, are not certain - blocker: illegible

## Escalation

- [x] siblings: no other letter in this key is known; Tomokiyo lists f. 209 only
- [x] clear-pages: the decipherment of the time, used by the contributor
- [x] known-keys: Monluc's Cipher 2
- [x] print: Noailles III, by the contributor
- [x] key-rebuild: the rule gives every letter
- [x] retry: the rule applied to every sign by the review

## Not checked

The scan, the decipherment of the time and Noailles III. No person has checked the signs or the reading.

## Files

`key.tsv`, `transcription.txt`, `decryption.txt`, `reading.txt`, `translation.txt`, `counts.tsv`, `replay.py`, `replay.tsv`, `replay.json`.

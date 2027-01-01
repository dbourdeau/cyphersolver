# The Bishop of Béziers to Colbert, Madrid, 13 August 1670: a French landing in Honduras (BnF Mélanges de Colbert 155, ff. 132-133)

Status: read (1 Jan 2027). 81 of 89 cipher words (91.0%), 8 holes, strict count; 244 cipher groups. Key state: recovered (S. Tomokiyo's table with 12 added values).

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5968](https://github.com/dbourdeau/cyphersolver/issues/5968). S. Tomokiyo found the letter and made the key.

## The letter

BnF, Mélanges de Colbert 155, ff. 132r-133v ([Gallica](https://gallica.bnf.fr/ark:/12148/btv1b100340323), pages 207-210 of the PDF). Tomokiyo calls the writer "Mr l'Evesque de Beziers"; the contributor names him as Pierre de Bonsy, French ambassador in Madrid. The letter is mostly in clear. The cipher fills the last 7 lines of f. 133r and the first 11 lines of f. 133v. There is no decipherment on the letter.

In the clear text, as the contributor sums it up, a courier from Havana has brought news to Madrid: French warships off Panama and Portobelo, and 6,000 French soldiers with many families landed on the coast of Honduras. The bishop does not know if it is true. The cipher is what he adds for Colbert.

## Earlier work

S. Tomokiyo ([Cryptiana, louisxiv0.htm](https://cryptiana.web.fc2.com/code/louisxiv0.htm), "Colbert-Croissy Cipher (1668-1674)"): "An undeciphered letter of Mr l'Evesque de Beziers, dated Madrid, 13 August 1670, in Melanges de Colbert 155 (Gallica) can be read with this key ("afin que silent reprise ...")." So the letter, the key and the first words are his. The full reading and the added values are Alex4DB's. Method: read with known key, because Tomokiyo had tied the key to this letter in print.

The contributor searched the OCR text of Clément (*Lettres de Colbert*, II.2, III.1, III.2), Depping (*Correspondance administrative*, II-IV) and Mignet (*Négociations*, III) and did not find the letter. The review did not repeat this.

## The key

`key.tsv`: the letters and syllables of Tomokiyo's table, his *faire* (217), and the added values, each with its source and the number of times it stands here. Left out are his other numbers for words and names, his signs x (a) and theta (e), 50, and 52 (li) and 53 (vi) with a line; for 23 his chart gives x or s, and the file has x. Syllables and most letters are the same as in the letters of Colbert de Croissy (his chart has 38 for m, here it is 37); most numbers for words are not. His chart has 211 comme, 214 est, 216 estre, 233 nostre and 238 pour, and it marks these numbers with a circumflex, where the contributor writes a grave accent. It is a sister key, not the same one (`croissy1660`, `croissy1661` and `croissy1666` are other keys).

| Group | Value | Times | Support |
|---|---|---|---|
| 28 | et | 5 | several places |
| 215' | est | 3 | several places |
| 214', 209', 234' | estre, comme, pour | 2 each | several places |
| 37, 42 | m, s | 2 each | several places |
| 233', 64', 70 | ordre, flotte, fu | 1 each | the sense; 233' also stands just before 234' *pour*, which fits the order of the alphabet (a weak support: 214' *estre* stands before 215' *est*) |
| 27, 41 | c, r | 1 each | the sense; with 26 b, 30 d, 37 m, 42 s they make a second alphabet in order |

These 12 values stand in 23 of the 244 groups (the issue says 24).

## Count

`words.tsv` lists each cipher word with its groups. A word is a hole when it hangs on a value found in one place only, or when a group is corrected.

- One place only: *ordre*, *fut*, *flottes*, *icy*.
- Corrected: *royaume* (23 for 23-), *discourir* (22 for 22-; its 41 also stands once), *l'imagination* (97- ne, where 91- le or 92- li is needed), *à* (an 8 struck through).

*Ordre* carries the sense of the first sentence: was the landing done by order? There is no second example of 233'.

Two words are spelt as the cipher has them: *doner*, *immagination*.

## Transcription doubts

- 23 (f. 133v line 3, royaume) - read: 23 without its line; checked: image (contributor only), decode; the key gives x, the word needs 23- (ro). Counted as a hole.
- 22 (f. 133v line 9, discourir) - read: 22 without its line; checked: image (contributor only), decode; the key gives y, the word needs 22- (ri). Counted as a hole.
- 97- (f. 133v line 7, l'imagination) - read: 97-; checked: image (contributor only), decode; the key gives ne, the word needs 91- (le) or 92- (li). Counted as a hole.
- 8/ (f. 133v line 10) - read: an 8 struck through; checked: image (contributor only), decode; the key gives e, the sense needs "à". Counted as a hole.

## Verification

- The review compared the letters and syllables of Tomokiyo's chart with `key.tsv` value by value, and applied the key to the 244 groups: the contributor's decryption in every line, except the struck 8.
- `python docs/_replay.py bonsy1670 --check` reproduces: 85 of 89 words are the exact output of the key, 4 differ and are marked.
- Not checked: the scan (the BnF asked for no more page requests), the printed editions, the ambassador's letters to the King in the Foreign Ministry archives. No person has checked the signs or the reading.
- No image is in the folder.

## Remaining gaps

- ordre (233'), flotte (64'), fu (70), c (27), r (41) - blocker: too-short; each stands in one place only, and no other letter in this key is known
- royaume, discourir, l'imagination and the struck 8 - blocker: illegible; slips of the writer or of the copy; the contributor was asked to look at the image again

## Escalation

- [x] known-keys: Tomokiyo's Colbert-Croissy cipher 1668-1674 fits
- [x] print: Clément, Depping and Mignet searched by the contributor, nothing found
- [x] key-rebuild: 12 values added from the sense and the order of the alphabet
- [n/a] siblings: no other letter of the bishop in this key is known; the volume was not searched by the review
- [n/a] clear-pages: the contributor found no decipherment on the letter
- [n/a] retry: no open group is left

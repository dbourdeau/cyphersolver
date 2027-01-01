# Charles IX to Gaspard de Schomberg, Fontainebleau, 17 March 1573: ten cipher lines on the Polish election (BnF Cinq cents de Colbert 400, f. 110v)

Status: read (1 Jan 2027). 100 of 116 cipher words (86.2%), 16 holes, strict count; 552 signs. Key state: recovered (43 signs).

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5972](https://github.com/dbourdeau/cyphersolver/issues/5972).

## The letter

BnF, Cinq cents de Colbert 400, ff. 110-111 ([Gallica](https://gallica.bnf.fr/ark:/12148/btv1b10035607q)), original, signed "Charles" (contributor). The King writes to his envoy to the German princes. He wants the Count Palatine, Duke Casimir and the Landgrave of Hesse to write to the Polish Protestants in favour of his brother Anjou. The letter is in clear, except for ten lines of cipher on f. 110v. There is no decipherment on it, and the contributor saw no other cipher passage in the volume. Between the cipher and "Si vous pouvez obtenir" stand a few small letters in clear at the edge of the page, which the contributor could not read.

## Earlier work

- The marquis de Noailles, *Henri de Valois et la Pologne en 1572*, III, pp. 313-315, prints the letter and writes at the cipher "(Suivent dix lignes en chiffres.)". The review found these words at that place in the [archive.org copy](https://archive.org/details/henridevaloisetl03noaiuoft); the cipher text is not there.
- Groen van Prinsterer, *Archives de la maison d'Orange-Nassau*, 1st series, IV, appendix, prints other letters from the same volume ("MS. P. C. 400"), among them Charles IX to Schomberg of 22 March 1573. Its contents list (dbnl.org) shows no letter to Schomberg of 17 March. The appendix itself was not read.
- No earlier reading is known.

## The key

`key.tsv`: 43 signs, one letter each, with single signs for *cc*, *mm*, *nn*, *ss* and *que*. The names of the signs are only labels for the drawn shapes.

**One row is changed.** The posted table gives the sign "long f" the value f. In the line-by-line text the sign named f stands 8 times and is always **o** (*maison*, *fort*, *parvenoit*, *couronnes*, *occasion*, *mon*, *tousjours*, *tomberoit*), and the letter f is always the two strokes `//`. So the row reads f = o here. The contributor was asked if the table is wrong or if two shapes share one name.

**How it was found.** The contributor states that there was no key and no crib: a hill-climbing program with French four-letter statistics found most of it, and the rest was corrected on the image. The program is not published. The method "key recovered from ciphertext only" rests on that statement.

**Other keys.** The review compared the key by eye with S. Tomokiyo's charts for Lanssac, Monluc (two), Ferrals, Faye and Acqs, and with George Lasry's key for Charles IX to Vulcob, 7 March 1573 (`vulcob1573`, BnF fr. 3318): all different. The Vulcob letter is ten days older and on the same election.

## Count

`words.tsv` lists each cipher word with its signs.

- 6 words have a missing or wrong letter in the cipher: *arciduc*, *celnes*, *auiendr*, *iamas*, *mason*, *ausriche*.
- 10 words hang on a sign that stands in one place only: *leur*, *suspect*, *de*, *grandeur*, *qui* (twice), *occasion*, *s'il*, *moien*, *ceux*.

Together 16 holes: 100 of 116. Without the second group it is 110 of 116 (94.8%).

## Transcription doubts

- f (8 places) - read: o; checked: image (contributor only), decode; the posted table says f, the posted text says o. The review did not see the image.
- n in celnes (line 8) - read: n; checked: image (contributor only), decode; the word needs l, and the two signs differ only by a loop (contributor's table). Counted as a hole.
- end of line 9, aviendra - read: no sign after r; checked: image (contributor only), decode; the contributor says that the last a is missing near the fold. Counted as a hole.

## Verification

- The review applied the key to the 552 signs: the contributor's decryption in all ten lines, once f is o.
- `python docs/_replay.py schomberg1573 --check` reproduces: 110 of 116 words are the exact output of the key, 6 differ and are marked.
- `python docs/_validate.py schomberg1573`: pass (the reading -1.873 per letter; random keys -5.150; keys fitted to shuffled text -2.816).
- Schomberg's answer, printed by Noailles (III, pp. 315-317), names the letter "du 17" and calls the Archduke Ernest "rival de Monseigneur vostre frère", as the contributor quotes it. The review did not check the quotation.
- Not checked: the scan (the BnF asked for no more page requests), the program. No person has checked the signs or the reading. No image is in the folder.
- No held-out test was made: the ten lines are the only text in this key.

## Side find: a small cipher key on f. 262

The contributor reports a slip in the same volume headed "Chiffre p... ma femme" (probably "for my wife"), among Schomberg's papers: a 3, b 6, c 9, d 12, e 15, f 18, g 21, h 24, i 27, l 30, m 33, n 36, o 39, p 42, q 45, r 48, s 51, t 54, v 57, x 60, y 63, z 66. Each letter is three times its rank. A test below it, "2.33.58.39.64.36", has *m o n* under it, so numbers that are not multiples of 3 seem to be nulls. No letter in this cipher is known. Not checked by the review; not a target.

## Remaining gaps

- ten signs that stand in one place only - blocker: too-short; another letter in this cipher could settle them
- six words with a missing or wrong letter - blocker: illegible; slips of the writer or of the copy, and the fold at the end of line 9

## Escalation

- [x] siblings: no other cipher passage in the volume (contributor)
- [x] known-keys: seven charts compared, all different
- [x] print: Noailles prints the clear text only; Groen's contents list does not show the letter
- [x] key-rebuild: the key was recovered from the cipher
- [n/a] clear-pages: the contributor saw no decipherment on the letter
- [n/a] retry: no open sign is left

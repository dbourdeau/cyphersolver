# Jean de Montereul to Cardinal Mazarin, Newcastle, 11 June 1646 (catalogue 13078)

Status: read in part, open avenues. 125 of 146 cipher words (85.6%) rest only on sure values. The rest use a value seen once or a corrected sign; one sign is unread.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document

BnF, Français 15994, ff. 72r-73r. [Scan](https://gallica.bnf.fr/ark:/12148/btv1b9007464s/f76.item). 308 cipher signs between clear French. The review compared the three pages with the scan at reduced size: the numbers agree; not every mark above a number was clear enough to check.

## Key

Numbers for letters, syllables and words (`key.tsv`, 100 signs):

- plain 0 to 22: letters; plain 24 to 94: words, in alphabetical order from *avant* to *France*, with the royal persons at 24 to 32
- with a bar above: words from *icy* to *Vostre*, and *be*, *bo*
- with two dots: syllables in fives (17¨ *de*, 18¨ *di*, 19¨ *do*, 20¨ *du*)

This project recovered most of the key on 22 December 2026 from the letter itself and drafted 270 of 308 groups (`research/hunt_2026-12-22/paging_early/readings`). Vincent Johansson copied the letter again and added the missing values (issue #4768).

## Reading

303 of 308 signs have a value as they are written. The others lack their mark or carry a wrong one; the reading puts the changed letters in [ ].

- *Lodian* is the Earl of Lothian. *Hudson* is Michael Hudson, who went with the King from Oxford in 1646 (contributor).
- 72 is *Chevalier* by its place in the word list; *Colonel* would also fit (contributor).
- The letters on f. 71r and f. 74r, from Montereul to Bellièvre, use another cipher (contributor).

**Print.** *The Diplomatic Correspondence of Jean de Montereul*, ed. Fotheringham, vol. I (1898), pp. 203-206, has a letter to Mazarin from Newcastle of June 1646 on the same matters (Moray, Angus, the men of Montrose, the Prince of Wales). It is another letter with other words.

`python decode.py` writes `decryption.txt` and counts the words. A sign in braces has no value in the key.

## Remaining gaps

- words that rest on a probable value (à, avant, icy, Vostre, Eminence, la Reyne, le Prince, en, Chevalier, deputez, the doubling d) - blocker: workable; most of these signs occur once; another letter in this cipher would settle them
- the crossed zero of f. 72r line 7 - blocker: open-codes; one sign, seen once
- signs without their mark, or with a wrong mark: 73, 18, 13¨, 57¨, 9, 20, 68 - blocker: open-codes; slips of the clerk on the only copy; the words are not in doubt

## Open avenues

- Other letters from Montereul to Mazarin of 1646 in this cipher, in Français 15994 or in the Foreign Ministry archive, to test the values seen once.

## Escalation

- [x] siblings - the letters before and after it in the volume use another key (contributor)
- [x] clear-pages - no decipherment on the leaves
- [x] known-keys - none known for Montereul and Mazarin
- [x] print - the 1898 edition checked by its list of letters and at no. XLII
- [x] key-rebuild - the order of the table fixes most values
- [x] retry - the contributor looked again at the seven odd signs at full size

## Credit

Vincent Johansson, with Google Gemini (issue #4768, MIT licence): transcription, the rest of the key, text and translation. This project: find, most of the key, draft. No person has checked the reading. The scan is not licensed with this folder.

## Transcription doubts

- `0/` (f. 72r line 7) - read: a crossed zero, no value; checked: image, decode; one sign, seen once.
- `73`, `18`, `13¨`, `57¨`, `9`, `20`, `68` - read: as written, each without its mark or with a wrong one; checked: image, decode; the contributor looked at the seven at full size, and the reading marks the changed letters.

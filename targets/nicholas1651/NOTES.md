# Sir Edward Nicholas to the Marquess of Ormond, Antwerp, 22 September 1651

Status: in progress. Read in part: 13 of 31 cipher words are sure (41.9%), 15 are chosen by sense and by alphabetical place, 3 are open.
Key state: partial. The key of a letter of 1649 fits; its word list is mostly lost to us.

Catalogue 12208. Key matched and passage read by Tarruck Wheeler with Claude Opus 5.6 (issue #3569, 24 Dec 2026, 16:34 UTC).

Printed in Historical Manuscripts Commission, Ormonde, New Series I (1902), pp. 208-209; the cipher is on [p. 209](https://archive.org/details/calmarqormonde01greauoft/page/n224/mode/1up). 65 numbers, 45 different. The manuscript was not seen.

## What it says

The exiled secretary of state passes on a rumour from the Hague of a plan to bring men from Normandy to England, crossed by a meeting of the King's party. *Hollis* is spelled out; the contributor takes him to be Denzil Holles. The other man, code 277, is *Lord Jermyn* only by conjecture.

## The key

On 20 June 1649 the Marchioness of Ormonde wrote to Nicholas partly in cipher, with the meaning between the lines (British Library, Egerton MS 2533, f. 496). S. Tomokiyo [rebuilt the key](https://cryptiana.blogspot.com/2023/09/a-cipher-used-between-marchioness-of.html) in 2023. 28 of the 65 numbers here have a value there, and they give *of*, *the*, *to*, *with* and most letters of *Hollis*, *ought*, *Boulloyne* and *privacy*. We checked the 19 values against Tomokiyo's article. The contributor moves one line of his table by one place, so that 27 is b and not j; *obictions* there and *Boulloyne* here bear it out.

The words of that key stand roughly in the order of the alphabet. The new words were chosen by sense and with that order in view, so the order supports them but does not prove any one of them.

## Count

`python decode.py --check` reproduces `decryption.txt`. A word counts as read when it rests on the key of 1649 or on values that come back in this letter: *they*, *of*, *design*, *and*, *Hollis*, *of*, *the*, *and*, *designs*, *they*, *ought*, *to*, *with*. The title of the issue gives 28 of 31, which includes the 15 words chosen by sense.

## Transcription doubts

- None on the printed page. Errors of the print against the manuscript cannot be seen.

## Who read it before

No reading found: the calendar prints the numbers bare, and the contributor did not find the letter in Carte (1739) or the Nicholas Papers I.

**Correction by the contributor (issue #3569, 24 Dec 2026, 21:09 UTC).** The key of 1649 groups its words by first letter, but inside a letter they are often out of order (95 *before* after 90 *but*; 476 *thei* before 477 *that*). So the list supports the first letter of a new word and no more; which word it is rests on the sense or on the letters next to it. *Men* rests on the sense alone. The count does not change.

## Remaining gaps

- 15 words chosen by sense, and 480, 489, 522 (blocker: workable). British Library, Egerton MS 2550, f. 31 (DECODE R3071) is a key of the King and Nicholas with Ormonde. Nobody has compared it with this letter. It may be the same key and would then settle all of them.

## Escalation

- [ ] known-keys: DECODE R3071 not opened.
- [ ] siblings: other letters of Nicholas to Ormond in the Carte papers with a decipherment not searched.
- [x] print: Carte 1739 and Nicholas Papers I (contributor's report).
- [x] key-rebuild: done as far as this letter allows.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3569. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

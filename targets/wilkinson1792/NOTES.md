# Wilkinson letters: 19 May 1792, LoC p. 1598, in Entick's dictionary of 1784

Status: read (84 of 109 code words, 77.1%, strict count). Read from an existing decipherment: Adrian Rollett, with Claude, 2 December 2026.

[Transcription](transcription.txt) · [key output](decryption.txt) · [reading](reading.md) · [words](words.tsv) · [key values used](key.tsv) · [replay](replay.py) · [write-up](../../docs/wilkinson1792.html)

The letter is in the Library of Congress reproductions of AGI Papeles de Cuba, legajo 2374, p. 1598. Chu, Valenti and Knight (2020) list it among
the letters without a decipherment. Neither the scan nor the original is online, and nobody who worked on the reading has seen one.

## Key

- `page.[n]-` or `page.[n]=`: n-th **headword** of column 1 or 2 of John Entick, *The New Spelling Dictionary*, rev. W. Crakelt, London 1784
  (Google Books 1V1iAAAAcAAJ). Pages 275-276 are missing in that scan. Rollett's OCR key: `data/entick1784_key.tsv` in his repository.
- `[n]`: a numbered table of common words, shared with other letters of the group (`data/table1096.tsv`).

## Source of the token list

`transcription.txt`, `words.tsv` and `key.tsv` are made from `data/loc1598_tokens.tsv` in Adrian Rollett's repository
https://github.com/acrollet/wilkinson-ciphers (report and data CC BY 4.0). The underlying transcription was made by Christopher Chu, Raphael Valenti
and Kevin Knight (2020; https://github.com/c2huc2hu/wilkinson, `data/unsolved/unsolved.ciphers.1096`). Their repository has no licence file, and
Rollett's README says that the CC BY licence does not cover the twelve lines he quotes from them. The owner of this project decided on 2 January 2027 to quote these twelve lines with credit to Chu, Valenti and Knight. They are **not** released under
this project's licence (nor under Rollett's); nothing else of Chu, Valenti and Knight is copied.

## Evidence

- Rollett: 70 of 80 known codes of LoC 2880-2882 agree in page, column and entry.
- Here: his key agrees with 56 of 230 known pairs of `targets/wilkinson1789` (fuzzy match on raw OCR; those pairs come from two books); random entry
  numbers give 18 on average and 24 at most in 100 runs.
- Not checked here: the pages of the dictionary. His OCR key is one entry off at 188.[11]= *important* (he counted that column on the page image)
  and at 23.[36]- *assure* (his token list says only that both OCR models agree; line 36 of the key is a run-on line of *assurance*). Without both, 82 of 109.

## Transcription doubts

No image has been compared: none is online, and no second transcription is known. The text is taken as Chu, Valenti and Knight copied it, except for 14
numbers that Rollett changed or completed by the sense. All 14 count as holes; each stays open until someone sees the page.

- 20.[29]= (line 1) - read: 20.[27]= army; checked: decode (the number as copied gives no word that fits), no image to compare; change: 9 to 7. Open.
- [74?] (line 1) - read: [749] may; checked: decode (the number as copied gives no word that fits), no image to compare; change: illegible figure. Open.
- 432.[5]- (line 1) - read: 432.[8]- yesterday; checked: decode (the number as copied gives no word that fits), no image to compare; change: 5 to 8. Open.
- [1065] (lines 2, 2 and 10: three places) - read: [1068] the; checked: decode (the number as copied gives no word that fits), no image to compare; change: 5 to 8. Open.
- [1205] (line 2) - read: [1208] your; checked: decode (the number as copied gives no word that fits), no image to compare; change: 5 to 8. Open.
- 79.[23]= (line 4) - read: 97.[23]= delicacy; checked: decode (the number as copied gives no word that fits), no image to compare; change: figures exchanged; as copied it gives *conventual*. Open.
- 155.[25]= (line 5) - read: 188.[28]= impossible; checked: decode (the number as copied gives no word that fits), no image to compare; change: 5 to 8, three times. Open.
- 50.[5]- (line 6) - read: 80.[8]- conveyance; checked: decode (the number as copied gives no word that fits), no image to compare; change: 5 to 8, twice. Open.
- 16.[9]= (line 6) - read: 16.[7]= answer; checked: decode (the number as copied gives no word that fits), no image to compare; change: 9 to 7; as copied it gives *answerably*. Open.
- 178.[36]= (line 7) - read: 178.[38]= honor; checked: decode (the number as copied gives no word that fits), no image to compare; change: 6 to 8; as copied it gives *honeymoon*. Open.
- [757] (line 8) - read: [751] mean; checked: decode (the number as copied gives no word that fits), no image to compare; change: 7 to 1. Open.
- 3?9.[35]- (line 8) - read: 379.[35]- time; checked: decode (the number as copied gives no word that fits), no image to compare; change: illegible figure. Open.
- 139.[28] (line 12) - read: faithful, column 1; checked: decode (column 2 gives *fameless*), no image to compare; the column mark is missing. Open, a hole.
- [1225] and a clear 4 (line 8) - read: my; checked: decode (the table gives *me*, but elsewhere *me* with a clear *y* stands for *my*), no image to compare. Open, a hole.
- clear *skale* (line 6) - read: shall; checked: decode (not a code group), no image to compare; clear *m* (lines 8, 9, 10) is taken as *in* in the same way. Not counted.

## Remaining gaps

- 14 changed numbers, *of* for [797], *my* for [1225] in line 8, and the column of 139.[28]: `blocker: needs-physical-access` (no image online).
- [88], [53] and one unread table number; *head*, *sir*, *one*, *school*, *name* guessed: `blocker: no-key-material`.

## Escalation

- siblings: LoC 2880-2882 (same book, contemporary decipherment). LoC 1614-1618 do not read with it. The other letters: `targets/wilkinson1789`.
- retry: none of the gaps can be closed without the scan.

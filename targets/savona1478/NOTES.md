# Letter and postscript from Savona and a slip under R5547, September-October 1478 (ASMi cart. 1598; DECODE R5549, R5544, R5547 slip)

Status: read in part, open avenues (401 of 442 cipher words, 90.7 %)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Three cipher texts in one key, split from catalogue 2645. The main leaf of R5547, on which the slip is pasted, is in another cipher: `targets/fregoso1478`.

## Documents

| Text | Shelfmark | Date | Signs | Cipher words | Holes | Share | State |
|---|---|---|---:|---:|---:|---:|---|
| R5549 | cart. 1598 no. 75 | Savona, 1 September 1478 | 1,439 | 329 | 33 | 90.0 % | read in part |
| R5544 | cart. 1598 no. 70 | undated postscript signed Ambrosius | 253 | 70 | 3 | 95.7 % | read |
| slip | cart. 1598 no. 73, pasted under R5547 | undated | 198 | 43 | 5 | 88.4 % | read in part |

R5549 is from Ambrosius Mirabalia, castellan, and the other officials of Savona. R5544 has the same signature and the same hand of cipher. The slip is from another writer, Andreas; the last word of the signature is not certain (*pisis*?).

## Cipher

One sign for most letters, two for six of them (*a, e, i, o, t, u*), signs for *et* and *per*, and six signs for names and titles: *m* with a small mark above. `key.tsv` has the values. The name signs have no value there. *Vostre Excellentie*, *fanti* and *dinari* are read from the sentence, stand in braces and count as holes. The contributor's own count leaves these signs out and gives 294 of 309 words (95 %) for R5549.

The key was found in R5549 alone. Without change it reads R5544 (contributor: -581, best of 20,000 shuffled keys -912) and the slip (-426 against -718).

## Test

`python docs/_validate.py savona1478` (1,863 read signs, 28 types, it-cinquecento: key -2.211 a letter, random keys -4.615, z 6.5; key fitted to shuffled text -3.149 at best): **pass**. `python targets/savona1478/decode.py --check` reproduces the decryptions, checks that every departure of the reading from the key is marked, and prints the counts.

## Transcription doubts

- `prende[r]e esso` (R5549 row 33) - read: after *prender* two signs are struck, then e and the clear word *esso*; checked: image, decode; the contributor had *el dicto*
- `c` (R5549 row 36, before the name sign) - read: struck or written over, no value; checked: image, decode
- `hu..ti` (R5549 row 14) - read: last letters t, i, the t with a raised o; checked: image, decode; the word is not read
- `colp[i<a]` (R5549 row 16) - read: a bar over the o seems to be there, which gives *colpi*; checked: image, decode; kept as a hole
- `d` (R5549 row 24, before *signore*) - read: probably a false start; checked: image, decode

## Remaining gaps

- Six name signs, 18 places - blocker: workable; no key sheet with these signs has been found.
- Supplied and corrected letters and signs not read, marked one by one in `reading.md` - blocker: illegible; clerk's slips and struck signs.
- One AI-assisted reader - blocker: workable; a blind second transcription of a sample.

## Open avenues

- Compare the alphabet and the name signs with Albertoni 97 (DECODE R2853) and the Tranchedino codex (Vienna, Cod. 2398), and look at the sideways key sheets of cart. 1598 at full size.
- A blind second transcription of a sample of the signs.

## Escalation

- [x] siblings: R5549, R5544 and the slip share the key; the main leaf of R5547 does not. The other records of catalogue 2645 were not tried with this key.
- [x] clear-pages: no clear copy on or with the leaves; the clear words between the runs agree with the reading.
- [x] known-keys: the alphabet rows of the key sheets of cart. 1597 (115) and cart. 1598 (93) were looked at on contact sheets on 23 December 2026 and none matches. This was a quick look, not a sign-by-sign comparison, and about a dozen sheets of cart. 1598 lie sideways and are too small to read there; the sheets of cart. 1598 that carry a date or a known name are of the 1520s or later. Albertoni 97 and the Tranchedino codex have not been compared.
- [x] print: no edition of the text found; see Prior art.
- [ ] key-rebuild: the open signs were tried from the sentence only.
- [ ] retry: a blind second transcription has not been made.

## Prior art

DECODE has the records without a decipherment (status N/A). No reading was found in this repository, in the AI Decipherment Register (HCPortal, copy of 23 December 2026) or, by the contributor's report, in Tomokiyo's Cryptiana and by phrase searches. Cerioni (1970), who edits Sforza keys, was not seen.

## Provenance and licence

Transcription, key, reading and translation are by Mikael Hammarlind (issues #3370, #3344 and #3408, 23 December 2026), who gives them under CC BY 4.0. R5549 was first solved with Grok and then again with Claude; Claude was used for the other two texts. An AI agent for the maintainers put the text into the files here, marked every place where the reading departs from the key, counted the words and looked at samples on the image. No person is recorded as having compared the signs with the images. The images are DECODE's and none is in this folder.

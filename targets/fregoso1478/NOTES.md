# Letter from Savona on Battista Fregoso and Genoa, 24 October 1478 (ASMi cart. 1598 no. 73, main leaf; DECODE R5547)

Status: read (427 of 443 cipher words, 96.4 %)

Split from catalogue 2645. The slip pasted under this leaf is in another cipher: `targets/savona1478`.

## Document

One leaf, 1,849 signs in 443 cipher words, 16 holes. An unnamed agent at Savona writes to the dukes of Milan (inferred from the address *Ill.mi principes*). The date in the last line is *xxiiij oct* 1478. A stroke crosses the day; the contributor takes it as not struck, and 23 is possible.

The letter names the pact with Battista Fregoso and his entry into Luccoli. The Dizionario Biografico degli Italiani (*Fregoso, Battista*, 1998), as cited by the contributor, has the pacts of Milan on 4 and 12 October 1478 and the move on Luccoli in the night of 22-23 October.

## Cipher

Letter signs with a few homophones, separate signs for doubled letters (*ll, nn, ss, tt, mm, rr*), and signs for *et*, *che* and *re*. `key.tsv` has the values. Four signs are open: R with a raised o (the Pope?), p with a raised o (letters or notes?), I, and a B-like sign with R.

## Test

`python docs/_validate.py fregoso1478` (1,838 read signs, 33 types, it-cinquecento: key -2.192 a letter, random keys -5.054, z 6.3; key fitted to shuffled text -3.284 at best): **pass**. `python targets/fregoso1478/decode.py --check` reproduces the decryptions, checks that every departure of the reading from the key is marked, and prints the counts.

Nithin Nagarajan, with Claude, had the key sought again from `r5547_signs.txt` alone, by hand, without the key or the reading (issue #4491, 27 December 2026). 31 of the 34 values found agree with `key.tsv`, with both signs for *a*, both for *che* and the six doubled letters among them; the other three are code signs (Ru and R° among them), where the reading here fits better. This checks the key and the decryption, not the sign list: the image is not open to that account on DECODE.

## Transcription doubts

- number (row 4, men with Battista) - read: a clear roman number, perhaps *xv* with a bar; checked: image, decode; the cipher words round it (*cum qualque ... persone*) do not give the number; left open
- `xxiiij` (last line) - read: the day, crossed by a stroke; checked: image, decode; the letter is later than the night of 22-23 October, when Battista moved on Luccoli, and both 23 and 24 fit

- `vkz` (line 6) - read: v, so the key gives *nre* where *vre* stands elsewhere; checked: decode; a slip of the writer or of the copy, for the image to settle (issue #4491)

## Remaining gaps

- Four open signs and the opening sign - blocker: open-codes; the sentence does not settle them.
- Eight words with a letter supplied or corrected, marked in `reading.md` - blocker: illegible; clerk's slips.
- One AI-assisted reader - blocker: workable; a blind second transcription of a sample.

## Escalation

- [x] siblings: the slip under the leaf, R5544 and R5549 are in another key. The other records of catalogue 2645 were not tried with this key.
- [x] clear-pages: no clear copy on or with the leaf.
- [x] known-keys: the alphabet rows of the key sheets of cart. 1597 (115) and cart. 1598 (93) were looked at on contact sheets on 23 December 2026 and none matches. This was a quick look, not a sign-by-sign comparison, and about a dozen sheets of cart. 1598 lie sideways and are too small to read there; the sheets of cart. 1598 that carry a date or a known name are of the 1520s or later. Albertoni 97 and the Tranchedino codex have not been compared.
- [x] print: no edition of the text found; see Prior art.
- [ ] key-rebuild: the open signs were tried from the sentence only.
- [ ] retry: a blind second transcription has not been made.

## Prior art

DECODE has the record without a decipherment (status N/A). No reading was found in this repository, in the AI Decipherment Register (HCPortal, copy of 23 December 2026) or, by the contributor's report, in Tomokiyo's Cryptiana and by phrase searches. Cerioni (1970), who edits Sforza keys, was not seen.

## Provenance and licence

Transcription, key, reading and translation are by Mikael Hammarlind (issue #3344, 23 December 2026), who gives them under CC BY 4.0. Claude was used for the work. An AI agent for the maintainers put the text into the files here, marked every place where the reading departs from the key, counted the words and looked at samples on the image. No person is recorded as having compared the signs with the images. The images are DECODE's and none is in this folder.

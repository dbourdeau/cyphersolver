# Bushire to Bahrain, telegram no. 1421, 18 October 1918

Status: read

British Library, India Office Records, IOR/R/15/2/955 ("206 Cypher Codes. Correspondence re."), f. 3r, on the
[Qatar Digital Library](https://www.qdl.qa/archive/81055/vdc_100025611506.0x000006), image 5 of 40. Part of catalogue 1535.

> Your one ziro four one. Telegram number four three three T from Restis, Poona, begins: Steps have been taken to get
> hold of Howson's ciphers. Ends. Sent you by mistake.

**It was deciphered in Bahrain the day it arrived.** The office's own decipherment is on the next leaf, f. 4r (image 7), dated
19 October 1918. We found that leaf only after our own decipherment was finished. It confirms the text; we are not the first to read it.

| count | words of 30 | share |
|---|---|---|
| complete from the image of f. 3r alone | 27 | 90.0% |
| complete with f. 4r beside it | 30 | 100% |

The three words are "telegram", "taken" and "mistake": one letter in each is doubtful in shape (see "Transcription doubts").
The repository's rule counts a word as read when the plain text beside it gives it, so the telegram counts as read.
Without f. 4r it would not: three holes are one more than a text this short may have. `decode.py` makes both counts.

## How the cipher works

The English text is written backwards, last letter first, and cut into groups of ten. The last group has eleven letters.
No letter is changed. The groups look like the made-up words of a code book, and the catalogue took them for that.

| | |
|---|---|
| group 6 on the form | Neebevahsp |
| the same backwards | psHAVEBEEN |
| in the sentence | (ste)ps have been |

Because the whole text runs backwards, the message begins in the last group: `orizenoruoy` is "your one ziro".

The form counts "18/17" words. The address, "1421", the thirteen groups and the signature make 17. The eighteenth is
probably the extra charge for the group of eleven letters; that is our inference.

## What was happening

- **Howson** is probably W. R. Howson, O.B.E., who had charge of the British vice-consulate at Bandar Abbas. He died of influenza in
  Bombay on 10 October 1918, eight days before this telegram [1]. No sheet we saw names him in full, so the identification is
  inferred from the place, the date and the subject. His cipher books would have had to be recovered.
- **Bushire** was the seat of the Political Resident in the Persian Gulf. Sir Percy Cox held the post but was away all year. J. H. Bill,
  the Deputy Political Resident, was in charge [2].
- **Bahrain.** G. A. Mungavin had charge of the Political Agency from 1 March to 1 December 1918 [3]. On 6 December he took over
  Howson's post at Bandar Abbas [1].
- **Restis** looks like a telegraphic address. In March 1918 the Bahrain agency wired "Philby, care Restis, Bombay" [4]. The
  same name at Bombay in March and at Poona in October would suit an office that moved between the two. Whose address
  it was: not found.
- **"Sent you by mistake"** seems to mean that Poona's telegram 433-T had gone to Bahrain in error and that Bahrain had
  asked about it in its own no. 1041. Neither telegram is in this file. This is our reading of the sentence.
- **Why the text was only reversed:** not found. No sheet of the file explains the method.

[1] Administration Report of the Persian Gulf Political Residency for 1918, IOR/R/15/1/712, f. 125r, <https://www.qdl.qa/en/archive/81055/vdc_100023191504.0x000039>.
[2] The same, f. 118r, <https://www.qdl.qa/en/archive/81055/vdc_100023191504.0x00002b>.
[3] The same, f. 144v, <https://www.qdl.qa/en/archive/81055/vdc_100023191504.0x000060>.
[4] IOR/R/15/2/38, f. 74r, telegram no. 59-C of 19 March 1918, <https://www.qdl.qa/en/archive/81055/vdc_100023548191.0x000094>.
We used the library's machine transcription for [1] to [4], not the page images.

## Who read it before

- **The Bahrain office**, 19 October 1918: f. 4r, transcribed in `transcription/f4r_decipherment.txt`. It writes "Cyphers" where the
  form has "ciphers", and figures where the form spells out numbers. Every other word agrees.
- **The repository's Qatar Digital Library sweep** of 29 October 2026 (`research/qdl/`) found the telegram, quoted its first two groups and
  recorded it as ten-letter code words with no gloss. It opened images 5 and 21; f. 4r is image 7.
- In print: none found. One web search on 21 December 2026, which does not prove there is none.

## How the text was obtained

| when | what |
|---|---|
| 12 Dec 2026 | From the two groups quoted by the sweep, which are the end of the text, the rule was fixed: join the groups and reverse (`rule/`). The other eleven had not been seen. The sweep had "Oytnessone" for `Oytnessdne`, which gave ENOS SENT YOU BY MISTAKE |
| 21 Dec 2026, 22:11-22:12 | Two AI readers copied the page separately from an image of 879 x 1200 pixels (`transcription/reader_a.txt`, `reader_b.txt`, hashes in `SHA256SUMS`). The unchanged rule then gave the whole sentence |
| 21 Dec 2026, 22:20 | f. 4r opened for the first time |

Times are local (New York). The rule was hashed on our own machine and not published or time-stamped, so the order rests on our record.

**Neither reader was fully blind.** Both were asked only to copy, and both wrote that several groups looked like English
backwards. Reader B added that this may have coloured the first choices in groups 1, 3, 5 and 8. The two agree on 130 of 131
letters in their first choices. The exception is the first letter of group 12: Z for A, no preference for B.

The letter shapes were then compared by a third agent, who already knew the decoded text. No person has checked the transcription.

## Transcription doubts

Compared on enlargements of the same page. The site's zoom viewers did not load, so no larger image than the readers' was seen.
The other forms in the file are in other hands, so they cannot help.

- k (group 1, letter 2) - read: k; checked: image, decode, transcription; two upright strokes, the second going below the line into a loop. It is none of the six h's on the page, whose first stroke is tall and looped, nor an n or an r. No certain k to compare: the shape allows k and does not prove it. f. 4r has "mistake"
- k (group 5, letter 8) - read: k; checked: image, decode, transcription; the same letter as in group 1, its tail an open hook. f. 4r has "taken"
- L (group 12, letter 1) - read: L; checked: image, decode, transcription; a capital L or Z by shape. The small z of group 13 is made differently, and the page has no other capital of either. f. 4r has "Telegram"
- h (group 3, letter 4) - read: h; checked: image, decode; tall looped stroke and low arch on the line, as in the other five h's. Settled by shape
- n (group 5, letter 6) - read: n; checked: image, decode; the pen was lifted between the two strokes, as it nearly was in group 12. This hand's r has a pointed top, and there is no dot for an i. Settled by shape
- s (group 8, letter 5) - read: s; checked: image, decode; lies flat, but ends in the heavy blob at the lower left that the other s's have and no r has. Settled by shape
- E (groups 7 and 10, letter 1) - read: E; checked: image, decode; both written over something that can no longer be seen; the final letter is E
- i (group 13, letter 3) - read: i; checked: image, decode; dotted, the dot far to the right. The form has "ziro"

## The rest of the file, and catalogue 1535

All 40 images were looked at on 21 December 2026: ff. 3r, 4r, 9r, 11r and 14r at full page size, the others only in small
views (about 500 pixels), enough to see what kind of sheet each is. The file has four cipher or code telegrams. The office deciphered all four.

| leaf | telegram | system | deciphered at the time |
|---|---|---|---|
| f. 3r | Bushire, 18 Oct 1918 | reversed English | f. 4r |
| f. 9r | Baghdad, 29 Apr 1919, no. 4901 | seven groups of five figures | in pencil between the lines, corrected in red |
| f. 11r | Muscat, 11 Mar 1920 | two code words, `lasagnotto` and `jacramine` | "your memorandum", "9th March", written above |
| f. 14r | Bushire, 13 Nov 1925, no. 710 | five ten-letter code words | in pencil above: "Are you in possession of new Indian Word Code Sixth Edition. Resident 710". The reply, "No", is written out in clear, with a code word pencilled beside it |

The reversal fits only f. 3r. The other sheets are letters, notes and receipts about code books, 1919-1926. Bahrain's telegram 1041
and Poona's 433-T are not among them.

**Proposed correction to catalogue 1535**, for the maintainers: f. 3r is neither Government Telegraph Code nor Indian Word Code, and its
decipherment is on f. 4r. No telegram in the file lacks a decipherment of its time.

## Remaining gaps

- none: every word of f. 3r is read, three of the 30 with the help of f. 4r. The other telegrams of catalogue 1535 were deciphered at the time and are listed above, not transcribed here

## Escalation

- [x] siblings: all 40 images of the file viewed; no other reversed telegram
- [x] clear-pages: f. 4r is the office's decipherment
- [n/a] known-keys: the text is reversed English and needs no key table
- [x] print: one web search, nothing found
- [n/a] key-rebuild: the rule is complete
- [n/a] retry: no word is left open

## Images

The library's page gives the usage terms as Open Government Licence. The images are linked and not included. Credit: British
Library, India Office Records and Private Papers, IOR/R/15/2/955, in Qatar Digital Library.

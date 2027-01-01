# William of Orange to August of Saxony, Brussels, 16 September 1564: the Queen of Spain's illness (Dresden, Loc. 8510/5, f. 139)

Status: read in part. 47 of the 50 cipher words come from the key (94.0%). The three others are slips of the writer; the sense is complete.
Key state: known from sibling letters. WVO 98 (1563), 124 (1564) and 153 (1566) are in the same key and have decipherments of the time.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11565. Solved by OrjanLax345 (issue #3181).

## The passage

> Nor can we withhold from Your Grace, in friendly confidence, that we have since received other news from Spain, which reports that the Queen fell so violently ill that [her] [veins] had to be opened [two] times, and that she also had to be purged two times, so that she lost her child.

German in `reading.md`, English in `translation.md`. The Queen is Elisabeth of Valois, wife of Philip II (OrjanLax345's identification; the text gives only the title).

## How the cipher works
A simple substitution of German letters by figures and signs (27 signs in 240 places in the copy here; 28 when *sch* is counted apart, see Transcription doubts), with word signs for *wir*, *E.L.* (Euer Liebden), *das*, *die* and *und*. One letter, k, has a second form. `key.tsv` lists every sign.

## How it was read
- OrjanLax345 copied the postscript from the WVO scan and matched it with the key of the sibling letters WVO 98 and 153. WVO 74 (1562) is in a different key.
- gustavfagerlind-bump had read the scan separately before seeing the issue and got the same text. Three corrections followed, which OrjanLax345 accepted: l and m are two signs, s and b are two signs, and line 8 has g (*erlediget*).
- ajbeling also read it separately, with the same sense, and named WVO 124 as a third witness of the key.
- The review by the maintainers' AI agent applied the key to the copy with its own script and got the same text and the count below. It could not open the scan, because the Huygens server did not answer.
- Later on 22 December 2026 the server answered. An AI agent for the maintainers, not a person, compared all eight lines of the copy with the scan and found one difference, the *sch* sign below. It knew the text. The sibling letters were not opened.

## Count
`count_words.py`, output in `COUNTS.json`; word by word in `alignment.tsv`: 47 of 50 words (94.0%). Holes: *[i]hr* (written hr), *ade[r]n* (written adesn), *zwe[i]* (written zweh).

## Transcription doubts
- 6 (line 6, sign 15, the first of "slagen") - read: sch; checked: image, decode, transcription; on the scan it has a long rising stroke that ends in a loop, unlike the other s signs. ajbeling reads it as the sign for *sch* of WVO 124 and 153, so *schlagen*. OrjanLax345 agreed on 22 December 2026 and split the sign in the copy of commit ceac6e45 (28 signs, *sch* once). `transcription.txt` and `key.tsv` keep the earlier copy, with 6 = s; the word counts as read either way.

## Who read it before
WVO notes no decipherment. A later pencil hand on the letter guessed five letters, wrongly (OrjanLax345). The minute in The Hague (A 11/XIV I/4 no. 26) was not seen and may hold the clear text.

## Remaining gaps
- *[i]hr*, *ade[r]n*, *zwe[i]* (lines 5-6): the signs as written do not give these words - blocker: needs-physical-access; the minute in The Hague could show the intended words.

## Escalation
- [x] siblings: WVO 98, 124 and 153 are in this key; WVO 53, 57, 58 and 74 are in others.
- [x] clear-pages: the rest of the letter is in clear and has no decipherment (OrjanLax345).
- [x] known-keys: the key of the sibling letters is the one used.
- [x] print: WVO names no edition.
- [x] key-rebuild: not needed.
- [x] retry: the doubtful signs were looked at again by OrjanLax345 after the review by gustavfagerlind-bump.

## Sources
- Briefwisseling van Willem van Oranje (WVO), Huygens Instituut, letter 126: https://resources.huygens.knaw.nl/wvo/app/brief?nr=126
- OrjanLax345, computational-philology-cryptanalysis, commit 0996f321356aee1b1fbd8667a96f979a51bb7c09, folder `cat11565`.

## Provenance and licence
Transcription, key and reading: OrjanLax345, MIT License (`LICENSE`; issue #3181, which also allows use in DECODE). No image is included.

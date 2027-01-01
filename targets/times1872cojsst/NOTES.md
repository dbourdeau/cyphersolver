# The Times, personal notice C.O.J.S.S.T., 22 June 1872 (catalogue 10610, contributed)

Status: **read in part**, 21 of 26 words (80.8%)
Key state: recovered

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Key recovered from ciphertext-only. Page: docs/times1872cojsst.html.

## The notice

The Times (London), Saturday 22 June 1872, p. 1, col. 2, second notice, headed by initials: C.O.J.S.S.T. in our catalogue. The contributor sees a large V with a stop before them, and a second initial more like Q than O. The writer thanks a loved one for "both" and asks for a quick answer: may the writer come up on the twenty-fourth, "when Oxford plays Cambridge"?

The Oxford and Cambridge cricket match of 1872 was played at Lord's on 24 and 25 June, two days after the notice.

## The key

Simple substitution. The alphabet is cut into three runs, a-i, j-r and s-z, turned by 5, 5 and 2 places. Where the result is a vowel, a digit is printed: a 3, e 4, i 6, o 5, u 2. `key.tsv` has all 26 values; j, q and z do not occur, and v occurs once, where the print shows another letter, so these four rest on the rule.

## How it was found

By Andrew Sabo with Claude: a substitution solver that allows for misread letters gave the sentence and 22 values from the page reading; all 22 fit the rule.

## How much is read

`python decode.py --check`: 21 of 26 words. Holes: immediately, coming, Cambridge and ever, where 9 letters of the rule are not what was read on the page, and the last letter, a single D (as printed D, by the key H).

## The machine text of the corpus (compared 30 December 2026)

The Agony Column corpus (Ciphers of The Times, file 0FFO-1872-JUN22-001.txt) has a rough machine transcription of the notice:

    . C.O.J.S.S.T. Rs 63in52v. Kj5 rils vefip2 bkns giyd - Sk yniv? (vra?dfesnt 4bra NRviic wikj vysivs bkwnvd 5k yd3; Kxbkn? lqist Hivgn4?ed?ir in vdijs D.

It is too rough to give the key, but it was made without knowing the solution. It agrees with the contributor's page reading in most letters. "vysivs" has the last s of "twenty", which he read as a. At the four open words it does not help: it too has NRv for "coming", v in "Cambridge" and r in "ever"; in "immediately" only the second r stands there. So these may be faults of the print or slips of the writer, not only of the scan.

## Not checked

No image of the page was seen for this project: the Times Digital Archive needs a library login. No person has compared the letters with the print. Jean Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005), was not seen by anyone here, so no claim to be first is made.

## Transcription doubts

- immediately, Cambridge - read: r for v, s for 4, c for o in `transcription.txt`; checked: image, decode; r and v look alike on the scan
- coming - read: hkr; checked: image, decode; the page looks like NRv, the weakest place
- ever - read: x; checked: image, decode; the page looks like r
- last letter - read: D, as printed; checked: image, decode; one letter cannot show whether it is in cipher

## Remaining gaps

- immediately, coming, Cambridge, ever - blocker: needs-physical-access; the scan has about ten pixels a letter, and the machine text of the corpus does not have the letters either; the original paper would settle them
- the signature, D or H - blocker: too-short; one letter
- Palmer 2005 may hold a reading - blocker: needs-physical-access; printed book, not seen

## Escalation

- [x] siblings - no other notice in this key is known; the initials were searched in the corpus on 30 December 2026, only this day has them
- [x] clear-pages - none belongs to the notice
- [x] known-keys - the other Times notices in this repository have other keys
- [x] print - web searches found nothing; Palmer 2005 not seen
- [x] key-rebuild - the rule gives all 26 values
- [x] retry - the page was read again after solving; the doubtful letters stay as they are

## Credit

Andrew Sabo (Sydney), with Claude (issue #3469, 24 December 2026; text CC BY 4.0, code MIT): reading of the page, key and text. The entry was claimed by Bex until 30 December 2026 (issue #2565). Catalogue entry: the maintainers' sweep of 13 December 2026.

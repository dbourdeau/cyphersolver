# Dutch legation at Munich: Hogendorp No 38 (25 Aug 1808) and Van Bylandt No 5 (15 Oct 1807) (NA 2.01.08 inv. 271; catalogue 12248 and 12247)

Status: decoded, not read (25 Dec 2026). No 38: 463 of 778 words sure (59.5%), 259 probable, 56 open. No 5: 77 of 133 sure (57.8%), 20
probable, 36 open. Together 540 of 911 (59.2%). The repository asks for 80% of sure words overall, and 60% in each letter, before a text with
gaps that can still be worked on is called "read in part"; both letters are under both limits. Most sentences of No 38 make sense only with proposed
values. Percentages are cut, not rounded up.

Team CIARA found both letters and the eight deciphered letters in the same code, and gave the first two values, 59 = *votre* and
59' = *Munich* (issue #3636, PR #3810). The code was rebuilt here with Claude agents run by Brice Dudout from those eight decipherments
of the ministry. No code book has been found, and no person has checked this work.

No 38 summarises a treaty of commerce between the Kingdom of Italy and Bavaria made at Milan on 2 January, just ratified at
Bayonne: transit at half duty, grain, iron, cattle and wood, state monopolies, English goods, roads over Rovereto, secret
articles. No 5 reports a conversation about an exchange, with large gaps.

## What "sure" and "probable" mean here

- **sure**: every number of the word has a value fixed by a decipherment of the time on another letter, and the word fits.
- **probable**: at least one number has a proposed value (grade D: the sense, repeated use, place in the alphabetical blocks).
- **open**: a number without a value, or values that make no sense at that place.

`python decode.py` applies `key.tsv`, writes `decryption.txt` and counts `words_N38.tsv` and `words_N05.tsv`. In all, 136 of 1,622 groups were
set aside as empty (padding or stops). Of these, 86 are numbers that are also empty somewhere in a deciphered sibling; the other 50 are our judgment.

## The code

Numbers 1 to 999 for words, syllables and endings in French, i/j and u/v as one letter. A small stroke over the number makes another
entry (written `'` here): 59 *votre*, 59' *Munich*. The entries stand in short alphabetical blocks, shuffled. Each letter opens and
closes with padding. Two features come from the alignment:

- **580 cancels the group before it** (all nine places in the seven siblings, one in No 38: *Tyrol* 298 580).
- **A long dash after a number is an ending**: -s, -e, -es, -r, sometimes nothing.

| grade in `key.tsv` | meaning |
|---|---|
| A | same value in at least two places of seven siblings; in the measured table |
| B | once, bounds fixed by neighbours; in the measured table |
| N09 | from the held-out letter, after the measurement; not measured |
| S | empty, stop, ending or cancel sign |
| D | proposed, or cut again after the measurement; a few correct an A or B value |

## The siblings (all inv. 271, all in French)

PS07 = Van Bylandt, P.S. of 29 Oct 1807; N09 = No 9, 6 Mar 1808; N64, N67, N70, N71, N73, N75 = the letters of 1809 with those numbers. The decipherments of 1809 are
in French too, only their formulas are Dutch (the issue has them as Dutch). `siblings/` holds groups, clear texts and the alignment.

- Cipher: two blind copies from the 5000-pixel scans. Siblings 1,869 of 1,883 groups alike; targets 1,611 of 1,622. Every difference
  was settled on the image; one group of No 38 stays blotted (23 or 28), one is overwritten (607' or 667').
- Clear texts: two blind copies. They differ only in capitals, accents and punctuation, never in a word.
- No 38 has about 1,421 groups on 97 lines, not 1,850.

## The test

Letter No 9 was kept out of the construction. The protocol, the table (A and B only), the transcription and the script were hashed, and the
manifest was time-stamped by a third party (freetsa.org, RFC 3161, 25 Dec 2026 06:11:42 UTC) before the single run.

| | value |
|---|---|
| groups of No 9 with a value in the table | 162 of 291 |
| letters agreeing with the ministry's text | 464 of 517, 0.898 |
| best of 1,000 shuffled tables | 0.179 |
| best of 1,000 shuffled within equal length | 0.248 |
| criterion set before | at least 0.85, and best control + 0.30, with 40 known groups: met |

This supports grades A and B. It says nothing about grade D. `verification/` holds the files (`MANIFESTE.txt` names them by their working
paths; the contents are the same). The protocol is in French.

## Checked and set aside

- The "Traduction" on scans 216-218 is of No 39, 1 September 1808, not of No 38.
- Rebuilt codes of the same record group (spaen1808, bourdeaux1799, 1806 and 1808, buys1800, dedem1788 and 1799, vanhaeften1798, toulon1803 and
  others) do not fit: 0 or 1 equal value on 15 to 375 shared numbers.
- No printed text of the treaty was found in two web searches. The Bayerisches Hauptstaatsarchiv lists a file on its negotiation (Gesandtschaft Paris 6418).
- Images are not in the repository; they are free on the Nationaal Archief site.

## Remaining gaps

- No 38: 56 open words. The printed treaty, or the Munich or Milan copy, would settle most of them and test the 259 probable ones.
- No 5: 36 open words. A margin note says the Chancery took over the decipherment; it was not looked for.
- Alphabetical order inside the blocks was used only as a guide; a full block table is not done.

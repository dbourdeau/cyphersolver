# Jefferson's Code No. 14: Thomas Sumter Jr., Rio de Janeiro, to Joel R. Poinsett, Buenos Aires, 15 April 1811 (not in the catalogue)

Status: read in part, open avenues. 148 of 164 cipher words whole (90.2%) from words that a clerk of the time wrote over the numbers in other letters, and for 244 and 366 from the two copies of one letter; 146 (89.0%) without these two. The other values come from the sense only.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Found, transcribed and decoded by warrofua with Anthropic Claude (issue #4040; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

NARA RG 59, Despatches from US Ministers to Brazil, M121 roll 2, frames 0203R-0210L (https://catalog.archives.gov/id/188313925). It is the copy that Sumter sent to the Secretary of State with his No. 11 of 24 April 1811. 235 numbers stand among words in clear. No words are written over them.

Sumter, the American minister in Rio, warns Poinsett: win over General Elio, the Spanish viceroy at Montevideo; the certificate given to the ship Tulip may look like meddling with Spanish authority; take care of your person; write in cipher under cover to a merchant.

## The code

About 1,600 words, syllables and marks in mixed order: the = 798, of = 1399, to = 990, in = 1145, and = 1260. The editors of the Papers of Thomas Jefferson call it Code No. 14. Thomas Barclay used it at Cadiz in 1792; that letter is in [jefferson1793/code14](../jefferson1793/code14). David Humphreys used it in 1793-94, Sumter in 1810-13, Poinsett in 1811.

`key.tsv` has 707 numbers with a value from outside this letter, collected by the contributor. Grades: `clerk` (words over the numbers in letters of Sumter 1810-13, Poinsett 1811 and Humphreys 1793-94: M121 rolls 2 and 3, M43 rolls 2 and 3; and Hill 1810, T432 roll 1); `duplicate` (244 and 366, below); `placed` (from the sense of this letter; not counted); `barclay` (only from Barclay's letter); `doubtful`. The values not used in this letter were copied once and only partly checked by the contributor.

### Five values from a letter of Henry Hill (issue #4040, comment of 26 Dec 2026)

Henry Hill, consul, to Robert Smith, Rio de Janeiro, 17 October 1810, NARA T432 roll 1 ([catalogue item 212195668](https://catalog.archives.gov/id/212195668)), frames 0262-0266, has words of the time over the numbers. A duplicate on frames 0284-0287 has no such words, but puts other parts of the letter in code.

- 667 attempt (0265 left, line 1), 736 cause (0266 right, line 3) and 1117 tri (0266 right, line 2, pa-tri-ot-ic, and five more places) stand under written words.
- 244.366: the duplicate has "1024 244-366 148 798 874 1399" (0287) where the other copy has in clear "I suggest therefore the plan of" (0266 left). The cut into sug and gest is inferred.
- Review: the maintainers' AI agent looked at frames 0265, 0266 and 0287 and found all five as described.
- By the contributor, not checked: 180 clerk's values of `key.tsv` agree with Hill's letter. Hill spells *pay* 617-1507, so 1366 stays a guess.
- Seven values differ, most only in the cut or the spelling (contributor's list, second comment of 26 Dec 2026; 56, 427, 1201 as *u*, 1302, 1377 and 1539 seen on frame 0265 in the review; 1201 as *v* and 444 stand on frame 0264, not opened): 56 *United States* (key: U.S.), 427 *lud* in *including* (lude), 1201 *v* or *u* (u), 1302 *va* in *invaders* (ua), 1377 *ive* or *sive* in *passive* (sive), 1539 *ma* in *remain* (mas), 444 *ot* in *Elliot* (parti). The last is probably a slip for 404, which stands for *ot* in *patriots* and *patriotic* on frames 0265 and 0266; so 444 keeps *parti*.
- Hill's letter gives 35 more numbers: `hill1810_values.tsv`. None occurs in Sumter's letter, so the reading and the count do not change. 28 of them were seen on frames 0265 and 0266 in the review; the other seven stand on frame 0264, which was not opened.
- Searched without result for the other numbers (contributor): the known pages with words on M121 rolls 2-3 and M43 rolls 2-3, and the catalogue's machine-read text of about 250 films to 1819. The film of the special agents was not searched.

This folder is the place for further letters in Code No. 14 (one key, one entry).

## The end of Poinsett's note to Sumter, 5 June 1811 (issue #4089)

M121 roll 2, [frame 0219](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M121/M121-02/M121-02-0219.jpg), left page: the copy of Poinsett's letter from Buenos Aires that Sumter sent to Washington. A clerk of the time wrote the words over the numbers as far as "the aid was promised to Elio, but counter-ordered in consequence of the Representations". Eleven numbers follow. A note under the text says "Sumter cannot make out the latter part of the cyphering - perhaps it belongs to another cypher - used by mistake". A second note at the foot of the page, for the sign after "Representations", says "There is some mistake in the remaining figures, as nothing can be made or understood, from the combination which they form" and is signed "D Bt" (both notes looked at on the frame, 26 Dec 2026). warrofua takes the signature for Daniel Brent, a clerk of the State Department from 1801 to 1833; this is an inference from the initials. With the values of `key.tsv` (all of grade clerk):

| 1399 | 1398 | 949 | 856.1298.1383.1540 | 1112 | 12[6]5 | 1236 | 339 |
|---|---|---|---|---|---|---|---|
| of | cu, no sense | agent | sa.ra.te.a | some | ci? | se | promise, no sense |

So the sentence goes on: "of [their] agent Saratea, some [...]". Manuel de Sarratea was the envoy of Buenos Aires in Rio de Janeiro. *Their* is a guess: 1098, one figure away from 1398.

- State: 4 of 8 cipher words whole. This is a fragment of a letter that is otherwise in clear or deciphered at the time, so it is **not counted** in the share above.
- Transcription doubts: 1398, the third figure of 12[6]5 (5 or 0 possible), and the first figure of 339 (9 possible). 856 stands at the page edge. Checked: image (by the maintainers' AI agent, 26 Dec 2026) and decode. A copy by another AI model (Gemini Neon, reported by warrofua) agrees with all the other figures; it reads the last number as 939 and leaves 85[6/0] and 12[5/6]5 open.
- By the issue, not checked in the review: Sumter's No. 15 to Monroe, 26 November 1811 (frames 0224-0225), says in clear that "Saratea" had been in Rio as "an agent from the junta".
- Open: the last three numbers and 1398. Poinsett's own draft, if it is in his papers in Philadelphia, would settle them. G. Gallardo's book on Poinsett (Buenos Aires, 1984) uses this letter by the issue and was not seen.
- Found and read by warrofua with Anthropic Claude (issue #4089, CC BY 4.0 by the same statement). It corrects the author's own remark in issue #4040 that these numbers make no sense. No person has checked it.

## Checks

- `decode.py` applies the values of the grades `clerk` and `duplicate` and prints the count and the holes.
- Frame 0204, both pages, was compared with the numbers in the review: they agree. Frame 0036 of roll 3 was viewed: the clerk's words stand over the numbers (for example 798 the, 1024 I, 209 America, 120 English, 238 letter, 75 minister, 1145 in, 1399 of, 1156 re, 1010 her, 1339 dent, 1201 u). The other frames were not opened.
- Poinsett's answer of 30 May 1811, as quoted by the contributor from frame 0218R, says that this letter "suggest[s] the policy of conciliating Elio", with the clerk's words. Not seen in the review.
- Print: not found by the contributor in Manning 1925, Stille 1888 or the calendar of the Poinsett papers. Rippy 1935, Parton 1934, Whitaker and Putnam 1935 were not opened. A web search in the review found no print.

## Transcription doubts

- 0203R.a 871 and 0204L.21 686 - read: 871, 686; checked: image, decode; one figure is written over in each (enlarged by the maintainers' AI agent, 26 Dec 2026: the last figure of 871 is overwritten and not clear by itself, "hope" fits; 686 stands).
- 0204L.21 1[1..] - read: cut; checked: image, decode; the end of "justify".

## Remaining gaps

- 0203R-0210L `418` (#) - blocker: open-codes: 418 made from the sense only
- 0203R-0210L `818.ed` (#.ed) - blocker: open-codes: 818 express from the sense only
- 0203R-0210L `659.741.452` (dis.#.#) - blocker: open-codes: 741 satis from the sense only, 452 faction from the sense only
- 0203R-0210L `1219` (#) - blocker: open-codes: 1219 proceed from the sense only
- 0203R-0210L `942` (#) - blocker: open-codes: 942 York from the sense only
- 0203R-0210L `423.1024.1415.857` (#.I.ca.ble) - blocker: open-codes: 423 pract from the sense only
- 0203R-0210L `176.197.772` (sup.#.ing) - blocker: open-codes: 197 ply from the sense only
- 0203R-0210L `905.782.1[1..]` (ju.sti.#) - blocker: needs-physical-access: last number cut at the page edge
- 0203R-0210L `1195.1514.1024.586` (#.#.I.ous) - blocker: open-codes: 1195 no value, 1514 no value
- 0203R-0210L `1366.772` (#.ing) - blocker: open-codes: 1366 pay from the sense only
- 0203R-0210L `229.782.342.113` (sub.sti.#.tion) - blocker: open-codes: 342 tu from the sense only
- 0203R-0210L `752.1318.s` (pass.#.s) - blocker: open-codes: 1318 sion from the sense only
- 0203R-0210L `219.776.1318.s` (pre.ten.#.s) - blocker: open-codes: 1318 sion from the sense only
- 0203R-0210L `1491` (#) - blocker: open-codes: 1491 side from the sense only
- 0203R-0210L `755` (#) - blocker: open-codes: 755 under from the sense only
- 0203R-0210L `755` (#) - blocker: open-codes: 755 under from the sense only

## Escalation

- [x] siblings: Sumter's and Poinsett's letters with words over the numbers gave the key.
- [x] clear-pages: the clear parts of the letter and despatch No. 11.
- [x] known-keys: Barclay's Code No. 14 is the same code.
- [x] print: see Checks; four books not opened.
- [x] key-rebuild: 707 values.
- [ ] retry: more letters in this code would give the values that are now from the sense (Poinsett's despatches of 20 March and 11 April 1811 in Philadelphia look like this code; see poinsett1813).
- [ ] physical: the letter as Poinsett received it may be in his papers in Philadelphia.

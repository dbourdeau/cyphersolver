# sztgen1921: Polish General Staff telegrams to the military attachés, "Ref. S", October and November [1921] (catalogue 12238)

Status: in progress. Not read. What is known: each telegram has its own substitution of the figures 1 to 9 over one common code, and three pairs of telegrams (five telegrams) are now tied together (Vincent Johansson with Google Gemini, issue #4182, 26 December 2026). The code book itself is not known.
Method: not solved.

## The documents

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.632, part 3, PDF [pp. 54](https://web.archive.org/web/20200703133342id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_3.pdf#page=54)-72: 18 typed telegrams to Moscow, Bucharest, Tokyo, Belgrade, Paris, Helsinki and Berlin, and one worksheet ([p. 57](https://web.archive.org/web/20200703133342id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_632_3.pdf#page=57)). The year is an inference (catalogue 12238). P. 73 (catalogue 12239) is another system. The scans are linked, not copied.

[Transcription](transcription.txt) · [worksheet](worksheet_p57.txt) · [links](links.tsv) · [check](check_links.py)

## The system

- Every group has five different figures from 1 to 9, no zero: 15,120 groups are possible.
- Before sending, the figures of the code groups were replaced by a fixed substitution, a new one for each telegram. The order of the five figures stays.
- The first group and the last group of a telegram look like indicators: no first group comes back in a text (contributor).

## Evidence

`python check_links.py` prints the first three; `--search` the last (review, 26 December 2026).

1. **P. 56 (Bucharest, 25 October) and p. 71 (Bucharest, 18 October).** The worksheet on p. 57 is headed "16 do 18." ("16 to 18"). Its 45 groups are the 45 groups of p. 56 after the first, with 1 2 4 5 6 9 replaced by 7 9 5 4 3 2 and the other figures left as dots: 45 of 45. So the Polish analyst was turning no. 16 of the packet into the figures of no. 18. Three groups then stand in both.
2. **P. 68 (Paris, 18 October) and p. 71.** Under 286417593 ten groups of p. 68 become groups of p. 71, twice two in a row. So the posts share one code.
3. **P. 59 and p. 60 (both Belgrade).** Under 549172863 six groups in a row (18452 64932 92763 41627 69485 39158) become six groups in a row (56174 21394 34829 15248 23167 93576).
4. **Search over all 153 pairs of telegrams.** The best pair is p. 68 with p. 71, ten groups. Two pairs have six: p. 59 with p. 60 (546 comparisons, and the six stand in a row) and p. 61 with p. 68 (3,696 comparisons, scattered). Five or six scattered groups between long telegrams are chance level.

The first telegram of each link is written with the figures of the second; which figures are those of the code book is not known.

## Remaining gaps

- The code book and the clear text - blocker: no-key-material; no draft or code book is known.
- The substitutions of the other 13 telegrams - blocker: workable; the present overlaps are not above chance. More telegrams of the packet (no. 17 is missing) would help.
- The transcription was made once - blocker: workable; collate it with the scans.

## Escalation

- [ ] siblings - packet no. 17 and the drafts L.376-505/II.S.T.O. not found; the contributor proposes the fonds I.303.4.
- [x] clear-pages - no clear text on the sheets.
- [x] known-keys - Kod St I (targets/kodst1920) does not fit (hunt of 23 December 2026).
- [ ] print - not searched.
- [ ] key-rebuild - pp. 56, 68 and 71 give about 120 different groups in one set of figures.
- [ ] retry - not yet.

## Credit

Vincent Johansson (OrjanLax345), with Google Gemini, issue #4182 (MIT licence): the substitution, the three links, the reading of the worksheet. Transcription: hunt of 23 December 2026 (Claude). Daniel Bourdeau: catalogue entry. No person has checked this, and the review did not compare the figures with the scans.

# karlsruhe399: a 15th-century cipher line in Karlsruhe 399, f. 229r (catalogue 3814)

Status: read. 7 cipher words, 5 read with nothing supplied; 2 with letters supplied where the writer slipped (short-text floor: 2 holes in 7 words).

## What it is

A line added in the fifteenth century on f. 229r of Karlsruhe, Badische Landesbibliothek, Karlsruhe 399. Bernhard Bischoff printed it in his survey of medieval non-diplomatic ciphers (MIÖG 62, 1954, p. 6, §16c), "so nach der Hs. berichtigt" (corrected from the manuscript), under §16, "Vertauschung der Buchstaben nach anderen Schlüsseln" (exchange of letters by other keys), as a system like those of 16a and 16b ("Ein solches System scheint ... vorzuliegen"), and left it "ungelesen". No image of the leaf is online; this reading starts from Bischoff's print.

It reads as the opening of Psalm 50 (51), the Miserere: "Miserere mei, Deus, secundum magnam misericordiam tuam" — "Have mercy on me, O God, according to thy great mercy". It is the most often recited of the penitential psalms. A reader who copied it into a book in cipher was most likely practising the system on words he knew by heart.

## The system and the key

A reciprocal letter swap: eight pairs of letters exchange places (a/h, c/q, d/t, e/i, f/s, g/r, m/n, o/u), so one table both writes and reads the cipher; the other letters stay as they are. It is the kind Bischoff lists as "reziproke Vertauschung" (§12), although he placed this line under §16. Five pairs are seen both ways in the line (d/t, e/i, g/r, m/n, o/u); a/h, c/q and f/s are seen one way and assumed reciprocal like the rest.

The key was found from the line itself: "nie" and "tiof" read as "mei" and "deus" under swaps that the other words then confirm (Nefigigi = miserere with the same e/i, f/s, g/r). The Gemini agent found it; Claude rechecked every letter against Bischoff's print.

control.py: with the key, 25 of 46 letters fall in Latin words of the repository lexicon (miserere, mei, deus, magnam, tuam); 5000 random reciprocal keys of 8 pairs: mean 0.47, maximum 11, none as high.

## Reading and count

reading.md gives the line as read; letters in [ ] are not what the key gives (the writer's slips, below). 7 cipher words; 5 read with nothing supplied (miserere, mei, deus, magnam, tuam); 2 with letters supplied (secundum, misericordiam). Read under the short-text floor (README Conventions, 19 Nov 2026): 2 holes in a text of 7 words.

## Transcription doubts

- none: the line is Bischoff's print, corrected by him from the manuscript, and every letter is legible there. Bischoff marks the 2nd letter of the first word "e(?)"; the swap gives i for it and "miserere" needs i, so his reading is confirmed. The writer's own slips are in the next section.

## The writer's slips

- Final m of secundum and misericordiam - read: m; the writer wrote m (unswapped), where the swap needs n; in "magnam" and "tuam" he wrote n correctly.
- 2nd and 6th letters of misericordiam - read: i; the writer wrote i (unswapped), which the swap reads as e; the third i (-di-) is swapped correctly to e.
- 7th letter of secundum - read: u; the writer wrote h, which the swap reads as a ("secundam"), perhaps attracted by the -am endings that follow.

## Remaining gaps

- The leaf itself, f. 229r - blocker: needs-physical-access; no public scan; whether the slips are the writer's or Bischoff's cannot be checked without an image.

## Escalation

- [x] siblings: no other cipher entry of Karlsruhe 399 is listed by Bischoff.
- [x] clear-pages: the plaintext is a known text (Psalm 50:3 Vulgate), a parallel clear text for every letter.
- [x] known-keys: Bischoff's §12 reciprocal exchanges compared; this pairing is not one he prints.
- [x] print: Bischoff 1954 and a web search: no reading (PRIOR_ART.md).
- [x] key-rebuild: not needed; every letter has a value.
- [x] retry: the slips (five letters, three kinds) are listed above and supplied in the reading, not changed in the transcription.

## Checks

- `python3 targets/karlsruhe399/replay.py` (writes decryption.txt); `python3 docs/_replay.py karlsruhe399 --check`
- `python3 targets/karlsruhe399/control.py`

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key and the reading. Anthropic Claude Opus 5.5 checked the line against Bischoff's print, ran the control and wrote this folder.

two-cool (issue #3254, 22 December 2026, with Claude) transcribed the line again from Bischoff's print, searched for the key without `key.tsv` and got the same text. In that search the best key puts 25 of 46 letters into Latin words; 1,000 shuffles of the line, each with its own best key, reach at most 19. two-cool had seen this reading before.

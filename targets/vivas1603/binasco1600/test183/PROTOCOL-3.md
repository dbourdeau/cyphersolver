# Protocol 3: second test of the 93 proposed values, on AGS EST,LEG,1430,183 and 1430,193 (Binasco to Philip III, 21 June and 24 July 1600)

Written 23 December 2026, after the first test (no. 174, six codes testable, not conclusive) and before any group or any word of nos. 183 and 193 was read. Seen before: the PARES result lists; browser screenshots of first pages at 0.4 scale, too small to read, to see which pieces are in cipher.

Choice. Of the 14 Binasco pieces of legajo 1430 marked "Descifrada", those opened (171, 172, 175) are clear copies without cipher. The cipher originals were looked for among the unmarked pieces of the same dates: no. 183 (21 June 1600; marked copies of that date: 181, 182) and no. 193 (24 July 1600; marked copy: 192) are in cipher with a decipherment in the margin. Nos. 38, 177 and 205, same dates as 39, 186 and 206, show no cipher on page 1. So 183 and 193, both, whatever they give; no other letter is added afterwards.

1. Frozen: key.tsv (295) and key_proposed.tsv (93), unchanged since commit 5b843ae0baf.
2. Cipher: transcribed by the agent who made the key from crops without the margin, then by a new agent from the same crops, notation only. Differences settled on the crop. Struck groups are typed when legible, else ### . Frozen.
3. Decipherment: the margins of the same sheets, opened only after step 2. Read in full by the first agent, then by another new agent who sees neither the cipher nor the first reading. The sheet text follows the sheet; [...] for what is not read. A separate file holds the text with abbreviations written out and words at issue settled on the image; that file is frozen, then used. If a margin does not cover a cipher passage, the passage stays without decipherment.
4. align3.py: as align2.py (first test), with one change: a value confirmed in a round serves as anchor in the next, until nothing changes. Tried on vivas1603 with 44 known values played as proposed: 32 tested, 26 confirmed, best shuffle 7; and on no. 174, already known: 7 tested, 6 confirmed.
5. A place is right at similarity >= 0.7 (spelling levelled). Code: confirmed if more than half of its places are right; refuted if more than half are below 0.5 (empty places aside); else unclear.
6. The list passes if, on these two letters alone: at least 12 codes are tested, at least 70% of the tested codes are confirmed (unclear counts against), and more are confirmed than in the best of 200 shuffles (seed 20261225).
7. Changes of status.
   - Pass: a code confirmed here becomes "tested, confirmed". A code confirmed only in no. 174 becomes "tested, confirmed (174)". All others stay "proposed".
   - Pass or fail: a code refuted here or in no. 174 is withdrawn; its places in the reading are marked. If the decipherment gives another value at a clean place, that value is listed as "from the decipherment", with the number of places. A code confirmed in one letter and refuted in another is "in conflict" and withdrawn.
   - Fail: nothing else changes.
   - key.tsv and key_proposed.tsv are never edited; statuses go to values_status.tsv.
8. The strict count of nos. 169 and 170 (395 of 523 words) stays the main figure. If the list passes, a second figure is given: words whose groups are all frozen or tested and confirmed.
9. No. 168 is measured (measure.py, frozen key alone, bars of PROTOCOL.md) only if the list passes.

Weakness known beforehand: the first reader of cipher and margin is the agent who proposed the values. Hashes stay on this machine.

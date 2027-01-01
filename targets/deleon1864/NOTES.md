# De Leon to Benjamin, 1863-64: a sign cipher in two despatches from Paris

Status: read in part (No. 13 read; No. 14, 26 of 32 words)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Edwin De Leon was the Confederate government's press agent in France. Two of his despatches to Secretary of State Judah P. Benjamin have words in cipher.

**What is new is in No. 14 only (20 January 1864): 21 words that No. 13 does not have. We read 17 of them.** The cipher of No. 13 (23 December 1863) was read in Richmond in February 1864 by the writer's brother, T. C. De Leon. His translation is filed with the letter, and it supplies 17 of the 20 sign values used here. We added three (h, u, w) from No. 14.

## Result

**No. 13, at the end of the letter:**

> I will add in cipher one item (my brother has the key). ‹my letter intercepted good advertisement. bought opinion national› and ‹other enemies since›

That is: my letter intercepted, a good advertisement; bought the *Opinion Nationale* and other enemies since.

**No. 14, page 3** (clear words outside the marks; [?] a hole; ° a word with signs lost here that stands whole in No. 13):

> As stated in my despatch No. 13 of 23d December ‹my letter [?intercepted°] good advertisement bought. [?opinion°] national + other. enemies since› and the same is still the case. I should therefore be glad to learn whether in the judgment of the Department ‹more money should spent [?this] way› or if otherwise. In any event ‹sum is needed to carry out pledges› and ‹[?to] prevent reaction›. For this last ‹[?] more [?] would do›.

His spelling is short: *leter intercptd good advertismnt bot opinion national oter enemis; mor mony shud spent; sum is neded to cary out pledges; prevnt reaction; wud do*. No sign for "be" stands before *spent*. The signs s-u-m are certain; whether he means *sum* or "some" (some money) is not. He writes *shud*, *wud*, *bot*, *mor*, so "some" is as likely.

| | Words | Read | Signs | Signs lost |
|---|---|---|---|---|
| No. 13 | 11 | 11 | 64 | 0 |
| No. 14 | 32 | 26 (81.3%) | about 143 | about 8 |

No. 14 is under the 95% bar, so it is "read in part". Six words are holes: *intercepted* and *opinion*, which have signs lost here and are whole in No. 13, and the four open words below. The numbers of signs in No. 14 are
about right only, because the first word of the last line may have had two or three.

**In two layers.** The 17 values from the period translation alone give 21 of the 32 words of No. 14: 9 of the 11 repeated from No. 13 and 12 new ones (mor, mony, spent, is, neded, to, cary, pledges, prevnt, reaction, more, do). Our three values add five: shud, way, sum, out, wud. In the 21 new words there are 80 sign places: 67 filled by the 17 values, 8 by ours, 1 open, 4 lost.

| Added sign | Letter | Times | Words |
|---|---|---|---|
| W | u | 4 | shud, sum, out, wud |
| p with a long tail | w | 2 | way, wud |
| 2 | h | 2 | shud, th?s |

*u* rests on four words. *w* and *h* rest on two each, and one of the two for *h* has an open sign.

## The key

One sign for each letter, no spare signs, words kept apart. Full table with counts: `key.tsv`.

| a | b | c | d | e | g | h | i | l | m |
|---|---|---|---|---|---|---|---|---|---|
| E | 9 | A | a | 7 | ψ | 2 | ∃ | e | Z |

| n | o | p | r | s | t | u | v | w | y |
|---|---|---|---|---|---|---|---|---|---|
| 4 | □ | 8 | 5 | m | T | W | 6 | p | φ |

The names are only for typing. T stands for a sign like an arch with a stem through it, □ for a square with a dot, ∃ for an E turned round. Several signs are letters with another value (a = d, e = l, m = s). No sign was met for f, j, k, q, x, z.

The translation filed with No. 13 (reel 9, image 87) reads: "My dispatches in the Captured vessels a good Avertisement - Bought Opinion Nationale and other Enemies since - Literal translation". It came with a note to Mr. Bromwell (image 120). Its date reads 12 or 13 February 1864; Benjamin marked No. 13 "Recd 13th Feby 1864" (image 88), which speaks for the 13th. It is free at the start: the signs say only "my leter intercptd".

## Test against chance

The question is whether the 17 values from No. 13 really fit the new words of No. 14. The measures were written down before the test was run (`control/RULE.txt`). Against them stand 100,000 keys with the same 17 letters dealt out at random.

| Measure | True key | Random keys, mean | Random keys, best | As good as the true key |
|---|---|---|---|---|
| How English the 80 letter pairs are (higher is better) | -1.009 | -1.585 | -1.188 | 0 |
| Letters in dictionary words of four or more | 17 | 0.34 | 13 | 0 |

An earlier, cruder count of dictionary words of any length also favoured the true key (7 words, against at most 5 in 20,000 random keys). It was dropped because short words come easily by chance.

The repository's own test (`docs/_validate.py`, pairs in `validation.tsv`) takes both letters together, 198 signs with a letter, and gives **pass**: the reading scores -2.950; 200 random keys reach -4.890 at best, and keys fitted to the shuffled signs reach -3.790 at best. It covers all 20 values, so it tests the reading as a whole, not the three added letters by themselves.

## The four open words of No. 14

1. **Line 5, second word, th?s.** Four clean signs: T, 2, a *v* with a dot above it, m. The dotted v stands nowhere else. *This* fits the sense, but i is ∃ in all its 16 places. *Thus* needs a second sign for u. Left open.
2. **Line 8, first word.** Only the stem of a T and the outline of a hole. *To* fits. Left open.
3. **Line 9, first word.** A blot and a hole, two or three signs. The first may have a bar and a curl, a little like 5 (r). Nothing can be said.
4. **Line 9, third word.** Three signs. The first is clogged with ink and has a foot at the lower left: ∃ (i), or perhaps □ (o). The second is 4 (n), clear. The third looks like Z (m) with short strokes at top and base. That gives *inm* or *onm*, which is no word. This third sign differs from the other Z's of the letter: no hook at the upper left, and the foot runs out to the left. It may be a letter met nowhere else. The image does not decide it. Left open.

## What was happening

De Leon's letters of 30 September 1863 to Benjamin and of the next day to Jefferson Davis were captured. In them he called the French "a far more mercenary race than the English". The *New York Daily Tribune* printed them on 16 November 1863 (Davis, p. xxii). "My letter intercepted, good advertisement" is his comment on that.

Benjamin dismissed him on 9 December 1863 and wrote to Slidell the same day that after "two intercepted letters ... published by the enemy" he could not stay in office (ORN II.3, p. 973). De Leon acknowledged the letter on 3 February 1864 (his No. 15, images 106-108). Slidell wrote from Paris on 25 January that Benjamin's despatch of 9 December had come since his own last of 14 January (ORN II.3, p. 1011). So No. 13 was written before the news could reach De Leon, and No. 14, of 20 January, probably so: it still hopes for "an early response to my queries" (image 104). Davis (2005, p. xxiv) says that the recall reached him only at the beginning of February, but names no source for the date.

The words of No. 14 ask whether more money should be spent in this way. They do not name a paper. No. 15 fits them: his vouchers will be shown when that can be done "without risking revelations injurious to individuals and to the public service" (image 108).

No. 13 says in clear that the liberal papers of Paris "have recently relaxed their efforts against us", though they had been "our most active and mischievous enemies" (image 89). In clear he gives this reason: their hostility came "partly from identifying the United States with Republicanism and partly from antagonism to what they imagined the leaning of the Court", and "both these illusions are now being rapidly dispelled" (images 89-90). In cipher he gives another: he had bought the *Opinion Nationale* "and other enemies". He speaks of "my intercepted dispatches" in clear too (image 91). The *Opinion Nationale* was the organ of Prince Napoleon (De Leon's memoir, in Davis, p. 137). We have only De Leon's word that it was bought. It did not last: in July 1864 Henry Hotze still counted the paper among the enemies of the South (ORN II.3, pp. 1162-1163 and 1177).

No. 15 says he had no government money in hand, and that he had "anticipated the remittances which have never come".

**A difficulty in the printed account.** Davis names the *Ceres* as the ship that carried the captured letters. They were in print on 16 November 1863. The *Ceres* was taken off Wilmington on 6 December 1863 (Price, "Ships That Tested the Blockade of the Carolina Ports", *American Neptune* 1948, p. 229, as cited by Wikipedia; Price himself not seen).

## Who read it before

- **T. C. De Leon, Richmond, 12 or 13 February 1864:** No. 13. Benjamin received No. 14 on 20 February (image 100), and its last line says "I use my Brother's cipher" (image 104). It was probably read in the same way in 1864, but no slip with it is on the reel.
- **Edwin De Leon, *Secret History of Confederate Diplomacy Abroad*, ed. William C. Davis (Kansas, 2005):** the introduction (pp. xxii-xxv, read in the Google Books preview) quotes the clear text of No. 13 and of No. 15. Seen as search snippets only: p. 137; no hit for "cipher"; No. 14 not found.
- ***Official Records of the Union and Confederate Navies*, II.3, p. 21:** lists his despatches "Nos. 1 to 15 (except No. 10)". Neither No. 13 nor No. 14 is printed in the volume.
- **Charles P. Cullop, *Confederate Propaganda in Europe* (1969):** not read; a word search in Google Books finds neither "cipher" nor "Opinion Nationale".

We found no earlier reading of the new words of No. 14. **Not checked:** Cullop, "Edwin De Leon, Jefferson Davis' Propagandist", *Civil War History* 8 (1962), 386-400 (known from search results only); Owsley, *King Cotton Diplomacy*; and the Edwin De Leon Papers at the University of South Carolina.

## Transcription doubts

Both passages were transcribed twice. The second reader saw only cut-outs of the pages, without the translation or our reading, and solved the passages alone, with the same table and the same four open words (`second_reading/`). Every sign that both could place is the same. The film shows the writing of the other side of the leaf through the paper.

- v with a dot (No. 14, line 5) - read: open, i or u; checked: image, decode, transcription; stands once.
- first sign of the third word (No. 14, line 9) - read: ∃, or perhaps □; checked: image, decode, transcription; clogged, foot at the lower left.
- third sign of the same word - read: Z, or a letter met nowhere else; checked: image, decode, transcription; no hook at the upper left, foot to the left.
- end of "intercp" (No. 14, lines 1-2) - read: T lost, or never written; checked: image, decode, transcription; the line ends at a hole, the next begins with a. Counted as a hole.
- three signs of *opinion* (No. 14, lines 2-3) - read: lost; checked: image, decode, transcription; the word is whole in No. 13. Counted as a hole.
- *to* (No. 14, line 7) - read: T □; checked: image, decode, transcription; both signs damaged: of the T the stem and the feet of the arch are left, of the square the top, the right side and part of the dot. Counted as read.
- *enemi / since* (No. 14, line 3) - read: one m, given to *since*; checked: image, decode, transcription; the second reader gave it to *enemis*. Both words count as read, since No. 13 has them whole.
- sixth sign of *advertismnt* (No. 13) - read: T, not φ; checked: image, decode, transcription; the arch is nearly closed, but it has no tail.

## Remaining gaps

- [?intercepted°] and [?opinion°], lines 1-3 of No. 14 - blocker: illegible; signs lost in holes. Both words stand whole in No. 13, so the text is not in doubt.
- [?this], line 5 of No. 14 - blocker: no-key-material; the sign stands once, and no other text in this cipher is known.
- [?to], line 8, and the first word of line 9 - blocker: illegible; the ink has eaten the paper. Another copy or a draft would be needed; none is on reel 9 (images 5 to 495 looked at one by one).
- third word of line 9 (inm or onm) - blocker: illegible; the first sign is clogged. The manuscript itself or another copy would settle it.

A draft might be among the Edwin DeLeon papers, 1846-1933, University of South Carolina (catalogue record seen in search results only; Davis cites them at the South Caroliniana Library, Columbia). A search of the library's online finding aids for "De Leon" found no entry for them (21 December 2026). Not seen.

## Escalation

- [x] siblings: all of reel 9 looked at image by image; cipher only on images 97 and 102
- [x] clear-pages: the slip on image 87 is the period translation of No. 13; no such slip with No. 14
- [x] known-keys: the key of No. 13 is the key of No. 14; no other key of De Leon's is known
- [x] print: ORN II.3, Davis 2005, Cullop 1969: not printed there; Cullop 1962 and Owsley not checked
- [x] key-rebuild: h, u and w added from the words of No. 14
- [x] retry: the four open words looked at again on the full-size image with the whole key; none settled

## How it was checked

- The pages were read at full size from the film images by an AI agent (claude-opus-5-6). The second, blind transcription was made by another agent on the same model.
- A second agent, which had not built the reading, checked the signs, the 17 values, the count and the history. Its corrections are in this text: the two words with lost signs count as holes, and the dates are put more carefully.
- The key was built from T. C. De Leon's translation of No. 13 and then applied to No. 14. The three added values were settled on the words above.
- `python decode.py --check` rebuilds the decryptions, readings and counts and compares them with the files.

## Files

- `ct/` the two passages: `{...}` a word in cipher, `.` a sign lost in a hole
- `key.tsv` the signs, letters, counts and where each value comes from
- `decode.py`, `decryption/`, `reading/`, `counts.tsv`
- `second_reading/blind_2026-12-21.txt` the second transcription
- `validation.tsv` the sign and letter pairs for the repository's statistical test
- `control/` the rule, the letter-pair table and the test against chance

## Source and rights

Library of Congress, Manuscript Division, Confederate States of America records (MSS16550), microfilm reel 9. No. 13: images 87-97 (cipher on 97). No. 14: images 100-104 (cipher on 102). http://hdl.loc.gov/loc.mss/ms003052.mss16550.009

The Library's page says: "No known restrictions on use or reproduction."

# Addendum, 21 Dec 2026: Relation No. 30 of 2/13 Dec 1739 (R0003582 images 263-269) and an extended first-code key

Contributed by William L. L. Williams V, worked with Claude (Anthropic). The files of WAINUT, Prabal Gupta, Viktor Kvant and Vincent Johansson are unchanged; this folder only adds.

## What is new

1. **The "postscript" of image 263 is the opening of a despatch, and it has a contemporary decipherment.** Images 263-269 are a clean copy (*Dupplett*, received 20 Feb 1740) of Relation No. 30 of 2/13 Dec 1739. Images 248R-253R are another copy (*Doupplett*, received 10 Feb 1740), deciphered between the lines. All 55 groups of image 263 stand on 248R in the same order. The mark before the date, read as "P.S." in NOTES.md, is *D:* (*den*, "on"): the letter opens "On 23 Nov./4 Dec. ... the Porte's dragoman came to us". This gives a text for the passage listed as "decoded, not read".
2. **The last paragraph (268R line 18 to 269 line 5, 48 groups) is only in the clean copy.** No decipherment of it is known to us. It reads from the key alone; every group was already in the key we froze.
3. **The key is extended and corrected**: 358 values (`key_final.tsv`), against 333 in the pooled key before this work.
4. **Vincent Johansson's proposal (issue #2534) can now be tested against a glossed page.** Of the 141 values in `addendum_2026-12-17_johansson/proposal_263_264L.tsv`, 133 are the same as the values this gloss gives; seven of the other eight are spelling or cutting variants (*fw/f*, *c/ci*, *wij/wi*, *k/ck*, *rna/rne*, *je/ie*, *StorVizir/StorViziren*). The last is 1220, *e* here (*denne*, *skulle*, *alle*), as he has since accepted. His 1624 = *ku*, which he gave up on 17 Dec, is right in the Swedish text: *kunde* at 264L.01, 265L.01 and 267R.03, *kunna* at 265R.12 and 267L.04. His five open fillers are glossed here too: 1621 *ho* (*honom*), 1106 *pe* (*troupper*, *Petersbourg*), 1507 *pu* (*stipulera*, *puncten*), 1415 *me* (*med*), 1481 *st* (*wist*).

## Credit

- WAINUT: opened the target; the first-code list and its French glosses (`key.tsv`, corrected values in `addendum_2026-12-02`).
- Prabal Gupta: the Swedish glosses of images 18, 34 and 50 and `key_swedish.tsv`. Most values used here are his.
- Viktor Kvant: `targets/hopken1739_2241/addendum_0381/key_sys1_extended.tsv`, and the method of looking for a glossed twin.
- Vincent Johansson: his values for images 263 and 264L came first. We did not use them; we compared at the end.
- The decipherers of the Swedish chancery, 1740, who wrote the text over images 248R-253R.

## Method, in order

1. Pooled the three published keys (first Prabal Gupta's Swedish values, then Kvant's, then WAINUT's): 333 groups. Frozen as `key_frozen.tsv` before images 264-269 were decoded, SHA-256 `6554f0e058b82beead82d54c6fb070f9590dfd136a0a4a1f132ccc9a2c46ee09`. The freeze has no outside timestamp. Image 263 had been set beside 248R before the freeze, so it is not held out.
2. Transcribed the clean copy by sight, 2,094 groups (`transcription_263_269.txt`), and decoded it.
3. Only then opened images 249-253, typed the decipherment (`gloss_248R_253R.txt`), and scored (`replay.py`):

| Key | Gloss letters matched | Groups wholly inside the gloss | Words exact |
|---|---|---|---|
| frozen, before the gloss | 90.2% | 1,862 of 2,046 (91.0%) | 589 of 814 (72.4%) |
| frozen values shuffled (100 runs) | mean 43.1%, max 45.8% | mean 338, max 408 | |
| final, corrected from the gloss (**not** held out) | 96.4% | 1,999 of 2,046 (97.7%) | 729 of 814 (89.6%) |

Letters are matched by longest common subsequence after folding accents, *w/v*, *j/y/i*, *c/q/k*, *z/s* and doubled letters, so a random key already scores over 40%; the shuffled row is the baseline to read against. A word is exact when the key values of its own groups spell it, after the same folds; `replay.py` computes this for both keys. (Corrected at integration, 22 Dec 2026: the first version had 607 and 743, from a stored column with no stated rule. The status column of `words.tsv` is left as submitted; 15 words marked exact there have a letter too many or too few from their own groups, for example *till* = il.) `replay.py` runs 5 shuffles; the 100-run figures in the table come from a longer run. Words not exact are mostly short forms (*def:*, *amb:*), code words (1584 *traite* for *tractat*) or spelling. `words.tsv` lists all 814.

4. Corrected the key from the gloss: `key_changes.tsv` gives each value, what it was, and the words that show it.
5. Two bare pages not used for any of this (images 145L and 245L): 384 of 388 groups are in the final key (`p145.txt`, `p245.txt`). Both pages have glossed twins elsewhere in the volume, which we have not compared.

## Bare pages in the first code and their glossed twins

From contact sheets and page openings; line-by-line identity was checked only where marked *.

| Bare | Glossed twin |
|---|---|
| R0003582: 87-142 and 143-194 | 5-56 (Relation No. 6, 1/12 Apr 1739) |
| R0003582: 212-219 | 195-202 (May 1739) |
| R0003582: 242R-248L | 235R-241 (No. 29, Nov 1739) |
| R0003582: 263-269 * | 248R-253R (No. 30), except the last paragraph |
| R0003582: 270-277 | 255-261 (French dialogue enclosure) |
| R0003590 (I/9/24): 159-161 | 156-158 (No. 24, 9/20 Oct 1738) |
| R0003590 (I/9/24): 184-189 | 177-182 (No. 3, 15/26 Feb 1739) |

So the bare first-code pages we have looked at are second copies, not lost texts.

## Limits

- One reader transcribed the clean copy (an AI model viewing the images). No second blind pass and no human check. The 48 groups of the last paragraph were read twice, the second time on enlarged crops, with no change.
- The gloss was typed after the decode was seen. Every typed word was read from the image.
- Values with a single witness are in the key but rest on one place.
- 1180 stands where the gloss has *wän* in *afwänta*; probably a slip by the encipherer. Left as it is.

## Files

`transcription_263_269.txt` · `key_frozen.tsv` · `key_final.tsv` · `key_changes.tsv` · `gloss_248R_253R.txt` · `words.tsv` · `replay.py` · `reading_sv.md` · `translation_en.md` · `p145.txt`, `p245.txt`

Images: Riksarkivet, SE/RA/2119/2119.1/I/9/21, `https://sok.riksarkivet.se/bildvisning/R0003582_00263` onward. Not included here.

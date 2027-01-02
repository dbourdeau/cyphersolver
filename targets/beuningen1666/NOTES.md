# Van Beuningen, Van Goch and Ysbrandts to Johan de Witt, 1664 to 1666: words that De Witt’s office left in cipher (not in the catalogue)

Status: **read in part**
Key state: recovered

32 of 38 cipher words come whole from the key (84.2%) over eight counted passages; beuningen9jul1666 (0 of 1, decoded, not read) is left out (32 of 39 across all nine). The passages of 1664, 1665 and April and July 1666 were added on 30 December 2026 (issue #5391).

Contributed by warrofua (issue #3756; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026), Craig Vander Galien (supplement of 25 December) and Tarruck Wheeler (issue #5391, CC BY 4.0).

## What it is

Short number passages in letters of the Dutch envoys in France, England and Sweden to De Witt that have no words written over them. In the letter of 22 May 1665 De Witt's office wrote in the margin that the underlined numbers could not be deciphered, because all the letters are consonants.

## The key

An alphabet of 24 letters (a b c d e f g h i k l m n o p q r s t v w x y z) that runs in number order and repeats every 24. The capital letter printed before a passage gives the setting. The system was found in this project's hunt of 23 December 2026 on other passages. warrofua adds the rule that the setting letter itself has the number 1.

| document | words whole / all | share | state |
|---|---|---|---|
| beuningen26dec1664: 26 December 1664 | 10/11 | 90.9% | read, short-text floor |
| goch3apr1665: 3 April 1665 | 4/5 | 80.0% | read, short-text floor |
| goch22may1665: 22 May 1665 | 1/1 | 100.0% | read |
| beuningen4dec1665: 4 December 1665 | 1/2 | 50.0% | read in part |
| beuningen15jan1666: 15 January 1666 | 4/4 | 100.0% | read |
| ysbrandts3apr1666: 3 April 1666 | 4/4 | 100.0% | read |
| beuningen9jul1666a: 9 July 1666 | 2/3 | 66.7% | read, short-text floor |
| beuningen9jul1666: 9 July 1666, postscript | 0/1 | 0.0% | decoded, not read |
| beuningen16jul1666: 16 July 1666 | 6/8 | 75.0% | read, short-text floor |

## The word that the office could not decipher (22 May 1665)

Van Goch changed the setting from V to A just before the word, but wrote the word itself, 31, 10, 72, 34, 46, still with V. With A the numbers give g k z k x, all consonants, as the margin note says. With V they give *beter*. The same five numbers stand two lines higher in the same letter, and there the office wrote *beter* over them. Found by Tarruck Wheeler; seen on scan 54 of inv. 1703 in the review.

## The setting of 15 January

The print has "C." before the numbers, but only E gives words: 14 letters, de heer ceestead, without a change. A setting is one of 24, so this is a small choice against 14 letters. The words are counted; the changed setting is stated here. warrofua reports that no one of 100,000 random alphabets gave more than 11 of the 14 letters (not rerun).

## Checks

- All numbers compared with the page images of pp. 167 and 305: no difference from issue #3756.
- The three words worked out again by hand and by replay.py.

- 30 December 2026 (issue #5391): the numbers of the new passages compared by an AI agent with scans 36 and 54 of inv. 1703 and with the page images of Brieven II pp. 10, 11, 304, 309 and VI p. 545: no difference, but for the last sign of *notables*. No person has checked the signs or the reading.
- The hunt of 23 December 2026 (research/hunt_2026-12-23/print_runs2/held.json) had already deciphered most of the bare words of December 1664, July 1666, 3 April 1665 and April 1666. New in issue #5391: *beter*, *oude*, and the word codes 295, 307 and 599 used in these letters. New in the review: 517 *resident* and 589 *trouppes*, from the glossed letters of Isbrants (targets/isbrants1665/key.tsv); both fit the sentence.

## Transcription doubts

- goch3apr1665.g01 last sign `61` - read: notable[s]; checked: image, decode, transcription; 61 is a, 6 would be s; the sign on scan 36 may be `6;`. Counted as a hole.
- beuningen9jul1666a.g02 `47` - read: a[e]n; checked: image, decode; the key needs 50; one digit in the print. Counted as a hole.
- beuningen9jul1666.g01 `13, 4, 23, 9, 24, 18, 13` - read: sid[n]eys; checked: image, decode, transcription; key gives sidoeys; 9 (o) for 8 (n), one digit. Counted as a hole.
- beuningen15jan1666: setting letter `C` in the print - read: E; checked: image, decode; only E gives words; C and E are easily confused in handwriting.

- beuningen4dec1665.g02 pos 7 `60` or `68` (`1881:0094R`) - read: unread hole `christ[...]ffel`; checked: image, decode, transcription; Craig Vander Galien read `60` on a tight crop while internal AI models read open-top `68` (comparing `38`/`58` and closed `60` three places later); treated as disputed and not counted as an exact word pending a whole-line eye check.

## Remaining gaps

- code numbers 609 (December 1664), 585 and 378 (July 1666) - blocker: open-codes; not among the glossed codes known from these letters
- *sid[n]eys*, *a[e]n* - blocker: illegible; one wrong digit each in the print; the original letters were not looked up
- *notable[s]* - blocker: illegible; the last sign on scan 36 can be 61 or 6 with a stop
- *christ[...]ffel* (4 December 1665) - blocker: illegible; 60 or 68, see above

## Escalation

- [x] siblings: the passages in the hunt notes are now all here. The original of Ysbrandts may be in inv. 2030 (by the contributor).
- [x] clear-pages: the clear text around the numbers used; "den Heere Sidney" stands in clear in the same volume (pp. 205 and 263, reported in issue #3756).
- [x] known-keys: the system of the hunt, the 35 codes of the supplement, and the codes of `isbrants1665`.
- [x] print: the edition is bare.
- [x] key-rebuild: not needed.
- [x] retry: the one wrong number is one digit from the right one.
- [ ] physical: the originals not seen.

## Who

warrofua, with Anthropic Claude: the names Sehested and Sidney, and the rule for the setting (issue #3756). Tarruck Wheeler: the passages of 1664, 1665 and April and July 1666, with *beter* and *oude* (issue #5391). The system: this project (hunt of 23 December 2026). Reviewed for the maintainers by an AI agent.

## Supplement of 25 December 2026: 4 December 1665 (`inv. 1881:0094R`) and 35-code Paris 1665–1667 nomenclator

In an unprinted Paris dispatch of 4 December 1665 marked to be omitted from copies (`Na. dit in copije / wt te laeten.`), Van Beuningen warns of English threats to French Caribbean colonies and proposes a joint Franco-Dutch concert; 1 of 2 bare cipher words is counted exact (`sint` under indicator `T.`), while the second (`christ[...]ffel`) is held disputed pending a whole-line eye check of g02 pos 7 (`60` vs `68`). Contributed by Craig Vander Galien with AI agents. Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs. The rest of the figures and readings were checked only by AI models (internal). Every existing file by warrofua remains untouched; all new files live in [supplement_2026-12-25/](supplement_2026-12-25/README.md).

- **35-code Paris nomenclator (`supplement_2026-12-25/key_paris_1665_1667.tsv`):** Built from contemporary glosses in 14 letters (`inv. 1881, 1882, 1884`; sealed holdouts `1881:0090R` & `1884:0106R–0107L`: `403/405` tokens = `99.51%`, `15/15` codes). Directly resolves `beuningen15jan1666`'s open code **`334 = Engelandt`** (15 glosses), plus `295 = Denemarcken`, `307 = Sweden`, and `599 = vlote`.
- **Clear-copy audit & checks:** Absent from Scheurleer Vol. 2, *Lettres*, Aitzema Vol. 5 (`bsb11055317`), and `1.01.02 inv. 6781, 11134, 3272, 4847` (`3272:0986L–R` & `4847:0118R` quote the surrounding glossed clause without naming the island); parallel Ruysch copy `1.01.02 inv. 12587.170` not checkable online. Warrofua's `replay.py` passes unchanged; `supplement_2026-12-25/replay_supplement.py --check` reproduces `beuningen4dec1665` (`1/2` exact, `1` unread disputed, `0` unmarked).

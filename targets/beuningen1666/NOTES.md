# Coenraad van Beuningen to Johan de Witt, 15 January and 9 July 1666 (not in the catalogue): two names in a shifting number alphabet

Status: in progress (read in part). 3 of 5 cipher words come whole from the attested key (60%). Other passages in the same cipher (1664-1666) are still to be added.

Contributed by warrofua (issue #3756; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

Two short number passages in the printed letters of the Dutch envoy in France to De Witt, about the time of the Four Days' Battle.

## The key

An alphabet of 24 letters (a b c d e f g h i k l m n o p q r s t v w x y z) that runs in number order and repeats every 24. The capital letter printed before a passage gives the setting. The system was found in this project's hunt of 23 December 2026 on other passages. warrofua adds the rule that the setting letter itself has the number 1.

| document | words whole / all | share | state |
|---|---|---|---|
| beuningen15jan1666: Coenraad van Beuningen, Paris, to Johan de Witt, 15 January 1666 (vol. II p. 167) | 3/4 | 75.0% | read in part |
| beuningen9jul1666: Coenraad van Beuningen, near Fontainebleau, to Johan de Witt, 9 July 1666, postscript (vol. II p. 305) | 0/1 | 0.0% | decoded, not read |

## The setting of 15 January

The print has "C." before the numbers, but only E gives words: 14 letters, de heer ceestead, without a change. A setting is one of 24, so this is a small choice against 14 letters. The words are counted; the changed setting is stated here. warrofua reports that no one of 100,000 random alphabets gave more than 11 of the 14 letters (not rerun).

## Checks

- All numbers compared with the page images of pp. 167 and 305: no difference from issue #3756.
- The three words worked out again by hand and by replay.py.

## Transcription doubts

- beuningen15jan1666.g01 `334` - read: #; checked: image, decode, transcription; key gives #; a code number for a person or state, open. Counted as a hole.
- beuningen9jul1666.g01 `13, 4, 23, 9, 24, 18, 13` - read: sid[n]eys; checked: image, decode, transcription; key gives sidoeys; 9 (o) for 8 (n), one digit. Counted as a hole.
- beuningen15jan1666: the print has the setting letter C; E is needed. C and E are easily confused in handwriting.

- beuningen4dec1665.g02 pos 7 `60` or `68` (`1881:0094R`) - read: unread hole `christ[...]ffel`; checked: image, decode, transcription; Craig Vander Galien read `60` on a tight crop while internal AI models read open-top `68` (comparing `38`/`58` and closed `60` three places later); treated as disputed and not counted as an exact word pending a whole-line eye check.

## Remaining gaps

- beuningen15jan1666.g01 `334` (#) - blocker: open-codes: a code number for a person or state, open
- beuningen9jul1666.g01 `13, 4, 23, 9, 24, 18, 13` (sid[n]eys) - blocker: open-codes: 9 (o) for 8 (n), one digit
- Other passages in this cipher (December 1664, July 1666; Van Gogh 1665; Ysbrandts 1666), listed in the hunt notes - blocker: not-attempted

## Escalation

- [ ] siblings: the passages in the hunt notes to be transcribed from the page images.
- [x] clear-pages: the clear text around the numbers used; "den Heere Sidney" stands in clear in the same volume (pp. 205 and 263, reported in issue #3756).
- [x] known-keys: the system of the hunt.
- [x] print: the edition is bare.
- [x] key-rebuild: not needed.
- [x] retry: the one wrong number is one digit from the right one.
- [ ] physical: the originals not seen.

## Who

warrofua, with Anthropic Claude: both names, and the rule for the setting (issue #3756). The system: this project (hunt of 23 December 2026). Reviewed for the maintainers by an AI agent.

## Supplement of 25 December 2026: 4 December 1665 (`inv. 1881:0094R`) and 35-code Paris 1665–1667 nomenclator

In an unprinted Paris dispatch of 4 December 1665 marked to be omitted from copies (`Na. dit in copije / wt te laeten.`), Van Beuningen warns of English threats to French Caribbean colonies and proposes a joint Franco-Dutch concert; 1 of 2 bare cipher words is counted exact (`sint` under indicator `T.`), while the second (`christ[...]ffel`) is held disputed pending a whole-line eye check of g02 pos 7 (`60` vs `68`). Contributed by Craig Vander Galien with AI agents. Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs. The rest of the figures and readings were checked only by AI models (internal). Every existing file by warrofua remains untouched; all new files live in [supplement_2026-12-25/](supplement_2026-12-25/README.md).

- **35-code Paris nomenclator (`supplement_2026-12-25/key_paris_1665_1667.tsv`):** Built from contemporary glosses in 14 letters (`inv. 1881, 1882, 1884`; sealed holdouts `1881:0090R` & `1884:0106R–0107L`: `403/405` tokens = `99.51%`, `15/15` codes). Directly resolves `beuningen15jan1666`'s open code **`334 = Engelandt`** (15 glosses), plus `295 = Denemarcken`, `307 = Sweden`, and `599 = vlote`.
- **Clear-copy audit & checks:** Absent from Scheurleer Vol. 2, *Lettres*, Aitzema Vol. 5 (`bsb11055317`), and `1.01.02 inv. 6781, 11134, 3272, 4847` (`3272:0986L–R` & `4847:0118R` quote the surrounding glossed clause without naming the island); parallel Ruysch copy `1.01.02 inv. 12587.170` not checkable online. Warrofua's `replay.py` passes unchanged; `supplement_2026-12-25/replay_supplement.py --check` reproduces `beuningen4dec1665` (`1/2` exact, `1` unread disputed, `0` unmarked).

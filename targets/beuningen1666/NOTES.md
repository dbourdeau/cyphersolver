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

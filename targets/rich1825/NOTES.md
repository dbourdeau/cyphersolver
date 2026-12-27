# Obadiah Rich, Madrid, to Henry Clay, about 22 August 1825 (not in the catalogue): a bare coded leaf on the revolt of General Bessières

Status: read. 149 of 150 cipher words come whole from the State Department's code sheet (99.3%): 130 of 131 in the body, 19 of 19 in the Addition.

Found, copied and read by warrofua with Anthropic Claude (issue #4078; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

National Archives, RG 59, Despatches from US Ministers to Spain, microfilm M31 roll 26 ([catalog 188610041](https://catalog.archives.gov/id/188610041)), [frame 0299](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M31/M31-026/M31-026-0299.jpg), right page. 17 lines with 210 numbers and no words over them; below, headed "Addition", 26 numbers with the words written over them in another hand.

**Sender and date are inferred.** The leaf has neither. By issue #4078 it lies between the enclosures of Rich's despatch in clear of 22 August 1825 (frame 0294, received 26 October) and the *Gaceta de Madrid* of 23 August (frame 0300); Hugh Nelson had left in July and had given Rich the archives of the legation (frame 0288), and Everett had not come yet. The Addition speaks of "the newspaper herewith", so it was written on 23 August or later if the newspaper is that *Gaceta*. We looked at frame 0299 only.

## The key

The State Department's code of 1,600 numbers (the = 1385; Weber's WE028), from the sheet NARA M97 roll 13 as Andrew Beling transcribed it (`../morris1813/beling/key/codebook_M97_13_transcription.csv`), unchanged. Everett used it at the same legation five weeks later (`../everett1825`). A lozenge after a number adds s, a small cross under it doubles a letter; these rules are printed on the sheet. The sheet's "ui" is read vi and its "I.J." i. `key.tsv` has the values used here.

Of the 210 numbers of the body, both halves of the sheet agree for 59, the numerical half is clear for 121, and one half is faint or differs for 30, one of which is 70.

| document | words whole / all | share | state |
|---|---|---|---|
| rich1825 | 149/150 | 99.3% | read |

## Support

- The words over the 26 numbers of the Addition are the words of the sheet.
- The *Gaceta de Madrid* of 23 August 1825 tells the same affair, by issue #4078: Bessières, *mariscal de campo*, three companies of the Santiago cavalry leaving Getafe on 16 August. He was shot on 26 August. Not checked here.

## Checks

- All 236 numbers compared with the frame in the review: no difference.
- A copy by another AI model (Gemini Neon, told only to copy; reported by the contributor on 26 Dec 2026, the copy itself is not in the folder) has the same 236 numbers and the same marks. It leaves two figures open at six places, and the figure read here is one of the two each time: 713, 1320, 1239 and 213 (3 or 8), 380 in line 16 (8 or 9), and 520 in line 16 (written over).
- `replay.py` gives the reading from `key.tsv` and `transcription.txt`.
- No person has checked the reading.

## Transcription doubts

- 380 in `1002.380.586+` (r16.01) - read: 380 (*sti*, in *castille*); checked: image, decode; the 8 is damaged on the film; 390 (*sul*) gives no word.

## Remaining gaps

- r10.04 `70<>` - blocker: no-key-material: *necessary* on the sheet, with the s of the lozenge. No sense after "lenient". *Measures* would fit (*measure* is 72), so it may be a slip of the writer; nothing on the leaf proves it.

## Escalation

- [x] siblings: Everett's notes of September 1825 in the same code have 70 for *necess-ity*.
- [x] clear-pages: by the issue, Rich's despatch and its enclosures do not speak of the leaf.
- [x] known-keys: the State Department's sheet.
- [x] print: see PRIOR_ART.md; the Papers of Henry Clay, vol. 4, was searched by word only.
- [x] key-rebuild: not needed.
- [x] retry: the 17 numbers one digit away from 70 tried by the author of the issue; none fits but 72.

## Who

warrofua, with Anthropic Claude: the leaf found, copied, read. Andrew Beling: the transcription of the code sheet. An unnamed clerk of the State Department: the words over the Addition. Reviewed for the maintainers by an AI agent.

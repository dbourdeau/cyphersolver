# Heemskerck to the burgomasters of Amsterdam, Madrid, 27 June, 24 July and 7 August 1681

Status: in progress. Read in part with a known key: 27 June 57 of 67 words, 24 July 82 of 99, 7 August 60 of 97. The text of 24 July was already known in clear.

Three Dutch letters of the envoy Coenraad van Heemskerck in the letter-book of the Amsterdam burgomasters: Stadsarchief Amsterdam, 5027 (diplomatic letters to the burgomasters), inv. 225, images 115, 124-125 and 127-128. Each has a passage in numbers with no decipherment on the page.

**Second witness, no first reading claimed.** Heemskerck wrote to Grand Pensionary Fagel in the same code in the same weeks, and those copies were deciphered at the time (Nationaal Archief, 3.01.18 inv. 397).

- **24 July: the same text, already known in clear.** All 101 numbers of the Fagel copy that are in print here stand in the Amsterdam copy, in the same order, and 27 of its 28 code words. The one that differs: Fagel c969, Amsterdam c967 ("secours").
- **27 June and 7 August: probably the same, not checked.** Fagel has a glossed letter of 7 August (scans 91-92) and glossed passages on scans 82 and 85. All seven lettered codes of 27 June are among the glosses of scans 82 and 85. The Fagel images were not at hand.

## Key

The key is the work of Daniel Bourdeau's hunt of 23 December 2026: `research/hunt_2026-12-23/nordic2/heemskerck1681_key.py`, built from the glosses of inv. 397. `key.tsv` is that table, unchanged. Letters have blocks of numbers from 6 to 99. Common words run in alphabetical order from 100. Further words have a letter and a number (c86 *oorlog*).

## Results

| Letter | Numbers | Cipher words | Sure | Probable | Open | Share sure |
|---|---|---|---|---|---|---|
| 27 June | 146 | 67 | 57 | 5 | 5 | 85.0% |
| 24 July | 204 | 99 | 82 | 2 | 15 | 82.8% |
| 7 August | 195 | 97 | 60 | 4 | 33 | 61.8% |

All three are "read in part" (the bar for "read" is 95%). Rates are truncated. Lost groups count as open words.

- **Blind copies:** 532 of 546 groups the same (97.4%).
- **Shuffled keys:** the frozen key gives -2.584 per letter on Dutch letter trigrams; the best of 200 shuffled keys gives -4.723. The same holds on each blind copy.
- **No independent test of the 24 July words:** 28 code words and two letter values of the key come from the decipherment of that very letter.

## What the letters say

- 27 June: Madrid seems resolved to meet force with force if the French press their claim to the land of Aalst. Chiny is named too.
- 24 July: succours of eight thousand men can be claimed, with a formal rupture after three months. England and the States must first settle with the Spanish court what each can do against the common enemy.
- 7 August: what the States would do for their part, and what effort may be expected from Spain and England. A third of the words are open.

## Values suggested by context (not in `key.tsv`, not counted)

| Group | Value | Where |
|---|---|---|
| 208 | ten | "ten vollen", "ten einde" (two places) |
| 197 | a form of *sullen* | four places |
| 224 | wat | "wat macht", "wat effort" and a third place |
| 141 | en | "vyfentwintigsten en sesentwintigsten" |
| 93 | f | "effort"; the block 92-95 is then whole |

"Geduyrende" (124-16) has 92 (f) where e is wanted: probably 29 with its figures turned round.

## Prior art, 25 December 2026

- This repository: `held.json` of lanes nordic and nordic2 lists the Fagel copies as deciphered at the time. No target, lead or pull request on inv. 225.
- **Not consulted:** DECODE, Japikse's edition of William III's correspondence, the images of inv. 397.

## Limits

- The images are screen captures. Ends of lines on images 115, 125 and 128 are in the gutter.
- Copies by two Claude agents. The coordinating agent settled the doubtful places and knew the key (`settled_places.md`). No person has checked the numbers.
- The hashes in `verification/hashes.txt` are local; there is no public registration.

## Transcription doubts

- 212 (image 115, line 1, last number, in the gutter) - read: 212?; checked: image, decode; "van" fits, not certain.
- 66 (image 128, line 4, tenth number) - read: 66?; checked: image, decode, two copies; 96 (h) would give "geschreven".
- 50 (image 128, line 1, eighth number) - read: 50?; checked: image, decode, two copies; 69 (r) would give "effort".
- 636 (image 115, line 7) - read: 636?; checked: image, two copies; b36 is possible.
- 839 and 669 (image 124, first numbers of lines 5 and 12) - read: 839?, 669?; checked: image, two copies; the sharp captures cut them off, and the first sign may be the letter b.

## Remaining gaps

- open words of 27 June and 7 August - blocker: workable; compare with inv. 397, scans 82, 85, 91 and 92. The gloss of 7 August would fill most of its open words
- open words of 24 July - blocker: workable; the Fagel copy is in clear
- ends of lines in the gutters of 115, 125 and 128 - blocker: illegible; better images are needed

## Escalation

- [ ] siblings: the Fagel copies of 27 June and 7 August in inv. 397 not yet compared
- [x] clear-pages: no decipherment on the pages of inv. 225
- [x] known-keys: the table made from the glosses of inv. 397 fits
- [ ] print: Japikse's edition not consulted
- [ ] key-rebuild: five values suggested by the context, not entered in the key
- [ ] retry: after the comparison with inv. 397

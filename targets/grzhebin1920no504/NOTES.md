# Grzhebin to Gorky through the Berlin mission, no. 504, 18 November 1920 (catalogue 11204)

Status: in progress. 29 of 67 words (43.3%) stand exactly in the output of the key; the sense is clear.
Key state: recovered (column order of 26; found earlier on another message).

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 1, [PDF p. 39](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=39), Berlin 134, 103 words, received 20 November 1920; the end stands in part 7, [PDF p. 29](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=29), above other messages. Both sheets have the red number 2814; the second is marked 2 and "ciąg dalszy" (continued) and closes with 01407. The scans are linked, not copied.

[Transcription](transcription.txt) · [letters with gaps](wire.txt) · [key](key.json) · [script](decode.py) · [output](decryption.txt) · [Russian](reading.md) · [English](translation.md)

## What it says

A publisher in Berlin sends Maxim Gorky a letter and news of what is going on "with us" abroad, and tells him that more than forty books will be ready this month, with globes, maps, pictures and instruments for schools. About three million marks have to be paid.

The signature stands as *grscbin*. The contributor reads Grzhebin: Zinovy Grzhebin printed books for Soviet Russia in Berlin and worked with Gorky, so it fits, but three letters are supplied.

## Key

SALAMBO: Russian in Latin letters, written in rows and sent by columns; x stands between sentences. The number in the heading names the key and the length: key 01, length 407 (01407). The column order is the one in `targets/kopp1920no671/key.json`, taken without any change. There it was called provisional, because it rested on one damaged message. That it gives Russian here, on another message, confirms it.

## Missing letters

396 letters were received on two sheets. 11 are missing: one before *pie* and ten between *incsa* and *esycp*, all where one column ends and the next begins. The places were chosen so that the columns fill the length stated in the heading. So the order was not fitted, but these places were.

## What was checked

- The review built the grid again: the letters of the transcription in the order received, with the marked gaps, give the contributor's output exactly.
- 29 of 67 words (43.3%) are exact by a script, after the corrections below (before them 22 of 61). *rossiw* counts as Россию: w stands for ю in this system. The issue calls the result a "full break": that is true for the key, not for the text.
- Both sheets were looked at in the review. They are handwritten in pencil, and a and o, n and u, c and e are hard to tell apart, so the transcription depends in part on the reading.
- The contributor's control: none of 10,000 random column orders scores as well.

## Second look at the scans (27 December 2026)

The contributor read both sheets again, enlarged, and compared the letters with the clerk's own heading in clear (u has a hook above it, a ends with a stroke down to the line, z has a bar). 19 groups were corrected in `transcription.txt` and `wire.txt`; the places for missing letters and the key stayed as they were. New exact words: *globusy*, *soroka*, *prochee*, *rossiw*. A passage of 36 letters that was not read now gives *i sredenia eht(v)o del?etsia u nas (z)agroniee(i)*, "и сведения что делается у нас заграницей"; only и, у and нас are exact. The review applied the corrections and got the contributor's output; it did not compare the 19 groups with the scans.

## Prior work

None found: catalogue search of 16 December 2026. The British decrypts of this traffic (The National Archives, HW 12) and the printed Soviet documents on foreign policy were not searched for this message.

## Transcription doubts

- a/o, n/u and c/e on both sheets - read: twice by the contributor, the second time against the clear heading; checked: image, decode; handwriting, c/e and o/a are still doubtful in some groups (ocoov, okefn, scorr, nmnco).

## Remaining gaps

- 38 words with a wrong or missing letter - blocker: illegible (read twice on the sheets; one reception known)
- 11 letters lost in the reception - blocker: illegible (one reception known)

## Escalation

- [x] siblings: the message that gave the key, and the other SALAMBO folders
- [x] clear-pages: none; only the German heading is in clear
- [x] known-keys: solved in this way
- [ ] print: HW 12 and the printed Soviet documents
- [x] key-rebuild: not needed
- [x] retry: the words in brackets on enlarged images: 19 groups corrected

## Provenance and licence

Transcription, use of the key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, issue #4291, MIT licence. Key: Andrew Beling with OpenAI models, `targets/kopp1920no671/key.json`. Catalogue entry: Daniel Bourdeau. Edition and count: review with Claude. No person has checked the reading.

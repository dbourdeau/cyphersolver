# gretlpostcard1905: Postcard "Sehnsucht" from Gretl to Hans, about 1905 (catalogue 13084)

Status: read · 9 of 9 words · short text, floor of at most two holes used

An undated picture postcard, "Sehnsucht", with two lines of numbers on the picture side, 40 in all. The first runs down the left edge and on into plain handwriting; the second stands along the top edge.

## The key

Each letter is a number: the vowels a, e, i, o, u are 1 to 5, and the consonants follow in order from b = 6 to z = 25, without j.

There are no word breaks on the card; the strokes in transcription.txt are the contributor's.

## Who read it

The key and the first reading come from this project's hunt of 21 December 2026 (`research/hunt_2026-12-21/hcportal/held.json`, Daniel Bourdeau with Claude); HCPortal listed the card as not solved. Tarruck Wheeler, with Claude (Anthropic), made the full copy of the numbers, found the writer's spellings *gruse* and *kuse* and read some of the plain lines (issue #4925, 29 December 2026, CC BY 4.0). Tobias Schrödel's books on the cards were not checked.

## Checks

`python targets/gretlpostcard1905/decode.py --test` (from the repository root) writes decryption.txt and tries the other keys of the same kind: 2,400 keys, every order of the vowels with every start of the consonants. The order of the consonants is settled: the best key with another start scores -159, and the five best keys all have b = 6 and score -78 to -88. The order of the vowels is not settled by the score: a e i o u (-87.5) is fifth, behind four other orders. It rests on the plain alphabetical order and on the words: lieber, Hans, deine and viele need a = 1, e = 2, i = 3, and u, gruse and kuse need u = 5; no o occurs on the card, so o = 4 is what is left.

An AI agent of the review compared every number with the [scan](https://api.hcportal.eu/media/3219/cpc_--_____empty-02_pic.jpg). The contributor gives the first word of the second line as 21.2.2.13.2 (*veele*). The scan has 21.3.2.13.2, *viele*: the second number has the form of the other 3s of that line, not of the 2 beside it. The mark over the single 5 is the bow that German handwriting puts over u. No person has checked the numbers. The card is in a private collection; no image is copied here.

## Transcription doubts

- second number of line 2 - read: 3 (*viele*); checked: image, decode, transcription; the contributor has 2 (*veele*). The sign has the form of the other 3s of the line, not of the 2 beside it.
- mark over the single 5 (line 2) - read: 5, u; checked: image, decode; it is the bow that German handwriting puts over u.
- 1 in *Hans* (line 1) - read: 1; checked: image, decode, transcription; faint on a raised curl of the border, says the contributor.

## Remaining gaps

- None in the numbers. The plain pencil lines are not fully read; they are not cipher.

## Escalation

- [x] siblings: the other cards of the collection on HCPortal use other keys as far as known here.
- [x] clear-pages: the numbers run on into plain handwriting.
- [x] known-keys: not needed.
- [x] print: no earlier reading found on the HCPortal page or on the web (contributor, 28 December 2026).
- [x] key-rebuild: the whole key follows from its order.
- [x] retry: numbers compared again with the scan, 29 December 2026.

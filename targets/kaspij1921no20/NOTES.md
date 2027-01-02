# Catalogue 9564 · Kaspij radio no. 20, Nizhny Novgorod to Baku, 22 January 1921

Status: no write-up. The Polish Cipher Bureau translated this message in January 1921 and George Lasry has a reading of
it (December 2026). With the project's Kaspij table 8 of 20 cipher words come out exact (40%): decoded, not read.

## The document

CAW-WBH, NDWP Division II, I.301.8.665, part 1, PDF p. 115 (Lwów receipt no. 122). Heading in clear: `bak iz asa`,
nr 20, 92 groups, 22/1200. 55 cipher groups stand on the sheet, in three passages with clear words between them.
Transcription, reading and translation by Tarruck Wheeler (issue #5311). The review did not see the scan: on
30 December 2026 the archive's site did not resolve and the Internet Archive refused requests.

## Key

`key.tsv` is the 30-pair table of `targets/kaspij1920no1850` (25 pairs from `targets/kaspij1920`, five added there),
unchanged. `python decode.py` cuts the figures into pairs and writes `decryption.txt`.

## Earlier readings

- Polish Cipher Bureau, translation no. 1369 of 24 January 1921, I.301.8.632, part 8, PDF p. 53. The project's hunt of
  23 December 2026 found it (`research/hunt_2026-12-23/wbh_y1/cribs.json`). It agrees with this reading clause by clause.
- George Lasry, WWI Cipher Repository, https://www.ww1ciphers.com/m/15687 (December 2026), as reported in issue #5311.
  The review did not open the page.

## Transcription doubts

- 01992 (last figure cut by the paper edge) - read: 01992; checked: transcription, decode; 01993 changes one letter.
- 97865 (in a fold) - read: 97865; checked: transcription, decode; 97365 breaks a word.
- 22851 - read: 22851; checked: transcription, decode; 22351 breaks a word.
- 35982 - read: 35982; checked: transcription, decode; the catalogue has 35932, which breaks нижегородская.

## Remaining gaps

- Eleven words with a wrong or missing letter, one word lost - blocker: workable; the sheet has reception slips and the
  table lacks nine of the pairs that occur here.

## Escalation

- [x] siblings - the other Kaspij folders use the same table.
- [x] clear-pages - the Bureau's translation is on 632/8 p. 53.
- [x] known-keys - Kaspij table applied.
- [ ] print - not searched.
- [ ] key-rebuild - no pair added from this message.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #5311): transcription, reading, translation, with Claude (Anthropic). Craig Vander Galien: the
Kaspij table. Feng-Yi (Hamilton) Wang: the five added pairs. Polish Cipher Bureau: the 1921 translation. George Lasry:
the December 2026 reading. CAW-WBH: the scan (not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/1, p. 115, 22 January 1921](https://www.ww1ciphers.com/m/15687). 57% of the words of his text stand without brackets. Our own key on our own transcription gives 29% letter for letter. State kept.

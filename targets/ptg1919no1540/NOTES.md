# Moscow (PTG) to OXE, dispatch 1540 of 11 December 1919, Nowoświęciany relay 1135: Red Army operational news (catalogue 8528)

Status: attempted, open. Decoded, not read: the 22-column order of chicherin1919no1499 gives the text, but only 20 of 64 words stand as received (31.2%); 44 carry restored letters. Submitted by Lance Skarada with Antigravity (Gemini), issue #4633; no person has checked the reading.

[Transcription notes](transcription.md) · [groups as received](received.txt) · [aligned tape](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [Russian](reading.md) · [English](translation.md)

## The document

Catalogue 8528. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.665, part 1, [PDF p. 94](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=94): PTG to OXE, dispatch 1540 of 11 December 1919, relayed by Nowoświęciany (relay 1135) on 14 December; indicator 28418 (22 columns, 418 letters). The opening (`i wtorve`, "and second") marks a second part; the first part has not been identified.

## Key

`key.json`: the 22-column order of `targets/chicherin1919no1499` (Craig Vander Galien; catalogue 6238 of 7 December 1919, also used for 9475 of 15 December), applied unchanged; full rectangle of 19 rows. `python decode.py` writes `decryption.txt` and counts `reading.tsv`. This folder is separate because chicherin1919no1499's replay checks a fixed set of documents and hashes.

## How it was found, and controls

Contributor: earlier tests had failed on an unaligned prefix; after the alignment listed in `transcription.md`, the known order puts all 22 columns in register. 0 of 2,000 random orders, 0 of 500 shuffled tapes and 0 of 231 swaps score as high (z about +9.8). Brice Dudout applied the alignment and the order with an independent script and got the issue's 19 rows. The received groups are in the folder since 29 December 2026; `align.py` gives the same tape. No earlier decipherment was found in this project or in OpenAlex. The contributor's searches in Crossref and Zenodo timed out, and the press of December 1919 was not searched.

## Reading

A Field Staff communiqué: an enemy unit routed with trophies; on the Tsaritsyn sector between the Don and the Volga the 1st Zaporozhian Kuban cavalry regiment routed and Dubovka and Sadki taken; Turkestan front without change; on the Eastern front Red units reach a line 70 versts north-west of Semipalatinsk and join the partisans; in the Kainsk district the stations of Ubinskaya and (probably) Kargat taken. The 9475 folder found the same kind of summary in Radio-ROSTA press reports.

Counting rule as in kopp1920no745: a word is received (L) when every letter stands in the tape, otherwise restored (R). The 27 x markers are not counted. The contributor's "64/64" counted the restorations.

## Remaining gaps

- 44 restored words - blocker: workable; the typed stream has many single-letter slips; re-read on the scan; find the communiqué of about 11 December 1919 in the Moscow or provincial press (as for 9475).
- `taigat` read as Kargat - blocker: workable; two letters of a place name; probable.
- First part of the communiqué - blocker: workable; not looked for in I.301.8.665.

## Escalation

- [x] known-keys: the chicherin1919no1499 order, applied unchanged.
- [ ] siblings: the first part (before `i wtorve`) not searched for in the volume.
- [ ] print: Radio-ROSTA summary of 11-12 December 1919 (Krasnyi Ural, Izvestiia) not checked.
- [ ] retry: blind re-reading of the restored places on p. 94.

## Credit

Lance Skarada with Antigravity (Gemini): transcription, alignment, reading and translation (issue #4633, CC BY 4.0). Craig Vander Galien: the order (chicherin1919no1499). Brice Dudout: replay. Daniel Bourdeau: catalogue 8528.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station PTG to Station OXE, 11 December 1919](https://www.ww1ciphers.com/m/15682) (his count: deciphered). 31% of his words stand without brackets; our key on our transcription gives 30% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station PTG to Station OXE, 11 December 1919](https://www.ww1ciphers.com/m/15682). 31% of the words of his text stand without brackets. Our own key on our own transcription gives 30% letter for letter. State kept.

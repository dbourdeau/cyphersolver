# Red 6th Army, order no. 168, 17 November 1920 (call name Polkowy)

Status: in progress. Decoded, not read: 35 of 68 cipher words come out exactly as the figures stand (51%), measured
on `reading.md`.

## The document

A radiogram of the staff of the Red 6th Army, 17 November 1920, 14:00, 138 groups, heading `komandir = kawyčki polkowy`,
end `točka Nr. 168/sek/813/o`. It went out twenty minutes before the message of catalogue 9537 (`targets/rezkij1920`) and
has another key. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II:

- pencil reception of Station 11, 18 November, 06:55, folios 443/I-V: [I.301.8.665/1 pp. 38-39](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=38) and
  [I.301.8.664/3 pp. 29-31](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=29), the base here;
- a telegraph copy of the same reception: [I.301.8.664/3 p. 21](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=21).

The review did not see the scans: on 30 December 2026 the archive's site did not resolve and the Internet Archive refused requests.

## Key

Subtract 018675 and 057681 in turn, whole numbers modulo 1,000,000, starting again with the first in each passage. The
remainder is three cells of a square of five rows (0-4) and six columns (0-5), row figure first. `key.json` has the
square. 28 cells have a letter; 32 did not turn up and is probably ж. In B1 the second additive is used twice running at
groups 10 and 11. `python decode.py` writes `decryption.txt`.

Bryce Adams found the additives and the square from the figures alone, by a search with a Russian letter model.

## Control

The review (30 December 2026) decoded every group again and got the same letters; 386 of 405 cells hold a letter. The
contributor's script was read and run with 2,000 trials: with random additives 29% of the cells are valid on average, and
no trial came near; no shuffled square came near the real one. Long words come out whole: командарм, первую бригаду,
Черного моря, Хлебная пристань, разъезды, с частями, получение. The Polkowy square is not explained by the bureau's
keyword rule for pairs 01-29; how it was made is not known.

## Transcription doubts

- Groups 9 of B1 (37070.), a five-figure group (05899) and 36.790: a figure lost in the reception.

## Remaining gaps

- 33 words with wrong or lost figures - blocker: workable. The two copies come from one reception; another station's
  copy should be looked for.
- The place after "south-west" and the name of the lake - blocker: workable. To be compared with a map of the coast.

## Escalation

- [x] siblings - both copies compared by the contributor; other files of I.301.8 not searched for this order.
- [x] clear-pages - no gloss on the sheets (contributor).
- [x] known-keys - no table held here has this square.
- [ ] print - Soviet printed documents on the 6th Army in November 1920 were not searched.
- [x] key-rebuild - the square was rebuilt from the figures.
- [ ] retry - the damaged groups should be looked at again on the scan.

## Credit

Bryce Adams, with Antigravity / Gemini (issue #5429; text CC BY 4.0, scripts MIT): transcription, key, reading and
translation. No person has checked the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.664/3, p. 21, 17 November 1920](https://www.ww1ciphers.com/m/2916) (his count: 134 of 149 (deciphered)). 85% of his words stand without brackets; our key on our transcription gives 42% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/3, p. 21, 17 November 1920](https://www.ww1ciphers.com/m/2916). 85% of the words of his text stand without brackets. Our own key on our own transcription gives 42% letter for letter. State kept: no more sure words than ours.

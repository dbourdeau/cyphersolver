# Lev Karakhan to Viktor Kopp, SALAMBO radiogram no. 3810, 28 November 1920: the publisher Grzhebin called to Moscow

Status: in progress. Read in part: 18 of 46 words stand whole as received (39.1%); the letters have not been compared with the scan.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Central Military Archive, Warsaw (CAW-WBH), Polish High Command Division II, I.301.8.660, part 5, PDF pp. 76-77 (Toruń
file 3025). Catalogue 6673, Moscow to Berlin, closing group 50363.
[Page images](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=76)

- `ciphertext.txt`: the 349 letters as received, transcribed by minimumnz with an AI model from the page images.
- `ciphertext_placed.txt`: the same letters in the 363 cells of the message, a full stop for each of the 15 lost
  letters. The places of the losses are fitted, not seen. The last received letter, k, has no cell.

A special commission of the Party's Central Committee calls the publisher Zinovy Grzhebin to Moscow; a second
paragraph, in German, is for Clara Zetkin about a delegate to a women's conference.

## Key

One columnar transposition, 26 columns, 363 letters; the last three figures of the indicator give the length and the
first two the key number (50). The order is in `key.json`. It is the order of `kopp1920no627` (indicator 50999),
unchanged; `kopp1920ind50437` has it too. `python decode.py` applies it, checks all files and prints the counts.

## Controls

- Contributor: the received letters read with this order share 314 letters, in order, with the text; the best of 200
  random orders gives 189. The text was read with that order, so this favours it. Losses fitted on rows 1-7 only: rows
  8-14 then score -0.073, against -1.167 for the best of 40 random orders.
- Review (25-26 December 2026): the order is the one in `kopp1920no627/key.json`; the grid gives back 348 of the 349
  received letters, and the last one has no cell; 312 of the 348 agree with the text; the longest common run with gaps is 314, against
  189 for the best of 100 random orders. The rows 8-14 test was not repeated.

## Reading

`reading.tsv` has every word with its received letters; `reading_grid.txt` is the author's grid with every restored
letter in brackets (312 cells from the wire, 15 lost, 36 different). `reading.md` and `translation.md` give the
sentences. The review first counted 17 whole words, with "zk rkp" taken as one; as two words, "zk" counts: 18 of 46.

It comes five days before `kopp1920no643` (catalogue 11179), in which, the contributor notes, Grzhebin asks Lunacharsky for
a visa. The commission on Grzhebin's contracts is known from print; the contributor found no earlier reading of this
telegram. Printed Politburo papers and Lenin's collected works were not searched.

## Remaining gaps

- 28 words with a letter lost or changed, 51 cells - blocker: workable. Each has to be looked at on the scan.
- The sentence about Lunacharsky, and "Iakubovich", "Edda", "ZK RKP" - blocker: workable. A second reception of this wire would settle them; not searched for.

## Escalation

- [x] siblings - same order as `kopp1920no627` and `kopp1920ind50437`.
- [ ] clear-pages - the neighbouring pages were not looked at for a clear copy.
- [x] known-keys - see siblings.
- [ ] print - Politburo papers and Lenin's works not searched.
- [x] key-rebuild - not needed: the order is held and fits unchanged.
- [ ] retry - letters not compared with the scan.

## Credit

minimumnz, with Claude Opus 5.6: match of the key, transcription, reading and translation (issue #4049, 25-26 December
2026, CC BY 4.0). Andrew Beling, with AI agents: the column order (`kopp1920no627`). Daniel Bourdeau and Cyphersolver:
catalogue entry. The radio operators of Division II made the intercept. The scans belong to the archive and are not
licensed with this folder.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Moscow to Kopp, Berlin, 29 November 1920](https://www.ww1ciphers.com/m/2723). 26% of the words of his text stand without brackets. Our own key on our own transcription gives 24% letter for letter. State kept.

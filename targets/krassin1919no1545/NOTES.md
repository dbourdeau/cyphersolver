# Moscow (PTG) to Krassin at Yourieff (Tartu), dispatch 1545 of 12 December 1919: the crossing of the Narova, and Lenin calls Krassin back (catalogue 8529)

Status: in progress. Key recovered (21-column order); decoded, not read: 38 of 64 words as received (59.4%, under the 60% floor), 26 restored. Submitted by Lance Skarada with Antigravity (Gemini), issue #4637; no person has checked the reading.

[Transcription notes](transcription.md) · [groups as received](received.txt) · [aligned tape](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [Russian](reading.md) · [English](translation.md)

## The document

Catalogue 8529. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.665, part 1, [PDF pp. 99-100](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=99): PTG via Reval to Krassin at the Russian delegation, Yourieff (Tartu), series 25, dispatch 1545 of 12 December 1919, relayed from Minsk on 14 December; closing `11441 mir` (21 × 21).

## Key

`key.json`. Single columnar transposition, width 21, a full square. Order (plaintext column sent in readout position k): `18 2 7 11 4 8 13 15 19 5 16 6 10 0 9 20 14 17 3 12 1`. It differs from the 21-column order of mir1919no159 (Brice Dudout) and from every width-21 list in the repository's JSON files (review, 28 Dec 2026). `python decode.py` writes `decryption.txt` and counts `reading.tsv`.

## How it was found, and controls

Contributor: a C++ annealer over widths 16-27 on the transcription, scored with a Russian four-gram model: -2.93 a letter at width 21 against -4.00 to -4.36 at all other widths; 0 of 2,000 random orders, 0 of 500 shuffled tapes, 0 of 210 swaps as high (z about +13.8). Brice Dudout applied the order and alignment with an independent script and got the issue's 21 rows. The review built the grid again from the received groups. The random orders and the annealing were not repeated.

## Reading

On the Narova crossing during the Tartu talks: Soviet Russia does not encroach on Estonian territory and takes the Narova as the frontier river; until the Yudenich question and the move to a peace footing are settled, local operations are a strategic, not a diplomatic, question, decided by the situation that the Estonian and Yudenich offensives force on it. Lenin insists on Krassin's immediate return.

Counting rule as in kopp1920no745 (closing stop counted as a word; 10 x markers not counted). The contributor's "63/63" counted the restorations; by the contributor's own ledger 34 of 63 stood. On 29 December 2026 the contributor checked the restored places on the scan and corrected five letters; *vopros* and *zavisimosti* are now whole. With the lost letter of `ovtp` in the third place (`ov?tp`), *vtoroe* is whole too: 38 of 64. The place of the lost letter in the four short groups is chosen to fit: about eight counted words need one of these groups. An AI agent of the review compared the 89 groups with the scan and found no difference; the last letter of `eszur` is worn.

## Remaining gaps

- 26 restored words - blocker: workable; the wrong letters stand on the tape (checked on the scan), so another reception or a clear copy is needed; none has been looked for beyond this volume.
- Prior publication - blocker: workable; the contributor's check of Crossref and Zenodo timed out; *Dokumenty vneshnei politiki SSSR* II and the Lenin collections not checked (a Lenin line on Krassin's recall may be printed).

## Escalation

- [x] known-keys: compared with mir1919no159 and the repository's width-21 lists; no match.
- [ ] siblings: other PTG dispatches of 12-14 December to Tartu with indicator 11441 not searched.
- [ ] print: DVP II, Lenin's *Polnoe sobranie sochinenii* and *Biograficheskaia khronika* for 12 December 1919 not checked.
- [x] retry: letter-by-letter check of the restored places on pp. 99-100 (contributor, 29 December 2026); five letters corrected, three more words whole.

## Credit

Lance Skarada with Antigravity (Gemini): transcription, key, reading and translation (issue #4637, CC BY 4.0). Brice Dudout: replay. Daniel Bourdeau: catalogue 8529.

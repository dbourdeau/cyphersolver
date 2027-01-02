# Berlin to Moscow, SALAMBO radiograms 594 and 686 (27 November and 8 December 1920): one key (catalogue 11182 and 6632)

Status: in progress. Key recovered (SALAMBO key 86, width 19); 11182: decoded, not read, 10 of 18 words as received (55.6%), 8 corrected, 0 unread; 6632: decoded, not read, 16 of 44 words as received (36.4%), 28 corrected, 0 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4807; no person has checked the reading.

[Transcription notes](transcription.md) · ciphertext [11182](ciphertext_11182.txt), [6632](ciphertext_6632.txt) · [key](key.json) · [script](decode.py) · output of the key [11182](decryption_11182.txt), [6632](decryption_6632.txt) · words [11182](reading_11182.tsv), [6632](reading_6632.tsv) · [reading](reading.md) · [English](translation.md)

## The documents

Two radiograms of Kopp's Berlin series to Chicherin in the Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660:

- **11182**, no. 594 of 27 November 1920, part 1, [PDF p. 22](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=22) (lower), typed reception *berlin nr. 255 w. 44. 29. 11.*, *salambo wosem szest odin odin vosem stop* (86118), closing `66118 kopp ar ar`.
- **6632**, no. 686 of 8 December 1920, part 5, [PDF pp. 80-81](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=80) (ff. 640-641), Toruń 5074, Berlin relay 128, indicator 86283, closing `86283 kopp ar`. Its clear header says *povtoriaem nasch 594*, "we repeat our 594".

The Russian part of 686 is the text of 594, enciphered again at another length (283 against 118 letters) with the same key 86. One key, one folder.

## Key

`key.json`. Single columnar transposition, width 19; 118 = 19 × 6 + 4 and 283 = 19 × 14 + 17, the first columns are long. Sending slot of each column, from 0: `9 0 6 5 13 15 16 7 1 10 2 11 3 12 18 17 14 8 4`. `python decode.py` writes both outputs and recounts both ledgers. The order is in no key file of the repository (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a width sweep of 12-24 on the copy of 686 made without the key gave width 19 (17 columns with a Russian scorer, all 19 when the German half was scored as German). The same order, unchanged, gives the Russian sentence of 686 on the typed 594, which has its own length and its own garbles: the two texts check each other. Review: our own script gives both posted outputs letter for letter.

## Reading

594 and the first part of 686: "Tell Menzhinsky that Baumann, Meerovich and Knotman from Poland have been let through into Russia by us under the names Finger and Kofman." 686 goes on in German: to Zinoviev, copy to Bukharin, please wire whether you agree to my journey to the ECCI or to a Cheka discussion; signed Thomas.

Counting rule as in kopp1920no745. 11182: 10 of 18 words as received (55.6%), 8 corrected, 0 unread. 6632: 16 of 44 words as received (36.4%), 28 corrected, 0 unread. Where one copy has a slip the other often has the right letter (*menjinskomu*, *iz*, *polqshi* stand in 686; *knotman*, *nami*, *finger*, *kofman* in 594); the count does not merge them.

## Transcription doubts

- 686: the re-check with the key known changed 11 letters in 10 groups (listed in transcription.md). The review compared p. 81 with the scan: the breve that marks u (oroxū, moxlū, iūake) is on the sheet, and `noim` has four letters.
- 594: the review compared the typed lines with the scan; the seventh group is `feevq` (the issue has `feeve`); with q the key gives *polqshi*. The opening indicator is 86118 and the close 66118.

## Remaining gaps

- Corrected words of both texts - blocker: workable; most are one letter (h for ch, o for a); a blind re-reading of 686 on the scan; 594 is typed, its slips are the operator's.
- EKKI and CEKA in the German part of 686 - blocker: workable; read as euc and ceko; the reading 'zu EKKI bzw. CEKA Besprechung' is the contributor's.
- Who are Finger and Kofman, and Thomas - blocker: workable; thomas as Jakob Reich (Comintern West European Secretariat) is the contributor's identification, not checked.

## Escalation

- [x] siblings: 686 repeats 594 with the same key; both are read with it.
- [x] known-keys: compared with the repository's key files; no match.
- [x] key-rebuild: ciphertext-only fit at width 19 on 686 (contributor).
- [ ] print: the persons (Baumann, Meerovich, Knotman; Thomas) not searched in the Comintern literature.
- [ ] retry: blind re-reading of the corrected places of 686 on the scan.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, SALAMBO key 86, width 19, reading and translation (issue #4807, CC BY 4.0). Daniel Bourdeau: catalogue 11182 and 6632.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 27 November 1920](https://www.ww1ciphers.com/m/2622). 56% of the words of his text stand without brackets. Our own key on our own transcription gives 44% letter for letter. State kept: no more sure words than ours.
- [Viktor Kopp, Berlin, to Georgy Chicherin, Moscow, 8 December 1920](https://www.ww1ciphers.com/m/15623). 26% of the words of his text stand without brackets. Our own key on our own transcription gives 21% letter for letter. State kept.

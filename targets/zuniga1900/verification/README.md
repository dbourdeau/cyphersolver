# Checks

These checks cover three keys: Zúñiga (this folder), Pineda ([torres1900](../../torres1900/NOTES.md)) and García ([garcia1900](../../garcia1900/NOTES.md)). They were frozen and measured together, in one folder then named `limantour1900`.

All times are local (CET), 23 December 2026. Files in `frozen/` are as they were when hashed; notes in them are in French.

**Copies.** Cipher and period clear were each copied twice from the images by agents that did not see each other's copy. The second copyist of the cipher could see the period glosses on the sheets, but no key and no reading. Cipher: about 3,000 groups, about 20 disagreements, all seen again on the image. Period clear: about 1,490 words, two disagreements of substance (*tomaron* or *tornaron* in 15107, *Momet* or *Monet* in 15119). `frozen/copieA`, `frozen/copieB`, `frozen/final/chiffre.txt`.

**Protocol.** `frozen/PROTOCOLE.md`, written 09:55:53. It lists what had been seen before. Keys and transcription frozen 10:31:04 (`frozen/GEL-SHA256.txt`; `shasum -a 256 -c` works in that folder). Measure run once, 10:31:11: `frozen/MESURE.txt`. The Spanish corpus it scores against is not in the repository.

| Test | Result | Best of 2,000 shuffled keys | Set in advance |
|---|---|---|---|
| García key on 15709, right groups | 56 of 57, 0.982 | 0.474 | pass |
| Zúñiga, one telegram left out | 2,040 of 2,209, 0.923 | 0.021 | no threshold |
| Pineda, one telegram left out | 88 of 95, 0.926 | 0.105 | no threshold |
| 15989, letter triples | -6.333 | -6.625 | pass |
| 15106, letter triples | -7.611 | -7.489 (3 above) | **fail** |
| 15125, letter triples | -7.512 | -7.405 (1 above) | **fail** |
| 15993, letter triples | -7.334 | -6.731 (178 above) | **fail** |

The protocol also planned passages without gloss in 15119 and 15123. There are practically none, so they were not used.

**After the test, scores known.** The period clears 15990 and 15994 were opened. All the groups of 15989 and 15993 that the frozen key covers agree with them.

**Second reading.** Another agent of the same model divided the output of the frozen key into words (`second_reader_sheet.txt`, `second_reader.txt`). It had not seen our reading or the images. It had been told the setting (Guerrero, an inquiry at Copalillo and Oxtutla) and that a Rosendo might occur, so it is not independent on that name. It finds the same 119 clean words. It leaves 9, 14 and the opening of 15125 unread. It reads the end of 15106 as {informe}; we leave it open.

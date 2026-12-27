# Johan Wolfsen to Gaspar Fagel, Stockholm, 31 December 1673 / 10 January 1674

Status: read. 30 of 32 cipher words as the key gives them; the other two are slips of the writer.
Key state: recovered for the letters used, one number for each letter. k, q and z do not occur; x is uncertain.

Nationaal Archief, The Hague, NL-HaNA 3.01.18 (Fagel) [inv. 365](https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/365), scan 80, right page; signature on scan 81. Not in the catalogue. The scan is linked, not copied.

[Numbers](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](texts/scan80_decryption.txt) · [Dutch](texts/scan80_reading.md) · [English](texts/scan80_translation.md)

**The text was already known in clear.** The States General's register of incoming secret letters has the whole letter (1.01.02 inv. 11672, scans 45-46, received 30 January 1674). Brice Dudout found it after the key had been recovered from the numbers alone. The key itself is not on the page.

## What it says

Wolfsen, secretary of the Dutch embassy in Sweden, warns Fagel about the Swedish envoy Pehr Sparre: he leans towards the French party and may even use threats, without orders, to bring about an armistice. The proposal should be asked for in writing.

## Key

| a | b | c | d | e | f | g | h | i | l | m | n | o | p | r | s | t | u/v | w | x | y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | 2 | 23 | 22 | 21 | 20 | 32 | 31 | 30 | 28 | 27 | 26 | 9 | 10 | 12 | 14 | 13 | 15 | 16 | 17? | 18 |

33 stands at the head of three of the four passages. It names the table, as 36, 43, 44 and 76 do in the letters of [wolfsen1673](../wolfsen1673/NOTES.md), which have other tables and a decipherment of the time. Words are not divided.

## How it was found

Gustav Fagerlind, working with Claude, used simulated annealing over the substitution, scored with Dutch five-letter groups from transcribed archival text of the 17th century. Eight of ten runs reached the same key. Three readings were corrected by hand against the image.

## What was checked

- The maintainers' review compared all 162 numbers with the image. Three were wrong in the first copy; the contributor corrected them on 25 December 2026.
- Brice Dudout compared the reading with the register: it is confirmed, with *hebben* and *evenwel*. The contributor then looked at the register too. The review did not open it.
- Nithin Nagarajan, with Claude, made a blind second copy of all 162 numbers and a separate transcription of the register entry (issue #4323, 26 December 2026). All 162 agree, with one digit shape named in two ways (18 and 28 here, 19 and 29 in the blind copy); number 24 of the first passage, first read as 12, was looked at again and is 22. Every cipher word agrees with the register, apart from the two slips. The clear text before the second passage is *nodigh oordeelt*, not *nodigh geoordeelt*; the maintainers' review saw both places on the scan. The foot of scan 81 names the recipient, *De Heere Raedt-Pensionaris Fagel*. The register entry is headed *aenden Griffier*, so it was probably copied from a parallel letter.

## Another short passage, scan 68

Wolfsen's letter of 10/20 December 1673 (signed on scan 69) has one passage in the same table, cut by the binding: 33 22 21 2[?] 31 21 21 12 21 12 18 17 23 24 26 23 21 28 24 21 [?], "de. heere ryxcancelae.". The register has "den Heere Rijcx Cancelier" (inv. 11672, scans 6-7). It is not counted here.

## Transcription doubts

- passage 2, 32 where 31 (h) is meant in *hebben* - read: 32; checked: image, decode (*gebben*), clear copy; slip of the writer.
- passage 2, a surplus 14 (s) in *evenwel* - read: 14 16; checked: image, decode (*evenswel*), clear copy; slip of the writer.
- scan 68, fourth number, cut or unclear - read: 2[?]; checked: image (by the contributor), decode; n (26) is wanted.

## Remaining gaps

None in the letter of scan 80. In scan 68 the end of the passage is lost in the binding.

## Prior work

No earlier solution was found in this repository. Printed editions of Fagel's letters were not searched.

## Provenance and licence

Transcription, key, reading and translation: Gustav Fagerlind with Claude, issue #3243, CC BY 4.0 (stated on 25 December 2026). Clear copies and dates: Brice Dudout.

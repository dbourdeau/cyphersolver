# Two cipher telegrams of Ukrainian Communist agents to Moscow, September and November 1919 (catalogue 13094)

Status: read in part. 22 of 32 cipher words come straight from the key (68.8%). The holes are wrong or broken numbers in the received telegrams.

## Documents

Central State Archive of Public Organisations of Ukraine (TsDAHOU), Kyiv, fond 1, opys 18:

- spr. 37, f. 12: Sapozhnikov to the Central Committee of the Communist Party of Ukraine, no. 2803, the 29th at 13:20. 44 numbers. [Viewer](https://e.tsdahou.archives.gov.ua/file-viewer/23786), image 18.
- spr. 38, f. 26: Chernyavsky, agent 137, to the same, 5 November 1919. 144 groups. [Viewer](https://e.tsdahou.archives.gov.ua/file-viewer/23787), image 49.

The review compared the numbers with the archive’s online scan: all agree. The month of the first telegram, September, is inferred and is not on the sheet as far as it can be read. The tape gives the day, 29; the pencil note of reception gives a faint 9 after the printed 191 (1919); the text speaks of 21 August as past; and the leaves around it in spr. 37 run from 22 September to 13 October (ff. 4-9: 22 September to 3 October, ff. 10-11: 4 October, f. 14: 13 October). The contributor of issue #4773 first read the month in the pencil note and withdrew this on 2026-12-29. The other contributor found no month. The dates of the other leaves were not compared by the review.

## Key

Two figures for a letter, with several numbers for the common letters. 08 is the space, 07 the comma, 92 the full stop. Sapozhnikov's letter of 13 October 1919 (spr. 37, f. 14) uses the same cipher and has a pencil decipherment on its back. It gives 48 of the 75 numbers. The other 27 come from the sense of the two telegrams (`key.tsv`, column `from`). This project found the key on 21 December 2026 and drafted most of both texts (`research/hunt_2026-12-21/velikie/held.json`).

## Reading

- f. 12: 7 of 8 words, read by the floor for short texts. The name ends in *ы*; the *й* is added.
- f. 26: 15 of 24 words. *при* was sent twice, the second time broken.
- **Division numbers.** Both contributors take the 46th and the 57th from Chernyavsky's own letters in the same file (f. 23 to 25) and from the reply on f. 28. They are not deciphered and stay in brackets.
- The two copies differ in three values, not in the numbers: 03 (ы here, open in #4778), 65 (п here, и there) and 67 (й here, и there). 65 and 67 occur once each, next to broken numbers.
- *полот. манд.*: a mandate on linen (*полотняный мандат*), by both contributors. Issue #4773 finds a courier Lvov in the same file (f. 24 and 29); whether he is meant here is open.

`python decode.py` writes `decryption.txt` and counts the words. A number in braces has no value in the key.

## Remaining gaps

- the two division numbers of f. 26 (“A5 55” and “3 0-65”) - blocker: no-key-material; broken in the received telegram; no figures occur in the key letter. Letters in the same file name the 46th and the 57th
- wrong numbers in f. 26: 13, 637,01, 100, 59, 93, 701,20, 38, 8 - blocker: no-key-material; telegraph slips; only the received copy is known
- the end of the name Сотворенны[й] in f. 12 - blocker: open-codes; 03 occurs once; one contributor reads ы, the other leaves it open

## Escalation

- [x] siblings - both files looked through by the contributor (136 images); no other cipher telegram
- [x] clear-pages - the letters near the telegrams name the divisions
- [x] known-keys - the pencil decipherment of f. 14v
- [x] print - web searches by the finder and by a contributor found no print
- [x] key-rebuild - every whole number has a value except 55
- [x] retry - the broken groups were looked at again at 4 to 8 times size by the contributor

## Credit

Vincent Johansson, with Google Gemini (issue #4773, MIT licence): transcription, text, key values. Tarruck Wheeler, with Claude (issue #4778, CC BY 4.0): a separate copy and text, sent 13 seconds later. This project: find, key and draft of 21 December 2026. No person has checked the reading. The scans are not licensed with this folder.

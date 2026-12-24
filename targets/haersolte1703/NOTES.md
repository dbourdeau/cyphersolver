# Van Haersolte to Anthonie Heinsius, Warsaw, 11 August and 30 March 1703

Status: read in part. 1 of 8 cipher words is given by the key alone (12.5%); six more are chosen or corrected by sense, one is open.
Key state: recovered. His key survives in The Hague.

Catalogue 11837. Key found and passages read by Tarruck Wheeler with Claude Opus 5.6 (issue #3539, 24 Dec 2026, 13:18 UTC).

Nationaal Archief, The Hague, 3.01.19 (Heinsius), inv. 841, printed in Briefwisseling Heinsius [2 no. 1017](https://resources.huygens.knaw.nl/retroboeken/heinsius/#source=2&page=405&view=imagePane) and no. 341. The numbers come from the print; the letters are not scanned.

## What it says

August: the Polish side will not give an assurance about its safety in its own name. It fears that the King of Sweden, once he has it in hand, could pass it to the Czar. March: nobody is more able to bring the King of Sweden round than one person, whose code is open.

## The key

Nationaal Archief, The Hague, 1.02.20 (Legation in Turkey), inv. 17, "Sleutels geheimschrift", scans [0102](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/17/file/NL-HaNA_1.02.20_17_0102) to [0107](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/17/file/NL-HaNA_1.02.20_17_0107), "Cijffer om met den Hr. van Haersolten te corresponderen". Plain numbers are letters. Words stand in five lists that reuse the same numbers. A mark over the number says which list: double stroke, circumflex, small v, wavy line or two dots. **The edition does not print the marks**, so the sense has to choose. `key.tsv` has the letters used and all values of the four word codes. The maintainers' AI agent opened the six scans; every value agrees.

## Count

`python decode.py --check` reproduces. 11 August: *tselve* is given by the key; *com[un]iceren* has two corrected numbers; 178, 143, 180 and 144 are chosen by sense. 30 March: 178 is chosen, 198 is open. The catalogue said 22 numbers in August; there are 21.

## Transcription doubts

- 11 August, 17 in *comuniceren* - read: 17; checked: image (the print, copied twice by the contributor's AI model), decode; the key gives n where u is wanted.
- 11 August, the first 39 in *comuniceren* - read: 39; checked: image (the print, copied twice by the contributor's AI model), decode; the key gives c where n (34) is wanted.
- 30 March, 198 - read: 198; checked: image (the print, copied twice by the contributor's AI model), decode; 148 with the wavy line would be the Cardinal Primate. A guess, not used.

## Who read it before

The editor says that the key is not known. No Haersolte in the AI Decipherment Register (HCPortal copy); web searches found nothing.

## Remaining gaps

- The marks over 178, 143, 180 and 144, two letters of *comuniceren*, and 198 (blocker: needs-physical-access; one look at the letters in inv. 841 would settle them).

## Escalation

- [x] siblings: his letter of 1 July 1704 (inv. 918) was solved by d'Alonne; the edition gives the plain text and not the numbers.
- [x] clear-pages: the edition gives no plain text for these two letters; the letters themselves are not scanned.
- [x] known-keys: his own key found, inv. 17, scans 0102 to 0107.
- [x] print: the edition, the AI Decipherment Register and web searches; no reading.
- [n/a] key-rebuild: the key survives, so nothing has to be rebuilt.
- [x] retry: 198 looked up in all five lists; no person stands there.

Maintainer review, 24 Dec 2026: the site of the printed edition did not answer, so the numbers were not compared with the print by us.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3539. This does not cover the images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

# Van Haersolte to Anthonie Heinsius, Warsaw, 11 August and 30 March 1703

Status: read in part. 1 of 8 cipher words is given by the key alone (12.5%); six more are chosen or corrected by sense, one is open.
Key state: recovered. His key survives in The Hague.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Catalogue 11837. Key found and passages read by Tarruck Wheeler with Claude Opus 5.6 (issue #3539, 24 Dec 2026, 13:18 UTC).

Nationaal Archief, The Hague, 3.01.19 (Heinsius), inv. 841, printed in Briefwisseling Heinsius [2 no. 1017](https://resources.huygens.knaw.nl/retroboeken/heinsius/#source=2&page=405&view=imagePane) and no. 341. The numbers come from the print; the letters are not scanned.

## What it says

August: the Polish side will not give an assurance about its safety in its own name. It fears that the King of Sweden, once he has it in hand, could pass it to the Czar. March: nobody is more able to bring the King of Sweden round than one person, whose code is open.

## The key

Nationaal Archief, The Hague, 1.02.20 (Legation in Turkey), inv. 17, "Sleutels geheimschrift", scans [0102](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/17/file/NL-HaNA_1.02.20_17_0102) to [0107](https://www.nationaalarchief.nl/onderzoeken/archief/1.02.20/invnr/17/file/NL-HaNA_1.02.20_17_0107), "Cijffer om met den Hr. van Haersolten te corresponderen". Plain numbers are letters. Words stand in five lists that reuse the same numbers. A mark over the number says which list: double stroke, circumflex, small v, wavy line or two dots. **The edition does not print the marks**, so the sense has to choose. `key.tsv` has the letters used and all values of the four word codes. The maintainers' AI agent opened the six scans; every value agrees.

## Count

`python decode.py --check` reproduces. 11 August: *tselve* is given by the key; *com[un]iceren* has two corrected numbers; 178, 143, 180 and 144 are chosen by sense. 30 March: 178 is chosen, 198 is open. The catalogue said 22 numbers in August; there are 21.

## Second copy (issue #4080, 25 Dec 2026)

The 21 numbers of 11 August were copied again from the printed edition (vol. 2, p. 398) before this folder was opened: 21 of 21 agree, with 17 and 39 where *comuniceren* wants other numbers. Of the 33 rows of `key.tsv`, 17 stand on scans 0102 and 0107 (the 15 letters, and the two-dots values of 143 and 144). All 17 agree.

The same scans show that the 15 letter numbers are also numbers of words in the first list (1 *Abt*, 4 *Actie* ...), and seven of them in the list of states. The print shows no marks at all, so that 32 30 1 7 15 14 are letters (*tselve*) also rests on the sense.

Copy and check: Team CIARA, with Claude Opus 5.5. No person took part. The letter of 30 March and scans 0103 to 0106, with 178 and 180, were not in this check.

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

Maintainer review, 24 Dec 2026: the site of the printed edition did not answer, so the numbers were not compared with the print by us. Team CIARA compared those of 11 August on 25 December (issue #4080); those of 30 March are still not compared.

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3539. This does not cover the images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

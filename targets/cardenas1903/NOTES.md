# Bernardo Reyes to Governor Miguel Cárdenas, 9 May 1903

Status: read in part. 3 of 6 cipher words are sure (50%); the other three hold letters that rest on the sense.
Key state: partial, 13 letters.

Catalogue 11953. Key and reading by Tarruck Wheeler with Claude Opus 5.6 (issue #3566, 24 Dec 2026, 16:11 UTC).

CEHM-Carso, Mexico City, DLI-1.40.19958, one typed letterbook page ([scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/40/19958/DLI-1.40.19958.0001.jpg)). 26 numbers, 20 different.

## What it says

Reyes writes to the governor of Coahuila about the agents of La Unión Liberal in Parras. The one sentence in cipher wishes that Cárdenas could get hold of some letter of Pineda's. The contributor takes him to be Rosendo Pineda, a founder of that party; the letter gives no first name.

## The key

A letter owns a box of neighbouring numbers, any of which may stand for it (`key.tsv`). The typist left some letters in clear (*era*, *al*) and the word breaks. After *Ojalá pudiera Ud.* a verb must follow: *apoderarse de*.

Evidence from outside the text: [Key No. 11](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/24/4648/2/DLI.24.4648.2.0001.jpg) (DLI.24.4648.2), a printed form with the letters written in by hand, has the numbers in boxes: 1 2 3, 4, 5 6, 7, 8 9 10, 11 12 and so on. The letters differ from those here, but every letter of this key stays inside one printed box and no box holds two of them. The contributor saw the sheet after the key was done. We compared the two on the scan.

With 26 numbers the text is short. The contributor's search with 30,520 Spanish words left 223 sets of words, 220 of them beginning with *apoderarse* (contributor's report; the program was not rerun).

The key is not that of catalogue 11952 (targets/huerta1901), targets/reyes1902 or targets/escontria1902.

## Count

`python decode.py --check` reproduces `decryption.txt`. Sure: *apoderarse*, *de*, *de*. Holes: *carta* (6 and 63 stand once; *barca* or *harta* would also fit), *Pineda* (20 stands once), *alguna*. The issue counts *alguna* as sure and gives 4 of 6. We count it as a hole, because the numbers for g and u stand once and their digits are doubtful.

## Transcription doubts

- l1, 35 - read: 35; checked: image, decode; the first digit is worn, 55 is possible, but 55 is s in *apoderarse* and gives no word here.
- l1, 52 - read: 52; checked: image, decode; worn, 50 or 59 is possible; no other number in the letter tests it.
- l2, 45 - read: 45; checked: image, decode; 43 or 48 is possible, but 48 is p in *Pineda* and gives no word here. 45 shares a box with 44, which is n in *Pineda*.

The other 23 numbers agree with the scan and with the copy in the catalogue entry.

## Who read it before

No reading found. The archive's card says only *Mensaje en clave al final* (contributor's report). Not checked: Narváez 2019.

## Remaining gaps

- *alguna* (blocker: illegible; three worn digits at the edge of the page).
- *carta*, *Pineda* (blocker: too-short; their numbers stand once and no other text in this key is known).

## Escalation

- [n/a] siblings: no other text in this key is known; the letterbook was not searched page by page
- [x] clear-pages: one page, no decipherment on it
- [x] known-keys: the held keys of the same circle (reyes1886, reyes1890, reyes1902, escontria1902, escudero1891, and the new ones of berriozabal1896, huerta1901 and escudero1890) applied on 24 Dec 2026: none gives Spanish
- [x] print: nothing found on the web or in this repository; Narváez 2019 not seen
- [n/a] key-rebuild: the open numbers stand once
- [x] retry: the contributor's word search tried the open words; *alguna* and *carta* stay the best fit, not proven

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3566. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Bernardo Reyes to Miguel Cárdenas, 9 May 1903](https://www.ww1ciphers.com/m/3950) (his count: deciphered). 97% of his words stand without brackets; our key on our transcription gives 4% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (read in part).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Bernardo Reyes to Miguel Cárdenas, 9 May 1903](https://www.ww1ciphers.com/m/3950). 97% of the words of his text stand without brackets. Our own key on our own transcription gives 4% letter for letter. State kept.

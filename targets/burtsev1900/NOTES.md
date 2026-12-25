# The copyist's number puzzle in the Burtsev Apocalypse

Status: read in part. First name and patronymic are found (2 of 3 names, 66.7%); the surname is probable.
Key state: recovered. Letters count as Church Slavonic numerals.

Catalogue 3929. Solved by Tarruck Wheeler with Claude (issue #3587, 24 Dec 2026, 17:51 UTC).

Library of the Russian Academy of Sciences (BAN), 1.5.93 (Burtsev 21), f. 128v. Text from V. G. Podkovyrova (2005), [p. 89](https://arran.ru/images/nd/biblio/1/article5.pdf#page=87). The manuscript was not seen.

## What it says

The writer gives his first name, patronymic and surname by the number of letters, vowels and consonants and by the sum of their numerals. The answers are Самуилъ, Григорьевичъ and probably Спірідѡновъ: Samuil Grigorievich Spiridonov. A colophon can be copied with its text, so he may be the writer of an older model.

## The key

Each letter has its value as a Church Slavonic numeral (`key.tsv`); letters that are not numerals count as nothing. The Life of Patriarch Nikon hides its author's name in the same formula, and there the "great number" is the sum of the three others: 131 + 293 + 563 = 987 (Butskikh 2024, no. XVII.25).

## How sure

`python decode.py --check` reproduces the sums.

- **First name.** 679 with 7 letters. In the contributor's list of 20,793 first names seven fit, and only Самуилъ is common. In a list of 126 church names that we made ourselves, 12 have the right letters and only Самуилъ gives 679.
- **Patronymic.** 389 with 12 letters. Of 85 patronymics that we formed from the same list only Григорьевичъ fits. In the contributor's list of 28,534, 29 fit, and it is by far the most common.
- **Surname.** 1326 needs і twice and ѡ. In ordinary letters Спиридоновъ gives 592. Абросимцевъ and Христіянинъ also give 1326. It is a hole in the count.

The contributor's lists come from the russiannames package; those runs were not repeated in review.

**The total does not agree.** 679 + 389 + 1326 = 2394, but the prints have 7334. In Slavonic numerals that is ҂втчд against ҂зтлд. The contributor supposes a misreading of two letters. Only the page can settle it.

## Transcription doubts

- total, 7334 - read: 7334; checked: decode, transcription (no image is online); in all three prints according to the contributor, but not the sum of the parts.

## Who read it before

Butskikh lists the puzzle as not deciphered (2024, p. 368, contributor's report). Our web search found no solution. Not seen: the studies of the Kalikin workshop by Amosov (1992) and Bubnov (2001).

## Remaining gaps

- The surname, and the total of 7334 (blocker: needs-physical-access; f. 128v is not online).

## Escalation

- [x] siblings: the puzzle in the Life of Nikon shows the method
- [n/a] clear-pages: the manuscript is not online
- [x] known-keys: the Church Slavonic numerals; no other key is involved
- [x] print: Podkovyrova 2005 and 2016, Butskikh 2024 (contributor); no solution
- [n/a] key-rebuild: the values of the letters are fixed
- [x] retry: the contributor ran 212,015 surnames; 21 fit, and Спиридоновъ is by far the most common of them

## Provenance and licence

Licence: Tarruck Wheeler's transcription, key table, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3587. This does not cover the archive's images; none are in this folder. The work was made with Claude (Anthropic, Opus 5.6). No person has checked it.

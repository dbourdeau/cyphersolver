# Heemskerck and Hamel Bruyninx: report of the conference of 23 September 1673 with the imperial chancellor, Vienna

Nationaal Archief, NL-HaNA 3.01.18 (Fagel) inv. 274, views 0116 (right page) to 0119. Eight passages in numbers, 906 numbers in all, on six of the seven pages seen; the rest is in clear.

**Already known in clear; no solution is claimed.** Every passage was deciphered at the time, letter by letter above the numbers and again in the margin. New here: the transcription, the table, and the finding that it is almost the table 44 of [Wolfsen's letter](../NOTES.md) from Stockholm.

**Year.** The heading gives "23 sept^r^" and no year. The text fixes it: the treaty just signed in The Hague, Trier taken by the French, the congress at Cologne still sitting. That is 1673.

## The cipher: table 76

Each passage begins with 76, which the decipherment leaves without a letter. It stands there nine times (twice in passage 3, after clear words), five of them added above the line. As with 36, 44 and 43 we take it for the number that names the table. Then one number per letter:

| | a | b | c | d | e | f | g | h | i | k | l | m | n | o | p | r | s | t | u/v | w | y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | **5** | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 25 | 26 | 27 | 28 | 29 | 31 |
| 44 (Wolfsen, from `key.tsv`) | **10** | | 11 | 12 | 13 | | 15 | 16 | 17 | | | 20 | 21 | 22 | 23 | 25 | 26 | 27 | 28 | | |

The fifteen letters from c to v that both tables have share the same number. Only *a* differs. 24 and 30 fall where q and x would stand; they do not occur and are left open.

| code | gloss |
|---|---|
| 114 | Chur Maintz (Elector of Mainz) |
| 118 | Cheurf. van Beyeren (Elector of Bavaria) |
| 163 | Haer Ho: Mo: (the States General) |
| 268 | Vranckryck (France) |
| 464 | armee (army); in Wolfsen's table 44 the same word is 401 |

So envoys in Vienna and in Stockholm used nearly the same table in 1673, with another number for at least one word.

## The test

**Not a blind test.** The author of the [rule](verification/protocol_fr.md) had seen numbers and decipherment together on the whole pages and had recognised the values c to v before the rule was hashed (on our machine only). What is independent is the table: it was taken from another letter and published before (pull request #3357). It was applied as it stood, with nothing added.

| table | all numbers paired | numbers the table has | best of 200 shuffled (all numbers) |
|---|---|---|---|
| **44, Wolfsen** | 677 of 808 (0.838) | **677 of 688 (0.984)** | 0.317 |
| 36, Wolfsen | 0 of 808 | 0 of 408 | 0.183 |
| 43, Van Haren | 0 of 808 | 0 of 697 | 0.343 |
| `heemskerck1675` | 140 of 808 (0.173) | 140 of 808 | 0.347 |

The bar was 0.90 on the numbers the table has, and 0.30 above the best shuffled table on all numbers. Both are met. Of the 11 misses, 6 are 10 = b, the one real difference; 5 are slips. The other 120 numbers are letters that table 44 lacks (a = 5, l, y, w, k, f).

Twenty words were left out, as the rule says, because the decipherer wrote more or fewer letters than there are numbers (*die* over 12 17) or a figure is doubtful.

**Table 76 itself** is read off the pair: 803 of 808. That is a fit to a known text. The table from views 0116-0117 alone gives 408 of 409 on views 0118-0119.

## How it was copied

Two agents copied the numbers from strips in which the decipherment was masked; foot and head strokes of its letters remain visible at the edges. They agree on every figure but one; the image decided:

- G-07: 28 17 13 1**9** (*viel*), one copy has 17.
- G-02: 25 stands above the line after 16 (*heer*, written h r); one copy left it out and one read it with doubt.
- A1-04 and C1-06: a stroke before the 3 of 31 (*Ryk*), and a blotted 5; read 31 and 5.

Two other agents copied the decipherment. The pairing of numbers and letters, in [pairs.txt](verification/pairs.txt), was made by the directing agent, who knew the table. *ren* in G-12 was read *een* by one copyist; we took the first letter for a round r, as in *roepen*.

## Reading

215 cipher words, 205 spelled right by the numbers or glossed as a code (0.953). Ten holes, all slips of the cipher clerk that the decipherment corrects:

| line | numbers give | decipherment |
|---|---|---|
| B2-03/04 | fra·se | franse |
| C1-02/03 | overgkomen | overkomen (margin) |
| C1-03 | ede | ende |
| C1-03 | geslten | gesloten |
| C1-05 | mgelik | mogelik |
| C1-09 | i | in |
| C1-10 | knden | konde |
| E-03 | emplyeren | emploÿeren |
| G-09 | dar | daer |
| G-12 | meste | moste |

Three details:

- **C1-06, five struck-out numbers, not deciphered at the time:** 11 16 28 25 14 gives *churf*. The clerk had begun to write "Churfurst" after "the said", struck it out and wrote *hartog* (duke). The figures are read through the stroke.
- **G-09, 5 21 (*an*):** the decipherer first took it for the word code 521 and wrote "d'heer Lira"; in the margin he struck that out and put *aen*. So 521 may stand for Lira, the Spanish envoy in The Hague, in his code list. It is not in `key.tsv`.
- **B2-06:** the numbers have *konde*, the decipherer wrote *konnen*.

## What it says

The Emperor's chancellor wants the treaty of The Hague carried out with vigour, by a diversion into France or in the rear of the French. In cipher he adds: Saxon troops would hold in check the Elector of Bavaria and others who lean to France; the Duke of Lorraine cannot raise the troops he promised this year, so the Emperor means to take 1,600 Lorrainers into his own army; the clause that breaks off the talks at Cologne should have been left out, to avoid the odium; and the Dutch subsidy for May, 30,000 rixdollars, should go to the Elector of Mainz, to win him and with him the directorate of the Empire. On an armistice he gives no clear answer.

## Prior art, 23 December 2026

- **This repository:** the key was searched by its values, not by name, in every key file on main and on our local branches. Only `wolfsen1673` agrees. `heemskerck1675` and `heemskerck1676` (the same envoy) and `bruyninx1672` (pull request #3410, the same volume) are other ciphers, by their tables (only `heemskerck1675` was scored, above). No target, pull request or issue on this report. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` line 4075 is the inventory line of inv. 274-278. The notes of `heemskerck1675` say that every cipher passage seen in inv. 274 has its decipherment.
- **DECODE:** "Hocher" gives no record. "Heemskerck" and "Bruyninx" were searched for `heemskerck1675`: only a key of 1721.
- **Print:** two web searches for the conference found nothing. *Urkunden und Actenstücke*, vol. III, Dumont and the printed secret resolutions were not opened for this report.
- **Not searched:** a clear copy in the registers of the States General (1.01.02), Cryptiana, HCPortal.

## Not checked

- No person has checked the numbers, the decipherment or the translation.
- The clear text around the passages was copied by one reader; the rest of the report was read but not copied. It goes on after view 0119, which we did not open.
- Views before 0116 were not opened here, except the end of a letter of Bruyninx on the left page of 0116.

No image is copied here.

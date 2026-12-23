# dorffler1682 p301: Simon Dörffler to King Charles XI of Sweden, Kraków, 6 December 1682, images 301 right, 302 left and right, 303 left and 304 left (catalogue 1772)

**Status:** read in part with the known original key (`../key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0, and `../key_corrections.tsv`; `decode.py` reads them from the parent folder). With image 304 right (minimumnz, PR #1439) and `../p303/` (Andrew Aymeloglu, PR #1561) every cipher line of the despatch now has a transcription and a decode; the last page, image 305 left, has no cipher. **Already solved:** the Stockholm clerk's decipherment stands between the lines, and he had the key. What is new is the transcription, the count, and the text in print.

| | groups | words | as the key gives them | one digit off inside a word | holes |
|---|---|---|---|---|---|
| image 301 right | 216 | 58 | 49 | 3 | 6 |
| image 302 left | 96 | 37 | 29 | 0 | 8 |
| image 302 right | 322 | 114 | 110 (0.965) | 4 | 0 |
| image 303 left | 203 | 66 | 47 | 1 | 18 |
| image 304 left | 282 | 98 | 72 | 1 | 25 |
| **all** | **1119** | **373** | **307 (0.823)** | 9 | 57 |

The headline is the conservative one (a one-digit slip is a hole). With the nine slips it is 316 of 373 (0.847). No way of counting reaches the bar for the five pages together. Image 302 right, the only one that does not run into the binding, is over it by itself. The first group of image 304 left (*-fe*, the end of *Hofe*) belongs to the count of `../p303/`. *E. K. Mt.* (one group, 295) is one word here and three in `../p303/`, so the two shares are not strictly comparable. `work/segment.py` rebuilds `work/words.txt` from the transcription and prints the counts.

## Method

The test was written down and hashed before any transcription (`work/PREREG.md`, sha256 `bfbdad7f9b93bf728d70bda3e0f31b3935c665c343f84a4ed6301667ccccb194`): key frozen, images 302 right and 304 left held out, 200 controls with the key's values shuffled among values of the same length, bar 0.75 and 0.25 above the best control. Two readers, separate AI sessions with neither key nor repository, wrote the groups from crops: 1120 and 1119 groups, first readings different at 16 places, most of them stumps at the binding. A third, also without the key and without being shown the candidates, read the places where a whole digit was in question. The rules are in `work/DECISIONS.md`. The consensus was frozen (sha256 `56dfee0dd3a167d5b8e49f517231a7cae78b09f5b3ae4cdd8494a0ba83708ce3`) before the key was applied.

Likeness of the raw decode to the clerk's line as the second reader wrote it (`work/measure.py`):

| | key | best of 200 controls |
|---|---|---|
| images 302 right and 304 left (held out) | 0.935 | 0.265 |
| images 301 right, 302 left and 303 left | 0.918 | 0.239 |

This shows that the key fits, which was known; it is not a share of words read. The readers saw the clerk's line, which is on the same crops. The coordinating session had seen overviews of the pages and the key table before the test was written. One reader changed three first readings (302L-03, 302R-05, 302R-16) on a last look after writing out the clerk's line; the other reader has the same digits there. Mike German's rough transcription was opened only after the decode: it agrees at 1010 of the 1120 groups of the consensus. A fourth AI session then went through the reading, the clear passages, the translation and the count against the images; its corrections are in. No person has compared the transcription with the images.

## Holes and slips

- **The binding:** 52 of the 57 holes are words that run over or into it; 37 of them show a cut number or lie in it wholly, in the other 15 a number is missing at the line end. A person with the volume open could settle most of them.
- **The digits do not give the word:** *Ambassadeurs* (*ambassadus*), *schlüssen* (*sclussen*), *Regi* (*reli*, 103 for 88), *worden* (*woden*), *Sarnowski* (*sarnowki*).
- **Slips:** *nähere* (121 for 111), *modum* (40 for 80), *dehnen* (72 for 77), *mir* (33 for 32), *verbleiben* (107 for 102, which both readers give second), *allergnädigsten* (121 for 111), *seyn* (37 for 38; the clerk's word looks like *sehen*), *adhiberi* (42 for 43), *opera* (53 for 55; readers divided, see `work/DECISIONS.md`).
- **Counted as read:** *Ambassadur* (twice; so counted in `../p326/`), *Schwedn* (three times: the stem group 336 and *n*), *Frantzösen*, *meinnem*, *möcht*, *dehm*, *numehr*. With *Ambassadur* and *Schwedn* as holes 302 of 373 (0.810).
- **Clear words** of the main hand are loosely read and not counted. *Mh.* stands for an abbreviated address (perhaps *Mein hochgeehrter Herr*).

## What it says

These pages carry the first half of the despatch. Dörffler reports what the Imperial resident Zierowski has written to him about a secret alliance of the Emperor, Sweden and Poland, which he had so far kept back so as not to seem to exceed his orders. He then copies Zierowski's letter of 24 November from Lemberg. Zierowski does not want a Swedish ambassador sent: it would alarm the French and Brandenburg, who fear nothing more than this alliance. Let the treaty be made in secret first and the solemnities follow; one must not, as the Poles say, throw cudgels among the birds. On image 304 left Dörffler gives his own view: the many reports of such an alliance are spread on purpose from the court and from Danzig, and two of the King's closest ministers have been exaggerating the Swedish war preparations against Moscow. This leads to the conclusion on image 304 right, that the stir was raised by design.

## Sources and conditions

Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), images [301](https://sok.riksarkivet.se/bildvisning/R0003594_00301), [302](https://sok.riksarkivet.se/bildvisning/R0003594_00302), [303](https://sok.riksarkivet.se/bildvisning/R0003594_00303) and [304](https://sok.riksarkivet.se/bildvisning/R0003594_00304), Public Domain Mark; no scans committed. Prior print: two web searches (22 Dec 2026) found no edition; that is not conclusive.

## Contributor

Brice Dudout, with Claude agents (transcription passes, key application, count, reading and translation). Key: Mike German.

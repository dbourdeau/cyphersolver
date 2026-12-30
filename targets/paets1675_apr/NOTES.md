# paets1675_apr: Adriaen Paets, Madrid, 10 April 1675, with a postscript (register copy, States General)

Status: read in part by the strict key-alone count (states left to the maintainers). By the key alone: register copy 576 of 635 (90.7%), letter as Fagel received it 611 of 615 (99.3%), combined 1,187 of 1,250 (0.9496). Under the PR #4889 clear-copy/gloss rule: the States General clerk's interlinear words on Fagel's received copy mend all 4 slips of the received copy (**615 of 615, 1.000**; combined **1,191 of 1,250, 0.9528** with the register copy untouched) and confirm 55 of 59 figure-bearing holes of the register copy of the same letter (**631 of 635, 0.9937**, 4 omissions/variants kept open; combined **1,246 of 1,250, 0.9968**; see "Recount of 30 December 2026").
Key state: published (minimumnz; codes added by Craig Vander Galien), used unchanged. 221 is the Bishop of Osnabrück (*Bisschop van Osnabrugge*), from the clerk's decipherment on the received letter; 341 is a slip for 381.

The letter reads from end to end. What keeps it under the 95% bar is slips in the figures, by the encipherer or the copyist. Of the 59 holes, 54 are words with a wrong or missing figure, 2 have a figure that cannot be told, 2 are lost words and 1 is a code with a wrong figure. They stay holes here because the count is of what this copy's figures give.

## The letter as received (issue #3791)

Jacob Houtrouw (writing as Jake Tschakka), with Claude Opus 5.6, found on 24 December 2026 that the letter as received is in the Fagel folder: Nationaal Archief 3.01.18 inv. 385, scans 0158R-0166L, "Mijn Heer", signed "Madrid den 10 April 1675", with the postscript. A clerk of the time deciphered every cipher word between the lines. Scan 0164L, long cited here for the values of 380, 381 and 391, is a page of it.

The figures were enciphered afresh, so its slips are other slips: 615 cipher words, of which the key alone gives 611; four have one wrong figure (*se[v]ere*, *[f]laeuwlycc*, *geca[p]ituleerde*, *defensi[e]*). `received.py --check` recounts. The clerk's words are used for comparison, not for the count.

In 52 of the 60 holes the received letter has the word that was supplied here. The others:

| register | was | the received letter | sense |
|---|---|---|---|
| 0198L l. 36 | [...] | 396, *Oorlogh* (0160L) | the association of war |
| 0199L l. 38 | [d]en {den Keyser} | 136. 14,21. 194 (0162R) | to the King of Spain and the Emperor; 14,21 is *en*, and the 136 before it is missing in the register |
| 0199R l. 7 | aen [...] | *aen landt te setten* (0163L) | the fleet refused to put the troops ashore; no person is missing |
| 0199R l. 26 | [341] | 381, *Leger* (0163R) | the army there |
| 0200R l. 10 | [221] | 221, *Bisschop van Osnabrugge* (0165L) | the Bishop of Osnabrück |
| 0198L l. 8 | ingenereusi[t]eydt | *ingenereusheydt* (0159R) | the same |
| 0199L l. 39 | retourere[n] | *retourneren* (0162R) | the same |
| 0200R l. 46 | ar[m]aemen[t] | *armement* (0165R) | the same |

In the clear text the register has "en dat indien haere maj^t^. gepersuadeert is" (0200R line 17); the received letter has *mitsdien*, therefore, for "if".

The maintainers' review recomputed all 615 words from the key and looked at five places on the scans (396, 136 with 194, *aen landt te setten*, 381 and 221 with the clerk's words): they are as the issue says. The slip counts below are of the register copy only; that the received letter does not have its slips means that the copyist, or another enciphering, made them, not the text.

## How the cipher works
The States General gave their Madrid embassy this cipher in 1672. It has five number alphabets. Each is a run of 23 numbers in alphabetical order (one number for u and v, one for i and j; c also stands for k). A single figure says which alphabet follows: 6, 3, 5, 9 or 4. This letter uses three of them:

| figure | alphabet | numbers |
|---|---|---|
| 6 | A | a = 10, b = 11, c = 12 ... z = 32 |
| 3 | B | a = 32, b = 10, c = 11 ... z = 31 |
| 5 | C | a = 33, b = 34, c = 35 ... z = 55 |

Three-figure numbers stand for whole names or words: 255 is the States General ("Haer Ho: Mo:", Their High Mightinesses), 396 is *Oorlogh*, war.

One worked line, scan 0201 left, lines 9-10, checked on the image. The 3 calls alphabet B:

| numbers | 12 13 13 25 13 | 18 27 30 12 13 20 | 26 13 | 12 13 25 32 10 27 25 13 24 13 20 |
|---|---|---|---|---|
| letters | d e e s e | l u y d e n | t e | d e s a b u s e r e n |
| English | these | people | to | undeceive |

"How necessary it will be *to undeceive these people*."

The trap is that A and B share the numbers 10 to 32. In eight places a passage in A has 20 where 21 is meant, so that *hadden* comes out as *haddem*. In B, 20 is n: the encipherer may have used the wrong alphabet.

## The slips: do they mix up two alphabets?
The slips often give the right letter's number in the other alphabet. That would fit an encipherer mixing up A and B. But most of them are a few slips repeated, so the evidence is suggestive and does not decide between encipherer and copyist. `slip_test.py` lists the slips and makes the counts.

| | wrong figures | right letter's number in another alphabet | expected from random one-digit errors |
|---|---|---|---|
| this letter | 28 | 13 | 1.8 |
| `paets1673_1674`, three letters | 37 | 13 | 3.3 |

- **The slips repeat.** 8 of the 13 here are one slip, 20 for 21 (n in A); one of the eight, *ae[n]* on 0199 left, has an uncertain figure. 5 of the 13 in the other letters are 13 for 14 (e in A). A copyist who often misread one figure would leave such repeats too, so the counts in the table cannot be judged as if each slip were independent.
- **Each kind counted once.** A letter's numbers in A and B differ by one (except a), so the question is which way the off-by-one slips run. Over all four letters, 8 kinds run towards the other alphabet (e, n, r, d in A; n, e, y, c in B) and 3 away from it (n in A; t, e in B). Chance alone would do as well about once in nine times (one-sided sign test 0.11; one-sided Fisher test 0.18).
- Missing figures (36 here) cannot be tested this way.
- **The order of the alphabets.** The letter goes through them in turn, C, A, B, C, A, B ... In 11 of its 12 changes the next one in the order A, B, C, A follows; in `paets1675_mar` 9 of 11. The runs have no fixed length (55 to 446 numbers).
- **No rule for the slips.** We compared the slips with the same letters written correctly, for ten features: place in the line, the word and the page, the stop or clear text after them, the number before them, and the distance from the change of alphabet. Only "after e" stood out, and that is because most are the *n* of an *-en* ending. Nothing predicts a slip without looking at the sense, so no hole is counted as read on this ground.

## What was happening
In 1672 France attacked the Dutch Republic. Spain bound itself to the Dutch by the treaties of 30 August 1673 [1]. By 1675 the alliance was going badly. The campaign of 1674 had failed for want of one commander over the Prince of Orange, Souches and Monterey [2]; Messina had risen against Spain, and the Spanish fleet had sailed to Sicily instead of joining the Dutch plan [3].

On 18 February 1675 the States General told Paets, their envoy, to put a choice to Spain: arm for a vigorous campaign, or seek a speedy peace. He presented a memorial. The answer came only on 10 April [4], and this letter reports it.

It was received on 30 April, as the register's margin says. The same day the deputies for foreign affairs heard it, took no resolution on it, and decided only that no copies should be made of it [5].

[1] F.J.L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den Vrede van Nijmegen* (Utrecht 1892), p. 155. [2] The same, p. 167. [3] p. 179. [4] pp. 213-214. [5] p. 216, from the secret resolutions of 30 April 1675. Text: https://archive.org/details/denederlandschs00krgoog.

## What the letter says
- **The letter.** Paets has had no answer. He gathers that Madrid means to put its strength into winning back Messina, leave the Spanish Netherlands to the allies and above all to the Dutch, and sacrifice most of them to its own peace and to its fears for Sicily: they serve the crown only to keep the French busy, away from Spain and Italy. A Spaniard of rank had told him that if the ministers gave up their pensions for one year, an army could be raised and the war ended.
- **The armistice.** A man with access to the grandees hinted that Spain might agree to an armistice if France were bound not to help Messina. Paets thought France would refuse.
- **The Queen Regent's answer (postscript).** Spain entered the war to save the Dutch and has lost Burgundy (the county, Franche-Comté), Navagne and Argenteau by it. The Dutch ordered their fleet home without a word and sent another to the Indies. The Prince of Orange departed from what was agreed on the command. The Dutch do not pay the Emperor's subsidies. They must fit out more ships, against the French and to guard the galleons. If the Dutch do not keep to what was agreed, Spain will take its own way so as not to lose the Netherlands.
- **Paets's comment.** This is a mistaken reckoning. The Dutch paid equal subsidies and had more than 40,000 men and 60 capital ships; Spain fielded 8,000 men in the Netherlands and 8,000 in Catalonia. Burgundy was lost by "inexcusable nonchalance" and Messina by bad conduct. Spain must be bound to certain and defined efforts beyond the subsidies.

## Document
Nationaal Archief, The Hague, 1.01.02 (States General), inv. 11673, register of incoming letters, 1675. The letter begins at the foot of scan 0197 left ("Wel Edele Gestrenge Heer", margin "Ambr. Paets rec: 30: april 1675") and is signed on 0198 right, "Madrid den 10 april 1675 get: A: Paets". The postscript runs on to line 8 of 0201 right and is signed again. A letter of Mortaigne from Stockholm follows. No decipherment stands on these pages. Scans: https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/11673/file/NL-HaNA_1.01.02_11673_0197. No image is included here.

The register does not name the addressee. The salutation and "u' Ed: gest:" are for one person, not for the States General as a body; probably the Griffier, Hendrik Fagel, who had held that office since late 1672 (Krämer, p. 82 note) and to whom Paets also wrote.

The same letter as received by Fagel, enciphered separately, is in 3.01.18 inv. 385, scans 0158R-0166L (above). It was missed until issue #3791.

## Who read it before
- **F.J.L. Krämer, 1892**, probably read the original: he preferred the originals to the registers where he could, and says that most carried a clerk's decipherment, which he corrected with a key he compiled himself (preface). We have not confirmed either point for this letter. He quotes and paraphrases this letter at pp. 191 and 213-217, dated 10 April. He printed neither the whole letter nor the key.
- **The clerks of the States General** usually wrote their decipherment on the original (Krämer, preface). It was not copied into this register. The one on the letter that Fagel received covers the whole text (found after the reading, issue #3791).
- **The key** was rebuilt from clerks' glosses and published here by minimumnz (`paets1673_feb` to `paets1675_jun`, 7-8 December 2026). Craig Vander Galien added nine code values (`paets1673_1674`, 12 December 2026); this letter uses three of them: 380, 381 and 391.
- We found no full text of this letter in print or online. Searched again on 22 December 2026 for the write-up: the HCPortal AI Decipherment Register (2,184 entries; Paets, inv. 11673), the project's copy of the DECODE record list (10,106 records; Paets, 1.01.02 inv. 11673) and the web: nothing.

## Checks
1. **Krämer's quotations as an outside test** (`kramer_1892.tsv`). He probably worked from the original, not from this register. His quotations cover 125 of our cipher words. 104 agree: 77 letter for letter, 16 but for spelling, and 11 codes with the values in `key.tsv`. At 10 more, where the register's figures fail, he prints the word we had supplied: *laeten, aen, uytvoeren, contemplatie, van* (twice), *herstelt, geruineert, notabel, visible*. 11 differ, nearly all in an ending (*wilde/wilden, souden/soude*); two are other words, *secerlycc* here and *saeckelyck* in Krämer, *precautioneren* here and *cautioneren* in Krämer. The figures had been transcribed, hashed and decoded before his book was fetched. The reading, with its supplied letters, was written after his pages had been seen, so we were not blind to him at those ten places. He also says that he repaired errors in the cipher, so he confirms the sense there, not the figures of the original.
2. **A second reader** transcribed the figures of 0197 right, 0200 left, 0201 left and 0201 right, and 27 strips of three lines from the other pages, with no sight of the first transcription, the key or any decode. On the four pages all 1,418 numbers agree (one stood as 12 in the first draft and was corrected to 13, on the enlarged image, before the transcription was hashed); on the strips 787 of 790, the three differences being two figures, both already counted as holes (`second_reading/`). The other lines of 0198, 0199 and 0200 right have one reader and the archive's machine transcription, which was compared number by number; every likely difference was settled on the image.
3. **Every slip was looked at on the image** and the figures are as recorded.
4. **Statistical validation** (`validation.tsv`, `docs/_validate.py`): reading -3.073 per letter, random keys -6.523, best key fitted to shuffled figures -4.317. Pass.
5. `replay.py` recounts words and holes and checks that the figures of the decryption table are those of the transcription; `docs/_replay.py` finds no unmarked difference.

No person has checked the images, the reading or the translation.

## What to know before relying on it
- **The first reader was not blind.** The transcription was made from the images, but by a reader who knew the key tables and had seen the archive's machine text, and so recognised words while copying. The second reading is there to offset this. Transcription and key were hashed before the decode was run (21 December 2026, 17:55 EST; transcription SHA-256 c42428ed14f5fc38ff06d6bfc0b8fd8f9eed8eea5dd202ca4198dc961305ded5, key as copied c5622b5da90d86ae4e542eb128562a0b9ca872a8fcff299c206fae35e846e36f). The transcription was not changed afterwards; the key got the value of 221 and a note on 341 on 25 December 2026.
- **The count is strict.** A word with any letter the figures do not give is a hole, as in `paets1673_1674`. 22 of the holes are one wrong digit in one number; the README rule that lets such slips count needs a surviving period key, and this key was rebuilt, so it was not used.
- **The clear text** has one reader and is not a critical text.
- Two phrases are written twice (0200 right to 0201 left, "te landt en"; 0201 left, "{oorlogh} vier mael meer hebben"). They are kept, and counted, as they stand.
- Two words are lost and marked [...]: 0198 left, "vanden societeyt van [...] tot op desen tijt", probably the code for war; and 0199 right, "volgens voorgaende beloften aen [...]", the person or state to whom the promises were made. There is no gap on the page at either place. They are counted as holes.
- *d[e] [v]ereyste* (0198 left) could also be divided *de [ve]reyste*, with one hole. The count takes the cautious one.
- 364 is given as "Coninck Sicilien" in the published key. Here it follows *het*, so the kingdom is meant, and the translation has "Kingdom of Sicily".

## The holes
Figures as written, the letters they give, and the reading. The last column marks slips of one digit.

| place | figures | give | reading | one digit |
|---|---|---|---|---|
| 0197R l. 5 | 51, 34, 48, 37, 39, 37, 44, 50, 40, 54, 36 | ubregenthyd | v[e]r[l]egenth[e]yd |  |
| 0197R l. 9 | 49, 54, 36, 44, 39, 37 | sydnge | s[o]d[a]n[i]ge |  |
| 0197R l. 11 | 48, 34, 51, 35, 50, 41, 37 | rbuctie | r[ed]uctie |  |
| 0197R l. 31 | 10, 23, 23, 10, 25, 14, 21, 27, 13 | apparentd | apparent[e] | 13 for 14 |
| 0197R l. 44 | 21, 10, 11, 28, 14, 25, 26, 12, 17, 10, 13 | nabuerschad | nabuerscha[p] | 13 for 23 |
| 0198L l. 1 | 13 | d | d[e] |  |
| 0198L l. 1 | 14, 25, 14, 31, 26, 27, 14 | ereyste | [v]ereyste |  |
| 0198L l. 8 | 17, 20, 15, 13, 20, 13, 24, 13, 27, 25, 17, 13, 30, 12, 26 | ingenereusieydt | ingenereusi[t]eydt |  |
| 0198L l. 16 | 18, 32, 16, 13, 20 | lahen | la[t]en | 16 for 26 |
| 0198L l. 16 | 32, 18, 20 | aln | a[e]n | 18 for 13 |
| 0198L l. 20 | 27, 30, 26, 27, 13, 24, 13, 20 | uytueren | uytv[o]eren |  |
| 0198L l. 30 | 50, 33, 27, 42 | ta#l | ta[e]l | 27 for 37 |
| 0198L l. 30 | 55, 45, 37, 48, 37, 44 | zoeren | [v]oeren | 55 for 51 |
| 0198L l. 38 | 51, 37, 48, 52, 33, 34, 35, 40, 50, 37, 44 | uerwabchten | verwa[c]hten |  |
| 0198L l. 39 | 49, 45, 36, 37 | sode | so[u]de |  |
| 0198R l. 10 | 28, 10, 20 | uam | va[n] | 20 for 21 |
| 0198R l. 26 | 13, 25, 10, 21, 26, 12, 17, 14, 21 | dranschen | [f]ranschen | 13 for 15 |
| 0199L l. 3 | 35, 45, 44, 50, 37, 43, 46, 33, 41, 37 | contempaie | contemp[l]a[t]ie |  |
| 0199L l. 8 | 51, 33 | ua | va[n] |  |
| 0199L l. 9 | 40, 37, 48, 50, 37, 42, 50 | hertelt | her[s]telt |  |
| 0199L l. 10 | 36, 37 | de | [d]e |  |
| 0199L l. 11 | 33, 51, 31, 44, 50, 33, 39, 37 | au#ntage | av[a]ntage | 31 for 33 |
| 0199L l. 18 | 34, 37, 48, 45, 48, 50, 37, 44 | berorten | bero[e]rten |  |
| 0199L l. 19 | 41, 48, 48, 46, 33, 48, 33, 34, 42, 37 | irrparable | irr[e]parable |  |
| 0199L l. 37 | 10, 14, 20 | aem | ae[n] | 20 for 21 |
| 0199L l. 38 | 14, 21 | en | [d]en |  |
| 0199L l. 39 | 25, 14, 27, 22, 28, 25, 14, 25, 14, 20 | retourerem | retourere[n] | 20 for 21 |
| 0199L l. 42 | 29, 18, 14, 13, 27 | wiedt | wie[r]dt |  |
| 0199L l. 42 | 11, 14, 25, 22, 14, 25, 27, 14, 20 | beroertem | beroerte[n] | 20 for 21 |
| 0199R l. 1 | 17, 10, 13, 13, 14, 20 | haddem | hadde[n] | 20 for 21 |
| 0199R l. 6 | 12, 10, 18, 19, 22, 16, 21, 14 | cailogne | ca[ta]logne |  |
| 0199R l. 11 | 28, 14, 25, 20, 18, 21, 13, 14, 25, 14, 20 | uerminderem | vermindere[n] | 20 for 21 |
| 0199R l. 12 | 16, 14, 29, 10, 23, 14, 20, 27 | gewapemt | gewape[n]t | 20 for 21 |
| 0199R l. 26 | 341 | - | [341] |  |
| 0199R l. 36 | 10, 19, 91, 14 | al#e | al[l]e |  |
| 0199R l. 45 | 17, 20, 14, 32, 26, 13, 24, 30, 13 | infaterye | infa[n]terye |  |
| 0200L l. 1 | 12, 13, 19, 22, 17, 21, 15, 13 | dempioge | dempi[n]ge | 21 for 20 |
| 0200L l. 25 | 15, 24, 27, 17, 20, 13, 13, 24, 26 | gruineert | g[e]ruineert |  |
| 0200L l. 34 | 15, 13, 11, 32, 22, 26, 27, 18, 13, 13, 24, 12, 13 | gecaptuleerde | gecap[i]tuleerde |  |
| 0200L l. 35 | 13, 26 | et | [h]et |  |
| 0200L l. 35 | 11, 21, 29, 19, 20, 12, 13, 19, 13, 20, 26 | coxmndement | co[m]m[a]ndement |  |
| 0200L l. 42 | 10, 13, 26, 32, 18, 20, 15, 13 | betalnge | betal[i]nge |  |
| 0200L l. 43 | 13 | e | [a]e[n] |  |
| 0200R l. 9 | 51, 45, 45 | uoo | voo[r] |  |
| 0200R l. 19 | 35, 45, 44, 49, 41, 36, 37, 48, 34, 37, 42 | considerbel | consider[a]bel |  |
| 0200R l. 26 | 44, 33, 51, 33, 37 | nauae | nava[l]e |  |
| 0200R l. 28 | 44, 45, 50, 33, 84, 37, 42 | nota#el | nota[b]el | 84 for 34 |
| 0200R l. 29 | 14, 24, 28, 18, 23, 14, 25, 14, 20 | equiperem | equipere[n] | 20 for 21 |
| 0200R l. 38 | 27, 14, 16, 14, 21, 29, 22, 22, 24, 13, 18, 16, 14, 21 | tegenwooqdigen | tegenwoo[r]digen | 24 for 25 |
| 0200R l. 46 | 10, 25, 10, 14, 20, 14, 21 | araemen | ar[m]aemen[t] |  |
| 0201L l. 1 | 28, 14, 24, 15, 19, 10, 28, 14, 21 | ueqflauen | ve[r]flauen | 24 for 25 |
| 0201L l. 12 | 27, 17, 25, 17, 18, 13 | uisile | visi[b]le |  |
| 0201L l. 14 | 27, 32 | ua | va[n] |  |
| 0201L l. 25 | 25, 11, 16, 13, 22, 20 | schepn | schep[e]n |  |
| 0201L l. 28 | 32, 26, 32, 18, 21, 15, 20, 13 | atalogne | [c]atalogne |  |
| 0201L l. 34 | 24, 28, 10, 12, 14 | quace | qua[d]e | 12 for 13 |
| 0201L l. 42 | 11, 22, 18, 14, 21 | boien | bo[v]en | 18 for 28 |

*s[o]d[a]n[i]ge*, *v[e]r[l]egenth[e]yd* and *ar[m]aemen[t]* are the least certain; the sense supports them but the figures are badly garbled.

## Transcription doubts
- 36 (0199L line 10, *[d]e*) - read: 36; checked: image, decode, transcription; the first figure could be 5 and the second reader reads 56. Counted as a hole.
- 20 (0199L line 37, *ae[n]*) - read: 20; checked: image, decode, transcription; last number, in the gutter; the second reader reads 21. A hole either way we count it, since the figure cannot be told.
- 15 (0200L line 25, *g[e]ruineert*) - read: 15; checked: image, decode, transcription; a 5 written as a closed loop with a high bar, unlike this clerk's plain 4. The word is a hole anyway.
- 15 (0200R line 40, *defensie*) - read: 15; checked: image, decode; the same form of 5, beside a plain 14 in the same word. One reader only.
- 15 (0201L line 11, *overtuygen*) - read: 15; checked: image, decode, transcription; the same form of 5.
- 15 (0201L line 20, *gedaen*) - read: 15; checked: image, decode, transcription; the same form of 5.
- 15 (0201L line 29, *[c]atalogne*) - read: 15; checked: image, decode, transcription; the same form of 5. The word is a hole anyway.
- 13 (0200L line 12, *begeren*) - read: 13; checked: image, decode, transcription; last number but one, could be 12.
- 364 (0197R line 20) - read: 364; checked: image, decode, transcription; the first figure is blotted and could be 2. The key has no 264.
- 397 (0200R line 36) - read: 397; checked: image, decode, transcription; the last two figures are blotted; the archive's machine text has 398.

"Transcription" means the second reader's. If every doubt on a counted word went the other way, six more words would be holes (569 of 635, 89.6%).

## Recount of 30 December 2026 (PR #4889 rule)

Under Daniel Bourdeau's decision in PR #4889, a cipher word spoilt by a slip counts as read when a contemporary clear word is written over the cipher or stands in a clear copy of the same message. Every word in `clear_words_2026-12-30.tsv` is verified programmatically against `decryption_1675-04-10_received.tsv` (`recount.py --check`):

- **Letter as Fagel received it (`1675-04-10-received`, NA 3.01.18 inv. 385, scans 0158R–0166L):** the States General clerk deciphered every cipher word between the lines directly over the figures, mending all 4 single-figure slips (*se[v]ere* -> `severe`, *[f]laeuwlycc* -> `flaeuwlyck`, *geca[p]ituleerde* -> `gecapituleerde`, *defensi[e]* -> `defensie`) -> **615 of 615 (1.000)** (611 of 615, 0.9935, by the key alone).
- **Register copy (`1675-04-10`, NA 1.01.02 inv. 11673, scans 0197L–0201R):** this is a register copy of the same 10 April 1675 letter. The clerk's interlinear decipherment on the received copy confirms **55** of the 59 register holes (`631 of 635, 0.9937`). Four places are kept open conservatively: the two words with no cipher figures in the register (`0198L l. 36` *Oorlogh*, `0199R l. 7` *landt te setten*), `0199L l. 38` (`[d]en`, where the register omitted code `136`), and `0200L l. 35` (`co[m]m[a]ndement`, where the received clerk wrote `commanderen` over the key's `commandement`).

| Witness | Cipher words | By key alone | Received interlinear glosses only | + received clear copy for register |
|---|---:|---:|---:|---:|
| Register copy (`1675-04-10`) | 635 | 576 (0.9071) | 576 (0.9071) | **631 (0.9937)** (4 kept open) |
| Letter as received (`1675-04-10-received`) | 615 | 611 (0.9935) | **615 (1.0000)** | **615 (1.0000)** |
| **Combined** | **1,250** | **1,187 (0.9496)** | **1,191 (0.9528)** | **1,246 (0.9968)** |

No new image was opened; `replay.py`, `received.py --check`, `slip_test.py`, and `docs/_replay.py --check` continue to pass unchanged. `state`, `outcome.class`, and `reading_review` are left untouched for the maintainers. No person has checked this recount.

## Remaining gaps
Of the register copy; the letter as received settles the word at every one of them.

- 54 words with a wrong or missing figure - blocker: no-key-material; the figures are plain on the scan and wrong.
- 2 lost words (0198L line 36, 0199R line 7) - blocker: no-key-material; the register has no gap and no figures there. The received letter has *Oorlogh* and *landt te setten*.
- 2 words with an uncertain figure (0199L lines 10 and 37) - blocker: illegible; the figure cannot be told on the only scan of this copy.
- code 341 (0199R) - blocker: no-key-material; plain on the scan, a slip for 381, *Leger*.

Of the letter as received:

- 4 words with one wrong figure - blocker: no-key-material; the clerk's words mend them.

## Escalation
- [x] siblings: all eight `paets*` targets; their key and code values are used here. None glosses 221 or 341. The first pass missed the glossed copy of this same letter in inv. 385 (issue #3791).
- [x] siblings, other copies: the archive's machine-read text of 1.01.02, through the Open Archieven search, has a rare phrase of this letter on scan 0201 only. The Fagel folder, inv. 385, was said here to have no letter of this date among the entries read or catalogued; it has it on 0158R-0166L (issue #3791).
- [x] clear-pages: the machine text of scans 0177-0225 of inv. 11673 was searched for runs of figures. Apart from this letter only 0208 has any, one line of eight numbers in a letter of Mortaigne, not in this key as far as such a line can show. The other pages where the archive's search finds Paets's name (0011, 0038, 0116-0118, 0133-0134, 0179, 0186-0187, 0223, 0273, 0302, 0309, 0310) show none. These pages were searched as text, not looked at.
- [x] known-keys: this key gives Dutch throughout; no other is needed.
- [x] print: Krämer 1892, searched for every use of this letter.
- [x] key-rebuild: not needed; nothing in the text calls for another value.
- [x] retry: every hole looked at again on the enlarged scan.

## Credit
- minimumnz: the letter tables and most code values. Craig Vander Galien: nine code values, and the form of this target. F.J.L. Krämer: first modern reader, 1892. The clerks of 1673-75, whose glosses are the source of the key.
- Andrew Beling (ajbeling), with AI agents: transcription, reading, translation, comparison with Krämer.
- Jacob Houtrouw (TheLightningCount, writing as Jake Tschakka), with Claude Opus 5.6: the letter as received, its transcription with the clerk's decipherment, the comparison of every hole and the value of 221 (issue #3791, CC BY 4.0).

Tools: Claude Opus 5.6 (transcription, reading, translation, checks); a second agent of the same model for the blind second reading. Images: Nationaal Archief, The Hague.

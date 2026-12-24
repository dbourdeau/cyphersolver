# Vander Meer, envoy in Savoy, 1706, 1708 and 1710 (Nationaal Archief 1.01.02, inv. 4151, 11715 and 11718): key rebuilt from the clear text of the time

Status: **already solved at the time**: the registers have the clear text between the lines of both letters, and the resolution of 1706 has its minute in clear on the page before. New here are the transcription and a **partial key rebuilt from it**. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6). No person has checked the transcription or the key against the images.

## Documents

Three documents: a resolution of the States General written to the envoy (1706, added on 23 December 2026) and two letters from him.

Two letters of the envoy of the States General in Savoy, copied in the registers of incoming secret letters under the heading "Savoijen". The 1708 copy is signed "A. Vander Meer".

| Id | Place and date | Inventory, scans | Passages in cipher | Groups | Different |
|---|---|---|---|---|---|
| turin | Turin, 24 May 1710, received 14 June | 11718, 402-405 | T0-T9 | 361 | 179 |
| maurienne | camp at St-Jean-de-Maurienne, 28 July 1708, received 17 August | 11715, 510-511 | M1-M7 | 220 | 147 |
| resolution1706 | The Hague, 4 January 1706 | 4151, 17-18 (clear minute: 16) | R1-R2 | 418 | 202 |

`turin` (complete since 24 December 2026, see "The Turin letter read again") and `maurienne` are complete. The Turin letter is addressed to a "Wel Edele Gestrenge Heer", not to the States General themselves.

In 1710 he reports on an officer's proposal to stir up a rising in Dauphiné: an agent to go back to Geneva, money, arms and powder. In 1708 he gives the plan for the next days: Rhebinder's march over Mont Genèvre to invest Exilles. In 1706 the States General answer his letter of 4 November 1705: Colonel Cavalier is to go back to the Cévennes by unknown roads, and the envoy may furnish credit at Geneva for three or four hundred pistoles more, if England bears two thirds. Dutch texts and English translations are in `reading/`.

The clear text between the lines **runs ahead** of the figures: it is written in one go over the first rows, and the last rows of a passage are bare. So it does not say which group stands for which letters. That had to be worked out.

## System

294 different groups in the three documents (222 in the two letters as first read, 69 more in 1706, 3 more in the ends of the Turin letter).

- **1-200**: single letters with homophones (*e* has 16 groups), a few pairs (*oo*); no alphabetical order (4038 pairs in order, 4406 against, counted on the two letters).
- **from 205**: words in alphabetical order: 205 *aen*, 218 *aldaar*, 236 *ander*, 241 *armee*, 244 *artillerie*, 251 *betaalen*, 296 *daar*, 325 *deselve*, 351 *een*, 363 *ende*, 390 *generael*, 400 *haar*, 422 *het*, 440 *in*, 450 *is*, 470 *meer*, 499 *niet*.
- **barred numbers** (written `13^` here) carry the same alphabet on after *niet*: 7^ *of*, 13^ *om*, 17^ *onder*, 23^ *op*, 26^ *over*, 44^ *sal*, 49^ *sijn*, 56^ *soo*, 65^ *sullen*, 68^ *te*, 76^ *tot*, 84^ *van*, 122^ *wat*, 130^ *werden*.
- **barred numerals**: 142^ two, 143^ three, 144^ four, 168^ hundred; 141 is *een*, perhaps with the bar left out.
- **numbers with a circumflex**, also written `^`: names and titles: 117^ the Duke ("Syne Con. Hoogh."), 161^ *Turin*, 172^ *Dauphine*; in 1706 119^ the Duke (117^ in 1708), 157^ the people of the Cévennes, 173^ *Sevennes*, 177^ Mr Hill, 179^ Vander Meer. 294^ *Staet* and 407^ *Engelant* have a bar, not a circumflex.

The alphabetical order was **seen after** the values of 1710 had been set. In the words from 218, 1202 pairs are in order and 2 against (*dan* 295 before *daar* 296 and *daarin* 299); in the barred words, 382 against 1. It supports the values seen only once there. For the letter 1708 and for 1706 the agent knew of it. With 1706: from 205, 2368 pairs in order and 16 against; barred words 920 and 6 (forms of *ende*, *ten* before *tegen*, *soo* before *sonderlinge*). Six of the 16 come from 433, which the clear writes "haer Ho: Mo:"; its place fits *Hoog Mogende*.

## How the key was found

1. **1710.** A program (`verification/align.cpp`) cut the clear text into consecutive pieces, one per group, and looked for the cutting in which each group keeps one value. Eight starts. 46 repeated groups had the same value in at least six of the eight.
2. The same search on 200 copies with the groups shuffled inside each passage: real score -1347.3; the 200 copies from -1667.5 to -1593.3 (mean -1636.6, standard deviation 12.6), and at most 7 stable groups against 46.
3. The agent settled every group by hand from that cutting (`verification/alignment1710_frozen.txt`, 169 groups).
4. **1708.** That key was tried on the second letter, first on the HTR, then on the image; then the second letter was used to extend it.

### The key of 1710 on the letter of 1708

- **HTR, bar set before:** 151 of 168 letters (0.899) of the values the key gives are found in order in the clear text of 1708; the best of 200 keys with the values exchanged reaches 0.583, the mean 0.507. The bar was: above all 200, by 0.15 or more.
- **Image, afterwards:** the key covers 157 of the 220 groups, and 154 fit the clear text. The three others are 88 at M2.1, 119 at M4.24 and 364 (*ende* for *enden*).

So both letters use the same table. This was **not a blind test**: the agent had seen the 1708 page in HTR and noticed some agreements before writing the protocol, and set the values on the image while knowing the key. `verification/check_key.py <this folder> test` gives the first figures again.

### 1706: the published key on the resolution, then extended

The clear is not between the lines here: the minute on scan 16 has the whole resolution in clear, scans 17-18 the same text with two passages in cipher.

- **Key of 1708-1710, unchanged** (`verification/key_1708_1710_frozen.tsv`): it covers 316 of the 418 groups. 356 of 387 letters of its values are found in order in the clear text (0.920; R1 176 of 198, R2 180 of 189). Best of 200 keys with the values exchanged 0.499, mean 0.451. The bar was: above all 200, by 0.15 or more. `verification/check_1706.py <this folder>` gives the figures again. **Not blind:** the agent had read cipher, key and clear before writing the protocol.
- **Then every group was set against the clear** (`transcription/alignment_resolution1706.txt`): no group is left over; the differences are of spelling and wording (below).
- 69 groups are new. 30 values seen once before are now sure. 67^ is *te* and fits M5.2; 72^ is *tegen* but does not fit M2.6. **165 and 188 are corrected from d to t**: 1706 has t for them two and three times, and the letter of 1710 then spells *nootwendigheden* and *opstant*. The files in `decryption/` were made again with the new key.
- The wording differs: the cipher has *Geneven*, *voor welcke* and *tegen Staet* where the minute has *Geneve*, *dewelcke* and *tegen den Staet*.

### Departure from the protocol

The protocols (in French) were hashed locally before each run (`verification/SHA256-freeze.txt`), without an outside time stamp (for 1706: `verification/SHA256-freeze-1706.txt`, with the agent's working file names; the transcription hashed there also marks the ends of lines). The first version of the program lost part of the text on some shuffled copies (numbers too small for the machine), which gave them false high scores. 66 of those runs had been seen when this was found. The program was corrected, with a check that no text is lost, and everything was run again; the score of the real text did not change.

## Key

`key.tsv`: group, value, attestations, positions (passage.place), grade, note. It covers only the groups seen in these three documents.

| Grade | Groups | Meaning |
|---|---|---|
| sure | 187 | the same value at two or more places |
| probable | 106 | seen once, or with different values |
| none | 1 | 48 |

Conflicts: 192 is *e* twice, but at T2.22 the clear has *na* (probably a slip for 492 *na*); 119 is *k* in *konnen* (T5.16) and *kunnen* (R1.104) but stands for the *l* of *Col* (M4.20), probably a slip of the copyist; 88 is *g* elsewhere, but M2.1 stands where the clear has *van de* (88^, perhaps with the bar left out).

In 1706 seven groups stand for another letter than elsewhere: 3 for *g* and 61 for *i* (R1.13, R1.18, *goedvinden*), 102 for *n* (R1.27, *onbekende*), 157 for *n* (R1.39, *wegen*), 7 for *u* (R1.75, *gefurneert*), 175 for *k* (R1.114, *trecken*), 6 for *s* (R2.115, *mits*). Most look like slips for a neighbour in the table (2, 104, 17, 62); 157 and 175 were seen once before and stay open.

The cipher and the clear differ in small ways: *seggen* and one *is* (T7) have no group; the clear has *te* where the cipher has *tot* (M2, M4, M6, M7); the cipher spells *derwaars*, *gedruckt*, *conschientie*, *kruyt*.

## Transcription doubts

- 52 (T2.38) - read: 6, 52; checked: image, decode; written "6,52" with a comma between. **A difference between copies:** two of three readers who did not know the text took it as 652. Kept as 6, 52: *persoonen* needs r and s there, and T0 has "9,12" written the same way.
- 172^ (T0.10) - read: 172^; checked: image, decode; a small sign like a slanting cross touches the clear text above; one reader without the text read a cross. The clear has *Dauphine*. Not counted in the key or the test.
- 65 (T9.11) - read: 65; checked: image, decode; no bar on the page, but the clear has *sullen* (65^); the bar was probably left out.
- 30, 7 (T0.4, T0.5) - read: 30, 7; checked: image, decode; could be taken as 307 by the spacing alone.
- 499 (T7.17) - read: 499; checked: image, decode; added small between 452 and 88, the first figure could be 1; *niet* fits.
- 172^ (T2.10) - read: 172 with a circumflex; checked: image, decode; the same sign stands on 161 and 117 in 1708.
- 192 (T2.22) - read: 192; checked: image, decode; does not fit *na*.
- 117 (T7.113) - read: 117; checked: image, decode; the last figure is written over another.
- 119 (M4.20) - read: 119; checked: image, decode; does not fit the *l* of *Col*.
- 157 (R1.39) - read: 157; checked: image; at the edge of the leaf.
- 418 (R1.67) - read: 418; checked: image, decode; the last figure is blotted.
- 146 (R2.185) - read: 146; checked: image, decode; could be 196 by its shape; 4 and 9 are close in this hand.
- 6 (R1.176), 90 (R1.189) - read: 6, 90; checked: image, decode; partly under a wax seal.
- 7^ (R1.181) - read: 7 with a bar; checked: image, decode; a figure after the 7 is inked out.

Struck-out groups are left out (one in R1, one row of nine in R2 written again further on, and a few single ones).

### Second copy of the clear minute (1706)

The first copy (`transcription/resolution1706_minute_scan16.txt`) was made by an agent that had already seen the cipher. A second agent, of the same model, then copied scan 16 from the image alone, without the cipher or the first copy (`transcription/resolution1706_minute_scan16_L2.txt`, SHA-256 `977e6f41558185edd9dea2ea0326ffaf7d9dcb62c59eedb74c40805a012934da`). No person has checked either copy.

Over the 225 words of the body the two copies differ at **three places, one of them in a passage in cipher**; ways of writing abbreviations, capitals and struck-out words are not counted. Settled by the first agent on the image:

| Line | First copy | Second copy | Kept |
|---|---|---|---|
| 3, in clear | *geschrev~* | *gescreve(n)* | *gescreven*: there is no h |
| 3, in clear | 4 November | 9 [?] November | 4: the sign alone could be a 9, but the letter itself is dated 4 November 1705 in inv. 11711 (scans 381 and 382) |
| 5, **in cipher** (119^) | *Conl.* | *Con^e^.* | *Con^e^.*, with doubt: a small raised letter; both are short for *Coninglijke* |

**No value of the key changes**, and the test above does not use 119^. The first copy is kept as it was hashed; the corrections are in `resolution1706_contemporary_clear.txt` and `reading/`.

The figures of `maurienne` and `resolution1706` had one reading only, by an agent who also knew the clear text; no second reader. Those of `turin` have been read again (below).

## The Turin letter read again (24 December 2026)

The first copy came from images 2,000 pixels wide, scans 403-404 only. The four scans 402-405 were taken again at 5,000 pixels.

- **Readers.** Two agents copied the rows of figures, each alone, without key, clear text or earlier copy. The clear text between the lines was masked; a few syllables stayed visible, and the readers said so. They are of the same model as the first copyist; no person has checked.
- **The 306 groups of T1-T8:** both readers have the same groups as the first copy, with one difference: at T2.38 the first copy has two groups, 6, 52, and they have one, 652 (see "Transcription doubts").
- **55 new groups**, on which the two readers agree (the sign on 172 excepted): T0 on scan 402 (20 groups), the end of T8 (7) and T9 (28) on scan 405.
- **Test.** The published key, unchanged (`verification/key_1706_1710_frozen.tsv`), on T0 and T9, which have their own clear text and had never been copied: it covers 45 of 48 groups, and **64 of 65 letters of its values are found in order (0.985)**. Best of 200 keys with the values exchanged 0.431, mean 0.295. The bar was: above all 200, by 0.15 or more. The one letter that does not fit is 35 = t: the clear has *opstand*, the cipher *opstant*. The operator had seen the page small, with cipher and clear, before writing the protocol; the readers had not.
- Second measure: only the values met in 1706 or 1708, on T1-T8: 329 of 350 letters (0.940), best control 0.409. Not independent, since those values were set by an agent who knew the key of 1710.
- **Then the new groups were set against the clear.** 170 = m, 179 = a and 177 = i close *mainteneren* (written *mainteneeren*); 38 = f, 216 = *alle*. 32, 36, 49, 53, 356 and 17^ are met a second time with the same value and are now sure. 216 *alle* stands before 218 *aldaar*: one more pair against the alphabetical order. The figures on order above were not counted again.

`verification/check_1710_new.py <this folder>` gives the figures again; protocol in `verification/PREREG-1710-new.md` (French, the whole file as hashed; part C is this folder, the other parts are two other folders; hashed locally, no outside time stamp).

## Prior work

Searched on 22 December 2026: this repository (catalogue, leads, targets, research, open pull requests) for the shelfmarks and the name; the AI register of the HCPortal (2184 records); nothing. In DECODE, record 2804 is a **key** "van der Meer 1723" (Nationaal Archief 1.10.29, inv. 5345, 47 pages, sign-in required): not seen, so **not compared**. The record search of DECODE could not be used by script. Printed editions, among them the Heinsius correspondence, were not opened.

Searched on 23 December 2026 for 1706: this repository, all pull requests and issues for 4151 and 11711: nothing. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for inv. 4151 of 1.01.02 (line 1068 has the number 4151 in another archive, 2.09.47). DECODE public list for "Meer", "4151", "Savoy": only record 2804; the search for "11711" gave an empty page, so it does not count. The letter of 4 November 1705 that the resolution sums up is in clear in inv. 11711, scans 381-382. Richard Hill's *Diplomatic Correspondence* (ed. Blackley, 1845) was searched in its machine text only: no copy of the resolution found; Hill's accounts there (p. 710) have the credit to Cavalier at Geneva and the one third paid by the Dutch envoy. The printed Heinsius correspondence was not opened.

## Remaining gaps

- A letter of 1707 (inv. 11713, scans 443-445 and 475) has several hundred groups with clear text in the margin; it was not used and would extend the key.
- DECODE record 2804 should be compared.
- The envoy's own papers are in the Nationaal Archief, 1.02.03 (A. van der Meer, 1690-1713): not looked at; the table itself may be there.

## Images

Nationaal Archief, The Hague. Not in this repository.

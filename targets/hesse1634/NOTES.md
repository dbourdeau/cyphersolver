# Hesse-Kassel orders with a period decipherment

Status: already solved. **Who read it before us:** a clerk of the time, who wrote the plain letters and words under the figures of all three texts. We transcribed, checked and edited his reading. With his letters 862 of 866 word places (99.5%) are read; by the two surviving keys alone 702 (81.1%), so 160 words rest on the clerk. Method: read from existing decipherment. Independent AI check; no person has compared the readings with the scans. Four words stay holes, each for a cause on the leaf. One archival packet with three linked texts and two different key witnesses. The period decipherer's wording is the basis of the reading. Hessisches Staatsarchiv Marburg, Best. 4 d Nr. 1218, images 0003–0023, corresponding to DECODE R4452–R4454. [Archive description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails?archivalDescriptionId=1923393) · [All leaves](sources.md) · [Article](ARTICLE.md)

## How the cipher works

Each letter is written as a two-digit number, and each letter has three to five numbers to choose from: *e* can be 32, 56 or 80, *n* can be 18, 42 or 66. The numbers run in a fixed pattern through the alphabet (a 16, b 20, c 24, d 28 … and again 24 and 48 higher). Whole words and place names have a number of their own, set between dots: .240. is *Compagnie*, .774. *Paderborn*, .860. *Regiment*. A few places have a sign, such as xx for *Werlen*. The clerk who received the orders wrote the letter under each number and the word under each code, so the text can be read straight from the leaf. Two key sheets in the same volume give the letters (key 23) and the words (key 92).

## What was happening

In the winter of 1633/34 Landgrave Wilhelm V of Hesse-Kassel, an ally of Sweden, held a chain of garrisons in Westphalia. These orders, probably from him or his chancery, plan a march: troops are to be pulled out of Westphalia for a junction of forces in the Westerwald, settled with the Rhinegrave and the council at Frankfurt, which is to carry the war over the Rhine. To free the Green Regiment at Paderborn, companies of Colonel Geisen's regiment are to come from Rüthen and Werl and take its place; before the troops leave, the town of Rüthen itself is to be razed completely, so that nobody can hold it or fall back on it. Everything is to be kept secret. A local history has the Hessians in Rüthen in strength in 1632/33, and imperial troops trying to storm it with ladders in February 1634, in bitter cold (*Unser Kirchspiel* 53, 2006, p. 2, citing *Geschichte der Stadt Rüthen*; [PDF](https://epflicht.ulb.uni-muenster.de/download/pdf/1013756)). That fits the pencilled date of 16 February 1634 on the wrapper but does not prove it.

## The three texts

| Text and extent | Cipher figures | Mechanical key comparison | Visible period glosses | German | English |
|---|---|---|---|---|---|
| I, 0003–0009 | [Figures](ct/a.txt) | [Output](ct/a-mechanical.txt) | [Glosses](ct/a-clerk.tsv) | [Reading](readings/a-de.txt) | [Translation](readings/a-en.md) |
| II, 0010–0014 | [Figures](ct/b.txt) | [Output](ct/b-mechanical.txt) | [Glosses](ct/b-clerk.tsv) | [Reading](readings/b-de.txt) | [Translation](readings/b-en.md) |
| III, 0015–0023 | [Figures](ct/c.txt) | [Output](ct/c-mechanical.txt) | [Glosses](ct/c-clerk.tsv) | [Reading](readings/c-de.txt) | [Translation](readings/c-en.md) |

I arranges the relief of the Green Regiment at Paderborn and orders the cavalry to join the writer safely. The flourish and blank space at the end of 0009 mark its close. II opens anew on 0010, adds the Münster quarters, and orders secrecy. It closes on 0014 after five lines. III reports Seckendorf's return from Frankfurt and the planned concentration in the Westerwald. It renews orders for the infantry exchange and discusses Beckom, Cosfelt, Dorsten and other posts. The last leaf mentions artillery pieces, a captain and wagons.

The wrapper records 1633 in ink with a pencilled “1634 (16. Febr.)”. Neither secures a date for each text. Wilhelm V of Hesse-Kassel or his chancery, Colonel Johann Geyso, modern Rüthen for *Ruden*, Werl for *Werlen* and Rheine for *Rehnen* are editorial identifications. Text III opens with two words in clear, *Edler p.* (“Noble, etc.”), so its recipient was addressed as a nobleman; the earlier files did not mention them. The recipients and exact relationships between the texts remain open. [Wrapper](https://digitalisate-he.arcinsys.de/hstam/4_d/1218/hstam_4_d_nr_1218_0002.jpg)

## Alphabet and word codes

Key 23, HStAM 4 d Nr. 1218 Part 1 image 0091, supplies the two-digit homophonic alphabet. Its own word list has different values, including 119 for *Compagnie* and 197 for *Paderborn*. In a stricter comparison of agreed, unqueried opening positions covered by both alphabets, key 23 matches **358/361** period letters and key 92 matches **21/361**. Alternative values for 33, 34 and 37 favor key 92 in this comparison. The comparison reuses the opening evidence. [Key 23](https://crypto.hcportal.eu/dashboard/cipher-keys/23) · [Alphabet transcription](keys/key23-alphabet.tsv) · [Key 92 alphabet comparison](keys/key92-alphabet-comparison.txt)

Key 92, Arcinsys 0314–0324, supplies the five pairs used to identify the word list. These are 240/241 *Compagnie*, 746/747 *Obrister* in the key and *Obristen* in the order, 774/775 *Paderborn*, 860/861 *Regiment*, and 1060/1061 *Volck*. Additional concordances include 246 *Conjunction*, 312/313 *Dorsten*, 438/439 *guarnison* and 904/905 *Ruden*. Selected rows were separately read from the key images. The discovery pairs were used to find the key. The exact historical relationship of the surviving sheets to the orders remains open. [Key 92](https://crypto.hcportal.eu/dashboard/cipher-keys/92) · [Selected key rows](keys/key92-selected-rows.tsv) · [Adjudication](keys/key92-adjudication.tsv)

## Earlier results and extension

The opening pass read **88/90** cipher words on images 0003–0004 in its own division. Its two holes were the first 904 place name and the interrupted *ver…*. The next image starts *ordnet*. The current edition joins the word, and the first 904 is *Ruden* as at the other places (1 January 2027). The [earlier record](verification/legacy/NOTES.md) preserves the original 88/90 reading and its two frozen tests. Their key 23 matches were 201/208 and 176/180, with best shuffled scores .221 and .261. The first key was chosen while screening the manuscript. The second run applied it unchanged to the next page. Both check letter assignments against the clerk.

For the 19 additional images, the two readings per image agree on **3,518/3,623 literal numeric positions**, including 3,454 alphabetic groups and 64 larger numbers. This is agreement on raw figures. The rest include alternative digits, uncertain signs, cancellations and other marks. The [collation](verification/agreement.tsv) preserves both numeric readings, the literal alphabetic output, editorial amendments and their reasons. The mechanical comparison has a separate role and reproduces such word-list readings as *Commando*, *Musterplatz* and *Pommern* when the clerk supplied other words.

### Count of 1 January 2027

| | word places | read, with the clerk's letters | holes | by the keys alone | by the keys, other endings allowed |
|---|---|---|---|---|---|
| Text I | 307 | 305 (99.3%) | 2 | 230 (74.9%) | 238 (77.5%) |
| Text II | 166 | 166 (100%) | 0 | 139 (83.7%) | 141 (84.9%) |
| Text III | 393 | 391 (99.5%) | 2 | 333 (84.7%) | 343 (87.3%) |
| all | 866 | **862 (99.5%)** | 4 | **702 (81.1%)** | 722 (83.4%) |

A word is read when the clerk's letters or the key give every letter of it. The count of December 2026 was 832 of 865, with 33 words marked doubtful. Each of the 33 was looked at again on the archive's full-size images: 30 can be read on the leaf, and three stay holes. The [list](verification/image-check.tsv) gives the clerk's letters and the key's for each. One more word became a hole (*auch*, which the clerk has as *auoh*), and a wrong word division was put right: *Leutenante seilents* is *Leutenant es eilents*, “the Lieutenant General should carry it out with all speed”. That adds one word. The keys alone are counted on the filed figures, where any figure in doubt gives nothing ([script](verification/key-only-count.py)).

A second AI agent, which had not made this reading, then compared all 866 words with the images, with the list of words open. It found 851 the same. Its 15 other places are the three old holes; *auoh* (now a hole); four spellings now corrected (*wier*, *vornemblich*, *Lipstad*, *Lipstat*); *Compagnie* without the -n at a torn edge; and six words with one letter of the clerk's blotted or oddly shaped (*anhero*, *Quartieren*, *Ihr*, *überzukommen*, *Werck*, *es*), where the figure above gives the letter by the key. Independent AI check; no person has compared the readings with the scans. [Word trace](verification/word-audit.tsv) · [Page record](readings/editorial-pages.tsv)

## Transcription doubts

- 20/70, 21/71 and 32/82 (multiple images) - read: retain literal variants; checked: image, decode, transcription in the earlier collations; the period letters often distinguish uncertain numeric forms.
- 92/52 and 83/23 (0004 lines 3 and 10) - read: 92 and 83 in the legacy file, 52 and 23 in the earlier cold check; checked: image, decode, transcription; the latter yield the clerk's *damit* and *zu*.
- 236 (0004 line 17, 0010 line 20, 0016 line 6) - read: the clerk's *Commendanten*, *Commendant* and *Com̄endant*; checked: image, decode, transcription; key 92 gives *Commando*.
- 206/706 (0011 line 11) - read: preserve the frozen readers' 706 and mark the first digit doubtful in the apparatus; checked: image, decode, transcription; the gloss is *Capitain*. The intended value is probably 206, which is clear on 0023 line 2. Key 92 identifies 706 as *Musterplatz*.
- 861/862 (0014 line 3) - read: 861 *Regiment*; checked: image, decode, transcription; dotted 1 and the distinct 862/863 *reich* fit the consensus.
- 904/905 and XX (0003, 0005, 0010, 0017 and other leaves) - read: *Ruden* at every place, the first one included, and XX *Werlen*; checked: image, decode, transcription; both words stand in the list of key 92 (904/905 and yy/xx). Earlier guesses at the gloss were Büren, Minden and Warburg. On 0017 line 14 *Brackel* is cancelled around the insertion 904, retained in the figures and excluded from the prose count.
- Dotted hook and dotted loop (0016 line 7 and 0021 line 12) - read: *Lipstad* and *Lipstat*; checked: image, decode, transcription; both signs have the Lippstadt key row. The B-like sign on 0020 line 7 is separate and is glossed *Cosfelt*.
- 312/3?2 (0020 line 16) - read: *Dorsten*; checked: image, decode, transcription; the clerk's gloss and 313 later on the page support the word.
- 790 and 798 (0022 lines 3 and 17) - read: *Pferdt* both times; checked: image, decode, transcription; 790 is *Pferdt* in the word list (read *Pfundt* before), 798 is *Pommern*, so the second is a slip of the encipherer that the clerk put right.
- 850 (0022 line 1) - read: *Rath*; checked: image, decode, transcription; the list has *Rahtt* (read *rasst* before).
- 882 (0020 line 20) - read: *Rehnen*; checked: image, decode, transcription; the list has *Reihne*, between *Reuther* and *Reinberg*. The place is Rheine, which lies with Ahaus and Ottenstein in the same part of the Münsterland. The earlier *ruhort* / Ruhrort was a misreading of the list.
- 974 (0020 line 15 and 0023 line 2) - read: *Stück* and *Stück-Capitain*; checked: image, decode, transcription; no -e on the leaf.
- 22 for c (0008 line 1) - read: [?auch]; checked: image, decode, transcription; the clerk wrote *auoh*, as the figure gives.

The rows of key 92 that were read again are in [this list](keys/key92-rows-reread.tsv); the frozen first reading is kept unchanged.

The [locus table](verification/disputes.tsv) gives image references and competing witness values.

## Remaining gaps

- *Acht* (0005 line 9): the last letter is torn off with the edge of the leaf; *ach* and the 4 of the last figure are left - blocker: illegible; a copy of the order would settle it.
- *auch* (0008 line 1), *welchen* (0015 line 4), *thun* (0021 line 15): the encipherer wrote a wrong figure or left one out, and the clerk copied what stood there (*auoh*, *wechen*, *lhun*). The words are plain from the sentence but not given - blocker: illegible; nothing more stands on the leaf.
- Writer, recipients, dates of the single texts and the order in which they were sent: not stated in the texts - blocker: needs-physical-access; the covering letters or the clerk's registers in the Marburg archive would show them. This does not touch the reading.
- How the two key sheets belong together: the letters are those of key 23, the words those of key 92 - blocker: no-key-material; the sheet the clerk used is not in the images of the volume seen so far.

## Escalation

- [x] siblings — compared the three adjacent texts and their DECODE image references.
- [x] siblings (round-18 review, 20 Dec 2026) — `targets/marburg1635` is a sibling in the same volume, HStAM 4 d Nr. 1218 (image 0248, DECODE R4536, with a period decipherment; Andrew Beling, 12 Dec 2026). Its key was not compared with key 92 or key 23: its period alphabet is a table of signs (5 = a, 6 = e, theta = c ...), not the two-digit figures of these orders, so no cell-by-cell comparison applies until someone checks whether its signs map onto either table.
- [x] clear-pages — used the interlinear decipherment and checked the text boundaries and wrapper against the prior descriptions.
- [x] known-keys — compared both surviving key witnesses and recorded mismatches.
- [x] print — earlier project checks used Historic Ciphers Portal, DECODE and Antal and Mírka's 2022 treatment. No earlier modern full edition of these orders was located.
- [x] key-rebuild — every figure and code of the three texts has a value from one of the two sheets or from the clerk; six rows of key 92 read again on 1 January 2027.
- [x] retry — all 33 doubtful words looked at again on the full-size images on 1 January 2027; 30 settled.
- [x] print (1 January 2027) — searches for the Paderborn exchange, the razing of Rüthen and the Lippstadt commandant Prolz found the local history named above and no edition of the orders. The articles of the *Westfälische Zeitschrift* on the Hessians in Westphalia could not be opened (the site did not answer).

## Credits and verification

The unnamed period clerk supplied the historical reading. The period key makers supplied the two tables. The Hessisches Staatsarchiv Marburg supplies the images. Historic Ciphers Portal identifies the key records and DECODE the three image groups. Eugen Antal and Jakub Mírka reproduced the opening leaf of key 92 in 2022. The earlier local study and cold check of 12 December 2026 used Claude Opus 5.5 and blind helper readings for the opening pages and the key 23 checks. The 19 further images were independently transcribed in pairs by image readers A–J using Sol high. Sol high researchers also matched and independently transcribed key 92, collated the text and rechecked doubtful loci. Andrew Beling's contribution is the transcription, linkage and presentation of the period reading. The present integration used those filed readings and repeated the text calculations. It carries no independent maintainer review.

Since then the maintainers' review of 20 December 2026 (an AI agent's) graded the readings A, A and B, and AI agents for Andrew Beling took a second look on 1 January 2027.

From the target folder, run `python3 -IB verification/replay.py --legacy` , `python3 -IB verification/word-audit.py` and `python3 -IB verification/key-only-count.py`. The old timestamp receipts remain with the original local study. The archived protocols, inputs, scripts and result text are included. The target is text-only.

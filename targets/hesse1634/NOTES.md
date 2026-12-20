# Hesse-Kassel orders with a period decipherment

Status: read in part, open avenues. One archival packet with three linked texts and two different key witnesses. The period decipherer's wording is the basis of the reading. Hessisches Staatsarchiv Marburg, Best. 4 d Nr. 1218, images 0003–0023, corresponding to DECODE R4452–R4454. [Archive description](https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails?archivalDescriptionId=1923393) · [All leaves](sources.md) · [Article](ARTICLE.md)

## The three texts

| Text and extent | Cipher figures | Mechanical key comparison | Visible period glosses | German | English |
|---|---|---|---|---|---|
| I, 0003–0009 | [Figures](ct/a.txt) | [Output](ct/a-mechanical.txt) | [Glosses](ct/a-clerk.tsv) | [Reading](readings/a-de.txt) | [Translation](readings/a-en.md) |
| II, 0010–0014 | [Figures](ct/b.txt) | [Output](ct/b-mechanical.txt) | [Glosses](ct/b-clerk.tsv) | [Reading](readings/b-de.txt) | [Translation](readings/b-en.md) |
| III, 0015–0023 | [Figures](ct/c.txt) | [Output](ct/c-mechanical.txt) | [Glosses](ct/c-clerk.tsv) | [Reading](readings/c-de.txt) | [Translation](readings/c-en.md) |

I arranges the relief of the Green Regiment at Paderborn and orders the cavalry to join the writer safely. The flourish and blank space at the end of 0009 mark its close. II opens anew on 0010, adds the Münster quarters, and orders secrecy. It closes on 0014 after five lines. III reports Seckendorf's return from Frankfurt and the planned concentration in the Westerwald. It renews orders for the infantry exchange and discusses Beckom, Cosfelt, Dorsten and other posts. The last leaf mentions artillery pieces, a captain and wagons.

The wrapper records 1633 in ink with a pencilled “1634 (16. Febr.)”. Neither secures a date for each text. Wilhelm V of Hesse-Kassel or his chancery, Colonel Johann Geyso, modern Rüthen for *Ruden* and Werl for the uncertain *Werlen* are editorial identifications. The recipients and exact relationships between the texts remain open. [Wrapper](https://digitalisate-he.arcinsys.de/hstam/4_d/1218/hstam_4_d_nr_1218_0002.jpg)

## Alphabet and word codes

Key 23, HStAM 4 d Nr. 1218 Part 1 image 0091, supplies the two-digit homophonic alphabet. Its own word list has different values, including 119 for *Compagnie* and 197 for *Paderborn*. In a stricter comparison of agreed, unqueried opening positions covered by both alphabets, key 23 matches **358/361** period letters and key 92 matches **21/361**. Alternative values for 33, 34 and 37 favor key 92 in this comparison. The comparison reuses the opening evidence. [Key 23](https://crypto.hcportal.eu/dashboard/cipher-keys/23) · [Alphabet transcription](keys/key23-alphabet.tsv) · [Key 92 alphabet comparison](keys/key92-alphabet-comparison.txt)

Key 92, Arcinsys 0314–0324, supplies the five pairs used to identify the word list. These are 240/241 *Compagnie*, 746/747 *Obrister* in the key and *Obristen* in the order, 774/775 *Paderborn*, 860/861 *Regiment*, and 1060/1061 *Volck*. Additional concordances include 246 *Conjunction*, 312/313 *Dorsten*, 438/439 *guarnison* and 904/905 *Ruden*. Selected rows were separately read from the key images. The discovery pairs were used to find the key. The exact historical relationship of the surviving sheets to the orders remains open. [Key 92](https://crypto.hcportal.eu/dashboard/cipher-keys/92) · [Selected key rows](keys/key92-selected-rows.tsv) · [Adjudication](keys/key92-adjudication.tsv)

## Earlier results and extension

The opening pass read **88/90** cipher words on images 0003–0004 in its own division. Its two holes were the first 904 place name and the interrupted *ver…*. The next image starts *ordnet*. The current edition joins the word and keeps a question on the first 904, where the period gloss is harder to read. The [earlier record](verification/legacy/NOTES.md) preserves the original 88/90 reading and its two frozen tests. Their key 23 matches were 201/208 and 176/180, with best shuffled scores .221 and .261. The first key was chosen while screening the manuscript. The second run applied it unchanged to the next page. Both check letter assignments against the clerk.

For the 19 additional images, the two readings per image agree on **3,518/3,623 literal numeric positions**, including 3,454 alphabetic groups and 64 larger numbers. This is agreement on raw figures. The rest include alternative digits, uncertain signs, cancellations and other marks. The [collation](verification/agreement.tsv) preserves both numeric readings, the literal alphabetic output, editorial amendments and their reasons. The mechanical comparison has a separate role and reproduces such word-list readings as *Commando*, *Musterplatz* and *Pommern* when the clerk supplied other words.

Counting the current marked editorial prose gives **295/307**, **164/166** and **373/392**, or **832/865** word places overall. Every bracketed doubtful or supplied word counts as a hole, and the English files keep the same holes. Page-split words are joined, compounds count as one word, and cancelled and nonprose marks are excluded. The denominator measures visible enciphered prose under this editorial division. It makes no estimate for possible obscured writing outside it. This is an editorial count, with a maintainer reading review still open. [Page record](readings/editorial-pages.tsv) · [Word trace](verification/word-audit.tsv)

## Transcription doubts

- 20/70, 21/71 and 32/82 (multiple images) - read: retain literal variants; checked: image, decode, transcription in the earlier collations; the period letters often distinguish uncertain numeric forms.
- 92/52 and 83/23 (0004 lines 3 and 10) - read: 92 and 83 in the legacy file, 52 and 23 in the earlier cold check; checked: image, decode, transcription; the latter yield the clerk's *damit* and *zu*.
- 236 (0004 line 17, 0010 line 20, 0016 line 6) - read: the clerk's *Commendanten*, *Commendant* and *Com̄endant*; checked: image, decode, transcription; key 92 gives *Commando*.
- 206/706 (0011 line 11) - read: preserve the frozen readers' 706 and mark the first digit doubtful in the apparatus; checked: image, decode, transcription; the gloss is *Capitain*. The intended value is probably 206, which is clear on 0023 line 2. Key 92 identifies 706 as *Musterplatz*.
- 861/862 (0014 line 3) - read: 861 *Regiment*; checked: image, decode, transcription; dotted 1 and the distinct 862/863 *reich* fit the consensus.
- 904/905 and XX (0003, 0005, 0010, 0017 and other leaves) - read: repeated *Ruden*, opening [?Ruden], and XX [?Werlen]; checked: image, decode, transcription; prior gloss guesses include Büren, Minden and Warburg. On 0017 line 14 *Brackel* is cancelled around the insertion 904, retained in the figures and excluded from the prose count.
- Dotted hook and dotted loop (0016 line 7 and 0021 line 12) - read: *Lippstad* and *Lippstat*; checked: image, decode, transcription; both signs have the Lippstadt key row. The B-like sign on 0020 line 7 is separate and is glossed *Cosfelt*.
- 312/3?2 (0020 line 16) - read: *Dorsten*; checked: image, decode, transcription; the clerk's gloss and 313 later on the page support the word.
- 790 and 798 (0022 lines 3 and 17) - read: [?Pferdt] and *Pferdt*; checked: image, decode, transcription; the digits differ. Key 92 has a doubtful *Pf…dt* reading for 790 and *Pommern* for 798.
- 850 (0022 line 1) - read: [?Rath]; checked: image, decode, transcription; the phrase supports “advice”. *rasst*, *rast* and a *raht*-type reading have been proposed for the key row.
- 882 (0020 line 20) - read: [?ruhort]; checked: image, decode, transcription; the clerk's form is uncertain while the key's row reads *ruhort*. The modern place remains tentative.
- 974 (0020 line 15 and 0023 line 2) - read: [?Stücke] and *Stück-Capitain*; checked: image, decode, transcription; the compound and clear 206 support the artillery sense. The first gloss's final spelling is open.

Further editorial doubts include *Acht*, *Breilen*, *Prolz*, *bleibt* and *seilents*. The word trace ties them to the earlier collation and any affected small groups. A fresh image check is still open for these words. The strike and margin marks with no active cipher text remain in the apparatus.

The [locus table](verification/disputes.tsv) gives image references and competing witness values.

## Remaining gaps

- Doubtful words and place readings marked in the three texts - blocker: workable; recheck the listed loci and keep both witness readings.
- Exact relationship of the two keys to the packet and disputed or unlisted word codes - blocker: open-codes; some clerk's words differ when the digits are certain.
- Attribution, recipient, date and relationship between the texts - blocker: workable; the wrapper and military context leave individual identities and dates open.

## Escalation

- [x] siblings — compared the three adjacent texts and their DECODE image references.
- [x] siblings (round-18 review, 20 Dec 2026) — `targets/marburg1635` is a sibling in the same volume, HStAM 4 d Nr. 1218 (image 0248, DECODE R4536, with a period decipherment; Andrew Beling, 12 Dec 2026). Its key was not compared with key 92 or key 23: its period alphabet is a table of signs (5 = a, 6 = e, theta = c ...), not the two-digit figures of these orders, so no cell-by-cell comparison applies until someone checks whether its signs map onto either table.
- [x] clear-pages — used the interlinear decipherment and checked the text boundaries and wrapper against the prior descriptions.
- [x] known-keys — compared both surviving key witnesses and recorded mismatches.
- [x] print — earlier project checks used Historic Ciphers Portal, DECODE and Antal and Mírka's 2022 treatment. No earlier modern full edition of these orders was located.
- [ ] key-rebuild — further code and sign values remain open.
- [ ] retry — the doubtful glosses have a locus list for another review.

## Credits and verification

The unnamed period clerk supplied the historical reading. The period key makers supplied the two tables. The Hessisches Staatsarchiv Marburg supplies the images. Historic Ciphers Portal identifies the key records and DECODE the three image groups. Eugen Antal and Jakub Mírka reproduced the opening leaf of key 92 in 2022. The earlier local study and cold check of 12 December 2026 used Claude Opus 5.5 and blind helper readings for the opening pages and the key 23 checks. The 19 further images were independently transcribed in pairs by image readers A–J using Sol high. Sol high researchers also matched and independently transcribed key 92, collated the text and rechecked doubtful loci. Andrew Beling's contribution is the transcription, linkage and presentation of the period reading. The present integration used those filed readings and repeated the text calculations. It carries no independent maintainer review.

From the target folder, run `python3 -IB verification/replay.py --legacy` and `python3 -IB verification/word-audit.py`. The old timestamp receipts remain with the original local study. The archived protocols, inputs, scripts and result text are included. The target is text-only.

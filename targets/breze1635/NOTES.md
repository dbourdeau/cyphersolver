# Louis XIII to the marshal de Brézé: two letters in jargon words, 6 April 1635 and 7 December 1636

Status: read in part, open avenues (26 Dec 2026). 178 of 216 code words have a value fixed by grammar or repetition (82.4%); it was 142 (65.7%) on 25 December.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Andrew Sabo, Sydney, with AI tools (issue #3681, 24 Dec 2026, CC BY 4.0). Elizabeth W. Marvick read the first sentence and two closing formulas of the 1635 letter in 1991 (see Prior art).

## The letters

| letter | where seen | code words | grade A | grade B | names | unread |
|---|---|---:|---:|---:|---:|---:|
| St Germain-en-Laye, 6 April 1635 (last figure could be 9; Christie's reads 1639) | [Schmeh, Cipherbrain, 21 Nov 2022](https://scienceblogs.de/klausis-krypto-kolumne/2022/11/21/wer-kann-diesen-brief-von-ludwig-xiii-dechiffrieren/), images from the dealer David Chelli; Christie's Paris, online sale 21072, lot 53, 2022 | 147 | 117 | 13 | 6 | 11 |
| Noisy, 7 December 1636, addressed to the marshal de Brézé | [Christie's London, sale 7411, lot 410, 3 July 2007](https://www.christies.com.cn/lot/lot-4940033) | 69 | 61 | 5 | 0 | 3 |

Both are in private hands. No image is kept here. `louis1635` (BnF fr. 3758) is another letter in a number cipher.

## The system

Each French word is replaced by one other word, real or invented. French endings are kept: *brancher, branchoit,
brancheray* = faire, faisoit, feray. Some small words stay in clear. Common words have more than one code word: *vous* =
basco, rabo, suroest. `python decode.py` applies `key.tsv`, writes `decryption.txt` and counts. `reproduce.py` is the
contributor's first script, with the controls; `reproduce_5.py` is the fifth issue (26 Dec 2026), with all nine texts in it.

- Grade A: fits every place it occurs, with at least one place that the grammar or a set phrase nearly fixes.
- Grade B: chosen by sense, or by a stock phrase of the King only; another word of the same kind could stand there. Counted as a hole.

## Evidence

- The words for *je, que, le, il, de, vous, pour, pas, ce* were fixed on the letter of 1635. Applied unchanged to the letter
  of 1636 they give "pour parler d'autre chose, je vous diray que", the same formula as in 1635 (*siron pincer her lily
  ser, zest basco rideray fon*; *seron pencer her lily ser, zest suroest rideray fon*).
- Contributor's controls, not rerun in the review (they need a French corpus): 16 grammar words in 70 places beat 20,000
  shuffles of the same values (z 5.8); 10 words fixed on 1635 beat 20,000 shuffles on the letter of 1636 (z 3.9).
- Review, 25 Dec 2026: the decoding and the counts were repeated; the letter of 1635 was compared by eye with the images on
  Cipherbrain and agrees with the transcription. The image of the 1636 letter was not opened.

## Seven more texts in the same jargon (issue #3681, 25-26 Dec 2026)

Found by the contributor. They are the evidence for the values changed since 25 December. All seven are in `reproduce_5.py`; D, E, F and S1-S3 also have a file each in [siblings/](siblings/), with the words as written, the French and the English (Andrew Sabo, posted 26 December 2026, CC BY 4.0). They are not counted: each is under 80%, and with these six the whole would be 437 of 604 code words (72.4%).

| text | source | firm words |
|---|---|---:|
| C. Louis XIII to Richelieu, 25 January 1637 (jargon passages) | Beauchamp 1902, no. 350 | 35 of 65 |
| D. Louis XIII to Brézé, 10 January 1635 | La Force 1950, p. 133 (Google Books snippets) | 72 of 105 |
| E. the same, Versailles, Monday 30 January 1634 (the King wrote "feurier") | Pierre Bergé, 22 Nov 2010, lot 132 (small picture) | 43 of 74 |
| F. the same, Assy, 22 October 1633 | Librairie Hérodote, Paris | 38 of 49 |
| S1-S3. Claude de Saint-Simon to Brézé, 9 Feb and 8 Oct 1632, 20 Oct 1633 | Coutura, Cahiers Saint-Simon 15 (1987), nos. 20, 25, 34 | 106 of 160 |

- One key serves two writers. The Saint-Simon texts come from another private collection.
- *roguette* is now *aime*, not *plaist*: in S2 "tout ce que vous roquetez en bonne santé". Saint-Simon wrote to Brézé in clear on 5 Nov 1631 "tout ce que vous aimez en fort bonne sancté" (as quoted by the contributor).
- The King calls the jargon "nostre langue" in clear on 1 Feb 1635 (Topin 1876, no. LXV); the letter of 1636 has "parler en nostre langue".
- *Stercol* is *homme*, not a name: "par vostre homme" (F).
- Review, 26 Dec 2026: the script was run and gives the contributor's counts; `decode.py` with the new key gives the same 178. The sources of the seven texts were not opened. The contributor's blind checks were made by AI readers, the last with the old key in view. Without *parler* (adarm-), which has a rival, the count is 176 (81.5%).

## Prior art

- Elizabeth W. Marvick, "Writing in Tongues: Secret Language in Louis XIII's Inner Circle", Proceedings of the Western Society for French History, 1991, pp. 15-25: knew five jargon letters to Brézé (Collection Charavay: 4 Nov 1631, 9 Feb 1632, 6 Apr, 7 June and 9 Sept 1635). She read the first sentence of 6 April 1635 and two closing formulas, and saw that the system goes word for word. She has priority for *je, vous, j'ay, eu, que, de, grand, prier, bon, Dieu, tienne, garde, affection, tousjours, asseurer* and *Spire*. She differs on *guignauocher* (mander), *baratre* (prise) and *rip* (avec). From the contributor's account of the paper; not opened in the review.

- Thomas Ernst, comments on Cipherbrain, 22 Nov 2022: *ferré* = frère, and a transcription. On 27 Jan 2023 he called
  the letter a fake. The consistent system in two letters sold separately speaks against a meaningless text; it
  does not prove the hand or the date.
- Satoshi Tomokiyo, Cryptiana, Dec 2022: provisional transcription.

## Transcription doubts

- 1635, the word before *flaih* (line 7) - read: struck out, perhaps *flate*, left out; checked: image, decode; it gives no word either way
- 1635, *flaih*, *poignart*, *hillot*, *racke* - read: as written; checked: image, decode; *racke* could be *racle* (veut) by the sense, so it stays open
- 1635, the last figure of the date - read: 5; checked: image, decode; could be 9 (Christie's reads 1639)
- 1636, *hagart*, *manlans*, *broderont*, *solines*, *suroest*, *baratrerez*, *hillot* - read: as here; checked: image (contributor, one small picture), decode; other possible letters are listed in `transcription_1636.txt`

## Remaining gaps

- 14 unread code words (*flaih, hillot* in both letters; *baratre, poignart, tigre, inquiet, holta, racke, pellera, poudreray, bulte, solines*) - blocker: workable; more letters in the jargon exist
- 18 code words chosen by sense or by a stock phrase (grade B) - blocker: workable; same
- Capitulo, Astolfe, the Stellée: persons and place not identified - blocker: workable; Brézé's circle in spring 1635

## Open avenues

- The other Charavay letters that Marvick cites (4 Nov 1631, 9 Feb 1632, 7 June and 9 Sept 1635): text not found.
- The originals of the three Saint-Simon texts (private collection): the print is by an editor who could not read the jargon.
- A second jargon between Brézé and Charnacé, British Library, Egerton 1688 and 1692 (Marvick); its words are said to be different.

## Escalation

- [x] siblings: seven more texts found and used (above).
- [x] clear-pages: clear words, dates and address used.
- [x] known-keys: no key known; Marvick's values compared.
- [x] print: Avenel IV-V, Topin, Beauchamp and Griselle searched by the contributor (OCR) for the names; nothing found. Marvick 1991 and Coutura 1987 read by the contributor.
- [x] key-rebuild: from nine texts.
- [ ] retry: after the letters of June and September 1635.

# Louis XIII to the marshal de Brézé: two letters in jargon words, 6 April 1635 and 7 December 1636

Status: in progress. Read in part (25 Dec 2026): 142 of 216 code words have a value fixed by grammar or repetition (65.7%).

Contributed by Andrew Sabo, Sydney, with AI tools (issue #3681, 24 Dec 2026, CC BY 4.0). No earlier reading is known.

## The letters

| letter | where seen | code words | grade A | grade B | names | unread |
|---|---|---:|---:|---:|---:|---:|
| St Germain-en-Laye, 6 April 1635 (last figure could be 9; Christie's reads 1639) | [Schmeh, Cipherbrain, 21 Nov 2022](https://scienceblogs.de/klausis-krypto-kolumne/2022/11/21/wer-kann-diesen-brief-von-ludwig-xiii-dechiffrieren/), images from the dealer David Chelli; Christie's Paris, online sale 21072, lot 53, 2022 | 147 | 99 | 19 | 7 | 22 |
| Noisy, 7 December 1636, addressed to the marshal de Brézé | [Christie's London, sale 7411, lot 410, 3 July 2007](https://www.christies.com.cn/lot/lot-4940033) | 69 | 43 | 8 | 0 | 18 |

Both are in private hands. No image is kept here. `louis1635` (BnF fr. 3758) is another letter in a number cipher.

## The system

Each French word is replaced by one other word, real or invented. French endings are kept: *brancher, branchoit,
brancheray* = faire, faisoit, feray. Some small words stay in clear. Common words have more than one code word: *vous* =
basco, rabo, suroest. `python decode.py` applies `key.tsv`, writes `decryption.txt` and counts. `reproduce.py` is the
contributor's own script, with the controls.

- Grade A: fits every place it occurs, with at least one place that the grammar or a set phrase nearly fixes.
- Grade B: chosen by sense; another word of the same kind could stand there. Counted as a hole.

## Evidence

- The words for *je, que, le, il, de, vous, pour, pas, ce* were fixed on the letter of 1635. Applied unchanged to the letter
  of 1636 they give "pour parler d'autre chose, je vous diray que", the same formula as in 1635 (*siron pincer her lily
  ser, zest basco rideray fon*; *seron pencer her lily ser, zest suroest rideray fon*).
- Contributor's controls, not rerun in the review (they need a French corpus): 16 grammar words in 70 places beat 20,000
  shuffles of the same values (z 5.8); 10 words fixed on 1635 beat 20,000 shuffles on the letter of 1636 (z 3.9).
- Review, 25 Dec 2026: the decoding and the counts were repeated; the letter of 1635 was compared by eye with the images on
  Cipherbrain and agrees with the transcription. The image of the 1636 letter was not opened.

## Prior art

- Thomas Ernst, comments on Cipherbrain, 22 Nov 2022: *ferré* = frère, and a transcription. On 27 Jan 2023 he called
  the letter a fake. The consistent system in two letters sold separately speaks against a meaningless text; it
  does not prove the hand or the date.
- Satoshi Tomokiyo, Cryptiana, Dec 2022: provisional transcription.

## Remaining gaps

- 40 unread code words, among them flaih, adarmé, baratre, abonast and hillot, which stand in both letters - blocker: workable; a third letter in this jargon would settle many
- 27 code words chosen by sense (grade B) - blocker: workable; same
- Capitulo, Astolfe, Stercol, the Stellée: names not identified - blocker: workable; the correspondence of Brézé in spring 1635 has not been searched
- The clear postscript of 1636 - blocker: illegible; the image online is too small

## Escalation

- [ ] siblings: Christie's note of 2022 mentions other such letters on the market; not found.
- [x] clear-pages: clear words, dates and address used.
- [x] known-keys: no key known.
- [ ] print: the printed letters of Louis XIII and Richelieu not searched for the people named.
- [x] key-rebuild: from the two letters.
- [ ] retry: after a third letter.

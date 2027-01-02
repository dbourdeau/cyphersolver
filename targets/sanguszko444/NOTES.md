# Sanguszko to Sanguszkowa, catalogue 444

Status: read (88 of 99 cipher groups, 88.9%; 73 of 99 on 12 December 2026). Independent AI check; no person has compared the readings with the scans.

The sender wants to be in Warsaw two weeks before the Sejm, to take counsel how to join the other side with honour. The second letter asks when to come and reports the losses of a prince in flight, most likely Karol Radziwiłł: friends gathered in Lubowla, Ołyka taken, two thousand infantry and the cannon lost.

An earlier reader had already deciphered the first letter in pencil on the facing page. On 1 January 2027 that pencil was read again on the full-size image and proved to run to the end. Its corrections show that one sign, g, stands for both m and b. That gives nine of the groups left as holes in December. Mark Vladimir Prizmic had published the b before us, on [25 December 2026](https://zenodo.org/records/25639999), from a third letter in this cipher, DECODE R7467; we found the paper on 2 January 2027.

## Documents and credits

Both letters are in the National Archives in Kraków (Archiwum Narodowe w Krakowie), Archiwum Sanguszków, teka 408/17. DECODE attributes them to Józef Paulin Sanguszko writing to his mother, Barbara Sanguszkowa (née Dunin). R7532 has no date on the inspected leaves. R7533 reads “13 Juli” on f. 307, without a year. The catalogue's 1765 is an index value for c. 1760–1781. The itinerary and the political news suggest [13 July 1764](DATE.md). The year is inferred. [Catalogue 444](https://cyphersolver.com/solve/444.html).

- R7532. F. 247 begins in Polish clear text. The end of the left page on the f. 249 spread has eight cipher lines. The right page opens with one clear line, “X W: Wileński iest w Mohilowie” (the prince voivode of Vilnius is at Mohylów), then a French valediction, “le plus attaché des fils”, signed J. P., and seven pale pencil lines. These are an earlier decipherment by an unidentified reader of unknown date. Brice Dudout identified the pencil witness on 29 October 2026 and noted that R7533 uses the same system. [DECODE R7532](https://de-crypt.org/decrypt-web/RecordsView/7532).
- R7533. The cipher is on f. 309 and has 15 lines in three paragraphs. No decipherment was seen on that leaf. Brice Dudout recorded the same observation. The public record search located no previous plaintext for these lines. R7523, covered by pull request 1965, is a separate sign cipher with its own earlier decipherment. [DECODE R7533](https://de-crypt.org/decrypt-web/RecordsView/7533) · [Dudout’s October notes](../../research/dudout_2026-10-29/CORRECTIONS-FOR-DANIEL-2026-10-29.txt) · [R7523](https://github.com/dbourdeau/cyphersolver/pull/1965).

- R7467, a third letter in the same cipher, is not read here. Mark Vladimir Prizmic read its four cipher lines and published them on Zenodo on 25 December 2026 ([record 25639999](https://zenodo.org/records/25639999)): a mother to her son, Warsaw, 12 August, with lines that point to lemon-juice writing. Prizmic found the key from that letter alone, credits our table of 12 December as the earlier one, and finds 19 values the same. New in the paper: b and m are two signs in R7467. From that it corrects four words of R7533, *w Lubowli, odebrano, zabrali, przebiera*, a week before we did. It takes the year 1764 partly from R7533, so it is no separate support for the date.

Andrew Beling directed this work. One Sol agent performed the first image transcription, key reconstruction, and replay on 12 December 2026. A second Sol agent independently transcribed both cipher blocks and the visible annotation before opening the first reader’s work, and reran both versions twice. The archive supplied the images via the DECODE records. The package links the restricted record images.

## Cipher and reading

Letters and one- or two-digit numbers are separated by dots. Longer slashes divide the word groups. Some groups carry joined words. R7515's separate archive key fails as written on the R7532 opening. The table in [key.tsv](key.tsv) instead comes from matching R7532's cipher with the facing pencil. The December values are kept in [evidence](evidence) and are still used by the two scored replays. One of them, 1 = b, has since been corrected to f, and two values were added.

R7532's pencil says he wants to be in Warsaw two weeks before the Sejm, to take counsel how to join with honour. The second letter’s request includes these twelve consecutive groups, reproduced independently by both transcriptions.

> ze wraz zdomem przystac chcesz kiedy przyiechac mam do warszawey oznaymiec proszę

“[That] you want to join together with the household. Please let me know when I should come to Warsaw.”

## The count

| | Groups of 99 |
|---|---|
| The table's own output, g read as m only | 79 |
| The same, with g = b where it makes the word | **88** |
| Slips of the writer that the pencil reader corrected (prosę, iey, oznaymiec, gdyz): not counted | 4 |
| Slips corrected only by us: not counted | 5 |
| Unread | 2 |

The main figure is 88: a corrected word is a hole here, as it was in December. By letter it is 26 of 31 groups in R7532 (0.839) and 62 of 68 in R7533 (0.912). Every group that changed since December is listed with its evidence in [changes_2027-01-01.tsv](changes_2027-01-01.tsv).

- **The weakest step is g = b.** It carries nine of the 88 groups, three in R7532 and six in R7533. If a second value of a sign is counted as a hole, 79 of 99 remain (0.798): R7533 keeps 56 of 68 (0.824), but R7532 has 23 of 31 (0.742), one group short of 75%.
- **With none of the new values** (g = b, 1 = f, 14 = ł) 76 of 99 groups come out (0.768). The gain over December then is three groups that the signs already gave (*nieostatniemi, dniami, ludno*).
- **Independent AI check.** Another agent had both letters copied afresh from the images, without key or reading. The copy agrees with the transcription in every group; where it gives more than one shape for a sign, the one used here is among them ([copy](evidence/blind_copy_2027-01-01.txt)).

- **Words called probable.** None of the 88 is marked probable in our files. Three of them (*ołykę, zmiłuy, figurą*) use the signs 14 and 1, whose outside witness in R7467 is itself marked probable. With these three as holes 85 remain; with the nine of g = b as well, 76.
- **Signs the blind copyist marked.** In 17 of the 88 groups the copy marks a sign as gone over or gives a second shape for it. The first shape is the one used here each time. Seven of the 17 have a real second shape: *iachcę, zchonorem, harmaty, przyiechac* (6 or b), *stanąc* (h or b), *nieostatniemi* (8, f or k) and *figurą* (1 or l). They are listed under the doubts below. Without these seven, 81 of 99 words remain (81.8%); without all 17, 71 (71.7%), which is under 75%.

The new values:

- **g = b.** The pencil reader wrote m in `mydz` and then b over it: *bydz*, to be. We used one sign with two values ([key_second_value.tsv](key_second_value.tsv)). Seven other groups agree with it: `coromic`, `wlumowli`, `odemrano`, `przemiera`, `zamrali`, `zemy`, `zemys` become *co robić, w Lubowli, odebrano, przebiera, zabrali, żeby, żebyś*. This is not a blind test: [DATE.md](DATE.md) had already listed these words in December.
  - **Outside witness.** In R7467 a 9 with a looped tail is b (*dobre, bardzo, bien*), and m is an ornate or plain 9 (*matki, tym*), by [Prizmic's reading](https://zenodo.org/records/25639999), which asks that the forms be checked on R7532 and R7533. On 2 January 2027 an AI agent compared the signs in 8 of the 9 groups with b and at 18 places with m, enlarged, knowing the reading. All have the looped tail, and no steady difference was seen. So the writer of these two letters seems to have drawn both signs alike, and the word decides between b and m.
- **1 = f.** The pencil has *figu[rą]*. The sign occurs once here. It also occurs once in R7467, where Prizmic reads it as probably f, in *ufać*.
- **14 = ł.** It occurs once in R7467, where Prizmic reads *słu-chać*, marked probable; that is the only outside witness. Here it occurs in four groups, and each agrees with the other three: *Ołykę, umknął, zmiłuy, utrzymywała*. Two of them are counted.
- **The overwritten sign on R7532 line 7** is 8 written over k: the finished sign has the flag of an 8, and the pencil has e there.

## Checks and reproduction

- First transcript. The frozen key maps 208/208 signs on R7532 and 365/370 on R7533. The R7533 mean four-gram log score is −4.467214, ahead of all 999 permutations (best −5.921666, rank 1/1000).
- Independent transcript. It aligns on 205/208 R7532 signs and 368/370 R7533 signs. The unchanged table maps 208/208 and 364/369 signs. R7533 scores −4.493517 (best shuffled −5.925921, rank 1/1000). Both runs produce the same opening of the Warsaw request quoted above.
- These are local cross-letter replays. The first agent saw the R7533 page layout and group overlap before fixing the key on R7532. The first and blind hashes preserve the recorded inputs. No external registration or timestamp supports the order.
- Run `python3 -I replay.py` to reproduce the working text and count sure groups. To reproduce the scored runs, add `--version first --corpus /path/to/corpus` and `--version blind --corpus /path/to/corpus` on separate runs. The optional score reads the eight byte-checked Project Gutenberg UTF-8 files listed in [the corpus manifest](evidence/corpus.sha256). Their editions are Gutenberg IDs 6000, 8119, 15201, 17473, 27062, 27081, 27178 and 27208. Exact texts may be fetched with the documented Gutenberg source URL form `https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt`. The script checks each hash before scoring.

## Remaining gaps

- R7533, first group, `d b 8 23`: the sign d occurs once and has no value - blocker: open-codes; the third letter, R7467, does not have the sign. The key sheet or a further letter would settle it.
- R7533, fifth group: the signs are clear and the table gives `zwawosc`, *żwawość*, liveliness. "There is a stir in Spiš" is possible, but the first word of the sentence is the one with d, so the sense cannot be checked and the group is not counted - blocker: open-codes.
- Nine groups hold a slip of the writer's: pros[z]ę, cosięi[e]y, [oznaymiec], [g]dyz, corrected by the pencil reader, and i[oba]czenia, um[kn]ął, w[g]ury, [i]ezeli, utr[z]ymywała, corrected only by us. They are in the reading in brackets and outside the count - blocker: no-key-material; the image shows what the writer wrote.
- The pencil reader's name and date are unknown. The year of R7533 is inferred - blocker: no-key-material; neither is on the sheets.
- The Stasiewicz study was not inspected - blocker: needs-physical-access. Earlier catalogue searches did not identify it as an edition of these letters.

The 12 December all-state GitHub search found no issue or pull request for either record or the shelfmark. The Sanguszko and catalogue searches returned the separate R7523 and R7516 work. The upstream target tree and full claims thread had no reservation or matching target.

## Transcription doubts

- Sign g, 9 with a looped tail (nine groups with b: R7532 *corobic, bydz* twice; R7533 *wlubowli, odebrano, przebiera, zabrali, zeby, zebys*) - read: b in these nine, m elsewhere; checked: image, decode, transcription; on 2 January 2027 an AI agent who knew the reading compared, enlarged, 8 of the nine with 18 places read as m: a looped tail in all, no steady difference. The blind copyist of 1 January wrote g in all nine. The shape does not decide; the word does, and in *bydz* the pencil reader's b over m.
- Sign 14 (R7533 *ołykę, um[kn]ął, zmiłuy, utr[z]ymywała*) - read: ł; checked: image, decode, transcription; the blind copyist of 1 January, without key or reading, has 14 in all four places with no second shape. The value comes from the words and is the same in all four.
- Sign 1 (R7532 cipher line 7, once) - read: f, `figurą`; checked: image, decode, transcription; the blind copyist has 1, with l as second shape. The pencil reader wrote *figu[rą]*. No other place in these letters tests it.
- 6 or b, in *iachcę* (R7532) and *harmaty, przyiechac* (R7533) - read: 6, which is h; checked: image, decode, transcription; the blind copyist puts 6 first each time, by the bent top with its hook, and b second. With b, which is i, none of the three is a word. For *zchonorem* see below.
- Last sign but one of cipher line 1, R7532 - read: h, which is t, in `stanąc`; checked: image, decode, transcription; the blind copyist has h first, by the open left side, and b second.
- Third sign of the Warsaw group (R7532 cipher line 2) - read: p, `warszawie`; checked: image, decode, transcription; the first reader had r, the second a descending stroke like p, and the pencil supports p.
- Faint third sign of `36 4 6 k` (R7532 cipher line 4) - read: 6; checked: image, decode, transcription; so in the first reading, and the pencil refers to honour. The first blind copy does not have it; that of 1 January has 6, with b as second shape.
- Overwritten sign after `18 b` (R7532 cipher line 7) - read: 8; checked: image, decode; the blind copyist of 1 January puts 8 first, then f and k; see the count.
- Sign at the cut edge (R7533 end of cipher line 3, continued `g b` on line 4) - read: f, `dniami`; checked: image, decode, transcription; the blind copy has f with no certain divider, the frozen first reading 8 and a separator. The full-size image shows the loop, tail and dot of f.
- Extra 36 of the first transcription (R7533 cipher line 12) - read: not there, `69 h 88 r g`, which gives `utrymywała`; checked: image, decode, transcription.

The blind file uses its first-listed alternatives for replay, while its annotation records both alternatives and damaged signs. Both initial transcriptions and their original scores are retained in [evidence](evidence).

## Additional statistical check on the second letter

The repository's validator returned **pass** on the literal R7533 transcription. The [alignment](validation.tsv) gives all 369 signs, with the one unknown sign and all apparent copying errors kept. Using the pl-1790 model, the 368 assigned positions scored −2.461, against a maximum of −4.447 among 200 random keys and −3.841 among six refits to shuffled texts. The optimizer reached −2.533 from a random key on the real text. This is a check after the reading. It tests whether the unaltered key gives Polish-like sequences. It cannot settle the date or any individual gap. Build the model with the repository's lang.build_pl1790 and run python docs/_validate.py sanguszko444 to repeat it.

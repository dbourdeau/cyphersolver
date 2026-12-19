# MIR 95420 · radio 159 for Krasin via Reval

**Decoded, not read.** The fragment relays an extract from an order of the Northwestern Army. The order describes the limits of a rear area near Narva. The 21-column key gives only **10 exact words in 61 estimated slots**. The newspaper supports the identification of the order. It cannot supply the sender's words.

[Original tape](original.txt) · [Collation](transcription.txt) · [Order](key.json) · [Unedited outputs](decryption.tsv) · [Word ledger](words.tsv) · [Russian fragments](reading.md) · [English](translation.md)

## The intercept

CAW-WBH, NDWP Division II, I.301.8.665/1, [PDF 105](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=105) and [106](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=106). Page 105 has 41 at upper left and 104 at upper right. The preceding sign-off belongs to 158. The next header gives no. 159, W 195, 10/12 at 21.50, Reval for Jurieff, Russian delegation, Krassine, number nine, MIR 95420. The packet and the newspaper support **1919**. On p. 106 Corporal Wilner reports that interference prevented further reception. The continuation is lost. Pages 107–108 carry other, numeric traffic.

## Comparison with the newspaper

The title and apparent date of the bulletin emerged in the fit rows. The [3 December 1919 issue of Вестник Северо-Западной армии, no. 135](https://commons.wikimedia.org/wiki/File:Вестник_Северо-Западной_армии._3_декабря_1919.pdf) was retrieved after the local key seal. See p. 1, lower right, *Изъ приказанія Сѣверо-Западной Арміи*, no. 18, Narva, 27 November. The order number comes from print. [National Library of Estonia, DIGAR](https://dea.digar.ee/?a=is&oid=vestniksevernoiarmii19191203&type=staticpdf).

The printed itinerary runs from the Narova through Narva, then along the railway and road. It continues with Ievve, Atsalam, Izak, Pungern, settlements on both sides of the road and the north shore of Lake Peipus. The corresponding part of the grid ends `uaselen?ymipuuk?xm?obestooun?scsosse?ap?atueasrve?nyibese?xo?uiskofo`. The tape has no secure equivalent of the printed preposition before “both sides”. It may spell “comma” where print has “and”.

The literal **`xfrankax`** between two damaged names has no counterpart in that list. No expansion is proposed. The earlier **`zeerzizx`** supports at most **[Berzin?]**. The person's identity and role remain uncertain.

The longest common subsequence of the 110 visible reserve letters and 84 letters from the printed road list through Чудского has length **55**. The comparison uses an unexpanded transliteration without inserting wire punctuation words or removing `xfrankax`. Internal review reported mean 37.18, SD 1.91, maximum 44 and **z = +9.32** among 2,000 random column orders. Its seed was not recorded. [vestnik.py](vestnik.py), fresh seed 9561, gives 55 again, mean 37.198, SD 1.900, maximum 44, **z = +9.37**. Neither sample produced an equal match. The review also found 49/84 on the 94 positions outside the final layout contest's fitting sets. These are post-seal comparisons with a source selected using the decoded title and date.

## Key and limits of the tests

**Key recovered from ciphertext-only.** The end of 95420 suggests 420 positions. Read the line-end repeat of ovvit once. This leaves 87 tape tokens, 419 letters including operator material. Omit the isolated lg. Treat etny lub / tnsyr / and vg lg as one unknown field each. Mask all short groups to five slots. Place a lost quintet before aukvi. The result has 385 letters and 35 blanks. Each entry of `send_to_plain` places the next transmitted block of 20 in its zero-based plaintext column.

Initial width and alignment screens used Russian language scores. The final annealing search used Russian Wikipedia and Soviet foreign policy documents IV in a noise-aware four-letter model. It masked rows 14–19 while fitting rows 0–13. The same order won 12 of 14 layouts. Training scored 0.3564 against a best 0.1051 in 20 shuffled refits. Keeping the repeat instead of inserting the gap leaves the same reserve. The exact loss site is uncertain.

The order was saved locally before scoring the reserve. Its five-letter score is negative, −0.523389, with z = +3.75 against random orders (4/10,000 as high). Seventeen of 210 single swaps improve those rows. None improves the full grid. Other widths could have used 106 of 110 reserve letters. At fixed width 21, excluding positions eligible for training across all 14 final layouts leaves 94, z = +3.75 (3/10,000). The order of events rests on the contributor's record. These conditional tests have no public freeze or registered held-out status.

### Groups kept out of the search

All six irregular fields below were replaced with blanks before the width screens. Their letters had zero exposure in these fits. Alignments and proposed spellings were chosen afterwards. The following are the internal review's spot comparisons, not new key assignments or blind word scores. The grid keeps all 30 blanks of these six fields (35 with the lost quintet before aukvi).

| Field | Column and rows, zero based | Agreement with proposed letters |
|---|---|---|
| oaiy | 7, 5–9 | 4/4 with o a – i y, including the end of tretiego |
| ydev | 19, 5–9 | 3/4, suggesting kovychki and nachdivom |
| gses | 0, 10–14 | 2/4, including the second s in the proposed shosse |
| rmii | 13, 15–19 | 3/4, including the i in punktami |
| etny lub / tnsyr / | 2, 15–19 | 3/4 for etny, with r in the alternative supporting severnyi |
| vg lg | 10, 15–19 | 2/4, the two g positions in Pungern and bereg |

The four short groups total 12/16 and the last three reserve fields 8/12. They overlap at rmii. Internal review found zero ties or wins in 100,000 empirical-letter draws for each comparison. Those draws do not account for choosing alignments or readings. The printed correspondence carries more weight.

## Word count and reproduction

There are 41 fit slots, one crossing the cut and 19 reserve slots. The exact fit words are `prikaza po v vestnike ot reka narvy narva zapiataia`. **Only `obe` is exact in the reserve.** The other 51 slots are holes. Generic replay counts the visible letters of franka too. The ledger leaves the unexplained word out of the numerator. The internal review reported 22/61 within one letter and 27/61 supported in context by print, including nine reserve words. Neither figure enters the read share. The copy error rate is substantial, with 195/263 visible matches in the review's proposed order passage. That alignment is editorial.

Run `python replay.py`, `python vestnik.py` and `python validate_columns.py` here. The stock substitution test in `docs/_validate.py` does not fit a transposition. The adapter uses its annealer and effort on whole columns with the Stomoniakov five-letter tables. Six shuffles preserve the masks and refit the order twice each. Across the full block the original scores +0.406233 versus a best refit of +0.05773. The collation scores +0.383635 versus +0.04466. Two random starts on the actual collation reached only +0.14379. This limited control does not reproduce the entire layout search.

## Transcription doubts

- PDF 105, cipher line 2, group 7, about 56% from the left and 53% from the top - read: czete for ezete - checked: image, decode, transcription. The first type has an open bowl, unlike both e's. This is token 11 counting from one, index 10 counting from zero. It changes r10 c18 from e to c in `navovacob` and leaves the reserve unchanged.
- PDF 105, line 8, xaeuv, about 53% from the left and 90% from the top - read: xa[e/o]uv - checked: image, decode, transcription. Character three is overstruck. The working e agrees with the proposed naselennymi. The overstrike is unresolved.
- PDF 105, lines 2–8 - read: lg, rmii, etny lub / tnsyr /, vg lg, ydev, oaiy, gses and the repeated ovvit - checked: image, decode, transcription. Both visible copies and the Polish alternative marker remain in the transcript. The layout above is a hypothesis.
- PDF 106 after rasek - read: 9542[?] and an apparent continuation notice - checked: image, decode, transcription. The damaged close and operator's report are outside the grid.

## Remaining gaps

- Short, disputed and overstruck groups - blocker: illegible. Tape and print cannot distinguish all letters or place the lost group uniquely.
- Damaged personal name and xfrankax - blocker: needs-physical-access. No matching file copy or second reception was found. The newspaper omits both.
- Lost continuation - blocker: no-key-material. There are no received groups for that part in this witness.

## Escalation

- [x] siblings. Compared radio 1545 on pp. 99–100 and MIR 6212. The former shares the route but has another order.
- [x] clear-pages. Checked pp. 105–108, the preceding bulletin and the interference notice. No attached decipherment was found.
- [x] known-keys. No listed key for this block. The 8529 order gives −1.0076 on the reserve.
- [x] print. Compared the dated issue and searched other editions. [Searches and limits](PRIOR_ART.md).
- [x] key-rebuild. Varied width, group placement, repeated group and masks. The surviving rows support the order more strongly than the gap site.
- [x] retry. Rechecked all strips and tested the six masked fields. The c correction does not restore the missing delimiter.

## Credit and AI disclosure

Daniel Bourdeau catalogued the tape. The Polish intercept staff, including Cpl Wilner, recorded it. CAW-WBH supplied the scans and the National Library of Estonia preserved the newspaper. Credit to tttzqw with Gemini 4 Carbon for the Stomoniakov solver and corpus, and to Wikipedia contributors. Craig Vander Galien directed the work. OpenAI Codex recovered the order, located the issue and prepared the edition. Google Gemini reviewed the scans, checked the masked groups and compared the literal reserve with print. All model reviews were internal.

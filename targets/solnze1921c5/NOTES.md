# SOLNZE C5 · Berlin–Moscow four-figure traffic, February–March 1921 (9219, 663/2 p. 15)

Status: decoded, not read (17 of 56 strict words, 30.4%, across both decoded, not read documents: 17 of 50 in 9219 and 0 of 6 in 663-2-p15; no person has checked these readings yet)

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part. Key recovered from ciphertext-only (independent re-solution; `first_break: false`).**

George Lasry published modern decryptions of both telegrams under "SOLNZE table no. 5" on the WWI Cipher Repository (`ww1ciphers.com`), dated December 2026: [9219](https://www.ww1ciphers.com/m/2883) and [663/2 p. 15](https://www.ww1ciphers.com/m/2821) (checked 28 December 2026). We recovered the table independently from the figures of catalogue 9219 alone and checked it on the uncatalogued fragment on 663/2 p. 15, which played no part in the search.

- [Kopp No. 43, 8 March 1921, catalogue 9219](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=135) reports to Chicherin that in the first days of March about eight destroyers (*миноносцев*) and several cruisers of the `[?Allies]` sailed `[?out of]` Copenhagen toward Reval and `[?Kronstadt]`, that some more large vessels from other ports are expected to `[?reinforce]` the Allied fleet in the `[?Baltic]` Sea, that in Allied circles this is linked with the `[?events]` in `[?Kronstadt]`, and—through single-digit restorations—that material and `[?provisions]` `[?support]` for `[?Kronstadt]` from `[?Finland]` `[?is confirmed]`. Under the SOLNZE C4 strict ledger rule, 17 of 50 estimated cipher words meet `min_train_N >= 2` (29 selected literal words of length 3 or more; 36 of 48 content words exact; 15 of 50 strict and 25 selected literal on the unchanged blind transcription before ink re-checks).
- [Uncatalogued tail on 663/2 p. 15 middle](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=15) (Toruń sheet 1178, immediately above catalogue 6858 of 18 February 1921, also signed Stepanov) opens mid-word after `(pocz. brk) ......` and reads `[…] с {транспортом} [?военнопленных]. {Степанов}. […]`. It scores 0 of 6 strict under `min_train_N >= 2` (cells `81=т`, `61=с` appear once in 9219) and is classed **decoded, not read**.

## Sources and extent

Polish military listening sheets in the Centralne Archiwum Wojskowe (CAW-WBH), Warsaw, NDWP Division II, I.301.8.663, part 2. Toruń sheet 1548 (sheets IV–V, PDF pp. 135–136, fols. 243–244) carries catalogue 9219; sheet I of the same packet (p. 132) is marked `odpis. Boniewicz` (fair copy), not a duplicate intercept, and a pass across CAW 663/1, 663/2 and local NARA M316 rolls 40–42 lists found no second copy of 9219 or 663/2 p. 15.

| ID | Scans | Use | Strict / words | Holes | State | Subject |
|---|---|---|---:|---:|---|---|
| 9219 | [663_2 p. 135–136](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=135) | train | 17/50 | 33 | read in part | Kopp reports destroyers and cruisers sailing from Copenhagen toward Reval and `[?Kronstadt]`, expected naval reinforcements, and `[?provisions]` `[?support]` from `[?Finland]`. |
| 663-2-p15 | [663_2 p. 15 mid](https://web.archive.org/web/20200706011032id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_663_2.pdf#page=15) | blind holdout | 0/6 | 6 | decoded, not read | Headless closing fragment signed Stepanov concerning a transport of `[?prisoners of war]`. |

Across the complete edition **17 of 56 estimated cipher words** (30.4%), 39 holes (17 of 50, 34.0%, in 9219; 0 of 6 in 663-2-p15; both decoded, not read). On the unchanged blind transcription of 9219 before post-key ink checks, `replay.py` gives 15 of 50 strict under the edition training counts (17 of 50 under the blind transcription's own counts), 25 selected literal words, and 32 of 48 exact content words.

## Key and method

The last two digits of each four-figure group give row and column, ordered 1 through 9, then 0. Unlike SOLNZE tables C1–C4 (29 letters with `ь`), C5 runs each row for ten letters in the circular **28-letter** alphabet `абвгдежзиклмнопрстуфхцчшщыюя`, omitting `ь`, `ъ`, `й`, `ё` and `э`; plaintext is kept as sent without the soft sign (`ревел`, `восми`, `несколко`, `креисеров`, `ето`, `материалная`). The ten row starts (`r1..r9, r0`) are **ПШИБОСУТОВ** (no word or name has been identified for this string).

~~~
   0123456789
0  мвгдежзикл
1  шпрстуфхцч
2  дшщыюяабвг
3  тиклмнопрс
4  лбвгдежзик
5  чопрстуфхц
6  ыстуфхцчшщ
7  яуфхцчшщыю
8  ютуфхцчшщы
9  чопрстуфхц
~~~

**How the key was recovered.** Starting from the unmodified blind transcription of 9219 alone (321 clean consecutive pairs; 663-2-p15 played no part in the search), we ran seeded coordinate ascent (`controls.py`, 120 random restarts) over all ten cyclic row starts against the conditional Russian four-letter log-probability model trained on DVP SSSR II, III and V. On the 28-letter alphabet without `ь`, the search recovers all ten row starts `пшибосутов` directly (`-2.9031` nats/4-gram, beating the 29-letter C1–C4 alphabet at `-3.1566` and beating all 200 matched-effort shuffled-text solver controls), and the resulting fixed table opens blind holdout 663-2-p15 immediately (`-3.3721` vs `-3.6975` on 29 letters).

**Difference on row 8.** George Lasry's table on `ww1ciphers.com` gives the first letter of row 8 as `д` (`одежзиклмн`), whereas our table gives `т` (`ютуфхцчшщы`). Every one of the six row-8 groups in our transcription fits `т` (all four in 9219 and both in 663-2-p15, one of which is in the closing filler), while none of the four in 9219 fits `д`, and an independent blind transcription confirmed all six figures on enlarged native scans:

| Text & slot | Scan location | Group | Suffix | With `т` | With `д` | Word / context |
|---|---|---:|---:|---|---|---|
| 9219 #23 | 663/2 p. 135 L2 g9 | `7189` | `89` | `ы` | `н` | `вышли` (vs `вншли`) |
| 9219 #97 | 663/2 p. 135 L7 g12 | `5580` | `80` | `ю` | `о` | `[?союзников]` (`свюзников` vs `свозников`) |
| 9219 #105 | 663/2 p. 135 L8 g6 | `6486` | `86` | `ч` | `к` | `тчк` (vs `ткк`) |
| 9219 #174 | 663/2 p. 136 L5 g6 | `8281` | `81` | `т` | `д` | `флота` (vs `флода`) |
| 663-2-p15 #16 | 663/2 p. 15 mid L2 g3 | `3981` | `81` | `т` | `д` | `транспортом` (vs `транспордом`) |
| 663-2-p15 #45 | 663/2 p. 15 mid L3 g15 | `1789` | `89` | `ы` | `н` | closing filler `мытч` (vs `мнтч`) |

## Historical context

Kopp's 8 March 1921 dispatch parallels a more detailed report forwarded the next day by Chicherin to RVSR Deputy Chairman E. M. Sklyansky (and copied to Trotsky and Chief of Staff P. P. Lebedev), printed in *Кронштадтская трагедия 1921 г. Документы*, vol. 1 (Moscow: ROSSPEN, 1999), p. 329, doc. 271 ([docs.historyrussia.org/ru/nodes/76293](https://docs.historyrussia.org/ru/nodes/76293), RGVA f. 7, op. 2, d. 530, l. 130). That memo cites a Berlin report of 14 Allied warships (8 destroyers, four-funnel armoured ships, British cruiser *Castor*, and French small cruisers *La Marne* and *La Somme*) sailing from Copenhagen toward Reval and Kronstadt on 2–5 March, whereas 9219 omits ship names and total strength, adds that further large ships are expected from other ports, and adds the closing clause on support from Finland. Red Army Commander-in-Chief S. S. Kamenev wrote in red pencil on 10 March: *"After five days they should already have shown up."* No British or Allied naval squadron intervened at Reval or Kronstadt during the March 1921 rising: the eastern Gulf of Finland was frozen solid, Britain signed the Anglo-Soviet Trade Agreement on 16 March 1921, and Paul Avrich (*Kronstadt 1921*) notes that contemporary reports of Allied warships bound for Kronstadt were unsubstantiated rumours.

## Post-key ink checks on 9219

Twelve groups on 9219 were initially updated after the key was known; an independent blind scan review confirmed eleven of the twelve against sure examples of the same clerk's hand and reverted slot 49 (`6703` → `6753` undone back to `6703`, because the malformed third digit lacks the horizontal top flag of `5` seen in `6753` at slot 149):

| Slot | Location | Before key | Final | Letter change | Review verdict & reason |
|---:|---|---:|---:|---|---|
| 28 | p. 135 L2 g14 | `4286` | `4206` | `ч` → `з` | Kept: open oval `0`, not figure-8 `8` (`[?из]`). |
| 48 | p. 135 L4 g6 | `5209` | `5208` | `л` → `к` | Kept: closed figure-8 `8`, not `9` (`[?Кронштадт]`). |
| 49 | p. 135 L4 g7 | `6703` | `6703` | `д` (reverted) | Undone on review: third digit lacks horizontal top flag of `5` (`[?Кронштадт]`). |
| 53 | p. 135 L4 g11 | `4920` | `4930` | `д` → `т` | Kept: double-curved `3`, not `2` (`[?Кронштадт]`). |
| 56 | p. 135 L4 g14 | `7653` | `7853` | `р` → `р` | Kept: prefix `8` (suffix `53` stays slip for `т`). |
| 58 | p. 135 L5 g2 | `7009` | `7008` | `л` → `к` | Kept: closed figure-8 `8`, not `9` (restores `около`). |
| 101 | p. 135 L8 g2 | `5.92` | `5?32` | `п` → `к` | Kept: reception dot + curved `3` (`[?союзников]`). |
| 123 | p. 136 L1 g10 | `8012` | `8022` | `р` → `щ` | Kept: 4.5× exemplar check against `1229`/`3226` confirms top curl and baseline foot of `2` (restores `еще`). |
| 166 | p. 136 L4 g12 | `9393` | `9333` | `р` → `л` | Kept: three identical curved `3`s (`[?усиления]`). |
| 211 | p. 136 L7 g14 | `1592` | `1532` | `п` → `к` | Kept: double-curved `3`, not `9` (restores `союзнических`). |
| 225 | p. 136 L8 g14 | `8999` | `8979` | `ц` → `ю` | Kept: crossed `7`, not `9` (restores `считают`). |
| 324 | p. 136 L15 g14 | `9391` | `9331` | `о` → `и` | Kept: open-left curved `3` matching 2nd digit `3` (`[?Финляндии]`; stays a hole due to clear `0195`). |

On 663-2-p15, Pass 2 fixed slot 47 (`1517` → `1567`, closing filler) before decoding, a 3× zoom check confirmed slot 5 (`2217` → `2227`, headless opening `[…]`), and the independent blind transcription corrected slot 30 (`8690` → `8630`, open-left `3`, restoring exact `тчк`).

## Checks and limits

The Russian four-gram validation passed on all 374 assigned suffixes (-2.938, best of six shuffled refits -3.767, random keys max -5.569). The artificial control scored -3.91 (underdetermined). On blind holdout 663-2-p15 (`scores.py`, `transfer.json`, 46 clean units, 43 windows), the fixed table beats all 1,999 restricted shuffles, all 1,999 redeals and all 1,999 alphabet permutations (mean log-likelihood -3.199 vs max shuffle -3.6291; interior 6 windows excluding 9219 trigrams: -2.0976, 4/1,999 shuffles, 1/1,999 redeals, 0/1,999 alphabet permutations). On 200 fixed-key shuffles and 200 random 28-letter keys, both 9219 and 663-2-p15 score 0/200 on four-letter log score and 0/200 on the DVP II+III+V word lexicon.

## Reading conventions and replay

Follows the SOLNZE C4 edition rules without modification. Each `texts/<id>/` subfolder holds `tape.txt`, `division.tsv`, `decode.tsv`, `ru.txt` and `en.txt`. Opening and closing four-letter filler blocks (`плчо`, `уоты`, `мытч`) are marked `~<raw> ?` (`[…]`) and count as holes. Strictly counted words require length 3 or more, intact four-digit fields, no repairs, and `min_train_N >= 2` from `9219`. In the readings, braces (`{word}`) mark literal words with a rare cell or shorter than three letters; neither counts as read. In 9219, slot 4 (`8791` = `о`) is kept inside the four-letter opening filler `плчо` (matching four-letter closing `уоты` and the four other omitted `в` prepositions; it could alternatively be a slip for `01 = в`), five-digit `11131` at slot 27 renders `?` (`[?из]`), and `8003` (`д`) at slot 253 is restored to adjacent `04 = е` (`[?Кронштадте]`). In 663-2-p15, telegraphic single-`н` `военопленых` is marked conservatively as `[?военнопленных]`. See [the searches](PRIOR_ART.md).

Run `replay.py` and `ru_validate.py` (with and without `--control`), and with DVP `II.txt`, `III.txt` and `V.txt` in `DIRECTORY`, run `controls.py DIRECTORY` and `scores.py DIRECTORY` from the repository root.

## Transcription doubts

- 9219 (CAW I.301.8.663/2 pp. 135–136, cat #9219) - read: see tape.txt and decode.tsv; checked: image, decode. Eleven confirmed post-key ink fixes and one reverted fix (`6703` at slot 49) are tabulated above; remaining slips (`8791`, `6703`, `7853`, `3201`, `2028`, `8003`, `1610`, `5032`, `3195`, `8027`, `1897`, `0195`), five-digit `11131` and dotted groups (`5?32`, `801?`, `18?1`, `52?1`) are confirmed verbatim on enlarged scans.
- 663-2-p15 (CAW I.301.8.663/2 p. 15 middle) - read: see tape.txt and decode.tsv; checked: image, decode. Slot 5 (`2227`, headless opening), slot 30 (`8630`, exact `тчк`), and slot 47 (`1567`, closing filler) verified on enlarged scans.

## Remaining gaps

- 9219 - blocker: illegible. Three reception dots (`801?`, `18?1`, `52?1`), five-digit `11131`, and eight content words with clearly inked single-copy slips survive on the sole Toruń copy with no second witness.
- 663-2-p15 - blocker: illegible. The intercept begins mid-word after `(pocz. brk) ......`, losing the opening; `военопленых` uses single-`н` telegraphic spelling.
- First digit pair and end fillers - blocker: no-key-material. No operating instructions explain the first two digits of each group or the four-letter fillers.
- Period readings - blocker: needs-physical-access. TNA HW 12/20–25, NARA RG 457 6707N and Russian foreign-ministry archives remain offline.

## Escalation

- [x] siblings — screened all 1,286 pages of CAW I.301.8.660/1–7 and 663/1–2 and local 4-digit corpora against C5; only 9219 and 663-2-p15 open.
- [x] clear-pages — checked adjacent headers, endorsements and sheet I (`odpis. Boniewicz`); no second copy of 9219 located in CAW 663/1–2 or NARA M316 rolls 40–42 lists.
- [x] known-keys — tested published SOLNZE C1–C4 and CAW 631 solved-cipher books; none opened 9219 or 663-2-p15.
- [x] print — checked DVP SSSR II–VI, Moskva–Berlin, Polish print index and *Кронштадтская трагедия 1921 г.* (doc. 271 is a parallel Chicherin memo, not 9219).
- [x] key-rebuild — recovered all ten row starts freely from unmodified Blind Pass 1 of 9219 alone and verified blind transfer to 663-2-p15.
- [x] retry — re-examined every non-exact word, prior fix and row-8 group on enlarged native scans with an independent blind re-transcription; remaining corruptions stay marked.

## Credit and disclosure

George Lasry published modern decryptions of both 9219 ([ww1ciphers.com/m/2883](https://www.ww1ciphers.com/m/2883)) and 663-2-p15 ([ww1ciphers.com/m/2821](https://www.ww1ciphers.com/m/2821)) under "SOLNZE table no. 5", dated December 2026 (checked 28 December 2026). Craig Vander Galien contributed this independent ciphertext-only recovery, transcription and edition. Daniel Bourdeau catalogued 9219 and published the earlier [Kopp study](https://cyphersolver.com/kopp1921.html). Thanks to CAW-WBH, the Internet Archive, the editors of DVP SSSR and *Кронштадтская трагедия 1921 г.*, and the SOLNZE C1–C4, Rewolucja, NATISK, Konsul and Stomoniakov contributors for the replay and Russian validation tools.

AI disclosure. Claude Code and Google Gemini assisted with transcription, ciphertext-only recovery, controls, adversarial review and packaging. All model checks are internal. No person has checked these readings yet.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Brodovsky, Berlin, CAW-WBH, I.301.8.663/2, p. 15, February 1921 (and 1 further messages)](https://www.ww1ciphers.com/m/2821) (his count: deciphered). 86% of his words stand without brackets; our key on our transcription gives 57% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

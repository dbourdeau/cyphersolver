# verulano1514: two Sforza letters on the bishop of Veroli, Milan, about 1513-1515 (ASMi cart. 1598 nos. 26 and 79; DECODE R5500, R5553; catalogue 2636)

Status: in progress. **Read in part** (method: key recovered from ciphertext-only; contributed). R5500 and R5553 deciphered with one key that Jakub Frąckiewicz (KubaFracek, issue #2583, 17 Dec 2026) recovered from the ciphertext alone, with Claude; the key recovery was re-run independently from the ciphertext by the review of #2583 and reached the same text. R5500 207 of 229 cipher words unmarked (90.4 %), R5553 211 of 262 (80.5 %): R5553 has lost its right edge and part of its foot. Not written up yet: the Swiss editions (Eidgenössische Abschiede, Peter Falck's correspondence) are still to be searched for parallel text. Folded in on 17 Dec 2026 by an intake agent for the maintainers.

**The year in the folder name (1514) is inferred.** Neither letter is dated. The people fit the years of Duke Massimiliano Sforza (Milan lost in autumn 1515) and Ennio Filonardi's nunciature in Switzerland (1513-1517, by the Historical Dictionary of Switzerland as cited by the contributor; that page was not opened here). So about 1513-1515, the contributor's inference; 1514 is the middle of that range, nothing more.

**The readings come from one AI-assisted reader** (the contributor, with Anthropic Claude, who made the sign lists from the DECODE images). There is no blind second transcription. Row 1 of R5500 was checked on the image by the review of #2583; R5553 was not checked on the image by anyone here.

## The documents
- **R5500:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, Potenze sovrane, Cancelleria segreta, Chiavi e cifrari, cart. 1598, no. 26 ([DECODE R5500](https://de-crypt.org/decrypt-web/RecordsView/5500)). One page, 23 rows. Several writers (*siamo stati*), unsigned, undated.
- **R5553:** the same cartella, no. 79 ([DECODE R5553](https://de-crypt.org/decrypt-web/RecordsView/5553)). One page, 32 rows; the right edge is torn away along rows 1-17 and a large hole cuts rows 28-31. One writer, unsigned, undated.
- Both are catalogue 2636 (family I of `targets/sforza1598/`, split from catalogue 1311 on 14 Nov 2026). That is the whole entry; no split needed.
- DECODE images are not reproduced here.

## Files
- `r5500_signs.txt`, `r5553_signs.txt`: the contributor's sign lists (copies of `outside_KubaFracek_2026-12-17/signs_r5500.txt` and `signs_r5553.txt`, identical to the blocks of the issue). `{...}` clear text on the leaf, `[...]` hole, blot, loss or deletion, `?` doubtful sign, `!` a sign taken as a null by its place.
- `key.tsv`: the key (94 labels; a copy of his `key.tsv`).
- `r5500_decryption.txt`, `r5553_decryption.txt`: the unedited key output, nulls left out, gaps as `[..]`, written by `decode.py` (`python decode.py key.tsv r5500_signs.txt r5500_decryption.txt`). Equal to the decode rows of the issue on all 23 and 32 rows (17 Dec 2026, letters compared with spaces and case dropped).
- `reading.md`: his reading of both letters with marks, summary, English, remaining doubts, date and people; `translation.md`: the English alone.
- `outside_KubaFracek_2026-12-17/`: his files, unchanged (experiment exp37_sforza_verulano and docs/sforza_verulano.md at commit 251528a74feda48cbf0b76e5b4518faf4a6f2357), MIT licence (README there).

## The cipher
A homophonic substitution of about 90 signs, most of them two ordinary letters written together (`ab`, `ca`, `op`, `es`, with small superscripts: m², mˢ, p°). Each common letter has several signs. A few signs stand for *ll*, *ff*, *ss*, *et* and *loro*. Six code signs stand for people or places: `R//` (*[V. Ex.]*, probably the person addressed), `Q2` (*[papa]*, probably the Pope), `dolus`, `mq` (the men spoken to, perhaps the Swiss), `Lxo` (a place or lord to be sent troops) and `Pet` (*[P.]*); the last four are not explained. Marks read as nulls: `O.` at the head of both letters, and `li`, `la`, `Lu`, `Li`, `lu`, `///`, at the start of sentences. `--measure --drop-first`: R5500 917 tokens, 85 distinct, IC 0.0315 (a homophonic system); R5553 1,039 tokens, 79 distinct (the tokens include clear words and gap marks; the review's decoder counts 914 and 1,015 signs).

**gn written with u-signs.** All 12 places where the reading has *gn* (*monsig[n<u]ore*, *compag[n<u]ia*, *cog[n<u]osce*, *Mag[n<u]ifico* ...) carry one of the four u-homophones (`ma` 4, `tx` 4, `y` 3, `X+` 1; review of #2583). The decode has no *gn* at all. Since all four homophones are used so, it is not one mis-valued sign but a habit of the encipherer, most likely reading a draft where n and u are both minims. The reading marks every place `[n<u]`, and they are counted as marked (holes) below.

## 17 Dec 2026: contributed reading (issue #2583)
- **Key recovery (contributor).** Simulated annealing on four-letter runs of Renaissance Italian, several signs allowed for each letter; the values come from R5500 and then read R5553 as well; the rare signs (some 14 seen once) were set by hand from the words. His control: letter pairs of three other Sforza editions score the two decodes at −2.35 a letter; the best of 200 keys with shuffled values −3.42.
- **Reproduced (review of #2583).** The reviewer's own decoder on the issue's key and sign rows gives his decode on 23 of 23 rows of R5500 (914 signs, 81 labels, 3 nulls, 3 holes, 4 doubtful) and 32 of 32 of R5553 (1,015 signs, 73 labels, 7 nulls, 24 gaps or holes, 4 doubtful). No sign lacks a value. Re-done here with `decode.py` (17 Dec 2026): every row equal, and his edition departs from the decode only at marked places (letters compared row by row with `[x<y]` taken as the cipher's y).
- **Independent ciphertext-only re-run (review of #2583).** Simulated annealing, one letter per sign, a 4-gram model of Renaissance Italian built from `lang/corpora` (it-renaissance, it-quattrocento-tuscan, it-nunziature, Roman numerals removed), a unigram KL penalty, random starts, his values not used; the 6 code signs dropped; R5500 and R5553 run together (1,909 signs, 88 labels). All 6 restarts converge to the same text, 97.3-97.8 % sign agreement with his key (1,806-1,815 of 1,856 signs), 59-62 of 74 single-letter labels equal; the labels that differ are rare ones (several seen once). Solver output begins *siamostaticonloepiscopouerulanoelqualserecomandaadetdiceculacualctamandazanouamenteanciperasonoelcardinalede...*. Under that model the solver's key scores a little better than his (−2.160 against −2.218 a sign), as expected: his multi-letter values and nulls are cut to one letter there, and his rare-sign values follow the words. A run on R5500 alone with fewer iterations (4 × 300k) did not converge (39 % at best). The script is in the review's scratch folder and is not kept in this repository.
- **Image.** R5500 row 1 checked by eye on the full-resolution DECODE PDF (1817 x 2470) by the review: `O. li la 7o hb ab mx op 8o vo bb p0 h- ca q ms Kb o// dx r// 12 7o br q db n2 ...` fits. Nothing else checked on the image.

## Count (17 Dec 2026, from the bold cipher text of `reading.md`, review of #2583)
- **R5500:** 229 cipher words. 207 plain; 8 code tags (`[V. Ex.]` 4, `[papa]` 2, `[dolus]` 2); 12 with supplied or corrected letters (5 of them the gn habit); 2 holes. Unmarked 207 of 229 = **90.4 %**. Read share by other counts, for comparison only: 212 of 229 (92.6 %) if the gn habit is taken as the writers' spelling; 215 (93.9 %) if the code tags count as read; 220 (96.1 %) with both, the review's figure for "read at the bar, narrowly". The 95 % bar counts probable codes and corrected letters as holes (README Conventions, 19 Nov 2026), so R5500 is *read in part* here.
- **R5553:** 262 cipher words. 211 plain; 11 code tags; 25 with supplements (7 the gn habit); 15 holes along the torn right edge and in the hole at rows 28-31. Unmarked 211 of 262 = **80.5 %**. Read in part.
- **Together:** 418 of 491 = 85.1 %.

## Content
- **R5500.** Several writers have been with the bishop of Veroli, who commends himself to [V. Ex.]. The cardinal de' Medici and Giuliano have sent him to Gorio, as their man. As Gorio is ill, he may go back to Rome. The [papa] has written to the cardinal of Sion (Sedunense) what his mind is, and his lordship has it handled by messer Constantio and messer Petro Falco; they are to offer a larger pension than [V. Ex.] gives; he will take twenty thousand of them into his pay and give back Parma and Piacenza. The writers judge that Gorio has been bribed by [dolus].
- **R5553.** One writer, in long talk with the bishop of Veroli at Vigevano with "our most illustrious lord": the Pope's commission, the cardinal de' Medici and the Magnificent Giuliano "who think they govern the world", the choice of lord Prospero as captain, the opposition made to the [mq], Gorio's letters to the Pope, the cardinal and Giuliano, and the request to send five hundred men-at-arms and five thousand foot to [Lxo]; the writer begs to be kept secret.
- **People (the contributor's inferences, marked as such):** *episcopo Verulano* the bishop of Veroli, taken for Ennio Filonardi; *monsignore reverendissimo Sedunense* the cardinal of Sion, Matthäus Schiner; *Petro Falco* very probably Peter Falck of Fribourg; *Constantio* not identified; *Prospero* probably Prospero Colonna (surname not written); *Gorio* a man of the Medici, Goro Gheri suggested by name and not asserted. None of this was checked in a source here.

## Open questions of sense (words read, sense unclear; not holes)
- R5500 row 3 *Anzi pera sono* (taken as "it is"); rows 13-14 *la pa praticre* (taken as *la fa praticare*); *vello intende*; rows 17-19, who gives Genoa to whom; *he ricerchava*. The contributor lists them; the review gave R5500 grade B for them.
- The nulls `li`, `la`, `Lu`, `Li`, `lu` stand at the start of sentences; they may be marks of a new sentence or have a meaning that is missed.

## Remaining gaps
- R5553: 15 holes along the torn right edge (rows 1-17) and in the large hole at rows 28-31, and the long supplements there (*[cardina]le*, *pa[rteci]patione*, *preg[o la Signo]ri[a V]ostra* ...) - blocker: illegible; physical loss: the paper is gone, no image can restore it
- code signs `dolus` (R5500 2, R5553 1), `mq`, `Lxo`, `Pet` without a value, and `R//` [V. Ex.] and `Q2` [papa] with probable values only - blocker: open-codes; a parallel text (the Swiss editions, below) or a sibling letter in the same key could fix them
- R5500 letters supplied where the cipher has none or a blot (*cu[m]*, *c[a]valcta*, *manda[ta]* blotted with an extra *z*, *Iul[i]ano*, *Geno[a]*, *nom[i]nare*) and R5553 *Pr[o]spero* on a corrected place - blocker: workable; each place to be looked at on the DECODE image (login) by a second reader
- the gn habit (12 places, `[n<u]`) - blocker: workable; counted as holes until a reader decides on the image whether these are u-signs or a variant of n
- sign lists by one AI-assisted reader, R5553 not checked on the image at all - blocker: workable; a blind second transcription of a sample

## Escalation
- [x] siblings: R5500 and R5553 are the whole of catalogue 2636 and read with one key; R5553 reads with the key built on R5500. The other families of cart. 1598 (`targets/sforza1598/`) have other sign hands.
- [x] clear-pages: no clear page goes with either letter; the clear words on the leaves are part of the text (catalogue 2636 vetting, 14 Nov 2026).
- [ ] known-keys: the 93 key sheets of cart. 1598 and the 115 of cart. 1597 have not been compared with this sign set (catalogue 2636 key check); not needed for the letters, but a matching sheet would value the code signs.
- [ ] print: not searched. The Swiss diplomatic editions are the likely place for a parallel text: the *Eidgenössische Abschiede* for 1513-1515 and Peter Falck's published correspondence (volumes and editions not identified here), with any edition of Filonardi's nunciature papers; also Cerioni (1970). Neither the contributor nor this intake searched them.
- [x] key-rebuild: key recovered by the contributor; re-run independently from the ciphertext by the review of #2583 (97 % sign agreement, same text).
- [ ] retry: the supplied letters and the gn places to be retried against the image.

## Prior art
See `PRIOR_ART.md`. Nothing earlier known: the catalogue had the entry open; no repository hits for R5500, R5553 or *Verulano*; print not searched.

## Credits
Jakub Frąckiewicz (KubaFracek, Historical Cipher Decipherment Laboratory): sign lists, key recovery, reading and translation, with Anthropic Claude (issue #2583). Files copied under the MIT licence of his repository. DECODE: images (Milan State Archives).

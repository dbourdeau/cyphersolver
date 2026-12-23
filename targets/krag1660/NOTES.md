# krag1660 (Catalogue #5490, #5491, #5492, #5493): Frederick III's Chancery and Otto Krag / Gosche von Buchwaldt (The Hague, 1660)

Status: read in part (#5491 read at 20/21 = 95.2%; #5492 read in part at 41/47 = 87.2%; #5493 read at 15/17 = 88.2% under the short-text floor, 2 holes, using rebuilt key `K3` extended by `66=z` and 5 Stratum-2 codes in `key_5491_5493.tsv`, counting every repaired slip/uncertain word as a hole; #5490 Dispatch No. 12 remains `decoded, not read` at 303 of 500 words = 60.6% across Frames 21r-22l).

## Document and Archival Context

Catalogue #5490 is an undated 1660 Danish diplomatic dispatch (headed `12`, left margin `Otte Krag Buchwalt`) from King Frederik III's chancery in Copenhagen to the Danish envoys Otto Krag and Gosche von Buchwaldt in The Hague during the Dano-Swedish War (1658-1660). Shelfmark: Rigsarkivet, TKUA Speciel del, Nederlandene 8-27, Akter og dokumenter vedr. det politiske forhold til Nederlandene 1660-1665, Arkivalieronline unit 261375, frames 21r-22l, dispatch no. 12. Both pages are transcribed from full-resolution scans (`48900072` 4416x3436 and `48900073` 4435x3436, `983` numeric groups across `223` distinct types, plus 2 closing clear Danish lines on Frame 22l). A full sweep of adjacent frames `f10`-`f20` (`48900061`-`48900071`) and `f23`-`f29` (`48900074`-`48900080`) confirmed no contemporary clear copy or decipherment exists for Dispatch No. 12.

## Prior Work and Credits

Brice Dudout identified unit 261375 Dispatch No. 12 (lead 4015, Issue #1193: `Lead: Rigsarkivet TKUA Nederlandene 1660 (unit 261375) - Danish Hague cipher, letter A with clear copy, letter B unsolved`) and established the 1660 Danish Hague cipher family (`research/dudout_tkua_copenhagen_2026-12/buchwaldt1660/KEY.json`, 2 Dec 2026; unit 261383 `v360d`/`v361g` glosses). Both `new cipher` and `key or decipherment used` are credited to `dudout` in `profile.json`.

## Cipher System

Two-stratum numerical cipher with dot-separated groups and interspersed clear Danish/French words:

1. **Stratum 1 (1-99):** Three-series alphabetical homophonic substitution (`a-z`), with multiples of 5 (`5, 10, ..., 95`) as nulls (`63` letter homophones + `19` nulls = `82` entries, including `86 = l` and `92 = p`).
2. **Stratum 2 (100-2025+):** 3-4-digit Danish/French diplomatic nomenclator (`70` word entries + `2` inter-block C/D-gap nulls `500 = -`, `509 = -` = `72` entries in `key.tsv`). Word code order is sorted by first letter (grouping `u/v/w` together at `1978`-`2023`, giving `1` first-letter inversion and `14` adjacent intra-letter inversions, e.g. `175 alle` / `177 ald`).

## Letter A clear-to-cipher alignment and Issue #1193 provenance

Checking the full live GitHub Issue #1193 (body and all 5 comments, closed 10 Dec 2026), Brice Dudout mentions "about 75 code words" in prose for key `K3` while printing only `11` explicit code-word examples matching `key.tsv` (plus `176 alle` where `f08l:26` reads `175`) and no `<details>` table or K3 PR. Across our `72` Stratum-2 entries in `key.tsv` (`70` words + `2` inter-block nulls `500, 509`), the complete offline-checkable parallel transcription is bundled in `LETTER-A.md` and the `72`-row witness table in `LETTER-A-CODES.tsv` (including verbatim cipher+gloss snippets for external Rigsarkivet `261383` witnesses `532`, `589`, `876`, `1704`, whose scans are not in the repository):

| code | clear word | clear frame:line | cipher frame:line | #1193 |
| ---: | :--- | :--- | :--- | :---: |
| 150 | acceptation (`acceptation`) | f06r:10 | f08r:18 | yes |
| 170 | aff (`af`) | f06l:27 | f08r:03 | yes |
| 175 | alle (`alle`) | f06l:15 | f08l:26 | no |
| 177 | ald (`ald`) | f06l:06 | f08l:12 | no |
| 188 | Gesandter (`ambassadeurerne`) | f06r:02 | f08r:09 | yes |
| 190 | anden (`anden`) | f06r:16 | f08r:28 | no |
| 191 | andre (`andre`) | f06l:28 | f08r:04 | no |
| 206 | at (`at`) | f05r:25 | f07r:14 | no |
| 500 | [null] (`-`) | f06r:16 | f08r:28 | no |
| 509 | [null] (`-`) | f05l:07 | f09r:05 | no |
| 523 | de (`de`) | f05r:25 | f07r:14 | no |
| 524 | den (`den`) | f06r:01 | f08r:08 | no |
| 525 | det (`det`) | f06l:29 | f08r:05 | no |
| 526 | dennem (`denne`) | f06r:04 | f08r:11 | no |
| 532 | depute (`depute`) | 261380/261383 gloss | v358g:03 | no |
| 538 | deri (`der`) | f06l:06 | f08l:12 | no |
| 543 | deris (`deris`) | f06l:11 | f08l:20 | no |
| 551 | det (`dette`) | f06l:12 | f08l:21 | no |
| 589 | Engeland (`england`) | 261380/261383 gloss | v361g:01 | yes |
| 591 | Engelske (`engelske`) | f06r:01 | f08r:08 | no |
| 599 | en (`en`) | f06r:16 | f08r:28 | no |
| 606 | eftersom (`eftersom`) | f06l:06 | f08l:12 | no |
| 611 | ellers (`eller`) | f06l:25 | f08r:01 | no |
| 616 | endnu (`endnu`) | f06l:06 | f08l:13 | no |
| 623 | er (`er`) | f05l:08 | f09r:06 | no |
| 670 | Frandske (`franske`) | f06r:01 | f08r:08 | no |
| 709 | for (`for`) | f06l:26 | f08r:01 | no |
| 779 | Gottenburg (`gottenburg`) | f06r:03 | f08r:09 | no |
| 810 | giffue (`giffue`) | f06r:04 | f08r:11 | no |
| 845 | Hubert (`hubert`) | f06r:18 | f08r:31 | no |
| 860 | Hageske (`hage`) | f06l:29 | f08r:05 | yes |
| 861 | Holland (`holland`) | f06r:22 | f08r:38 | no |
| 876 | Holland (`holland`) | 261383 gloss | v360d:09 | yes |
| 877 | Hollandske (`hollandske`) | f06r:18 | f08r:31 | no |
| 878 | Hollenderne (`hollenderne`) | f06l:11 | f08l:20 | no |
| 887 | haffuer (`hafuer`) | f05r:19 | f07r:07 | no |
| 891 | hand (`hans`) | f06r:20 | f08r:35 | no |
| 914 | her (`her`) | f05r:20 | f07r:09 | no |
| 981 | deri (`i`) | f06l:06 | f08l:12 | no |
| 989 | icke (`icke`) | f05l:08 | f09r:06 | no |
| 1000 | indeholder (`ind`) | f06l:29 | f08r:06 | no |
| 1001 | ingen (`ingen`) | f06l:21 | f08l:34 | no |
| 1077 | kand (`kand`) | f05l:08 | f09r:06 | no |
| 1084 | komme (`komme`) | f06r:13 | f08r:21 | no |
| 1090 | Kongen (`kongen`) | f06l:27 | f08r:03 | yes |
| 1097 | kunde (`kunde`) | f06r:12 | f08r:21 | no |
| 1173 | ligemaade (`ligemaade`) | f06r:12 | f08r:20 | no |
| 1242 | med (`med`) | f05r:20 | f07r:08 | no |
| 1252 | Mens (`mens`) | f06l:06 | f08l:12 | no |
| 1253 | meget (`meget`) | f06r:17 | f08r:29 | no |
| 1269 | mod (`mod`) | f06r:19 | f08r:34 | no |
| 1316 | nu (`nu`) | f05r:20 | f07r:08 | no |
| 1341 | oc (`oc`) | f06r:01 | f08r:08 | no |
| 1345 | deroffuer (`offuer`) | f06r:05 | f08r:12 | no |
| 1355 | derom (`om`) | f06r:06 | f08r:13 | no |
| 1375 | os (`os`) | f06r:05 | f08r:12 | no |
| 1441 | paa (`paa`) | f05r:20 | f07r:08 | no |
| 1702 | Sverrig (`sverrig`) | f06l:27 | f08r:03 | no |
| 1704 | Suenske (`suenske`) | 261383 gloss | v361g:01 | yes |
| 1717 | saa (`saa`) | f05r:19 | f07r:07 | no |
| 1725 | sagen (`sagen`) | f06l:06 | f08l:12 | no |
| 1744 | sig (`sig`) | f05r:25 | f07r:14 | no |
| 1776 | som (`som`) | f06r:04 | f08r:10 | no |
| 1835 | Trondhiem (`trondhiem`) | f06l:28 | f08r:04 | no |
| 1873 | tid (`tid`) | f05r:20 | f07r:08 | no |
| 1874 | til (`til`) | f06r:03 | f08r:09 | yes |
| 1899 | tractat (`tractat`) | 261375-dispatch12 dispatch12 | p1_L08/p1_L11 | no |
| 1978 | wed (`wed`) | f06r:15 | f08r:25 | no |
| 1984 | were (`were`) | f06l:30 | f08r:07 | yes |
| 1989 | uden (`uden`) | f06l:20 | f08l:33 | no |
| 2000 | woris (`woris`) | f06r:09 | f08r:13 | no |
| 2023 | wilde (`wilde`) | f06l:27 | f08r:03 | yes |

## Pre-Registered Holdout, Shuffled-Refit Control, and Reading Check

- **Pre-Registered Holdout (`verification/RESULT_v1.json`, untouched):** The pre-registered blind holdout on `p1_L31..p1_L40` **failed** (`lex = 0.1466` vs controls mean `0.0985`, `z = 0.81`, best control `0.4046`, bar `0.5546`, `NOT VALIDATED`). `tools/holdout/check.py krag1660` confirms manifest/commit integrity (`result: valid`).
- **Post-Hoc Expansion:** After the pre-registered holdout failed, `key.tsv` was expanded post hoc to `154` entries (`70` S2 words + `2` inter-block nulls + `82` S1), yielding canonical `replay.json` share `303 of 500` words (`60.6%`, `197` unread, `0` unmarked, `0` dropped; units `686/883` = `77.7%`).
- **Shuffled-Refit Control (`docs/_validate.py`, `da-modern`):** `883` read tokens (`100` unread), `134` types (`6.59` tokens/type), score `-2.804` vs random keys mean `-4.318` (`z = 9.1`, `p = 0.005`), verdict `underdetermined`. Crucially, **the shuffled-refit control scored higher than our key (`z = -2.6`, `p = 1.0`, mean `-2.708`)**. Accordingly, `statistical test` is omitted from `profile.json` `outcome.verification`, key evidence rests on the direct parallel clear-to-cipher witnesses, and Letter B remains `decoded, not read`.
- **Exact Verbatim Upstream `docs/_check_reading.py` Output (`main` commit `b4168df879`, isolated run without `lang/lexicons/`, matching `dbourdeau`'s review environment):**

```text
# python -B docs/_check_reading.py krag1660
not a reading  0.0  0/51 sentences  holes 0.669  None reading  tr=y  decryption.txt  [decoded, not read]
not a reading  0.0  0/43 sentences  holes 0.911  None reading  tr=y  reading.md  [decoded, not read]
target: clean share 0.0, worst rigsarkivet-tkua-261375-f21r-f22l 0.0, shapes {'reading': 1}, translated 1/1, plus 1 decoded, not read

# python -B docs/_check_reading.py --file decryption.txt
{
 "lang": null,
 "coverage": 0.0,
 "shape": "reading",
 "sentences": 51,
 "clean": 0,
 "clean_share": 0.0,
 "words": 711,
 "hole_rate": 0.669
}

# python -B docs/_check_reading.py --file reading.md
{
 "lang": null,
 "coverage": -1.0,
 "shape": "reading",
 "sentences": 43,
 "clean": 0,
 "clean_share": 0.0,
 "words": 530,
 "hole_rate": 0.911
}
```

- **Exact Verbatim Upstream `docs/_check_reading.py` Output (`main` commit `b4168df879`, full repo checkout with `lang/lexicons/*.json.gz` unpacked, cross-language fallback):**

```text
# python -B docs/_check_reading.py krag1660
not a reading  0.118  6/51 sentences  holes 0.215  None reading  tr=y  decryption.txt  [decoded, not read]
not a reading  0.047  2/43 sentences  holes 0.491  da reading  tr=y  reading.md  [decoded, not read]
target: clean share 0.118, worst rigsarkivet-tkua-261375-f21r-f22l 0.118, shapes {'reading': 1}, translated 1/1, plus 1 decoded, not read

# python -B docs/_check_reading.py --file decryption.txt
{
 "lang": null,
 "coverage": 0.0,
 "shape": "reading",
 "sentences": 51,
 "clean": 6,
 "clean_share": 0.118,
 "words": 711,
 "hole_rate": 0.215
}

# python -B docs/_check_reading.py --file reading.md
{
 "lang": "da",
 "coverage": 0.539,
 "shape": "reading",
 "sentences": 43,
 "clean": 2,
 "clean_share": 0.047,
 "words": 530,
 "hole_rate": 0.491
}
```

Because `docs/_check_reading.py` reports `not a reading` and unanchored nomenclator codes still break sentences into phrases (canonical `replay.json` share `303 of 500` words = `60.6%`, `197` unread), this target is classified as `not read` (`decoded, not read`).

## Transcription doubts

- `89` (p1_L05) - read: 89; checked: image, decode, transcription; corrected from 889 on 4416x3436 full-resolution scan (anlangendis).
- `1097` (p1_L09) - read: 1097; checked: image, decode, transcription; corrected from 497 on 4416x3436 full-resolution scan (kunde).
- `51` (p1_L13) - read: 51; checked: image, decode, transcription; corrected from 52 on 4416x3436 full-resolution scan (ofte).
- `12` (p1_L16) - read: 12; checked: image, decode, transcription; corrected from 14 on 4416x3436 full-resolution scan (fuldkommet).
- `58` (p1_L20 & p1_L33) - read: 58; checked: image, decode, transcription; corrected from 56 on 4416x3436 full-resolution scan (fundament, amuserit).
- `87` (p1_L31) - read: 87; checked: image, decode, transcription; corrected from 37 on 4416x3436 full-resolution scan (skulle) and {spørgsmaal} corrected to {synderlighed}.
- `82` (p2_L07) - read: 82; checked: image, decode, transcription; corrected from 52 on 4435x3436 full-resolution scan (gelange).
- `57` (p2_L14, p2_L16, p2_L31) - read: 57; checked: image, decode, transcription; corrected from 87 (p2_L14 omstode) and 54 (p2_L16 Stater, p2_L31 tilstand) on 4435x3436 full-resolution scan.
- `89` (p2_L28) - read: 89; checked: image, decode, transcription; corrected from 84 on 4435x3436 full-resolution scan (Terlon).
- `34` (p2_L32) - read: 34; checked: image, decode, transcription; corrected from 37 on 4435x3436 full-resolution scan (inclusion).
- `73` (p2_L34) - read: 73; checked: image, decode, transcription; corrected from 43 on 4435x3436 full-resolution scan (pengemiddel).
- `38` (p2_L38) - read: 38; checked: image, decode, transcription; restored missed 38 after 1717 on 4435x3436 full-resolution scan (saafremt).
- `97.21.58...16` (p2_L40) - read: 97, 58, 16; checked: image, decode, transcription; corrected from 94/56/71 on 4435x3436 full-resolution scan (instruction).

## Unit 261380 Dispatches (#5491, #5492, #5493): Full Readings (17 Dec 2026)

Three open catalogue dispatches written by Otto Krag and Gosche von Buchwaldt in The Hague to King Frederick III in February-April 1660 (Rigsarkivet, TKUA Speciel del, Nederlandene, Arkivalieronline unit `261380`) use the exact same key `K3` (`key.tsv`, Stratum 1 `1-99` and Stratum 2 `100-2025+`), written in German prose with interspersed cipher runs:

- **Catalogue #5491** (28 Feb / 9 Mar 1660, frame `263r`, scan `48902001`; dated/signed on `264r`, `48902002`): 85 numeric groups (33 distinct, 0 unread), **20/21 cipher words read (95.2%, `read`)** - 1 hole (single-letter scribal omission `f{+r}ieden`, counted as a hole under the rebuilt-key rule). Clear text `f263r_L07` corrected to `Schweden machen`. Files: `transcription_5491.txt`, `decryption_5491.txt`, `reading_5491.md`, `translation_5491.md`.
- **Catalogue #5492** (26 Mar / 5 Apr 1660, frames `277r`, `278r`, `279l`, scans `48902015-48902017`; signed on `279r`): 3 cipher blocks, 218 numeric groups (52 distinct, 0 unread), **41/47 cipher words read (87.2%, `read in part`)** - 6 holes (3 repaired slips `al{s/t}o`, `mocht{e/c}n`, `sa{+c}he`; `[?b]erkennen` at `f278r_L04-L05` where `2` stands at the edge before `erkennen` against marginal `zuerkennen`; and `[?s]` + `[?aleinen]` in `f279l_L03` `damit [?s] [?aleinen] schaden tuhn` against marginal `... ihnen auch ... thuen bey ... tractaten`; plus clear-text ink-blot loss `[blot:er]wegen`). Clear text `f277r_L01` corrected to `deswegen fort gesandt`, and Block 3 translation/context corrected for German *damit* ("so that", not "lest"). Files: `transcription_5492.txt`, `decryption_5492.txt`, `reading_5492.md`, `translation_5492.md`.
- **Catalogue #5493** (3 / 13 Apr 1660, frame `284r`, scan `48902022`; dated/signed on `285l`, `48902023`): 69 numeric groups (27 distinct, 0 unread), 100% Stratum 1 (`1-99`), **15/17 cipher words read (88.2%, 2 holes: `read` under the short-text floor)** - 2 holes (`d{+e}ren` from `4 36 21 6 = ddren` on `f284r_L01`, closed-loop `6` verified on full-size scan; and single-letter scribal omission `{+i}st` on `f284r_L05`). Files: `transcription_5493.txt`, `decryption_5493.txt`, `reading_5493.md`, `translation_5493.md`.

### Six Newly Attested Key Entries (`key_5491_5493.tsv`)

Original `key.tsv` (154 entries) is preserved untouched for `verify_5490.py` SHA-256 integrity. `key_5491_5493.tsv` (160 entries, 0 conflicts with `key.tsv`, verified by `verify_5491_5493.py`) adds one missing Stratum-1 letter homophone (`66 = z`, Series 2 `z` right between `65 = -` and `68 = a`, discovered on human eye check of `#5491` `f263r_L01`) and five alphabetically ordered Stratum-2 codes attested in `#5491-#5492` (none of which occur in `#5490`):

| code | value | alphabetical bounds in `key.tsv` | witness |
| ---: | :--- | :--- | :--- |
| 66 | z | `64 y`, `65 -` .. `68 a` (Series 2) | `#5491` `f263r_L01-L02` (`66 98 2 74 38 1 9 21 74 16 = zubefahren`) |
| 267 | churfürst | `206 at` .. `500 -` | `#5491` `f263r_L02` (confirmed by marginal note `der Käyser undt Churfürst`) |
| 590 | englischen | `589 england` .. `591 engelske` | `#5492` `f278r_L02` (`670 [franske] undt 590`) |
| 1080 | käyser | `1077 kand` .. `1084 komme` | `#5491` `f263r_L02` (confirmed by marginal note `der Käyser undt Churfürst`) |
| 1422 | pohlen | `1375 os` .. `1441 paa` | `#5491` `f263r_L05`, `f263r_L08` (confirmed by interlinear gloss `Pohlen`) |
| 1703 | schwedische | `1702 sverrig` .. `1704 suenske` | `#5492` `f277r_L05` (confirmed by marginal note `in Schwedische hände`) |

### Independent Blind Transcription and Paleographic Audit (#5491-#5493)

The initial blind double transcription was performed by two isolated AI sessions (`Blind Reader A` and `Blind Reader B`). Each received only cropped cipher-only images of all 5 blocks without `key.tsv` or marginalia; raw token agreement was 341/372 (91.7%, ~97% modulo virgule/dot splits). Every disagreement and reader-flagged doubt was settled on 6x-12x full-resolution zooms from the 4473x3436 Rigsarkivet scans, and the most doubtful groups (`#5491` `f263r_L01` `66`, `#5492` `f277r_L02` `97`, `f277r_L06` `23 3 16`, `f278r_L01-L05` `22 1 / 9 74 / 2 / 74 21`, and `f279l_L03` `9 4 [smudged] 11 23` and `22 31 86 6 84 49 37 16`) were additionally checked by human eye (Viktor Kvant) on unannotated/annotated zoom crops. Applying the pre-existing Stratum-1 table (`key.tsv`, 1-99 only, excluding `66 = z` and all 5 new S2 codes) to all 364 Stratum-1 letters of `#5491-#5493` yields a 17th-century German 5-gram Kneser-Ney score (`de17`) of 2.8412 bpt vs 100 random key permutations mean 6.8886 +/- 0.1685 (z = +24.02, beats 100/100 nulls; every individual block scores z = +11.96 to +14.94, 100/100 nulls).

### Transcription doubts (#5491-#5493)

- `66` (#5491 f263r_L01) - read: 66; checked: image, decode, transcription; initially read as null `65` by AI, human eye check (Viktor Kvant) noted a closed loop on the second digit (`68`/`66`), identifying the two identical cursive `6`s of Series-2 `z` (`66 = z`, between `65 = -` and `68 = a`), yielding `zubefahren` verbatim.
- `97` (#5492 f277r_L02) - read: 97; checked: image, decode, transcription; confirmed `97` by human eye (Viktor Kvant), scribal slip `97` (`t`) for adjacent `96` (`s`) in `al{s/t}o`.
- `23 3 16` (#5492 f277r_L06) - read: 23 3 16; checked: image, decode, transcription; confirmed `23 3` and cursive `b`-shaped `6` in `16` by human eye (Viktor Kvant), scribal slip `3` (`c`) for `6` (`e`) in `mocht{e/c}n`.
- `22 1 / 9 74` (#5492 f278r_L01-L02) - read: 22 1, 9 74; checked: image, decode, transcription; confirmed by human eye (Viktor Kvant) that no dot separates `22` and `1` (`221.`) and left-margin gloss overlaps the start of L02 (`P` before `9 74`), obscuring the `c` group of `sa{+c}he`.
- `2 / 74 21` (#5492 f278r_L04-L05) - read: 2 (`b`), 74 21; checked: image, decode, transcription; `2` sits at the edge of L04 before `erkennen` (`[?b]erkennen`, marked as a hole; marginal note has `zuerkennen`, so `2` may be a clipped `29` = `z` or writer's slip).
- `36` (#5493 f284r_L01) - read: 36 (`d`); checked: image, decode, transcription; corrected from `37` after PR #2616 image review and re-check on full-size scan `48902022` - closed loop of `6` matches `36` on L04, giving `4 36 21 6 = ddren` (writer's slip `d{+e}ren`, counted as a hole).
- `74 16` (#5491 f263r_L02) - read: 74 16; checked: image, decode, transcription; Reader B flagged missing dot (`7416?`), 6x zoom shows `74` (`e`) + `16` (`n`, hooked-foot `1` matching `16` throughout) before virgule (`befahren`).
- `37` (#5491 f263r_L03, #5492 f278r_L01, #5493 f284r_L03/L04/L05) - read: 37; checked: image, decode, transcription; scribe's `7` carries a small horizontal left hook that both blind readers flagged as `34?`/`37?`; 6x zoom confirms hooked `7` (`37 = e`) in `werden`, `diese`, `couuert`, `ander`, `gesendet`.
- `16` (#5491 f263r_L04-L05) - read: 16; checked: image, decode, transcription; Reader A/B read `26` under interlinear gloss, 6x zoom shows curved-foot `16` (`n`) in `f{+r}ieden` and `aufzuhalten`.
- `97` (#5491 f263r_L05) - read: 97; checked: image, decode, transcription; Reader A/B read `94`, 6x zoom confirms hooked `7` (`97 = t`) in `ist`.
- `17` (#5492 f277r_L04, f279l_L01-L02, #5493 f284r_L03/L04/L05/L06) - read: 17; checked: image, decode, transcription; scribe's hooked `7` in `17` (`o`) resembled `14` (`m`) to both blind readers; 6x zoom confirms `17` (`o`) in `durchkommen`, `so`, `moglich`, `couuert`, `post`, `fort`, `worden`.
- `47` (#5492 f277r_L04) - read: 47; checked: image, decode, transcription; Reader A/B read `44` (flagged `44/47`), 6x zoom confirms hooked `7` (`47 = m`) in `durchkommen`.
- `670` (#5492 f278r_L02) - read: 670; checked: image, decode, transcription; Reader A/B flagged `640?` (competing `670`), 6x zoom confirms hooked `7` (`670 = franske`, already in `key.tsv`).
- `876` (#5492 f278r_L04) - read: 876; checked: image, decode, transcription; Reader A read `876`, Reader B flagged `846?` (competing `876`), 6x zoom confirms `876` (`holland`, already in `key.tsv`).
- `12` (#5492 f278r_L05) - read: 12; checked: image, decode, transcription; paper fold/blot clips the leading `1` of `12` (`k`) after virgule, leaving `2` clearly visible (`berkennen`).
- `4` (#5492 f279l_L02) - read: 4; checked: image, decode, transcription; verso show-through over `4` (`d`) caused Reader A/B to flag `42?`/`43?`; 12x zoom confirms `4` (`differiren`).
- `4 1 14` (#5492 f279l_L03) - read: 4 1 14; checked: image, decode, transcription; descender from `7` above splits `84 3 9` (`ich`) from `4 1 14 11 23` (`damit`); human eye check (Viktor Kvant) noted no visible dot between `9` and `4` (`94`) and show-through smudging on `1 14` before `11 23`.
- `84` (#5492 f279l_L03) - read: 84; checked: image, decode, transcription; Reader A/B flagged `84?` (competing `89`), confirmed `84` (`i`, `aleinen`) by human eye (Viktor Kvant) alongside the scribe's hooked-`7` `37` (`e`, visually `34`-like).
- `57` (#5493 f284r_L02, L05) - read: 57; checked: image, decode, transcription; Reader A read `57`, Reader B flagged `54?` (competing `57`), 6x zoom confirms hooked `7` (`57 = t`, `staten`, `fort`).
- `97` (#5493 f284r_L05 pos 1) - read: 97; checked: image, decode, transcription; Reader A/B read `94`, 6x zoom confirms hooked `7` (`97 = t`, completing `post`, followed by scribal omission `{+i}st`).

## Remaining gaps

- Unanchored codes across Frames 21r-22l (86 distinct 3-4-digit nomenclator types [96 tokens] and 3 open Stratum-1 types [4 tokens]) - blocker: open-codes; Letter A (frames 5r-9r, Blocks 1-4, bundled in LETTER-A.md and LETTER-A-CODES.tsv), unit 261375 frames f10-f20 & f23-f29, and external unit 261383/261380 glosses (verbatim snippets recorded; scans not in repository) have been aligned and mined, and remaining singletons require additional 1660 Hague witnesses.
- Nine confirmed in-ink writer's slips, edge damage, or uncertain words across `#5491-#5493` (`#5491`: `F{+r}ieden`; `#5492`: `al{s/t}o`, `mocht{e/c}n`, `Sa{+c}he`, `[?b]erkennen`, `[?s]`, `[?aleinen]`; `#5493`: `d{+e}ren`, `{+i}st`) - blocker: illegible; counted as holes under the rebuilt-key rule (`#5491` 20/21 = 95.2% `read`, `#5492` 41/47 = 87.2% `read in part`, `#5493` 15/17 = 88.2%, `read` under the short-text floor).

## Escalation

- [x] siblings: Inspected external Rigsarkivet scans of unit 261380 (#5491-#5493) and unit 261383 glossed pages (v358g, v360d, v361g, v365g; verbatim snippets recorded in LETTER-A-CODES.tsv); verified 1704=suenske.
- [x] clear-pages: Completed full clear-to-cipher alignment of Letter A (unit 261375 frames 5r-9r, Blocks 1-4; bundled in LETTER-A.md and LETTER-A-CODES.tsv) and swept f10-f20 & f23-f29; no clear copy exists for Dispatch No. 12.
- [x] known-keys: Matched and extended buchwaldt1660/KEY.json, Letter A, and external unit 261383 glosses to 154 entries.
- [x] print: Checked Laursen treaty edition, DECODE, Cryptiana, Lasry GL.htm, and cyphersolver sweep records; no published edition of Dispatch No. 12 found.
- [x] key-rebuild: Restored 86=l, added 92=p, 1989=uden, inter-block nulls 500/509, and 7 Letter A S2 words; calibrated 4.4K audit and strict zero-shard page-level reading/replay (303 of 500 words = 60.6%).
- [x] retry: Retried all 983 numeric groups across Frames 21r-22l; remaining open codes stay marked [?code] and genuine scribal slips stay marked [?raw].

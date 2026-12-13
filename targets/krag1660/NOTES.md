# krag1660 (Catalogue #5490): Frederick III's Chancery to Otto Krag and Gosche von Buchwaldt, Dispatch No. 12 (1660)

Status: attempted, open (decoded in part; key replay 303 of 500 words = 60.6% across Frames 21r-22l; classified as `not read` / `decoded, not read`).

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

## Remaining gaps

- Unanchored codes across Frames 21r-22l (86 distinct 3-4-digit nomenclator types [96 tokens] and 3 open Stratum-1 types [4 tokens]) - blocker: open-codes; Letter A (frames 5r-9r, Blocks 1-4, bundled in LETTER-A.md and LETTER-A-CODES.tsv), unit 261375 frames f10-f20 & f23-f29, and external unit 261383/261380 glosses (verbatim snippets recorded; scans not in repository) have been aligned and mined, and remaining singletons require additional 1660 Hague witnesses.

## Escalation

- [x] siblings: Inspected external Rigsarkivet scans of unit 261380 (#5491-#5493) and unit 261383 glossed pages (v358g, v360d, v361g, v365g; verbatim snippets recorded in LETTER-A-CODES.tsv); verified 1704=suenske.
- [x] clear-pages: Completed full clear-to-cipher alignment of Letter A (unit 261375 frames 5r-9r, Blocks 1-4; bundled in LETTER-A.md and LETTER-A-CODES.tsv) and swept f10-f20 & f23-f29; no clear copy exists for Dispatch No. 12.
- [x] known-keys: Matched and extended buchwaldt1660/KEY.json, Letter A, and external unit 261383 glosses to 154 entries.
- [x] print: Checked Laursen treaty edition, DECODE, Cryptiana, Lasry GL.htm, and cyphersolver sweep records; no published edition of Dispatch No. 12 found.
- [x] key-rebuild: Restored 86=l, added 92=p, 1989=uden, inter-block nulls 500/509, and 7 Letter A S2 words; calibrated 4.4K audit and strict zero-shard page-level reading/replay (303 of 500 words = 60.6%).
- [x] retry: Retried all 983 numeric groups across Frames 21r-22l; remaining open codes stay marked [?code] and genuine scribal slips stay marked [?raw].

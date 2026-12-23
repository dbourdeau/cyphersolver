# Magnus Stenbock (prisoner in Copenhagen) and Peter Malmberg, cipher correspondence 1713-1717 (catalogue 455)

Status: read

Attempted 26 Oct 2026 (E 4698 and Ericsberg vol. 52 not digitised). Unblocked 27 Oct 2026 by Brice Dudout's discovery of C. C. Erlund's 1732 manuscript online (Riksarkivet SE/RA/760004/42, IIIF R0000422, public domain), which preserves Erlund's key Lit. F, his decipherments of the intercepted Stenbock–Malmberg letters (Lit. L), and Stenbock's enciphered petition to Charles XII of [1 May] 1714 (pp. 697–707) in a separate Swedish Royal Chancery nomenclator.

On 23 Dec 2026, independent cross-volume recovery of the same 1714 Swedish Royal Chancery key from Riksarkivet K 255 (`A0073659`, Stenbock to Princess Ulrika Eleonora, `targets/stenbock1714`) via banded Semi-Markov EM (`key_k255_v4.tsv`), cross-checked against sibling keys K1710 (`targets/stade1710/key.tsv`) and `bender1712` (`key_rebuild_D.tsv`, `count_letter.tsv`) plus a full high-resolution visual audit of the five public-domain `R0000422` spreads (images 305–309), raised the petition's strict sure reading from **59.7–60.4%** (`712–720 / 1,192` groups) to **95.0% sure** (`1,131 / 1,190` groups) and **98.3% sure + probable** (`1,170 / 1,190`), and on Brice Dudout's held-out page 705 from **33.1–37.6%** to **92.1% sure** (`164 / 178`) and **94.9% sure + probable** (`169 / 178`).

## The documents and where they are

- **Erlund's 1732 manuscript (digitised, public domain):** Riksarkivet, Manuskriptsamlingen SE/RA/760004/42 (*Geheime Nachrichten*), IIIF `R0000422`. Contains Lit. F (key, p. 160, image 86), Lit. L (Erlund's period decipherments of Stenbock–Malmberg letters, images 144–149), and Stenbock's seized draft petition to Charles XII of [1 May] 1714 (images 305–309, pp. 697–707).
- **Malmberg key (not digitised):** Riksarkivet, Peter Malmbergs (Palmcreutz) arkiv, SE/RA/720725/~/E 4698.
- **Original Stenbock–Malmberg letters (not digitised):** Riksarkivet, Ericsbergsarkivet, Familjen Stenbocks papper, Magnus Stenbock d.ä.:s arkiv, SE/RA/720266/02/02/005/52 (and 005/50), referenced by image 68 of the digitised autograph vol. 205 (`A0040286`).
- **Ruled out:** Rigsarkivet (Copenhagen), Kommissionen vedr. Magnus Stenbock, Ekstrakt A (207 images) holds the Tönning 1713 field archive in German summary, not the captivity letters.

## Prior work preserved (`dudout/`, PR #645)

Brice Dudout's entire v2 deposit remains intact under `dudout/` (`petition_transcription.txt`, `petition_groups.tsv`, `petition_reading_v2.md`, `litL_check.md`, and `evidence/` with SHA-256 records):
- **Lit. L verification (15 Nov 2026):** Erlund's key Lit. F checked on two lines of Lit. L (`62/63` clear signs agree with Erlund's period decipherment).
- **Petition v2 (3 Dec 2026):** Rebuilt from Erlund's partial glosses, held-out p. 705, the Malmström (1901) quotations (~12%), and an independent reading by Fable (Anthropic API), reaching `720/1,192` sure (`60.4%`, maintainer count `712/1,192 = 59.7%`) and `1,087/1,192` sure + probable (`91.2%`), classed `decoded, not read`.

## Cross-volume key recovery, `R0000422` image audit, and v3 reading (23 Dec 2026)

In the 11 Dec 2026 review note on `targets/stenbock1714`, it was observed that Stenbock's 1714 letters to Princess Ulrika Eleonora (Riksarkivet K 255, `A0073659`) share the exact same Swedish Royal Chancery nomenclator as the [1 May] 1714 petition, and that an improved K 255 key (especially recovering the `99–182` `ba–wu` syllable grid that earlier 1-letter EM missed) could promote Dudout's probable groups to sure.

- **Independent K 255 key (`key_k255_v4.tsv`):** Trained strictly blind on the 238 Swedish clear-word-anchored blocks (`11,922` tokens) of Riksarkivet K 255 (`A0073659`, excluding French enclosures and held-out pages `178V` and `192H`; never exposed to any line of `stenbock1713`) using banded Semi-Markov EM (`max_len=7`, `band=80`, no null degeneration). On K 255's own held-out pages, similarity rises to `0.7414` (`SM = 0.8000`) on `192H` and `0.8057` (`SM = 0.8702`) on `178V`, and the `99–182` `ba–wu` consonant×vowel grid as well as `93=t` (`f=99`) and `183–315` endings (`183=en`, `216=ande`, `220=an`, `222=ar`, `231=dan`, `258=före`, `266=ig`, `275=ligen`, `280=nad`, `281=ner`, `290=samt`, `297=ste`, `300=tet`, `309=wet`) emerge blindly without seeds.
- **Direct K 255 corpus & sibling key matches (`A0073659` + `stade1710` + `bender1712`):** Searching all occurrences of open word/ending codes across `A0073659` and `bender1712` independently confirmed `221=are` (`bender1712` *ytterligare* = `1062 274 221`), `222=ar` (`A0073659_00180/197/198` exact trigram `35 64 222` = *Czar*), `258=före` (`A0073659_00181/191`: *förekomma, företag, förebyggia*), `266=ig` (`f=17`: *bestandig, skyldig, underdånighet*), `280=nad` (6×: *månad, sinnad, lemnad, sinnade*), `337=alt` (`f=22` + `bender1712`), `384=barn` (`A0073659_00169`: `384 245` = *barnen*), `465=correspondence` (`A0073659_00172/200` + `bender1712` `464=corresponden`), `482=dessein` (`A0073659_00182`: `482 39 47` = *desseinen*), `592 309=hofwet` (`A0073659_00171/174`: *wid detta 592 309*), `707=mera` (`f=14` + `bender1712`), `715=mild` (`A0073659_00170/183`: *milde*), `803=penningar` (`A0073659_00191`: *i brist af 803 så wähl*), `884 220 982=sak an tag-` (`A0073659_00191` exact trigram!), `921=skil` (`A0073659_00200/205`: *skilja, 3 skilling*), and `928=slag` (`A0073659_00173/201`: *afslagit, hade slagit*).
- **High-resolution `R0000422` image audit (images 305–309):** Inspecting zoomed crops of every disputed digit resolved 13 transcription misreads where the 1732 manuscript actually carries the exact uncorrupted code (no copyist slip): `698.3` `46` (not `40!`), `698.6` `36` (not `30!`), `699.2` `149` (not `129`), `699.6` `128` (not `125`), `700.5` `146` (not `140`), `700.13` digraph `pp` (not `99`), `701.4` `118` (not `113`), `702.1` `328` (not `323`), `702.6/703.6/703.17` digraph `dd` (not `66`), `703.9` `109` (not `169!`), `703.14` `86` (not `80`), `703.15` `46` (not `40!`), `704.3` `714 714` (not `712 714`), `704.8` `136` (not `130`), `704.9` `884 220 982` (not `584 220 932`), `706.3` `36` (not `30!`), `706.14` `60` (not `66!`), and `707.6` `167` (not `161`). It also removed two phantom tokens that are not cipher groups on the page (`699.5` `‹x›` is only a trailing cursive `-e` flourish on `473` followed by dots over clear `"med"`, and `701.11` `‹…›` is a clear ampersand `&`), bringing the true group count from `1,192` to `1,190`.
- **Blind cross-volume verification (`verify_replay.py`):** Applying `key_k255_v4.tsv` (`freq >= 2`, zero exposure to `stenbock1713`) directly onto Brice Dudout's v2 sure rows yields **`SM = 0.8049`** vs 200 shuffled keys `0.1286 ± 0.0273` (`max = 0.1972`, **`z = +24.76`**). Applied strictly to Dudout's held-out **p. 705** (`S+P`), it yields **`SM = 0.7826`** vs 200 shuffled keys `0.1662 ± 0.0406` (`max = 0.2719`, **`z = +15.17`**). Note: this measures cross-volume key validity on the original v2 transcription rather than a new blind image transcription.
- **Updated v3 counts (`petition_groups_v3.tsv`, strict `! -> P` rule):**
  - All pages (`1,190` groups): **1,131 sure (95.0%)**, **1,170 sure + probable (98.3%)**, 39 probable, 0 restored, 20 unresolved (`1.7%`).
  - Outside p. 705 (`1,012` groups): **967 sure (95.6%)**, **1,001 sure + probable (98.9%)**, 34 probable, 0 restored, 11 unresolved.
  - Held-out p. 705 (`178` groups): **164 sure (92.1%)**, **169 sure + probable (94.9%)**, 5 probable, 0 restored, 9 unresolved.

### Explicit corrections against Dudout/Fable v2

| Line | Groups (v2 → v3) | v2 (Dudout/Fable) | v3 (K 255 + siblings + R0000422) | Archival / image evidence |
| :--- | :--- | :--- | :--- | :--- |
| `698.3` | `40!` → `46` | `Commissa-` [S with `!`] | `Commissa-` [S] | `R0000422` img 305 shows open-top `6` (`46=m`) |
| `699.2` | `129 274 59` → `149 274 59` | `-{ne}ligt` [P] | `-neligt` [S] | `R0000422` img 305 shows `149` (same cursive `4` as `699.8` `149`) |
| `699.5` | `‹x›` → *(removed)* | `‹x›` [U] | *(clear `-e` + dots over "med")* | `R0000422` img 305 shows no cipher group after `473` |
| `699.6` | `125 72` → `128 72` | `{hu}d-` [P] | `hud-` [S] | `R0000422` img 305 shows crystal-clear `128=hu` |
| `699.8` | `59 108 47 47 75 149` | `‹t·108·n·n·g·ne›` [U] | `t{wu}nngne` [5 S, 1 P] | `R0000422` img 305 gloss reads `"twungen"` (not `"främingen"`); `108` slip for `182=wu` |
| `700.3` | `710` | `{mehr}` [P] | `men` [S] | K 255 (`f=17`) + K1710 (`710=men`) |
| `700.5` | `43 140 170 300` → `43 146 170 300` | `-i-{mo}-si-tet` [P] | `-i-mo-si-tet` [S] | `R0000422` img 306 shows `146=mo` (vs clean `0` in `170`/`300`) |
| `700.13` | `99 373` → `pp 373` | `[Pommern] är` [R] | `Pommern är` [S] | `R0000422` img 306 shows cursive digraph `pp` (matching `nn=Finland`) |
| `701.4` | `113 45 179!` → `118 45 179!` | `{fu}l{l}-` [P] | `ful{l}-` [2 S, 1 P] | `R0000422` img 306 shows crystal-clear `118=fu` |
| `701.11` | `‹…› 439` → `439` | `{compagnie}` [2 P] | `{compagnie}` [1 P] | `R0000422` img 306 shows clear ampersand `&` before `439` |
| `702.1` | `323` → `328` | `{aldeles}` [P] | `aldeles` [S] | `R0000422` img 307 shows `328=aldeles` (K 255 + `bender1712`) |
| `702.6, 703.6, 703.17` | `66` → `dd` | `Danmark` [P] | `Danmark` [S] | `R0000422` img 307 shows cursive digraph `dd` (matching `CCC/eee/GGG/nn/pp`) |
| `703.1` | `119` | `‹119›` [U] | `-ga` [S] | K 255 (`f=40`) + K1710 (`119=ga`); closes `702.18` *utstå-ga* |
| `703.8` | `43 59` | `‹i·t›` [U] | `-it` [S] | K 255 + K1710 (`43=i, 59=t`); closes *neslig-it* |
| `703.9` | `169! 176 232` → `109 176 232` | `{da}to` [P] | `dato de` [S] | `R0000422` img 307 shows `109=da`; `232=de` (K 255 `f=101` + gloss `"de"`) |
| `703.14` | `34 29 80 129 47` → `34 29 86 129 47` | `börian` [P] | `början` [S] | `R0000422` img 307 shows `86=r` (identical `6` to `586` below) |
| `703.15` | `928 39 73` | `{slagit}` `‹e·e›` [P/U] | `slage{t}` [2 S, 1 P] | K 255 `00173/201` (`928=slag`) + img 307 gloss `"slaget"` (`39=e`; `73` slip for `93=t`) |
| `703.16` | `179 40 178 47` | `‹we·f·wa·n›` [U] | `wefwan` [S] | K 255 + K1710 (`we-f-wa-n`) + img 307 gloss `"i den wefwan"` |
| `704.3` | `712 714` → `714 714` | `mig ‹mig›` [P] | `mig mig` [S] | `R0000422` img 308 shows `714` on both lines (`714=mig`, K 255 `f=70`) |
| `704.5` | `183` | `et` [P] | `en` [S] | K 255 (`f=51`) + K1710 (`183=en`) |
| `704.8` | `130 52 93` → `136 52 93` | `{ko}rt` [P] | `kort` [S] | `R0000422` img 308 shows `136=ko` (vs clean `0` in `330`) |
| `704.9` | `584 220 932` → `884 220 982` | `‹584·220·932›` [U] | `sak an tag-` [S] | `R0000422` img 308 shows `884 220 982` = exact K 255 `00191` trigram (*sak antag-*) + gloss `"Saken tage"` |
| `704.12` | `176 42 45 328 39` | `[tohl aldrig]` [R] | `tohl aldeles e(y)` [S] | K 255 (`176=to, 42=h, 45=l, 328=aldeles, 39=e`) + gloss `"alderlis"` |
| `704.17` | `56 29 52 130 86` | `spör‹ko›r` [P] | `spörjer` [S] | K 255 + K1710 (`130=je`) |
| `705.1` | `465` | `danske` [P] | `correspondence` [S] | K 255 `00172/200` (*genom sin 465*) + `bender1712` (`464=corresponden`); corrects Erlund's gloss `"danske"` |
| `705.2–3` | `121 / 39 86 / 890 231 59` | `{gi-or} {så} ‹231› ‹t…›` [P/U] | `gier sådant` [S] | K 255 + K1710 (`39=e, 86=r, 890=så, 231=dan, 59=t`) |
| `705.5` | `707` | `{men}` [P] | `mera` [S] | K 255 (`f=14`) + `bender1712` (`707=mera`) |
| `705.8` | `258` | `‹258›hafwandes` [U] | `förehafwandes` [S] | K 255 (4×: *förekomma, företag, förebyggia*) + `701.8` + gloss `"förrehafwande"` |
| `705.10` | `93 110 / 39 40 / 93 182 47 / 21 149` | `‹t de› ‹e·f› ‹t·vu·n› ‹21·ne›` [U] | `-t de e{y} twun{g}ne` [8 S, 2 P] | K 255 + K1710 (`93=t` closes *framt*, `110=de`, `39=e`, `182=wu`, `149=ne`); `40` and `21` copy slips |
| `705.12–13` | `35 64 222 / 803 / 39 60 47 38 892 / 86` | `‹c·s·222›` `penningar` `‹r›` [U/P] | `Czar penningar e(y) undsätt-r` [S] | K 255 `00180/197/198` (`35 64 222=Czar`), `00191` (`803=penningar`), `86=r` closes *undsätt-r* |
| `705.13` | `337 / 677 31` | `{alt}` `[lida]` [P/R] | `alt lida` [S] | K 255 (`f=22`) + `bender1712` (`337=alt`) + K1710 (`677=lid, 31=a`) |
| `705.14` | `220 892 130 87` | `[und]sätt[ie]s` [R/S] | `ansättjes` [S] | K 255 (`f=38`) + `bender1712` (`220=an`) + K1710 (`892=sätt, 130=je, 87=s`); corrects Erlund's gloss `"undsättias"` |
| `706.3` | `30!` → `36` | `undanflykt` [S with `!`] | `undanflycht` [S] | `R0000422` img 309 shows `36=ch` + gloss `"undan flÿcht"` |
| `706.11` | `65 86` | `‹a·r›` [U] | `-ar` [S] | K 255 + K1710 (`65=a, 86=r`); closes `706.10` *befalning-ar* |
| `706.14` | `66! 49 53 33 / 93 42` | `{u}psåt-` `-t ‹h›` [P/U] | `upsåth` [S] | `R0000422` img 309 shows `60=u` (not `66`) and gloss `"fasta upsath"` (`-t-h`) |
| `706.17–18` | `43 53 54 48 / 59 93 32 245 / 960 168` | `‹i·s·sk·o› ‹t·i·ä·en› ‹960›sa` [U] | `-i{t} skott än {strand}sa-` [8 S, 2 P] | K 255 + K1710 (`sk-o-t-t ä-en`, `168=sa` + `706.19` `59=t` = *strandsatt*); `53` slip for `59=t`, `960` by gloss `"Strandt"` |
| `707.3` | `180 47 281 / 275` | `‹wi·n·ner› ‹275›` [U] | `(e)winnerligen` [S] | K 255 `00172` (`e-wi-n-ner`) + K1710 (`281=ner`) + K 255 (`275=ligen`) + gloss `"ewinnerlig"` |
| `707.5` | `608 / 280` | `hugnad` / `öfwer` [P] | `hug-nad` [S] | K 255 (6×: `280=nad`) + `702.10` (*lemnad*) + `704.16` (*sinnade*); corrects v2 gloss misalignment (`783=öfwer` is on `707.6`) |
| `707.6` | `128 87 59 161` → `128 87 59 167` | `hust{ru}` [P] | `hustru` [S] | `R0000422` img 309 shows `167=ru` with clear crossbar `7` |
| `707.7` | `384 87 48 66 139 149 53` | `‹384› ‹s·o·ä·le·ne·s›` [U] | `barn s{i}älenes` [6 S, 1 P] | K 255 `00169` (`384 245=barnen`) + img 309 gloss `"och börn ... Sielens"`; `48` copy slip for `43=i` |

## Transcription doubts

Note on readers: Brice Dudout's transcription (`dudout/petition_transcription.txt`) combined two AI-assisted passes with his own human blind rereading of `R0000422` images 305–309; the K 255 corpus D transcription (`A0073659`) used two independent AI-reader passes adjudicated by a third pass plus human image spot-checks by Viktor Kvant; the targeted `R0000422` digit re-checks below were performed by AI visual inspection of high-resolution 2×–4× IIIF crops (images 305–309) against surrounding scribe exemplars. All genuine copyist slips verified on the ink remain marked `P` (not promoted to `S`).

- `46` (`698.3`, `107 46 145 53 168`) - read: `m` (*Commissa-*); checked: image, decode, transcription; open-top `6` stem on `R0000422` img 305 vs closed oval `0` in `110` on the same line (previously transcribed `40!`).
- `36` (`698.6`, `48 36 165 297 270!`) - read: `ch` (*O-christ{liga}*); checked: image, decode, transcription; slight open-top `6` curve on `R0000422` img 305 vs closed oval `0` in `270` three groups right; borderline pen stroke worth a quick human spot-check.
- `149` (`699.2`, `608 149 274 59`) - read: `ne` (*hug-neligt*); checked: image, decode, transcription; `R0000422` img 305 middle digit matches the scribe's looped cursive `4` in `699.8` `149` on the same page and differs from the flat-based `2` in adjacent `274` (previously `129`).
- `128` (`699.6`, `128 72`) - read: `hu` (*hud-*); checked: image, decode, transcription; closed-loop `8` on `R0000422` img 305 matching `81` on the same line (previously `125`).
- `108` (`699.8`, `59 108 47 47 75 149`) - read: `{wu}` (*t{wu}nngne*, probable slip for `182=wu`); checked: image, decode, transcription; `R0000422` img 305 clearly reads `108` in ink while Erlund's gloss directly underneath reads `"twungen"` (not `"främingen"`), kept as `P`.
- `146` (`700.5`, `43 146 170 300`) - read: `mo` (*-i-mo-si-tet*); checked: image, decode, transcription; tall `6` stem on `R0000422` img 306 matching `60` two groups right, distinct from `0` in `170`/`300` (previously `140`).
- `118` (`701.4`, `118 45 179!`) - read: `fu` (*ful{l}-*); checked: image, decode, transcription; clear `8` on `R0000422` img 306 matching `48`/`80` on the same line (previously `113`); `179!` confirmed written `179` in ink, kept as `P`.
- `328` (`702.1`, `907 328 550`) - read: `aldeles`; checked: image, decode, transcription; clear `8` on `R0000422` img 307 matching `583` on the same line (previously `323`).
- `109` (`703.9`, `109 176 232`) - read: `da` (*dato de*); checked: image, decode, transcription; clean oval `0` on `R0000422` img 307 identical to `109` directly below on `703.10` (previously `169!`).
- `86` (`703.14`, `34 29 86 129 47`) - read: `r` (*början*); checked: image, decode, transcription; `R0000422` img 307 second digit has the exact top `6` stem of `586` directly beneath it on `703.15` (previously `80`).
- `46` (`703.15`, `107 46 115! 53 170 87`) - read: `m` (*Com{mi}ss-*); checked: image, decode, transcription; open-top `6` loop on `R0000422` img 307 vs flat closed oval `0` in `40` directly below on `703.16`; borderline pen stroke worth a quick human spot-check; `115!` confirmed written `115` in ink, kept as `P`.
- `136` (`704.8`, `136 52 93`) - read: `ko` (*kort*); checked: image, decode, transcription; tall sweeping `6` stem on `R0000422` img 308 vs clean `0` in `330` two groups right (previously `130`).
- `884 220 982` (`704.9`, previously `584 220 932`) - read: `sak an tag-`; checked: image, decode, transcription; `R0000422` img 308 first code has two matching `8`s (`884`) and third code has an open-top `8` (`982`), reproducing the exact K 255 `A0073659_00191` trigram `884 220 982` (*sak antag-*) and matching Erlund's gloss `"Saken tage"`.
- `36` (`706.3`, `1019 40 79 97 36 59`) - read: `ch` (*undanflycht*); checked: image, decode, transcription; unmistakable `36` on `R0000422` img 309 matching Erlund's gloss `"undan flÿcht"` (previously `30!`).
- `60` (`706.14`, `60 49 53 33 93 42`) - read: `u` (*upsåth*); checked: image, decode, transcription; clear `6` + round `0` on `R0000422` img 309 (previously `66!`).
- `167` (`707.6`, `128 87 59 167`) - read: `ru` (*hustru*); checked: image, decode, transcription; clear crossbar `7` on `R0000422` img 309 matching `764` next to it (previously `161`).
- Confirmed copyist slips in ink kept as `P` (39 groups total): `699.1` `263!`, `699.2` `80 82!`, `699.8` `108`, `699.12` `283`, `700.2` `48!`, `701.4` `179!`, `701.7` `47 261`, `701.9` `805 52 210`, `701.11` `439`, `702.4` `165!`, `702.7` `889`, `702.8` `7! 6!`, `702.18` `59!`, `703.4` `948`, `703.7` `32!`, `703.13` `121!`, `703.15` `73 115!`, `704.14` `144`, `704.17` `62`, `705.2` `158`, `705.9` `49`, `705.10` `40 21`, `705.11` `20`, `706.4` `54 580`, `706.7` `54!`, `706.12` `87`, `706.17` `53`, `706.18` `960`, `707.2` `247`, `707.7` `48`, plus `698.6` `270!`.

## Remaining gaps

- 20 unresolved groups (`1.7%`: `698.7` `54 87 80`, `699.12` `61 31`, `703.17` `137`, `704.9` `52 66 42`, `704.18` `66 31`, `705.3` `42 86 80 83`, `705.5` `86 76 32`, `705.8–9` `97 40!`) and 39 probable copyist slips/rare word codes (`3.3%`) in `Erlund1732-petition`: blocker: no-key-material (requires either the original Stenbock draft or the contemporary Danish decipherment copy in Rigsarkivet Copenhagen, *"Handlingar rörande Fredrik IV:s historia"*, to resolve Erlund's copying corruptions)
- Original Stenbock–Malmberg captivity key (`E 4698`) and letters (`Ericsberg 005/52` and `005/50`), not digitised in Riksarkivet: blocker: needs-physical-access

## Escalation

- [x] siblings — cross-matched against Riksarkivet K 255 (`targets/stenbock1714`, 1714), K1710 (`targets/stade1710`, 1710), and `targets/bender1712` (1712); confirmed identical Swedish Royal Chancery nomenclator (`z = +24.76` overall, `z = +15.17` on held-out p. 705).
- [x] clear-pages — inspected Erlund's clear text and partial interlinear glosses directly on `R0000422` images 305–309 and Lit. L, plus all 36 Swedish pages of K 255 (`A0073659`).
- [x] known-key — checked Erlund's Lit. F (`key_litF.json`), K1710 (`stade1710/key.tsv`), `bender1712` (`key_rebuild_D.tsv`), and rebuilt K 255 (`key_k255_v4.tsv`).
- [x] print — Malmström (1901) quotations (~12% of petition) already integrated in `dudout/evidence/c04/`.
- [ ] physical-access — `E 4698`, `Ericsberg 005/52`, and the Copenhagen copy of the petition remain undigitised.

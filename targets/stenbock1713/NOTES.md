# Magnus Stenbock (prisoner in Copenhagen) and Peter Malmberg, cipher correspondence 1713-1717 (catalogue 455)

Status: read in part, open avenues

Attempted 26 Oct 2026 (E 4698 and Ericsberg vol. 52 not digitised). Unblocked 27 Oct 2026 by Brice Dudout's discovery of C. C. Erlund's 1732 manuscript online (Riksarkivet SE/RA/760004/42, IIIF R0000422, public domain), which preserves Erlund's key Lit. F, his decipherments of the intercepted Stenbock–Malmberg letters (Lit. L), and Stenbock's enciphered petition to Charles XII of [1 May] 1714 (pp. 697–707) in a separate Swedish Royal Chancery nomenclator.

On 23 Dec 2026, independent cross-volume recovery of the same 1714 Swedish Royal Chancery key from Riksarkivet K 255 (`A0073659`, Stenbock to Princess Ulrika Eleonora, `targets/stenbock1714`) via banded Semi-Markov EM (`key_k255_v4.tsv`), together with sibling key K1710 (`targets/stade1710/key.tsv`), raised the petition's sure reading from **59.7–60.4%** (`712–720 / 1,192` groups) to **86.8% sure** (`1,035 / 1,192` groups) and **94.0% sure + probable** (`1,121 / 1,192`), and on Brice Dudout's held-out page 705 from **33.1–37.6%** to **80.3% sure** (`143 / 178`) and **89.3% sure + probable** (`159 / 178`).

## The documents and where they are

- **Erlund's 1732 manuscript (digitised, public domain):** Riksarkivet, Manuskriptsamlingen SE/RA/760004/42 (*Geheime Nachrichten*), IIIF `R0000422`. Contains Lit. F (key, p. 160, image 86), Lit. L (Erlund's period decipherments of Stenbock–Malmberg letters, images 144–149), and Stenbock's seized draft petition to Charles XII of [1 May] 1714 (images 305–309, pp. 697–707).
- **Malmberg key (not digitised):** Riksarkivet, Peter Malmbergs (Palmcreutz) arkiv, SE/RA/720725/~/E 4698.
- **Original Stenbock–Malmberg letters (not digitised):** Riksarkivet, Ericsbergsarkivet, Familjen Stenbocks papper, Magnus Stenbock d.ä.:s arkiv, SE/RA/720266/02/02/005/52 (and 005/50), referenced by image 68 of the digitised autograph vol. 205 (`A0040286`).
- **Ruled out:** Rigsarkivet (Copenhagen), Kommissionen vedr. Magnus Stenbock, Ekstrakt A (207 images) holds the Tönning 1713 field archive in German summary, not the captivity letters.

## Prior work preserved (`dudout/`, PR #645)

Brice Dudout's entire v2 deposit remains intact under `dudout/` (`petition_transcription.txt`, `petition_groups.tsv`, `petition_reading_v2.md`, `litL_check.md`, and `evidence/` with SHA-256 records):
- **Lit. L verification (15 Nov 2026):** Erlund's key Lit. F checked on two lines of Lit. L (`62/63` clear signs agree with Erlund's period decipherment).
- **Petition v2 (3 Dec 2026):** Rebuilt from Erlund's partial glosses, held-out p. 705, the Malmström (1901) quotations (~12%), and an independent reading by Fable (Anthropic API), reaching `720/1,192` sure (`60.4%`, maintainer count `712/1,192 = 59.7%`) and `1,087/1,192` sure + probable (`91.2%`), classed `decoded, not read`.

## Cross-volume key recovery and v3 reading (23 Dec 2026)

In the 11 Dec 2026 review note on `targets/stenbock1714`, it was observed that Stenbock's 1714 letters to Princess Ulrika Eleonora (Riksarkivet K 255, `A0073659`) share the exact same Swedish Royal Chancery nomenclator as the [1 May] 1714 petition, and that an improved K 255 key (especially recovering the `99–182` `ba–wu` syllable grid that earlier 1-letter EM missed) could promote Dudout's probable groups to sure.

- **Independent K 255 key (`key_k255_v4.tsv`):** Trained strictly blind on the 238 Swedish clear-word-anchored blocks (`11,922` tokens) of Riksarkivet K 255 (`A0073659`, excluding French enclosures and held-out pages `178V` and `192H`; never exposed to any line of `stenbock1713`) using banded Semi-Markov EM (`max_len=7`, `band=80`, no null degeneration). On K 255's own held-out pages, similarity rises to `0.7414` (`SM = 0.8000`) on `192H` and `0.8057` (`SM = 0.8702`) on `178V`, and the `99–182` `ba–wu` consonant×vowel grid (`99=ba, 100=be, 101=bi, 102=bo, 105=ce, 107=co, 108=cu, 109=da, 110=de, 111=di, 114=fa, 116=fi, ...`) as well as `93=t` (`f=99`) and `183–315` endings (`183=en`, `216=ande`, `220=an`, `231=dan`, `275=ligen`, `290=samt`, `297=ste`, `300=tet`) emerge blindly without seeds.
- **Blind cross-volume verification (`verify_replay.py`):** Applying `key_k255_v4.tsv` (`freq >= 2`, zero exposure to `stenbock1713`) directly onto Brice Dudout's v2 sure rows yields **`SM = 0.8049`** vs 200 shuffled keys `0.1286 ± 0.0273` (`max = 0.1972`, **`z = +24.76`**). Applied strictly to Dudout's held-out **p. 705** (`S+P`), it yields **`SM = 0.7826`** vs 200 shuffled keys `0.1662 ± 0.0406` (`max = 0.2719`, **`z = +15.17`**). Note: this measures cross-volume key validity on the already-transcribed petition text rather than a new blind image transcription.
- **Updated v3 counts (`petition_groups_v3.tsv`, `reading.md`, `translation_en.md`):**
  - All pages (`1,192` groups): **1,035 sure (86.8%)**, **1,121 sure + probable (94.0%)**, 86 probable, 1 restored, 70 unresolved.
  - Outside p. 705 (`1,014` groups): **892 sure (88.0%)**, **962 sure + probable (94.9%)**, 70 probable, 1 restored, 51 unresolved.
  - Held-out p. 705 (`178` groups): **143 sure (80.3%)**, **159 sure + probable (89.3%)**, 16 probable, 0 restored, 19 unresolved.

### Explicit corrections against Dudout/Fable v2

| Line | Groups | v2 (Dudout/Fable) | v3 (K 255 + K1710) | Archival evidence |
| :--- | :--- | :--- | :--- | :--- |
| `700.3` | `710` | `{mehr}` [P] | `men` [S] | K 255 (`173H` "Men blant mina", `f=17`) + K1710 (`710=men`) |
| `703.1` | `119` | `‹119›` [U] | `-ga` [S] | K 255 (`f=40`) + K1710 (`119=ga`); completes `702.18` *utstå-ga* (Erlund "ütstaga") |
| `703.8` | `43 59` | `‹i·t›` [U] | `-it` [S] | K 255 + K1710 (`43=i`, `59=t`); completes *neslig-it* |
| `704.5` | `183` | `et` [P] | `en` [S] | K 255 (`f=51`, `c=0.45`) + K1710 (`183=en`) |
| `704.12` | `176 42 45 328 39` | `[tohl aldrig]` [R] | `tohl aldeles e(y)` [S] | K 255 (`176=to, 42=h, 45=l, 328=aldeles, 39=e`) + Erlund "alderlis" |
| `704.17` | `56 29 52 130 86` | `spör‹ko›r` [P] | `spörjer` [S] | K 255 + K1710 (`56=sp, 29=ö, 52=r, 130=je, 86=r`); no slip needed |
| `705.2–3` | `121 / 39 86 / 890 231 59` | `{gi-or} {så} ‹231› ‹t…›` [P/U] | `gier sådant` [S] | K 255 + K1710 (`39=e, 86=r, 890=så, 231=dan, 59=t`) + Erlund "sådant" |
| `705.10` | `93 182 47 / 21 149` | `‹t·vu·n› ‹21·ne›` [U] | `twun-{g}ne` [S / MIX:P,S] | K 255 + K1710 (`93=t, 182=wu, 47=n, 149=ne`; `21` copy slip for `41=g`) + Erlund "tronngen" |
| `705.13` | `677 31` | `[lida]` [R] | `lida` [S] | K1710 (`677=lid, 31=a`) + K 255 (`31=a`) + Erlund "bide Nöd" |
| `705.14` | `220 892 130 87` | `[und]sätt[ie]s` [MIX:R,S,R,S] | `{und}sättjes` [MIX:P,S,S,S] | K 255 + K1710 (`130=je, 87=s`) + Erlund "undsättias" |
| `706.11` | `65 86` | `‹a·r›` [U] | `-ar` [S] | K 255 + K1710 (`65=a, 86=r`); completes `706.10` *befalning-ar* |
| `707.3` | `275` | `‹275›` [U] | `-ligen` [S] | K 255 (`275=ligen`, `f=14`) + Erlund "förmerlig" |
| `707.6` | `183` | `‹183›` [U] | `en` [S] | K 255 (`f=51`) + K1710 (`183=en`) + Erlund "til en" |
| `707.7` | `384` | `‹384›` [U] | `{barn}` [P] | Erlund "och börn" + alphabetical slot `373 är – 395 blifwa` |

## Transcription doubts

Note on readers: Brice Dudout's transcription (`dudout/petition_transcription.txt`) combined two AI-assisted passes with his own human blind rereading of Riksarkivet `R0000422` images 305–309; the K 255 corpus D transcription (`A0073659`) used two independent AI-reader passes adjudicated by a third pass plus human image spot-checks by Viktor Kvant. No new raw image re-transcription of `R0000422` was performed for v3, so previously flagged copyist/transcription slips remain marked `P` (not promoted to `S`):

- `108` (`699.8`, `59 108 47 47 75 149`) - read: unresolved (`t·cu·n·n·g·ne`); checked: decode, transcription; both K 255 (`c=0.80`) and K1710 confirm `108=cu`, leaving Erlund's gloss "främingen" / Fable's conjecture *twungne* unverified without checking `R0000422` image 305.
- `21` (`705.10`, `21 149`) - read: `{g}ne` (probable `41=g`); checked: decode, transcription; `2/4` digit confusion consistent with Erlund's gloss "tronngen" and surrounding `93 182 47` (*twun-*), awaiting image verification on `R0000422`.
- `30!`, `40!`, `48!`, `54`, `59!`, `62`, `66!`, `121!`, `125`, `129`, `130` (`704.8`), `140`, `144`, `161`, `165!`, `169!`, `179!` (23 copyist/digit-confusion positions inherited from `dudout/petition_reading_v2.md`) - read: kept as `P` (probable) in `petition_groups_v3.tsv`; checked: decode, transcription; only the non-slip groups within those words were promoted to `S` when independently confirmed in K 255 / K1710.

## Remaining gaps

- 70 unresolved groups (`5.9%`) and 86 probable groups (`7.2%`, mostly single-digit copyist slips and rare word codes such as `889`, `960`, `584`, `932`, `323`, `439`, `921`, `948`, `928`) in `Erlund1732-petition` (`dudout/petition_transcription.txt`): blocker: workable
- Original Stenbock–Malmberg captivity key (`E 4698`) and letters (`Ericsberg 005/52` and `005/50`), not digitised in Riksarkivet: blocker: needs-physical-access
- Full Danish contemporary copy of the petition (Rigsarkivet Copenhagen, "Handlingar rörande Fredrik IV:s historia") not yet consulted online: blocker: workable

## Open avenues

1. **Image audit of the 23 probable digit-confusion groups on `R0000422` images 305–309:** Checking the high-resolution Riksarkivet IIIF scans for the ~23 single-digit slips (e.g. `21` vs `41` at `705.10`, `66` vs `60` at `706.14`, `130` vs `136` at `704.8`) can promote most of the 86 probable groups to sure (`S`) without needing any external key.
2. **Additional Swedish K 255 / Karolinska 1710–1714 sibling keys:** Checking the remaining undigitised word entries (`584`, `889`, `932`, `960`) against other Swedish chancery letters in K 255 or sibling 1710–1714 volumes (such as `bender1712` / `stade1710`) can resolve the last open word codes.
3. **Danish Rigsarkivet copy and Malmström (1901) full quotations:** Locating the Danish contemporary decipherment copy in Copenhagen would resolve the handful of opaque clusters (`698.7`, `703.16–17`, `704.9`, `705.3`, `707.7`).

## Escalation

- [x] siblings — cross-matched against Riksarkivet K 255 (`targets/stenbock1714`, 1714) and K1710 (`targets/stade1710`, 1710); confirmed identical system (`z = +25.30` overall, `z = +12.48` on held-out p. 705).
- [x] clear-pages — inspected Erlund's clear text and partial interlinear glosses in `dudout/petition_transcription.txt` and `R0000422` Lit. L, plus all 36 Swedish pages of K 255 (`A0073659`).
- [x] known-key — checked Erlund's Lit. F (`key_litF.json`), K1710 (`stade1710/key.tsv`), and rebuilt K 255 (`key_k255_v4.tsv`).
- [x] print — Malmström (1901) quotations (~12% of petition) already integrated in `dudout/evidence/c04/`.
- [ ] physical-access — `E 4698` and `Ericsberg 005/52` remain undigitised in Riksarkivet Stockholm.

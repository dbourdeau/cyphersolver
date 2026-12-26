# Van Dedem (Constantinople) to the Burger Agent M. van der Goes, No. XVIII, 10 July 1799 (Exh. 26 Aug 1799) — DECODE R1895

Status: already solved in archive — complete contemporary Foreign Ministry decipherment located in `NL-HaNA 2.01.08 inv. 346`, scans `0644` (right) and `0645` (left) (`N° 4 Secr Exh 17 Aug 1799`, filed with the `Prima` exemplar on scans `0642`, `0643`, `0645`); all `385` marked code groups of `DECODE R1895` (the `Duplicaat` exemplar on scans `0651`, `0652`, `0650`, `N° 3 Secr Exh 26 Aug 1799`) collated against `Prima` and aligned to a `636`-row Croiset-style Dutch codebook (`key_constantinople_1799.tsv`: `629` lexical/syllabic entries + `7` framing controls) reconstructed across seven Dutch cipher/decipherment dispatches of `1798–1800` (`1,260` code groups) in `inv. 346`.

Split on 14 Oct 2026 from `../dedem1788/` under the one-key rule (George Lasry, 14 Oct 2026). Catalogue entry 225 originally grouped `R1895` with Van Dedem's `1788–93` dispatches to Van de Spiegel (`R2120`, `R2122`, `R2131`), which use Kroll's `3,839`-group unmarked homophonic word code (`NA 1.02.20 inv. 785`; `docs/dedem1788.html`). Worked 21 Sept 2026 (system noted from the DECODE images as a Croiset-style marked `2–3`-digit code), 1 Dec 2026 (Brice Dudout, PR `#1252`, `dudout/`: blind + NA-checked `385`-group transcription of `R1895` and identification of the bilingual French/Dutch marked code via `NA 2.01.08 inv. 204A` scan `0240`, the `25 Jan 1799` French letter `No. 24`, and the `3 Dec 1798` Dutch letter, leaving `R1895` at `~27%` / unread), and 4 Dec 2026 (`tttzqw` with Gemini 4 Carbon, audited by OpenAI Codex: located the complete contemporary decipherment of `No. XVIII` on `inv. 346` scans `0644–0645` plus five additional `1799–1800` sibling Dutch cipher/decipherment dispatches, collated `Prima` and `Duplicaat`, and rebuilt `636` rows of the Dutch codebook).

## Prior transcription and French/Dutch code tables (Brice Dudout, 1 Dec 2026, `dudout/`)

Prior to the location of `No. XVIII`'s contemporary decipherment below, Brice Dudout (`dudout/`, PR `#1252`) transcribed the `385` code groups of `R1895` blind from the DECODE images and checked them against the Nationaal Archief scans (`385/385` numeric agreement with `R1895_transcription.txt`), and identified a period decipherment worksheet (`NA 2.01.08 inv. 204A`, scan `0240`) belonging to French letter `No. 24` (`25 Jan 1799`, `353` French entries) alongside the `3 Dec 1798` Dutch letter (`dudout/README.md`, `dudout/cle-constantinople-1799-partielle.tsv`).

---

## 1. Archival Collation of `DECODE R1895` (`No. XVIII`) and Sibling Dispatches in `NL-HaNA 2.01.08 inv. 346`

`DECODE R1895` is filed in Nationaal Archief (The Hague), **2.01.08** (*Ministerie van Buitenlandse Zaken, 1796–1810*), **inv. 346** (incoming secret and ordinary dispatches of Ambassador Frederik Gijsbert van Dedem van de Gelder from Constantinople and Bucharest, `1798–1802`; online viewer: <https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/346/file>).

### `DECODE R1895` = `No. XVIII Duplicaat` (written `10 July 1799`, exhibited `26 August 1799`)
- **True dispatch date (`10 July 1799`):** DECODE's metadata date `1799-08-26` records the Hague Foreign Ministry exhibition docket (`N° 3 Secr Exh 26 Aug 1799`) on the `Duplicaat`. Both the cleartext closing of the `Duplicaat` (`scan 0651` left: `Constantinopolen den 10 Julij 1799`) and the Ministry decipherment header (`scan 0644` right: `Pera van Constant: 10 Julij 1799`) date `No. XVIII` to **10 July 1799**. As Van Dedem explains in the accompanying `No. XX origineel` (`25 July 1799`, `scan 0651` left), dispatches routed via Vienna were being intercepted, so he enclosed this `Duplicaat` of `No. XVIII` via a merchant channel.
- **Page-by-page physical mapping of `DECODE R1895` (`Duplicaat`) vs. `Prima` and Contemporary Decipherment:**
  - `DECODE R1895 P1` (`IMG_R1895_I9368_P1`): unrelated clear French leaf signed Schimmelpenninck (misfiled on DECODE).
  - `DECODE R1895 P2` (`IMG_R1895_I9369_P2`) = **`inv. 346` scan `0651` right**: headed `N° XVIII. & N° XX origineel. / Duplicaat. / N° 3 Secr Exh 26 Aug 1799 / Búrger Agent!`, carrying **14 cipher lines** (`166` code groups; `docs/dedem1799_p2.jpg` crops off the right-margin column and bottom four lines, which scan `0651` right preserves intact).
  - `DECODE R1895` second cipher page (`P4`) = **`inv. 346` scan `0652` left**: **17 cipher lines** (`190` intended code groups + `2` inline `—` pause dashes after groups `195` and `344`, i.e. stream positions `196` and `346`, plus two struck-through scribal false starts on L2 between `247"` and `738"` and L11 between `76x` and `820=` annotated in `R1895_transcription.txt`).
  - `DECODE R1895` third cipher page + clear continuation (`P3`) = **`inv. 346` scan `0650` right** (folded outside the `0651–0652` bifolium; `scan 0653` is `No. XIX Duplicaat`, not `No. XVIII`): **3 concluding cipher lines** (`29` code groups; page totals `166 + 190 + 29 = 385`) followed immediately by the Dutch cleartext continuation (`Ten gevolge van het aan Ul: bij mijn voorige van den 25 Junij...`), whose physical verso concludes on **`scan 0651` left** (`kunnen gaan. Ons voorneemen is, om van Varna, de reijs over land na Bucharest... Constantinopolen den 10 Julij 1799`, followed directly on the same page by `N° XX` of `25 July 1799`).
  - **`No. XVIII Prima` (`N° 4 Secreet Exh 17 Aug 1799`):** **`inv. 346` scans `0642` right** (`14` cipher lines), **`0643` left** (`17` cipher lines), and **`0645` right** (`2` cipher lines + identical cleartext continuation).
  - **Complete Contemporary Foreign Ministry Decipherment of `No. XVIII`:** **`inv. 346` scans `0644` right and `0645` left**, headed `N° 18 / Pera van Constant: 10 Julij 1799 / N° 4 Secr Exh 17 Aug 1799 / Van den Amb:r van Dedem van de Gelder` and closing `(get:) F: G: van Dedem van de Gelder.` (`R1895_contemporary.txt`).

### Seven-Dispatch Dutch Corpus in `NL-HaNA 2.01.08 inv. 346` (`1798–1800`)

| ID | Dispatch & Place | Dispatch Date | Hague Docket | Cipher Scans (`inv. 346`) | Decipherment Scans | Numeric Groups | Active Body | Framing (`NULL` + `CTRL`) | Inline `--` |
|---|---|---|---|---|---|---:|---:|---:|---:|
| `D1_1798` | Pera -> Uitvoerend Bewind | 3 Dec 1798 | `Secr no 2 Exh 9 Jan 1799` | `0508` R (`17` ll.), `0509` L (`5` ll.) | `0509` R, `0510` L | `354` | `338` | `7` + `432=` .. `257x` + `7` | `0` |
| **`R1895`** | **`No. XVIII`, Pera -> Van der Goes** | **10 Jul 1799** | **`Exh 17 Aug` (`Pri`) / `26 Aug 1799` (`Dup`)** | **`0651` R, `0652` L, `0650` R (`Dup`); `0642` R, `0643` L, `0645` R (`Pri`)** | **`0644` R, `0645` L** | **`385`** | **`370`** | **`7` + `432=` .. `257x` + `6`** | **`2`** |
| `D3_N21` | `No. XXI`, Pera -> Van der Goes | 10 Aug 1799 | `Secr N° 6 Exh 17 Sept 1799` | `0658` L (`11` ll.) | `0656` R | `153` | `137` | `6` + `432=` .. `257x` + `8` | `0` |
| `D4_N25` | `No. XXV`, Pera -> Van der Goes | 25 Sept 1799 | `Secr. N° 3 Exh 29 Oct 1799` | `0670` R (`7` ll.) | `0671` R | `69` | `58` | `5` + `578~` .. `257x` + `4` | `3` |
| `D5_N29` | `No. XXIX`, Bucharest -> Van der Goes | 18 Nov 1799 | `Secr Exh 20 Dec` (`Pri`) / `17 Dec 1799` (`Dup`) | `0684` R (`Pri`), `0688` R (`Dup`) | `0686` R | `102` | `91` | `4` + `900~` .. `734=` + `5` | `0` |
| `D6_N30` | `No. 30`, Bucharest -> Van der Goes | 30 Jul 1800 | `Secr. Ontf 29 Aug 1800` | `0078` R (`9` ll.) | `0079` R | `98` | `84` | `7` + `410x` .. `734=` + `5` | `1` |
| `D7_N32` | `No. 32`, Bucharest -> Van der Goes | 20 Aug 1800 | `Secr. Ontf 19 Sept 1800` (`12 Aug` on clear) | `0083` R (`9` ll.) | `0084` R (para. 2) | `99` | `85` | `6` + `578~` .. `996x` + `6` | `1` |
| **Total** | | | | | | **`1,260`** | **`1,163`** | **`83` `NULL` + `14` `CTRL` = `97`** | **`7`** |

*(French dispatches in the same marked codebook also stand in `inv. 346`, e.g. `No. 24` of `25 Jan 1799` on scans `0540–0546`; only the seven Dutch dispatches are aligned in `inv346_dutch_alignments.tsv`.)*

---

## 2. Structure of the 1798–1800 Constantinople Croiset-Style Code (`key_constantinople_1799.tsv`)

Reconstructing `636` distinct rows (`629` lexical/syllabic entries = `584` `HIGH` + `45` `PROB`, plus `7` `CTRL` framing codes; `0` `HIGH` conflicts across all `1,267` stream tokens) establishes a five-series Croiset-style marked nomenclator closely parallel in design to the Batavian Foreign Ministry nomenclators compiled in the bureau of S. E. Croiset (`NA 2.21.045`), though no surviving Constantinople key booklet has yet been located to confirm authorship directly:

1. **Five Attested Series (`4` Superscript Marks + Unmarked):**
   - **Unmarked (`13..679` attested):** Primarily political, geographic, and diplomatic entities (`52 = d'Ottomane Porta`, `82 = de Bataafsche Republiek`, `83 = de Bataven`, `186 = Wallachijen`, `202 = Engelschen Ambassadeur`, `246 = Egipten`, `255 = Bucharest`, `267 = natien`, `270 = den Engelschen Minister`, `412 = de Fransche natie`, `502 = het Fransch`, `679 = berichten`), alongside occasional bare letters/syllables (`13 = n`, `207 = ge`, `393 = ste`, `447 = be`).
   - **`=` (double horizontal overbar, `14=` and `401=..999=` attested):** Alphabetical columns covering **`A – E`** across `401=..999=`, plus a low-number outlier `14= = e [PROB]` (`D1@194` in `toneele`) (e.g., `413= aak, 416= aange, 422= af, 423= ag, 424= agg, 425= al, 426= alle, 430= als`; `527= belang, 528= ben`; `653= aller, 655= alsdan, 656= alsnog`; `748= be, 755= be [PROB], 756= beur, 759= blijven`; `882= da, 884= daarom, 888= de, 898= des, 903= die, 911= doen, 916= dringen, 924= eer, 927= eerst`).
   - **`~` (wave / tilde, `4~..999~` attested):** Alphabetical columns covering **`C/D – N`** (e.g., `38~ dagelijks, 39~ dat, 41~ de`; `113~ dagen, 114~ dat, 116~ de, 117~ declareer, 118~ de concert, 122~ den, 124~ der, 138~ doch, 141~ door`; `397~ en, 398~ ende, 399~ ens`; `526~ goed, 527~ Gouvernement, 529~ groot`; `885~ informatie, 888~ instan`; `943~ me, 948~ moment, 951~ mit, 952~ mijner, 974~ nood, 979~ nut`).
   - **`x` (cross / saltire, `4x..984x` attested):** Alphabetical columns covering **`L – Z`**, plus attested single-vowel entries (`604x = e`, `608x = u [PROB]`). Collation of `Prima` and `Duplicaat` proves that upright/slanted `+` and tilted `x` are allographic variants of **one** series mark (`x`): the clerk alternates freely between them on identical groups across copies (e.g. `R1895` group `168` `Prima` `88x` vs. `Duplicaat` `88+` = `maar`). Examples: `11x maaken, 12x maar, 26x meriteer, 27x met, 28x mid, 29x mijn, 31x minister, 34x moet, 49x nieuws, 50x nog, 51x noodig`; `894x teffens, 895x tegendeel, 896x telk, 897x ten`.
   - **`"` (double acute, `17"..990"` attested):** Alphabetical columns covering **`S – Z`** (with `U` entries at column feet: `122" U, 274" uit, 356" Uwe, 432" U`) and Constantinople titles (`505" = d'Ottomane Porta`, `575" = Constantinopel`, `580" = Ottomane Rijk`, `781" = Zijn Hoogheid`, `794" = d'Envoyé`, `805" = van Pruissen`, `851"/918" = de Porte`, `885" = Bataafsch`, `920" = 't Ottomane Ministerie`, `925" = van den Reis-Effendi`, `990" = 't Ottomane Hof`). Apparent `#`/`‡` signs on `44` at `Duplicaat` P2 L6 (twice) and `Prima` P2 L8 are crossed self-corrections for `44"` (`= te`), confirmed cleanly as `44"` on the sister copy in all three places.
2. **Column-Stride Homophones (`+75 / +76 / +150`):**
   Across the `~`, `x`, and `"` series, `12` verified homophone pairs (`verify_dedem1799.py`) share identical normalized values at constant numeric offsets of `+75`, `+76`, or `+150`, supporting a multi-column layout of ~75–76 rows per column in those marked tables (without fixing the exact capacity of unattested columns or series): `39~ / 114~ = dat` (`+75`), `63~ / 138~ = doch` (`+75`), `66~ / 141~ = door` (`+75`), `801~ / 877~ = ik` (`+76`), `207~ / 357~ = ge` (`+150`), `27x / 103x = met` (`+76`), `86x / 162x = maak` (`+76`), `197x / 273x = niet` (`+76`), `740x / 816x = te` (`+76`), `897x / 973x = ten` (`+76`), `615" / 690" = zal` (`+75`), `631" / 706" = zijn` (`+75`).
3. **Framing Control Codes and Nulls:**
   Every dispatch opens with `4–7` null groups (which occasionally reuse active numbers such as `82` at `R1895` group `1` before `<begin>`) followed by a homophonic **`<begin>`** control (`432=` in `D1`, `R1895`, `D3`; `578~` in `D4`, `D7`; `900~` in `D5`; `410x` in `D6`), and closes with an **`<end>`** control (`257x` in `D1`, `R1895`, `D3`, `D4`; `734=` in Bucharest `D5`, `D6`; `996x` in `D7`) followed by `4–8` trailing nulls to fill out the final cipher line.

---

## 3. Textual, Stemmatic, and Historical Findings on `DECODE R1895` (`No. XVIII`)

- **Historical content (`R1895_decryption.md`, `R1895_reading.md`, `R1895_translation.md`):** Writing *"In groote secretesse"* from Pera on `10 July 1799` during the War of the Second Coalition, Van Dedem informs Foreign Agent Maarten van der Goes that daily representations alleging that his presence harms the interests of the Coalition powers (`der gecoaliseerden`) have compelled the Ottoman Porte to press for his departure. Convinced from indirect assurances and flattering compliments that the Porte harbors nothing personal against him and desires his immediate return once affairs settle, Van Dedem resolves—with the approval (`onder aggreatie`) of a member of the Ottoman Ministry willing to favor the arrangement (identified explicitly in sibling `No. XXI` a month later as the `Reis-Effendi`)—not yet to leave the Ottoman Empire altogether, and to avoid useless expenses for a costly journey, by relocating provisionally to **Bucharest in Wallachia**, where he will remain `à portée` to obtain regular intelligence from Constantinople and report to The Hague, while trying to stay until the end of the Dog Days (`Hondsdagen`). In the clear continuation (`scans 0650 right – 0651 left`), he adds that the insecurity of the overland roads (`d'onveijligheijd der weegen`) toward Adrianople forces him to cross the Black Sea to Varna aboard a `120`-man Russian transport ship offered by the Russian envoy.
- **Collation of `Prima` and `Duplicaat` (`2–2` directional split):** Across all `385` code groups (`387` stream tokens with the two `--` pause dashes), `Prima` and `Duplicaat` agree `100%` (`385/385`) on normalized series marks and differ on only **four** digits:
  1. Group `61`: `Duplicaat` `337"` vs. **`Prima` `537"`** (`= worden`, confirmed by `D4@58` `537" = worden` and the `"` `W`-column `528" weer, 535" willen, 537" worden`).
  2. Group `246` (stream `247`): `Duplicaat` `605x` vs. **`Prima` `608x`** (`PROB = -u-` in `65" 608x 454x = ter-u-g`).
  3. Group `269` (stream `270`): **`Duplicaat` `401x`** vs. `Prima` `40x` (`PROB = -s-` inside `bespaaren`, where `Prima` lacks the final `1`, just as `D5 Duplicaat` lacks the final `1` of `481" -> 48"`).
  4. Group `309` (stream `310`): **`Duplicaat` `44"`** vs. `Prima` `14"` (`= te` before `255 = Bucharest`, confirmed `18x` across the corpus).
  Neither witness is an unedited copy of the other, consistent with independent copying from a Constantinople draft (though copying with correction cannot be ruled out on four variants alone).
- **Literal key output vs. 1799 clerk's fair copy:**
  - `R1895_decryption.md` gives the unedited line-by-line mechanical lookup of `R1895_transcription.txt` (`Duplicaat`) under `key_constantinople_1799.tsv` (verified across all `34` cipher lines in `verify_dedem1799.py`), keeping `[null]`, `<begin>`, `<end>`, and the unvalued `Duplicaat` slips `[337"]` (group `61`) and `[605x]` (group `246`) visible in place.
  - Parenthetical `(te voldoen)` on scan `0644` lines `5–6` stands between groups `83–84` (`489= 916= = aan-dringen`) and `85–86` (`801~ 999~ = ik mij`) and corresponds to **zero** cipher groups; it is marked `[te voldoen]` in `R1895_reading.md` and `[in order to satisfy]` in `R1895_translation.md`.
  - Groups `77–79` (`923x 723~ 567x`) spell `Resi-[?dentie]-plaats` (compare `No. XXV` `@60–62` `923x 722~ 567x = Resi-dentie-plaats` and `residentie plaats` in Van Dedem's clear continuation three lines below the cipher), abridged to `plaats` by the 1799 clerk; marked `resi[?dentie]plaats` in `R1895_reading.md` alongside all other morphological completions, witness substitutions, and `PROB` groups (`v2_score.py`: `251 / 264 = 0.951` sure words, `13` holes, `hole_rate = 0.049`, `explicit holes 21/23 = 0.913`).
  - Inline pause dashes `--` after groups `195` (`760x = redenen`, stream `196`) and `344` (`689" = zaak`, stream `346`) mark clause boundaries without consuming words.

---

## 4. Cross-Dispatch Validation (`verify_dedem1799.py`, `validation_dedem1799.txt`)

- **Methodological scope:** All seven `NL-HaNA 2.01.08 inv. 346` Dutch cipher/decipherment pairs were inspected in the archival scan sweep (`29 Nov 2026`) before final alignment, so `verify_dedem1799.py` tests cross-dispatch table transfer and corpus consistency rather than a blind pre-registered prediction.
- **6-sibling key transfer onto raw `DECODE R1895` (`key_siblings_6_only.tsv`):** Compiled from the six sibling Dutch dispatches (`D1, D3, D4, D5, D6, D7`, `875` code groups; `492` entries = `485` lexical/syllabic + `7` controls) without `R1895` rows, and applied to raw `R1895_transcription.txt` (`Duplicaat`) after automatic framing via sibling controls `432=..257x` (`370` active body groups):
  - **Direct label comparison vs. final `R1895` alignment:** covers `202 / 370` (`54.6%`) raw `Duplicaat` body groups (`203 / 370 = 54.9%` canonical) and matches **`182 / 202` (`90.1%`)** exact normalized labels on raw `Duplicaat` (**`183 / 203` = `90.1%`** canonical) prior to cross-dispatch syllable-boundary harmonization.
  - **Monotonic exact-morpheme character alignment (`len >= 2`):** places `541 / 608` characters (`89.0%` of decoded characters in covered pieces of length `>= 2`; `39.5%` of all `1,368` normalized letters in `R1895_contemporary.txt`) in strictly monotonic non-overlapping order, vs. `1,000` value-shuffled keys (`mean = 122.39`, `SD = 11.85`, `max = 163`) -> **`z = +35.32`** (`empirical p = 0.000999`, enforced by executable assertions in `verify_dedem1799.py`).
- **7-dispatch harmonized annotation consistency:** Across `inv346_dutch_alignments.tsv`, `185` lexical/syllabic codes (`183` `HIGH` + `2` `PROB`: `705=`, `950~`) appear in two or more dispatches (`681` covered occurrences total), while `444` codes (`401` `HIGH` + `43` `PROB`, including `723~`, which occurs twice within `R1895`) appear in a single dispatch only and have no cross-dispatch test. Over the `677` covered occurrences of the `183` multi-dispatch `HIGH` codes, annotation consistency is `677 / 677` (`100.0%`).

---

## 5. The same code in 1803 (`dudout/inv347-1803/`, Brice Dudout, PR #1575, lead 7051)

Brice Dudout (with Claude Opus agents, 9 Dec 2026) found the code still in use at Constantinople in July 1803, in
NL-HaNA 2.01.08 **inv. 347** (Van Dedem to Van der Goes, 1802-1807). Every 1802-1803 cipher dispatch there has its
Ministry decipherment on the leaf beneath it, so these are already solved in the archive; what is new is that the
1799 table, extended, is the 1803 code. Details in `dudout/inv347-1803/NOTES.md`.
- The unchanged 1799 table failed a pre-registered test on No. 30 (S 0.696 against a bar of 0.85).
- Table v2 (`dudout/inv347-1803/key/TABLE-V2-1803.tsv`, 754 codes) adds 42 values from No. 30 and 96 from No. 26, both
  aligned with their decipherments, and drops 387~ and 412.
- PREREG-347b, frozen 08:59:15 GMT and amended (A1, a mechanical cut of the cipher at 246 groups, because the high-
  resolution decipherment of No. 29 ends mid-sentence) at 09:01:33 GMT, then measured at 09:02:03 GMT on the blind
  No. 29: S **0.886**, 35 runs, 200 shuffled tables at most 0.318: PASS. The three times are RFC 3161 DigiCert stamps;
  at review (9 Dec 2026) every imprint matched its manifest, the manifest hashes matched the files, and the measurement
  reproduced to the digit. The test is not in the `tools/holdout/` format; a pass shows the table is far from random
  on that passage, not that every value is right.
- Not done: the end of No. 26 (scan 0053 R) and Nos. 2, 14, 31 and 40 (all with decipherments); no 1803 dispatch in
  this code without a decipherment was found, so nothing in inv. 347 is left to read. The 1803 begin control is unknown.
- `targets/toulon1803/NOTES.md` describes inv. 347 (Dedem 1803) as "a seven-series code with double overbars"; the
  PREREG-347b pass says it is this five-series code extended. That line in toulon1803 was corrected at review (9 Dec 2026).
- Lead 7051 closed as read (contemporary decipherments) at review.

## 6. The other direction: The Hague to Van Dedem, 1798-1802 (`hague1798/`, minimumnz, issue #4109)

minimumnz (with Claude, 26 Dec 2026) found five items in this code in the legation's own archive, NL-HaNA 1.02.20
**inv. 885**: letters of 23 Oct 1798, 18 June 1799, 5 Nov 1799 and 28 Oct 1800, and a State Council resolution of 6 Dec
1802, 1,298 groups in all. Three have the meaning written under the groups by the recipient's clerk. The two others have none, but the
ministry's plain drafts of both survive (2.01.08 inv. 119 scan 0090; inv. 52 scans 0320-0322). So all five are read
from existing decipherments. Groups, values, Dutch texts and translations are in `hague1798/`, with what the review
checked. 277 of the 469 codes seen there are not in `key_constantinople_1799.tsv`; they stay in `hague1798/values_885.tsv`
with their source, and the main table is unchanged. The letter of 28 Oct 1800 answers No. 32 (`D7_N32`).

## Transcription doubts
- `124~` (`R1895` `Duplicaat` P1 L2 group 12, group 24) - read: `124~`; checked: image, decode, transcription; thickened wave `~` on `Duplicaat` (`scan 0651` right), confirmed as clean `124~` (`= der`) on `Prima` P1 L3 group 1 (`scan 0642` right) and in `D3@20`, `D6@43`
- `658~` (`R1895` `Duplicaat` P1 L3 group 11, group 36) - read: `658~`; checked: image, decode, transcription; thickened wave `~` over an initial stroke on `Duplicaat`, confirmed as clean `658~` (`= -ing` of `aanvoering`) on `Prima` P1 L4 group 2 and `11x` across the corpus
- `860~` (`R1895` `Prima` P1 L10 between `917x` and `628"`, group 112) - read: `860~`; checked: image, decode, transcription; interlineated above the baseline on `Prima` (`scan 0642` right) and written inline on `Duplicaat` P1 L10 group 5 (`scan 0651` right, with reworked initial `8`), aligning to `hier` (`zou willen laaten blijven`)
- `337"` vs. `537"` (`R1895` group 61: `Duplicaat` P1 L6 group 1 vs. `Prima` P1 L6 group 4) - read: `337"` on `Duplicaat`, `537"` on `Prima` (canonical `537"`); checked: image, decode, transcription; `Duplicaat` writes two-loop `3` (`337"`), whereas `Prima` writes flagged `5` (`537"` = `worden`, confirmed by `D4@58` `537" = worden`)
- `44"` (`R1895` `Duplicaat` P2 L6 groups 3 & 12 and `Prima` P2 L8 group 6) - read: `44"`; checked: image, decode, transcription; `"` crossed by a horizontal stroke (`‡`-like form) on one copy, confirmed cleanly as `44"` (`= te`) on the sister copy in all three places
- `605x` vs. `608x` (`R1895` group 246 / stream 247: `Duplicaat` P2 L8 group 3 vs. `Prima` P2 L7 group 10) - read: `605x` on `Duplicaat`, `608x` on `Prima` (canonical `608x`); checked: image, decode, transcription; `Duplicaat` writes `5` (`605x`), whereas `Prima` writes closed `8` (`608x = -u- [PROB]` in `ter-u-g`)
- `401x` vs. `40x` (`R1895` group 269 / stream 270: `Duplicaat` P2 L10 group 3 vs. `Prima` P2 L9 group 8) - read: `401x` on `Duplicaat`, `40x` on `Prima` (canonical `401x`); checked: image, decode, transcription; `Prima` lacks trailing `1` inside `bespaaren`
- `44"` vs. `14"` (`R1895` group 309 / stream 310: `Duplicaat` P2 L13 group 10 vs. `Prima` P2 L12 group 12) - read: `44"` on `Duplicaat`, `14"` on `Prima` (canonical `44"`); checked: image, decode, transcription; `Prima` lacks the crossbar of initial `4` at the right margin (`44" = te` before `255 = Bucharest`)
- `218"` (`D1_1798` P1 L12 between `254~` and `246x`, group 186) - read: `218"`; checked: image, decode; inserted above a `T`-shaped caret on `scan 0508` right (`218" = tijd` in `om ter zijner tijd mede`, confirmed by `218" 399" = tijd-verlies` on L14)
- `481"` vs. `48"` (`D5_N29` group 51: `Prima` L5 group 4 vs. `Duplicaat` L5 group 1) - read: `481"` on `Prima`, `48"` on `Duplicaat` (canonical `481"`); checked: image, decode, transcription; `Duplicaat` (`scan 0688` right) lacks trailing `1` (`481" = zullen`, matching `R1895` group `318` / stream `319` `481" = zull-ende`)
- `850=` (`D6_N30` L7 between `222x` and `472~`, group 74) - read: `850=`; checked: image, decode; inserted above a `Y`-shaped caret on `scan 0078` right (`850= = -eer-` inside `admitteeren`)

## Remaining gaps
- Original physical Constantinople codebook booklet (to recover cells unattested across `inv. 346` and resolve the `45` `PROB` syllable/word entries) - blocker: needs-physical-access; no digitized copy of the Constantinople codebook is known, so locating a surviving booklet requires on-site archival consultation in The Hague (`NA 2.21.045` or `NA 1.02.20`)

## Escalation
- [x] siblings: located and aligned six sibling Dutch cipher/decipherment dispatches (`1798–1800`) plus the `Prima` of `R1895` in `NL-HaNA 2.01.08 inv. 346` (`1,260` code groups total), alongside French letter `No. 24` of `25 Jan 1799` (`dudout/`)
- [x] clear-pages: located the complete contemporary Foreign Ministry decipherment of `No. XVIII` (`R1895`) on `inv. 346` scans `0644–0645` and transcribed the cleartext continuation (`scans 0650–0651`)
- [x] known-keys: ruled out `1788–93` Kroll codebook (`NA 1.02.20 inv. 785`) and `1801–03` St Petersburg `item 34313` (six-series with `^` caret and trailing `-`); French decipherment worksheet `NA 2.01.08 inv. 204A` scan `0240` found and used (`dudout/`, 1 Dec 2026); reconstructed `636` rows (`629` lexical/syllabic + `7` controls) of the `5`-series (`unmarked, =, ~, x, "`) Dutch table (`key_constantinople_1799.tsv`)
- [x] print: checked Waldeck, Boom, and printed Batavian diplomatic sources; unpublished outside the Nationaal Archief file
- [x] key-rebuild: `key_constantinople_1799.tsv` (`636` rows) and 6-sibling `key_siblings_6_only.tsv` (`492` rows, `182/202` raw label matches and `z = +35.32` on `R1895`) rebuilt and verified (`verify_dedem1799.py`)
- [n/a] retry: `DECODE R1895` meets the read bar (`read_share = 0.951`, `251 / 264` sure words, `13` holes on `v2_score.py` with every witness restoration, `PROB` value, and clerk supplement marked)

## Conditions of use of the images
No images are committed with this contribution (PR #1265); all references cite `DECODE R1895` and Nationaal Archief (`NL-HaNA 2.01.08 inv. 346`) scan numbers only. Two access routes are involved: (1) on `21 Sept 2026` the project session fetched `DECODE R1895` under DECODE access; (2) on `29 Nov` and `4 Dec 2026` contributor `@tttzqw` downloaded the public IIIF scans of `NL-HaNA 2.01.08 inv. 346` from the Nationaal Archief online viewer (<https://www.nationaalarchief.nl/onderzoeken/archief/2.01.08/invnr/346/file>). Under Nationaal Archief's published scan terms (<https://www.nationaalarchief.nl/en/research/terms-of-use-for-scans-of-documents-maps-and-photos>), scans with a download button and a Public Domain / CC0 marking may be freely reused; `2.01.08 inv. 346` provides the public download button for all scans, while no item-level CC0/Public Domain badge was confirmed on the inventory viewer page, and AI-assisted reading of the scans was not separately raised with the archive.

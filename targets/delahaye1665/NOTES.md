# Notes — `delahaye1665`: four letters of Denis de La Haye-Vantelet in the Colbert–De la Haye cipher (BnF MS Mélanges de Colbert 134bis, fols. 694v–709r; Mélanges de Colbert 138, fols. 438r, 441r–442r)

Status: read in part. One key (`key.tsv`), four letters:

| Letter | Date, to | Source | Words exact |
|---|---|---|---|
| 1 | 23 Dec 1665, copy to Louis XIV | Colbert 134bis, fols. 694v–705v (`f271L`–`f282L`) | 79.5% |
| 2 | 25 Dec 1665, duplicata to J.-B. Colbert | Colbert 134bis, fols. 707r–709r (`f283R`–`f285R`) | 80.5% |
| 3 | 11 June 1666, to Colbert | Colbert 138, fol. 438r (`f443`) | 86.2% |
| 4 | 27 May 1666, to Colbert | Colbert 138, fols. 441r–442r (`f446`–`f447`) | 94.4% |

Key replay over the four letters: 1,850 of 2,288 words exactly as `key.tsv` gives them (80.9%), 414 marked, 19 unread, 0 unmarked; 145 open-code positions. Letters 3–4 were first submitted as `delahaye1666` (PR #2839) and are combined here after the review of 20 Dec 2026 ("one key, one entry"; Tomokiyo calls it one cipher, 1665–1667).

Method: read with known key. S. Tomokiyo's chart is published with these letters: he writes that it allows reading of the undeciphered text of Colbert 134bis f.693/707 and Colbert 138 f.437/441. Seven values come from the clerk's glosses on Colbert 144, fols. 483r–484v. Twenty-five values were recovered from context (next section); each is marked in `key.tsv` and stays in brackets in `reading.md`.

## Historical Context

### Letters 1–2 (December 1665)

Written from **Pera de Constantinople** by **Denis de La Haye-Vantelet**, French ambassador to the Sublime Porte, these two December 1665 dispatches inaugurate La Haye's Constantinople embassy (1665–1670):

- **Letter 1 (23 December 1665, copy to Louis XIV, fols. 693r–705v / `f269R`–`f282L`):** Following a clear-text account of his voyage aboard *Le Cesar* via Malta and the news that the Genoese envoy Count Durazzo had obtained Capitulations from the Grand Seigneur, La Haye reports in cipher his consultations with the Venetian Bailo, his sharp diplomatic protest against Genoese establishment at the Porte, his tense 15 December audience with the Grand Vizier (Köprülü Fazıl Ahmed Pasha), and his dragoman Fontaine's subsequent exchanges with the Caimacan and Vizier over French grievances (including the imprisonment of La Haye's father, Jean de La Haye-Vantelet) and threats of French recall.
- **Letter 2 (25 December 1665, duplicata to Jean-Baptiste Colbert, fols. 707r–709v / `f283R`–`f286L`):** Enclosing the copy of his dispatch to the King, La Haye reports expectations of violent upheaval in the Ottoman Empire, notes surprising Venetian requests for French ships through the *kâhya* at the very moment he is protesting the Vizier's haughtiness, relays English ambassadorial rumours about French naval weakness, and concludes that only firmness and fear will move the Vizier.

### Letters 3–4 (May–June 1666)

Written from **Pera de Constantinople** by **Denis de La Haye-Vantelet**, French ambassador to the Sublime Porte, to **Jean-Baptiste Colbert**, these two dispatches from **May–June 1666** report on French diplomatic negotiations over the Capitulations and on Ottoman–Venetian military operations during the **Cretan War (Siege of Candia)**:

- **Letter 1 (11 June 1666, `fol. 438r` / `f443`):** Following a cleartext account of the Caimacan's handling of French merchant captains (`fol. 437r–v`), La Haye switches to cipher to express satisfaction at negotiating with this Caimacan—the same official who arranged his accommodation with the Grand Vizier (code `62`, recovered from context)—describing him as a gentleman of good breeding, wise, and intelligent, and noting that if he can obtain what he intends to ask regarding the **Capitulations**, no more advantageous terms could be hoped for.
- **Letter 2 (27 May 1666, `fols. 441r–442r` / `f446`–`f447`):** La Haye reports intelligence brought three days earlier by the minister of the Republic of Venice (code `39¯`, recovered from context) that the Grand Vizier, Köprülü Fazıl Ahmed Pasha (code `62`) had been ordered by the **Grand Seigneur** to leave **Adrianople** for **Candia** to capture the stronghold or lose his head, following word that the Venetian forces were making progress and had simultaneously attacked **New Candia** and **Canea**. La Haye confirms the departure from Adrianople but doubts the Venetian force of ten thousand men can take both strongholds against the Grand Seigneur's full army in the kingdom of Candia. After five cleartext lines on his dragoman carrying letters to the Vizier, La Haye reports learning from the Venetian secretary that the Republic has made its greatest effort yet this year to recover what the Grand Seigneur holds in Candia, and that unless its armies are victorious this campaign, Venice will likely make peace with the Grand Seigneur next winter.

## Key rebuild from context (21 Dec 2026)

Every code with no value in the chart was listed with its neighbours in the key output and in the clear text, across all four letters. A value went into `key.tsv` only where most of its places read with it; the source column begins "recovered from context" and gives the evidence. Two of them (`94¨` pi, `97¨` qua) also fill gaps in the chart's own order (`92¨` pa, `93¨` pe, `95¨` po, `96¨` pu, `98¨` que). In `reading.md` every word resting on one of these values stays in brackets, so it counts as a hole on the read bar. Where a value does not fit a place, the reading gives what the place needs as a marked emendation (for example `cam[pa]gne` for `92`, `tel[le]ment` for `66¨`, `marc[ha][nd]s` for `43`), or leaves it open.

| Code | Value | Evidence |
|---|---|---|
| `52` | Visir | stands where the Grand Vizier is named in 33 of 33 places, e.g. 'pris congé du [52]' (f273L.L08) beside the clear 'J'enuoié demander audiance du Visir le 13e' (f273R.L01), 'les lettres escrites par feu son pere [52]' (f275L.L09, Köprülü Mehmed), 'la fierte du [52]' (f283R.L03) |
| `62` | Visir | the Vizier in the 1666 letters, 5 places: 'que [62] est part[y] d'Andrinople' (f447L.L02; Fazıl Ahmed left Adrianople for Crete in May 1666), 'que [62] en usast de la sorte' (f443.L01), 'mon accomodement avec [62]' (f443.L04) |
| `39¯` | Venise | 'ambassadeur de [39¯]' beside 'seigneur baile' (f271R.L01), 'republique de [39¯]' twice (f446.L02, f447L.L09) |
| `40¯` | Venitiens | 'les [40¯] ayent remporté tant d'avantages' (f447L.L03), after 'l'armee venitiene' in the same letter; one place |
| `64` | arme | 'l'[64]e venitiene' = l'armee (f446.L06), 'si les [64]es de la republique' = armees (f447L.L13) |
| `66¨` | Monsieur | 'a [66¨] l'ambassadeur' 12 times (the clear text has 'Monsieur L'Ambassadeur'), 'ce que [66¨] de Lionne' (f277L.L14), 'il estoit a souhetter [66¨] que' (f443.L01, to Colbert), 'vous voyes [66¨] combien' (f284L.L10); 17 of 19 places |
| `65¨` | Majesté | 'vostre [65¨]' 4 times (f271L.L02, f272L.L10, f280L.L08, f281L.L03) and 'sa [65¨]' (f284L.L08) in a letter to the King |
| `36¨` | grand | 'le plus [36¨] prince' (f275R.L14), 'le plus [36¨] et parfaict ami' (f277R.L14), 'les plus [36¨]s ennemis' (f278R.L03), 'faysoit de [36¨]s progres' (f446.L07); 4 of 6 places |
| `92` | cap | 'des [92]itulations' 5 times (f271R.L15, f271R.L16, f272L.L08, f272L.L12, f272R.L17); four other places read pa (campagne, reparer, par), probably 92¨ with the dots not seen |
| `94¨` | pi | recovered from context and table order (92¨ pa, 93¨ pe, 95¨ po, 96¨ pu): 'un pa[94¨]er' = papier (f275R.L08), 'les deux em[94¨]res' (f276R.L13), 'cet em[94¨]re' (f283R.L09), 'mettre sur [94¨]e[d]' (f281L.L13) |
| `97¨` | qua | recovered from context and table order (after 96¨ pu, before 98¨ que): '[97¨]rante' = quarante (f279R.L09), 'et [97¨]yant pris' = qu'ayant (f273L.L07), '[97¨][51¯]nt faict' = qu'ayent (f447L.L09) |
| `57¨` | jo | 'd'au[57¨]urd'huy' twice (f277R.L10, f279L.L16), 'tou[57¨]urs' twice (f284L.L14, f285R.L09), 'trois [57¨]urs' (f446.L03), 'peu de [57¨]urs' (f447L.L02); 6 of 6 |
| `56¨` | ju | 'pre[56¨]dice' = prejudice (f278L.L02), 'peu de [56¨]gement' (f284L.L11); 2 of 4 places |
| `52¯` | y | 'envo[52¯]a', 'renvo[52¯]e', 'veno[52¯]ent', 'vo[52¯]es', 'envo[52¯]er' (f275R.L04, f277R.L07, f278R.L04, f284L.L10, f285L.L03); 10 of 10 places |
| `88¨` | on | 'capitulati[88¨]s' 5 times, 'considerable [88¨] peust' (f271R.L09), 'ils [88¨] esté repceus' (f276R.L16); 9 of 9 places (ont in two) |
| `43` | ve | 'a[43]c' = avec 6 times, '[43]nir' twice, 'tra[43]rse', '[43]lours', '[43]ulent', 'parmi les [43]nitiens'; 15 of 16 places |
| `45` | v | 'a[45]oit' 3 times, 'deb[45]oit' (f272R.L06), 'a[45]oir este' (f276R.L05); 5 of 7 places |
| `76¯` | se | 'mi[76¯]ricorde' (f272R.L05), 'au [76¯]igneur baile' (f271L.L05), '[76¯]s amis' and '[76¯]s ennemis' (f272R.L01, L03), 'et [76¯] batent' (f278L.L16), 'mauvai[76¯] estime' (f281L.L05); 14 of 17 places |
| `51¯` | ye | 'qui a[51¯]nt menagé' (f273R.L07), 'qui n'a[51¯]nt point' (f284L.L07), 'qu'a[51¯]nt faict' (f447L.L09); 3 of 5 places |
| `73` | ma | 'qui [73]voit envoyé' = m'avoit (f271R.L01), 'd'Alle[73]gne' (f273R.L02), 'j'avois de[73]ndé' (f277L.L05), '[73]is si' (f277R.L14); 4 of 4 places |
| `75¯` | sa | 'l'ambas[75¯]deur' twice (f273L.L02, f279L.L15), 'mal [75¯]tisfaict' (f275R.L12), 'donné [75¯] parolle' (f272R.L08); 4 of 4 places |
| `38¯` | vaisseau | 'sur le [38¯] de l'empereur' (f276L.L07), 'trente [38¯]x' (f282L.L03), 'quelques [38¯]x du roy' (f284L.L17); 3 of 4 places |
| `18¨` | dans | 'fort mal [18¨] l'esprit' (f283R.L06), 'du Grand Seigneur [18¨] le royaume de candie' (f447L.L06); 2 of 2 places |
| `03` | s | 'jamai[03]' (f277L.L08), 'pui[03] je' (f274L.L02); 2 of 3 places |
| `93¯` | pe | 'res[93¯]ct' (f280L.L11), 'se [93¯]ut faire' (f276L.L19); 2 of 2 places |

Left open on purpose:

- `54` (16 places, letters 1–2). It names the man who receives La Haye's dragomans and answers for the Porte. The contexts fit the Caimacan or the Vizier's kâhya, and the clear text names "le Kaiaia" once next to it.
- `66` (4 places). Two places read "affaire" ("c'estoit une [66] finie", "menage l'[66] du genois") and two read like `66¨` Monsieur.
- `42¨`, `48¯`, `44` (4 places each), `35¨` (3), `80¨`, `78¯`, `78¨`, `90` (2 each), and about 20 single codes: too few places, or places that disagree.

## Method, tools and checks

### Letters 1–2

- **Key source:** S. Tomokiyo's Cryptiana chart for the Colbert–De la Haye 1665–1667 cipher (`louisxiv0.htm`, reconstructed from BnF MS Mélanges de Colbert 144, fol. 483, 30 July 1667), extended with the 7 primary clerk glosses directly verified on Colbert 144 fols. 483r–484v in sibling PR #2839 (`delahaye1666`: `b=e`, `59/60/61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), totaling 119 primary entries in `key.tsv`. The Colbert 144 gloss search was made for the 1666 letters (below) and not repeated for these.
- **Blind transcription:** Two independent blind readers transcribed all 28 cipher-bearing pages (398 lines: 330 in Letter 1, 68 in Letter 2) from BnF Gallica IIIF v3 1500 px scans (`ark:/12148/btv1b100356263`, `f271`–`f285`) with 0 line-count mismatches and **93.05% exact agreement** (5,661 / 6,084 aligned token slots). All 392 disputes were adjudicated visually by a third blind tie-breaker (`A=203, B=168, NEITHER=10, UNSURE=11`). Zero digits or diacritic marks were altered after the blind merge to fit decoded words.
- **Clear-text and spelled-out neighbours of `52` (the context behind `52 = Visir`):**
  - `f273R.L01` (clear text immediately after `52` on `f273L`): `"J'enuoié demander audiance du Visir le 13e."`
  - `f279R.L04` (clear text): `"la rayson qui a esté escrite cy deuant au Visir"`
  - `f281R.L10` (clear text after `62` / `54` on `f281R`): `"au retour du Visir"`
  - `f284R.L09` (spelled-out cipher letters right after `52` on `f284R.L03, L06`): `"m'ont temoigné" q u e l e vi s i r "s'estoit"`
  - `f285R.L13` (clear text right after `52` on `f285R.L05, L07`): `"On ma voulu dire que Le Visir avoit parlé de rompre"`
- **Tools and AI:** Google Gemini (prior-art check, independent Blind Readers A and B, Blind Tie-Breaker, draft package build, and all five repo check scripts); BnF Gallica IIIF v3; `replay.py`; `control.py`.

### Letters 3–4

- **Key dating note (`KNOWN` vs. `read in part`):** S. Tomokiyo's published Cryptiana chart (`Colbert–De la Haye Cipher 1665–1667`) was reconstructed from a glossed letter dated **30 July 1667** (`BnF MS Mélanges de Colbert 144`, fols. 483r–484v)—roughly **one year later** than these May–June 1666 dispatches. Because the 1667 chart is published and covers 91.47% of tokens before primary gloss extensions (and 95.03% after adding 7 primary-glossed codes from Colbert 144), a reviewer may classify this target as `KNOWN` rather than a new break; `profile.json` records `first_break: false` and `class: "read in part"` because 28 open code tokens (including 7 right-edge gutter cuts on `f447L`) leave exact word recovery at 90.0% (`< 95%`).
- **Blind transcription:** Two independent blind readers transcribed all 31 cipher-bearing lines (`f443`, `f446`, `f447L`, `f447R`) from 2.5x upscaled strips of the BnF Gallica IIIF v3 scans using a neutral copying prompt with explicit diacritic notation (`¨`, `¯`, unmarked, `{?}`). Across **563 cipher tokens**, the two blind readers agreed exactly on **529 / 563 (93.96%)** on both digits and diacritic marks, with 0 line or token-count mismatches and **34 disputes/uncertainties (`D01`–`D34`)**. A third independent blind tie-breaker inspected 3x zoomed crops under randomized `X`/`Y` labels and adjudicated all 34 items strictly from ink strokes (`work/adjudication_delahaye1666.txt`). Zero digits or marks were altered after the blind merge to fit words.
- **1667 key-chart test & sister-leaf primary gloss sweep:** Applying S. Tomokiyo's 1667 base chart mechanically to the blind-merged transcription mapped **515 / 563 tokens (91.47%)**, leaving 48 tokens unmapped. Direct visual inspection of the contemporarily glossed sister letter in **BnF MS Mélanges de Colbert 144** (`ark:/12148/btv1b10035611f`, fols. 483r–484v / `f497`–`f499`, 30 July 1667) confirmed **7 additional codes** directly from contemporary clerk glosses (`b=e`, `59=null`, `60=null`, `61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), raising `key.tsv` to **119 primary-grounded entries** and mapping **535 / 563 tokens (95.03%)**. All remaining 22 unglossed codes (28 token occurrences: 16 context-only codes and 6 gutter/blotted tokens) are kept out of `key.tsv`, documented as `CONTEXT`/`GUTTER` in `work/key_evidence_delahaye1666.tsv`, and marked `[..]` in `reading.md`.
- **1667 chart failure test (codes failing in >= 2 places on blind-merged transcription):**
  1. **`16` (`e` on 1667 chart) appearing where `a` (`15`) is expected (3 occurrences):** `f443.L08` (`evoir` for `avoir`), `f447L.L01` (`evoit` for `avoit`), and `f447L.L04` (`evec` for `avec`). All three were agreed on or confirmed blind as `16` and are flagged below for human eye-check (`16` vs. `15`).
  2. **`31` (`[q]` on 1667 chart) appearing where `p` (`30`) is expected (2 occurrences):** `f443.L05` (`desqrit` for `d'esprit`, `D04` LOW_CONFIDENCE) and `f443.L08` (`de qlus` for `de plus`, `D07` MED). Both are flagged below for human eye-check (`31` vs. `30`).
  3. **`99¨` (`qui` in Colbert 144) appearing where `de` (`99`) or `que` (`98¨`) is expected (3 occurrences):** `f443.L02` (`qui la sorte` for `de la sorte`, `D02`), `f446.L06` (`qui s advis` for `un advis`), and `f447L.L02` (`qui [62]` for `que [62]`). Flagged below for human eye-check.
- **Tools and AI:** Google Gemini (prior-art check, independent Blind Readers A and B, Blind Tie-Breaker, Colbert 144 sister-leaf gloss sweep, draft package build, and all five repo check scripts); BnF Gallica IIIF v3; `replay.py`; `control.py`.

### The four letters together

- **Replay:** `python3 docs/_replay.py delahaye1665 --check` reproduces over 86 cipher runs (52, 19, 1 and 14 by letter): words 1,850 / 2,288 = 80.9% exact, 414 marked, 0 unmarked; units 5,920 / 6,422 = 92.2% exact.
- **Matched control:** `python3 targets/delahaye1665/control.py` shuffles the 31 single-letter values 1,000 times (seed 1665) and scores French lexicon coverage. With the key, 87.13% of decoded letters are covered; the shuffles average 62.49% (sd 4.34%, max 76.68%), and none reaches the key (z = +5.68). Output in `control_out.txt`.
- **Reading check:** `python3 docs/_check_reading.py delahaye1665`: clean share 0.485 ("marginal"; 0.429 before the key rebuild), translated 4/4.

## Transcription doubts

### Letters 1–2

The 12 highest-impact non-gutter doubts are ranked below for Will Williams's blind eye-check (done 20 Dec 2026; results on each line) (bounding boxes are on the 1500 px wide full-opening BnF IIIF scans `fNNN/full/1500,/0/default.jpg`). Each exemplar represents a systematic digit or diacritic confusion class across the 28 pages (gutter-clipped tokens are excluded here and listed under `## Remaining gaps`):

- `#1` `19¯` vs `16`/`18¯` (`f272R.L01` tok 7/14; 1500 px box `[765, 72, 1440, 162]`; affects 44 marked words) - read: `r[e]cepvoir` (`ricepvoir`); checked: image, decode, transcription, human eye (digit/mark: `19¯` vs `16`/`18¯`). Eye check (W. Williams): last digit `9`; `19¯` confirmed as read, so the misfit is not a reading error.
- `#2` `99¨` vs `98¨` (`f272L.L18` tok 2/18; 1500 px box `[60, 1007, 735, 1097]`; affects 23 marked words) - read: `qu[e] [..]` (`qui [..]`); checked: image, decode, transcription, human eye (digit `9` vs `8`). Eye check (W. Williams): last digit `8`; corrected to `98¨` (`que`), now exact.
- `#3` `76¯` vs `26¯` (`f271R.L10` tok 10/18; 1500 px box `[765, 567, 1440, 657]`; affects 17 words) - read: `l'etabli[sseme]nt` (`letabli{76¯}bant`); checked: image, decode, transcription, human eye (digit `7` vs `2`). Eye check (W. Williams): undecided; left as read.
- `#4` `43` vs `43¯` (`f271R.L17` tok 7/10; 1500 px box `[765, 952, 1440, 1042]`; affects 16 words) - read: `a[..]c` (`a{43}c`); checked: image, decode, transcription, human eye (diacritic mark: macron `43` vs `43¯`). Eye check (W. Williams): no bar; `43` confirmed as read.
- `#5` `24` vs `24¨` (`f277L.L16` tok 5/17; 1500 px box `[60, 900, 735, 991]`; affects 16 marked words) - read: `[et] de plus` (`g de plus`); checked: image, decode, transcription, human eye (diacritic mark: trema `24` vs `24¨`). Eye check (W. Williams): no dots; `24` confirmed as read.
- `#6` `98` vs `98¨` (`f271R.L18` tok 1/12; 1500 px box `[765, 1007, 1440, 1097]`; affects 15 marked words) - read: `[que] le sieur` (`da le sieur`); checked: image, decode, transcription, human eye (diacritic mark: trema `98` vs `98¨`). Eye check (W. Williams): two dots seen; corrected to `98¨` (`que`), now exact.
- `#7` `93` vs `93¨` (`f278L.L11` tok 3/16; 1500 px box `[60, 654, 735, 745]`; affects 13 marked words) - read: `l'em[pere]ur` (`lemcareur`); checked: image, decode, transcription, human eye (diacritic mark: trema `93` vs `93¨`). Eye check (W. Williams): no dots; `93` confirmed as read.
- `#8` `74` vs `74¨` (`f271R.L02` tok 9/19; 1500 px box `[765, 127, 1440, 217]`; affects 12 marked words) - read: `conp[l]i[me]nter` (`conpboibanter`); checked: image, decode, transcription, human eye (diacritic mark: trema `74` vs `74¨`). Eye check (W. Williams): two dots seen; corrected to `74¨` (`me`); the word stays marked for the `l`.
- `#9` `25` vs `25¯` (`f272L.L17` tok 12/16; 1500 px box `[60, 952, 735, 1042]`; affects 12 marked words) - read: `d'amba[ssa]deur` (`dambashdeur`); checked: image, decode, transcription, human eye (diacritic mark: macron `25` vs `25¯`). Eye check (W. Williams): no bar; `25` confirmed as read.
- `#10` `45` vs `45¯` (`f272L.L18` tok 5/18; 1500 px box `[60, 1007, 735, 1097]`; affects 7 words) - read: `a[..]oit` (`a{45}oit`); checked: image, decode, transcription, human eye (diacritic mark: macron `45` vs `45¯`). Eye check (W. Williams): no bar; `45` confirmed as read.
- `#11` `77` vs `27` (`f271L.L01` tok 5/17; 1500 px box `[60, 72, 735, 162]`; affects 7 marked words) - read: `qu'i[l]` (`quibo`); checked: image, decode, transcription, human eye (digit `7` vs `2`). Eye check (W. Williams): undecided; left as read.
- `#12` `73` vs `73¨` (`f273R.L02` tok 12/16; 1500 px box `[765, 142, 1440, 233]`; affects 4 words) - read: `d'[a]lle[..]gne` (`dalle{73}gne`); checked: image, decode, transcription, human eye (diacritic mark: trema `73` vs `73¨`). Eye check (W. Williams): no dots; `73` confirmed as read.

### Letters 3–4

Every blind-merged token that produced an unexpected word or letter, every low-confidence or gutter tie-breaker decision, and every `62` vs. `52` or mark discrepancy is preserved verbatim in `transcription.txt` and listed below for human eye-check by W. Williams against the 2000px-wide BnF IIIF v3 scans:

- `62` (`f443.L01` tok 16; `D01` MED; 2000px box `[1567, 400, 1887, 480]`) - read: `que [..] en usast`; checked: image, decode, transcription; Reader A `52` vs. Reader B/tie-breaker `62` (same referent as `f443.L04`, `f446.L03`, `f447L.L02`; context: `le Visir`).
- `99¨` (`f443.L02` tok 1; `D02` HIGH; 2000px box `[1045, 456, 1365, 536]`) - read: `[de] la sorte` (`qui la sorte`); checked: image, decode, transcription; Reader A/tie-breaker `99¨` (`qui`) vs. Reader B `99` (`de`). Eye check (W. Williams): two dots seen; kept `99¨`, reading stays marked.
- `19¨` (`f443.L02` tok 6; 2000px box `[1260, 456, 1460, 536]`) - read: `sorte [et] suis` (`sorte est suis`); checked: image, decode, transcription; both blind readers read `19¨` (`est`) where `24¨` (`et`) or `55¨` (`je`) fits French syntax.
- `62` (`f443.L04` tok 14; `D03` HIGH; 2000px box `[1571, 571, 1891, 651]`) - read: `avec [..] galant`; checked: image, decode, transcription; Reader A `52` vs. Reader B/tie-breaker `62` (context: `le Visir`).
- `25¨` (`f443.L05` tok 4; 2000px box `[1150, 629, 1350, 709]`) - read: `[sa]ge` (`France ge`); checked: image, decode, transcription; both blind readers read `25¨` (`France`) where `25¯` (`sa`) gives `sage`.
- `31` (`f443.L05` tok 8; `D04` LOW; 2000px box `[1313, 629, 1633, 709]`) - read: `d'es[p]rit` (`desqrit`); checked: image, decode, transcription; Reader A `3?`, Reader B `36`, tie-breaker `31` (`q`) where `30` (`p`) gives `d'esprit`. Eye check (W. Williams): undecided; left as read.
- `95` (`f443.L06` tok 5; `D05` HIGH; 2000px box `[1199, 685, 1519, 765]`) - read: `ca[pi]tulations` (`caciitulations`); checked: image, decode, transcription; Reader A/tie-breaker `95` (`ci`) vs. Reader B `93` (`ca`) before `17` (`i`).
- `28¯ 16 45¯` (`f443.L08` tok 1–3; 2000px box `[1040, 803, 1320, 883]`) - read: `puis[se] [a]voir` (`puisso evoir`); checked: image, decode, transcription; both blind readers read `28¯` (`so` vs. `26¯`=`se`) and `16` (`e` vs. `15`=`a`). Eye check (W. Williams): `16` confirmed (last digit 6); reading stays marked.
- `31` (`f443.L08` tok 7; `D07` MED; 2000px box `[1303, 803, 1623, 883]`) - read: `de [p]lus` (`de qlus`); checked: image, decode, transcription; Reader A `3?`, Reader B/tie-breaker `31` (`q`) where `30` (`p`) gives `plus`. Eye check (W. Williams): `31` confirmed (last digit 1); reading stays marked.
- `20` (`f443.L08` tok 11; 2000px box `[1460, 803, 1660, 883]`) - read: `a[v]antageuses` (`abvantageuses`); checked: image, decode, transcription; both blind readers read `20` (`b`) before `42¯` (`va`).
- `36` (`f446.L02` tok 17) - read: `il y a`; checked: image, decode, transcription, human eye; both blind readers read `35` (`x`); W. Williams's blind eye check (examples from the same hand, A/B shuffled) read the last digit as `6`; corrected to `36` (`y`).
- `52` (`f446.L03` tok 16; 2000px box `[1560, 963, 1780, 1043]`) - read: `que [..] avoit`; checked: image, decode, transcription; both blind readers read `52` here vs. `62` on `f443.L01`, `f443.L04`, `f447L.L02` (context: `le Visir`).
- `45¯` (`f446.L03` tok 18; `D13` LOW; 2000px box `[1664, 963, 1984, 1043]`) - read: `avoit`; checked: image, decode, transcription; Reader A `15¯` vs. Reader B/tie-breaker `45¯` (`vo`).
- `17¨` (`f446.L04` tok 6) - read: `ordre du Grand Seigneur`; checked: image, decode, transcription, human eye; both blind readers read unmarked `17` (`i`); W. Williams's blind eye check (arrow from below, so the marks were not covered) saw two dots; corrected to `17¨` (`du`).
- `30 15¯` (`f446.L05` tok 13–14; `D15` HIGH; 2000px box `[1516, 1075, 1836, 1155]`) - read: `per[dre] sa teste` (`perpquo sa teste`); checked: image, decode, transcription; blind readers read `30 15¯` (`p quo`).
- `63{?}` (`f446.L06` tok 3; `D16` LOW; 2000px box `[1116, 1133, 1436, 1213]`) - read: `qu'il [..]y estoit`; checked: image, decode, transcription; mark above `63` ambiguous (`63¨`=`lu` gives `luy`).
- `86¨` (`f446.L06` tok 10; `D18` LOW; 2000px box `[1387, 1133, 1707, 1213]`) - read: `ven[u]` (`vene`); checked: image, decode, transcription; Reader A `85¨` (`nu`) vs. Reader B/tie-breaker `86¨` (`ne`).
- `99¨ 33` (`f446.L06` tok 11–12; 2000px box `[1430, 1133, 1680, 1213]`) - read: `[un] advis` (`quis advis`); checked: image, decode, transcription; both blind readers read `99¨ 33` (`qui s`).
- `83` (`f446.L07` tok 2; 2000px box `[1060, 1190, 1260, 1270]`) - read: `ve[ni]tiene` (`ve Candie ti e n e`); checked: image, decode, transcription; both blind readers read unmarked `83` (`Candie`) where `83¨` (`ni`) gives `venitiene`.
- `26¯` (`f446.L07` tok 15; 2000px box `[1540, 1190, 1760, 1270]`) - read: `p[ro]gres` (`psegres`); checked: image, decode, transcription; both blind readers read `26¯` (`se`) where `20¯` (`ro`) gives `progres`. Eye check (W. Williams, asked twice): undecided; left as read.
- `16` (`f447L.L01` tok 1; 2000px box `[150, 243, 360, 323]`) - read: `[a]voit` (`evoit`); checked: image, decode, transcription; both blind readers read `16` (`e`) vs. `15` (`a`). Eye check (W. Williams): undecided; left as read.
- `62` (`f447L.L02` tok 5; `D21` HIGH; 2000px box `[341, 299, 661, 379]`) - read: `qu[e] [..] est part[y]`; checked: image, decode, transcription; Reader A `52` vs. Reader B/tie-breaker `62`, preceded by `99¨` (`qui`) and followed by `33¯` (`ta` vs. `35¯`=`ti`). The preceding `99¨` was corrected to `98¨` (`que`) by W. Williams's eye check (last digit 8), so the reading is now `que [..] est part[y]`.
- `??¨` (`f447L.L03` tok 16; `D22` LOW; 2000px box `[800, 355, 1033, 435]`) - read: `rem[..]rte`; checked: image, decode, transcription; right binding gutter cut (context: `remporte`, `95¨`=`po`).
- `93` (`f447L.L04` tok 6; `D23` MED; 2000px box `[333, 411, 653, 491]`) - read: `[d'a]vantages` (`cadvantages`); checked: image, decode, transcription; Reader A `98` (`da`) vs. Reader B/tie-breaker `93` (`ca`). Eye check (W. Williams): last digit `3`; kept `93`, reading stays marked.
- `15` (`f447L.L04` tok 14) - read: `avec`; checked: image, decode, transcription, human eye; both blind readers read `16` (`e`); W. Williams's blind eye check read the last digit as `5`; corrected to `15` (`a`).
- `75¨` (`f447L.L04` tok 19; `D25` LOW; 2000px box `[800, 411, 1033, 491]`) - read: `dix mil`; checked: image, decode, transcription; gutter edge (`D25` tie-breaker `75¨`=`mi` vs. Reader A `73¨`).
- `35` (`f447L.L05` tok 11) - read: `deux`; checked: image, decode, transcription, human eye; both blind readers read `36` (`y`); W. Williams's blind eye check read the last digit as `5`; corrected to `35` (`x`).
- `3?` (`f447L.L05` tok 19; `D26` LOW; 2000px box `[800, 467, 1033, 547]`) - read: `ou son[..]`; checked: image, decode, transcription; right binding gutter cut (context: `sont`, `34`=`t`).
- `21¯` and `8?` (`f447L.L06` tok 16 and 19; `D27` LOW; 2000px box `[680, 523, 1091, 603]`) - read: `r[o]ya[..]ume` (`ruya[8?]ume`); checked: image, decode, transcription; `21¯` (`ru` vs. `20¯`=`ro`) and overwritten/blotted `8?` (`D27`, Reader A `86`, Reader B `8?`).
- `92` and `?` (`f447L.L08` tok 2 and 19; `D30` LOW; 2000px box `[180, 928, 1033, 1008]`) - read: `[..]r les dis[..]s ... de [..]`; checked: image, decode, transcription; unmarked `92` (compare `92¨`=`pa`) and right-edge gutter cut `?` (`D30`, context: `la`).
- `2?` (`f447L.L09` tok 20; `D31` LOW; 2000px box `[800, 984, 1033, 1064]`) - read: `a[..]nee`; checked: image, decode, transcription; right-edge gutter cut (context: `29`=`n`).
- `1?¨` (`f447L.L10` tok 17; `D32` LOW; 2000px box `[800, 1040, 1033, 1120]`) - read: `que l'[..]`; checked: image, decode, transcription; right-edge gutter cut (context: `l'on`).
- `?` (`f447L.L11` tok 22; `D33` LOW; 2000px box `[800, 1096, 1033, 1176]`) - read: `reprendre ce [..] Grand Seigneur`; checked: image, decode, transcription; right-edge gutter cut (context: `que le`).
- `48¯` (`f447R.L02` tok 11; 2000px box `[1420, 300, 1680, 380]`) - read: `l'hi[..]r`; checked: image, decode, transcription; both blind readers read `48¯` (unmapped) where `43¯` (`ve`) gives `l'hiver`.

## Remaining gaps

- Code `54` (16 places, letters 1–2) - blocker: open-codes; the Caimacan or the kâhya, not settled by context; a glossed letter of the same cipher would settle it.
- Codes with too few or disagreeing contexts (`42¨`, `66`, `48¯`, `44`, `35¨`, `80¨`, `78¯`, `78¨`, `90` and about 20 single codes) - blocker: open-codes; listed above, left open rather than guessed.
- About 60 gutter-cut, blotted or illegible tokens (38 in letters 1–2 on `f271L`–`f284L`, 7 on `f447L`, the rest single) - blocker: illegible; cut at the binding on the Gallica scans; needs the originals or a better image.

## Open avenues

### Letters 1–2

- **Human eye check done (W. Williams, 20 Dec 2026):** the 12 ranked spots were checked blind (arrow from below; example digits from the same pages, A/B shuffled). Three tokens were corrected (`99¨`→`98¨` on f272L.L18, `98`→`98¨` on f271R.L18, `74`→`74¨` on f271R.L02); seven were confirmed exactly as the blind readers copied them; two were undecided. Because most were confirmed, the remaining marked words are misfits of the 1667 key, not reading errors: a glossed 1665–66 De la Haye letter (none found in BnF; possibly in the Archives des Affaires étrangères, Correspondance politique Turquie) is the route to more.
- **Primary archival gloss search in other 1665–1667 Colbert–De la Haye volumes:** Locating a contemporary deciphered copy or key sheet for the 1665–1667 nomenclator in BnF MS Mélanges de Colbert or MAE Correspondance Politique Turquie would close the remaining recurring nomenclator codes (`52`, `54`, `66¨`, `65¨`, `39¯`, `38¯`, `36¨`, `92`). See sibling PR #2839 (`delahaye1666/NOTES.md`) for the Colbert 144 fols. 483r–484v glosses already incorporated.
- **Physical or flat-bed inspection of gutter-clipped verso edges:** Re-imaging the inner binding edges of `f271L`–`f284L` would recover the 38 gutter-clipped or blotted tokens.

### Letters 3–4

- **Additional glossed De la Haye letters in BnF Mélanges de Colbert:** Checking other glossed Constantinople dispatches from Denis de La Haye in 1665–1667 volumes (such as **Mélanges de Colbert 134bis**, **139–143**, or **145**, if digitized with contemporary clerk glosses) could supply primary clerk attestations for the 16 context-only codes (`62`/`52`, `39¯`, `40¯`, `57¨`, `64`, `48¨`, `81`, `18¨`, `36¨`, `66¨`, `97¨`, `51¯`) and verify whether `16` and `31` had different values or common scribal shapes in 1666.
- **Physical or higher-resolution inspection of `f447` left (`fol. 441v`) binding gutter:** Direct archival inspection of the inner margin of `fol. 441v` would resolve the 6 gutter-clipped line endings (`D22`, `D26`, `D30`, `D31`, `D32`, `D33`).
- **Human eye check done (W. Williams, 19 Dec 2026):** 12 spots checked blind (two redrawn and asked again); five corrections applied (`35`→`36`, `17`→`17¨`, `99¨`→`98¨`, `16`→`15`, `36`→`35`); five confirmed as read; `31` (f443.L05), `16` (f447L.L01) and `26¯` (f446.L07) left open. The other flagged spots, mostly in the binding gutter, were not put to the eye check: they need a better image.

## Escalation

- [x] siblings: all 20 openings of Colbert 134bis around letters 1–2 (`f268`–`f287`) and ±5 leaves of Colbert 138 around letters 3–4 (`f438`–`f452`); the glossed letter of 30 July 1667 in Colbert 144 (fols. 483r–484v), which gave 7 values.
- [x] clear-pages: no contemporary clear copy or interlinear gloss of any of the four letters in those openings.
- [x] known-keys: S. Tomokiyo's Cryptiana chart of the Colbert–De la Haye cipher (1665–1667), named there for these letters, plus the 7 Colbert 144 glosses.
- [x] print: cyphersolver repository and open PRs, Cryptiana (`louisxiv0.htm`, opening words of each letter only), Ö. Bardakçı (2025, *Dix-Septième Siècle* 307, pp. 295–312, clear passages only); no full decipherment in print.
- [x] key-rebuild: done 21 Dec 2026 over the four letters; 25 values recovered from context and marked (section above); `54`, `66` and the rare codes left open.
- [x] retry: two blind eye checks by W. Williams (12 spots on letters 1–2, 20 Dec 2026; 12 on letters 3–4, 19 Dec 2026); replay rerun after each change.

## Who

William L. L. Williams V (williamsv) directed the work and made the two blind eye checks. The Gemini agent of the AI Relay (Google) found the letters, checked prior work, ran the two blind readers and the tie-breaker, searched Colbert 144 for glosses, and built the first two packages. Anthropic Claude Opus 5.5 audited the packages, combined them, did the key rebuild from context, revised the reading and translation, reran the control, and wrote this folder.

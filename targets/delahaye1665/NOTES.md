# Notes — `delahaye1665`: four letters of Denis de La Haye-Vantelet in the Colbert–De la Haye cipher (BnF MS Mélanges de Colbert 134bis, fols. 694v–709r; Mélanges de Colbert 138, fols. 438r, 441r–442r)

Status: read in part, open avenues. One key (`key.tsv`), four letters:

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

| Letter | Date, to | Source | Cipher words | Holes (strict count) | Read | Words exactly as the key gives them |
|---|---|---|---|---|---|---|
| 1 | 23 Dec 1665, copy to Louis XIV | Colbert 134bis, fols. 694v–705v (`f271L`–`f282L`) | 1,710 | 344 | 79.9% | 90.2% |
| 2 | 25 Dec 1665, duplicata to J.-B. Colbert | Colbert 134bis, fols. 707r–709r (`f283R`–`f285R`) | 343 | 73 | 78.7% | 89.5% |
| 3 | 11 June 1666, to Colbert | Colbert 138, fol. 438r (`f443`) | 58 | 9 | 84.5% | 91.4% |
| 4 | 27 May 1666, to Colbert | Colbert 138, fols. 441r–442r (`f446`–`f447`) | 157 | 22 | 86.0% | 98.1% |
| all | | | 2,268 | 448 | **80.2%** | **90.7%** |

The strict count is the one for the read bar: every word of the reading with anything in brackets is a hole, and that includes every word that rests on a value recovered from context (`[Visir]` alone is 37 of the 448). The last column is `docs/_replay.py`: 2,051 of 2,262 words exactly as `key.tsv` gives them, 207 differ with a mark, 3 unread, 0 unmarked; 85 words are open codes or signs cut at the binding. By the strict count the version before the full-size re-reading had 67.7% (1,538 of 2,271 words); by the replay it had 80.9%.

Method: read with known key. S. Tomokiyo's chart is published with these letters: he writes that it allows reading of the undeciphered text of Colbert 134bis f.693/707 and Colbert 138 f.437/441. Seven values come from the clerk's glosses on Colbert 144, fols. 483r–484v. 21 values are recovered from context (below); each is marked in `key.tsv` and stays in brackets in `reading.md`. Letters 3–4 were first submitted as `delahaye1666` (PR #2839) and are combined here after the review of 20 Dec 2026 ("one key, one entry").

## Full-size re-reading (21 Dec 2026)

After the review of 21 Dec 2026 every cipher line of the four letters was read again on full-size crops from `openapi.bnf.fr` (each half-page asked for at 1,500 px wide). The first transcription had been made from 1,500 px images of the whole opening, so each page was under 700 px wide: enough for the digits, too little for the dots and bars that change a code's meaning.

- 405 of 5,386 signs in the lines touched were corrected (383 in letters 1–2, 22 in letters 3–4). Lines not touched were compared and found right.
- Most errors were of a few kinds: `7` for `2` (`76¯`, `75¯`, `77` were `26¯` se, `25¯` sa, `27` l), `19¯` ri for `18¯` re, `28`/`29`, `99¨` qui for `98¨` que, and dots or bars not seen.
- Signs the scribe struck out had been counted as text in about 20 places; they are now left out (for example f272L.L16 `17 21 34¯`, f284L.L09–L10, a whole phrase written twice).
- Three clear passages the first transcription had skipped were added where they break a cipher run (f272L after L18, f284R after L02, f274L.L02), so there are now 88 runs instead of 86. The clear text between the runs of letters 1–2 is given in full in `reading.md`.
- Four values "recovered from context" disappeared, because the signs behind them were misreadings of ordinary codes: `62` (it is `52` in all four letters of the series), `76¯`, `75¯` and `03`. `45` was changed from v to vo, the same value as `45¯`.
- No sign was changed to make a word. Signs that give a wrong word on the image are kept, and the reading marks the word (`c[e]` for `96`, `em[pe]reur` for `93`, `l'amba[ssa]deur` for `25`, all clear on the scan). The copyist leaves dots and bars off often: these are his slips, not ours.

One reader made this pass, with the earlier transcription beside it, so it is not a blind reading. W. Williams then checked nine doubtful signs by eye on a blind sheet made from the full-size crops (21 Dec 2026): seven agreed with the reading and two did not, and those two follow his eye. Results under the doubts.

## Historical Context

### Letters 1–2 (December 1665)

Written from **Pera de Constantinople** by **Denis de La Haye-Vantelet**, French ambassador to the Sublime Porte, at the very start of his embassy (1665–1670):

- **Letter 1 (23 December 1665, copy to Louis XIV, fols. 693r–705v):** the salute to the King's ship is not returned. La Haye learns that Count Durazzo has obtained Capitulations and a Resident for Genoa, against the French Capitulations. He speaks of it to `bal[..]arini`, ambassador of Venice, who proposes a present to the Porte paid by the *échelles* (we take him to be Giovanni Battista Ballarino, the Republic's man at the Porte; the identification is ours). An Ottoman officer hidden under the code `54` answers that the matter is finished: no French ambassador was there to object, and the Grand Seigneur receives friends and enemies alike. On 15 December the Grand Vizier (Köprülü Fazıl Ahmed Pasha) receives La Haye without rising. La Haye has a written protest read out by his dragoman Fornetti, with La Fontaine as witness: he will go home in his ship if the next audience is no better. The replies turn on Raab and Africa (the French help to the Emperor in 1664 and the attack on the Barbary coast), on the merchants and consuls put in irons, and on his father, the previous ambassador, twice imprisoned. The Vizier's *kâhya* ends by asking whether the Sultan could have some French ships for the next campaign. La Haye adds that the Sultan is unpopular and avoids the capital, that thirty galleys are being fitted out for Candia, and that the English ambassador has promised the Vizier thirty ships.
- **Letter 2 (25 December 1665, duplicata to Jean-Baptiste Colbert, fols. 707r–709v):** the same news for Colbert, more bluntly. La Haye expects a violent change in the empire; Turkish friends tell him that after the peace with the Emperor the Vizier would have attacked Dalmatia but for fear of French help to Venice; the *kâhya*'s request for French ships came while he was complaining of the reception; the English ambassador tells the Vizier that France has few and poor ships. The Emperor's ambassador bowed to the ground and the Vizier did not move. His conclusion: to get anything one must make them afraid.

### Letters 3–4 (May–June 1666)

Written from **Pera de Constantinople** by **Denis de La Haye-Vantelet**, French ambassador to the Sublime Porte, to **Jean-Baptiste Colbert**, these two dispatches from **May–June 1666** report on French diplomatic negotiations over the Capitulations and on Ottoman–Venetian military operations during the **Cretan War (Siege of Candia)**:

- **Letter 1 (11 June 1666, `fol. 438r` / `f443`):** Following a cleartext account of the Caimacan's handling of French merchant captains (`fol. 437r–v`), La Haye switches to cipher to express satisfaction at negotiating with this Caimacan—the same official who arranged his accommodation with the Grand Vizier (code `52`, recovered from context)—describing him as a gentleman of good breeding, wise, and intelligent, and noting that if he can obtain what he intends to ask regarding the **Capitulations**, no more advantageous terms could be hoped for.
- **Letter 2 (27 May 1666, `fols. 441r–442r` / `f446`–`f447`):** La Haye reports intelligence brought three days earlier by the minister of the Republic of Venice (code `39¯`, recovered from context) that the Grand Vizier, Köprülü Fazıl Ahmed Pasha (code `52`) had been ordered by the **Grand Seigneur** to leave **Adrianople** for **Candia** to capture the stronghold or lose his head, following word that the Venetian forces were making progress and had simultaneously attacked **New Candia** and **Canea**. La Haye confirms the departure from Adrianople but doubts the Venetian force of ten thousand men can take both strongholds against the Grand Seigneur's full army in the kingdom of Candia. After five cleartext lines on his dragoman carrying letters to the Vizier, La Haye reports learning from the Venetian secretary that the Republic has made its greatest effort yet this year to recover what the Grand Seigneur holds in Candia, and that unless its armies are victorious this campaign, Venice will likely make peace with the Grand Seigneur next winter.

## Key values recovered from context (21 Dec 2026)

Every code with no value in the chart was listed with its neighbours in the key output and in the clear text, across all four letters, and the list was made again after the re-reading. A value is in `key.tsv` only where most of its places read with it; the source column begins "recovered from context" and gives the evidence. In `reading.md` every word resting on one of these values stays in brackets, so it counts as a hole on the read bar. Where a value does not fit a place, the reading marks the place.

| Code | Value | Evidence |
|---|---|---|
| `52` | Visir | stands where the Grand Vizier is named in 37 of 37 places, all four letters: 'pris congé du [52]' (f273L.L08) beside the clear 'J'enuoié demander audiance du Visir le 13e' (f273R.L01), 'les lettres escrites par feu son pere [52]' (f275L.L09, Köprülü Mehmed), 'mon accomodement avec [52]' (f443.L04) |
| `39¯` | Venise | "ambassadeur de [39¯]" (f271R.L01) and "republique de [39¯]" twice (f446.L02, f447L.L09); 3 of 3 places |
| `40¯` | Venitiens | 'les [40¯] ayent remporté tant d'avantages' (f447L.L03), after 'l'armee venitiene' in the same letter; one place |
| `64` | arme | 'l'[64]e venitiene' = l'armee (f446.L06), 'si les [64]es de la republique' = armees (f447L.L13) |
| `66¨` | Monsieur | 'a [66¨] l'ambassadeur' (the clear text has 'Monsieur L'Ambassadeur'), 'ce que [66¨] de Lionne' (f277L.L14), 'par [66¨] de Lionne' (f279R.L05), 'il estoit a souhetter [66¨] que' (f443.L01, to Colbert), 'vous voyes [66¨] combien' (f284L.L10); 15 of 16 places |
| `65¨` | Majesté | 'vostre [65¨]' 4 times (f271L.L02, f272L.L10, f280L.L08, f281L.L03) and 'sa [65¨]' (f284L.L08) in a letter to the King; 5 of 5 places |
| `36¨` | grand | 'le plus [36¨] prince' (f275R.L14), 'le plus [36¨] et parfaict ami' (f277R.L14), 'les plus [36¨]s ennemis' (f278R.L03), 'faysoit de [36¨]s progres' (f446.L07); 4 of 4 places |
| `92` | cap | 'des [92]itulations' 4 times (f271R.L15, L16, f272L.L08, f272R.L17); twice more with the p written again ([92][94¨]tulations, f272L.L12, f278L.L02); 'cam[92]gne' (f282L.L04) needs pa (92¨); 6 of 7 places |
| `94¨` | pi | and table order (92¨ pa, 93¨ pe, 95¨ po, 96¨ pu): 'un pa[94¨]er' = papier (f275R.L08), 'les deux em[94¨]res' (f276R.L13), 'cet em[94¨]re' (f283R.L09), 'mettre sur [94¨]e[d]' (f281L.L13), 'cap[94¨]tulations' twice; 6 of 6 places |
| `97¨` | qua | and table order (after 96¨ pu, before 98¨ que): '[97¨]rante' = quarante (f279R.L09), 'et [97¨]yant pris' = qu'ayant (f273L.L07), 'et [97¨]pres' = qu'apres (f275L.L07), '[97¨]u [54]' = qu'au (f278R.L11, f279L.L01), '[97¨][51¯]nt faict' = qu'ayent (f447L.L09); 6 of 6 places |
| `57¨` | jo | 'd'au[57¨]urd'huy' twice (f277R.L10, f279L.L16), 'tou[57¨]urs' 3 times (f279L.L05, f284L.L14, f285R.L09), 'tous les [57¨]urs' (f273L.L06, f281R.L03), 'premier [57¨]ur' (f280R.L11), 'trois [57¨]urs' (f446.L03), 'peu de [57¨]urs' (f447L.L02), 'deux [57¨]urs' (f281R.L06); 11 of 11 places |
| `56¨` | ju | 'je [56¨]ge' = juge (f271L.L01), 'pre[56¨]dice' (f272L.L11, f278L.L02), 'peu de [56¨]gement' (f284L.L11), '[56¨]sques en terre' (f285L.L12); 5 of 5 places |
| `52¯` | y | 'envo[52¯] avec' (f275R.L04), 'renvo[52¯]' (f277R.L07, f279L.L14), 'veno[52¯]nt' (f278R.L04), 'vo[52¯]s' (f284L.L10), 'envo[52¯]er' (f285L.L03); 11 of 11 places |
| `88¨` | on | 'capitulati[88¨]s' 5 times, 'negociati[88¨]' (f271R.L05), 'considerable [88¨] peust' (f271R.L09), 'ils [88¨] esté repceus' (f276R.L16); 10 of 10 places (ont in three) |
| `43` | ve | 'a[43]c' = avec 6 times, '[43]nir' twice, 'tra[43]rse', '[43]lours', '[43]ulent', 'arri[43]r', 'les [43]nitiens'; the same value as 43¯, written without the bar; 14 of 16 places |
| `45` | vo | 'a[45]it' = avoit or avoir (f275R, f276R.L05), 'deb[45]it' (f272R.L06), 'en[45]y' (f280L.L03), 're[45]lter' (f281R.L03); the same value as 45¯, written without the bar; 5 of 7 places (two have the o written again) |
| `51¯` | ye | 'qui a[51¯]nt menagé' (f273R.L07), 'vo[51¯]nt qu'il ne se remuoit' (f274L.L01), 'en vo[51¯] un embassadeur' (f279L.L19), 'qui n'a[51¯]nt point' (f284L.L07), 'n'envo[51¯]st' (f284L.L09), 'qu'a[51¯]nt faict' (f447L.L09); 6 of 6 places |
| `73` | ma | 'd'Alle[73]gne' (f273R.L02), 'j'avois de[73]ndé' (f277L.L05), '[73]is si' (f277R.L14); the same value as 73¨, written without the dots; 3 of 3 places |
| `38¯` | vaisseau | 'au sortir du [38¯]' (f271R.L03), 'sur le [38¯] de l'empereur' (f276L.L07), 'des [38¯]x' (f280L.L04), 'trente [38¯]x' (f282L.L03), 'quelques [38¯]x du roy' (f284L.L17), 'mechans [38¯]x' (f284R.L11); 6 of 6 places |
| `18¨` | dans | 'fort mal [18¨] l'esprit' (f283R.L06), '[18¨] cet empire' (f283R.L09), '[18¨] le temps' (f284L.L18), 'du Grand Seigneur [18¨] le royaume de candie' (f447L.L06); 4 of 4 places |
| `93¯` | pe | 'res[93¯]ct' (f280L.L11), 'se [93¯]ut faire' (f276L.L19); 2 of 2 places |

Left open on purpose, with what the contexts suggest:

- `54` (17 places, letters 1–2): an officer of the Porte. The full text rules out the *kâhya*, who appears beside him ("[54] et le cuiaia [so]nt alles avec luy", f281R.L08; "et don[t] [54] n'auoit point parlé", f279L.L02, of what the *kâhya* said). He holds audiences of his own, gives answers for the Vizier and goes with him to the Sultan's hunt.
- `66` (4 places): "c'estoit une [66] finie" and "menage l'[66] du genois" want *affaire*; two places stand for `66¨` Monsieur without its dots.
- `42¨` (4 places): twice va without its bar ("doresna[va]n[t]", "q[ua]nd"); twice "les [42¨]ois", a nation: the people who would not dare appear at sea "avec le secours de la France" (f284R.L13) should be the Dutch, at war with England in December 1665.
- `67` (1 place): "les [67] [e]t les [42¨]ois", the nations harmed by the Genoese Capitulations; perhaps the English.
- `90` (2 places, one cut at the edge): "il n'ayme point [90]" and "une telle adversion pour [9?]", of the Sultan, who stayed away from Constantinople.
- `48¨`: "dix mil [48¨]s", men. `35¨` (3 places): twice `35¯` ti with the wrong mark. `87` (2 places): `87¨` ou without its dots. `44` (2 places): once `44¨` he without its dots.
- Single places: `53¨`, `89` (the first line, f271L.L01), `80¨`, `34¨`, `48¯`, `47¯`, `73¯`, `92¯`, `38`, `3`, `30¯`, `74¯`, `81`, `62`.
- `86¨` is ne on Tomokiyo's chart, but all its places want nu ("bien ve[nu]", "obt[enu]", "recon[nu]s", "ven[u]"). The chart's value is kept and the words are marked.

## Method, tools and checks

### Letters 1–2

- **Key source:** S. Tomokiyo's Cryptiana chart for the Colbert–De la Haye 1665–1667 cipher (`louisxiv0.htm`, reconstructed from BnF MS Mélanges de Colbert 144, fol. 483, 30 July 1667), extended with the 7 primary clerk glosses directly verified on Colbert 144 fols. 483r–484v in sibling PR #2839 (`delahaye1666`: `b=e`, `59/60/61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), totaling 119 primary entries in `key.tsv`. The Colbert 144 gloss search was made for the 1666 letters (below) and not repeated for these.
- **Blind transcription:** Two independent blind readers transcribed all 28 cipher-bearing pages (398 lines: 330 in Letter 1, 68 in Letter 2) from BnF Gallica IIIF v3 1500 px scans (`ark:/12148/btv1b100356263`, `f271`–`f285`) with 0 line-count mismatches and **93.05% exact agreement** (5,661 / 6,084 aligned token slots). All 392 disputes were adjudicated visually by a third blind tie-breaker (`A=203, B=168, NEITHER=10, UNSURE=11`). Zero digits or diacritic marks were altered after the blind merge to fit decoded words.
- **Full-size re-reading (21 Dec 2026):** see above; its transcription replaces the blind-merged one.
- **Tools and AI:** Google Gemini (prior-art check, independent Blind Readers A and B, Blind Tie-Breaker, draft package build, and all five repo check scripts); Anthropic Claude Opus 5.6 (full-size re-reading); BnF Gallica IIIF v3; `replay.py`; `control.py`.

### Letters 3–4

- **Key dating note (`KNOWN` vs. `read in part`):** S. Tomokiyo's published Cryptiana chart (`Colbert–De la Haye Cipher 1665–1667`) was reconstructed from a glossed letter dated **30 July 1667** (`BnF MS Mélanges de Colbert 144`, fols. 483r–484v)—roughly **one year later** than these May–June 1666 dispatches. Because the 1667 chart is published and covers 91.47% of tokens before primary gloss extensions (and 95.03% after adding 7 primary-glossed codes from Colbert 144), a reviewer may classify this target as `KNOWN` rather than a new break; `profile.json` records `first_break: false` and `class: "read in part"` because 28 open code tokens (including 7 right-edge gutter cuts on `f447L`) leave exact word recovery at 90.0% (`< 95%`).
- **Blind transcription:** Two independent blind readers transcribed all 31 cipher-bearing lines (`f443`, `f446`, `f447L`, `f447R`) from 2.5x upscaled strips of the BnF Gallica IIIF v3 scans using a neutral copying prompt with explicit diacritic notation (`¨`, `¯`, unmarked, `{?}`). Across **563 cipher tokens**, the two blind readers agreed exactly on **529 / 563 (93.96%)** on both digits and diacritic marks, with 0 line or token-count mismatches and **34 disputes/uncertainties (`D01`–`D34`)**. A third independent blind tie-breaker inspected 3x zoomed crops under randomized `X`/`Y` labels and adjudicated all 34 items strictly from ink strokes (`work/adjudication_delahaye1666.txt`). Zero digits or marks were altered after the blind merge to fit words.
- **Full-size re-reading (21 Dec 2026):** see above. The counts in the next two points are those of the first package and are kept as its record.
- **1667 key-chart test & sister-leaf primary gloss sweep:** Applying S. Tomokiyo's 1667 base chart mechanically to the blind-merged transcription mapped **515 / 563 tokens (91.47%)**, leaving 48 tokens unmapped. Direct visual inspection of the contemporarily glossed sister letter in **BnF MS Mélanges de Colbert 144** (`ark:/12148/btv1b10035611f`, fols. 483r–484v / `f497`–`f499`, 30 July 1667) confirmed **7 additional codes** directly from contemporary clerk glosses (`b=e`, `59=null`, `60=null`, `61=null`, `83=Candie`, `87¨=ou`, `99¨=qui`), raising `key.tsv` to **119 primary-grounded entries** and mapping **535 / 563 tokens (95.03%)**. All remaining 22 unglossed codes (28 token occurrences: 16 context-only codes and 6 gutter/blotted tokens) are kept out of `key.tsv`, documented as `CONTEXT`/`GUTTER` in `work/key_evidence_delahaye1666.tsv`, and marked `[..]` in `reading.md`.
- **1667 chart failure test (codes failing in >= 2 places on blind-merged transcription):**
  1. **`16` (`e` on 1667 chart) appearing where `a` (`15`) is expected (3 occurrences):** `f443.L08` (`evoir` for `avoir`), `f447L.L01` (`evoit` for `avoit`), and `f447L.L04` (`evec` for `avec`). All three were agreed on or confirmed blind as `16` and are flagged below for human eye-check (`16` vs. `15`).
  2. **`31` (`[q]` on 1667 chart) appearing where `p` (`30`) is expected (2 occurrences):** `f443.L05` (`desqrit` for `d'esprit`, `D04` LOW_CONFIDENCE) and `f443.L08` (`de qlus` for `de plus`, `D07` MED). Both are flagged below for human eye-check (`31` vs. `30`).
  3. **`99¨` (`qui` in Colbert 144) appearing where `de` (`99`) or `que` (`98¨`) is expected (3 occurrences):** `f443.L02` (`qui la sorte` for `de la sorte`, `D02`), `f446.L06` (`qui s advis` for `un advis`), and `f447L.L02` (`qui [62]` for `que [62]`). Flagged below for human eye-check.
- **Tools and AI:** Google Gemini (prior-art check, independent Blind Readers A and B, Blind Tie-Breaker, Colbert 144 sister-leaf gloss sweep, draft package build, and all five repo check scripts); BnF Gallica IIIF v3; `replay.py`; `control.py`.

### The four letters together

- **Replay:** `python3 docs/_replay.py delahaye1665 --check` reproduces over 88 cipher runs (53, 20, 1 and 14 by letter): words 2,051 / 2,262 = 90.7% exact, 207 marked, 0 unmarked; units 6,260 / 6,454 = 97.0% exact.
- **Matched control:** `python3 targets/delahaye1665/control.py` shuffles the 29 single-letter values 1,000 times (seed 1665) and scores French lexicon coverage. With the key, 88.83% of decoded letters are covered; the shuffles average 63.58% (sd 4.14%, max 78.25%), and none reaches the key (z = +6.10). Output in `control_out.txt`.
- **Reading check:** `python3 docs/_check_reading.py delahaye1665`: clean share 0.665 (0.485 before), translated 4/4.

## Transcription doubts

All are on the full-size crops (`openapi.bnf.fr`, half-page at 1,500 px). First the nine signs W. Williams checked by eye on 21 Dec 2026 on a blind sheet of full-size crops (arrow from below, example numbers from the same hand, A/B shuffled, no words named). Four of them had been read otherwise in his checks of 19–20 Dec on the smaller images:

- `18¯` (`f272R.L01`, sixth sign) - read: `recepvoir`; checked: image, decode, transcription, human eye; 18 (19 in the earlier check).
- `15` (`f443.L08`, second sign) - read: `avoir`; checked: image, decode, transcription, human eye; 15 (16 in the earlier check).
- `98` (`f447L.L04`, sixth sign) - read: `d'advantages`; checked: image, decode, transcription, human eye; 98 (93 in the earlier check).
- `31` (`f443.L08`, seventh sign) - read: `[p]lus`; checked: image, decode, transcription, human eye; 31 in both checks. The full-size reading had 30, which gives the word; it was put back to 31 and the reading stays marked.
- `30¯` (`f271L.L03`, second sign) - read: `[to]us`; checked: image, decode, transcription, human eye; the full-size reading had 36¯, which gives the word; the eye check read 30, so 30¯ is kept (no value in the key) and the reading is marked.
- `22` (`f279L.L05`, first sign) - read: `donne`; checked: image, decode, transcription, human eye; "a 20, then a correction mark to 22".
- `32¨` (`f279R.L02`, thirteenth sign) - read: `refusa`; checked: image, decode, transcription, human eye; 32 (92 before).
- `97` (`f281R.L08`, fifteenth sign) - read: `cuiaia`; checked: image, decode, transcription, human eye; 97, though the word is written `iaiaia` elsewhere.
- `62` (`f284L.L03`, fifth sign) - read: `[l'o]bligeront`; checked: image, decode, transcription, human eye; 62, no value in the key.

Other marks compared with the earlier checks:

- `25¯` not `25`, `45¯` not `45`, `43¯` not `43`, `73¨` not `73`: the marks are absent on the full-size crops in the places the eye check looked at (`f272L.L17`, `f272L.L18`, `f271R.L17`, `f273R.L02`), as it found - read: `d'amba[ssa]deur`, `a[vo]it`, `a[ve]c`, `alle[ma]gne`; checked: image, decode, transcription.

Settled by the full-size crops (undecided before):

- `26¯` (`f271R.L10`, tenth sign) - read: `l'etabli[ss]ement`; checked: image, decode, transcription; the first digit is 2 (was 76¯, undecided).
- `27` (`f271L.L01`, fifth sign) - read: `qu'il`; checked: image, decode, transcription; the first digit is 2 (was 77, undecided).
- `20¯` (`f446.L07`, fifteenth sign) - read: `progres`; checked: image, decode, transcription; was 26¯, undecided twice.
- `30` (`f443.L05`, eighth sign) - read: `d'esprit`; checked: image, decode, transcription; was 31, undecided.
- `15` (`f447L.L01`, first sign) - read: `avoit`; checked: image, decode, transcription; was 16, undecided.
- `52` (`f443.L01`, `f443.L04`, `f447L.L02`) - read: `[Visir]`; checked: image, decode, transcription; was 62; the same open 5 as in letters 1–2.

Still doubtful:

- `53¨` and `89` (`f271L.L01`) - read: `[..]s du [..]`; checked: image, decode, transcription; clear on the crop, no value in the key.
- `99¨` (`f282L.L02`, eighth sign) - read: `qui`; checked: image, decode, transcription; it has dots and a bar.
- `74¯` (`f285R.L07`, eighth sign) - read: `haute[..]nt`; checked: image, decode, transcription; a bar where `74¨` me has dots.
- `37` (`f281L.L02`, fifth sign) - read: `[ga]rderont`; checked: image, decode, transcription; no dots on the crop.
- `26` (`f276R.L14`, `f285R.L06` and five more places) - read: `pre[se]nte`, `[choses]`; checked: image, decode, transcription; no bar on the crop where `26¯` se is wanted.

## Remaining gaps

- Code `54` (17 places, letters 1–2) - blocker: workable; an officer of the Porte, not the *kâhya*; a glossed letter of the same cipher, or the clear letters of these months that name him, would settle it.
- Other codes without a value (`42¨`, `66`, `67`, `90`, `53¨`, `89`, `80¨`, `48¨`, `35¨` and the single places listed above) - blocker: workable; contexts given above.
- 47 signs cut at the binding on the left-hand pages (44 in letters 1–2, 3 on `f447L`) - blocker: needs-physical-access; the part that shows is recorded (`2?`, `1?¯`); most can be guessed from the sense, and are left as holes.

## Open avenues

- **A glossed letter of 1665–1666.** The seven glosses of Colbert 144 are from July 1667. A deciphered letter of La Haye from the first months of the embassy, in the Mélanges de Colbert or in the Archives des Affaires étrangères (Correspondance politique, Turquie), would give `54`, `42¨`, `67`, `90` and test the values recovered from context.
- **The names behind `54` and `42¨`.** The clear letters around these dates, and the reports of the Venetian, English and imperial envoys on the same audience of 15 December 1665, may name the officer who received La Haye's dragomans.
- **The binding edge.** The inner margins of fols. 694v–708v and 441v, seen in the volume or photographed flat, would give the 47 cut signs.

## Escalation

- [x] siblings: all 20 openings of Colbert 134bis around letters 1–2 (`f268`–`f287`) and ±5 leaves of Colbert 138 around letters 3–4 (`f438`–`f452`); the glossed letter of 30 July 1667 in Colbert 144 (fols. 483r–484v), which gave 7 values.
- [x] clear-pages: no contemporary clear copy or interlinear gloss of any of the four letters in those openings.
- [x] known-keys: S. Tomokiyo's Cryptiana chart of the Colbert–De la Haye cipher (1665–1667), named there for these letters, plus the 7 Colbert 144 glosses.
- [x] print: cyphersolver repository and open PRs, Cryptiana (`louisxiv0.htm`, opening words of each letter only), Ö. Bardakçı (2025, *Dix-Septième Siècle* 307, pp. 295–312, clear passages only); no full decipherment in print.
- [x] key-rebuild: done 21 Dec 2026 over the four letters and repeated after the full-size re-reading; 21 values recovered from context and marked; `54` and the rare codes left open.
- [x] retry: every cipher line read again on full-size scans (21 Dec 2026), between two blind eye checks by W. Williams on smaller images (19 and 20 Dec 2026) and one on the full-size crops (21 Dec 2026); replay rerun.

## Who

William L. L. Williams V (williamsv) directed the work and made the blind eye checks. The Gemini agent of the AI Relay (Google) found the letters, checked prior work, ran the two blind readers and the tie-breaker, searched Colbert 144 for glosses, and built the first two packages. Anthropic Claude (Opus 5.5 and 5.6) audited the packages, combined them, read every cipher line again on the full-size scans, did the key rebuild from context, wrote the reading and the translation, reran the control, and wrote this folder.

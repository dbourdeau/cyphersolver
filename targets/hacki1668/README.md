# Père Michel Antoine Hacki → Queen Christina of Sweden (Oct 1668 – Apr 1669)

**Cyphersolver Catalogue Entry:** `#1169` (Class A, Poland-Lithuania / French)  
**Archive:** Bibliothèque universitaire historique de médecine, Université de Montpellier, **H 258** (*Manuscrits de la reine Christine*), t. 4 (ff. 313–352, Foli@ 3642) and bis vol. 1 (ff. 55–60, Foli@ 3648).  
**Credits:** Deciphered and documented by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk**.  
*(Images are open-access IIIF on Foli@ under Domaine public, but per Calames reproduction terms no manuscript images are committed; folios are cited directly.)*

---

*Corrected 29 December 2026 on the Foli@ scans (issue #4913, Vincent Johansson; `NOTES.md`): the figures below are of 10 December. Now 868 cipher words, 751 witnessed (86.5%), 7 gutter cuts, pooled leave-one-letter-out 0.8500 (1,150 of 1,353).*

## 1. Structural Breakthrough

The cipher used by the Cistercian agent **Père Michel Antoine Hacki** in his secret dispatches to Queen Christina during the Polish interregnum of 1668–1669 follows the Roman chancery design seen in Christina's other ciphers (compare H 258 t. 10 f. 261r):

1. **Reserved Null Digits (`3` and `8`):** Neither `3` nor `8` ever occurs inside any valid 2-digit or 3-digit code.
   - **Nulls:** single-digit `3` and two-digit `80, 81, 82, 83, 84, 85, 86, 87, 88`.
2. **Self-Synchronizing 3-Digit Nomenclator (`102–415`):** Every 3-digit nomenclator code uses only `{0,1,2,4,5,6,7,9}` and is **immediately terminated by a null (`3` or `80–88`)** (rare scribal omissions occur on `199`, `155`, `194`, `272`, `296`).
   - Main alphabetical block: `102–272` (`102 Ambassadeur` → `272 V.M.`).
   - First supplement: `274–299` (`274 affaire` → `299 Loraine`).
   - Second supplement: `400–415` (`402 Prétendant` → `415 Grande`).
3. **2-Digit Homophonic Table (`62` of `64` valid slots in `{0,1,2,4,5,6,7,9}²`):** Covers single letters (with 2–3 homophones for frequent vowels/consonants) plus French syllables and function words (`00=son`, `01=si`, `02=se`, `04=sa`, `05=qui`, `06=pas`, `07=par`, `09=ou`, `10=on`, `22=ne`, `40=me`, `42=ce`, `44=ma`, `45=les`, `49=le`, `50=la`, `55=mon`, `57=qu`, `60=ils`, `61=de`, `70=je`, `74=et`, `77=en`, `79=au`, `90=du`, `96=des`).

### Codicological Discovery: Two Full *Mise en clair* Pairs
In addition to the interlinearly glossed sheets in `t. 4` (`ff. 316r–v`, `323r–324r`, `325r–326r`, `338r–339r`, `344r–v`) and `bis 1` (`ff. 55r–56r`), we identified that:
- **`t. 4 ff. 328r–328v` (16 Nov 1668)** — previously listed as unglossed — actually has a contemporary full clear copy (*Mise en clair*) right next to it on **`t. 4 ff. 329r–329v`** (except for one omitted phrase on `328r L2` and the closing/postscript on `328v L11–PS4`).
- **`t. 4 ff. 344r–344v` (18 Jan 1669)** has both interlinear glosses and a matching clear copy on **`t. 4 ff. 345r–345v`**.
- Conversely, **`t. 4 ff. 313r–313v` (28 Feb 1669, Petricovie)** (only 1 of 16 runs glossed: `313r L7` `14641992919519` = `comitem`), **`t. 4 ff. 317r–318r` (27 Mar 1669, Dantzigk)** (only 2 tiny partial interlinear fragments on `317v`: `pro` over `546` in L1 *les propheties* and `le t` over `4991` in L4 *le trouble de l'election*; all other 33 runs unglossed), **`bis 1 ff. 57r–58r` (3 Apr 1669, Bidgoszcz)** (0 text glosses; only baseline digraph-parsing commas on `57v L8–9` and `58r L8`), and **`bis 1 ff. 59r–60r` (9 Apr 1669, Thorn)** (17/17 unglossed) are decoded here in full alongside the other nine unglossed letters (**13 full letters + 2 unglossed appendices**).

---

## 2. Quantitative Validation

### A. French Lexicon Coverage on Blind-Transcribed Unglossed Letters (`lang/lexicons/fr.json.gz`)
Evaluated deterministically by `verify_and_validate.py` (`seed=20261209`, sorted keys) across **162 pure 2-digit unglossed runs** of length ≥ 4 (`1,077` decoded characters):
- **Real key lexical coverage:** **`0.8143`** (`877 / 1,077` characters covered by French words of length ≥ 4)
- **200 shuffled-key controls:** mean `0.2624`, max `0.4310` → **margin `+0.3833` above best control, `z = 9.94`**

### B. Leave-One-Letter-Out Held-Out Validation (All 7 Glossed / *Mise en clair* Letters)
Reproduced deterministically by `verify_and_validate.py` (`seed=20261209`, sorted keys, matching `lolo_validation.json` verbatim), training strictly on 6 letters and evaluating frozen on the 7th (with 200 shuffled-key controls):
- `t. 4 ff. 323r–324r` (431 chars): **`0.8561`** (ctrl mean `0.0011`, max `0.0534`, `z = 155.47`) — **passes 0.85 bar**
- `t. 4 ff. 328r–v / 329r–v` (292 chars): **`0.8562`** (ctrl mean `0.0179`, max `0.1404`, `z = 30.20`) — **passes 0.85 bar**
- `t. 4 ff. 316r–v` (17 chars): **`1.0000`** (ctrl mean `0.0041`, max `0.1765`, `z = 49.90`)
- `t. 4 ff. 325r–326r` (251 chars): **`0.8406`** (ctrl mean `0.0002`, max `0.0438`, `z = 270.88`)
- `t. 4 ff. 344r–v / 345r–v` (169 chars): **`0.8402`** (ctrl mean `0.0242`, max `0.2012`, `z = 20.96`)
- `t. 4 ff. 338r–339r` (114 chars): **`0.8158`** (ctrl mean `0.0040`, max `0.1404`, `z = 46.34`)
- `bis 1 ff. 55r–56r` (79 chars): **`0.7722`** (ctrl mean `0.0143`, max `0.2911`, `z = 16.60`)
- **Pooled LOLO:** **`0.8448`** (`1,143 / 1,353` chars); virtually all misses are single-letter-only proper-noun 3-digit codes (such as `Brandembourg`, `Lithuanie`, `Archevesque`, `Pape`, `Reine`, `Sa Majesté`).
- On our strictly pre-frozen blind test (`key_v1_frozen.json`, SHA-256 `1429d87b8fb78bb0e919a43a200489b4e263a1995fc765be17a4dbb9a3dfdc05`) against untouched `bis 1 ff. 55r–56r`, **100% of previously witnessed codes decoded cleanly** (including unglossed `44944740612723` → *Madame de V.M.*), while 4 newly encountered nomenclator codes (`215 Pape`, `249 Reine`, `260 Sa Majesté`, `402 Prétendant`) were added to the final key.

---

## 3. Scope & Coverage Summary (13 Unglossed Letters + 2 Unglossed Appendices)

- **Exact digit replay:** **100.0%** across all **537 unglossed cipher runs** (**870 cipher words** in `words_13_letters.tsv`, `4,110` digits, `1,637` tokens; excluding 6 physical binding-gutter clips).
- **Word-level read-bar breakdown (`words_13_letters.tsv`, counting `AC`/`P`/`U`/gutter as holes):**
  - `sure_witnessed` (every code directly witnessed `W` in period gloss / *Mise en clair*): **753 / 870 cipher words (86.6%)**
  - `hole_ac` (contains at least one `AC` alphabetical+context code): **102 words (11.7%)**
  - `hole_p` (probable: `25`, `125`, `279`, `400`): **4 words (0.5%)**
  - `hole_u` (unresolved: `146`, `162`, `409`, deleted ink `327v L8`, `349v L6`): **5 words (0.6%)**
  - `hole_gutter` (physically clipped in binding fold): **6 words (0.7%)**
  - *(Note: Even counting all `AC` codes as holes, three letters already clear the short-text read bar on pure `W` witnesses alone: `L05` `342r–v` **9/9 = 100.0%**, `L09` `313r–v` **26/28 = 92.9%** [2 holes], and `L11` `bis 57r–58r` **25/27 = 92.6%** [2 holes]. Including `AC` codes brings the corpus to **855/870 = 98.3%**.)*
- **Run-level confidence breakdown (`unglossed_13_letters_runs.tsv`):**
  - `sure_witnessed`: **426 runs (79.3%)**
  - `sure_ac`: **96 runs (17.9%)**
  - `probable`: **4 runs (0.7%)** — `25=ce` (`327r L9`), `279=Dantzigk` (`337r L10`), `125=Comte` in `Mr le Comte Zani` (`352v L7`), `400=milice?` (`328r L2`)
  - `unresolved`: **5 runs (0.9%)** — `146` (`324v L5`), `162` (`324r L18`), `409` (`328v PS3`), deleted ink `96264812` (`327v L8`), gutter-cut `90207` (`349v L6`)
  - `gutter_clipped`: **6 runs** physically truncated in the binding fold (`327v L5, L8`, `330v L8`, `349v L8, L11`, `351v L3`)

### Chronological List of the 13 Decoded Unglossed Letters
1. **31 Oct 1668** (`t. 4 f. 324v`, Varsovie) — Exclusion of Austria/France, collapse of the Great Poland & Ruthenia dietines, Neubourg bribery scandal, rumors of 200,000 Russian troops on the frontier.
2. **14 Nov 1668** (`t. 4 ff. 327r–v`, Varsovie) — Secrecy strategy; Prince of Lorraine's 4 million écus in Vienna & 12 carriages in Silesia; Prince Rákóczi rumors; Neubourg's backers (Chancellor, Bishop of Cracow, Radziwiłłs, France/Sweden/Brandenburg); Confederation oath.
3. **21 Nov 1668** (`t. 4 ff. 330r–v`, Varsovie) — Attacks on Condé, Neubourg, Brandenburg, Moscow, Lorraine; risk of Convocation breaking up; nobility demanding *pospolite ruszenie* (general levy).
4. **7 Dec 1668** (`t. 4 ff. 336r, 337r`, Varsovie) — Convocation closes; election set for 2 May 1669; Nuncio's clash over demanding an anti-Muscovite/anti-heretic oath; Hacki prepares his winter tour among the nobility.
5. **8 Jan 1669** (`t. 4 ff. 342r–v`, Dantzigk) — Pamphlets translated against Neubourg; itinerary through Great & Little Poland and Masovia back to Prussia and Warsaw.
6. **31 Jan 1669** (`t. 4 ff. 346r–347r`, Lande) — Stay at Ląd Abbey; Nuncio countermands premature disclosure; confidential contact inserting a clause into Royal Prussian diet instructions favoring the bloodline of the late Vasa king; pamphlets against Moscow, Neubourg, Lorraine.
7. **13 Feb 1669** (`t. 4 ff. 349r–350r`, Calisz) — Explicitly states Christina's claim rests *"à cause du sang royale"*; clause for *"le sang du dernier Roy"* in Prussian instructions; secret correspondence with loyal confidants; 100 rixdalers travel stipend.
8. **20 Feb 1669** (`t. 4 ff. 351r–v`, Bresslau) — Confidential meeting with Count Schaffgotsch (Imperial Chamber President in Silesia): Emperor Leopold favors Neubourg, French ambassador Grémonville's maneuvering in Vienna, Turkish raids in Hungary.
9. **28 Feb 1669** (`t. 4 ff. 313r–v`, Petricovie) — Report from Hacki's Jesuit brother in Thorn on Courland Count Johann Theodor von Schlieben selling his master's letters at the Prussian diet; Hacki finishes a pamphlet against Lorraine.
10. **27 Mar 1669** (`t. 4 ff. 317r–318r`, Dantzigk) — Distributing the prophecies of Ericus and anti-rival pamphlets; noblemen spontaneously suggesting Christina for the throne — or marrying her to ex-King John II Casimir to govern the Kingdom!
11. **3 Apr 1669** (`bis 1 ff. 57r–58r`, Bidgoszcz) — Archbishop's council sending envoy to the Ottoman Porte; Sobieski sent to handle the Cossacks; Pac reports Moscow offering Kiev on 5 April; arrival of an *"Abbé de la part du Duc de Florence"* in Warsaw; Radziwiłł vs Pac feud over the Tsar's son's possible Catholic conversion.
12. **9 Apr 1669** (`bis 1 ff. 59r, 60r`, Thorn) — Missing-mail audit from Hacki's journal (listing all 15 dispatches Jan–Apr 1669); Łoś reports France & Brandenburg back Neubourg while the Emperor leans to Lorraine; rise of the *Piast* (native Polish candidate) movement among Senators and nobility.
13. **19 Apr 1669** (`t. 4 ff. 352r–v`, Varsavie) — Final joint strategy of Pope Clement IX and Queen Christina with the Nuncio: let the Nuncio announce a secret papal candidate to *"nourrir la discorde"* until the Estates beg to know who it is; 30 copies of Hacki's pamphlets in Latin and Polish; translating Christina's French letter to the Republic into Latin; affair against *"Mr. le Comte Zani"*; French Ambassador rumored *à l'incognito* three leagues away near King Casimir.

---

## 4. Files in This Bundle
- `key_hacki_1668_1669.tsv` — Full provenance-tagged key table (62 two-digit codes, 10 nulls, 71 three-digit nomenclator codes).
- `training_glossed_and_clear.tsv` — All 177 glossed / *Mise en clair* training runs across the 7 training letters.
- `unglossed_13_letters_runs.tsv` — All 537 unglossed cipher runs with exact digit replay, token-by-token parse, decoded text, and confidence tag.
- `words_13_letters.tsv` — Word-level reading table: one row per cipher word (870 cipher words across 13 letters + 2 appendices) with `letter`, `folio`, `line`, `run_idx`, `word_idx`, `groups`, `value`, `source`, and read-bar `status`.
- `decryption_13_letters.txt` — Complete readable French editions of all 13 newly deciphered letters + 2 unglossed appendices.
- `verify_and_validate.py` — Standalone zero-dependency script verifying 100% run/word replay and deterministically reproducing `lolo_validation.json` and the French lexicon coverage test (`seed=20261209`).
- `lolo_validation.json` & `summary_stats.json` — Machine-verifiable validation outputs.

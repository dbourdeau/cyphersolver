# Cluster 1: R5455 (17 lines) + R5458 (7 lines) — Single Shared Key Decipherment & Reading

- **Catalogue / Archival refs**: Catalogue `#2400` (ASMi Carteggio Sforzesco, cart. 1597, nos. 155 [`R5455`, DECODE `I30491`] and 158 [`R5458`, DECODE `I30496`]).
- **Status**: Read in part (`R5455`: 87.9%, `R5458`: 70.0%; combined 82.2%), ciphertext-only recovery (`×3.0 Codebreaker` eligible), zero contextual splits, single shared key of 70 active homophonic glyph classes + **6 visually verified nulls (`insignificantes`)**: `pi` (`π`), `nc` (`n^c`), `g` (`g`/`g g`), `ma` (`m'`), `hb` (`ħ`), `9` (unhooked 9).
- **Tools used**: Python deterministic replay & verification scripts, custom C simulated-annealing homophonic solver trained on a 15th-century Italian chancery 4-gram model, and AI assistance (Antigravity / Gemini) for blind glyph transcription and historical/linguistic checks, with all doubtful signs settled directly against enlarged DECODE page crops (no overlay).
- **Image terms**: Worked from authorized DECODE high-resolution PDF scans (`IMG_R5455_I30491_P.pdf`, `IMG_R5458_I30496_P.pdf`); in compliance with DECODE terms, no images, renders, or crops are committed to git.

## Verification Summary
- **Deterministic replay**: `python3 decode.py` reproduces 17/17 rows (142 raw slots) of `R5455` and 7/7 rows (66 raw slots) of `R5458` from `key.tsv`, verified 100% token-for-token by `audit_counts.py`.
- **Blind Held-Out Cross-Validation**: Key learned strictly on `R5455` alone transfers directly to unseen `R5458` (`16/63 = 25.4%` exact 15th-c. dictionary word hits; immediately reads `francesco`, `bartolomeo`, `cogeione`, `secreto`, `portato letere`, `signoria de uenecia`, `rompara tuti disecni`, `intendo ritornare`, `potra intendere tuto`, `trentasei anni picolo`, `col nonte iacomo`).
- **Blind 5x shuffle control (`n=5`, `V=70 + 6 nulls`, `N=970`)**: `REAL = -2504.11` vs `SHUF mean = -3233.68 (sd = 12.60)` → **`z = +57.90`** (`DIFF = +729.57`).
- **Strict official cipher-word counts** (every 1+ letter misdecode, polyphonic `c=n/c` slot, and unresolved nomenclator strictly counted as `HOLE`):
  - **`R5455`**: **131 / 149 cipher words SURE (87.9%)**, 18 HOLES (strictest count also excluding scribal `s`-omission `L11: queto`: **130 / 149 = 87.2%**).
  - **`R5458`**: **49 / 70 cipher words SURE (70.0%)**, 21 HOLES (strictest count also excluding borderline dialectal/orthographic variants `euenoto#2`, `cogeione`, `rompara`, `disecni`: **45 / 70 = 64.3%**).
  - **Combined Cluster 1**: **180 / 219 cipher words SURE (82.2%)** (strictest: **175 / 219 = 79.9%**).

---

## Historical Context & Summary
Two sister intelligence dispatches encrypted with the exact same homophonic Sforza key:
- **`R5455`** reports on the internal political and military situation in **Genoa**: dismissing rumors that `[STAR]` (the Genoese Doge/lord) sleeps inside the **Castelletto** fortress while his wife and sons retreat to a galley at night, noting his financial strain, the hostility of the **Adorno** faction's popular supporters, the backing of the **Doria** and **Fregoso** factions, and his garrison of retainers, infantry, and arquebusiers (*sciopeteri*) plus two galleys kept ready.
- **`R5458`** reports the clandestine arrival (probably in disguise) of **Francesco** (probably of **Valdesturlo** and probably trumpeter of **Bartolomeo Colleoni**, *Bartolomeo Cogione*), carrying letters from the **Signoria of Venice**, stating that Colleoni claims to be thwarting the plans of `[CC]`, and describing an agent aged 36, short in stature, associated with **Iacomo** (probably *Conte* Iacomo, perhaps Jacopo Piccinino).

---

## R5455 — Normalized Italian Text
> **Non [...] [...] `[STAR]` dorma in Casteleto e la moglie et filii vadano la nocte [...] galea [...] ordinate la nocte le sue guardie et rivedute le poste, il più dele volte vene ad dormire in palaceo [...] [...] arnesi più cari ha ben riduti in [...] e vero ed le [...] son tenere, il molto gli è atenuata la via del dinaro, et anche li populari amici d'Adorni son mal disposti contra di lui; ma e [...] queli Doria et populari amici del Fregoso [...] dano sostegno acciò [...] lo Adorno non [...]. Questo ha il Casteleto in [...] et tuti le compagnia tra famiglii, fanti et sciopeteri forsse [...] meglio in punto ed vederse mai, et ha due galee ten in ordine e a lui far [...] l'animo. Non so ed seguirà chi altrimente significa a `[CC]`, mi pare [...] e non intenda bene o ed passione il straporti.**

## R5455 — English Translation (with identical holes)
> **It is not [...] [...] `[STAR]` sleeps in the Castelletto and that his wife and sons go at night [...] galley [...] having posted his guards at night and inspected the stations, most of the time he comes to sleep in the palace [...] [...] his most valuable furnishings he has indeed moved into [...] and true, and the [...] are strained; his supply of money is greatly diminished, and the popular supporters of the Adorni are also ill-disposed toward him; but on the [...] those of the Doria and the popular supporters of the Fregoso [...] give him support so [...] the Adorno does not [...]. He holds the Castelletto in [...] and all the company among retainers, foot soldiers, and arquebusiers—perhaps [...]—in better readiness than ever seen, and he keeps two galleys in order so as to make his [...] spirit sink. I do not know what will follow for whoever reports otherwise to `[CC]`; it seems to me [...] and does not understand well, or passion carries him away.**

---

## R5458 — Normalized Italian Text
> **[...] è venuto qui Francesco de [...], [...] de Bartolomeo Cogione, [...] [...] secreto, et ha dito a [...] da [...] [...] Comino [...] del `[STAR]` ed ha portato letere dela Signoria de Venecia, ed e esso [...] el [...] dice romp[e]r[e] tuti dise[g]ni di `[CC]`. Intendo ritornare [...] per [...]; se ella [...] potrà intendere tuto [...]. È de trentasei anni, picolo et [...] [...] [...] col [...] Iacomo.**
> *(Bracketed letters mark editorial normalizations over the raw key output: `romp[e]r[e]` ← raw `rompara`, `dise[g]ni` ← raw `disecni` with `H=c/g`.)*

## R5458 — English Translation (with identical holes)
> **[...] Francesco of [...], [...] of Bartolomeo Colleoni (*Cogione*), came here [...] [...] in secret, and spoke to [...] of [...] [...] Comino [...] of `[STAR]` and brought letters from the Signoria of Venice; and it is that same [...] who [...] says he will thwart all the plans of `[CC]`. I intend to return [...] via [...]; if she [...] she will be able to learn all [...]. He is thirty-six years old, short in stature, and [...] [...] [...] with [...] Iacomo.**

---

## Transcription doubts
- `9'` vs `9` (`R5455 L01 w08`, `L06 w03`, `L08 w01`; `R5458 L01`) - read: `9'` = `t`, plain `9` = null; checked: image, decode; `9'` carries an independent upward-right apostrophe above the bowl, whereas null `9` is a plain closed bowl. Enlarged crops confirmed `R5455 L06 w03` (`8 f 9 hb` → `le`) and `R5455 L08 w01` (`8b L ga 9` → `son`) are plain unhooked `9`; `R5455 L01 w08` (`k 9` → `e`) shows a faint ink return without an independent tick and is kept as null `9`.
- `hp` vs `hb` vs `ba` (`R5455 L05`, `R5458 L07`) - read: `hp` = `p`, `hb` = null (`ħ`), `ba` = `i`; checked: image, decode; `hb` has a full horizontal bar crossing the upper stem from left to right, `hp` has no left crossbar plus an upper-right tick, `ba` has a closed lower bowl `b` plus upper-right tick.
- `4b` vs `qb` (`R5455 L11`, `R5458 L05 w08`, `L06 w03`) - read: `4b` = `s` (open-top `4` with crossbar), `qb` = `r` (closed-bowl `q` with crossbar); checked: image, decode; `R5458 L05 w08` (`prerto`) and `L06 w03` (`eosa`) remain borderline and are strictly marked `HOLE`.
- `R5455` 12 misdecoded/scribal words (`L01 eeeuero, cael`, `L02 ino, andei`, `L05 hi, casteeetoe`, `L09 ali`, `L10 ottagna`, `L11 mune`, `L13 ninauecento`, `L14 farcastare#2`, `L16 octel`) - read: kept as `HOLE`; checked: image, decode; all 12 were re-checked on enlarged crops and confirmed to reflect scribal overstrikes, spelling slips, or unresolved rare signs rather than transcription errors.

## Remaining gaps
- **Nomenclators (`[STAR]`, `[CC]`)** (`R5455 L01, L16`; `R5458 L03, L05`): 4 occurrences total; blocker: external nomenclator key sheet not in hand.
- **Polyphony of `c` (`n`/`c`)** (`R5455 L06 nose`, `L08 enonuerso#2`, `L10 ne`; `R5458 L07 nonte`): 4 slots where glyph `c` (normally `n`) stands for etymological `c`; blocker: no visual distinction on images, so kept strictly as `HOLE` (zero contextual splits). Note: `H` similarly covers both `c` and `g` (`calea` = *galea*, `disecni` = *disegni*).
- **Unresolved `t a` (`ed`) in *che* positions** (`R5455 L06, L13, L15, L16`): decodes deterministically to `ed` (valid Italian form) where syntax expects *che*; blocker: possible special digraph/scribal convention, disclosed as an open residual.
- **Scribal slips / overstrikes / rare-sign misdecodes**: 12 slots in `R5455` + `L04 blfmogie` (scribal overstrike) and 18 slots in `R5458` (corrupt proper names and scribal slips such as `oaldesturlu`, `tromta`, `ttruuestito`, `erolto`, `agartohomeo#2`, `tertolameo`, `qualil`, `prerto`, `uapdenuria`, `qeeta`, `cia`, `baiauaro`, `iouiubonato`, etc.); blocker: single-occurrence signs or scribal encryption errors without surviving key sheet.

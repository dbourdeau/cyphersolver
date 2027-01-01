# Francesco Sforza, Duke of Milan, Lodi, Tuesday 25 June 1454 (`sforza1454`, catalogue 2945)

Status: read in part (integrated 5 Dec 2026 through PR #1273; written up 5 Dec 2026, page docs/sforza1454.html)
Shelfmark: Archivio di Stato di Firenze (`ASF`), *Mediceo avanti il Principato* (`MAP`), filza XI, modern `c. 201r–v` (old ink foliation `202` on recto; ASF IIIF canvases `A0000403.ptif` and `A0000404.ptif`)
Date and place: `Dat[a] Laude die martis xxv Junij MccccLiiij° hor[a] 22` (Lodi, Tuesday 25 June 1454, 22nd hour)
Sender: `Franciscus Sfortia Vicecomes Dux Mediolani &c. Papie Anglerieq[ue] Comes ac Cremone d[omi]n[u]s`, countersigned `Cichus` (Cicco Simonetta)
Measure: `2,198` cipher tokens across `76` distinct token types (`75` active key signs + `?` for `9` physical wormhole losses on `c. 201r`); `442 / 547` verbatim sure cipher words (`0.808`, `v10_relabel.py` with `clear_markup=⟨⟩`, `105` explicit hole words across `83` bracketed spans, `0` brace emendations)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

Catalogue 2945 is an original secret letter signed by **Francesco Sforza, Duke of Milan**, and countersigned by ducal secretary **Cicco Simonetta (`Cichus`)**, dated at **Lodi on Tuesday 25 June 1454 at the 22nd hour** during the negotiations between the bilateral **Peace of Lodi (9 April 1454)** and the signing of the **Italian League (*Lega Italica*, 30 August 1454)**. No contemporary decipherment or published edition was found in the sources inspected (`MAP XI cc. 200–202`, public DECODE metadata, Cryptiana, `GL.htm`, Morandini's *MAP* inventory, Domnina 2018, and repository Sforza/Visconti targets). Using multi-restart 5-gram Italian simulated annealing (`solve_sforza.c` -> `stageA_solver_key.txt`) on the Pass-1 `c. 201r` cipher stream followed by 4x–6x IIIF crop inspection across both faces, we reconstruct **75 cipher signs** and read **80.8% (`442 / 547`)** of the cipher words verbatim with zero brace emendations (every single-letter scribal slip, nomenclator expansion, wormhole, and unresolved span counted conservatively as an explicit hole).

## Physical makeup, foliation, and date (catalogue corrections)

Inspection of the ASF IIIF canvases (`1340 x 1881` px on `403` and `404`; `1272 x 827` px on `401` and `402`; `1748 x 1264` px on `405`; `1264 x 1264` px on `406`) establishes four factual corrections to the catalogue entry:

1. **One single leaf (`c. 201r–v`), not two leaves (`cc. 201–202`):** In this stretch of `MAP filza XI`, old recto ink numbers run `201, 202, 203` on canvases `401, 403, 405`, while modern verso numbers run `200, 201, 202` on canvases `402, 404, 406` (positioned upper-right in the supplied orientations of `402` and `406`, and lower-right on `404`). Left-right reflection of `404` about the vertical axis aligns the marginal paper losses and wormholes of `403` and `404`, confirming that `403` and `404` are recto and verso of one single sheet (`modern c. 201r–v`).
2. **Explicit year `1454` (`MccccLiiij°`) on the leaf:** Whereas the catalogue had inferred `[1454]` from the weekday and noted `"year not written"`, line `v.30` explicitly writes `Dat[a] Laude die martis xxv Junij MccccLiiij° hor[a] 22` (Tuesday 25 June 1454 in the Julian calendar).
3. **The four places (`quattro cose`) on `v.11`:** Line `v.11` reads **`Briuio` (Brivio)**, **`Labastia de Reuolta` (Rivolta d'Adda)**, **`Cereto` (Abbadia Cerreto)**, and **`la Valle Saxina` (Valsassina)** (correcting the catalogue's *Valle San Martino* and Pass-1 *Bergamo*).
4. **Two-digit figures (`12–29, 45, 46`) act as nulls rather than nomenclator codes:** Ten two-digit figures (`12, 13, 15, 16, 18, 20, 24, 26, 28, 29`; `39` tokens) have manuscript mid-word witnesses (`no<20>n` on `r.02`, `a<13>ltra` and `n<16>on` on `r.05`, `laqua<13>le` on `r.10`, `ap<20>rticularita` on `r.13`, `o<29>b<15>ligarano` and `al<16>tri` on `r.16`, `i<24>n` on `r.19`, `no<26>n` on `r.29`, `c<29>he` on `r.51`, `n<12>ondemeno` across `v.06–07`, `no<15><18><12>n` on `v.07`, `tene<28><15>ndo` on `v.14`), proving they are decoy nulls (*insignificantes*). The remaining six two-digit figures (`14, 17, 19, 23, 45, 46`; `12` tokens) occur only at word boundaries and are treated provisionally as nulls by structural analogy (`39 + 12 = 51` numeric tokens + `16` graphic-null tokens = `67 / 2,198 = 3.05%`).

## Historical context (25 June 1454)

Because cipher and clear text fill both recto and verso down to `v.33` (`Cichus`), neither face bears an exterior address or Venice docket; `r.01–05` notes that Sforza chose to write this instruction separately and in cipher (`scriuerue seperate et in [?cifera]`) alongside another fuller responsive letter (`la lettera, la quale ve scriueuamo destesa responsiua ale vostre`). While preserved in the Medici archive (`MAP filza XI`, holding correspondence of Cosimo de' Medici, Piero di Cosimo, Neri di Gino Capponi, and Piero Guicciardini), the unnamed addressee (`Magnifice amice noster carissime`):

- had conferred orally with Sforza in Milan (`r.09`: *"abocha ve dissimo ad Milano quanto bisognaua"*);
- was acting in concert with the Florentine Signoria (`r.11–12`: *"como sera de piacere et parere a [?essi] Signori [?Fiorentini] [?prefati], et [?sera] como [?pare] a uoi"*); and
- was receiving Sforza's formal **mandate (`lo mandato`)** to conclude the peace/league articles (`v.08–09`: *"Et cosi ve mandiamo lo mandato, ch[e] possati concludere"*).

In summer 1454, Florentine ambassadors **Piero di Cosimo de' Medici** and **Giannozzo Pandolfini** operated in Venice alongside Milanese ambassadors **Niccolò Arcimboldi** and **Guarnerio Castiglioni** to settle the execution of the Peace of Lodi and negotiate the **Italian League (*Lega Italica*, signed at Venice on 30 August 1454)**. Because the leaf carries no address panel, the negotiating context is secure while the individual recipient is left open.

Sforza's instructions cover four negotiating points:

1. **Mutual-defense troop quotas (`r.14–29`):** In specifying the defensive troop quota (`lo numero de li [?] a defensione de stati`), Sforza instructs his negotiator that while binding Milan to the quota to which the other powers bind themselves, Milan must not be bound against keeping larger forces beyond that quota (`ultra questi tenere quelli ne [?parerano]`), arguing that stronger Milanese forces benefit Florence as well as Milan given Venetian ambition (*"lo [?cane] scotato dal aqua calda ha paura dela freda"* — *"the dog scalded by hot water is afraid of the cold"*).
2. **Recovery of lands occupied after 1447 (`r.29–52`, `v.01–04`):** In the non-occupation and place-reservation articles, the text must leave Milan free to recover **Bassignana, Valenza**, and other core Visconti lands occupied since the death of **Filippo Maria Visconti** (`el Duca passato`, d. August 1447) by **`sav` (`[?Duca de Sauoia]` — Duke Ludovico of Savoy, with whom peace articles were concluded on 30 August 1454)** as well as lands occupied by an unnamed friendly power **`ent1`** (with whom Sforza says *"siamo et hauemo bona et intriseca amicitia et beniuolentia"*), **without naming anyone openly** (`senza nominare [?alcuno]`) lest the `[?Venetiani]` notify them and *"make merchandise of our affairs"* (`fare mercantia deli facti nostri in nostro preiuditio`).
3. **The money demand (`v.05–09`):** Sforza denies retreating from the financial claim (`dala domanda del dinaro`), yet refuses to stall on it (`nondemeno a questo non uolemo [?restare]`) and sends `lo mandato` to conclude.
4. **Brivio, Rivolta, Cerreto, and Valsassina (`v.09–18`):** Sforza forbids consenting to any conclusion unless Venice restores those four `quattro cose` (`Briuio, Labastia de Reuolta, Cereto: et la Valle Saxina`), or at minimum (`aut ad minus`) one-third of Valsassina bordering the Riviera of Lake Como, explaining that if Venice held that third it could launch a naval fleet onto Lake Como (`mectere larmata in lo laco de Como`), which would be as if they continually held in their hand the knife to cut Milan's throat (`in mano lo coltello da scanarce`).

## Cipher architecture and key

The reconstructed table (`key_sforza1454.tsv`, `75` active signs across `2,189` non-wormhole tokens + `9` wormhole `?` = `2,198` cipher tokens) comprises:

- **39 single-letter signs encoding 20 distinct letters (`2,002` tokens):** `a` (`a1..a4`), `b` (`b1`), `c` (`c1`), `d` (`d1`), `e` (`e1..e5`), `f` (`f1`), `g` (`g1, g2`), `h` (`h1`), `i` (`i1..i4`, `i4` occurring `8x`), `l` (`l1..l3`), `m` (`m1`), `n` (`n1`), `o` (`o1..o4`), `p` (`p1`), `r` (`r1, r2`), `s` (`s1`), `t` (`t1`), `u/v` (`u1..u3`), `x` (`x1`, `r.24` `experimenti`), `z` (`z1`); `q` is written through the `qu`/`que` signs.
- **2 `qu` digraphs and 1 `que` trigraph (`29` tokens):** `qu1` (`17x`, upright `T`), `qu2` (`11x`: `10` recto + `1` verso, crossed descender curving left at foot, standing before an explicit `e` or `s` in `r.17 quelli`, `r.19–20 questi`, `r.25 squesti`, `r.39 questa`, and standalone for `qu[e]`/`ch[e]` in `r.05, r.06, r.07, r.30, r.42, r.52, v.13`), and `que1` (`1x`, `r.03`).
- **4 doubled-consonant signs (`36` tokens):** `ll`, `rr`, `ss`, `tt`.
- **4 common-word signs (`41` tokens):** `et` (`26x`), `como` (`10x`), `con` (`4x`), `per` (`1x`, `r.11`).
- **5 graphic nomenclator monograms (`14` tokens = `24` hole words, all counted as holes in `c201r_c201v_reading.md`):**
  - `sav` (`5x`: `r.30, r.33, r.39, r.44, r.51`) — ducal title established internally by `r.33–34` (`tene el [sav], como e Bassignana, Ualenza ... quale lo dicto Duca ha ocupate`), Savoy identified historically via Bassignana and Valenza (`[?Duca de Sauoia]`).
  - `fio` (`2x`: `r.12, r.22`, `ff` monogram after `Signori`) — contextually `[?Fiorentini]`.
  - `ven` (`2x`: `r.23, r.39`) — contextually `[?Venetiani]`.
  - `ent1` (`4x`: `r.35, r.39, r.48, r.51`, followed by cipher `-i` on `r.35, r.39, r.48`) — open nomenclator (contextual candidates in the 1454 post-Lodi territorial talks include Genoa/Campofregoso, Mantua/Gonzaga, Monferrato, or Correggio; kept open).
  - `ent2` (`1x`: `r.14`, after `ss` in `numero de li ss[ent2] a defensione de stati`) — open nomenclator (contextually a military troop category; kept open).
- **20 null signs (`67` tokens = `3.05%` of the cipher stream):** `4` graphic nulls (`nul1..nul4`, `16` tokens) + `16` two-digit numeric null / provisional-null types (`n12..n46`, `51` tokens: `39` across `10` mid-word-attested types + `12` across `6` boundary-only provisional types).

## Cryptanalysis and verification

1. **Two-pass workflow (`solve_sforza.c` -> `stageA_solver_key.txt` + 4x–6x crop refinement):** Initial transcriptions of both faces (`2,197` cipher positions) were recorded in `pass1_blind_transcription.txt` before running `solve_sforza.c` on the Pass-1 `c. 201r` cipher stream. Replaying the saved single-character solver output (`stageA_solver_key.txt`) directly on raw Pass-1 `c. 201v` yields literal strings such as `v.06–07 nondemenoadestononuolemo...` (`T` mapped to `d` prior to digraph `qu1`), `v.11–12 autadminusunterzodesaualece` (`w` mapped to `_` prior to `h1`), and `v.18 inmanolocoltelodascanarce` (`q/` mapped to single `l` prior to `ll`). Pass-2 crop inspection across *both* faces then applied `176` position-level edits (`140` on `c. 201r` + `36` on `c. 201v`: `0` Pass-1 cipher positions dropped; on `v.14`, Pass-1 clear `ad` became cipher `n28` and final `p- +` were relabeled `i3 nul1`, increasing `v.14` from `20` to `21` cipher positions = `2,198` total). No pre-registered `#1023` hold-out claim is made (`outcome.validation` is omitted).
2. **Stdlib-only mechanical and statistical verifier (`verify_sforza1454.py`):**
   - Verifies exact TSV category totals, programmatic Pass-1 (`2,197`) vs Pass-2 (`2,198`) position preservation, `85 / 85` literal decryption lines, exact literal replay of `stageA_solver_key.txt` on `pass1_blind_transcription.txt`, `12` mid-word numeric-null witnesses across all `10` mid-word-attested figures (`39` tokens), and **block-interleaved** `re.fullmatch` alignment between `c201r_c201v_decryption.md` and `c201r_c201v_reading.md` across every alternating clear and cipher block (`442 / 547 = 0.808`, `105` explicit hole words across `83` spans, `0` braces, with built-in regression self-tests rejecting both trailing word truncation `altri -> alt` and clear-block relocation past `se non`).
   - Using the repository's `336` distinct non-target Italian files (`sforza1454` excluded; required for Check 5, while `--skip-lm` runs mechanical Checks 1–4 standalone), evaluates `1,000` shuffled keys and `1,000` shuffled token streams on full `c. 201r–v`, post-Pass-2 `c. 201v` (under final recto-attested signs), and raw Pass-1 `c. 201v` under `stageA_solver_key.txt`, while rejecting constant-`'e'` and constant-`'a'` negative controls.

## Transcription doubts

- `p1` vs `i3` (`c. 201r–v` passim, e.g. `v.25 piaza`, `r.03 scriuerue`, `r.17 quelli ... potessimo`, `v.01 restituite`) - read: `p1` = `p` (closed upper loop with right-only bar) vs `i3` = `i` (descender crossed at top on both sides); checked: image, decode; adjacent exemplar in `v.25 piaza` confirms the stroke distinction.
- `a1` vs `f1` (`r.03 cifera`, `r.08 facto`, `r.15 fensione`, `r.25 facile ... defende`, `r.29 freda`, `v.08 fati`, `v.26 ferma`) - read: `a1` = `a` (right-barred circle) vs `f1` = `f` (left-entering bar into right loop); checked: image, decode; opposing bar direction confirmed on `r.03` and `v.25–26` crops.
- `h1` vs `con` (`v.17 como hauesseno continuo`, `r.43 consequire`, `r.48 con loro`, `v.08 contenti`) - read: `h1` = `h` (knotted closed double-loop) vs `con` = `con` (open rounded bowl); checked: image, decode; side-by-side comparison on `v.17` confirms both shapes.
- `r2` vs `qu2` (`r.17 quelli`, `r.19–20 questi`, `r.25 squesti`, `r.39 questa`, plus standalone `r.05, r.06, r.07, r.30, r.42, r.52, v.13` vs `r.12, r.18, v.18`) - read: `qu2` = `qu` vs `r2` = `r`; checked: image, decode; `r2` on `v.18` also shows a long leftward foot, and on `r.17/r.19` the following `v`-glyph could alternatively form a compound, so all standalone `qu2` words (`[?che]`, `[?quelle]`, `[?questo]`) are marked as explicit holes in `reading.md`.
- Retained Pass-1 anomalous glyph sequences (`r.07 traleeerafatiquellamassaritaaaoparera`, `r.20 quuanti`, `r.25 ad<24>defendeuoi`, `r.28 locanerscotato`, `r.38 noaainmss/uo`, `v.02 cheaaltri`, `v.03 odupate`, `v.07 resrpla`, `v.13 qule`, `v.27 iaermanllosro`) - read: retained verbatim in `c201r_c201v_transcription.txt` and `c201r_c201v_decryption.md` and marked `[?...]` / `[... N]` holes in `c201r_c201v_reading.md`; checked: image, decode; visible strokes on the scan are preserved rather than normalized silently.

## Outcome category (ruling of 6 Dec 2026, provisional)

The contributor filed `key recovered based on adjacent plaintext`; the open question was whether it fits. Ruled here (maintainer's delegate), pending
George Lasry: **`key recovered from ciphertext-only`**. Reason: the key came from annealing on the cipher stream of c. 201r with an Italian 5-gram
model and was checked on c. 201v; the clear Italian passages were not given to the solver and are not a decipherment (the leaf has none), and no
plaintext, external key or sibling key was used (`docs/_methods.py`: ADJ_PT needs plaintext used to rebuild the key, CT needs none). The clear text only
corrected the transcription (`uostra`, `Briuio`). Caveat: the nulls and several word signs were fixed by reading the result against sense, as in
any ciphertext-only break. If Lasry holds that clear passages in the same letter that anchor syntax make it adjacent plaintext, change `outcome.method`
back and rebuild; nothing else depends on it.

## Remaining gaps

- Five graphic nomenclator monograms (`sav`, `fio`, `ven`, `ent1`, `ent2`; `14` occurrences = `24` hole words) - blocker: no-key-material; none is spelled out phonetically in the text (`sav`'s ducal rank is internally confirmed by `r.34 lo dicto Duca`, while Savoy, `Fiorentini`, and `Venetiani` rest on historical/contextual evidence and `ent1`/`ent2` remain open).
- Visible but unresolved glyph runs (`v.27 iaermanllosro`, `r.51–52`), standalone `qu2` uses without following `e` (`r.05–07, r.30, r.42, r.52, v.13`), single-letter scribal slips kept unemended as `[?word]` holes, and six boundary-only two-digit figures treated provisionally as nulls (`14, 17, 19, 23, 45, 46`; `12` tokens) - blocker: no-key-material; resolving anomalous visible sign sequences and boundary-only figures requires an original chancery key sheet or sibling ciphertext.
- Nine wormhole losses (`?` on `r.42, r.44, r.46, r.47, r.52`) and horizontal letter-folding crease damage (`r.07, r.27`) - blocker: illegible; physical paper loss on lower `c. 201r` and ink abrasion along the horizontal letter folds prevent reading the damaged glyphs.

## Escalation

- [x] siblings — opened adjacent `MAP filza XI` canvases `A0000401.ptif`–`A0000402.ptif` (`c. 200r–v`) and `A0000405.ptif`–`A0000406.ptif` (`c. 202r–v`), confirming the recto/verso foliation offset and verifying that `cc. 200r–v` and `202r–v` contain clear letters only.
- [x] clear-pages — transcribed all interspersed clear passages on `c. 201r–v` (correcting `r.38` to `uostra` and `v.11` to `Briuio ... la Valle Saxina`) and checked `cc. 200r–v` and `202r–v`; none is a contemporary decipherment of the cipher blocks.
- [x] known-keys — checked `visconti1446`, `tranchedini1446`, `tranchedini1452`, `sforza1597`, `sforza1598`, Domnina (HistoCrypt 2018), and public DECODE metadata (`R2853`, `R5691–R5698`, `R9678ff`); none of the inspected public records shares this symbol mapping.
- [x] print — searched Morandini's *Archivio Mediceo avanti il Principato: Inventario* (1951–63), Tomokiyo's Cryptiana, Lasry's `GL.htm`, and historical literature on the 1454 Venice *Lega Italica* negotiations and 30 August 1454 Savoy–Milan peace articles; no published decipherment of `MAP XI, c. 201` was found.
- [x] key-rebuild — ran simulated annealing with whole-letter-class swaps (`solve_sforza.c` -> `stageA_solver_key.txt`) on `c. 201r`, verified cross-face consistency on `c. 201v`, proved `10` two-digit figures (`39` tokens) have mid-word null witnesses, and linked `sav` to `r.34 lo dicto Duca`.
- [x] retry — re-checked doubtful glyphs on 4x–6x crops across both faces while retaining every Pass-1 glyph position (`0` dropped cipher positions) and marking every non-verbatim word conservatively as a hole.

## Conditions of use of the images

The scans (`A0000403.ptif`, `A0000404.ptif`, and adjacent `A0000401.ptif`–`A0000406.ptif`) were accessed directly from the public IIIF server of the **Archivio di Stato di Firenze** (*Progetto Mediceo avanti il Principato*), linked in `catalogue.json` entry 2945 (not ordered via private reproduction form). Under the Archivio di Stato di Firenze reproduction and publication guidelines (`https://archiviodistatofirenze.cultura.gov.it/asfi/servizi-al-pubblico/sala-di-studio/fotoriproduzione-e-autorizzazione-a-pubblicare`) implementing the Italian Cultural Heritage Code (`d.lgs. 42/2004, art. 108`, as amended by `L. 124/2017`), study and free non-commercial scholarly/scientific use of publicly accessible archival reproductions are permitted with archival attribution, whereas republication of images requires observing archive terms; accordingly, **zero image files or crops are committed to this repository** (only plain-text transcriptions, key table, decipherment, reading, translation, and solver/verification code). Agreed to and verified by the contributor (`@tttzqw`).

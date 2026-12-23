# Landgrave Carl of Hesse-Kassel & Lord Stanhope to Queen Ulrika Eleonora — June 1719 (`K 238`, `A0073642`)

Status: read in part, open avenues (`L42` read: 42/43 = 97.7% strictly unbracketed cipher words, 132/132 tokens = 100.0%; German dispatches read in part: 515/609 = 84.6% strictly unbracketed cipher words — `L41` 196/212 = 92.5%, `L43` 32/47 = 68.1%, `L44` 102/146 = 69.9%, `L46` 185/204 = 90.7% — with all five contemporary archival clear copies in `A0073642` collated; combined 557/652 = 85.4% strictly unbracketed cipher words, 2,194/2,208 = 99.4% intact numeric cipher tokens decoded mechanically)

## Document and archival source

- **Archive:** Stockholm, Riksarkivet, *Kungliga arkiv, Skrivelser till Ulrika Eleonora d.y. i kvart*, `SE/RA/710003/02/007/d/2/K 238` (`A0073642`, *Hessen-Kassel, Karl, 1714–1720*), Public Domain Mark 1.0 (`https://lbiiif.riksarkivet.se/arkis!A0073642/manifest`, 198 images).
- **Bare June 1719 cipher dispatches decoded and collated here (`transcription_june1719.txt`, 13 pages, 2,208 intact numeric tokens + 23 truncated `?`-tokens = 2,231 raw entries):**
  - **`L42` (`00101`; duplicate `00142h`; clear copy `00102`):** British Secretary of State Lord Stanhope (Pyrmont, 25 June 1719) to Baron von Boyneburg, in French. **132/132 tokens (`100.0%`)** decoded; **42/43 (`97.7%`)** strictly unbracketed cipher words (`42/42 = 100.0%` excluding the extra clerk group `[au]` = `24` omitted in clear copy `00102`).
  - **`L41` (`00097–00099`; duplicate `00143–00145`; clear copy `00146–00147`):** Swedish-British Peace Propositions enclosure (June 1719), in German. **713/715 intact tokens (`99.7%`)** decoded; **196/212 (`92.5%`)** strictly unbracketed cipher words (16 bracketed departures: 8 book-cipher words supplied from `00146–00147`, 1 unvalued code `76`, 1 uncertain token `947?`, 6 minor clerk slips).
  - **`L43` (`00122–00123`; duplicate `00127–00128`; clear copies `00110–00112`, `00125r`):** Landgrave Carl (Weissenstein, 29 June 1719) to Queen Ulrika Eleonora regarding Prince Fredrik of Hesse, in German. **169/173 intact tokens (`97.7%`)** decoded; **32/47 (`68.1%`)** strictly unbracketed cipher words (15 bracketed departures, mostly ink-damaged `?`-tokens on `00122–00123`).
  - **`L44` (`00116–00118`; duplicate `00129–00131`; clear copies `00111r`, `00113–00114`, `00124–00125l`):** Landgrave Carl P.S. 1mum (Weissenstein, 29 June 1719), in German. **459/467 intact tokens (`98.3%`)** decoded; **102/146 (`69.9%`)** strictly unbracketed cipher words (44 bracketed departures, mostly heavy ink show-through and `?`/`??` damaged tokens on `00117–00118`).
  - **`L46` (`00133–00136`; duplicate `00139–00142v`; clear copy `00137–00138`):** Landgrave Carl Chancery Dispatch (Weissenstein, 29 June 1719), in German. **721/721 intact tokens (`100.0%`)** decoded; **185/204 (`90.7%`)** strictly unbracketed cipher words (19 bracketed departures: 10 book-cipher words supplied from `00137–00138`, 4 damaged/marginal tokens, 5 single-letter clerk slips).

## Two cipher systems in `K 238` (`A0073642`) — why `key_may1719.tsv` belongs here

1. **June 1719 cipher (`key_june1719_dg.tsv`, `key_june1719_blind.tsv`, `key_june1719.tsv`, used across `L41–L47`):** A strictly alphabetical German/French syllable + letter + nomenclator table (`1..637`), with occasional embedded book-cipher references (`p: ... lin: ... v: ...`, e.g., for *Durchlaucht*, *Stift Verden*, *Herzogthümer Bremen und Verden*, *Kayser*).
   - **Stage 1 — Strictly `Dg`-only baseline (`key_june1719_dg.tsv`, 96 entries):** Built exclusively from the four glossed June 1719 pages (`00119`, `00151–00153`, `L45` & `L47`) before opening any clear copy. Replayed blind (`decryption_june1719_dg.txt`): **1,904 / 2,231 tokens (`85.34%`)**.
   - **Stage 2 — Pre-collation blind alphabetical key (`key_june1719_blind.tsv`, 185 entries; kept on record as the test of the key):** Added 89 values constrained by alphabetical monotonicity and blind context across `L41–L46` before any clear copy was opened. Replayed blind (`decryption_june1719_blind.txt`): **2,194 / 2,231 tokens (`98.34%`)**.
   - **Stage 3 — Clear-copy collated key (`key_june1719.tsv`, 201 entries):** Collated directly against all five contemporary clear copies in `A0073642` (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`). Because complete clear copies survive and were collated here, `outcome.method` is `"read from existing decipherment"`, while `key_june1719_blind.tsv` and `decryption_june1719_blind.txt` remain on record as the blind test.
2. **May 1719 cipher (`key_may1719.tsv`, 167 entries, used across `L36–L38`, 6–22 May 1719):** Kept in this target folder because it comes from the exact same Riksarkivet volume `K 238` (`A0073642`), the same correspondent pair (Landgrave Carl to Queen Ulrika Eleonora), and the immediately preceding month (May 1719), recovered during the same 198-image inventory from the 7 glossed May pages (`00082–00083`, `00104–00108`). It documents the 6-homophone alphabetical letter matrix (`10–152`) + 25 nomenclator codes (`205–635`) that the Hesse-Kassel chancery replaced with the June 1719 syllabic table; no bare May letters have been read independently yet, so keeping `key_may1719.tsv` alongside the June key in `kassel1719` avoids creating an incomplete second folder.
3. **October 1719 pure book cipher (`L50`, 1 Oct 1719, `00165`):** Pure book references (`p. 68–458`), not yet attempted.

## Blind-deduction accuracy audit (clear-copy collation)

Collating `key_june1719_blind.tsv` against all five clear copies (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`) gives an exact scorecard of the **89 blindly deduced values**:

- **74 / 89 (`83.1%`) confirmed exact** by the clear copies (noting that 5 of those 74 — `80`, `130`, `544`, `546`, `575` — sit on likely single-digit transcription variants of nearby codes `74`, `138`, `514`, `537`, `573`, while their syllable values match the clear copy).
- **12 / 89 (`13.5%`) corrected or refined:**
  - **9 wrong/over-narrow blind guesses:** `13` (`de` -> `ad`, *General Adjutanten*), `258` (`gro` -> `gre`, *ingress* / *Ingreß*), `294` (`hof` -> `{General}`, *General Adjutant Sicre*, *General Major von Boyneburg*), `324` (`rschall` -> `jo`, *General Major*), `420` (`pf` -> `p`, *empfehle*, *Verpfändung*, *importanten*), `421` (`pou` -> `pa`, *par Monseigneur*), `562` (`trou` -> `tre`, *entrevoir*, *treffen*, *Ottrenbergische*, *hintertreibung*, *Abtretung*, *abzutreten*, *betreffenden*), `612` (`v` -> `voi`, *entrevoir*), `632` (`zei` -> `ze`, *be-ze-u-gu-ng*, *ze-i-t*, matching `630..635 = z, za, ze, zi, zo, zu`).
  - **3 partial/spelling refinements:** `146` (`dr` -> `dre`, *moindre*), `454` (`ga` -> `gua`, matching `00147` *guarantie* right after `453 = q`), `568` (`drü` -> `tru`, matching *nachtrücklich*/*nachtruck* in the `t` block `547..568`).
- **3 / 89 (`3.4%`) damaged-token artifacts removed:** `3` (`be`, caused by `rstrip("?")` on truncated `3?`/`3??`), `387` (`nsi`, damaged `00118` misread falling inside the geographical nomenclator block `373..402`), `440` (`obri`, damaged `00117_V10` misread of `470 = ri` after `369 = ob`).
- **6 / 96 baseline `Dg` entries (`key_june1719_dg.tsv`) corrected by the clear copies:** `162` (`e` -> `en`, confirmed 25+ times across all five letters, matching `159=ei, 161=em, 162=en, 164=er, 165=es, 167=eu`), `310` (`no` -> `hi`, confirmed in *hinterbringen*, *hintertreibung*, *hiemit*, *hiebeygehende*, *genöthiget*, matching `269=he, 310=hi, 311=ho`), `373` (`in` -> `{Bremen}`, twice in `L44`), `385` (`ha` -> `{Hanover}`, 5 times in `L44`/`L46`), plus minor umlaut normalizations `176` (`fö` -> `fo`) and `372` (`öf` -> `of`).
- **19 previously unvalued codes added from the clear copies:** `21=ar`, `36=bu`, `124=cre` (*Sicre*), `166=et`, `202={Negotiation}`, `231=frü`, `305={Czaar}`, `326=ju`, `327=is`, `365={Czaar}` (variant/homophone on `00099_V17`), `375={Dalwig}`, `376={Dännemarck}`, `390={Moscau}`, `394={Preußen}`, `523=sou`, `532=spo`, `622=wü`, `636={1.}`, `637={2.}` — revealing the alphabetical geographical/name block `373={Bremen}, 375={Dalwig}, 376={Dännemarck}, 385={Hanover}, 390={Moscau}, 394={Preußen}, 397={England}, 402={Schweden}`!

## Prior art

- **Repository check:** No prior target for Riksarkivet `K 238` (`A0073642`) or Landgrave Carl of Hesse-Kassel's 1719 ciphers in this repository.
- **Public web search (23 Dec 2026):** Searched Tomokiyo's *Cryptiana*, public George Lasry publications, public DECODE references, and online literature for `A0073642`, `K 238`, Stanhope's 25 June 1719 Pyrmont letter to Boyneburg (`n'entrevoir point`), and Hesse-Kassel / Ulrika Eleonora 1719 ciphers. Found standard historical accounts of Stanhope's June 1719 Pyrmont diplomacy (e.g. instructions to Haldane), but no published cryptanalysis or edition of the `K 238` cipher keys or these cipher dispatches. Login-walled DECODE records and offline printed diplomatic editions (e.g. *Historiska handlingar*, J. F. Chance's *British Diplomatic Instructions*) have not been inspected directly (noted under Open avenues).

## Replay and verification

- `python3 targets/kassel1719/verify_replay.py` deterministically verifies all three decryption layers (`decryption_june1719_dg.txt`, `decryption_june1719_blind.txt`, `decryption_june1719.txt`) byte-for-byte, checks the `74/89` (`83.1%`) blind-deduction score, and checks the exact per-letter cipher-word counts in `reading_L42.md` and `reading_june1719_de.md`.
- **Visual inspection disclosure:** All 47 cipher pages and all 12 clear-copy images (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`) of `A0073642` were read by AI vision sessions (two readers + third-judge adjudication on cipher pages, single-session high-resolution inspection on clear copies); no human palaeographer has verified the scans yet. `reading_review` is omitted for maintainer grading.

## Transcription doubts

All visual readings were performed by AI vision sessions (no human eye-check yet):

- `00101` (`L42` Stanhope, 132/132 = 100.0% A/B agreement) - read: `24 10 573 59` (`au-a-ve-c`) after clear `de` at lines 2–5; checked: image (`00102`), transcription, decode; `00102` omits both `de` and `24` (`au`) and reads simply *de vôtre lettre avec les propositions* (also omitting *cy jointes*); `[au]` is bracketed in `reading_L42.md`
- `00098_H14` (`L41`, code `76`) - read: `19 468 315 76 236` (`an-re-i-[76]-ge`); checked: image (`00146–00147`), transcription, decode; clear copy `00147` writes simply *eine Flotte* without the adjective, so `76` remains unvalued (`[hinreichende]` bracketed in `reading_june1719_de.md`)
- `00117–00118` (`L44`, lower A/B agreement 91.5% on `00117` due to heavy ink show-through) - read: damaged/uncertain tokens flagged with `?`/`??` (`?50`, `1??`, `6??`, `3?7`, `??`, `5?3`, `??5`, `4?1`, `6?9`, `?73`, `3?`, `36?`, `43?`, `52?`); checked: image (`00111r`, `00113–00114`, `00124–00125l`), transcription, decode; truncated `?`-tokens are kept unmapped in `decryption_june1719.txt` and every affected word is bracketed in `reading_june1719_de.md`
- `00122–00123` (`L43`) - read: `563?`, `3?`, `13?`, `570`, `359`, `330`, `333?`, `?51`, `16?`, `??`, `6?9`; checked: image (`00110–00112`, `00125r`), transcription, decode; clear copies settle every word (*soutien*, *liebe*, *begierde*, *propension*, *hohen*, *meines*, *liebden*, *interesse*, *appuy*, *affection*), while all 15 affected words remain bracketed in `reading_june1719_de.md`
- `00133–00136` (`L46`) - read: `124?` (`00133_6`, intact `124` on duplicate `00139`), `80?` (repeated line `00134_V3`), `13?`, `5?`, `#??`, `#464`, `#137?`; checked: image (`00137–00138`), transcription, decode; clear copy settles *General Adjutanten Sicre*, *erreichung*, *des*, *Mayestat*, *Festsetzung*, *dieselbe*, with every non-exact word bracketed in `reading_june1719_de.md`

## Remaining gaps

- ink-damaged `?`/`??` tokens and minor transcription variants on `00117–00118` (`L44`), `00122–00123` (`L43`), and `00136` (`L46`), plus unvalued code `76` in `L41` (`00098_H14`) - blocker: illegible; heavily affected by ink bleed-through on the duplicate sheets (`00117–00118`, `00122–00123`); re-transcribing the cleaner triplicate sheets (`00127–00131`, `00139–00142`) may recover many of these damaged tokens cleanly
- embedded book-cipher references in `L41` and `L46` (18 bracketed words across `L41` and `L46` supplied from the clear copies: *Durchlaucht*, *Stift Verden*, *Herzogthümer Bremen und Verden*, *Kayser*) and the October 1719 pure book cipher (`L50`, image `00165`, `p. 68–458`) - blocker: no-key-material; printed reference book not yet identified
- login-walled DECODE records, offline printed diplomatic editions, and independent human palaeographic review of the AI-read transcriptions - blocker: workable; only public web indexes and AI vision sessions have been used so far

## Open avenues

- **Triplicate re-transcription for damaged `L43`/`L44` pages:** `A0073642` contains cleaner triplicate cipher sheets (`00127–00128` for `L43`, `00129–00131` for `L44`, `00139–00142v` for `L46`) that can replace the ink-damaged `00117–00118` and `00122–00123` readings and raise the strictly mechanical word share of `L43` and `L44` above 90%.
- **Identify the 1719 printed book-cipher reference edition:** matching the known clear-copy phrases at `p: 279`, `p: 375`, `p: 529`, `p: 549` (for *Durchlaucht*, *Stift Verden*, *Herzogthümer Bremen und Verden*, *Kayser*) could identify the printed German/French reference book and unlock `L50` (`00165`).
- **Prior-art check in print and gated databases:** check login-walled DECODE records and printed diplomatic collections (e.g. *Historiska handlingar*, J. F. Chance).
- **May 1719 bare dispatches (`L36–L38`, `00085–00091`):** transcribe and replay with `key_may1719.tsv`.

## Escalation

- [x] siblings: full 198-image inventory of `K 238` (`A0073642`) completed; identified all 3 cipher systems (May 1719, June 1719, Oct 1719) and paired all duplicates/triplicates.
- [x] clear-pages: all 4 glossed June 1719 pages (`00119`, `00151–00153`), all 7 glossed May 1719 pages (`00082–00083`, `00104–00108`), and all 12 separate June 1719 clear-copy pages (`00102`, `00110–00114`, `00124–00125`, `00137–00138`, `00146–00147`) inspected and collated.
- [x] key-rebuild: collated `key_june1719.tsv` (201 entries) against all five clear copies while preserving `key_june1719_dg.tsv` (96) and `key_june1719_blind.tsv` (185) on record (`74/89 = 83.1%` blind deductions confirmed exact).
- [x] retry: replayed `key_june1719.tsv` deterministically in `verify_replay.py` (`2,194/2,208 = 99.4%` intact tokens).
- [ ] print: public web search returned no hit; login-walled DECODE and offline printed diplomatic collections remain under Open avenues.
- [ ] archival-key: no key sheet survives in `K 238`; Marburg Hesse-Kassel archives (`HStAM`) not yet checked for the 1719 key tables.

# Paleographic, Historical, and Cryptographic Notes (`riga1709`)

## 1. Archival Identification and Dating (`30 January 1706`)

The images come from Riksarkivet (Stockholm), *Livonica II*, *Skrivelser från guvernörer i Riga 1706–1709*, archival reference `SE/RA/2402/2402.1/C/III/122`, digital volume `R0000913` (folder wrapper marked *"Lewenhauptska Bref (?)"*).

Because the volume spans 1706–1709 and the six-page unglossed cipher dispatch (`00377R`–`00380R`) bears no plaintext date or signature at the bottom of `00380R`, the working folder slug was fixed as `riga1709` prior to opening the quarantined spreads `00379`–`00380`. Once the key was pre-registered and the closing spread `00380` was opened and decrypted, four independent facts nailed down the exact date as **30 January 1706**:

1. **Enciphered closing signature and date (`00380R` L04–L08):** Decodes directly to *"Der Königl. Maytt. allerunterthänigster und getreuer Diener Adam L[udwig] Lewenhaupt / Riga den 30[ten] Januar[y]"* (with the minor 1-row column slip `29` for `32=y` on the final letter of `January`; `29=x` sits immediately above `32=y` in column 3 of the 8 × 3 grid).
2. **Inline plaintext cross-reference (`00377R` L02–L03):** Refers to Lewenhaupt's two preceding letters *"vom 24. Novembr: 705 und 13. January"* (1705/1706).
3. **Historical chronology of Frölich's coinage scandal:** Governor-General Carl Gustaf Frölich's unauthorized double-stamping of *caroliner* and 5-öre coins in Riga occurred in late 1705, provoking a sharp rebuke from Charles XII and Frölich's replacement by Lewenhaupt in 1706. In `00377R`, Lewenhaupt explicitly states that Frölich still claimed supreme authority over him in Riga's fortress.
4. **Military context (`00380L`–`00380R`):** References Russian Major-General Rudolf Felix Bauer's winter raid on Kockenhusen (*Koknese*) and rumors of Charles XII's mid-winter approach and victories (the January 1706 Grodno campaign).

The companion glossed duplicate (`00375`–`00377L`) carries a German plaintext postscript on `00377L` noting it is a revised duplicate of a dispatch of `21. octobr: ai: curr:` (21 October 1705) with additions to Points 3, 4, and 5.

## 2. Two-Stage Pre-Registration Audit Trail

To prevent any leakage between key building and holdout scoring:

1. **Zero-gloss ciphertext-only break on `00377R`:** Two independent blind readers transcribed `00377R` (`1,000 / 1,001 = 99.90%` agreement; 100% identical on all 984 numeric groups). A 5-gram German monoalphabetic solver (`0` glosses) recovered 23/23 letters present on `00377R` verbatim (`bpt = 3.1127`).
2. **Glossed key confirmation (`00375`–`00377L`):** All 23 blind-solved letters matched the contemporary glosses 100%, `34=q` was attested in *equipage* and *consequences*, and 23 alphabetical 3-digit nomenclators (`139–418`) were extracted.
3. **Stage 1 key freeze (before opening `00379`–`00380`):** `verification/key_v1.tsv` (strictly those 47 attested entries, zero unattested guesses) and `verification/lexicon_de_v1.txt` (85,340 German words from `lang/lexicons/de.json.gz`, freq >= 5, normalized length >= 4) were frozen in `verification/KEY_FREEZE_v1.sha256`, stamped by DigiCert (`KEY_FREEZE_v1.sha256.tsr`, `2026-12-15T15:02:48Z`), committed (`2fce006980c`), and pushed to GitHub before any image of `00379` or `00380` was opened.
4. **Stage 2 blind holdout transcription and measurement:** After Stage 1 was pushed, `00379L` was cropped and read by two independent blind readers with `970 / 970 = 100.00%` exact agreement (`0` diffs). `verification/MANIFEST_v1.sha256` was frozen, stamped by DigiCert (`MANIFEST_v1.sha256.tsr`, `2026-12-15T15:10:46Z`), committed (`57ae50ed4ca`), and pushed. One-shot `tools/holdout/measure.py` scored `lex = 0.8144` vs. 200 shuffled-key controls (`best = 0.3775`, `mean = 0.1179`, `z = +10.07`, `0 / 200` at or above, `VALIDATED`).

## 3. Unattested 3-Digit Nomenclator Codes (Not Included in `key.tsv`)

Following strict evidence rules, the 9 unglossed 3-digit codes appearing in `00377R`, `00379L`, and `00380` are **excluded** from `key.tsv` and left bracketed in the mechanical decryptions and German readings. Their alphabetical positions inside the `139–418` block strongly constrain their probable meanings:

| Code | Surrounding attested codes | Occurrences & context | Probable meaning (unattested) |
|---:|---|---|---|
| `175` | `174 = Commission` … `197 = Defensions` | `00380L` L20 (*in Neustadtchen in [175]*), L31 (*wieder nach [175] oder [295]*) | *Curland* (Courland) |
| `238` | `212 = dennoch` … `253 = General` | `00380R` L01 (*von diesem barbarischem [238]*) | *Feind* (enemy) |
| `240` | `212 = dennoch` … `253 = General` | `00377R` L31 (*daß ich hier in der [240]*) | *Festung* (fortress) |
| `244` | `212 = dennoch` … `253 = General` | `00377R` L08 (*zu [244]sinnen müglich sind*) | prefix *er-* / *aus-* (*ersinnen* / *aussinnen* — or *F-*?) |
| `254` | `253 = General` … `258 = gänzlich` | `00379L` L01 (*der [254] mit einem gestempeltem ... Fünf-Ör-Stücke*) | *Gemeine* (common soldier / commoner) |
| `287` | `286 = ist` … `296 = Landt` | `00377R` L02 (*ob [287] meine ... Schreiben*), L05 (*dem [287]*), L39 (*des [287] Befehle*) | *König* / *Ihre Königl. Maj:t* (alphabetical slot `I` or `K`) |
| `295` | `286 = ist` … `296 = Landt` | `00380L` L31 (*nach [175] oder [295]*) | *Litauen* (Lithuania) |
| `300` | `296 = Landt` … `305 = macht` | `00380L` L15 (*nach Polnisch [300] zurückgezogen*) | *Liefland* (Livonia) |
| `398` | `391 = unter` … `418 = zu` | `00380L` L07 (*Generalmajor Bauer mit [398] tausend Pferden*) | *vier* (four; alphabetical slot `V` between `U=391` and `Z=418`) |

## 4. Minor Scribal Slips and Edge Damage

- `00377R`: The right paper edge has small tears affecting the final 1–2 digits of 17 lines (`?` in `transcription_00377R.txt`); all are uniquely constrained by surrounding German words. On L12 `magisurat` is a scribal slip (`23=u` for `20=t`, *Magistrat*); on L28 `ahch` is a slip (`33=h` for `23=u`, *auch*).
- `00379L`: `0` edge damage and `0` reader disagreements (`970/970`). Minor scribal slips: L29 `worlen` (`14=r` for `19=l`, *wollen*), L32 `mach` (`22=m` for `25=n`, *nach*).
- `00380L–R`: L17 `nachricterwarten` (dropped `t` in *Nachricht*); L20 `dachgelassen` (`21=d` for `25=n`, *nachgelassen*); L27 `uictrien` (dropped `o`, *Victorien*); `00380R` L02 final digit clipped at right edge (`unterdrücke[t]`); L08 `29` for `32=y` in `January`.

## Transcription doubts

- `?` (`00377R` L01, L03, L05, L07, L09, L10, L11, L13, L23, L24, L25, L26, L27, L28, L33, L39, L41 right margin) - read: clipped terminal digit(s) at physical paper tear; checked: image, decode, transcription; both blind readers agreed on all 984 intact numeric groups (`1,000/1,001` total tokens) and marked torn right-margin characters as `?`.
- `25` (`00379L` L07 group 10) - read: `25` (`n` in *den*); checked: image, decode, transcription; minor ink blot on `5`, independently read as `25` by both blind readers (`970/970` agreement).
- `29` (`00379L` L15 group 15) - read: `29` (`x` in *extremiteten*); checked: image, decode, transcription; heavily inked/overwritten descender tail inspected at 2x–4x zoom by both blind readers, both read `29`.
- `35` (`00379L` L33 group 5) - read: `35` (`z` in *ziehende*); checked: image, decode, transcription; first digit blotted and crossed out with crisp `3` written directly above, both blind readers read `35`.
- `14` (`00379L` L33 group 16) - read: `14` (`r` in *extremiteten*); checked: image, decode, transcription; overwritten second digit inspected at zoom by both blind readers, both read `14`.
- `29` (`00380R` L08 group 7) - read: `29` (scribe's 1-row column slip for `32=y` in *January*); checked: image, decode; 3x zoomed crop confirms clear `29` distinct from `32` (`Maytt` on L05), corresponding to the adjacent grid cell directly above `32=y`.
- `?` (`00380R` L02 end) - read: clipped terminal digit (`20=t` in *unterdrücket*); checked: image, decode; right paper edge cuts off the second digit after `2`.


## Remaining gaps

- Nine unattested nomenclator codes (175, 238, 240, 244, 254, 287, 295, 300, 398) - blocker: workable; other glossed leaves of R0000913 may attest them, only 00375-00377L was used.
- Torn right margin of 00377R (about 23 words with bracket-restored letters) - blocker: illegible; restorations are unambiguous in context but are the reader's.
- Human check of the digits against the scan - blocker: workable; both blind transcribers were AI sessions.

The ciphertext-only break of the 24-letter grid by a 5-gram solver is reported by the contributor and is not reproduced here (no solver script or log in the repository). The nomenclator values come from adjacent plaintext.

## Escalation

- [x] siblings: the glossed duplicate 00375-00377L was used for the nomenclator; other glossed leaves of R0000913 not yet opened.
- [x] clear-pages: no clear copy of 00377R-00380 found in the repository.
- [x] known-keys: lewenhaupt1706 key compared, all 28 shared code numbers differ.
- [n/a] print: no printed edition identified.
- [x] key-rebuild: letters annealed, nomenclators from the gloss, validated on the 00379L holdout.
- [x] retry: unread groups retried with the full key; the nine codes stay open.

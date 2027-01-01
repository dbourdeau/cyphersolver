# SWET-Latin radiogram no. 291, "Thomas" [Jakob Reich] via Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), 23 April 1921 / intercepted 26 April 1921 (catalogue 12679)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 72 of 84 cipher words stand whole on the two copies together, with the 80-value table (85.7%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's summary, on the American copy alone: **First reading of catalogue 12679**, **first application of Russian SWET column order `059` (`targets/swet1921/pool.tsv`, w=23) to `SWET-Latin`**, and **independent second-witness confirmation** of two previously unextended `SWET-Latin` cells (`62=fi` in *offizioese*, `93=x` in *Felix*) plus three cells of `extended_key.tsv` (`27=ph` ×2, `30=im`, `75=su`).

- **Frozen 80-cell `targets/swet1921_latin/key.tsv`:** **65 / 84 cipher words stand whole verbatim (77.4%, 19 holes)** across the full message (`399 / 408` pairs mapped, `9` unmapped); **64 / 80 (80.0%, 16 holes)** on the German body excluding the 4-word Russian continuation prefix (`Prod. dwa dewjat nol.`).
- **Extended 90-cell `targets/swet1921_latin/extended_key.tsv`:** **67 / 84 words verbatim (79.8%, 17 holes)** (`404 / 408` pairs mapped, `4` unmapped); **66 / 80 (82.5%, 14 holes)** on the German body.
- **With newly confirmed `62=fi` and `93=x` (92 cells):** **69 / 84 words verbatim (82.1%, 15 holes)** (`406 / 408` pairs mapped, `2` unmapped); **68 / 80 (85.0%, 12 holes)** on the German body.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the frozen 80-cell key](decryption.txt) · [German reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

NARA, RG 59, M316, roll 42, frame 0247: an American intercept copy of **Funkspruch Nummer 291 vom 23 April 1921**, intercepted 26 April 1921 at 10:20 p.m., from Berlin to Moscow (`TSCHITSCHERIN MOSKAU`, signed `KOPP`). Catalogue 12679.

- **WWI Cipher Repository:** `https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0247-unidentified` (listed as undeciphered; zero prior GitHub issues/PRs).
- **NARA microfilm image checked:** `https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0247.jpg`. The film reveals the full header (`FUNKSPRUCH NUMMER 291 VOM 23 APRIL 1921.`) and clear closing (`10000. STOP PROSIM SROTSCHNO OTWETIT NASCHI NOMERA 258 259 260STOP. KOPP.`), omitted from the short excerpt on `ww1ciphers.com`. No archival scans are redistributed in this package.
- **Direct series link to `targets/swet1921_latin`:** Dispatches `289` (`M316-042-0245`) and `290` (`M316-042-0248`) in `targets/swet1921_latin` are Parts 1 and 2 of this exact 23 April 1921 KPD opposition declaration; `290` begins `Prod nmr dwa wosem dewjat.` ("Continuation of no. 289") and ends `... in einer Zeit, in welcher der Block von […] gemeinsam die Partei berennt. Prod sled` ("To be continued"). Catalogue `#12679` (`Funkspruch Nr. 291`, `M316-042-0247`) opens with `Prod. [dwa dewjat nol].` ("Continuation of 290") and immediately continues the sentence: *"... und ihre Sprengung anstrebt, in welcher die weisse Justiz der Ausnahmegerichte mit grausamen Fangarmen der Partei ihre Besten raubt..."*.

**A second copy: catalogue 9076.** The Polish Cipher Bureau received the same radiogram: CAW-WBH I.301.8.660, part 4, PDF p. 34, no. 291 of 23 April 1921, with the same opening groups and the same request about nos. 258, 259 and 260 at the end. Catalogue 9076 and 12679 are therefore one message. The review found this copy and used David Oranchak's [transcript](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9076.txt) of it (21 December 2026; he lists the message as not read). It lacks nine groups that the American copy has. It confirms the contributor's reading of the film: `46523`, `39145`, `53965` and `84365` have a 3, the blots are `63296` and `99628`, and one group `50195` stands where the American copy has `50095 55195`. It also gives `06132` for `08632`, which makes *Gesindel* and *verurteilen* whole. With these eight groups and the contributor's film reading `76334`, 72 of 84 words stand whole. Files: [transcription_collated.txt](transcription_collated.txt), [decryption_collated.txt](decryption_collated.txt). The review did not look at the film or the Polish sheet.

This is not the other no. 291 (Moscow, 29 July 1921, order 064) of `targets/swet1921_latin`.

## Key and Block 3 alignment

**Order `059` was already held in the Russian SWET pool** (`targets/swet1921/pool.tsv`, `M42-0869_02`, `w = 23`, Craig Vander Galien), but was **not yet present in `targets/swet1921_latin/orders.tsv`**. This is its first application to `SWET-Latin`:

```text
[0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]
```

- **Opener:** `79153` (all-odd digits -> `SWET-Latin`).
- **Indicators:** Early `19139 59236` -> `a = 059`, `c = 316` (first-digit slip `3` for `8`); late `16436 65319` -> `e = 816`, `b = 059` (exact order match `a = b = 059`, exact length `e = 816`).
- **Block 3 surplus groups (exhaustive sweep of all 351 pairs):** Between counters `00050` and `00075` (`body[49..75]`, 0-based after stripping opener and running counters), there are **27 groups instead of 25** (2 surplus groups):
  1. `body[54..55] = 54107 54107` is an exact adjacent duplication (confirmed on `M316-042-0247.jpg` line 5).
  2. `body[49..50] = 50095 55195` (immediately after `00050` on line 4) is a near-duplicate correction pair for an original `50195` (`50095` has `0` at pos 1 giving `80=si` in *Aussichten* and `0` at pos 2 giving `09=?` at the final `s` of *Brandlers*; `55195` has `5` at pos 1 breaking *Aussichten* to `ausewchten` and `1` at pos 2 giving `19=s` in *Brandlers*).
  3. Scoring all `C(27, 2) = 351` pair removals in Block 3 under `de-modern.o4.ns.npy` selects `(50, 55)` (equivalently `(50, 54)`) uniquely at the top (`-2.4121` vs `-2.4568` for `(49, 55)` on 90-cell German 4-grams), yielding 1 fewer broken word (*Aussichten* stays whole, while *Brandlers* already has a `f`/`b` slip in `frandler?`). Dropping 2 groups restores exact raw length `820`, ending in `10000` (4 trailing fill zeros -> exact `816` payload digits matching `e = 816`).
  4. Neither removal changes the opening row `prod.dwmidereiat?l.`, because row 0 draws the top digit of every column; as shown below, those opening slips are flat-top `3`/`5` misreadings on `M316-042-0247.jpg` in the Russian continuation prefix `Prod. dwa dewjat nol.`.

## Independent cell confirmations for `SWET-Latin`

In `targets/swet1921_latin/NOTES.md`, cells `62=fi` and `93=x` were left unassigned in `extended_key.tsv` solely because each had only **one** witness inside that folder. Catalogue `#12679` supplies an independent second witness for both, plus confirmations of three cells in `extended_key.tsv`:

| Pair | Value | Position in `#12679` | Context (`90-cell` / `92-cell`) | Status |
|---|---|---|---|---|
| `62` | **`fi`** | `p[101]` (`bg[109]=6[8]296[4]`, `bg[10]=50462[4]`) | `das of[62]zioese wolfftelegraphenbuero` (*offizioese*) | **Independent 2nd witness** (not yet in `extended_key.tsv`) |
| `93` | **`x`** | `p[318]` (`bg[156]=93978[2]`, `bg[106]=67437[3]`) | `wan feli[93] koenen abreisen` (*Felix*) | **Independent 2nd witness** (not yet in `extended_key.tsv`) |
| `27` | **`ph`** | `p[303]`, `p[392]` | `teigra[27]ische`, `teigra[27]isch` (*telegraphische*, *telegraphisch*) | Confirms `extended_key.tsv` (×2) |
| `30` | **`im`** | `p[160]` | `besch[30]pft` (*beschimpft*) | Confirms `extended_key.tsv` |
| `75` | **`su`** | `p[293]` | `freilas[75]ng` (*Freilassung*) | Confirms `extended_key.tsv` |

Note: `p[156] = 98` (`y` in `extended_key.tsv`) appears in `gesin[98]l` (*Gesindel*), where `bg[40] = 08632` is a blotted `06632` (`96 = de`) on the film; it is **not** counted as a genuine witness for `98 = y`.

## Tests

- `python replay.py <path/to/cyphersolver_repo>` verifies `pool.tsv` agreement, indicator decoding, Block 3 surplus checks, exact 408-pair decryption under frozen 80-cell (`decryption.txt`), extended 90-cell, and confirmed 92-cell tables, and exact `de-modern.o4.ns.npy` scores, exiting with status `0`.
- `python control.py <path/to/cyphersolver_repo>` (`control_results.json`) tests the **strictly frozen 80-cell table** (`targets/swet1921_latin/key.tsv`) against frozen external `lang/cache/de-modern.o4.ns.npy` (`-2.244821` observed):
  - **5,000 random `w = 23` column orders:** `0 / 5,000` (mean `-4.496521`, std `0.182559`, max `-3.788001`, **`z = +12.33`**).
  - **5,000 digit-shuffled ciphertexts under Order `059`:** `0 / 5,000` (mean `-4.500954`, std `0.185578`, max `-3.746617`, **`z = +12.16`**).
  - **5,000 length-preserving key-table redeals (frozen 80-cell):** `0 / 5,000` (mean `-5.496168`, std `0.271608`, max `-4.595351`, **`z = +11.97`**).
  - **20 search-matched SA refits (`48 × 25,000` steps each on shuffled CTs):** `0 / 20` (mean `-3.226942`, std `0.035496`, max `-3.138697`, **`z = +27.67`**).

## Transcription doubts

The published `ww1ciphers.com` transcription is kept **verbatim** in `transcription.txt` (`corrections: 0`, stripping only the webpage footnote superscript `1` on `100001` and keeping the five bracketed `[8]` readings as published) so replay and word counts are strictly reproducible against `ww1ciphers.com`. Visual inspection of the NARA microfilm `M316-042-0247.jpg` (fair/ink-heavy typewriter print with flat-top `3` glyphs closely resembling `5`) clarifies nearly all remaining damaged words:

- **Flat-top `3` vs `5` on `M316-042-0247.jpg`:** Five `5`s in `ww1ciphers.com` print as flat-top `3` on the film (compare adjacent `5` vs `3` in line 9 group 4 `53965` and line 10 group 4 `84365`):
  - `bg[108] = 55965` -> film `53965` (`p[009]: 59=re -> 39=w` in *dewjat*).
  - `bg[122] = 84565` -> film `84365` (`p[013]: 57=? -> 37=no` in *nol*).
  - `bg[034] = 59145` -> film `39145` (`p[201]: 52=i -> 32=le` in *Zentrale*).
  - `bg[021] = 76534` -> film `76334` (`p[300]: 52=i -> 32=le` in *telegraphische*).
  - `bg[015] = 46525` -> film `46523` (`p[389]: 52=i -> 32=le` in *telegraphisch*).
- **Five bracketed `[8]` overstrikes/blots in `ww1ciphers.com`:**
  - `456[8]5`, `[8]8896`, `4610[8]`: `8` gives clean German (*dringend*, *ihren*, *Brandlers* `n`).
  - `6[8]296` (`bg[109]`, line 9 group 5): blotted `3`/`8` overstrike; `3` gives `43=a` (*grausamen* instead of `grausonmen`).
  - `996[8]8` (`bg[90]`, line 7 group 13): blotted `2`/`8` overstrike; `2` gives `24=r` (*der* instead of `detu`).
- **Additional film blots/slips:**
  - `08632` (`bg[40]`, line 4 group 1): heavily inked `6`/`8` (`06632` gives `96=de` in *Gesindel* instead of `gesinyl`).
  - `50095 55195` (`body[49..50]`, line 4): near-duplicate correction pair for `50195` immediately after counter `00050`.
  - First running counter after 25 groups prints `00050` on the film (slip for `00025`).

## Remaining gaps

- 12 of 84 words on the two copies together; five of them (*offizioese, beschimpft, Freilassung, telegraphische, telegraphisch*) lack only a value that the 80-value table does not have, and *Felix* the same - blocker: workable; the rest have a wrong or missing letter in both copies.
- On the American copy alone: 19 of 84 words under the frozen 80-cell table (`17/84` under 90-cell `extended_key.tsv`; `15/84` with newly confirmed `62=fi`, `93=x`) — blocker: workable (five flat-top `3`/`5` readings and three blotted digits are already visible on `M316-042-0247.jpg`, and a Polish CAW-WBH 660/663 sibling copy could resolve the remaining encoding slips).

## Escalation

- [x] siblings: directly linked to `targets/swet1921_latin` dispatches `289` (`M316-042-0245`) and `290` (`M316-042-0248`) as Funkspruch Nr. 291 ("Continuation of 290").
- [x] known keys: Russian SWET Order `059` (`targets/swet1921/pool.tsv`) matched and applied for the first time to `SWET-Latin` (`targets/swet1921_latin/key.tsv` and `extended_key.tsv`).
- [x] prior art: listed as undeciphered in the WWI Cipher Repository (`catalogue 12679`), zero GitHub issues/PRs.
- [x] film check: inspected NARA `M316-042-0247.jpg` (confirming header `FUNKSPRUCH NUMMER 291 VOM 23 APRIL 1921`, clear closing, Block 3 duplicates, and flat-top `3`/`5` glyphs).

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's German reading of no. 291 was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9413, on 27 December 2026 (site commit f17e5c9eb, 27 Dec 2026 09:30 UTC, as he gives it), before our pull request 4485, opened 27 Dec 2026 19:47 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).

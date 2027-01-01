# rauchhaupt1580: Wolff von Rauchhaupt to Elector August of Saxony, c. 1580 (catalogue #4590)

Status: read in part (strict word count: 68 of 73 cipher words verbatim from the key without emendation, `read_share = 0.9315`, 5 words with single/double-letter scribal slips counted as holes; 100% of fol. 61r transcribed and decoded; verso fol. 61v is blank).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Document & Provenance

- **Archive & shelfmark:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv)`, `Loc. 8485/4`, fol. 61r (microfilm Aufnahme 1658, frame `0073` right; verso fol. 61v on Aufnahme 1659, frame `0074` left, is blank).
- **Previously unidentified:** Catalogued in `Loc. 8485/4` as undated (*ohne Datum*) and anonymous (catalogue #4590: *"writer, addressee, date and whether the text was actually sent are unknown"*).
- **Identification from deciphered text:**
  - **Sender:** **Wolff [von] Rauchhaupt** (signed `Wolff Rauc[hh]euptt` on line 19), lessee of the Electoral Saxon alum works (*Alaunwerk Schwemsal / Bad Düben*) from 1 January 1580 (contributor's identification; no source cited, not checked in review).
  - **Recipient:** **Elector August of Saxony** (addressed three times as *ewre churfürstliche gnaden*).
  - **Date:** **c. 1580** (contributor's estimate, resting on the unsourced lease date; around the period when Rauchhaupt took over the Schwemsal alum lease on 1 January 1580).
- **Image URLs & conditions of use:** Publicly served by Sächsisches Staatsarchiv (`archiv.sachsen.de`) for research and publication; no images are committed to git:
  - `https://www.archiv.sachsen.de/digitalisate/7cd9a362-53de-469a-ba4f-b1122a9f93aa/fullsize/0073.jpg` (fol. 61r, full 19-line ciphertext)
  - `https://www.archiv.sachsen.de/digitalisate/7cd9a362-53de-469a-ba4f-b1122a9f93aa/fullsize/0074.jpg` (fol. 61v, blank verso)
- **100% page coverage:** All 19 lines of fol. 61r are transcribed in full (73 cipher words plus 1 author-cancelled word on line 13); fol. 61v is completely blank. Zero `not-attempted` gaps remain.

## Cipher System & Key Recovery

- **System:** Pure monoalphabetic 8×3 geometric Pigpen substitution (no homophones, no nulls, no nomenclator), with explicit diagonal slashes (`/`) separating words.
- **Regular 8×3 alphabetical grid:** Eight open-sided geometric shapes (`BR = ┘`, `U = ⊔`, `BL = └`, `C = ⊏`, `TL = ┌`, `A = ⊓`, `TR = ┐`, `E = ⊐`), each inflected with `0`, `1`, or `2` interior dots, map strictly alphabetically to the 24-letter German alphabet:
  - **0 dots:** `BR0=a`, `U0=b`, `BL0=c`, `C0=d`, `TL0=e`, `A0=f`, `TR0=g`, `E0=h`
  - **1 dot:** `BR1=i`, `U1=k`, `BL1=l`, `C1=m`, `TL1=n`, `A1=o`, `TR1=p`, (`E1=q`, unattested on fol. 61r)
  - **2 dots:** `BR2=r`, `U2=s`, `BL2=t`, `C2=u`, `TL2=w`, (`A2=v/x`, unattested on fol. 61r), `TR2=y`, `E2=z`
- **Ciphertext-only recovery:** Recovered purely from the ciphertext of fol. 61r with no external key or crib (the comparison table in `Loc. 08236/10 fol. 103r` is an unrelated French tabula recta and was not used to solve this leaf). A `de-1500s` 4-gram simulated-annealing pass immediately recovered the core mapping (`wie ewre churfurstliche gnaden ...`), revealing the exact +8 alphabetical step per dot count across all eight shapes; re-examining the high-resolution crops resolved every remaining dot count (`U1=k` vs `U2=s`, `BL1=l` vs `BL2=t`, `BR2=r` vs `E2=z`).
- **Measured counts:** `docs/_check_profile.py --measure targets/rauchhaupt1580/transcription_1580.txt` and `decode.py` both measure **383 tokens, 22 distinct glyphs, IoC = 0.0805** across **19 lines and 73 cipher words** (0 unmapped tokens, 0 unused rows in `key.tsv`).
- **Strict read share:** Entire leaf is enciphered (no clear text). Counting every word with any scribal slip as a hole: **68 of 73 cipher words verbatim sure (`read_share = 0.9315`, 5 holes)** → `read in part` (strictly under the 0.95 bar).

## Historical Content

Wolff von Rauchhaupt writes secretly to Elector August of Saxony recalling a recent conversation about whether the Elector could contract/buy up (*besprechen*) all the alum (*Alaun*) produced in Bohemia (*im Landz Behem*) and in Electoral Saxony (*in diesen Landen*). Rauchhaupt endorses the scheme as a very good plan (*eynen gar guten Anschlags*): if carried out, merchants (*Kauffleute*) could obtain no more alum unless they imported it from the Netherlands (*Niederlande*), forcing the trading houses (*Handlunge*) to buy their alum from the Elector and enabling him to raise the price (*gesteigert werden*).

## Transcription doubts

- TL0 in W39 (`L10`, `U1 A1 TL0 BL2 TL0 TL1`) - read: `TL0` (`e`, yielding `koeten` for *ko[n]ten*); checked: image, decode; the 3rd glyph clearly lacks an interior dot (`┌` rather than `┌.`), so the word is counted as a hole (`ko[n]ten`).
- W41 (`L10`, `U1 BR0 C2 A0 A0 TL0 C2 BL2 TL0`) - read: `kauffeute` (9 glyphs, missing `BL1` = `l` for *Kauff[l]eute*); checked: image, decode; all 9 glyphs are sharp with no `l` between `ff` and `e`, an encipherer omission counted as a hole (`kauff[l]eute`).
- W51-W52 crossed-out word (`L13`, between `dem` and `nieder`) - read: `[crossed-out]`; checked: image, decode; struck through by the scribe with two heavy horizontal bars; the sentence reads without it (`aus dem Niederlande`), so it is excluded from the 73-word count.
- TL0 in W60 (`L15`, `TL0 A1 BL1`) - read: `TL0` (`e`, yielding `eol` for *[w]ol*); checked: image, decode; the 1st glyph shows no dots (`┌` rather than `┌:`), an encipherer slip counted as a hole (`[w]ol`).
- TL0 in W71 (`L18`, `TL2 TL0 BR2 C0 TL0 TL1`) - read: `TL0` (`e`, `werden`), changed from `TL1` on 27 Dec 2026; checked: image, decode, transcription; frame 0073 enlarged (Brice Dudout, with AI agents): between the 2nd and the 3rd sign there are two dots in all, one above the other, and the `BR2` of *r* needs both. The transcription had counted one of them for the 2nd sign as well. The word is read; it was a hole (`w[e]rden`).
- TR0 TR0 in W73 (`L19`, `BR2 BR0 C2 BL0 TR0 TR0 TL0 C2 TR1 BL2 BL2`) - read: `TR0 TR0` (`gg`, yielding `raucggeuptt` for *Rauc[hh]euptt*); checked: image, decode; glyphs 5 and 6 clearly lack bottom bars (`┐ ┐` instead of `⊐ ⊐`), an encipherer slip in the signature counted as a hole (`Rauc[hh]euptt`).

- U2 in `wegs` (`L3`, 4th sign) - read: `U2` (`s`, `wegs`, as transcribed); checked: image, decode, transcription; Brice Dudout's blind transcription (issue #2523, 16 Dec 2026) sees U1 = k ("wegk", one centred dot); the Dresden scan was not reachable here, so the reading stays `wegs` and the doubt stays open; outside the counted holes.
- C0 in `landz` (`L5`, 4th sign) - read: `C0` (`d`, `landz`, as transcribed); checked: image, decode, transcription; Brice Dudout's blind transcription (issue #2523) sees BL2 = t ("lantz", no top bar); not re-checked on the scan here (not reachable), so the doubt stays open; outside the counted holes.
- BR0 in `nieder` (`L13`, 2nd sign) - read: `BR0` (`a`, `naeder` as written), changed from `BR1` on 27 Dec 2026; checked: image, decode, transcription; frame 0073 enlarged: no dot of the writer's size or darkness in or near the sign. First seen in Brice Dudout's blind transcription (issue #2523) and looked at again by his agents, so this is not an independent second look. Counted as a hole (`n[i]eder`).

Verification by Brice Dudout (issue #2523, 16 Dec 2026, with AI agents): lines 1-6 and 13 transcribed blind from
the scan with the key read first: 139/143 signs and 26/29 words agree, no key value changed. The three sign-level
differences are the last three doubts above, all outside the counted holes. He also notes that the h sign (E0) often
shows two faint marks inside and differs from z (E2) only by how dark they are.

## Remaining gaps

- Five words with the writer's slips (`ko[n]ten` L10, `kauff[l]eute` L10, `n[i]eder` L13, `[w]ol` L15, `Rauc[hh]euptt` L19) - blocker: illegible; per the contributor the signs are clear on the scan and the writer drew a wrong dot count, a missing bar or left out a sign; there is no second copy, so the intended sign cannot be shown, and the rebuilt key does not qualify for the one-digit rule (README Conventions), so all five stay holes.
- One word cancelled by the writer on L13 between `dem` and `nieder` - blocker: illegible; struck through with two heavy bars; outside the 73-word count.

## Escalation

- [x] siblings: the contributor checked fol. 61v (blank) and the neighbouring frames; the vetting of 7 Dec 2026 notes that frame 0074 also shows a separate leaf with an alphabet, which was not compared with this key in the review (see Review below).
- [n/a] clear-pages: the leaf has no clear text and no clear copy is known; a search of Loc. 8485/4 and the Schwemsal files for a fair copy or a reply is open, not blocking.
- [x] known-keys: the Dresden comparison table Loc. 08236/10 fol. 103r (in the catalogue entry) was looked at by the contributor and does not fit; the key here was recovered without it.
- [n/a] print: no edition of the letter is known; the vetting (7 Dec 2026) found none; the Rous article (NASG) gives register references only.
- [x] key-rebuild: the 8x3 grid is complete for every sign that occurs (22 of 24 cells; E1 = q and A2 = x unattested).
- [x] retry: the five slip words were rechecked against the scan by the contributor; each departs from the key by one sign, so no key change reads them.

## Review (maintainer round 23, 8 Dec 2026)

- From PR #1492 by minimumnz (contributor model: Gemini). The key applied to `transcription_1580.txt` by an independent
  script reproduces `decryption_1580.txt` line for line (383 signs, 22 types; `--measure` 383 tokens, IoC 0.0801).
  The 8x3 grid is the 24-letter German alphabet in order (a-h, i-q, r-z), which no free fit would produce by chance.
- Holes recounted: 5 of 73 cipher words (0.9315), under the bar; the crossed-out word is outside the count. Class
  read in part, every gap a writer's slip with no second copy.
- **Not checked here:** the Dresden scans (`archiv.sachsen.de`) were refused by this session's network, so no sign was
  checked on the image by the reviewer; the transcription doubts are the contributor's. The identification of
  Wolff von Rauchhaupt as lessee of the Schwemsal alum works from 1 January 1580, and so the date c. 1580 and the
  recipient Elector August, comes from the contributor with no source cited; a web search on 8 Dec 2026 found no
  source naming Rauchhaupt at Schwemsal. The signature (`Wolff Rauc[hh]euptt`) and the address *ewre churfürstliche
  gnaden* are in the decryption; the rest is background not checked.
- The vetting (7 Dec 2026) says frame 0074 shows a separate leaf with an alphabet. If it is this Pigpen grid, the key
  was held in the volume; the method stays ciphertext-only because the contributor recovered it without that leaf,
  but `prior_solution` would then need a line. Not checked (scan not reachable).

## Two signs corrected, 27 Dec 2026

By Brice Dudout, with AI agents, on frame 0073 (SHA-256 `3615916c291dbac153161b85df5ed97a7fc2636f579ebb59fc6afab36bcf0eb4`).
The rule was written before the signs were enlarged: a hole closes only if the image shows that a dot was missed or counted
wrongly and the unchanged key then spells the word; the sense is never a reason; a missing dot in *nieder* counts against the total.

- L18, 2nd sign of W71: `TL1` to `TL0`. The key gives *werden*. One hole less.
- L13, 2nd sign of W52: `BR1` to `BR0`. The key gives *naeder*. One hole more.
- The other four slips (W39, W41, W60, W73) were enlarged too and are on the leaf as transcribed.

The count stays **68 of 73 (0.9315)**, with other words in it; 95 % needs 70. No key value changed. The statistical validation in
`profile.json` was made before these two signs were changed and was not run again. No person has checked the two signs.

# rauchhaupt1580: Wolff von Rauchhaupt to Elector August of Saxony, c. 1580 (catalogue #4590)

Status: read in part (strict word count: 68 of 73 cipher words verbatim from the key without emendation, `read_share = 0.9315`, 5 words with single/double-letter scribal slips counted as holes; 100% of fol. 61r transcribed and decoded; verso fol. 61v is blank).

## Document & Provenance

- **Archive & shelfmark:** Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, `10024 Geheimer Rat (Geheimes Archiv)`, `Loc. 8485/4`, fol. 61r (microfilm Aufnahme 1658, frame `0073` right; verso fol. 61v on Aufnahme 1659, frame `0074` left, is blank).
- **Previously unidentified:** Catalogued in `Loc. 8485/4` as undated (*ohne Datum*) and anonymous (catalogue #4590: *"writer, addressee, date and whether the text was actually sent are unknown"*).
- **Identification from deciphered text:**
  - **Sender:** **Wolff [von] Rauchhaupt** (signed `Wolff Rauc[hh]euptt` on line 19), lessee of the Electoral Saxon alum works (*Alaunwerk Schwemsal / Bad Düben*) from 1 January 1580.
  - **Recipient:** **Elector August of Saxony** (addressed three times as *ewre churfürstliche gnaden*).
  - **Date:** **c. 1580** (around the period when Rauchhaupt took over the Schwemsal alum lease on 1 January 1580).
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
- **Measured counts:** `docs/_check_profile.py --measure targets/rauchhaupt1580/transcription_1580.txt` and `decode.py` both measure **383 tokens, 22 distinct glyphs, IoC = 0.0801** across **19 lines and 73 cipher words** (0 unmapped tokens, 0 unused rows in `key.tsv`).
- **Strict read share:** Entire leaf is enciphered (no clear text). Counting every word with any scribal slip as a hole: **68 of 73 cipher words verbatim sure (`read_share = 0.9315`, 5 holes)** → `read in part` (strictly under the 0.95 bar).

## Historical Content

Wolff von Rauchhaupt writes secretly to Elector August of Saxony recalling a recent conversation about whether the Elector could contract/buy up (*besprechen*) all the alum (*Alaun*) produced in Bohemia (*im Landz Behem*) and in Electoral Saxony (*in diesen Landen*). Rauchhaupt endorses the scheme as a very good plan (*eynen gar guten Anschlags*): if carried out, merchants (*Kauffleute*) could obtain no more alum unless they imported it from the Netherlands (*Niederlande*), forcing the trading houses (*Handlunge*) to buy their alum from the Elector and enabling him to raise the price (*gesteigert werden*).

## Transcription doubts

- TL0 in W39 (`L10`, `U1 A1 TL0 BL2 TL0 TL1`) - read: `TL0` (`e`, yielding `koeten` for *ko[n]ten*); checked: image, decode; the 3rd glyph clearly lacks an interior dot (`┌` rather than `┌.`), so the word is counted as a hole (`ko[n]ten`).
- W41 (`L10`, `U1 BR0 C2 A0 A0 TL0 C2 BL2 TL0`) - read: `kauffeute` (9 glyphs, missing `BL1` = `l` for *Kauff[l]eute*); checked: image, decode; all 9 glyphs are sharp with no `l` between `ff` and `e`, an encipherer omission counted as a hole (`kauff[l]eute`).
- W51-W52 crossed-out word (`L13`, between `dem` and `nieder`) - read: `[crossed-out]`; checked: image; struck through by the scribe with two heavy horizontal bars, excluded from the 73-word count.
- TL0 in W60 (`L15`, `TL0 A1 BL1`) - read: `TL0` (`e`, yielding `eol` for *[w]ol*); checked: image, decode; the 1st glyph shows no dots (`┌` rather than `┌:`), an encipherer slip counted as a hole (`[w]ol`).
- TL1 in W71 (`L18`, `TL2 TL1 BR2 C0 TL0 TL1`) - read: `TL1` (`n`, yielding `wnrden` for *w[e]rden*); checked: image, decode; a distinct dot sits inside the 2nd glyph (`┌.`), counted as a hole (`w[e]rden`).
- TR0 TR0 in W73 (`L19`, `BR2 BR0 C2 BL0 TR0 TR0 TL0 C2 TR1 BL2 BL2`) - read: `TR0 TR0` (`gg`, yielding `raucggeuptt` for *Rauc[hh]euptt*); checked: image, decode; glyphs 5 and 6 clearly lack bottom bars (`┐ ┐` instead of `⊐ ⊐`), an encipherer slip in the signature counted as a hole (`Rauc[hh]euptt`).

## Remaining gaps

- Five words with scribal slips (`ko[n]ten`, `kauff[l]eute`, `[w]ol`, `w[e]rden`, `Rauc[hh]euptt`): blocker `illegible` (scribal dot/bar omissions in the autograph ciphertext; literal decode departs by 1–2 letters in each word, so all five stay holes under the strict count).
- One author-cancelled word on line 13 between `dem` and `nieder`: blocker `illegible` (heavily crossed out with horizontal ink strokes).

## Escalation

- Human palaeographic spot-check of the five slip words (`L10 W39`, `L10 W41`, `L15 W60`, `L18 W71`, `L19 W73`) and `E2` (`z` in `landz`, `L05 W19`) against the Dresden full-size scan `0073.jpg`.
- Search Sächsisches Staatsarchiv Dresden (`Loc. 8485/4` and Schwemsal alum-works files, c. 1579–1582) for a clear fair copy or Elector August's reply to Wolff von Rauchhaupt.

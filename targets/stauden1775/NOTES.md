# Abraham von Stauden to the Kanslipresident — Meknès, 18 July 1775 (`R0003619`)

Status: read from the decipherment of the time (278 of 278 cipher words). Written up 22 Dec 2026 (docs/stauden1775.html).

## Document and archival source

- **Archive:** Stockholm, Riksarkivet, *Diplomatica Maroccana, Svenska beskickningars skrivelser till Kungl. Maj:t och kanslipresidenten*, `SE/RA/2112/I/I` (`R0003619`, *Överstelöjtnanten Abraham von Stauden 1772–1775*), Public Domain Mark 1.0 (`https://lbiiif.riksarkivet.se/arkis!R0003619/manifest`, 103 images).
- **Cipher dispatch:** images `00076–00079` (four cipher blocks `B1–B4` across 6 half-pages: `00076_L`, `00076_R`, `00077_R`, `00078_L`, `00078_R`, `00079_L`; 48 cipher rows, **809 three-digit code groups**, **223 distinct codes** in `105–674`). Dated *"Mequinez den 18 Julii 1775"* and signed *"Abr. von Stauden"* (verified on `00079`).
- **Full-volume audit (22 Dec 2026):** All 103 images of `R0003619` were tiled into four 26-up contact sheets and visually inspected; images `00076–00079` are the only enciphered pages in the volume (no unglossed cipher dispatches exist in `R0003619`).

## Cipher system and relationship to `wulf1765`

Stauden's 1775 cipher is a **distinct Gustavian 3-digit comma-separated Swedish homophonic letter + syllable + short-word nomenclator** (`105–674`), unrelated to the unspaced 3-digit consular code shared by P. C. Wulf and J. M. Wenström (`targets/wulf1765/`, `R0003632–3633`) or J. A. Molinari's French Tunis cipher (`targets/molinari1765/`, `R0003585`).

- **Exact 18-code anchor block (`B2`, `00076_R r4–5`):** `406(be) 336(mäl) 454(te) 210(p) 218(a) 422(s) 422(s) 355(to) 207(pp) 218(a) 565(r) 340(s) 508(för) 291(lo) 309(ra) 517(n) 512(d) 627(e)` -> *bemälte Pass-Toppars förlorande*.
- **Interlinear gloss offset:** The 1775 Stockholm clerk wrote the Swedish decipherment denser than Stauden's widely spaced cipher rows, so the gloss for `B1` (`00076_L r1–10` + `00076_R r1–3`) fits above `00076_L r1–10`, and the gloss for `B4` (`00077_R r1–2` + `00078_L/R` + `00079_L r1–6`) finishes at `00079_L r1` (*Kongl. Maj:t*).
- **Key recovery and disjoint held-out check (`verify_replay.py`):**
  - Banded Soft Forward-Backward Semi-Markov EM trained strictly on `B1 + B2 + B4` (`key_stauden1775_train.tsv`, 214 entries, zero contact with `B3`) decodes held-out `B3` (66 tokens) at **86.4% coverage**, **SequenceMatcher `0.7547`** vs. 200 shuffled-key controls (mean `0.1869`, best `0.3163`, **`z = +11.55`**, `0/200`).
  - Full-letter EM (`key_stauden1775.tsv`, 223 codes) fits all four blocks cleanly: `B1 SM=0.8962`, `B2 SM=0.9474`, `B3 SM=0.9170`, `B4 SM=0.9089`.
- **Transparency:** Because the 1775 Stockholm interlinear decipherment covers all four cipher blocks, `first_break` is set to `false` and `plaintext.location` is `["interlinear"]`. All visual transcriptions were performed by AI sessions (no human palaeographic review yet); `reading_review` is omitted for maintainer review.

## Transcription doubts

All visual readings were performed by two independent AI sessions (`A` and `B`, adjudicated to `D`) from Riksarkivet `R0003619` scans (no human eye-check yet):

- `00076_R` row 8 (19 groups vs. 18 in Reader B) - read: 19 groups (Reader A and adjudicated D); checked: image, decode, transcription; two AI readers; Reader B skipped one token in the 19-group line.
- `00078_L` row 3, group 2 (`505` vs. `506`) - read: `506` (*med*); checked: image, decode, transcription (two AI readers); remaining 807/809 groups (99.75%) agreed identically between both AI readers.
- `00079` closing clear postscript (`⟨...⟩` in `reading.md`) - read: AI vision transcription from 4870 px scan `R0003619_00079.jpg`; checked: image, decode, transcription; clear text, so the key does not bear on it.

## Remaining gaps

- Singleton / low-confidence codes among the 223 distinct 3-digit codes in `key_stauden1775.tsv` (~134 codes appearing only once in `00076–00079`, plus uncertain null boundaries among rare `105–199` codes) - blocker: no-key-material; full 103-image audit of `R0003619` confirmed `00076–00079` are the only cipher pages in this volume, and no archival key sheet has been located yet.

## Escalation

- [x] siblings: inspected all 103 images of `R0003619` via four contact sheets (22 Dec 2026); confirmed `00076–00079` are the only cipher pages in `SE/RA/2112/I/I`. Compared against `targets/wulf1765/` (`R0003632–3633`) and `targets/molinari1765/` (`R0003585`) and confirmed Stauden 1775 uses a separate 3-digit Gustavian table.
- [x] clear-pages: contemporary 1775 Stockholm interlinear decipherment covers 100% of all four cipher blocks (`278/278` words read in `reading.md`).
- [x] known-keys: the tables of `wulf1765` and `molinari1765` compared; different systems. Lead 2366 supposed one code for all three; it is not.
- [x] print: web search of 22 Dec 2026 for von Stauden's embassy: no edition of the letter found.
- [x] key-rebuild: 223 codes; `verify_replay.py` rerun 22 Dec 2026, output unchanged.
- [x] retry: not needed, no word is unread.
- [ ] archival-key: original 1774–1775 Stauden cipher table not yet searched in Riksarkivet *Chifferklaver* or *Kanslipresidentens arkiv*.
- [ ] human-palaeography: no human eye-check yet of the AI-adjudicated transcription (`807/809` dual-AI agreement).

## 22 Dec 2026: write-up

Image 00076 was opened by an AI agent for the page. The clear text around the cipher passages of 00076 right, not in `reading.md`, reads:
*understållandes Eder Excellences ompröfvande, om icke, i anseende till [bemälte Pass-Toppars förlorande,] Consulerne på Barbariska kusten
anbefallas, att granneliga tillse och förekomma Creutzarne där de residera, att ingen af dem [utlöper på kreutzning ...]*. So the passage B3 is
a proposal: the consuls on the Barbary coast should see that no corsair puts to sea without the consul's certificate and the pass top.

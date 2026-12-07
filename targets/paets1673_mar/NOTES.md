# paets1673_mar: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 1 March 1673 (catalogue 4333)

**Status:** Read in part — 46 of 50 cipher words (`0.920`, just under the 0.95 bar) decoded on scan `0035R` using Paets's recovered Alphabet 2 (`33=a..55=z`) and independently blind-verified by a separate OpenAI Codex session (`VERIFY.md`). Only 4 holes remain: one omitted letter (`40,37,49,50` *h[a]est*) and three occurrences of two unglossed 3-digit nomenclator codes (`[390]` once, `[396]` twice).

## Document & Provenance

- **Sender:** Adriaan Paets (Dutch extraordinary ambassador in Madrid)
- **Recipient:** Grand Pensionary Gaspar Fagel (The Hague)
- **Date & Place:** Madrid, 1 March 1673 (docketed on scan `0043`)
- **Archive:** Nationaal Archief (The Hague), *Raadpensionaris Fagel*, `NL-HaNA 3.01.18 inv. 385`, scans `0033–0038` (this reading covers all 32 unglossed numeric cipher runs on scan `0035` right)
  - Viewer (scan 0035): <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0035>
  - No archive images are committed; linked only.

## Cipher System & Key

Uses **Alphabet 2 (`33=a..55=z`)** of Adriaan Paets's 1673 Madrid–The Hague numeric cipher (recovered in sibling target `targets/paets1673_feb/`, catalogue `#4332`) plus the three contemporarily glossed 3-digit nomenclator codes from `inv. 385` scan `0027L` (`137` = *de Coninginne Regente*, `194` = *den Keyser*, `255` = *Haer Ho: Mo:*).

## Prior-Print Check

Web searches for Adriaan Paets's 1 March 1673 despatch to Fagel returned no published edition or deciphered transcript.

## Historical Significance

One month after Queen Regent Mariana's guarded 2 February 1673 reply (`#4332`), Paets prepares for the possibility that Spain will finally join the anti-French coalition alongside Emperor Leopold I. He warns Grand Pensionary Fagel of a **critical legal loophole in his own diplomatic instructions (article 7)**: they cross-reference the 22 February 1672 Dutch–Spanish convention, which Paets points out only regulates how to negotiate peace with the common enemy (*medium dissolvendae societatis*) rather than concrete military obligations during the war (*conditiones praestandas in ipsa societate*). Paets urges Fagel to instruct him on minimum floor commitments (*dat het niet geoorloft zy minder te doen als bedongen is, maer wel daerboven*) before drafting a full war treaty with Spain—foreshadowing the Treaty of The Hague of 30 August 1673 that formally brought Spain into the Franco-Dutch War.

## Transcription doubts

- `35R-08`: `49,45,45,40,37,49,50` decodes literally to `soohest` (encipherer omitted `33` = `a` in *soo h[a]est*); marked `[a]` and counted as a hole.
- `35R-18`: clear article before `22` is faint (`[den?]`); the enciphered month `februarius` (`38,37,34,48,51,33,48,41,51,49`) is unambiguous.

## Remaining gaps

- **Two unglossed 3-digit nomenclator codes:** `[390]` (contextually *tractaet* / treaty) and `[396]` (contextually *oorlog* / *wapenen*), 3 occurrences total; kept as `[NNN]` holes pending a surviving Paets codebook or glossed witness.
- **Other pages of the 1 March 1673 letter (`scans 0033–0034`, `0035L`, `0036–0038`)**: not yet transcribed in this PR.
- **Human paleographic check:** Both transcription passes were performed by AI sessions on 2000 px Nationaal Archief IIIF scans; no human paleographer has yet checked the 317 tokens.

## Escalation

- Locate Paets's 1673 codebook in Nationaal Archief `1.10.29` / `3.01.18` (or a glossed sibling letter in `inv. 385`) to confirm `[390]` and `[396]`.
- Apply `key.tsv` (Alphabets 1–3) to the remaining pages of `#4333` (`0035L`, `0036–0038`) and to the rest of the Paets–Fagel 1673–1675 series (`#4334`–`#4341`).

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an OpenAI Codex session (`VERIFY.md`).

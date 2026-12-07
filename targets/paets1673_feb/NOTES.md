# paets1673_feb: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 1–2 February 1673 (catalogue 4332)

**Status:** Read in part — all alphabetic cipher words across scans `0029R–0031R` decrypted via recovered 3-alphabet numeric key (`key.tsv`) and independently blind-verified by a separate OpenAI Codex session (`VERIFY.md`). Twelve unglossed 3-digit nomenclator codes (`[136]`, `[209]`, `[254]`, `[307]`, `[308]`, `[322]`, `[323]`, `[371]`, `[390]`, `[394]`, `[396]`, `[404]`) remain unverified by a contemporary key or gloss and are kept as `[NNN]` holes in the reading.

## Document & Provenance

- **Sender:** Adriaan Paets (Dutch extraordinary ambassador in Madrid)
- **Recipient:** Grand Pensionary Gaspar Fagel (The Hague)
- **Date & Place:** Madrid, 1 February 1673 (main despatch) and 2 February 1673 (postscript quoting Queen Regent Mariana's formal reply)
- **Archive:** Nationaal Archief (The Hague), *Raadpensionaris Fagel*, `NL-HaNA 3.01.18 inv. 385`, scans `0027–0031` (this reading covers the unglossed numeric cipher runs on scans `0029R`, `0030L`, `0030R`, `0031L`, `0031R`)
  - Viewer (scan 0029): <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0029>
  - Viewer (scan 0030): <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0030>
  - Viewer (scan 0031): <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0031>
  - No archive images are committed; linked only.

## Cipher System & Key Recovery

Paets's 1673 Madrid–The Hague numeric cipher uses **three distinct monoalphabetic letter ranges** (switched by section/page, without mixing homophones inside a section) plus a 3-digit nomenclator:
- **Alphabet 1 (`10–32`)**: shifted 23-letter alphabet (`32=a, 10=b, 11=c, ..., 31=z`), used on scan `0029L` (*Paris*, *abandonneren*, *sinceerlyck*, *dieper*, *engageren*, *flaeuheyd*).
- **Alphabet 2 (`33–55`)**: forward 23-letter alphabet (`33=a, 34=b, ..., 55=z`), used on scans `0029R–0030L` (and in Paets's 1 March 1673 despatch, catalogue `#4333`).
- **Alphabet 3 (`56–77`)**: **reversed** 22-letter alphabet (`77=a, 76=b, ..., 56=y`), used on scans `0030R–0031R` (the 2 February 1673 Postscript).
- **Glossed nomenclator anchor:** A duplicate of the closing paragraph on `scan 0027L` carries contemporary interlinear glosses confirming Alphabet 3 (*satisfactoir*, *genoechsaem*, *assistentie*, *rupture*) and three 3-digit nomenclator codes: `137` (*de Coninginne Regente*), `194` (*den Keyser*), and `255` (*Haer Ho: Mo:*).

## Prior-Print Check

Web searches for Adriaan Paets's 1–2 February 1673 despatch to Fagel returned no published edition or deciphered transcript.

## Historical Significance

Written six months after the 1672 *Rampjaar* invasion of the Dutch Republic and immediately after the Dutch–Spanish raid on Charleroi (December 1672), this despatch documents two crucial episodes:
1. **Demolition of Charles II's Aachen-guarantee pretext (`0030L`):** England's ambassador in Madrid protested that Charles II (`[308]`), as guarantor of the 1668 Treaty of Aix-la-Chapelle (*Ace*), had to enforce the treaty for Louis XIV (`[323]`) against Spanish troops entering French territory. Paets countered that the Dutch (`[254]`) were co-guarantors of Aachen and that it was *"the most absurd thing in the world"* for Charles II to interpret the treaty in favor of his wartime partner (*syn compagnon*, *per belli societatem*).
2. **Queen Regent Mariana's secret formal reply of 2 February 1673 (`0030R–0031R`):** Holding back the courier overnight to answer Paets, Spain refuses an open unilateral *rupture* with France while criticizing the Dutch for paying huge subsidies to Emperor Leopold I and Brandenburg (`[209]`) without binding them to an open rupture—yet secretly reveals that Spain has **offered the Emperor that Spanish banners (*bannieren*) will follow his in any encounter, and has already finalized at Vienna (*Wene*) the form for Spain's entry into the Imperial–Brandenburg league**.

## Transcription doubts

- `30L-23`: read `136` in our first pass, `156` in the blind Codex pass (third digit clear `6`, middle digit `3` vs `5`); left unresolved as an unglossed 3-digit code.
- `29R-04`: fourth token of `39,37,46,45,48,50` (*gep[o]rt*) is slightly blotted (`45` vs `41`); marked `[o]`.
- `30L-39`: `51,37,49,35,42,33,49,41,44` literally decodes to `uesclasin` (followed by `39,37` = `ge` at the top of `0030R`), showing two encipherer slips (`49` for `48` *r*) for *verclaringe*.
- `30R-01`: begins with `9` before `69,66,60,77,62,64,62,73,60,77,60,69,73` (`[9]intarpretatie`), likely a null or scribal start-mark + `77` (*a*) for `73` (*e*) in *interpretatie*.
- `31L-22`: `77,61,66,69,61,68,73,62,73,66` literally decodes to `asnisleren` (encipherer slips `66` for `61`, `68` for `60`) for *assisteren*.
- `31L-24`: `76,77,66,66,69,73,62,65` literally decodes to `banniero` (likely slip `65` for `66` *n* or French *bannieres*).

## Remaining gaps

- **12 unglossed 3-digit nomenclator codes** (`[136]/[156]`, `[209]`, `[254]`, `[307]`, `[308]`, `[322]`, `[323]`, `[371]`, `[390]`, `[394]`, `[396]`, `[404]`): strongly constrained by context (see `VERIFY.md`), but not yet attested by a surviving Paets codebook or contemporary gloss.
- **Scans `0027R`, `0028L`, `0028R`, and `0029L`** (opening pages of the 1 February 1673 despatch, using Alphabet 1 `10–32`): not yet transcribed in this PR (reserved for a follow-up pass once `key.tsv` Alphabet 1 is applied).
- **Human paleographic check:** Transcription and blind verification were both performed by AI sessions on 2000 px Nationaal Archief IIIF scans; no human paleographer has yet checked the 114 runs.

## Escalation

- Locate Paets's surviving 1673 Madrid codebook in Nationaal Archief `1.10.29` (Familie Fagel) or `3.01.18` (Raadpensionaris Fagel) cipher inventories, or check glossed sibling letters in `inv. 385` (such as scans `0001–0026`) to verify the 12 unglossed 3-digit nomenclator codes.
- Transcribe and verify scans `0027R–0029L` using Alphabet 1 (`10–32`) in `key.tsv` to complete the entire 1–2 February 1673 despatch.

## Contributor

Transcribed, cracked, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an OpenAI Codex session (`VERIFY.md`).

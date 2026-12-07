# paets1673_mar: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 1 March 1673 (catalogue 4333)

Status: in progress. Scan 0035R decoded with the sibling key (class read in part: 49 of 53 cipher words, 0.925, under the 0.95 bar), second-pass transcription by a separate AI session (`VERIFY.md`). The other pages of the 1 March 1673 letter are not transcribed. Maintainer review 7 Dec 2026: counts and method corrected, see the end of this file.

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

- 33 omitted (35R-08, `49,45,45,40,37,49,50`) - read: `soohest` for *soo h[a]est*; checked: decode, transcription (two AI passes agree); encipherer slip or a misreading, unsettled without the image; hole.
- clear article before 22 (35R-18) - read: `[den?]`; checked: decode; the enciphered month `februarius` (`38,37,34,48,51,33,48,41,51,49`) is unambiguous, the faint clear word is outside the cipher count.
- Image check: no human has checked any sign on the enlarged scan; the transcription (317 code groups) and the blind pass were both made by AI sessions from 2000 px crops.

## Remaining gaps

- 2 unglossed 3-digit nomenclator codes, 390 (once) and 396 (twice) - blocker: open-codes; context suggests *tractaet* and *oorlog* or *wapenen*, no gloss attests them, so they stay holes
- other pages of the 1 March 1673 letter (scans 0033-0034, 0035L, 0036-0038) - blocker: not-attempted; not transcribed, and it is not known whether they carry cipher

## Escalation

- [ ] siblings: only the sibling target paets1673_feb was used; the other glossed Paets letters in inv. 385 were not opened
- [ ] clear-pages: not recorded
- [ ] known-keys: Alphabet 2 and codes 137, 194, 255 of the sibling target applied; no other key tried
- [x] print: no edition or decipherment found (contributor's web search; catalogue vetting of 6 Dec 2026)
- [ ] key-rebuild: not done; the codes 390 and 396 were not extended
- [ ] retry: not done

## Maintainer review (7 Dec 2026)

- Read share: 53 cipher words counted by hand from the reading (the contributor counted 50), 4 holes, 0.925. At 40 words or more the short-text floor does not apply, so the class is read in part.
- Method: read with known key. The key (Alphabet 2 and three glossed codes) was identified in the sibling target for the same correspondence and applied unchanged; nothing was recovered from this letter, so `first_break` is false and the contribution is the transcription.
- The 137, 194 and 255 codes give sense in this letter too, an independent check of their glosses on scan 0027L.
- System: monoalphabetic and nomenclator; the profile no longer says homophonic.
- Held: not written up. The checker does not accept the gap on the other pages (not-attempted) or the unchecked escalation steps.

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an OpenAI Codex session (`VERIFY.md`).

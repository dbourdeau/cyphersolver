# paets1673_feb: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 1–2 February 1673 (catalogue 4332)

Status: in progress. Reading of scans 0029R-0031R held for the opening pages (0027R-0029L), which are not transcribed. What is done: every cipher run on 0029R-0031R decoded with a recovered key (`key.tsv`), second-pass transcription by a separate AI session (`VERIFY.md`), 143 cipher words of which 105 read as sense (0.734, class read in part). Twelve unglossed 3-digit nomenclator codes (30 occurrences) stay holes. Maintainer review 7 Dec 2026: counts and classification corrected, see the end of this file.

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
- **Alphabet 1 (`10–32`)**: shifted 23-letter alphabet (`32=a, 10=b, 11=c, ..., 31=z`), said by the contributor to be used on scan `0029L` (*Paris*, *abandonneren*, *sinceerlyck*, *dieper*, *engageren*, *flaeuheyd*). **Not tested in this folder**: 0029L is not transcribed and no run in `transcription_1673-02-01.txt` uses it, so these 23 rows of `key.tsv` are the contributor's claim, marked `unverified` there.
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

- 136 or 156 (30L-23, `de troupen van ...`) - read: 136 first pass, 156 blind pass; checked: decode, transcription (two AI passes); third digit 6 agreed, middle digit 3 vs 5 unsettled, and no human has looked at the image; the code is an unglossed hole either way.
- 45 or 41 (29R-04, fourth sign of `39,37,46,45,48,50`) - read: 45, `gep[o]rt`; checked: decode, transcription; blotted, the blind pass marked it uncertain; counted as a hole.
- 49 for 48 (30L-39, `51,37,49,35,42,33,49,41,44`) - read: as written, `uesclasin` for *verclaringe*, then `39,37` (*ge*) at the top of 0030R; checked: decode, transcription; two letters differ from the sense, so the word is a hole.
- 9 (30R-01, first sign of the run) - read: `[9]intarpretatie`, a leading 9 and `77` (*a*) for `73` (*e*); checked: decode, transcription; hole.
- 66 for 61 and 68 for 60 (31L-22, `77,61,66,69,61,68,73,62,73,66`) - read: `asnisleren` for *assisteren*; checked: decode, transcription; hole.
- 65 for 66 (31L-24, `76,77,66,66,69,73,62,65`) - read: `banniero` for *bannier[en]*; checked: decode, transcription; hole.
- 45 for 54 (29R-06) - read: `monuertrec` for *m[y]n vertrec*; checked: decode, transcription; hole.
- Image check: no human has checked any of these on the enlarged scan (the transcription and the blind pass were both made by AI sessions from 2000 px crops), and none is settled against the image.

## Remaining gaps

- 12 unglossed 3-digit nomenclator codes, 30 occurrences (136/156, 209, 254, 307, 308, 322, 323, 371, 390, 394, 396, 404) - blocker: open-codes; strongly constrained by context (`VERIFY.md`) but no codebook or gloss attests a value, so each stays a hole
- scans 0027R, 0028L, 0028R and 0029L, the opening pages of the despatch (Alphabet 1 per the contributor) - blocker: not-attempted; not transcribed, the contributor reserves them for a follow-up

## Escalation

- [ ] siblings: only the glossed duplicate on scan 0027L was used; the other glossed Paets letters in inv. 385 (the catalogue vetting says the folder holds some) were not opened
- [ ] clear-pages: not recorded
- [ ] known-keys: not tried; the catalogue vetting cites a 1684-1685 key for Fagel's archive that may not apply
- [x] print: no edition or decipherment found (contributor's web search; catalogue vetting of 6 Dec 2026 searched DECODE, Tomokiyo, Lasry, the finding aid and the literature)
- [ ] key-rebuild: Alphabets 2 and 3 rebuilt; the codes were not extended (alphabetical bracketing of 371-404 untried)
- [ ] retry: not done

## Maintainer review (7 Dec 2026)

- Counts: the transcription file has 112 runs and 711 code groups (VERIFY.md and the first notes said 114 runs and 603 tokens); the profile now carries the measured figures.
- Read share: 143 cipher words counted by hand from the reading, 38 holes (30 code occurrences, 8 slip or emended words), 0.734; the contributor's 87 of 125 (0.696) had the same holes and fewer words. Class stays read in part.
- Key: Alphabets 2 and 3 and the codes 137, 194, 255 are what the transcription uses. Alphabet 1 is untested here.
- System: the three alphabets are monoalphabetic and used by section, so the profile no longer says homophonic.
- Verification: the blind pass was a second AI session run by the contributor with the key values supplied; it checks the transcription, not the key. Recorded as a second transcription, not as outside verification.
- Held: not written up. The checker does not accept the gap on 0027R-0029L (not-attempted) or the unchecked escalation steps.

## Contributor

Transcribed, cracked, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an OpenAI Codex session (`VERIFY.md`).

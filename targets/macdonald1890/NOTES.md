# Macdonald to Bowell, 21 July 1890 (catalogue 5299)

> I have recommended Carling to ⟦[?put] Elliot on Bureau Statistics staff⟧. See Carling. Use McGee['s] cypher.

Five of six cipher words read, one hole (0.833). This meets the short-text floor. The capitalized output in `decryption_5299.txt` assumes the first word is *rammed*. Only `reading_5299.md` expresses the confidence of the reading. The brackets around the possessive mark uncertain clear text.

## Document

[Library and Archives Canada, e008466002](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008466002), IdNumber 559036, Macdonald fonds MG 26 A, vol. 530, letterbook 27, reel C-36. The outgoing press copy addresses Bowell at Ottawa. It gives no place of origin. The catalogue's Ottawa–Victoria route needs correction. The image identifier avoids the conflicting page numbers 85 in the catalogue and 78 in Jeff Fedor's reading of the reversed stamp.

## How the offset was recovered

**Key recovered from ciphertext-only.** Matthew Brown identified the published Slater codebook and the practice of adding a private number. The missing part was the offset for this dispatch. Trying the offsets and inspecting candidate phrases produced 300. The first word was then reconsidered in that light. The five previously transcribed words suffice for the check.

Macdonald’s [Langevin worksheet of 25 June 1879](https://central.bac-lac.gc.ca/.item/?app=fonandcol&op=img&id=e008486968) (LAC MG 26 A, vol. 226, reel C-1656, p. 97020, image e008486968) puts *oxygenated* above *on*. The printed rows give 15797 − 15497 = 300 without fitting anything to Bowell. Applying that offset to the four other legible words gives *Elliot*, *Bureau*, *Statistics*, *staff*. The [Undeciphered.ca entry for 25 June 1879](https://undeciphered.ca/ciphers/macdonald-langevin-1879-jun25-lac531604/) records this pair. The [4 September 1880 entry](https://undeciphered.ca/ciphers/macdonald-langevin-1880-sep04-lac531612/) records the same addition on pp. 52490–52491 (vol. 127, reel C-1557, images e007946196-v8 and e007946197-v8). See [KEY.md](KEY.md) for the worksheets and `sweep_out.txt` for the weak frequency ranks.

John Joseph McGee was Clerk of the Privy Council ([Civil Service List, 1891](https://www.canadiana.ca/view/oocihm.46483/12)). The instruction could concern the reply. It does not establish a standing office key. A [different cable](https://undeciphered.ca/ciphers/bowell-tupper-1895-dec02/) headed “McGee cipher” uses 2002.

## Historical evidence

The [Act of 16 May 1890, 53 Vict. c. 15](https://www.canadiana.ca/view/oocihm.9_08051_19_1/231) provided for a Bureau of Labor Statistics in Agriculture, with the minister, John Carling, as commissioner. The text of the wire omits “of Labor”.

Slater spells the surname *Elliot*. R. R. Elliott of Uxbridge is a strong identification. The [Toronto World, 22 July, p. 1](https://www.canadiana.ca/view/oocihm.N_00367_18900722/1) reports that he called on Bowell, Minister of Customs, on 21 July about a port of entry. The [Auditor General, 1890–91, p. B-214](https://www.canadiana.ca/view/oocihm.9_08052_25_1/325) lists “Elliott, R. R., collecting statistics” under Labour Statistics, with 36 days at $5 and $131.41 in railway fares. The $31.25 printing charge is separate. Neither source establishes a staff appointment or that the telegram caused the payment.

## Transcription doubts

- First code word (line 3) — read: rammed(?) → [?put], checked: image, decode, transcription. The middle strokes are indistinct. Brown's *remand* gives *recriminatory*. The choice *rammed* was made with the key in view. A later blind reading favoured *rammed* but also allowed *remand* or *named*. Another suggested *renewal*.
- Address (line 1) — read: Hon M. Bowell, checked: image, decode, transcription. Possibly Mr. in the clear.
- Instruction (line 5) — read: McGee['s] cypher, checked: image, decode, transcription. Fedor reads McGee. The possessive remains uncertain.
- Charge mark (line 6) — read: Chg(?), checked: image, decode, transcription. Fedor reads Chs. This mark is outside the cipher.

## Remaining gaps

- **illegible** — the first code word remains a hole. A clearer scan could change the verb alone.
- **needs-physical-access** — no received copy was located online. The Bowell papers, MG 26 E, vol. 8, pp. 3770–3989, are a search location. The presence of a received form or gloss there remains unknown.

## Escalation

- [x] siblings: checked nearby letterbook pages and earlier Langevin worksheets. A nearby Caron wire uses a different offset (1021, 1000 + the day), so it has its own folder, `macdonald1890_caron` (one key, one folder). Other telegrams at 300 would belong here.
- [x] clear-pages: no accompanying decipherment was found. The LAC catalogue refused automated access. Fedor reports the relevant Bowell volume as undigitized.
- [x] known-keys: tested Brown's numbers, the 1895 offset and all 25,000 simple shifts. Earlier tests also explored Slater's other printed methods.
- [x] print: checked Pope's correspondence, Google Books, and the sources in `PRIOR_ART.md`.
- [x] key-rebuild: compared the published book with page images and checked both branches of the opening word.
- [x] retry: enlarged the press copy and compared readings made without the key. The first word remains open.

## Prior work and credit

Robert Slater supplied the published table. Matthew Brown identified the system and transcribed the telegram in 2021. Jeff Fedor corrected the McGee instruction and traced the Bowell file. Prabal Gupta documented and verified the two Langevin worksheets. His [Bowell entry](https://undeciphered.ca/ciphers/macdonald-1890-07-21-lac559036/) gives the code numbers and the 1895 parallel. Daniel Bourdeau catalogued 5299. The reproducibility check uses the Cyphersolver English lexicon and Brice Dudout's hill1893 index and corrections. Images courtesy of Library and Archives Canada, Canadiana, and the University of Toronto via the Internet Archive. Craig Vander Galien contributes the offset and reading.

## AI disclosure

Claude Fable 5.2 produced the reading and initial search. Gemini 4 Hydrogen screened pages and Gemini 4 Neon supplied blind transcriptions. OpenAI GPT-6.2 Sol provided blind readings and review. OpenAI GPT-6.3 Astra reviewed the evidence and prepared the package. Claude Opus 5.5 rechecked prior art, ran the gates and opened the pull request. Craig Vander Galien directed the work. No human image check or maintainer review is claimed.

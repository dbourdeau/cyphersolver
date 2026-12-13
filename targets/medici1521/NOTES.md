# Cardinal Giulio de’ Medici to Galeotto de’ Medici, 15 May 1522

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza 137, document 734, c. 742r. The twelve lines in cipher describe a plan concerning Nicolò Martelli after the interception of letters. The address sheet names Galeotto de’ Medici in Rome. This folder covers the encrypted body of document 734. The separate document 733 uses another cipher and remains open. [Archive catalogue](https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=137&d=734&c=) · [Cipher recto](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0001673.ptif/full/full/0/default.jpg) · [Address sheet](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100137/A0001676.ptif/full/full/0/default.jpg)

**Date.** The close on c. 742r reads *Floren. xv Maij MDXXIJ*, the year under an overbar, and Morandini's inventory (vol. IV, p. 284) gives "Galeocto de Medicis, Romae. Floren(tiae), 1522 mag. 15, n. 734". The letter was first filed here as 15 May 1521; Andrew Beling pointed out the year (PR #1577, with AI agents), and the review of 9 Dec 2026 read the same on the image and in the inventory. The folder keeps its name `medici1521`. The sibling document 733 (catalogue 2395, 14 May) reads *M·D xxij* on the leaf too, against Morandini's 1521, and names no recipient (Morandini: *ad anonimo*).

## Texts and key

The [sign transcription](transcription-revised.txt) preserves line divisions and marks both excluded passages with brackets. Applying the [key](KEY.tsv) to its 259 active positions gives 238 proposed letters (including one conjectural letter) and 21 nulls. The [raw decryption](decryption.txt) has no editorial word division. The [alignment](decryption-tokens.tsv) records each active sign and value. The [exclusions](excluded-events.json) account for the four struck signs on line 8 and the final sign on line 12.

The [Italian reading](reading-it.txt) supplies spaces, accents, punctuation and capitals. The proposed *r* in *pe[?r]* is marked. The [English translation](translation-en.txt) uses “According to” for the conjectural *per* and preserves the ambiguity of who is to act. The people named in the letter have not been independently identified.

## How the key was recovered

On 1 December 2026 the research agents transcribed the twelve lines from the archive image. The initial search scored sign assignments on the first nine lines with an Italian character four-gram model built from four Machiavelli editions. An unconstrained search collapsed to a repeated letter and was discarded. A search on provisionally merged signs produced the name Nicolo Martelli and the passage about intercepted letters. Further image checks resolved several sign distinctions and identified three null signs. All twelve lines informed the final reading. The [pinned research dossier](https://github.com/WillyNilsson/open-math-agents/tree/de663d414c761e6441ea764252229b3faf9a8b0a/research/historical-2026-12-01/medici-1521) includes the original work log, rejected candidate, decoder, replay instructions, image-use note and prior-work search.

## Transcription doubts

- AD (line 2, active position 6) - read: r (conjectural, kept as pe[?r]); checked: image (the double-hook shape differs from L on reinspection), decode (its single occurrence fits r in *per lettere*; no second context can test it), transcription (Dudout's independent transcription is not recorded sign by sign here). The value is contextual and remains marked.
- AB (line 8, crossed-out group) - read: ? then u g u, outside the active decryption; checked: image (the first sign is blotted), decode (the four recorded signs give ?ugu under the proposed key). The struck passage stays out of the reading.
- AC (line 12, after the three nulls) - read: unresolved, shown as an angle-bracketed mark; checked: image (could be a cipher sign or a clear abbreviation before the farewell), decode (no letter is needed after *pigliare*). It stays visible in the transcription, reading and translation.

## Independent comparison and credit

OpenAI ChatGPT / GPT-6 Astra Pro and its collaborating agents carried out the original transcription, decipherment, and checks. Willy Nilsson directed and coordinated the research. Brice Dudout, working with Claude, subsequently applied the key to his independently prepared November transcription. He reported agreement at 250 of 259 active positions, with nine differences at shapes his transcription had merged. The maintainers checked the opening on the scan. The outside comparison is recorded in the issue. Document-wide specialist review and the repository’s reading grade remain for the reviewers. [Original submission](https://github.com/dbourdeau/cyphersolver/issues/1159) · [Dudout’s comparison](https://github.com/dbourdeau/cyphersolver/issues/1159#issuecomment-7355862861) · [Maintainer’s follow-up](https://github.com/dbourdeau/cyphersolver/issues/1159#issuecomment-7369445594)

## Reuse

The original contributed transcription, sign labels and key annotations, decryption, alignment, Italian reading, English translation, and accompanying original notes and metadata in this folder are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cyphersolver may import and adapt these materials with the research and coordination credits above. The archive scans are linked at source. The licence covers our contributions. The original manuscript, the archive’s reproductions and other contributors’ comments retain their respective status.

## Historical context

The Nicolò Martelli of this dispatch may be Niccolò di Lorenzo Martelli. He names himself in his [testimony of 17 June 1526](https://archive.org/download/giornalestorico00unkngoog/giornalestorico00unkngoog.pdf#page=249) (ed. Cesare Guasti, *Giornale storico degli archivi toscani* III, 1859, p. 239). Recounting the events of 1522, he describes a visit to Rome and a courier from Florence robbed at Baccano (*Bachano*). The packet included letters from Cardinal de’ Medici to Galeotto de’ Medici, ambassador in Rome, and to Don Giovanni Manuel, a strong candidate for the cipher’s Don Giovanni [pp. 249–250](https://archive.org/download/giornalestorico00unkngoog/giornalestorico00unkngoog.pdf#page=259).

The direction of the correspondence matters. The cipher mentions Martelli’s own intercepted letters. His testimony concerns other people’s mail and gives no date for the robbery. The testimony cannot establish that this dispatch was in the packet or place him in Rome on 15 May. He tentatively recalls a Genoese Augustino and names both Hyeronimo Adorno and his travelling companion Hyeronimo Mattey. Messer Augustino, Messer Hieronimo and Signor Ascanio remain unidentified. The [receipt for Martelli’s handover at Lunata](https://archive.org/download/giornalestorico00unkngoog/giornalestorico00unkngoog.pdf#page=225) (p. 215) dates from 5 August 1524, well after this request for his capture.

## Remaining gaps

- AD (line 2, position 6), the single conjectural *r* in *pe[?r]* - blocker: needs-physical-access; one occurrence, so no second context can test the value, and only a closer look at the original can settle the shape.
- Final sign AC (line 12) - blocker: illegible; it cannot be told from the scan whether it is a cipher null or a clear abbreviation before the farewell, and no other letter of this hand is at hand to compare.
- The four struck signs on line 8 (first sign blotted) - blocker: illegible; blotted in the image, and the passage is outside the active decryption by design.

## Escalation

- [x] siblings: the neighbouring documents of filza 137 are known: 732 and 735 are clear letters, 733 is a different cipher and stays open in the catalogue
- [n/a] clear-pages: no clear copy of 734 or reply to it has been located; only the neighbours 732 and 735 were noted, and the rest of the Medici correspondence was not searched
- [n/a] known-keys: no other key of this correspondent or decade is known to the project, so none was tried
- [x] print: the pinned dossier's prior-work search found no earlier reading; printed editions of the Medici letters of May 1522 are not exhausted
- [x] key-rebuild: the key itself was recovered from the ciphertext by language-model scoring and simulated annealing, then refined on the image (nulls and homophones)
- [x] retry: the key was replayed on the transcription (all 259 positions reproduce) and compared with Dudout's independent transcription (250 of 259 agree)

Not tried: the original at the archive (only the digitised image was used), a clear copy or reply in the Medici correspondence, the sibling document 733. Retry if a better image of c. 742r or an edition of the Medici letters of May 1522 turns up.

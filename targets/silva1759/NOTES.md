# Manuel da Silva SJ to Pedro Barredo SJ, coded letter of orders, certified copy, Tellicherry 1759 (BNP PBA. 614, ff. 33r-34v)

Status: in progress. Attempted, not broken: negative tests on part of the text and authenticity questions, from issue #1493 by impossiblebearclaw (8 Dec 2026). No transcription is in the repository yet, the tests have no matched control, and three of the seven sections were not tested.

Catalogue 2261. Filed by the project from issue #1493 (impossiblebearclaw, opened 8 Dec 2026, no attachments). Everything under "Contributed findings" is the contributor's report, summarised; it was not re-run here.

## Source
- Lisbon, Biblioteca Nacional de Portugal, Colecção Pombalina, PBA. 614 ("Cartas diversas"), ff. [33r-34v], BND scans pba-614_0067 to 0070 (https://bndigital.bnportugal.gov.pt/records/item/298116-cartas-diversas; purl https://purl.pt/48742). The original is "sem acesso"; microfilm F.R. 1174.
- BNP catalogue: "Cópia de uma carta em cifra, escrita pelo padre Manuel da Silva, provincial da Província da Índia, dirigida ao padre Pedro Barredo, certificada por João Lourenço Veloso e Taylor".
- Copy certified at Tellicherry, 2 Dec 1759, by João Lourenço Velloso as a true copy of a letter found inside another delivered by P. José de Andrade for "Luiz Gordi" at Mahim; English attestation by Wm Taylor, 2 Jan 1760 (catalogue entry, from the 5 Nov 2026 BNP sweep).
- The scans could not be re-opened in this review: the BND image host is not reachable from this session's network (proxy 403), so the contributor's quotations below are not checked against the image.

## Contributed findings (issue #1493, impossiblebearclaw)

### Layout
- Clear framing text, opening "Por Secretos enteresses de nossa Sagrada Religiao" (f. 33r, line 4); clear phrases near the close include "Cunhado de Sebam Joze nosso amigo, e rappaz", "Letra E (vide Lx.a)", "Monita" and "D. J. 5. Rex".
- Seven cipher sections headed Maim, Maim Reverso, Goa, Lx.a, Franca, Hispanha, Inglaterra (the catalogue entry lists Maim, Goa, Hispanha, Inglaterra, Franca).
- Mixed channels: runs of zeros ("000"), digits 1-9, Latin cover words, some split with a digit inside (tant[5]um, Pan[3]dim), marginal capitals, and arithmetic "Prova" blocks.
- Cross-block parallels: Maim line M04 "/ 51 dan Ilus" against Maim Reverso MR02 "... dant llas / dant lus"; the six marginal letters of Goa (I P M O N B) recur permuted in the margin of Lx.a L01.

### Tests (training slice: framing text plus Maim, Maim Reverso, Goa, Lx.a; Franca, Hispanha and Inglaterra held back and not tested)
- Substitution / homophonic / polyalphabetic annealing on the 84 non-zero digits of 20 lines, order-4 letter models: Portuguese -2.571 against a shuffled-ciphertext best of -2.511 (z = +0.78), Latin -1.132 against -1.037 (z = +0.60). No signal.
- Digit infixes in the Latin words: no consistent offset, syllable or word-length rule.
- Acrostics and capitals (EDHIXFGAC, IPMONB, NMSBPOI, S8R8E, NVRAFDVR): no Portuguese or Latin word in either direction or under any of 26 Caesar shifts.
- "Prova" checks by casting out nines and subset sums: no match (Maim digit sum 133 against Maim Reverso 126; Goa 132 against its Prova 83; no subset of the Goa line sums gives 734 or 724).
- Monita Secreta as a book: the Latin phrases and 14 of 19 catchwords do not occur in the Project Gutenberg text (#59382).

### Authenticity questions raised by the contributor
1. The Goa Jesuits were confined from late September 1759, before the copy was certified on 2 Dec 1759.
2. Jesuit India was divided into the provinces of Goa and Malabar; "Provincia da India" and the names Pedro Barredo and José de Andrade were not found in the Jesuit catalogues the contributor searched.
3. Clear words naming Pombal's circle ("Cunhado de Sebam Joze"), "Monita" and "D. J. 5. Rex" sit among the cipher, which the contributor reads as a sign of an anti-Jesuit fabrication.
Conclusion offered: either a code that needs a lost key, or a Pombaline fabrication made to look like a Jesuit directive.

## Review (8 Dec 2026, round 23)
- **No negative result yet.** README Conventions require a matched control for a negative result (a synthetic text of the same length, alphabet and design that the same solver recovers); the controls here are shuffled ciphertext, which show only that the real stream scores no better than its own shuffle. 84 digits is also too short for a substitution attack to be expected to succeed, so the null says little. The digit stream also leaves out the zeros and the words, which the layout suggests are part of the system.
- **Code, not substitution, is the open hypothesis.** The catalogue's description (a margin letter, a run of numerals and syllables, then a Latin catchword per line) reads like a code or nomenclator; the untested route is the one in the catalogue's `verify` field: whether the Latin catchwords are the plaintext of each line, and comparison with BNP COD. 10566//3 (a Jesuit "Cifra de nomes" from the Faro college, 1759) and the Bernardo de Angelis Jesuit East Indies key at the RAH Madrid. Neither was tried.
- **The authenticity points are not checked here and are not decisive.** (1) A letter certified as found inside another letter could have been written and sent before the Goa arrests; the date of writing is not on record here. (2) "Província da Índia" is how the BNP catalogue names the province; whether it is a contemporary usage was not checked. (3) Clear words among cipher are common in letters of the period. None of this was verified against sources in this review, and the target is not closed as "not a cipher" or as a forgery on this evidence.
- **Outcome:** not solved, attempt open. Nothing is closed: no transcription is filed, three sections are untested, the key candidates are untried. The catalogue entry stays as it is (open).

## Remaining gaps
- The whole text, ff. 33r-34v - blocker: not-attempted; no transcription in the repository; the contributor offered to submit one
- Franca, Hispanha, Inglaterra sections - blocker: not-attempted; held back by the contributor, not tested
- Code hypothesis (Latin catchword = plaintext of the line; nomenclator) - blocker: not-attempted
- BNP COD. 10566//3 and the de Angelis key (RAH) - blocker: not-attempted; not compared

## Escalation
- [ ] siblings: other cipher items in PBA. 614 and the Pombalina Jesuit papers not opened
- [ ] clear-pages: the clear framing text is quoted by the contributor; whether it explains the tables ("Letra E (vide Lx.a)", "Prova") is not worked out
- [ ] known-keys: COD. 10566//3 and the de Angelis key not compared
- [x] print: contributor searched Monita Secreta and Jesuit catalogues (no hit); Correia-Afonso, Jesuit Letters and Indian History, not checked
- [ ] key-rebuild: not applicable until a transcription exists
- [ ] retry: not done

## Transcription doubts
- none: no transcription is filed yet; the contributor's diplomatic transcription is to come with the offered pull request.

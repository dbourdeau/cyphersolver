# papadopoulos1867: Macedonian Committee Greek nomenclator and Cardan grille key sheet (Academy of Athens item 170696)

Status: no write-up (not a cipher message: a period key sheet and a Cardan grille, transcribed and explained; 50 of 51 rows are clear and one reserve row is not; no message in this code is known).

## Provenance and image rights

- **Archive:** Academy of Athens Digital Library, Archive of Grigorios Papadopoulos (1819–1873), Folder `Α05.Φ06` (*Μακεδονική Επιτροπή* / Macedonian Committee, c. 1866–1868), item `049. Κρυπτογραφικός κώδικας` (`https://digitallibrary.academyofathens.gr/archive/item/170696`, 5 pages).
- **Image rights:** Public open-access PDF downloaded from `digitallibrary.academyofathens.gr` for research; no images or PDFs are committed in this folder.

## How the cipher works

The 5-page dossier documents a two-layer clandestine communication system:

1. **51-row Greek nomenclator / cover-word codebook (`key.tsv`, pp. 1–2):**
   - **20 numeric-range homophonic blocks** spanning `1–1000` in 20 steps of 50 whose written ranges share their boundary numbers (`50`, `100`, `150`, ..., `950`) and therefore overlap at the endpoints (e.g., `1–50` = *Θεσσαλονίκη*, `50–100` = *Ἀγγλία*, `100–150` = *Γαλλία*, `150–200` = *χρήματα* [money], `200–250` = *Ρωσσία*, `250–300` = *Βιτώλια*, `300–350` = *Τουρκία*, `400–450` = *Βούλγαροι*, `500–550` = *τουφέκια* [rifles], `900–950` = *Μακεδονικὴ Ἐπιτροπή*, `950–1000` = *Ἀλβανοί*). Any number in a given 50-number band could be embedded in a commercial letter to stand for that entity.
   - **13 assigned semantic cover-word categories** (e.g., names of Turkish cities = *Γρεβενά*, feast days = *Ὄλυμπος*, living women's names = *Χάπα*, months = *Bishop Eugenios of Servia & Kozani*, living men's names = *Ioannis Chasiotis*, Austrian cities = *G. G. Papadopoulos*, rivers = *ἐπανάστασις* [insurrection], angels/saints = *ἀποστολή* [mission], body parts = *τροφαί* [provisions], French cities = *κανόνια* [cannons], dead men's names = *πυρίτις* [gunpowder], dead women's names = *ξίφη* [swords]).
   - **18 reserve semantic categories** (rows 34–51, left blank on the plaintext side for future assignments: 6-letter words, Italian/Russian cities, kinship, coins, measures of time/weight/area, commercial/nautical/medical terms, birds, fish, quadrupeds, kings, provinces).
2. **10-row Cardan grille for key distribution (pp. 3–5):**
   - Page 4 shows a cut-out rectangular stencil mask (10 ruled rows of staggered openings, backed in black on the scan).
   - Pages 3 and 5 show the stencil applied to transmit rows 1–15 of the codebook itself (`Θεσσαλονίκη 1-50 Σέρραι 600-650 Βιτώλια 250-300 ...`), with line 1 on page 3 showing how the grille syllables are woven into an innocuous cover letter about harvesting grain in Thessaly (*«Ἐν Θεσσαλίᾳ πρὸ 10 ἡμερ. ἀλωνίζουν...»*).

## What was happening

During the Cretan Revolt of 1866–1869, Greek patriotic committees in Athens organized parallel clandestine networks in Macedonia, Epirus, and Thessaly. The scholar and educator Grigorios G. Papadopoulos (1819–1873) served in the Macedonian Committee (*Μακεδονικὴ Ἐπιτροπή*, whose correspondence in folder `Α05.Φ06` dates from 1866–1868). This document is the committee's operational codebook and Cardan grille template for concealing both the codebook and clandestine reports inside commercial or agricultural correspondence.

## Earlier work

No prior transcription or analysis was found in upstream `targets/`, `research/`, DECODE, or web searches.

## Verification

- **Blind image check (by a separate AI agent):** A second agent independently transcribed all 51 rows of pp. 1–2 from compact grayscale crops, verifying every numeric range (confirming all 20 fifty-step ranges from `1–50` to `950–1000` (with shared endpoints at every multiple of 50)) and resolving rows 9 (`Χάπα` / living women's names), 14 (`Νικόλ. Στάμιος`), 24 (`ἀπόστολη` / angels, saints, and venerable ones), 38 (`οἰκονομιῶν`), 47 (`πετηνῶν`), and 50 (`βασιλέων`). Row 46 remained unclear on the grayscale crop and is honestly marked as an open gap.
- **Explained system classification:** Following repository conventions for period key sheets and method documents with no unknown ciphertext read (`outcome.class: "not a cipher"`, `outcome.method: "not applicable"`, `state: "not prose"`).

## Remaining gaps

- Row 46, column 2 (unassigned reserve semantic category between *ἰατρικά* and *πετηνῶν*) — blocker: `illegible`; a ~6-letter word beginning with `σ` could not be resolved securely on the available scan.
- Surviving enciphered Macedonian Committee letters using this codebook — blocker: `no-key-material` (no enciphered messages using this codebook were found in the Academy of Athens repository or upstream targets).

## Transcription doubts

- Row 14, col. 1 (`Νικόλ. Στάμιος`) — checked: zoomed crop, blind verifier; `Στάμιος` best fits the ink (`Στάριος` secondary if the loop of `ρ` was left open).
- Row 15, col. 1 (`Γ. Γ. Παπαδόπουλος`) — checked: zoomed crop, blind verifier; middle strokes of the surname are cramped, identified as archive owner Grigorios G. Papadopoulos (1819–1873) corroborated by the grille text on p. 3 (`Γ. Παπ...`).
- Row 46, col. 2 (`[unclear: σ...]`) — checked: zoomed crop, blind verifier; unresolved ~6-letter word starting with `σ`, recorded as a gap.

## Escalation

- [x] siblings: checked Academy of Athens repository (`term=κρυπτογρ`, `term=κώδικ`) and folder `168320` (*Μακεδονική Επιτροπή*); no matching enciphered letters found online, nothing further.
- [x] clear-pages: all 5 pages of `170696` inspected (pp. 1–2 table, pp. 3–5 Cardan grille and worked transmission example).
- [x] known-keys: checked all upstream Greek targets; none uses this codebook.
- [x] print: searched Academy of Athens repository, DECODE, and web literature; no published transcription located.
- [n/a] key-rebuild: period key sheet transcribed directly.
- [x] retry: blind second check by a separate AI agent audited all 51 rows on zoomed crops.

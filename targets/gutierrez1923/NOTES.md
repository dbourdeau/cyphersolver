# Álvaro Obregón to Luis Gutiérrez, SP.K-124, 1 November 1923

**Read.** On 1 November 1923 Obregón asked Luis Gutiérrez in San Luis Potosí to be ready to send troops rapidly to Coahuila while leaving enough behind to garrison the city. The order is conditional. All 27 cipher words read directly from 173 pairs. Both occurrences of *Coahuila* are encrypted.

**Earlier printed text.** [Enrique Arriola](PRIOR_ART.md) published part of the message in 1983. The contribution here is the recovered RBG- table and the complete alignment to the surviving figures. No first break is claimed.

## Sources and texts

The Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT) holds the originals. The University of New Mexico Libraries (UNM) and partners digitized them. The copies repeat the same typing. The transcription records each numeric body once with the intervening clear text. Dots between pairs are separators.

- [8437](https://econtent.unm.edu/digital/api/collection/fapecft/id/6695/download#page=47) · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (1), fols. 41–43, UNM 6695, PDF pp. 47–49, SP.K-124. [Spanish](8437/reading.md) · [English](8437/translation.md) · [Word ledger](8437/words.tsv)

  PDF SHA-256 `87cd8e998e3c30795a946eb00b890e27c1c3a45d83745ed7a3898f751b1cecb2`

In each catalogue directory, `transcription.txt` gives the figures and `decryption.tsv` aligns the unedited key output to each numeric line. The Spanish text marks the cipher spans with ⟦ ⟧. Only whole cipher words supplied by the figures count. In the ledger `[x>y]` replaces x by y, `[>i]` supplies a letter and braces flag a doubtful reading. Each affected word counts as one hole.

## Key recovered from ciphertext-only

The [table](key.tsv) uses four forward A–Z alphabets beginning at 01, 27, 53 and 79. Count 00 after 99. At each pair take its zero-based offset in its row and advance that many letters from the row head, wrapping after Z. The label RBG- lists the heads, with a dash for an unobserved row. It is a description of the shifts. No historical keyword is inferred.

The opening `28 40 10 17 04 34 37 52` gives *Coahuila*. The heads are R, B and G. No pair above 78 or equal to 00 occurs. The fourth row stays unknown. The earlier [Treviño RBHD table](../trevino1916/NOTES.md) shares two heads but differs on all 16 third-row occurrences. The first two runs and last two runs each select RBG- uniquely among 17,576 settings. Removing both instances of *Coahuila* still gives the same heads on 157 pairs. These splits were tested after the full fit.

Gemini searched the row shifts with Spanish letter scores trained on Mariano José de Larra. The internal check used a separate implementation and Cyphersolver’s `es-modern` model. [fit.py](fit.py) reproduces the latter search with NumPy. It uses four consecutive letters at a time, restarting at clear spans and masked signs. It reads only the numeric rows. Spanish word breaks, clear text and printed parallels play no part in scoring.

## Transcription doubts

- none: All 173 numeric pairs are legible across the three impressions. The dotted groups, including the line break inside the second *Coahuila*, give uninterrupted Spanish. The irregular clear closing *Afectuosmmente* is outside the key and count.

## Remaining gaps

- Row four (79–00) - blocker: no-key-material. No such sign occurs in the telegram. An authenticated table or another message using that row is needed. No word of SP.K-124 depends on it.

## Escalation

- [x] siblings — Compared SP.K-131 to Amaro and his reply 2420. The parallel instructions use a different key. No fourth-band sign survives in SP.K-124.
- [x] clear-pages — Screened UNM 6695–6697. Pani and Torreblanca messages have glosses or clear copies in adjoining files. None supplies this text.
- [x] known-keys — Checked earlier Mexican tables and the limits of UNM 7272 p. 3 and Clave Enrique. The Serrano wire [5510](../obregon1923/NOTES.md) uses alphabetic substitution.
- [x] print — Arriola gives an abbreviated parallel. His cited presidential file has not been compared in person. No period table was identified. See [the search record](PRIOR_ART.md).
- [x] key-rebuild — All combinations of the three observed heads.
- [x] retry — Rechecked the images and replayed every group against the table. All cipher words agree.

## Reproduction

Run from the repository root with Python 3.10 or later. The model loader can fetch the registered corpus on first use. Validation uses every pair in order, including those in damaged words, with the literal value before editorial changes.

```sh
python targets/gutierrez1923/fit.py
python targets/gutierrez1923/replay.py
python docs/_replay.py gutierrez1923 --check
python docs/_validate.py gutierrez1923
```

## Credit and AI disclosure

Daniel Bourdeau with Codex identified the sources in [#2206](https://github.com/dbourdeau/cyphersolver/pull/2206). Prabal Gupta and impossiblebearclaw established earlier examples of this family in Mexican telegrams. Craig Vander Galien directed the work and reviewed the reading. Google Gemini transcribed the images and recovered the key. OpenAI Codex reviewed the figures, key and reading internally and prepared the edition and translation. The model review is internal. The maintainer assigns the reading grade.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the replay gave the figures below. The scan was not opened in the review. The checksums of NOTES.md and profile.json were renewed on 1 January 2027, so replay.py passes again.)

Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity) ran an independent blind verification from the primary UNM FAPECFT item 6695 scan (PDF SHA-256 `87cd8e998e3c30795a946eb00b890e27c1c3a45d83745ed7a3898f751b1cecb2`, pp. 47–49, fols. 41–43) rendered at 300 DPI before inspecting repository transcription, key, or reading files. No human sign check is claimed.

- **Blind transcription:** All 173 two-digit groups (46 distinct pairs: 58 tokens / 19 types in band 1, 99 / 18 in band 2, 16 / 9 in band 3, 0 in band 4) and all intervening clear spans matched `8437/transcription.txt` with 0 discrepancies across the three identical typed impressions (including the typed closing *Afectuosmmente.* and the omitted period after `02` at the end of line 10).
- **Key and solver:** All 100 rows of `key.tsv` match forward A–Z wraps with row heads `RBG-` (band 4, `79`–`00`, unattested). `fit.py` reproduced unique `RBG-` recovery across all 17,576 settings on all 173 pairs, on runs 1–2 (67 pairs), on runs 3–4 (106 pairs), and with both occurrences of *Coahuila* removed (157 pairs).
- **Replay and validation:** `docs/_replay.py gutierrez1923 --check` reproduced 27/27 words and 173/173 units (100.0%, 0 marked, 0 unmarked, 0 unread). `docs/_validate.py gutierrez1923` reproduced `es-modern` order-4 score `-2.052` (random keys `-6.463`, z `10.1`, p `0.005`; shuffled refit `-3.046`, z `10.1`, p `0.1429`; annealer `-2.756`; verdict `pass`).
- **Checksums:** In `SHA256SUMS.txt`, 12 of 13 contributor files matched their recorded digests verbatim; `profile.json` already diverged prior to this verification because `reading_review` was added on 14 December 2026 without regenerating `SHA256SUMS.txt` (leaving `replay.py`'s direct checksum assertion failing on `profile.json` after its 27/27 word and `validation.tsv` checks pass). `SHA256SUMS.txt` was left untouched.

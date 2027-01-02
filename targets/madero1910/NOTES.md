# Five campaign letters and telegrams in the Madero archive, May–June 1910

Status: read in part (maintainers' review, round 33, 10 Dec 2026). 48 read of 79 total cipher words (61%); every hole is a word whose printed letters differ from the key's output, which only the manuscript leaves (SHCP, caja 18, not online) can attribute. Contributed by @minimumnz with OpenAI Codex (PR #1677, claim #1675).

Francisco I. Madero told his brother Gustavo that members of a garrison openly supported his presidential candidacy. Six days later he reported sympathy among regiments he had encountered, and asked Gustavo to send printing type and a rotary press. From prison in June he asked his sister Rafaela to tell Dr. Vázquez Gómez how he felt about opening negotiations while detained. A second telegram to Rafaela, signed by Elías de los Ríos, asks about delivery of a manifesto and a letter to Díaz.

The key is recovered. The readings are partial. The source used here is the published transcription. The spelling of individual words, especially the first word in the garrison passage, still needs checking against the manuscripts.

## Documents and readings

All five items are in the Archivo de Don Francisco I. Madero, SHCP, caja 18. The edition is Roberto R. Narváez, ed., *Archivo de Don Francisco I. Madero, Epistolario*, tomo II (INEHRM, 2021). The work covers every enciphered passage in the five entries. Plain addresses, signatures and extensive surrounding clear correspondence are outside the counts. [Searchable edition](https://www.academia.edu/65710361/AFIM_Epistolario_de_Don_Francisco_I_Madero_Tomo_2) · [Catalogue brief](https://cyphersolver.com/solve/4437.html)

| Catalogue | Leaves and printed page | Forward-matching printed letters | Minimum edits | Words requiring no repair |
| --- | --- | ---: | ---: | ---: |
| 4437, May 19, to Gustavo | ff. 324–325, p. 1759 | 53/57 | 6 | 4/9 |
| 4438, May 25, to Gustavo, before address | f. 328, p. 1766 | 50/53 | 4 | 5/8 |
| 4438, same telegram, after address | f. 328, p. 1766 | 96/105 | 9 | 8/15 |
| 4439, May 25, to Gustavo | f. 329, p. 1767 | 59/69 | 10 | 6/9 |
| 4440, June 18, to Rafaela | f. 466, pp. 1820–21 | 109/114 | 10 | 13/18 |
| 4441, June 20, de los Ríos to Rafaela | f. 492, p. 1826 | 104/113 | 10 | 12/20 |

Each `*.alignment.txt` opens with the printed groups and their literal decryption under a continuous key. The lower four lines align the proposed Spanish, its re-encryption, and the printed letters. A dash is an alignment gap and a caret marks a disagreement. The Spanish and English files bracket every word affected by a disagreement as `[?word]`. Accents, punctuation, capitalization, and word division are editorial. The address separating 4438a and 4438b is Juan Sánchez Azcona, 3ª Manrique 31. Both blocks start at the first digit.

Re-encryption matches **471 of 511 printed letters**. (The project replay, which takes the phase from this alignment, counts 474 of 511: the forward match here does not count extra printed letters that happen to agree.) It takes 49 single-character insertions, deletions or substitutions across the six blocks. Minimum edit counts include letters missing from the edition, so they need not equal the number of unmatched printed letters. As a conservative lower bound, **48 of 79 Spanish words** agree throughout their aligned lengths, accounting for 269 of the printed letters. Similar-looking reconstructions such as *guarnición* require a local repair and count as doubtful. The historical evidence supports several more words than this mechanical lower bound.

## Key and independent tests

Use ABCDEFGHIJKLMNÑOPQRSTUVWXYZ, indexed 0–26. For each plaintext letter, add the signed digit in `key.tsv`, reduce modulo 27 and advance one place in the repeating four-digit key. Ignore spaces and telegram group boundaries. The encryption shifts are +2331 on May 19, −2331 on May 25 and −1323 in June (each sign applies to all four digits). The June sequence reorders the same digits. The named cipher family is Gronsfeld, a numerical variant of Vigenère with one ciphertext letter per plaintext letter.

**Method: read after matching with key from external sources.** Narváez gives 2331 and both directions for different April correspondents. His worked examples encrypt SALIO as UDÑJQ and FELIXDIAZ as DBIHVAFZX. He left the family material in cipher and proposed testing a two-to-one system (technical note, especially pp. lxxxvii–xci and xcvi–xcvii). His 2011 paper had already printed the first block of 4438. We found no prior reading of these five specific items. The contribution is the match to the family correspondence, the June arrangement and the proposed readings. [Technical note and letters](https://www.academia.edu/65710361/AFIM_Epistolario_de_Don_Francisco_I_Madero_Tomo_2) · [Narváez 2011](https://www.academia.edu/34811643/La_criptograf%C3%ADa_maderista_en_la_revoluci%C3%B3n_mexicana)

A separate Codex session received the ciphertext without the published April digits or a proposed plaintext. It initially predicted that ordinary periodic substitution was unlikely. A period-four/eight search scored on Spanish from *Don Quijote* recovered +2331 as a **decryption** key on 4438b. The key also read 4438a and the beginning of 4439. Applying the same analysis to the two June blocks found +1323. It recovered a planted eight-letter key on four control excerpts of matching lengths. The two sessions used the same model family.

The included independent implementation enumerates all 19,999 distinct four-digit decryption vectors of uniform sign, including zero, using the repository's `es-modern` four-gram model. It recovers the same May 25 and June 18 keys from each intact start, and all 105 letters of an invented control with a different key. On 4438b the best score is −3.157 per four-gram. The best refits on five shuffled copies range from −6.540 to −6.100. These are exploratory controls. The phase with the best score on a whole uncorrected block can differ from its opening phase when a letter has dropped out. This occurs in 4437 and 4441. Scores and literal outputs are in `search-results.txt`.

## Evidence for individual readings

- **4437.** The cipher interrupts the account of Puebla in a letter written from Jalapa. The proposed opening *parte* would encrypt as RDUUG, while the edition starts RDNG. Once the first positional discrepancy is allowed for, the garrison and the verb for sympathizing emerge. A further missing U and extra D account for the return to phase in the second half. The garrison's support is what Madero reports hearing. The cipher does not independently establish the troops' position.
- **4438.** The decoded reference to *Centinela* is exact. On May 24 Madero explicitly discussed Gustavo's purchase of the Monterrey newspaper and proposed moving its rotary press to Mexico City (pp. 1761–62). The plain May 19 letter also discusses the two possible Sundays for a trip. These documents support *rotativa* and the scheduling context. The telegram gives *esta* after the demonstration, read here in the sense of “here,” and uses the spelling *express*.
- **4439.** The continuous decode gives VARIOSREGIMIENTOS, CAMINOHESABIDO and the beginning of SIMPATIZAN. The edition repeats NXSGW and adds S to one copy. Removing the six excess characters in the proposed forward alignment restores the phase for the conclusion. No insertion has been made for the articles or prepositions that a prose rendition might supply.
- **4440.** The imprisonment and the words INDECOROSO and ENTABLAR are supported by the aligned text. The largest repair is in the middle of *inconveniente*. The reconstruction *Vásquez* costs one fewer edit than *Vázquez*. The edition elsewhere identifies the political figure as Francisco Vázquez Gómez. His surname is bracketed in the reading. Madero’s June 30 letter directly to the doctor discusses negotiations and describes the reserve he will maintain while imprisoned. It repeats the words *mientras me encuentre preso* (pp. 1830–33).
- **4441.** The cipher's unaltered ending identifies Zirión Saravia y Cía. The same firm appears as a postal intermediary elsewhere in the volume, including p. 1557. On June 15, Madero wrote directly to **Rafael Martínez** from the Monterrey penitentiary, sending the same two documents for publication in *El Constitucional*. On June 16, Elías de los Ríos sent copies to Manuel Vargas Ayala for printing (pp. 1817–20). Madero’s July 4 letter to Vázquez Gómez says he referred *El País* to Rafael Martínez for the Díaz letter (pp. 1841–42). Together these identify the probable journalist. The June 20 cipher gives only a damaged surname, requiring two substitutions. The forename belongs in the annotation. [Edition, June 15, June 16 and July 4](https://www.academia.edu/65710361/AFIM_Epistolario_de_Don_Francisco_I_Madero_Tomo_2)

## Transcription doubts

- DCPGJ (4437) - read: DCPGJ in the 2021 edition; checked: image (none: the leaves are not online), decode, transcription (2018 excerpt); open. The catalogue records DEPGJ in a 2018 excerpt. The proposed sentence scores six edits with C and seven with E. The manuscript reading stays open.
- NXSGW NXSGWS (4439) - read: both groups as printed; checked: image (none: the leaves are not online), decode, transcription (edition only); open. The alignment tests a duplication and an additional S. Both groups remain in the ciphertext file.
- All other discrepancies (every `^` in the six alignment files) - read: the alphabetic text printed in the edition; checked: image (none: the leaves are not online), decode, transcription (edition only); every such word stays a hole. The per-block alignments mark every letter requiring a change for the proposed reading. The manuscript images were unavailable, so the original encipherer, telegraph operator, copyist and printed transcription cannot be distinguished as the source of an individual discrepancy.

## Remaining gaps

- Opening of 4437 and all bracketed words in the six Spanish files - blocker: needs-physical-access. The opening and damaged segments have plausible reconstructions. Collating caja 18 or an independent photograph would distinguish competing letter forms and clarify where disruptions arose.

## Escalation

- [x] siblings — compared both May 25 wires, both June wires and the published April cryptograms.
- [x] clear-pages — compared the nearby unenciphered letters about the press, manifesto, and letter to Díaz.
- [x] known-keys — applied the published April cycle in both directions, tested its phase and the June digit arrangement.
- [x] print — checked the annotated volume, the earlier 2011 study, project vetting, and searches for the proposed phrases.
- [x] key-rebuild — repeated blind recovery with a numerical key search and the project model.
- [x] retry — re-encrypted every editorial reading and retained all mismatches and the source variant.

## Reproduction

From the repository root, run `python targets/madero1910/replay.py` for the alignments, counts, source digests, and published April controls. Run `python targets/madero1910/key_search.py` with NumPy installed to repeat the search and controls. The first shared-model run fetches the corpus. The edition's group hashes match the six digests in the project's original Americas sweep.

## Maintainers' review (round 33, 10 Dec 2026)

Checked by Claude (Opus 5.5) for the maintainers, from the PR files and the edition's printed groups as filed.

- **Key.** An independent script applies the 27-letter Gronsfeld rule: it reproduces Narváez's two worked examples
  (SALIO -> UDÑJQ under +2331, FELIXDIAZ -> DBIHVAFZX under -2331) and the literal decryptions of 4437, 4438a and 4440
  in the alignment files. 4438a reads *...inmediatamente por express ... tipo comprado Centinela* straight off the key.
  The key is not fitted to these texts: 2331 and both signs are Narváez's (April 1910, other correspondents); only the
  June order 1323 was found here, by the ciphertext-only search, and it is the same four digits.
- **One key, one folder.** +2331, -2331 and -1323 are one system (Narváez's 2331 cycle on the 27-letter alphabet, sign
  and digit order varying by message), so the five items stay together. Not the same key as `../madero1911/` (the 1911
  R. Domínguez digraphic sheet) or `../mccarty1911/` (the Clave G.A. card). Brice Dudout's comment on PR #1677 (10 Dec
  2026) reports that the 2331 and 1323 cycles, both signs, all four phases, give no signal on the still-open May 1911
  pieces 7104, 7107 and 7108 (pre-registered, DigiCert stamp 10 Dec 2026 07:19 UTC; 0.299 on 345 letters against a
  best of 0.557 for 200 random cycles); his files are not in this repository. Our reading: the 1911 sheets are digraphic
  and belong to other keys; nothing in either folder moves.
- **Replay.** A `docs/_replay.py` adapter was added to `replay.py`; the phase for each printed letter is the one the
  forward alignment gives it. 474 of 511 printed letters exact, 37 marked, 0 unmarked; 50 of 79 words come out exact
  and the reading brackets 31 of them, so the count stays the contributor's conservative 48 of 79.
- **Count.** By document: 4437 4 of 9, 4438 13 of 23, 4439 6 of 9, 4440 13 of 18, 4441 12 of 20; 48 of 79 (60.8%).
  Read in part. Under 80%, so not the open-avenues tier; written up as read in part because every hole is a printed
  letter that only the original leaves can settle (needs-physical-access; the archive's leaves are not online and no
  image was used). A hole caused by the encipherer would stay a hole after collation.
- **Prior art.** No reading of these five items found (Narváez 2021 lists them as unresolved; 2011 prints the first
  block of 4438 without a reading). `conditions.prior_solution.exists` set to "no".
- Not checked here: the edition's pages themselves (the printed groups were taken from the PR and match the catalogue's
  SHA-256 digests); the documentary parallels cited for 4438 and 4441 (pp. 1761-62, 1817-20, 1841-42).
- The related letter of 15 December 1910 to Sara Pérez (issue #1678) is a different cipher (the 2331 and 1323 cycles
  give no reading; its letters split into two position classes) and is filed as a lead, not here.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Archivo de Don Francisco I. Madero, SHCP, caja 18, f. 328, 4438b, 25 May 1910](https://www.ww1ciphers.com/m/4206). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 100% letter for letter. State kept: the printed letters differ from the output of the key in the bracketed words.
- [Archivo de Don Francisco I. Madero, SHCP, caja 18, f. 492, 4441, 20 June 1910](https://www.ww1ciphers.com/m/4209). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 100% letter for letter. State kept: the printed letters differ from the output of the key in the bracketed words.

## Credit order (2 January 2027)

At George Lasry's request (R0012 of `research/ww1ciphers_lasry_2027-01-02/requests.md`): the letter of 15 December 1910 (catalogue 7281) was read by Tarruck Wheeler, and independently by George Lasry, in December 2026 with the card of the "clave de Dallas"; minimumnz identified the letter. The entry is closed.

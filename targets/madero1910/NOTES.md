# Five campaign letters and telegrams in the Madero archive, May–June 1910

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

Re-encryption matches **471 of 511 printed letters**. It takes 49 single-character insertions, deletions or substitutions across the six blocks. Minimum edit counts include letters missing from the edition, so they need not equal the number of unmatched printed letters. As a conservative lower bound, **48 of 79 Spanish words** agree throughout their aligned lengths, accounting for 269 of the printed letters. Similar-looking reconstructions such as *guarnición* require a local repair and count as doubtful. The historical evidence supports several more words than this mechanical lower bound.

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

- DCPGJ (4437) - read: DCPGJ in the 2021 edition. The catalogue records DEPGJ in a 2018 excerpt. The proposed sentence scores six edits with C and seven with E. The manuscript reading stays open.
- NXSGW NXSGWS (4439) - read: both groups as printed. The alignment tests a duplication and an additional S. Both groups remain in the ciphertext file.
- All other discrepancies - read: the alphabetic text printed in the edition. The per-block alignments mark every letter requiring a change for the proposed reading. The manuscript images were unavailable, so the original encipherer, telegraph operator, copyist and printed transcription cannot be distinguished as the source of an individual discrepancy.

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

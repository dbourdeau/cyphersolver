# Roberto V. Pesqueira to Venustiano Carranza ("Sonpre"), Oct–Nov 1914 (`pesqueira1914`)

Status: read in part. 60 of 67 cipher words (89.6%) follow from the key and the transcription (29 October 1914: 5 of 7; 3 November 1914: 55 of 60). An independent solution; the key was first recovered by Daniel Bourdeau on 23 December 2026 (see Prior work).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Catalogue:** `#13045`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - exp. XI/481.5/293, vol. 1, PDF pp. 256 and 262 (29 October 1914, Laredo / Douglas, Ariz.);
  - exp. XI/481.5/31, vol. 1, PDF pp. 242–244 (3 November 1914, Piedras Negras to Puebla).
- **Correspondents:** Roberto V. Pesqueira → Venustiano Carranza.
- **Cipher system:** 6-column columnar transposition in blocks of 30 letters (5 rows × 6 columns, or 33–34 letters in 6 rows × 6 columns), signaled by the key indicator *SONPRE*. Plaintext is written left-to-right into 6 columns and transmitted by reading columns in order **`2, 3, 4, 1, 6, 5`** (decrypting permutation **`4, 1, 2, 3, 6, 5`**, 0-indexed `(3, 0, 1, 2, 5, 4)`), with trailing `X` padding to complete 30-letter blocks.

## Prior work

Catalogue `#13045` (`vetting.key_held`) records that Daniel Bourdeau / the `cyphersolver` project recovered the transposition key during source screening on 23 December 2026 and held an unpublished draft reading. The present target is an independent re-solution and full write-up (transcription, mechanical replay, exhaustive `6!` statistical control, reading, and translation), filed without `first_break`.

## External corroboration

PDF p. 256 of exp. XI/481.5/293 preserves a contemporary partial decipherment of the 29 October 1914 telegram (*"Señor Cole telegrafíome ofreciendo ayuda EXPRESI DOSTE ROT XEVEL"*), confirming the first block (*Señor Cole telegrafíome ofreciendo*) and showing that the 1914 clerk failed on the second block (*ayuda ex-presidente Roosevelt*) due to two dropped letters in telegraph transmission.

## Coverage and verification

- **Transcription:** 396 cipher letters in 13 blocks (2 in the telegram of 29 October, 11 in that of 3 November).
- **Letters read again (review of PR #4699, an AI agent, 28 December 2026):** All 13 groups of six columns were compared with the scan by an AI agent. The typed telegram of 29 October (PDF p. 262) has no difference. In the handwritten sheets of 3 November (PDF pp. 242-244) 14 letters were corrected. A second AI copy, made without the key, agrees with ten of them; the other four are u/n or in/m, which this hand writes alike, so there the sense decides. A person should still look at these letters.
- **Mechanical replay:** `docs/_replay.py pesqueira1914 --check`: 66 of 75 words exact, 9 marked, none unmarked. The replay cuts words at the ends of the blocks and counts the filler; joined, there are 67 words with 7 holes.
- **Statistical control:** `control.py` tries all `6! = 720` orders of the columns on the `es-modern` 4-gram model: real = -2.447673, others mean = -4.415859 (sd = 0.281356), z = +7.00, rank 1 of 720, p = 0.001389.

## Words with a slip

- 29 October: *ofre[c]ie[nd]o* (settled by the clear copy of the time, PDF p. 256), *expresid[en]te*, *ro[os]evel[t]* (letters lost on the wire).
- 3 November: *sospe[c]hoso*, *pu[e]s*, *obedecer[a]n*, *Gutierre[z]*, *[q]ue*.

## Transcription doubts

- four letters u/n or in/m (3 November, PDF pp. 242-244) - read: by the sense; checked: image, decode, transcription; this hand writes them alike, and the second AI copy, made without the key, has the other letter.
- ten more letters of the same sheets, corrected in the review - read: as in ciphertext.txt; checked: image, decode, transcription; the second copy agrees.

## Remaining gaps

- Seven words with a wrong or missing letter (*sospechoso, pues, obedecerán, Gutiérrez, que* of 3 November; *expresidente, Roosevelt* of 29 October) - blocker: no-key-material; copyist errors on the received sheets; no other copy of these lines is known here.

## Escalation

- [x] siblings: both telegrams with the word SONPRE are here.
- [x] clear-pages: PDF p. 256 of exp. 293 has the first half of the telegram of 29 October in clear.
- [x] known-keys: compared by script with the key files of the repository; none is the same.
- [x] print: one web search on Roberto Narváez; nothing on this telegram. The book of 2019 and the article of 2025 were not checked.
- [x] key-rebuild: the order of the columns is complete.
- [x] retry: all 13 blocks were compared with the scan again.

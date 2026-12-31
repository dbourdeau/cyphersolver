# Notes — `escontria1902` (Catalogue 11347)

Status: read. 27 of 27 cipher words: 24 from the key alone (88.9%), 3 with a slip or a doubtful group given by the contemporary typed copy of the same telegram, DLI.34.6728.1 (rule of issue #4889, recount of 30 December 2026)

30 December 2026: set to read by the rule of issue #4889 (words given by a clear copy of the same message count).

## Document & Source
- **Cipher telegram**: CEHM-Carso, Fondo DLI (Archivo del General Bernardo Reyes), `DLI.34.6727.1` (`https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/34/6727/1/DLI.34.6727.1.0001.jpg`, 1,769 x 2,857 px). Telégrafos Federales *Mensaje Oficial* form, Potosí to Mexico City, 28 January 1902, to `C. Ministro Guerra` (Gen. Bernardo Reyes), signed `Blas Escontría` (Governor of San Luis Potosí).
- **Contemporary clear copy**: CEHM-Carso, Fondo DLI, `DLI.34.6728.1` (`https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/34/6728/1/DLI.34.6728.1.0001.jpg`, 2,957 x 1,471 px), a contemporary typewritten Spanish decipherment filed directly after the cipher form.

## Blind Transcription & Line Verification
- Exact cipher line count verified on `DLI.34.6727.1.0001.jpg` before freezing: **20 lines**, **174 cipher groups** (plus clear-text Spanish connecting words).
- All 174 cipher groups were independently transcribed from native top/bottom half crops of `DLI.34.6727.1.0001.jpg` and frozen (`SHA-256: 84dee97523822477545301d9ba416aa98f4f3063a029a468556fb84177f0164f`) **before** fetching or viewing `DLI.34.6728.1`.
- Comparison with `agp1p7`'s earlier raw transcription in `targets/diaz1886/agp1p7_extension_1889_1909/alt_keys_catalog.md`: exact agreement on **172 of 174 groups (98.9%)**. The only two differences are:
  1. `L01` group 9: read `89` here vs. `59` by `agp1p7` (the single nomenclator code for `Sr. Presidente`).
  2. `L11` group 7: read `19` here (`e` in `imprenta`) vs. `17` by `agp1p7` (confirmed `19` = `e` by `DLI.34.6728.1`).
- Three faint pencil clear-text Spanish connectors (`lo de la` on L06, `ni` on L12, `a` on L16) were aligned against `DLI.34.6728.1` as non-cipher anchors; zero cipher groups were modified after freezing.

## Key Structure (`1–64` Contiguous-Block Homophonic + Nomenclator `89`)
Extracting the cipher-to-plaintext alignment from `DLI.34.6728.1` recovers **44 distinct codes** (43 letter homophones in `1–64` plus `89` = `Sr. Presidente`) with **zero conflicts** across all 174 tokens. The letter codes occupy clean contiguous numerical blocks:

| Block | Plaintext | Block | Plaintext |
| :--- | :--- | :--- | :--- |
| `1` | `y` | `35–36` | `z` |
| `5–6` | `t` | `37–39` | `o` |
| `9–10` | `u` | `43` | `q` |
| `12` | `v` | `44–46` | `a` |
| `13–14` | `r` | `49–50` | `c` |
| `15–17` | `s` | `51–52` | `d` |
| `18–20` | `e` | `53–55` | `m` |
| `23` | `f` | `56–57` | `l` |
| `25` | `g` | `60–61` | `n` |
| `26–28` | `i` | `62–63` | `p` |
| `30` | `j` | `64` | `x` |

The unused gaps (`2–4`, `7–8`, `11`, `21–22`, `24`, `29`, `31–34`, `40–42`, `47–48`, `58–59`) correspond to unattested Spanish letters (`b`, `h`, `k`, `ñ`, `w`) and additional homophones or nomenclature slots.

## Mechanical Replay & Discrepancies
**Count.** 27 cipher words, 24 from the key with nothing supplied (0.889). The one-digit slip rule is not used, because the key is rebuilt here from the clear copy.

**Recount of 30 December 2026.** A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889). DLI.34.6728.1 is such a copy: same date, addressee and signature, and the same words from *Contesté* to *Juez*. It was opened again; it has *mostrarle*, *Distrito* and *dispuesto*, each between the same neighbours as in the cipher ([table](clear_words_2026-12-30.tsv)). So 27 of 27 words are read, 24 of them by the key alone. The marks in the reading stay: they show what the key does not give. The key was taken from this same copy, so the count says that the text is known, not that the key is proved by it.

`docs/_replay.py escontria1902 --check` reproduces the reading with **0 unmarked differences**:
- **Words**: 24/27 exact (88.9%), 3 marked.
- **Units**: 172/174 exact (98.9%), 2 marked, 0 open codes.
- The three marked words are:
  1. `L02` `54 39 17 18 13 45 14 56 20` -> `moserarle` (`mos[t]rarle`): the 1902 telegraph clerk wrote `18` (`e`) where `6` (`t`) belongs.
  2. `L03–L04` `52 27 16 6 14 5 39` -> `distrto` (`Distr[i]to`): the telegrapher omitted the second `i` (11 groups for `Juez Distrto`, matching `agp1p7`).
  3. `L15` `57 26 15 63 10 18 17 6 37` -> `lispuesto` (`[d]ispuesto`): the group is `57` (`l`) in the blind transcription and in `agp1p7`'s; the clear copy wants `51` (`d`) and the image does not settle it (see Transcription doubts), so `57` stays and the letter is marked.

## Negative Test on the Other Three Alt-Key Reyes Telegrams
Per the one-key rule, the recovered 1902 table was tested mechanically on the three other alt-key telegrams split from catalogue 1460:
- `DLI.25.4925.1` (catalogue `11290`, Berriozábal, 9 Sep 1896, range `3–62`): 0% Spanish words; uses codes `3, 4, 8, 11, 24, 29, 31, 42, 47, 58, 59` absent from Escontría's table.
- `DLI.28.5406.1` (catalogue `11345`, from Limantour, not Díaz, 7 Dec 1898, range `0–584`; key rebuilt in `targets/limantour1898`): 3-digit system, 0% Spanish words.
- `DLI.34.6603.1` (catalogue `11346`, Díaz, 17 Mar 1901, range `10–99`): 0% Spanish words; heavy use of `65–99`.

## Transcription doubts
- 89 (L01, group 9) - read: 89; checked: image, decode, transcription; the upper bowl is looped on the enlarged image; `agp1p7` read 59; the clear copy has *Sr. Presidente* for this one group, so the value does not depend on the digit
- 18 (L02, group 6) - read: 18; checked: image, decode, transcription; clear on the image and the same in `agp1p7`; the clear copy has *mostrarle*, which wants 5 or 6 (t): a slip on the form, marked mos[t]rarle
- 57 or 51 (L15, group 2) - read: 57; checked: image, decode, transcription; not settled: the clear copy wants d (51), the blind transcription and `agp1p7` both have 57, and W. L. L. Williams V, shown the sign beside a clear 7 and a clear 1 from the same form, could not tell (21 Dec 2026); left as 57, marked [d]ispuesto

## Remaining gaps
No word is open. Two points about the form itself stay open:

- [d]ispuesto (L15, group 2: 57 or 51) - blocker: illegible; the last digit cannot be told on the largest image served; the word is in the clear copy
- mos[t]rarle (L02) and Distr[i]to (L03-L04) - blocker: needs-physical-access; slips on the received form; only the sender's draft, not known to survive, could show what was meant to be sent

## Escalation
- [x] siblings: the other three alt-key Reyes telegrams (DLI.25.4925.1, DLI.28.5406.1, DLI.34.6603.1) tested with this table; none reads
- [x] clear-pages: the contemporary typed copy DLI.34.6728.1 found and used
- [x] known-keys: the diaz1886 key (150-6300) does not cover these numbers
- [x] print: the studies in PRIOR_ART.md print no key or reading of this telegram
- [n/a] key-rebuild: the key comes from the full clear copy
- [x] retry: the three marked words were looked at again on the image; none changed

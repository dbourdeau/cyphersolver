# Besieged Osnabrück, 13 August 1633 (`BSB Munich Clm 10415`, fol. 161r; Catalogue `#2184`) — First Break (Ciphertext-Only)

## 1. Summary & Archival Source

- **Catalogue entry:** `#2184` (previously unread; also highlighted as an undeciphered 1633 puzzle by the *Osnabrücker Geschichtsblog* / Historischer Verein Osnabrück).
- **Shelfmark:** Munich, Bayerische Staatsbibliothek, `Clm 10415` (*Collectio Camerariana* vol. 65), n. 58, fol. 161r (`MDZ bsb00116463`, scan 329; verso scan 330 blank).
- **Date & Provenance:** *"Datum Raptissime Osnabrugi 1633. 13 Aug."* — written in haste inside Catholic-held **Osnabrück** on the day Swedish-Lüneburg forces under Field Marshal **Dodo von Knyphausen** and Duke **Georg of Braunschweig-Lüneburg** surrounded the city, addressed to Prince-Bishop **Franz Wilhelm von Wartenberg** (fled to Münster/Cologne) and signed **`C. L.`** Almost certainly intercepted by the besieging Swedish army and transmitted to Swedish ambassador Ludwig Camerarius's archive.
- **Prior decipherment:** None (aside from two faint pencil scratches *"hoste"* above L02/L22 by a later hand).

---

## 2. Cipher System (20-Symbol Latin Monoalphabetic + 4 Standalone Code Words)

The 27 framed cipher lines preserve exact word spaces (135 words, 785 segmented tokens). Trailing `0` combines with a preceding digit to form two-digit consonant symbols (`10, 20, 30, 50, 60, 70, 90`), while `1–5` encode the five vowels in strict numerical order (`1=a, 2=e, 3=i, 4=o, 5=u`) and Greek/Latin signs supply the remaining consonants:

| Plaintext | Cipher token | Category | Plaintext | Cipher token | Category |
|---|---|---|---|---|---|
| `a` | `1` | vowel | `m` | `60` | consonant |
| `e` | `2` | vowel | `n` | `70` | consonant |
| `i` | `3` | vowel | `p` | `a` (and `u` ×2) | consonant |
| `o` | `4` | vowel | `q` | `B` (`β`) | consonant |
| `u` / `v` | `5` | vowel | `r` | `g` (`γ`) | consonant |
| `b` | `10` | consonant | `s` | `d` (`δ`) | consonant |
| `c` | `20` | consonant | `t` | `e` (`ε`) | consonant |
| `d` | `30` | consonant | `x` | `90` (`90`/`q0`) | consonant |
| `f` | `L` | consonant | — | `110, 120, 170` | 3-digit function-word codes |
| `g` | `7` | consonant | — | `250100` (×2) | commandant name code |
| `h` | `P` (`π`) | consonant | | | |
| `l` | `50` | consonant | | | |

---

## 3. Verification (Dual Blind Transcription + RFC 3161 Split-Half + `docs/_validate.py`)

1. **Dual blind visual transcription (AI sessions)** (`blind_reader_A.txt`, `blind_reader_B.txt`): two independent AI vision sessions transcribed all 27 lines purely visually (`1,001 / 1,011` characters = **99.01%** raw agreement, 135/135 word alignment; the 6 single-character discrepancies were adjudicated visually at 6× zoom by AI; no human has yet compared individual signs against the MDZ scan — see `NOTES.md`).
2. **100% blind ciphertext-only split-half RFC 3161 holdout (`verification/RESULT_v1.json`):**
   - A fully automatic simulated-annealing solver using Cyphersolver's `lang/la-letters` model ran **strictly on the first half (`L01–L13`, 380 letter tokens, 20 distinct symbols)** with **zero human seeds**, recovering all **20 / 20** letter mappings automatically (`score = -834.08`).
   - That machine-recovered `verification/key_v1.tsv` was frozen together with the untouched second half (`verification/holdout_L14_L27.txt`, 402 tokens) and Cyphersolver's built-in Latin lexicon (`verification/lexicon_la_v1.txt` from `lang/lexicons/la.json.gz`), stamped with DigiCert RFC 3161 (`2026-12-13T19:23:22Z`), committed (`b04cb11d386`), and pushed before running `measure.py`.
   - **Result (`RESULT_v1.json`):** **`coverage = 0.9851`** (`396 / 402`), **`lex score = 0.8056`** vs 200 shuffled controls (best `0.1515`, mean `0.0501 ± 0.0343`, **`z = +22.05`**, `0/200`, `p <= 0.005`, bar `0.45`) → **`VALIDATED`**. *(Note: the RFC 3161 stamp proves the frozen files existed unchanged before `measure.py` ran; it does not prove human visual verification of the scan.)*
3. **Independent full-letter 4-gram & overfitting validation (`docs/_validate.py osnabruck1633`):** `PASS` on all 778 letter tokens (`0%` polyphony; see `profile.json`).

See [`reading_en.md`](reading_en.md) for the full diplomatic Latin reading, English translation, and historical commentary.

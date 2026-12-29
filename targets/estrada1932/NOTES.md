# estrada1932: Genaro Estrada, Madrid, to General Plutarco Elías Calles, 2 April 1932 (Catalogue 11829)

Status: read

FAPECFT, Archivo Fernando Torreblanca, Fondo Plutarco Elías Calles, inventory 560 (1), fol. 27, [UNM fapecft item 8336, PDF p. 27](https://econtent.unm.edu/digital/api/collection/fapecft/id/8336/download#page=27) (catalogue 11829). Radiogram no. 128 sent from Madrid via Radiomex on 2 April 1932, 17 cipher groups (90 raw letters = 85 enciphered letters), signed in clear *"Afectuosamente. Estrada."*

> Riva Palacio [suplícale] informarle si puede alcanzarlo en México, saliendo él de aquí veintidós abril.
>
> *Riva Palacio begs you to inform him whether he can meet you in Mexico, leaving here on 22 April.*

**Ciphertext-only break on the UNM scan.** Catalogue 11829 notes that a contemporary decipherment exists in the El Colegio de México Calles archive (PDF p. 16). We did not consult or open that copy (El Colegio de México is closed to agents); the key and reading here were recovered strictly from the bare UNM scan (`8336` p. 27) by simulated annealing with a Spanish 4-gram model.

**Measured count:** **14 of 15 cipher words (93.3%)** exact from `key.tsv` alone; **15 of 15 words (100%)** with one single-letter slip repaired (`DCVOP` yields `OSUBL` under `O = B`, where `W = P` gives `OSUP[L]` = `[suplícale]`). Counts as `read` under the repository's short-text floor (fewer than 40 cipher words, at most 2 holes: 1 hole in 15 words). `docs/_replay.py estrada1932 --check` reports 0% unmarked differences.

[Spanish](reading.md) · [English](translation.md) · [Transcription](transcription.txt) · [Output](decryption.txt) · [Key](key.tsv) · [Decode](decode.py) · [Controls](control.py)

## How the cipher works

The radiogram uses a homophonic monoalphabetic substitution over Spanish without spaces, transmitted in blocks of **5 plaintext letters per group** (17 × 5 = 85 plaintext letters).

Most plaintext letters map to a single cipher letter (`M = A`, `S = E`, `K = I`, `D = O`, `P = L`, `F = R`, `C = S`, etc.). Three letters also carry `I`-prefixed two-letter homophones, which is why exactly five groups on the sheet have six typed letters instead of five:

- `IE = C` (1×, alongside `R = C` 3×): `MPMIEK` = `M P M IE K` → `A L A C I`
- `II = D` (1×, alongside `L = D` 3×): `BIIDSP` = `B II D S P` → `N D O E L`
- `IN = L` (3×, alongside `P = L` 6×): `ZMFINS` → `M A R L E`, `LSMINR` → `D E A L C`, `INDSBZ` → `L O E N M`
- Single-letter `N = N` (1× in `MNHMF` = `A N Z A R`, alongside `B = N` 4×).
- Single-letter `I = V` occurs only before `M` (`FKIMW` = `R I V A P`) and `S` (`KISKB` = `I V E I N`), never before `E`, `I`, or `N`, making tokenization prefix-free and unambiguous.

Worked opening groups (`FKIMW MPMIEK DCVOP KRMPS`):

| Group | Tokenized cipher units | Plaintext | Words |
|---|---|---|---|
| `FKIMW` | `F` `K` `I` `M` `W` | `R I V A P` | `RIVA P...` |
| `MPMIEK` | `M` `P` `M` `IE` `K` | `A L A C I` | `...ALACI...` |
| `DCVOP` | `D` `C` `V` `O` `P` | `O S U B L` | `...O SU[P]L...` |
| `KRMPS` | `K` `R` `M` `P` `S` | `I C A L E` | `...ICALE` |

## Ciphertext-only recovery and controls

1. **Raw 90-letter simulated annealing:** Running a 4-gram Spanish monoalphabetic solver on the raw 90 letters (before identifying the three `I`-digraph homophones) already scored `-10.3436` per letter against 20 letter-shuffled controls (400 restarts each: max `-11.2036`, median `-11.4835`), immediately exposing `...INFOR...EN MEXICO...DE AQUI...TIDOS ABRIL`.
2. **Exact 85-token homophonic key (`control.py`):** Tokenizing the three `I`-prefixed homophones collapses every 6-letter group to 5 plaintext letters (85 tokens, 24 distinct). Under `key.tsv` (`decode.py --check`), the Spanish 4-gram score clears both 1,000 random keys and 1,000 ciphertext shuffles by more than 2.0 log-prob/letter.
3. **Statistical validation (`docs/_validate.py`):** 85 tokens, 24 distinct types (3.54 tokens/type), reported as too short for `docs/_validate.py`'s full refitting test; `control.py` supplies the matched 1,000-trial controls.

## What was happening

- **Genaro Estrada** (1887–1937), Mexico's Secretary of Foreign Relations from 1927 to January 1932 and author of the Estrada Doctrine, had just taken up his post as **Mexican Ambassador to Spain** in early 1932 during the Second Spanish Republic [1].
- **General Plutarco Elías Calles** (1877–1945), former President of Mexico and *Jefe Máximo* of the Maximato, was serving in early April 1932 as Secretary of War and Navy (*Secretario de Guerra y Marina*, as addressed on adjacent folios `8336` pp. 26 and 28).
- **Riva Palacio** is almost certainly **Carlos Riva Palacio**, former Governor of the State of Mexico and senior Calles political ally (inferred from name, date, and Calles's inner circle [1]), who was in Spain and wished to know whether he could still reach Calles in Mexico if he departed Madrid on 22 April 1932.

[1] Biographical context from Mexican Foreign Ministry (SRE) and UNAM historical summaries of Genaro Estrada's 1932 Madrid embassy and Calles's Maximato cabinet; adjacent UNM 8336 folios pp. 25–29 confirm Calles's title and date. Identifying "Riva Palacio" specifically as Carlos Riva Palacio is inferred.

## Who read it before

- **Contemporary office decipherment (Mexico City, April 1932):** Catalogue 11829 records `"read elsewhere: Colmex, Calles archive, contemporary decipherment, PDF p. 16"`. That copy was not consulted here; our reading is an independent ciphertext-only recovery from the bare UNM facsimile (`8336` p. 27), which carries no decipherment on the page or on neighbouring leaves pp. 25–29.
- **No prior target folder** existed in the repository on 29 December 2026. No person has checked our transcription or reading against the scan.

## Transcription doubts

Verified against a 4,400-pixel crop of UNM 8336 PDF p. 27. All 90 typed letters are legible despite light typewriter ribbon ink:

- `DCVOP` (group 3, letter 4 `O`): clearly typed `O` (not `W`), yielding `OSUBL` under `O = B` (confirmed by `MOFKP` = `ABRIL`). Counted as 1 hole (`[suplícale]`) — either a telegraph/encipherer slip for `W = P` or a phonetic `B`/`P` slip - read: DCVOP; checked: image, decode
- `MPMIEK` (group 2): clearly typed `MPMIEK` (not `MMMIEK` as tentatively read at 900 px in the catalogue vetting note) - read: MPMIEK; checked: image, decode

## Remaining gaps

- **`[suplícale]` (`DCVOP`, `O` where `W = P` is expected)** - blocker: needs-physical-access; The `O` is clearly typed on UNM 8336 p. 27; checking the Madrid sending copy or the Colmex contemporary decipherment (PDF p. 16) would confirm whether the slip occurred during encipherment or transmission.
- **Unseen alphabet letters (`G, H, J, K, W, Y` in plaintext; `J, Q, U, X, Y` in ciphertext)** - blocker: no-key-material; These letters do not occur in this 85-letter radiogram.
- **Comparison with the Colmex contemporary decipherment (PDF p. 16)** - blocker: needs-physical-access (El Colegio de México is closed to agents; a human can inspect PDF p. 16 directly to cross-check our independent ciphertext-only reading).

No person has checked our transcription or reading against the scan.

## Escalation

- [x] siblings — scanned all 120 pages of UNM 8336 by Vision OCR; no other Estrada radiogram or clear decipherment appears in this volume (pp. 25–29 inspected as images)
- [x] clear-pages — no decipherment on p. 27 or neighbouring pages
- [x] known-keys — tested against `relaciones1927`, `calles1927`, `enriquez1932`, `cardenas1935`, `galvan1923` and 15+ other Mexican letter keys in `targets/`; none fits
- [x] print — repository (`targets/`, `research/`, `catalogue.json`) and web searches checked; no printed text of this radiogram located
- [x] key-rebuild — recovered ciphertext-only via 4-gram simulated annealing and prefix-free tokenization of `IE`, `II`, `IN` (`control.py` passes both 1,000-trial nulls)
- [x] retry — 4,400-pixel crop checked; corrected catalogue vetting note's tentative `MMMIEK` to `MPMIEK`

Source file: UNM FAPECFT item 8336 PDF (120 pages, SHA-256 `05497b9731f8aae45a947409f9426a80c6ff80c06f227fc85637fc2a238b5783`), downloaded from the public UNM Digital Repository download link at slow single-thread pace. No images are committed.

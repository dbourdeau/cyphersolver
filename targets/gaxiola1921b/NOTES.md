# gaxiola1921b: Ignacio P. Gaxiola (New York) to Álvaro Obregón, nos. 2–4, 2 April 1921 (HIJODEPUTA transposition)

Status: read

Three five-letter cipher telegrams sent by Ignacio P. Gaxiola from New York to Mexican President Álvaro Obregón on 2 April 1921 in the ten-column **HIJODEPUTA** block transposition, preserved in the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT), Fondo Álvaro Obregón, inventory 49 (2), [UNM fapecft item 5825](https://econtent.unm.edu/digital/collection/fapecft/id/5825). Each telegram survives in **two cable transmissions** via the Compañía Telegráfica Mexicana (Galveston), with **three Galveston repeat-back service correction slips** (pp. 13–15) and **three contemporary Presidencia office decipherments** (pp. 4, 6, 9).

**Already deciphered at the time.** The Presidencia office deciphered all three telegrams on receipt (minutas on pp. 4, 6, and original on p. 9; Torreblanca's acknowledgment on p. 11 reads *"Enterado tus mensajes dos, tres y cuatro"*). What had never been identified or explained before is the cipher key itself: the replacement keyword announced in English inside Gaxiola's earlier CENTAURO telegram no. 1 ([gaxiola1921](../gaxiola1921/NOTES.md)) as **`SON OF PROSTITUTE`** — Spanish **`HIJODEPUTA`**. Moreover, `derive_key.py` recovers the exact ten-column permutation `[4, 5, 6, 7, 2, 3, 8, 10, 9, 1]` ciphertext-only via bigram hill-climbing without using no. 1 or the contemporary minutas.

| Telegram | Transmissions & slips (UNM 5825) | Minuta | Groups | Cipher words | Exact (two copies combined) | Reading / Translation |
|---|---|---|---:|---:|---:|---|
| No. 2 (relay 30) | p. 12 (f. 86), dup p. 5 (f. 79), slip p. 13 | p. 4 (f. 78) | 70 | 59 | 58 (98.3%) | [Spanish](reading/no2_1921-04-02.md) · [English](translation/no2_1921-04-02.md) |
| No. 3 (relay 25) | p. 3 (f. 77), dup p. 16 (f. 90), slip p. 15 | p. 6 (f. 80) | 70 | 59 | 57 (96.6%) | [Spanish](reading/no3_1921-04-02.md) · [English](translation/no3_1921-04-02.md) |
| No. 4 (relay 35) | p. 7 (f. 81), dup p. 8 (f. 82), slip p. 14 | p. 9 (f. 83) | 40 | 38 | 37 (97.4%; 38 with period *eficases*) | [Spanish](reading/no4_1921-04-02.md) · [English](translation/no4_1921-04-02.md) |
| **Total** | **6 transmissions + 3 slips** | **3 minutas** | **180** | **156** | **152–153 (97.4–98.1%)** | `decode.py --check` |

## How the cipher works

HIJODEPUTA uses the exact same block-transposition procedure as CENTAURO ([gaxiola1921](../gaxiola1921/NOTES.md)), widened from 8 to 10 columns (5 rows × 10 columns = 50 letters per block, padded at the end with `X`).

1. Write the plaintext without spaces into rows of 10 letters under the keyword `H I J O D E P U T A`.
2. Rank the ten letters of `HIJODEPUTA` alphabetically: `A=1, D=2, E=3, H=4, I=5, J=6, O=7, P=8, T=9, U=10`, giving the column order **`4 5 6 7 2 3 8 10 9 1`**.
3. Read each five-letter column top to bottom in numerical order (`G1` = `A`, `G2` = `D`, …, `G10` = `U`) and send the 10 five-letter groups.
4. To decipher a block of 10 groups (`G1 … G10`), place them in order `G4, G5, G6, G7, G2, G3, G8, G10, G9, G1` and read across the five rows.

Worked block — first 10 groups of no. 2 (transmission 1, `5825` p. 12: `ASEIN RACIE ONROE NIDRG UNEVO MSMAS ETRRD DCESL SAGMA OIAAH`):

| Column | G4 (`H`) | G5 (`I`) | G6 (`J`) | G7 (`O`) | G2 (`D`) | G3 (`E`) | G8 (`P`) | G10 (`U`) | G9 (`T`) | G1 (`A`) | Row plaintext |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | `NIDRG` | `UNEVO` | `MSMAS` | `ETRRD` | `RACIE` | `ONROE` | `DCESL` | `OIAAH` | `SAGMA` | `ASEIN` | |
| Row 1 | `N` | `U` | `M` | `E` | `R` | `O` | `D` | `O` | `S` | `A` | `NUMERODOSA` |
| Row 2 | `I` | `N` | `S` | `T` | `A` | `N` | `C` | `I` | `A` | `S` | `INSTANCIAS` |
| Row 3 | `D` | `E` | `M` | `R` | `C` | `R` | `E` | `A` | `G` | `E` | `DEMRCREAGE` |
| Row 4 | `R` | `V` | `A` | `R` | `I` | `O` | `S` | `A` | `M` | `I` | `RVARIOSAMI` |
| Row 5 | `G` | `O` | `S` | `D` | `E` | `E` | `L` | `H` | `A` | `N` | `GOSDEELHAN` |

Joining the five rows yields `NUMERO DOS A INSTANCIAS DE MR CREAGER VARIOS AMIGOS DE EL HAN...` ("Number two. At Mr. Creager's urging, several of his friends have...").

## Ciphertext-only key recovery and verification

`derive_key.py` recovers the ten-column order without using Gaxiola no. 1 or any contemporary minuta:

- **Training corpus:** A Spanish letter bigram model trained strictly on an unrelated telegram (Gaxiola no. 382 in `../gaxiola1921/decryption/gaxiola_no382_1921-03-21.txt`, padding `X` stripped).
- **Result:** Across 30 random-start swap and cyclic-shift hill-climbs on the 360 five-letter groups (all six transmissions of nos. 2–4), the highest-scoring permutation is **`[4, 5, 6, 7, 2, 3, 8, 10, 9, 1]`** (exact `HIJODEPUTA`, score **`-2.6042` log-prob/letter**).
- **Null control:** The same hill-climb on 20 letter-shuffled copies of the same ciphertext (3 starts each) reaches at most **`-3.3975`** (median **`-3.4291`**), more than `0.79` log-prob/letter worse.
- **Direct physical link to the contemporary minutas:** On minuta p. 6 (no. 3), the office typist originally wrote **`besarroleados`** — copying transmission 1's cable slip `B` in `BESARROLLADOS` (`BMOSI` vs `DMOSI`, corrected to `D` in transmission 2) — before writing `desarrollados` in pencil above. That confirms the office deciphered these exact ciphertexts in April 1921.

## What was happening

Sent on 2 April 1921 from New York immediately after Gaxiola's Washington mission (see [gaxiola1921](../gaxiola1921/NOTES.md)), these three telegrams report the close of his first round of informal diplomacy with the new Harding administration [1]:

- **No. 2 (`5825` pp. 12, 5, 4):** Reports that friends of **"Mr. Creager"** — almost certainly Texas Republican national committeeman **Rentfro B. Creager** of Brownsville, Texas (inferred from name, border origin, and Harding friendship) — were lobbying to have him named U.S. ambassador to Mexico, but faced opposition because he came from the border; **"Amigo Frisco"** (**John H. Rosseter**, of San Francisco) considered him unsuitable and expected him to be sent to a smaller Central or South American post instead.
- **No. 3 (`5825` pp. 3, 16, 6):** Reports that as the final outcome of events in Washington no U.S. decision on Mexican recognition could be expected within a month, and that because the remaining details were too sensitive and lengthy for telegraph, Gaxiola proposed returning in person to Mexico City to brief Obregón.
- **No. 4 (`5825` pp. 7, 8, 9):** Reports that **Richardson** would arrive in New York on Sunday (3 April), allowing Gaxiola to depart for Mexico on Tuesday or Wednesday the 6th, and that **Mr. Rosseter** had left for San Francisco that day very pleased with the active and effective work accomplished. On 4 April (`5825` p. 11), Torreblanca wired back acknowledging nos. 2, 3, and 4 and asking Gaxiola to settle the Richardson matter before returning.

[1] All facts from FAPECFT, Fondo Álvaro Obregón, inv. 49 (2), UNM item 5825, PDF pp. 1–16 (folios 75–90). Identification of "Mr. Creager" with Rentfro B. Creager is inferred from his name, border origin, and documented closeness to Harding.

## Who read it before

- **The Presidencia office (Mexico City), April 1921:** Contemporary decipherments on `5825` pp. 4, 6, and 9 (`transcription/no*_contemporary_*.txt`). Minor differences between cipher and minuta: no. 2 minuta writes *Crager* and *Suramérica* where the cipher has `CREAGER` and `SURAMERICANA`; no. 4 minuta writes *Martes y Miércoles* where the cipher has `MARTES O MIERCOLES`.
- **Upstream repository (`research/sweep_2026-12-08_clave_enrique_replay/replay.mjs` and `sweep_2026-12-08_scans1000_unm03`):** Noted the existence of nos. 2–4 on `5825` pp. 3–9, 12, and 16 as separate messages, but misread the key announcement in no. 1 and did not identify or decode `HIJODEPUTA`.
- **No prior printed edition or DECODE entry** was located in repository or web searches. No person has checked our transcriptions or readings against the scans.

## Transcription doubts and cable-transmission differences

Each of the three telegrams was sent twice via Galveston, and the cable company sent three follow-up correction slips (pp. 13–15). Comparing the two transmissions resolves almost every cable error:

- **No. 2 (11 single-letter disagreements between p. 12 and p. 5):** The Galveston slip on p. 13 explicitly corrects group 68 of duplicate p. 5 from `RYMCL` to `RYOCL` (`CENTRO`). Only one slip survives in both copies: `FRISOO` (`O` for `C` → `[Frisco]`) - read: FRISOO, as in both copies; checked: image, decode
- **No. 3 (9 single-letter disagreements between p. 3 and p. 16):** The Galveston slip on p. 15 explicitly corrects `DPROV` (p. 16) to `DPROU` (`SALUDOLO`). Last group of p. 3 has a pencil `2` over the third letter (`EO?AO`); duplicate p. 16 clearly reads `EOZAO` (`MEREZCA`). Two errors survive in both copies: `[mi]` appears as `MS` (p. 3) and `TI` (p. 16), and `[regresar]` has a doubled initial `R` (`DEBERRREGRESAR`) in both copies. Cipher uses `I` for `Y` (`ESA I PONERLOS`) - read: MS and TI, DEBERRREGRESAR, as typed; checked: image, decode
- **No. 4 (9 single-letter disagreements between p. 7 and p. 8):** The Galveston slip on p. 14 explicitly corrects duplicate p. 8's `AAIMO` to `AAIOO` (`LO CUAL`) and `EMDTE` to `EODTE` (`MARTES O MIERCOLES`). Duplicate p. 8 also drops a letter in group 26 (`OCFV` vs p. 7's `OCFIA`). Combining the two copies yields 38 of 38 words cleanly, with period Mexican spelling `EFICASES` (*eficaces*) - read: as in the copy that fits the slip of p. 14; checked: image, decode

## Remaining gaps

- **Three shared transmission/encipherment slips (`[Frisco]` in no. 2; `[mi]` and doubled `R` in `[regresar]` in no. 3)** - blocker: needs-physical-access; All three appear identically (or corrupted in both copies) on both surviving cable forms and are settled by the contemporary minutas on pp. 4 and 6; only Gaxiola's original New York enciphering worksheet could show whether they occurred during encipherment or transmission.

No person has checked the transcriptions or readings against the scans.

## Escalation

- [x] siblings — linked to the CENTAURO companion folder [gaxiola1921](../gaxiola1921/NOTES.md), whose telegram no. 1 (`5825` p. 1) announces this key
- [x] clear-pages — contemporary office minutas on `5825` pp. 4, 6, and 9 transcribed and compared word for word; Galveston correction slips on pp. 13–15 checked
- [x] known-keys — CENTAURO (8-column) tested and ruled out on nos. 2–4 before applying 10-column `HIJODEPUTA`
- [x] print — repository (`targets/`, `research/`, `catalogue.json`) and web searches checked; no printed reading or prior identification of `HIJODEPUTA` located
- [x] key-rebuild — `derive_key.py` recovers the exact 10-column key `[4, 5, 6, 7, 2, 3, 8, 10, 9, 1]` ciphertext-only, beating 20 shuffled controls
- [x] retry — both transmissions of each telegram transcribed from 200–300 dpi and verified against 4,400-pixel renders

Source file: UNM FAPECFT item 5825 PDF (63 pages, SHA-256 `86e5518175306ef2ec43585ac043d1e846cd58687f0f72ec02a8d71a6c92dc84`), downloaded from the public UNM Digital Repository download link at slow single-thread pace. No images are committed.

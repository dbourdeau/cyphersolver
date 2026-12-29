# beltran1915mar: Teódulo R. Beltrán, San Antonio, to Venustiano Carranza, Veracruz, 24 March – 14 April 1915 (catalogue #10744)

Status: **read** under the short-text floor (1 hole in 17 cipher words across three telegram confirmations: **16 of 17 cipher words, 94.1%**, and **91 of 92 cipher letters, 98.9%**; image-only count is also **16 of 17**, with zero doubtful letters).

**Not a first break (`first_break: false`).** Daniel Bourdeau first recovered this reciprocal letter-pair alphabet ciphertext-only on 23 December 2026 from `XXI.34.3629.1` (catalogue #10744) and `XXI.39.4186.1-2` (`research/hunt_2026-12-23/cehm4/held.json`), then completed pair `c-q` from `XXI.33.3465.1` (`research/hunt_2026-12-23/cehm5/held.json`) and noted draft readings of all three telegrams. This folder supplies direct scan transcriptions, reproducible scripts (`derive_key.py`, `decode.py`, `replay.py`), full Spanish readings and English translations, historical context, and statistical validation. No person has checked the scans or the reading.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [transcription](transcription.txt) · [sources](sources.tsv) · `python3 decode.py --check`

## Documents and counts

All three sheets are typed confirmations on printed letterhead of the *Consulado General de México* in San Antonio, Texas, signed by Consul General Teódulo R. Beltrán and addressed to Venustiano Carranza in Veracruz, held at the Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo XXI (*Archivo de Venustiano Carranza*). Public scans are linked with SHA-256 hashes in [sources.tsv](sources.tsv); no images are committed. None of the three carries any decipherment on the leaf.

| Document | Date | Reg. No. | Cipher letters | Exact letters | Cipher words | Exact words | State |
|---|---|---|---:|---:|---:|---:|---|
| `XXI.33.3465.1` (T1) | 24 March 1915 | 290 | 43 | 43 | 9 | 9 (100.0%) | read |
| `XXI.34.3629.1` (T2, cat. #10744) | 3 April 1915 | 304 | 23 | 22 | 4 | 3 (75.0%) | read (short-text floor, 1 hole) |
| `XXI.39.4186.1-2` (T3) | 14 April 1915 (wire of 13 April) | 330 | 26 | 26 | 4 | 4 (100.0%) | read |
| **Total** | **24 March – 14 April 1915** | — | **92** | **91 (98.9%)** | **17** | **16 (94.1%)** | **read (short-text floor)** |

The three telegrams use one shared key across three weeks (24 March to 14 April 1915). It is distinct from the two later reciprocal tables used by Beltrán in [beltran1915apr19](../beltran1915apr19/NOTES.md) (19 April 1915) and [beltran1915aug12](../beltran1915aug12/NOTES.md) (12 August 1915), and from the weekday tables in [carranza1915](../carranza1915/NOTES.md).

## How the cipher works

Monoalphabetic reciprocal letter substitution: the alphabet is divided into 13 letter pairs, and each letter in a pair stands for its partner. Ciphertext is typed without word spaces in 5-letter groups interspersed with clear Spanish.

| Pair | a–w | b–r | c–q | d–v | e–z | f–p | h–n | i–m | j–l | o–u | s–y | t–x |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

Twelve pairs (24 letters) are specified by the three telegrams (`g` and `k` do not occur). Five pairs (`b–r`, `d–v`, `f–p`, `i–m`, `o–u`) are attested in both directions across the 92 cipher letters; seven (`a–w`, `c–q`, `e–z`, `h–n`, `j–l`, `s–y`, `t–x`) occur in one direction only and follow from reciprocity.

**Worked example (T3, `XXI.39.4186.1-2`):**

```
Cipher:  W X M J W   H U R W B   B Z B W P   O Z W Y Z   Y M H W V U
Plain:   a t i l a   n o b a r   r e r a f   u e a s e   s i n a d o
Words:   Atilano     Barrera     fue         asesinado
```

**The one slip (T2, `XXI.34.3629.1`):** Run `T2_R02` reads `VZDNB OZJWY` -> `d e v h r u e l a s` for *de v[i]ruelas* ("of smallpox"). The fourth letter is typed cleanly as `N` where `M` (`i`) is required; `N` and `M` sit adjacent both on a standard typewriter keyboard and in the paired rows (`h–n` next to `i–m`). The word *v[i]ruelas* counts as a hole.

## Statistical verification

- **Mechanical replay (`docs/_replay.py beltran1915mar --check`):** 17 cipher words: 16 exact (94.1%), 1 marked (`v[i]ruelas`), 0 unmarked (0.0%); 92 cipher letters: 91 exact (98.9%), 1 marked, 0 unmarked.
- **Random-involution control (`derive_key.py`):** Under the repository's Spanish 4-gram model (`lang/lexicons/es.json.gz`), `key.tsv` scores `-11.0347` across 77 windows. Five thousand random 13-pair involutions reach a mean of `-16.9354` (sd `0.3165`, max `-14.5637`), giving **z = +18.64, 0/5000 (p = 0.0002)**. A blind simulated-annealing search over all involutions recovers 70 of 92 letters (`madero`, `barrera`, `ernando`, `devhruesat`) with zero crib.
- **Repository statistical validator (`docs/_validate.py`):** Run on `validation.tsv` (92 tokens, `es-modern` order 4); results recorded in `profile.json`.

## What was happening

In March and April 1915 Venustiano Carranza's Constitutionalist government sat in Veracruz while its armies fought Francisco Villa's Division of the North (the Battles of Celaya opened on 6 April 1915). From San Antonio, Texas, Consul General Teódulo R. Beltrán sent routine coded intelligence and administrative cables to Carranza and confirmed them by mail:

- **24 March 1915 (T1, `XXI.33.3465.1`):** Beltrán reports that Colonel **Fernando Cuen** (Fernando Cuén Cázarez, Constitutionalist officer and lawyer whom Carranza sent in 1915 as envoy to South America; [Wikipedia](https://es.wikipedia.org/wiki/Fernando_Cu%C3%A9n)) has left San Antonio for Veracruz and received 100 dollars (*cien dólars*, the sender's spelling) on Carranza's instructions.
- **3 April 1915 (T2, `XXI.34.3629.1`, cat. #10744):** Beltrán notes the departure of Lic. Samuel Belden, Martiniano Espinosa, and others for Veracruz, and relays Ernesto Fernández Arteaga's report that **Alfonso Madero** (brother of the late President Francisco I. Madero) has been struck with smallpox (*viruelas*) and is paralyzed.
- **14 April 1915 (T3, `XXI.39.4186.1-2`):** Beltrán confirms his 13 April telegram relaying word from the Mexican consul at Del Rio, Texas, that **Atilano Barrera** was assassinated. Outside historical corroboration confirms the date and place: Atilano Barrera, a Coahuila deputy and Constitutionalist military chief at Piedras Negras who had moved his family to Del Rio after clashing over border grain-smuggling investigations, was arrested upon crossing back to Villa de Acuña (formerly Las Vacas, directly across the Rio Grande from Del Rio) and shot on **12 April 1915** ([La Prensa de Coahuila](https://laprensadecoahuila.com.mx/); [El Periódico de Saltillo](https://elperiodicodesaltillo.com/)) — one day before Beltrán's telegram.

## Transcription doubts

- None. All 92 cipher letters across the three typed sheets are sharp and unambiguous on both full scans and zoomed crops. The image-only count (16 of 17 cipher words, 91 of 92 letters) equals the main count.

## Remaining gaps

- **`XXI.34.3629.1`, word *v[i]ruelas* (`VZDNB OZJWY` -> `devhruelas`)** — blocker: `needs-physical-access`; the letter `N` is typed plainly on the San Antonio confirmation copy. Only the original sending telegraph form or the Veracruz receiving sheet could determine whether the slip (`N` for `M`) occurred at encipherment or when the confirmation was typed.

## Escalation

- [x] siblings: all three confirmations using this March–April 1915 reciprocal key are grouped in this folder; the distinct April 19 and August 12 tables live in `targets/beltran1915apr19` and `targets/beltran1915aug12`.
- [x] clear-pages: none of the three sheets carries a decipherment.
- [x] known-keys: checked against `targets/beltran1915apr19`, `targets/beltran1915aug12`, and `targets/carranza1915`; this 12-pair table is distinct.
- [x] print: checked upstream `catalogue.json` (#10744 vetting notes) and web searches for the three messages; no printed decipherment located (Narváez 2019 book not consulted).
- [x] key-rebuild: verified by script (`derive_key.py`, `docs/_validate.py`).
- [x] retry: every letter of all three sheets verified on zoomed crops (`0` doubtful signs).

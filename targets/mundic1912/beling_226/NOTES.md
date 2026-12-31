# mundic1912/beling_226: Mexico to Luis León de la Barra (Paris), 7 March 1912 (CEHM-Carso X-1.3.226.1)

Status: **read** (16 of 18 cipher words exact literal = **88.9%**, 2 single-letter telegraph slips, passes the short-text floor of `<= 2` holes in `< 40` cipher words; 1 transcription doubt).

- **Document:** CEHM-Carso, Fondo X-1 (*Manuscritos de Francisco León de la Barra*), `X-1.3.226.1` (Archivo No. 58,654), Paris Bourse stamp `7 MARS 12`, printed French telegraph tape `PARIS DE MEXICO 221 32 = VIAANGLO =` carrying **30 five-letter groups (149 cipher letters)** addressed to `Luis de la Barra / BARRADELA PARIS / 9 Alfred de Vigny` (reverse `.0002`). Although the CEHM catalogue card states *"En clave y descifrado. Todo está dispuesto para volver a México"*, both scans (`.0001` and `.0002`) are completely bare — the card summary evidently came from a different leaf.
- **Key & new attestations:** Decoded mechanically using the existing validated key of `targets/mundic1912` as confirmed by period key sheet `CEHM X-1.24.2918.1` sheet 3 (`targets/mundic1912/dudout/key_sheet3.tsv`, headed for Ing. Ignacio L. de la Barra). This telegram directly attests **three sheet-3 cipher letters that never appeared in `X-1.3.207.1` or `X-1.3.239.1`**: **`g = q`** (`ataques`), **`i = x`** (`exponiéndote`), and **`j = f`** (`enfrentarte`).
- **Prior work & credit:** The key of `targets/mundic1912` was recovered ciphertext-only by WAINUT (PR #466, 12 Nov 2026) and matched to period key sheet `X-1.24.2918.1` sheet 3 by Brice Dudout (PR #1139, 1 Dec 2026). This third telegram `X-1.3.226.1` was first spotted and drafted in `research/hunt_2026-12-23/cehm4/held.json` (Daniel Bourdeau, `first_break: false`), which left `'acertar gs'` unread. Our verified tape reading resolves that tail cleanly as **`acertarás`** (`WBXZF HNXHX MZBWT` -> `noace rtara sconz` = `oportuno acertarás con[t]esta`) and packages the complete verified reading, mechanical replay, and statistical controls.

| Document | Shelfmark | Date | Cipher words | Exact | Slips | Image-only | State |
|---|---|---|---:|---:|---:|---:|---|
| [X-1.3.226.1](reading.md) | CEHM-Carso `X-1.3.226.1` | 7 March 1912 | 18 | 16 (88.9%) | 2 | 16/18 | read |

## How the cipher works

Monoalphabetic simple substitution over Spanish (`targets/mundic1912/dudout/key_sheet3.tsv`), sent in five-letter telegraph groups without word division. Because international telegraph lines replaced `ñ` with `n`, cipher letter `n` represents both plain `t` (`t -> n`) and plain `u` (`u -> ñ -> n`).

Worked line (groups `01–04`):
- `HXTBW` -> `r a z o n`
- `FMMOK` -> `e s s i g`
- `BYOFH` -> `o b i e r`
- `WOMNX` -> `n i s t a`
- Reading: **`razones si gobiernista`**

## What was happening

Sent from Mexico City on 7 March 1912 — between `X-1.3.207.1` (13 February 1912) and `X-1.3.239.1` (15 March 1912) — to **Luis León de la Barra** in Paris (residence of former interim president **Francisco León de la Barra**, 9 rue Alfred de Vigny), just four days after Pascual Orozco's rebellion broke out in Chihuahua (3 March 1912) against President Francisco I. Madero. The sender gives León de la Barra his reasons: siding with the government would bring loss of prestige; if not (*sino* read as *si no*), there would be *"serious commitments to confront the government"*, exposing him to *"attacks and persecutions"*. *"Waiting for the opportune moment, you will succeed"* (`acertarás`), and the sender asks for a reply (`con[t]esta`).

## Statistical controls

- **Permutation null (`control.py`):** Applying the single-valued projection of `key.tsv` (`n -> t` everywhere, zero reading leak) to the 149 cipher letters scores `-4.3256` log-prob/char (`es-modern`) against 5,000 random permutations of its 19 plaintext values (mean `-9.7951`, sd `0.6605`, max `-7.2453`), **z = 8.28**, `0/5000` exceedances (`p <= 0.00020`).
- **Repository validation (`docs/_validate.py`):** `149` read tokens (`0` unread), `19` types (`7.84` tokens/type), `es-modern` order 4: reading **`-2.535`** per letter; 200 random keys mean `-7.795` (sd `0.920`, max `-5.114`, **z = 5.7**, `p = 0.005`); 6 shuffled refits mean `-4.067` (sd `0.141`, max `-3.895`, **z = 10.9**); annealer power `-2.796`. Verdict: **`pass`**.

## Transcription doubts

- Group 28 (`HNXHX` -> `acertarás`): a vertical paper fold crease crosses the left edge of the fifth letter `X`, which explains why an earlier note read `HNXHK` (`acertar gs`), while the crossing point of the arms fits `X` better than `K`, and the sense agrees; not certain.

None. All 30 five-letter groups (149 letters) are mechanically printed on the French telegraph tape and verified at full resolution (`1956x1430` px). Two single-letter telegraph transmission errors are unambiguously printed on the tape:
- Group 23 `CEHXW` (`p d r a n` -> `esp[e]rando`): `E` (`d`) is plainly printed in place of `F` (`e`).
- Group 29 `MZBWT` (`s c o n z` + group 30 `FMNX` `e s t a` -> `...s con[t]esta`): `T` (`z`) is plainly printed at position 5 in place of `N` (`t`).

## Remaining gaps

- Two single-letter telegraph slips (`CEHXW` `E` for `F` in `esp[e]rando`; `MZBWT` `T` for `N` in `con[t]esta`) — blocker: `needs-physical-access`; both letters are crisply printed on the Paris receiving tape, so confirming encipherer vs. cable-operator origin would require the Mexico City outgoing draft.

## Escalation

- [x] siblings — joins `X-1.3.207.1` and `X-1.3.239.1` under `targets/mundic1912` using period key sheet `X-1.24.2918.1` sheet 3.
- [x] clear-pages — both sides of `X-1.3.226.1` checked; completely bare despite the misfiled CEHM card synopsis.
- [x] known-keys — matches `targets/mundic1912/key.tsv` and `dudout/key_sheet3.tsv`, attesting `g=q`, `i=x`, `j=f`.
- [x] print — not listed in `targets/mundic1912` or `catalogue.json` entry 1463; first drafted in `research/hunt_2026-12-23/cehm4/held.json`.
- [x] key-rebuild — not needed; full sheet-3 key already held.
- [x] retry — high-resolution crop of the telegraph tape verified letter by letter.

## Sources and rights

Public viewer scans from Centro de Estudios de Historia de México Carso (CEHM-Carso), no login required (`visor.cehm.org.mx`, footer states "Todos los derechos reservados"). Scans are linked in `sources.tsv` and not committed.

## Reproduce

```sh
python3 targets/mundic1912/beling_226/decode.py --check
python3 targets/mundic1912/beling_226/control.py
python3 docs/_replay.py mundic1912/beling_226 --check
```

## Credit

Original `mundic1912` key recovery: WAINUT (PR #466); period key sheet `X-1.24.2918.1` sheet 3: Brice Dudout (PR #1139); first notice and draft reading of `X-1.3.226.1`: Daniel Bourdeau (`research/hunt_2026-12-23/cehm4/held.json`). Verified tape transcription, resolution of `acertarás`, mechanical replay, statistical controls, and packaging by Andrew Beling (ajbeling), with AI agents. No person has checked the transcription against the scan.

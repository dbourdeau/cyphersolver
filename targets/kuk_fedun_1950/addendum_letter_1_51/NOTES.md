# Addendum: Vasyl Kuk to Petro Fedun, Letter 1/51 (1951, `avr.org.ua` 3316 & 3314)

- **Parent Target:** `kuk_fedun_1950` (Catalogue #13066)
- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 87 (Letter `Д.23. Ч. 1/51`, intercepted 16 April 1951; MGB `СПРАВКА` dated 17 April 1951)
- **Scans:** `https://avr.org.ua/viewDoc/3316` (3 pp., handwritten Ukrainian original; 27-group cipher on p. 3), `https://avr.org.ua/viewDoc/3314` (5 pp., MGB typewritten Russian translation; 27-group cipher on p. 4, archival memo on p. 5)
- **Language:** Ukrainian (MGB translation and memo in `3314` are in Russian; the 27 two-digit groups are preserved verbatim)
- **Joint Contributors:** `@yrasool` and `agp1p7` (PR #4694), building on `@dbourdeau`'s initial 22 Dec 2026 transcription in `research/hunt_2026-12-22`
- **Status:** in progress

## Historical & Documentary Context

In the MGB archival memo (`3314` p. 5, dated 17 April 1951, signed by Sr. Operational Officer of Directorate 2-N MGB USSR, Lt. Cherniavskyi), Letter `1/51` is attributed to OUN underground commander in western UkrSSR **"Лемиш"** (Vasyl Kuk; also referenced as "Барсук", numeric alias `9650`, encoded date `4524`, signed `С.У.`) addressed to Central Provid member **"Север"** (Petro Fedun), intercepted on **16 April 1951** via an operational agent combination. The MGB memo explicitly states: `Текст цифровых записей расшифровке не поддается.` ("The text of the numeric entries does not lend itself to decryption.")

The 27 two-digit groups appear in the postscript (`3316` p. 3):

```text
P.S. До Вас посилаю ін. шляхом:
- Сурма чч 3, 4, 5, 6
- деякі відписи з „Набату“ -
- [27 two-digit groups] —
```

(*"P.S. I am sending to you by another route: - Surma nos. 3, 4, 5, 6; - some excerpts from 'Nabat'; - [CIPHER]"*)

## Blind Dual-Copy Transcription Verification

A blind transcription from fresh 300 DPI page renders and 5× zoomed crops of both `avr.org.ua/viewDoc/3316` (handwritten Ukrainian original, p. 3) and `avr.org.ua/viewDoc/3314` (MGB typewritten copy, p. 4) achieved **27/27 (100%) agreement**:

```text
L01: 18 10 39 52 44 55 46 55 29 40 24 73 37 43 62 37
L02: 47 44 65 43 82 12 21 73 28 57 24
```

- Only `#26` on the handwritten original (`3316`) has a slightly closed lower curl on the first digit (`57` vs `67`), whereas the typewritten copy (`3314`) reads `57` cleanly; both `57` and `67` are nulls (`>= 51`).

## Cipher System & Strict Phase-0 Decoding

Applying Kuk's sibling key from `kuk_fedun_1950` — pre-1990 32-letter Ukrainian alphabet (`а=19..ь=50`), period-7 additive steps **`[7, 3, 8, 4, 2, 5, 0]`**, and the **mod-32 wrapping rule** (`19..50` valid; `<=18` or `>=51` nulls; key pointer advances only on valid groups, as in Letter 2/50) — separates the 27 groups into **15 valid groups** and **12 nulls** (`18, 10, 52, 55, 55, 73, 62, 65, 82, 12, 73, 57`):

- **Strict phase-0 mechanical output (`decryption.txt`):** `курєрапомстуюия`
- **First 12 valid letters (`#03..#20`):** **`курєра помсту`** = Ukrainian **`кур'єра Помсту`** (*"courier 'Pomsta'"*, accusative singular directly governed by P.S. *До Вас посилаю ін. шляхом:*).
- **Non-wrapping rule ruled out:** Applying the `19..58` non-wrapping rule of record `3284` across all 7 phases produces gibberish; `52, 55, 55, 57` must be nulls, confirming that Letter 1/51 uses the same mod-32 rule as Letter 2/50.

## Open Ending (`#23=21, #25=28, #27=24`) — Possible `+1` Phase-Slip Hypothesis (Uncertain)

Under strict phase 0, the final three valid groups (`#23=21, #25=28, #27=24`) fall at key phases `5, 6, 0` (`k = 5, 0, 7`) and decode to **`юия`**, which is left open as **`[...]`** in `reading.md` and `translation.md`.

A **possible / uncertain** explanation is a **`+1` key-step phase slip** occurring across the two consecutive nulls (`#21=82, #22=12`) immediately following `у` (`#20=43`, phase 4). Advancing the pointer by `+1` to phases `6, 0, 1` (`k = 0, 7, 3`) decodes `[21, 28, 24]` with zero wrapping to **`ввв`** (`21-0=21`, `28-7=21`, `24-3=21`), the triple-`в` (`///`) section/item terminator documented in `kuk_fedun_1950`.

However, because introducing a single-step slip after inspecting the output adds a post-hoc degree of freedom (85 candidate single-slip readings on a 15-letter text: 1 no-slip + 14 positions × 6 non-zero step shifts), the `ввв` reading is **not** promoted to confirmed `read` status here and must be judged only under a matched fair single-slip control.

## Statistical Controls

1. **`control.py` (5,000 random period-7 keys, seed `20261229`, same Ukrainian unigram + common-bigram scorer as `kuk_fedun_1950/control.py`):**
   - **Strict no-slip (`курєрапомстуюия`, score `-2.8109` vs no-slip random keys):**
     - `digit_0_9`: `z = 2.10`, `97.38%`, `131/5,000 >= true`, `p = 0.0264`
     - `full_0_31`: `z = 2.98`, `99.54%`, `23/5,000 >= true`, `p = 0.0048`
   - **Fair best-of-85 single-slip (`курєрапомстуввв`, score `-2.3325` vs each random key's best of all 85 readings):**
     - `digit_0_9`: `z = 2.23`, `97.80%`, `110/5,000 >= true`, `p = 0.0222`
     - `full_0_31`: `z = 3.37`, `99.82%`, `9/5,000 >= true`, `p = 0.0020`
2. **Independent pre-registered 20,000-key controls by `@yrasool` (PR #4694), each random key also allowed its best of 85 readings:**
   - **Scorer A** (the `kuk_fedun_1950` scorer): `463/20,000` (`p = 0.023`) with key digits `0–9`; `41/20,000` (`p = 0.002`) with `0–31`.
   - **Scorer B** (a Ukrainian Wikipedia 4-gram model): `4/20,000` (`p = 0.0002`) with `0–9`; `6/20,000` (`p = 0.0003`) with `0–31`.
   - Without any slip, Scorer A gives `563/20,000` (`p = 0.028`) with `0–9`, so the slip adds little; most of the signal is *кур'єра помсту*.

## Verification

- `python docs/_check_profile.py kuk_fedun_1950/addendum_letter_1_51`: `valid, 0 unknown field(s)`.
- `python docs/_replay.py kuk_fedun_1950/addendum_letter_1_51 --check`: exits 0; 2/3 words exact (`курєра`, `помсту`), 1/3 unread (`[...]`), 12/15 units exact, 3/15 unread, 0 silent, 0 dropped (`0.0%` unmarked).
- `python control.py`: exits 0 (`CONTROL PASS`).

## Remaining gaps

- **Final 3 valid groups (`#23=21, #25=28, #27=24`, mechanical phase-0 output `юия`):** Kept open as `[...]` (`read_share = 0.667`, 2/3 cipher words read). The `+1` slip to `ввв` is possible, but it adds little over the no-slip reading in the fair control, so the ending stays open.

## Escalation

- Search additional Kuk–Fedun correspondence in HDA SBU f. 13, spr. 376, vol. 87 (and related `avr.org.ua` records from spring 1951) for (a) corroborating mentions of courier **"Помста"** (*Pomsta*) dispatched around April 1951, and (b) further examples of Kuk's manual key-pointer slips across consecutive null pairs before `ввв` terminators.
- Reassess whether the passage should remain `not read` / `decoded, not read` or be promoted if archival corroboration or an independent clear/parallel copy of Letter 1/51 surfaces.

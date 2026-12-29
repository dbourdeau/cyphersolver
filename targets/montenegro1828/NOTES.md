# montenegro1828: Feliciano Montenegro, New Orleans, to War and Navy Minister Manuel Gómez Pedraza, 15 August 1828 (CEHM-Carso CCXVIII.3.208)

Status: **read** (**29 of 30 cipher words, 96.7%**, above the 95% read bar without the short-text floor; image-only count is also **29 of 30, 96.7%**, with zero doubtful digits).

**Not a first break (`first_break: false`).** Daniel Bourdeau first recovered this numeric letter-and-null table on 22 December 2026 from Montenegro's glossed correspondence (`research/hunt_2026-12-22/cehm/held.json`) and read the ciphered passage of `CCXVIII.3.208`. The contemporary Mexican Ministry of War and Navy clerk who wrote interlinear decipherments over the sibling file `CCXVIII.3.198` (13 August 1828) is credited as the source of the key. This folder supplies direct scan transcriptions of `CCXVIII.3.208` (both pages) and of 51 glossed words from `CCXVIII.3.198`, a reproducible derivation script (`derive_key.py`) establishing that every token in `CCXVIII.3.208` — including `60 = q` and null `36` — is directly attested in `CCXVIII.3.198`, a close scan audit catching one scribal omission (`buqu[e]s`), the full Spanish reading and English translation including the 4,000-peso payment clause and page-2 naval intelligence, mechanical replay, and statistical validation. No person has checked the scans or the reading.

[Reading](reading.md) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.tsv) · [key source (3.198)](key_source_3198.tsv) · [transcription](transcription.txt) · [sources](sources.tsv) · `python3 derive_key.py --check && python3 decode.py --check`

## Document and key source

- **Target (`CCXVIII.3.208`):** Centro de Estudios de Historia de México Carso (CEHM-Carso), Fondo CCXVIII (*Precursores de la Independencia de Cuba*), `CCXVIII.3.208`, pp. 1–2. Headed *Reservado* and *N. 29.* (stamped `00456`), dated *N. Orleans 15 de Agosto de 1828*, signed *Feliciano Montenegro*, addressed *Ecmo Señor Ministro de guerra y marina* (Manuel Gómez Pedraza). Page 1 contains 26 dashed cipher groups (144 number tokens: 136 letter tokens and 8 nulls) interspersed with clear Spanish, with **no decipherment on either leaf**. Page 2 continues in clear Spanish.
- **Glossed key source (`CCXVIII.3.198`):** CEHM-Carso, `CCXVIII.3.198`, dated New Orleans, 13 August 1828 (two days earlier): Montenegro's covering dispatch to Gómez Pedraza (pp. 1–2, glossed) and two enclosed sets of *Condiciones* signed by Cuban conspirators (pp. 6–7 and 10–12, glossed between the lines by a contemporary hand). Public scan URLs and SHA-256 hashes are recorded in [sources.tsv](sources.tsv); no images are committed.

## How the cipher works

Monoalphabetic numeric letter substitution with comma-separated 1- and 2-digit numbers for Spanish letters (including dedicated values for `ll = 4`, `ñ = 48`, and `y = 00`), plus 2- and 3-digit **nulls** (`36, 61, 94, 141, 180, 193`) inserted at the start or end of ciphered words. Each ciphered word (or short phrase such as *de la* or *a bordo*) ends with a horizontal dash.

Every single one of the 26 distinct number tokens appearing in `CCXVIII.3.208` (21 letters and 5 nulls) is derived mechanically with zero conflicts from 297 glossed token occurrences in `CCXVIII.3.198` (`derive_key.py --check`):

| Letter | a | b | c | d | e | f | g | h | i | j | l | ll | m | n | ñ | o | p | q | r | s | t | u | v | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number | 35 | 80 | 82 | 91 | 93 | 34 | 28 | 29 | 15 | 19 | 1 | 4 | 44 | 47 | 48 | 56 | 51 | 60 | 62 | 73 | 74 | 14 | 26 | 00 | 33 |

Nulls attested in `CCXVIII.3.198`: `36` (*Pedro*, p. 12 Art. 14), `61` (*recorrer*, *Muros*, *la*, *El*, *gefes*, *reuniones*, *Roxas*, pp. 10–12), `94` (*Pedro*, *embarcarse*, *por*, *Cuba*, *el*, *que*, pp. 1–11), `141` (*venir*, *Roxas*, *Juan*, pp. 1–6), `180` (*Mateo*, *si*, *las*, *guerra*, pp. 6–10), `193` (*Cubanos*, p. 1). Notably, `60 = q` is directly glossed twice in `CCXVIII.3.198` (*pequeñas*, p. 2; *que*, p. 11 Art. 5), and `36 = null` is directly glossed on p. 12 Art. 14 (`36, 51, 93, 91, 62, 56` = *Pedro*).

**Worked example (lines 1–2 of `CCXVIII.3.208` p. 1):**

```
Cipher:  61, 73, 35, 82, 35, 62 —   91, 93, 1, 35 —   80, 35, 29, 15, 35 —
Decode:  [ ]  s   a   c   a   r      d   e  l  a       b   a   h   i   a
Words:   sacar                       de la             bahía
```

**The one scribal omission (`G06`, line 3):** `80, 14, 60, 14, 73 —` decodes strictly as `b u q u s` for *buqu[e]s* ("ships"): Montenegro omitted `93` (`e`) before `73` (`s`). Checked on an enlarged crop of line 3, the fourth token is unambiguously `14` (`u`), matching the second token. The word *buqu[e]s* counts honestly as 1 hole (leaving **29 of 30 cipher words exact = 96.7%**). Period spelling *corzo* (`82, 56, 62, 33, 56`, *corso*, privateering) matches Montenegro's own clear spelling *patentes de Corzo* on `CCXVIII.3.198` p. 2 and counts as exact.

## Statistical verification

- **Key derivation (`derive_key.py --check`):** 31 distinct symbols across 297 glossed occurrences in `CCXVIII.3.198`, 0 conflicts. Covers 26 of 26 distinct symbols in `CCXVIII.3.208`.
- **Mechanical replay (`docs/_replay.py montenegro1828 --check`):** 30 cipher words: 29 exact (96.7%), 1 marked (`buqu[e]s`), 0 unmarked (0.0%); 144 number units: 144 exact (100.0%).
- **Letter-permutation control (`decode.py --control`):** Under the repository's Spanish 4-gram model (`lang/lexicons/es.json.gz`), `key.tsv` scores `-11.3477` across 133 windows. Five thousand random permutations of the 21 used letter values reach mean `-16.6899` (sd `0.3733`, max `-14.6023`), giving **z = +14.31, 0/5000 (p = 0.0002)**.
- **Repository statistical validator (`docs/_validate.py`):** Run on `validation.tsv` (144 tokens, `es-modern` order 4); results recorded in `profile.json`.

## What was happening

In August 1828 Mexico remained in an undeclared state of war with Spain, which still refused to recognize Mexican independence and held Cuba as its Caribbean military and naval base (from which Brigadier Isidro Barradas would launch the failed 1829 reconquest expedition against Tampico). From New Orleans — the strategic hub linking Cuba, the Gulf Coast, and the United States — Venezuelan-born former Spanish officer **Feliciano Montenegro Colón** (1781–1853) served as Mexico's confidential agent and intelligence coordinator, reporting directly to Minister of War and Navy **Manuel Gómez Pedraza** on Cuban independence conspirators and Spanish naval movements (Secretaría de Marina / UNAM / Dialnet historical literature on Mexican intelligence in New Orleans, 1827–1829).

Two days before this letter, on 13 August 1828 (`CCXVIII.3.198`), Montenegro forwarded signed *Condiciones* from Cuban independence conspirators (Mateo and Juan Somellanes, Nicolás Rosete, Pedro Muros, and Pedro Rojas) planning an uprising across western and central Cuba and requesting Mexican letters of marque (*patentes de corzo*) for two small vessels. Here, on **15 August 1828** (`CCXVIII.3.208`), Montenegro relays an audacious maritime proposal:

- **The mail-ship offer (ciphered core + clear terms):** An unnamed contact (*el sugeto*) offers to cut out one of the Spanish mail ships (*buques correos*) directly from Havana bay once the official correspondence is aboard and deliver it to Veracruz or Tampico, on condition that it either be left to him as private property for privateering (*el corzo*) or purchased for the Mexican Navy with command and a subaltern commission, plus all cargo aboard for himself and his crew and **4,000 pesos** payable by Mexico upon completion.
- **Additional naval intelligence (clear continuation, pp. 1–2):** Montenegro adds that numerous fast-sailing slave-trading vessels (*buques que pasan al África para hacer el contrabando de negros*) could be captured without danger by one or two well-armed Mexican national brigs and pressed into the Mexican Navy, and details the composition of the Spanish mail-packet service: three hermaphrodite brigs (*bergantines goletas*) and one topsail schooner (*goleta de gavia*), each armed with forty men, of outstanding sailing quality and generally carrying valuable private cargo.

## Transcription doubts

- None. All 144 number tokens of `CCXVIII.3.208` are written in crisp copperplate ink and verified digit by digit on zoomed line crops. The image-only count (29 of 30 cipher words, 96.7%) equals the main count.

## Remaining gaps

- **`G06`, word *buqu[e]s* (`80, 14, 60, 14, 73` -> `buqus`)** — blocker: `needs-physical-access`; the omission of `93` (`e`) is plain on the original leaf `CCXVIII.3.208` p. 1. Only a duplicate copy or Montenegro's New Orleans draft could show whether it was dropped in fair-copying.

## Escalation

- [x] siblings: glossed sibling file `CCXVIII.3.198` (13 August 1828, pp. 1–2, 6–7, 10–12) transcribed in full for key derivation (`key_source_3198.tsv`, `derive_key.py`), establishing all 26 distinct tokens of `CCXVIII.3.208`.
- [x] clear-pages: neither page of `CCXVIII.3.208` carries any decipherment.
- [x] known-keys: key independently derived from `CCXVIII.3.198` and matches Daniel Bourdeau's 22 December 2026 note (`research/hunt_2026-12-22/cehm/held.json`), while proving `60 = q` and `36 = null` directly from `CCXVIII.3.198`.
- [x] print: checked upstream vetting records and web searches for Montenegro / Gómez Pedraza 1828 Cuba; no printed edition or decipherment of `CCXVIII.3.208` found.
- [x] key-rebuild: fully automated (`derive_key.py --check`, `decode.py --check`, `docs/_validate.py`).
- [x] retry: all 144 tokens re-verified on enlarged crops (`0` doubtful digits; scribal omission `buqu[e]s` confirmed on line 3).

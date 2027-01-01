# Andrés G. García (El Paso) to Cándido Aguilar, May 1916: consular telegram no. 15 (catalogue 5756)

Status: read, 9 of 9 cipher words (key recovered from ciphertext-only by akmathes, PR #1893). Written up 17 Dec 2026 (`docs/garcia1916.html`); the claims review is pending.

The key, transcription, decryption, reading and translation are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the one telegram of that
pull request in this key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte from
that head (`SHA256SUMS.txt`); only `replay_config.json` is cut down to this key.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5756](reading_5756.md) | May 1916 (day lost in a punch hole) | Andrés G. García (El Paso) → Cándido Aguilar | 9 | 0 | 100% | [English](translation_5756.md) |

## The document

Catalogue 5756. FAPECFT, Fondo Álvaro Obregón, inv. 78 f. 38; University of New Mexico facsimile, fapecft item 504, PDF
p. 38 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/504/download#page=38)). A one-sheet consular
telegram, no. 15, signed Andrés G. García, routed to the Secretary of Foreign Relations (Cándido Aguilar). The signature
gives G as the middle initial; the catalogue entry has C. The day of the date is lost: a punch hole lies
over it and the end of *Mayo* (seen on the scan, 1 Jan 2027). The catalogue entry infers it from the 7 May archive sequence. 63 cipher letters in two runs.

## What the telegram says

"An agent in *Columbus* tells me that yesterday *fifty trucks with supplies and heavy-calibre artillery* passed": the
cipher carries the place and the cargo (*Columbus*; *cincuenta camiones con provisiones y artillería grueso calibre*),
the rest is clear. Columbus, New Mexico, was the base of the American Punitive Expedition (general history, not checked against a source here).

## The key

A reciprocal letter substitution ([keys/garcia.json](keys/garcia.json)), with t standing for itself. akmathes fitted it
on the first 31 cipher letters; with reciprocal closure those pairs cover the last 32 letters, which then read
*provisiones y artillería grueso calibre* exactly after word division (score −4.990 log10 per five-gram, best of 1,000
shuffles −6.291; a planted passage recovered 63/63; a separate unrestricted solver made one error, at V). These numbers
are in PR #1893's NOTES; no separate controls file was supplied for this key. No external timestamp exists for the runs.
With 63 letters the key is short-text evidence; no second text in this key is known.

Method: key recovered from ciphertext-only.

## How to read the texts

[transcription_5756.txt](transcription_5756.txt) keeps the groups of the sheet; [decryption_5756.txt](decryption_5756.txt)
is the key's output, unedited. In [reading_5756.md](reading_5756.md), ⟦ ⟧ encloses what was sent in cipher; word
division and accents are editorial. Counting: each word inside ⟦ ⟧ is one cipher word; no word carries a bracket
(`counts.py`).

## Transcription doubts

- signature and date (f. 38) - read: Andrés G. García; May, day lost in a punch hole; checked: image, decode (both are clear words outside the cipher, so the decode does not bear on them), an independent facsimile pass for the cipher (akmathes).

The maintainers' review of PR #1893 (dbourdeau, 11 Dec 2026, written with an AI agent) compared p. 38 of the scan with the
transcription and found that it matches. No person has compared them; the scan was not reopened in this integration.

## Remaining gaps

- Nothing in the cipher is unread. The day of the month is lost in a punch hole (a dating question, not a cipher gap); a dated dispatch register or a duplicate would fix it.
- The pairs of the key that do not occur in the 63 letters have no value - blocker: too-short; only another telegram in this key could supply them.

## Escalation

- [x] siblings - catalogue entry 5756 (vetting of 8 Dec 2026) notes García's printed Columbus message of 9 March in the *Libro Rojo*, a different telegram to another recipient; no other telegram in this key is known.
- [x] clear-pages - the clear text of the sheet was read; no decipherment of the time is written on it.
- [x] known-keys - not needed: the fitted key reads every cipher letter.
- [x] print - the *Libro Rojo* entry above; the Cyphersolver submissions; the full Fabela and Narváez (2019) editions have not been seen.
- [x] key-rebuild - not needed for the text.
- [x] retry - the held-out half reads with no new pair.

Escalation re-run on 17 Dec 2026 (round 12 of the review): the catalogue and `research/leads.json` were searched for
other El Paso consular telegrams of 1915–1917 and for this key; none was found, so no sibling can supply the pairs that
do not occur. Nothing in the cipher is unread, so no further step applies. The text is read under the read bar (9 of 9
cipher words, no hole; under 40 words, the floor was not needed).

## Prior work

No reading of this telegram was found in the GitHub submissions #1845, #1854, #1857, #1861, #1883 and #1902 (review of
#1893, 11 Dec 2026). Fabela and Narváez (2019) have not been checked, so `prior_solution.exists` is "unknown".

## Sources and rights

The original is in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital
surrogates under CC BY-NC-ND 4.0 ([UNM rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504)).
The scan is linked, not copied.

## Reproduce

```sh
python3 targets/garcia1916/replay.py --check
python3 docs/_replay.py garcia1916 --check
python3 targets/garcia1916/counts.py
sha256sum -c targets/garcia1916/SHA256SUMS.txt
```

## Credit and AI disclosure

Key recovery, transcription, decryption, reading and translation: akmathes (Allen Matheson), PR #1893 and issue #1885,
10–12 December 2026, made with Anthropic Claude and OpenAI ChatGPT/Codex under his direction. The split into this folder
and the reading review: an AI agent (Claude) for the maintainers, 17 December 2026. No person has checked the reading
against the image. Facsimile: FAPECFT via the University of New Mexico.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review p. 38 of the same PDF was compared with the transcription, not blind: the 10 groups agree, and a punch hole does lie over the day.)

Performed a true-blind independent verification (kubafracek, with Google Gemini in Antigravity) against UNM FAPECFT item 504 (`fapecft_504.pdf`, `11,062,385` bytes, 55 pages, SHA-256 `3add9dac8f644bf8be4166a3cced6cfacf3bf57f76e5433ffc0b1f04036a5831`), rendering f. 38 (PDF p. 38) at 300 DPI (with pp. 37 and 39 at 150 DPI for folio boundaries) and inspecting split cipher crops and a header-date crop.

- **Blind transcription freeze & collation:** Transcribed all 10 cipher groups (63 letters) before opening `transcription_5756.txt`, `keys/garcia.json`, `decryption_5756.txt`, or `reading_5756.md` (`blind_transcription.txt` SHA-256 `72a79ba8beec4c070f33ef538418aac57a3dd85a2f69271fb253518c15e6bdfc`). Comparison confirmed **10/10 groups and 63/63 letters (100.0%)** verbatim. No change to transcription, key, or reading.
- **Palaeographic observations resolving header/signature notes:**
  - **Date field (`Paso,Texas, May[hole] de 1916.`):** Neither blank nor merely faint — a **circular binder punch hole** physically cuts through/obscures the right half of `o` in `Mayo` and the entire day space before `de 1916.` (backing sheet visible through the hole).
  - **Signature:** Unmistakably `Andrés G. García.` (middle initial `G.`, confirming the correction over the catalogue entry's `C.`).
  - **Other sheet details:** Header reads `Paso,Texas,` (no `El`, no space after comma); `México` underlined; left margin `# 15--`; circular stamp `[CONSU]LADO DE LOS ESTADOS UNIDOS MEXICANOS / EL PASO, TEXAS`; faint pencil `33` at bottom right.
- **Key, integrity, replay & statistical validation (`python -B`):**
  - `keys/garcia.json`: 21 entries (`10` reciprocal swaps + self-inverse `t <-> t`, `0` non-reciprocal pairs); mechanical decode matches `decryption_5756.txt` (63/63 letters).
  - `SHA256SUMS.txt`: `10/10` files verified LF-normalized.
  - `counts.py`: `5756: 9 of 9 cipher words read, 0 holes (100.0%); total: 9 of 9 (100.0%); result: ok`.
  - `targets/garcia1916/replay.py --check`: `1 literal replays and validation.tsv match.`
  - `docs/_replay.py garcia1916 --check`: `9/9` words (`100.0%`), `63/63` units (`100.0%`), `0` marked/unmarked/dropped/unread (`reproduces (every difference marked)`).
  - `docs/_validate.py garcia1916` reproduced **`verdict: too short`** verbatim: `63` read tokens (`0` unread, `17` types, `3.71` tokens/type, `60` letters, model `es-modern`), reading `-2.104` (polyphony `0.0`).

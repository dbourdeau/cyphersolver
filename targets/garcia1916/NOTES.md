# Andrés G. García (El Paso) to Cándido Aguilar, May 1916: consular telegram no. 15 (catalogue 5756)

Status: read, 9 of 9 cipher words (key recovered from ciphertext-only by akmathes, PR #1893). Written up 17 Dec 2026 (`docs/garcia1916.html`); the claims review is pending.

The key, transcription, decryption, reading and translation are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the one telegram of that
pull request in this key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte from
that head (`SHA256SUMS.txt`); only `replay_config.json` is cut down to this key.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5756](reading_5756.md) | May 1916 (day blank) | Andrés G. García (El Paso) → Cándido Aguilar | 9 | 0 | 100% | [English](translation_5756.md) |

## The document

Catalogue 5756. FAPECFT, Fondo Álvaro Obregón, inv. 78 f. 38; University of New Mexico facsimile, fapecft item 504, PDF
p. 38 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/504/download#page=38)). A one-sheet consular
telegram, no. 15, signed Andrés G. García, routed to the Secretary of Foreign Relations (Cándido Aguilar). The signature
gives G as the middle initial; the catalogue entry has C. The day of the date is blank on the form as transcribed; the catalogue entry
calls it faint in the header and infers it from the 7 May archive sequence (not rechecked on the scan). 63 cipher letters in two runs.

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

- signature and date (f. 38) - read: Andrés G. García; May, day blank; checked: image, decode (both are clear words outside the cipher, so the decode does not bear on them), an independent facsimile pass for the cipher (akmathes).

The maintainers' review of PR #1893 (dbourdeau, 11 Dec 2026, written with an AI agent) compared p. 38 of the scan with the
transcription and found that it matches. No person has compared them; the scan was not reopened in this integration.

## Remaining gaps

- Nothing in the cipher is unread. The day of the month is blank on the form, or faint by the catalogue entry (a dating question, not a cipher gap); a dated dispatch register or a duplicate would fix it.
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

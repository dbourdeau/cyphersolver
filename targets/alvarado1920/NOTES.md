# Salvador Alvarado to Álvaro Obregón, 8 October 1920: a telegram in the Palermo key (catalogue 5507)

Status: in progress (split from PR #1893 on 17 Dec 2026; read in part, 45 of 73 cipher words, 61.6%; write-up and claims review not yet done)

The key, transcription, decryption, reading and translation are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the one telegram of that
pull request in the Palermo key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte
from that head (`SHA256SUMS.txt` lists them); only `replay_config.json` and `controls.json` are cut down to this key.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5507](reading_5507.md) | 8 Oct 1920 (receipt) | Salvador Alvarado → Álvaro Obregón | 73 | 28 | 61.6% | [English](translation_5507.md) |

## The document

Catalogue 5507. FAPECFT, Fondo Álvaro Obregón, inventory 2046; University of New Mexico facsimile, fapecft item 2522,
PDF p. 18 ([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/2522/download#page=18)). A telegram form
headed Palacio Nacional, Mexico, 8 [October 1920], 7.45 p.m., to General A. Obregón, signed Salvador Alvarado. In clear,
Alvarado says he has just received a telegram "de persona amiga e importante, de clave Palermo, consulado El Paso"; the
cipher follows in five-letter groups (386 letters), with short clear phrases between the runs.

## What the telegram says

The quoted message, in English inside the cipher, asks that President-elect Obregón be told at once that the sender was
in Washington the day before and learned that George Creel was on his way to Mexico to interview Obregón; that it is
"absolutely essential" Obregón see him and outline, in favourable words, Mexico's future policy towards the United
States, especially against the retroactivity of Article 27. Alvarado adds, in Spanish in cipher, that recognition of the
government will be decided on the statements Obregón makes to Creel. The intermediary is not named. The separate Obregón
reply on p. 19 reports an unread cipher message without identifying this form
([p. 19](https://econtent.unm.edu/digital/api/collection/fapecft/id/2522/download#page=19);
[FRUS 1920 III, 26 October 1920](https://history.state.gov/historicaldocuments/frus1920v03/d237), cited by akmathes,
not checked here).

## The key

Palermo: a reciprocal letter substitution in thirteen pairs ([keys/palermo.json](keys/palermo.json)). akmathes fitted
it to the ciphertext alone (an English-only fit, with reciprocal closure), then found the key card in the fonds: FAPECFT
inv. 4064, UNM item 4490, pp. 1–2 ([card](https://econtent.unm.edu/digital/api/collection/fapecft/id/4490/download#page=1)),
two rows `P A L E R M O B C D F G H` over `I J K N Q S T U V W X Y Z`, read vertically. The thirteen pairs of the card
are the thirteen pairs of the fit; the review of #1893 (11 Dec 2026) compared the card with `palermo.json` and found
them equal.

Method: key recovered from ciphertext-only, confirmed by the key card found afterwards.

Tests recorded by akmathes ([controls.json](controls.json)): the 99 Spanish letters, which played no part in the
English-only fit, score −6.191 log10 per five-gram (87 windows) under the key; the best of 1,000 within-span shuffles
scores −7.119 and the best of 1,000 random reciprocal keys −7.437 (none of either as high); a bilingual planted
passage is recovered 381/381. An earlier exploratory fit had seen the whole wire. No external timestamp exists for
these runs.

## How to read the texts

[transcription_5507.txt](transcription_5507.txt) keeps the cipher rows and groups of the sheet; `?` is a doubtful sign.
[decryption_5507.txt](decryption_5507.txt) is the key's output for every sign, unedited. In
[reading_5507.md](reading_5507.md), ⟦ ⟧ encloses what was sent in cipher, square brackets mark every letter or word that
is not the key's output (a repair, an addition), and `[...]` a gap of unknown extent. Word division, case, accents and
punctuation are editorial. [translation_5507.md](translation_5507.md) carries the same marks.
[witnesses/5507.md](witnesses/5507.md) holds the other transcriptions.

Counting: each word inside ⟦ ⟧ is one cipher word; a word touched by a bracket is a hole; the clear words are not
counted; the `[...]` after *Estados Unidos* (extent unknown) is not counted. `python3 targets/alvarado1920/counts.py`
recounts the reading and checks the counts in profile.json (73 words, 28 holes). The repairs are mostly single letters in
the English (*lea[rn]ed*, *Cre[e]l*, *po[l]icy*, *Me[x]ico*); the last Spanish clause, *[decidiráse] [el]
[reconocimiento] [del] gobierno*, is reconstructed from a damaged literal (`ecidz raser econ bimie vtogo bierno`) and is
the weakest part.

## Transcription doubts

- `wmnmo`/`wnmno`, `jwtmb`/`jwtnb`, final letter of `ompw[n/m]`, cramped opening of `nnokyn` (p. 18) - read: the reconciled file keeps its selected shapes, the witness file gives the alternatives; checked: image, decode, second transcription (akmathes).
- `w?jp`, `n?pvt`, `w?vkj` - read: unresolved glyphs, `?`; checked: image, decode (akmathes).
- the fourth group of the first cipher row, `eibn` - read: as written; it decodes to `npue`, which gives no sense after *de Estados Unidos*; checked: image, decode, second transcription (akmathes).

No person has compared the transcription with the scan; it was made with AI tools under akmathes's direction. The scan was
not reopened in this integration.

## Remaining gaps

- `eibn` (decoded `npue`) after *de [Estados] Unidos*, shown as `[...]` in the reading - blocker: needs-physical-access; the four letters are legible and give no sense under the card; only another copy of the telegram (the El Paso consulate's) could show whether they are a slip or an indicator.
- 24 repaired words in the English and Spanish cipher spans, most of them one or two letters (reading_5507.md) - blocker: needs-physical-access; slip with no parallel: the received form gives another letter, and no second copy of this telegram is among the scans.
- `w?jp`, `n?pvt`, `w?vkj` and the doubtful shapes listed under Transcription doubts - blocker: illegible; faint or overtyped type on the only copy.
- *[decidiráse] [el] [reconocimiento] [del]* (4 words) - blocker: needs-physical-access; damaged literal with no parallel; only another copy or the sender's draft could confirm the wording.

Not a cipher gap: the identity of the intermediary; the telegram does not name him.

## Escalation

- [x] siblings - the p. 19 reply of Obregón (UNM 2522, 23 October) was read by akmathes: it says a coded message could not be deciphered, without identifying this form or repeating its text (the catalogue vetting of entry 5507 reads it as this message). The other cipher of the file, a numeric telegram of May 1920 on pp. 1–2 with its translation on p. 3, is in another system (catalogue vetting).
- [x] clear-pages - the clear frame of the form (header, "de clave Palermo, consulado El Paso", closing) was read; no decipherment of the time is written on the form.
- [x] known-keys - the Palermo card in the fonds (UNM 4490) is the key and gives all thirteen pairs; no other table is needed.
- [x] print - FRUS 1920 III (26 Oct 1920) was cited by akmathes for the Creel context; the full Fabela and Narváez (2019) editions have not been seen by either side.
- [x] key-rebuild - not needed: the card gives the whole key.
- [x] retry - every unread sign was retried under the card by akmathes (witness file); the gaps above remain.

## Prior work

No reading of this telegram was found in the GitHub submissions #1845, #1854, #1857, #1861, #1883 and #1902 (compared by
catalogue number and by shared runs of cipher groups, review of #1893, 11 Dec 2026). Fabela's *Documentos históricos de
la Revolución Mexicana* and Narváez (2019) have not been checked, so `prior_solution.exists` is "unknown".

## Sources and rights

The original is in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital
surrogates under CC BY-NC-ND 4.0 ([UNM rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504)).
The scans are linked, not copied.

## Reproduce

```sh
python3 targets/alvarado1920/replay.py --check   # the literal and validation.tsv against the transcription and the key
python3 docs/_replay.py alvarado1920 --check     # every difference between key output and reading is marked
python3 targets/alvarado1920/counts.py           # words and holes of the reading against profile.json
sha256sum -c targets/alvarado1920/SHA256SUMS.txt
```

## Credit and AI disclosure

Key recovery, transcription, decryption, reading and translation: akmathes (Allen Matheson), PR #1893 and issue #1885,
10–12 December 2026, made with Anthropic Claude and OpenAI ChatGPT/Codex under his direction. The split into this folder
and the reading review: an AI agent (Claude) for the maintainers, 17 December 2026. No person has checked the reading
against the image. Facsimile: FAPECFT via the University of New Mexico.

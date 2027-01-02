# Salvador Alvarado to Álvaro Obregón, 8 October 1920: a telegram in the Palermo key (catalogue 5507)

Status: in progress (split from PR #1893 on 17 Dec 2026; read in part, 47 of 73 cipher words, 64.4%; 45 of 73 before the re-reading of 18 Dec 2026). Not written up: the escalation of 17 Dec 2026 (round 12) found the repaired words workable (a second copy and a re-reading of the scan), so not every gap has an outside blocker, and at 64% the target is under the open-avenues tier (see Escalation).

The key, transcription, decryption, reading and translation are akmathes's (Allen Matheson), from PR #1893
(`targets/fapecft1916_more/`, head 93691b94c, 13 Dec 2026), issue #1885. This folder holds the one telegram of that
pull request in the Palermo key (one key, one folder: the review of #1893, point 1). The files are copied byte for byte
from that head (`SHA256SUMS.txt` lists them as copied on 17 Dec 2026); only `replay_config.json` and `controls.json` are cut down to this key. The re-reading of 18 Dec 2026 changed `transcription_5507.txt`, `reading_5507.md` and `translation_5507.md`, and regenerated `decryption_5507.txt` and `validation.tsv`, so those five no longer match it.

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5507](reading_5507.md) | 8 Oct 1920 (receipt) | Salvador Alvarado → Álvaro Obregón | 73 | 26 | 64.4% | [English](translation_5507.md) |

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
recounts the reading and checks the counts in profile.json (73 words, 26 holes). The repairs are mostly single letters in
the English (*lea[rn]ed*, *Cre[e]l*, *po[l]icy*, *Me[x]ico*); the last Spanish clause, *[decidiráse] [el]
[reconocimiento] [del] gobierno*, is reconstructed from a damaged literal (`ecidz raser econ bimie vtogo bierno`) and is
the weakest part.

## Transcription doubts

- `wmnmo`/`wnmno`, `jwtmb`/`jwtnb`, final letter of `ompw[n/m]`, cramped opening of `nnokyn` (p. 18) - read: the reconciled file keeps its selected shapes, the witness file gives the alternatives; checked: image, decode, second transcription (akmathes).
- `w?jp`, `n?pvt`, `w?vkj` - read: unresolved glyphs, `?`; checked: image, decode (akmathes). Re-read on 18 Dec 2026: `wnjp` and `wnvkj` (both passes), `n?pvt` still overtyped.
- the fourth group of the first cipher row, `eibn` - read: as written; it decodes to `npue`, which gives no sense after *de Estados Unidos*; checked: image, decode, second transcription (akmathes).

No person has compared the transcription with the scan; it was made with AI tools under akmathes's direction. The scan was
not reopened in this integration. On 18 Dec 2026 Brice Dudout (with AI agents) re-read it at the repaired letters (Re-reading of 18 Dec 2026, below).

## Remaining gaps

- `eibn` (decoded `npue`) after *de [Estados] Unidos*, shown as `[...]` in the reading - blocker: needs-physical-access; the four letters are legible and give no sense under the card; only another copy of the telegram (the El Paso consulate's; the El Colegio de México copy named in the catalogue is the same sheet, see Re-reading of 18 Dec 2026) could show whether they are a slip or an indicator.
- the remaining repaired words in the English and Spanish cipher spans, most of them one or two letters (reading_5507.md) - blocker: illegible or slips on the form; the re-reading of 18 Dec 2026 found the transcribed letter on the scan in 14 of them (slips in transmission or typing, the repair stays) and could not decide 7 (minims, overtyping) at the size served.
- `n?pvt` and the doubtful shapes listed under Transcription doubts - blocker: illegible; faint or overtyped type on the only copy.
- *[decidiráse] [el] [reconocimiento] [del]* (4 words) - blocker: needs-physical-access; damaged literal with no parallel; only another copy or the sender's draft could confirm the wording.

Not a cipher gap: the identity of the intermediary; the telegram does not name him.

## Escalation

- [x] siblings - the p. 19 reply of Obregón (UNM 2522, 23 October) was read by akmathes: it says a coded message could not be deciphered, without identifying this form or repeating its text (the catalogue vetting of entry 5507 reads it as this message). The other cipher of the file, a numeric telegram of May 1920 on pp. 1–2 with its translation on p. 3, is in another system (catalogue vetting).
- [x] clear-pages - the clear frame of the form (header, "de clave Palermo, consulado El Paso", closing) was read; no decipherment of the time is written on the form.
- [x] known-keys - the Palermo card in the fonds (UNM 4490) is the key and gives all thirteen pairs; no other table is needed.
- [x] print - FRUS 1920 III (26 Oct 1920) was cited by akmathes for the Creel context; the full Fabela and Narváez (2019) editions have not been seen by either side.
- [x] key-rebuild - not needed: the card gives the whole key.
- [x] retry - every unread sign was retried under the card by akmathes (witness file); the gaps above remain.

Escalation re-run on 17 Dec 2026 (round 12 of the review), before a write-up. It turned up two workable avenues, so
the target stays in progress:

- [ ] retry (transcription) - for each repaired word, the cipher letters the reading needs were computed under the
  card and compared with the transcription (`replay.tsv`). Most of the letters that differ differ by a pair of shapes
  easily confused on a typed or handwritten form: c for e four times (*lea[rn]ed* `oc` for `qe`, *out[lin]ing*,
  *d[e]claracio[n]es*, *[reconocimiento]*), o for n twice (*Cre[e]l*, *[President-elect]*), h for k twice
  (*po[l]icy*, *[decidiráse]*), i for y twice (*[g]ive*, *[Washington]* `ri` for `ey`), and once each m/n (*d[e]*),
  c/k (*[President-elect]*), b/k (*out[lin]ing*), x/z (*[h]is*), g/y (*Obre[gón]*), u/q (*se[ñ]o[r]*), y/r (*[que]*). Others are missing letters (*Art[i]cle*,
  *Obreg[ón]*, *Twent[y-S]e[ven]*). The repairs are not listed under Transcription doubts, so they were not checked on
  the image letter by letter; a misreading here is corrected in the transcription and needs no repair (README
  Conventions, one-digit slips). Next step: re-read the form at each of these letters (UNM 2522, p. 18), blind to the
  sense where possible, and correct the transcription where the scan shows the needed letter.
- [ ] siblings (second copy) - catalogue entry 5507 links an "El Colegio de México parallel copy"
  (<https://repositorio.colmex.mx/pdf_viewer/4t64gq62q?locale=en#page=19>). Not opened in this session (a PDF
  download, not authorised here). If it is another copy of the form, it decides the repaired letters, `eibn` and the
  damaged Spanish clause; if it is another image of the same sheet, it still helps the re-reading above.

Re-reading of 18 Dec 2026 (Brice Dudout, with AI agents). The scan (UNM 2522, p. 18, 975 x 1219 px, the largest size
served) was re-read at the letters of the repaired words in two passes, the red channel used to drop the ruled lines.
A letter of the transcription was changed only where both passes read the same shape and the scan shows it clearly:
`jwtnb` > `jwtmb`, `jocnw` > `joenw`, `w?jp` > `wnjp`, `obpcp` > `obpep`, `w?vkj` > `wnvkj`, `cnmyb` > `enmyb`,
`cotyt` > `eotyt`. Four of these are the c/e pairs named above. *declaraciones* and *George* become the exact key
output (*George* was bracketed only where it crosses a group boundary). In 14 of the other repaired words the scan shows
the transcribed letter (e.g. *[Washington]* `ri`, *lea[rn]ed* `o`, *[h]is* `x`, *Obre[gón]* `g`), so they are slips on
the form and stay marked; 7 cannot be decided at this size (*[Estados]*, *d[e]*, *Me[x]ico*, *Art[i]cle*,
*Twent[y-S]e[ven]*, *[e]s[pe]cially*, *[confidentially]*). The El Colegio de México copy (p. 19) is the same sheet,
recompressed: same marks, same slips, so not a second witness. Limits: the reader knew akmathes's transcription and
reading before the passes, so the passes are not blind; key and controls unchanged, no new key measurement. The typed
clear word `itiis` before *absolutely essential* (line 5) is not in the transcription; it is clear text and does not
change the counts.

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

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Salvador Alvarado, Mexico City, to Álvaro Obregón, Ciudad Juárez, 8 October 1920](https://www.ww1ciphers.com/m/4477) (his count: 79 of 79 (deciphered)). Already read in part; his text confirms 48 of 74 words on our key, no more than the folder counted.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Salvador Alvarado, Mexico City, to Álvaro Obregón, Ciudad Juárez, 8 October 1920](https://www.ww1ciphers.com/m/4477). 72% of the words of his text stand without brackets. Our own key on our own transcription gives 65% letter for letter. State kept: no higher state by our count.

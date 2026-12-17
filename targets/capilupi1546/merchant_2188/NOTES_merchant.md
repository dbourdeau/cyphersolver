# capilupi2188: Camillo Capilupi to Ferrante Gonzaga, 'Bolduch', 11 Dec 1545, system Y (catalogue 2188)

Status: read in part. 198 of 211 cipher words sure (93.8%) on Pass-2 digits, 194 (91.9%) on Pass-1 (11 Dec 2026: `comunichi` and `gran male` moved to sure, issue #1650; was 195 / 92.4% and 191 / 90.5%). Below the 95% bar. Key not ours: the frozen system Y key of `../capilupi1546/` (`dudout/KEY-1555.json`), used unchanged. Folder name is a proposal; the maintainer may prefer to file this under `capilupi1545` (sister letters) or `capilupi1546` (one key, one entry).

Worked 10 Dec 2026 by Jason Alan Merchant (Houston, TX) with AI agents: Gemini (Google) made the digit transcription and the image re-check; Claude Opus 5.5 (Anthropic) did the decoding, the measures, the reading and the counts. No human palaeographer has checked it.

## Document and images

Biblioteca Estense Universitaria, Modena, Autografoteca Campori, Lettera C, Capilupi Camillo, cc. 44-47. IIIF manifest `https://edl-jarvis.cultura.gov.it/meta/iiif/e801746d-f7c5-47e0-aa2d-5ab1c0ac30df/manifest` (linked, not committed). Digit runs on 44r, 44v, 46r and 46v inside clear Italian. According to the transcriber, 45r-45v are clear, 47r is blank and 47v carries the address and docket. The clear date line reads "Da Bolduch alli xi di decemb. 1545" (the catalogue gives 10 Dec). The clear passages are the transcriber's and were not checked by the decoder.

## Transcription

- **Pass 1** (`transcription_pass1.txt`): Gemini, from 1:1 IIIF crops, 48 cipher lines across cc. 44-49. Caveat: Gemini had already applied KEY-1555 to 46r before writing it, so Pass 1 is not blind to the key on 46r. Gemini states it had not decoded 46v before Pass 1. Neither statement can be checked from here.
- **Pass 2** (`transcription_pass2.txt`): Pass 1 plus six digit changes from Gemini's 2x re-check. That re-check was made **after** the decode, with the decoded sense and the decoder's suggested fixes in view, so it is not blind. Four changes on 44r-44v: 44r_07 `11?6` to `156` (*maestà*); 44v_07 `812` to `802` (*l'uficio*); 44v_14 `8148?` to `8048?` (*chiesa*); 44v_15 `8117` to `8017` (*Milano*). Two on 48r (see capilupi1545). The re-check found no change on 46r, 46v or 49r_07: the four broken places there are written as transcribed.
- `|` marks are tall strokes of the hand. Read as hard breaks, they leave 46r-46v unchanged and lower 44r-44v slightly (M 0.765 against 0.775), so they are not word dividers.

## Measures (frozen on Pass-1 digits)

Script and lexicon: `../capilupi1546/dudout/measure_1555.py`, `lexicon_1555.txt` (hashes as in HASHES-1555.md, checked). 200 permuted-value controls. Full output: `MEASURES.txt`.

| Text | M | Controls max | Result |
|---|---|---|---|
| 46r + 46v (held out) | 0.821 | 0.152 | PASS |
| 46r + 46v + 49r_07 | 0.802 | 0.152 | PASS |
| 44r-46v (all of 2188) | 0.775 | 0.135 | PASS |

**Held-out status.** The capilupi1546 build set was Y without 05r, plus Camillo cc. 44r-44v (an unsubmitted draft) and capilupi1545 c. 48 and c. 49r. Folios 46r and 46v were not in it, so they are a test of the key on a new letter. The limit is above: the transcriber of 46r knew the key.

## Reading and counts

`reading.md`. Totals: 211 cipher words, 198 sure, 1 probable, 12 restored, 0 unresolved (11 Dec 2026; before: 195, 1, 14, 1). On the unchanged Pass-1 digits 194 sure (91.9%); the three words `comunichi` and `gran male` (2) read on the key's codes by a split other than longest-first (see `reading.md` Notes). The held-out 46r-46v have 49 words: 45 sure, 4 restored, each a single digit.

Short sense, for orientation only: 44r-44v report a talk with the papal nuncio about Ferrante's hold on the priory of Barletta, the Pope, "la cosa di Parma", the Spaniards and "la disuasione di Milano". 46r: the nuncio hinted that "il titolo" might stay with Ferrante (*a la Signoria Vostra*) while the prior gets a pension until the Pope gives him other compensation. 46v: someone has spoken of Ferrante to the Emperor and finds a person well disposed toward him. The clear text before it suggests Mons.r de Ry is the one well disposed; the cipher does not say which person is meant.

## The clear text as context (Gemini's transcription, not checked on the image)

`clear_text_gemini.md` is Gemini's line-by-line transcription of the clear prose, the dateline and the docket. It was made after the decode, so its agreement with the cipher is context, not an independent test. As transcribed, it fits the cipher closely:

- **46r.** The clear text before the cipher (44r L03-07, 45r-45v) is a talk with Mons.r Dandino about "il priorato di Barletta". On 45v L10-13 the nuncio says "il Priore" is poor and will not consent without a "contracambio". On 46r L01-07 he speaks "così da me", and the cipher follows with the compromise: the title stays with Ferrante, the prior gets a pension until the Pope gives him "qualche altro contracambio". So "il titolo" in 46r is the priory of Barletta, not Parma and Piacenza. That corrects Gemini's first framing.
- **46v.** The clear text before the cipher is about Don Francés de Beaumont and Mons.r de Ry, and spells "disidereria" (46v L16). That supports *dis[i]derio* with a single repair. The cipher continues that passage: someone has spoken of Ferrante with the Emperor and finds a person well disposed toward him. That person is probably de Ry (compare "esso gli sia inchinato"), but the cipher does not say.
- **44r.** The clear text around the runs fits them: "ne potrebbe sperar | per aiutar più la materia...", "di saper ch' cosa era io | fatomi prima pregar bene ... | c'haveva".
- **Parma and Piacenza** are named in the clear text of 44v L19 ("alle cose di parma et di piacenza"). That supports *la cosa di Par|ma* across 44r_07 and 44v_01. **"'l confessor"** appears beside Granvelle in the clear at 46r L13. That he is Pedro de Soto, and that he is the *confesore* of cipher 48r, are Gemini's identifications. Neither text names him.
- **Docket and address** (47v): "1545 / rs.to / Amb.or Capilupo xi di xbre / da Bolduch", to Ferrante Gonzaga, viceroy of Sicily, at Palermo or Messina. That fits the 11 Dec date of the dateline.

## Prior art

Gemini reports web searches (10 Dec 2026) on Capilupi with Bolduch, Dandino, Barletta and the date that found no edition or decipherment. The decoder did not repeat them. Gemini also reports that a search of this repository's issues and PRs (10 Dec 2026) found no hit for `2188`, `Bolduch` or `e801746d`; the decoder could not repeat that search because the GitHub API was unavailable. CATALOGUE.md on main lists 2188 as open with no decipherment.

## Remaining gaps

- A blind second transcription of 46r-46v by someone who has not seen the key or the decode.
- The reading *[s]et* at 44v_01. (44v_03 `cotzichi` is now `comunichi` and 44v_06 `gra[n] [m]ale` is `gran male`, 11 Dec 2026: 79 2 1 51 3 0 79 8 39 0 and 49 7 6 3 1 6 17 4 with the frozen key, a split other than longest-first.)
- Clear passages (`clear_text_gemini.md`) not checked against the image by a second reader.
- Prior art: a check of the published Capilupi and Gonzaga correspondence (e.g. Chiesi) by someone with library access.

## Files

| File | What |
|---|---|
| `transcription_pass1.txt` | Gemini's digits, unchanged |
| `transcription_pass2.txt` | with the six post-decode corrections |
| `decryption_pass1.txt`, `decryption_pass2.txt` | mechanical decodes |
| `reading.md` | word-divided reading and counts |
| `clear_text_gemini.md` | Gemini's transcription of the clear prose, dateline and docket |
| `MEASURES.txt` | measure output |
| `scripts/decode.py` | the decoder (longest code first, runs break at clear text) |

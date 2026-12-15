# What the project checked (5 Dec 2026)

The project has not seen the images: the Trinity IIIF server (mss-cat.trin.cam.ac.uk) is not reachable from the project
environment (the proxy refuses the host), so no sign was compared with the manuscript. What was checked is the
contributor's files against each other.

| check | result |
|---|---|
| `decode.py` applies `key.tsv` to `transcription.tsv` | 46 lines, 66 words, 422 signs (21 cipher signs of 22 distinct names plus one plain Latin s, L42); every line decodes to the reading in `contributor_reading.md` (U and V share one sign; L33 `RUPBTR` has the inserted P above the B, read RU[P]BTR) |
| sign count | `python docs/_check_profile.py --measure targets/trinityo11/signs.txt`: 422 tokens, 22 distinct names, 66 words (`signs.txt` is `transcription.tsv` with the line ids, folios and the insertion mark removed, one word per line) |
| one sign, one value | every sign name in `transcription.tsv` has a value in `key.tsv`; each letter has one fixed sign (E is `z`; the second E-sign `brkR` occurs once, L03, and is marked conjecture) |
| words | the 66 decoded words are German and Latin names of drugs, ingredients and operations (Olium diaforeticum, Calaminaris, Tucia, Berberis, Laudanum, Terpentin, Colofonium, Tartari crudi, Arsenicum, Salis petre, Balneo, Preparatio spiritus vini); Latin genitives in -i and German Augen, Kalte, Eiershale, Farren Kraut, Hirstzunge. They are headings and ingredient names, not running text |
| not re-run | the contributor's 1,000-shuffle control (40 of 66 words real, at most 17 shuffled), the agreement figures of the two independent transcriptions (Codex 421/423, Sonnet 400/426) and the 19 of 19 match with the plain gloss on f. 48r: figures as stated by the contributor, not reproduced here (the readers' files were not fetched, the images are not reachable) |

The key stands on three kinds of evidence: plain words beside the cipher (f. 60r das auge / zun Augen / mit der Tutia;
f. 52r "eine kalte distilatz"; f. 14r Aurum Vitae in plain above L02, which the contributor lists), the same sign groups
recurring in different words (CALAMINARIS twice on f. 60r, ARSENICI four times on ff. 72r-73r), and the plain TARTARI and
TARTARI CRUDI written above the cipher on f. 48r in another ink, found after the key was fixed. The key was not built
by a project solver.

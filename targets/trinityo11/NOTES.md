# trinityo11: cipher words in an alchemical and medical recipe book, Trinity College Cambridge MS O.1.1 (Unsolved Catalogue 3770)

Status: in progress (5 Dec 2026). Held for an image pass before it is written up: the key and reading are the contributor's, and what the project can still do needs the Trinity images (a full-resolution survey of the other 65 openings and a check of the transcription and the eleven uncertain signs against them; see Remaining gaps). Provisional class: read in part. Contributed by Harumi-Matsuba (issue #1316; repository `Harumi-Matsuba/trinity-o11-public`, text and data CC BY 4.0, code MIT), who worked with Anthropic Claude agents and had two independent transcriptions made by readers of two model families. **No human has checked the transcription**, and the project has not seen the images (the Trinity IIIF host is not reachable from here); what the project checked is the contributor's files against each other (`VERIFICATION.md`).

## The document

Cambridge, Trinity College, MS O.1.1, a German and Latin book of alchemical and medical recipes, 16th-17th century (the catalogue attributes the hand to Leonhard Thurneisser; the contributor did not examine that). Catalogue 3770 (status open since 23 Nov 2026: "Timmermann lists the passages as cipher. Searches located no published reading"); Timmermann's inventory marks cipher on ff. 10r, 14r, 16v, 52r, 56r and 60r and gives the passages only as "[cipher]". Images: Trinity's public IIIF server (CC BY-NC 4.0; none committed here). Files from the contributor are copied unchanged as `contributor_*.md` (method and checks, open points, prior-art search, sources, the reading table).

## The cipher

A one-to-one substitution with one invented angular sign per Latin letter (20 letters; J, Q, W, X, Y do not occur; U and V share a sign), word breaks kept, used only for single words and short phrases inside plain recipes: the name of the drug, ingredient or operation. `key.tsv` has each sign, its shape, value, status and the place that fixes it; `transcription.tsv` is the contributor's transcription by sign name (46 lines, 66 words, 422 signs on 14 pages: the six inventory leaves, 159 signs, and eight pages found by going through every image, ff. 5r, 16r, 17v, 35r, 36r, 48r, 72r, 73r, 263 signs); `reading.txt` is `decode.py`'s output and `reading_en.txt` the contributor's English gloss. `signs.txt` is the transcription reduced to sign names, one word per line, for measuring.

## How the key was found

From plain words beside the cipher on f. 60r (the eye recipe heading above plain "das auge" and "zun Augen" gives AUGEN; the eleven-sign group after "preparatio" recurs and gives CALAMINARIS; the group after plain "mit der" gives TUCIA): twelve values, which then read BERBERIS (f. 56r) and KALTE, SPIRITUS, BALNEO (f. 52r, "eine kalte distilatz" in plain two lines above). The other values followed word by word. After the key was fixed the contributor found on f. 48r the plain letters TARTARI and TARTARI CRUDI written in another ink above the cipher: 19 of 19 letters match. Method: key recovered from adjacent plaintext, the contributor's.

## Reading, holes and checks

411 of 422 signs (97.4%) stand in words that make sense; 11 are conjectural or uncertain (`contributor_open.md`): E in FEIN (L03), I in LAUDINA (L19), two signs of PITAT (L29), the six signs of the heading on f. 36r (L33, perhaps Ruptur), and the plain s of FISATIO (L42). The contributor's checks, not re-run here: 1,000 shuffled keys (real key 40 of 66 words in German, English, Italian and Spanish word lists, best shuffle 17), independent transcriptions by readers given only line images and shape descriptions (OpenAI Codex 421/423 = 99.5%, Claude Sonnet 400/426 = 93.9%), and the f. 48r gloss. The decoded text is a list of drug, ingredient and operation names, not prose (`outcome.texts` state "not prose"). Statistical validation by the project's tool is recorded as not applicable (two languages, 66 words, no Latin model in `lang/`).

## Transcription doubts

- E of FEIN (L03, f. 14r, a square bracket open to the right, once) - read: E; checked: decode, not the image; "fein" before the plain sign for gold fits, one occurrence only, kept as conjecture in `key.tsv`.
- I of LAUDINA (L19, f. 16r) - read: I as written, "Laudana" expected; checked: decode, contributor's three readers agree on the sign, not the image; the same word is LAUDANUM on f. 16r l. 2 (L20) and f. 16v (L06).
- first and fifth signs of PITAT (L29, f. 17v) - read: P, T; checked: decode, not the image; the contributor's two models read them differently and the image does not settle it ("(preci)pitat" is the guess).
- the six signs of the heading on f. 36r (L33) - read: RUPBTR with P above the B; checked: decode, not the image; Ruptur is a guess from "Contra Rupturam" below.
- the third letter of FISATIO (L42, f. 73r) - read: plain Latin s, not a cipher sign; checked: decode, not the image; no sign for X occurs, so fixatio is written with an s.
- GAIAKO (L34, f. 36r) - read: GAIAKO, not GUAIAKO; checked: decode; the contributor's three readers count no sign for U (the slash of the diamond sign was first counted as a sign of its own).

## Remaining gaps

- f. 17v right column, one smudged word after "Rus von ..." (COLOFONIE?), and three signs after a plain W at the right end of line 1 of f. 48r, lost in the gutter (WEIN?) - blocker: illegible; the contributor could not read them, and the project has not seen the images.
- the other 65 openings, surveyed at about 530 px per page for further cipher words - blocker: not-attempted; a short cipher word inside running cursive text may have been missed; viewing every opening at full size (about 4,200 px across) would settle it; the Trinity IIIF host is not reachable from the project environment, so only the contributor or a session with access can do it.
- a human check of the transcription against the images, including the eleven uncertain signs - blocker: not-attempted; no human has compared the transcription with the manuscript.

## Escalation

- [x] siblings: the manuscript's other cipher words were looked for on all 79 openings (low resolution, see gaps); no sibling manuscript is known; not on DECODE as far as the catalogue vetting found (zero rows for Huser and Timmermann; the contributor did not search DECODE himself)
- [x] clear-pages: the plain recipe words beside the cipher on ff. 60r, 52r and 14r and the plain TARTARI / TARTARI CRUDI on f. 48r were the key source
- [x] known-keys: none known; no key table in the catalogue inventory or on the manuscript
- [ ] print: the contributor searched this ledger, Tomokiyo, Cryptoole, GitHub and the web (6 Dec 2026, JST; `contributor_prior_check.md`); not read: Timmermann, "Alchemy in Cambridge", Nuncius 30(2), 2015, pp. 345-511, and a work called "Sources of Alchemical Cryptography"
- [x] key-rebuild: the key was built from the plain words and extended word by word; no solver was used
- [ ] retry: the survey of the unmarked openings at full resolution is not done (see gaps)

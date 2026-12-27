# trinityo11: cipher words in an alchemical and medical recipe book, Trinity College Cambridge MS O.1.1 (Unsolved Catalogue 3770)

Status: in progress (write-up withdrawn on 9 Dec 2026, see below). 27 Dec 2026: WEIN (f. 48r) and PITAT (f. 17v) settled on the full-size Trinity images; by words 65 of 68 (95.6%), holes FEIN, the heading RUPBTR and the smudged word of f. 17v. The count covers the cipher words known so far. Contributed by Harumi-Matsuba (issue #1316; repository `Harumi-Matsuba/trinity-o11-public`, text and data CC BY 4.0, code MIT), who worked with Anthropic Claude agents and had two independent transcriptions made by readers of two model families. **No human has checked the transcription.** Earlier status (9 Dec 2026): 63 of 68 (92.6%), the project had not reached the images.

## The document

Cambridge, Trinity College, MS O.1.1, a German and Latin book of alchemical and medical recipes, 16th-17th century (the catalogue attributes the hand to Leonhard Thurneisser; the contributor did not examine that). Catalogue 3770 (status open since 23 Nov 2026: "Timmermann lists the passages as cipher. Searches located no published reading"); Timmermann's inventory marks cipher on ff. 10r, 14r, 16v, 52r, 56r and 60r and gives the passages only as "[cipher]". Images: Trinity's public IIIF server (CC BY-NC 4.0; none committed here). Files from the contributor are copied unchanged as `contributor_*.md` (method and checks, open points, prior-art search, sources, the reading table).

## The cipher

A one-to-one substitution with one invented angular sign per Latin letter (20 letters; J, Q, W, X, Y do not occur; U and V share a sign), word breaks kept, used only for single words and short phrases inside plain recipes: the name of the drug, ingredient or operation. `key.tsv` has each sign, its shape, value, status and the place that fixes it; `transcription.tsv` is the contributor's transcription by sign name (46 lines, 66 words, 422 signs on 14 pages: the six inventory leaves, 159 signs, and eight pages found by going through every image, ff. 5r, 16r, 17v, 35r, 36r, 48r, 72r, 73r, 263 signs); `reading.txt` is `decode.py`'s output and `reading_en.txt` the contributor's English gloss. `signs.txt` is the transcription reduced to sign names, one word per line, for measuring.

## How the key was found

From plain words beside the cipher on f. 60r (the eye recipe heading above plain "das auge" and "zun Augen" gives AUGEN; the eleven-sign group after "preparatio" recurs and gives CALAMINARIS; the group after plain "mit der" gives TUCIA): twelve values, which then read BERBERIS (f. 56r) and KALTE, SPIRITUS, BALNEO (f. 52r, "eine kalte distilatz" in plain two lines above). The other values followed word by word. After the key was fixed the contributor found on f. 48r the plain letters TARTARI and TARTARI CRUDI written in another ink above the cipher: 19 of 19 letters match. Method: key recovered from adjacent plaintext, the contributor's.

## Reading, holes and checks

411 of 422 signs (97.4%) stand in words that make sense; 11 are conjectural or uncertain (`contributor_open.md`): E in FEIN (L03), I in LAUDINA (L19), two signs of PITAT (L29), the six signs of the heading on f. 36r (L33, perhaps Ruptur), and the plain s of FISATIO (L42). The contributor's checks, not re-run here: 1,000 shuffled keys (real key 40 of 66 words in German, English, Italian and Spanish word lists, best shuffle 17), independent transcriptions by readers given only line images and shape descriptions (OpenAI Codex 421/423 = 99.5%, Claude Sonnet 400/426 = 93.9%), and the f. 48r gloss. The decoded text is a list of drug, ingredient and operation names, not prose (`outcome.texts` state "not prose"). Statistical validation by the project's tool is recorded as not applicable (two languages, 66 words, no Latin model in `lang/`).

## Transcription doubts

The images are the contributor's; the project has not seen them (Trinity IIIF host refused). "image" below means the contributor's line images (and, where said, the full-size image of 8 Dec 2026); "transcription" the contributor's two independent readers (OpenAI Codex, Claude Sonnet) and the spot check of five places by Claude Sonnet and Claude Haiku (`contributor_method.md` 4.3-4.4).

- E of FEIN (L03, f. 14r, a square bracket open to the right, once) - read: E (conjecture); checked: image (contributor's spot check, both models agree with the first reading), decode, transcription; "fein" before the plain sign for gold fits, but the sign occurs once only, so FEIN is counted as a hole.
- WEIN (f. 48r l. 1, end; not in transcription.tsv) - read: W (plain) + E I N; checked: image (contributor, 8 Dec 2026; second reading on the full-size image, 27 Dec 2026), decode; same red ink as the other cipher words, clear margin after the last sign; counted as read.
- I of LAUDINA (L19, f. 16r) - read: I as written, "Laudana" expected; checked: image (contributor's spot check, both models agree), decode, transcription (three readers agree on the sign); the same word is LAUDANUM on f. 16r l. 2 (L20) and f. 16v (L06); the key gives the word with nothing supplied, so it counts as read, a scribal form.
- first and fifth signs of PITAT (L29, f. 17v) - read: P, T; checked: image (full-size, 27 Dec 2026), decode, transcription (unchanged: q i X lam X); the first sign has the closed square head of q; the loop over the fifth sign is the descender of the g of 'geus' in the line above and can be followed from it in one stroke, leaving the x of this hand; counted as read. 'pci' ends the line before: praecipitat.
- the six signs of the heading on f. 36r (L33) - read: RUPBTR with P above the B; checked: image (contributor's readers), decode, transcription; Ruptur is a guess from "Contra Rupturam" below; counted as a hole.
- the third letter of FISATIO (L42, f. 73r) - read: plain Latin s, not a cipher sign; checked: image (contributor's re-cropped line images, both spot-check models agree), decode, transcription; no sign for X occurs, so fixatio is written with an s; counted as read.
- GAIAKO (L34, f. 36r) - read: GAIAKO, not GUAIAKO; checked: image (contributor's re-cropped line images, spot check), decode, transcription (three readers count no sign for U), the slash of the diamond sign was first counted as a sign of its own; counted as read.

## 27 Dec 2026: two places checked on the full-size images

The Trinity IIIF server was reachable. Openings of ff. 14r, 17v, 36r and 48r were fetched at full size (no image is committed; CC BY-NC 4.0). Rule, fixed before opening them: a sign gets a value only if its shape is that of a sign already fixed, compared with exemplars from the same pages; a covered or damaged sign fails; the sense is not used to choose between two shapes. Result: WEIN and PITAT read, the smudged word of f. 17v not (65 of 68 by words). FEIN and RUPBTR were not reopened. The other openings were not surveyed again at full size: one further unread cipher word would give 65 of 69 (94.2%). Class and the 'not prose' state are unchanged. Done with AI agents, for Brice Dudout.

## Remaining gaps

- FEIN (L03, f. 14r): its second sign occurs once in the book, so E rests on the context ("fein" before the plain sign for gold) - blocker: no-key-material; no other occurrence of the sign to fix it.
- RUPBTR (L33, f. 36r), six-sign heading with P written above the B - blocker: too-short; one heading, no repeat; Ruptur is a guess from "Contra Rupturam" below.
- f. 17v right column, one smudged word after "Rus von ..." - blocker: illegible; 27 Dec 2026, full-size image: the signs stand above a struck, blotted word; by shape C O L O, then a sign with a closed square head like q (P), not the mirrored F of COLOFONIUM, then O N I and a last sign running into the fold. COLOFONIE is the guess from sense; not counted.
- the other 65 openings, re-surveyed by the contributor at about 1,050 px per page (half of full size) with no further cipher word found (8 Dec 2026) - blocker: workable; a pass at full size (about 4,200 px across per opening) needs the same public images, not done (the images were reachable on 27 Dec 2026).
- a human check of the transcription against the images, including the conjectural or uncertain signs - blocker: workable; no human has compared the transcription with the manuscript; the images are public.
- Timmermann, "Alchemy in Cambridge", Nuncius 30(2), 2015, pp. 345-511, not read - blocker: workable; the article is published (Brill); only this session's proxy refused brill.com (9 Dec 2026); the inventory on the Trinity catalogue page, which derives from it, gives the passages only as "[cipher]".

## Escalation

- [x] siblings: the manuscript's other cipher words were looked for on all 79 openings (low resolution, see gaps); no sibling manuscript is known; not on DECODE as far as the catalogue vetting found (zero rows for Huser and Timmermann; the contributor did not search DECODE himself)
- [x] clear-pages: the plain recipe words beside the cipher on ff. 60r, 52r and 14r and the plain TARTARI / TARTARI CRUDI on f. 48r were the key source
- [x] known-keys: none known; no key table in the catalogue inventory or on the manuscript
- [x] print: the contributor searched this ledger, Tomokiyo, Cryptoole, GitHub and the web (6 Dec 2026, JST; `contributor_prior_check.md`); not read: Timmermann, "Alchemy in Cambridge", Nuncius 30(2), 2015, pp. 345-511, and a work called "Sources of Alchemical Cryptography"; Timmermann's inventory, as reproduced on the Trinity catalogue page, gives the passages only as "[cipher]" (catalogue vetting, 23 Nov 2026); the article itself is on brill.com, refused by the proxy (9 Dec 2026, see gaps)
- [x] key-rebuild: the key was built from the plain words and extended word by word; no solver was used
- [x] retry: WEIN and PITAT checked on the full-size images and the smudged word looked at again (27 Dec 2026); a full-size survey of the other openings is still not done

## 8 Dec 2026: the contributor's follow-up (issue #1316)

Harumi-Matsuba answered the open points on issue #1316 (8 Dec 2026, 14:34 UTC; also in the contributor's repository,
`docs/OPEN.en.md`, commit ea93f09). Filed here unchecked, because the project still cannot reach the Trinity images:

- **The 65 openings without known cipher** re-fetched at 2,100 px across (about 1,050 px per page, half of full size)
  and looked at page by page, 128 pages with the covers, the upside-down text of ff. 74r-81r turned the right way up:
  no further cipher word. The size was chosen after a test on f. 14r, where the short known words FEIN, DAS and TURBIT
  are clearly cipher at about 1,050 px per page and only just recognisable at the earlier 530 px. Not full size, so
  the contributor does not claim there are no more.
- **f. 48r, end of line 1**: at full size the word is at the outer edge, not in the gutter; after the plain W come
  z, i, π (E, I, N): WEIN. The earlier "lost in the gutter" was wrong. One reader only; not added to the counts.
- **f. 17v, the smudged word**: no clearer at full size; "⊐ ? 7 □ ? □ π" plus one sign beyond the column rule,
  fitting COLOFON... (COLOFONIUM, L23, same page), second and fifth signs under the smudge. Left as a guess.
- **The 11 uncertain signs**: the first sign of L29 looks like P, the fifth undecided; nothing to add for L33.
  Nothing changed, and no person has checked the signs.

Counts unchanged: 46 lines, 66 words, 422 signs; 411 of 422 signs in words that make sense. `profile.json` gaps and
a solution step updated. What still holds the write-up: the printed literature (Timmermann, Nuncius 30(2), 2015,
which lists the passages) is not read; the project has not compared a single sign with the manuscript; a full-size
survey and a second reading of WEIN would close the coverage questions.

## Write-up sweep (9 Dec 2026)

Measured by words under the README read bar: 66 transcribed cipher words; holes FEIN (one-off sign, conjectural E),
PITAT (two signs undecided) and RUPBTR (heading, a guess): 63 of 66 (95.5%). LAUDINA (the key gives it as written, a
scribal form of laudanum) and FISATIO (a plain s for x, nothing supplied) count as read. The smudged word of f. 17v and
the WEIN of f. 48r (one reader) are cipher words too and are counted as holes in the strict total, 63 of 68 (92.6%):
read in part. Every gap now carries an outside blocker (illegible, or the Trinity image server and brill.com refused
by the proxy), so the target is written up. The project still has not seen a single image; the page says so.

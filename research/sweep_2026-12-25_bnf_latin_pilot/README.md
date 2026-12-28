# BnF Latin manuscripts, 10th to 13th century: a 50-book pilot (25 Dec 2026)

Question: is it worth paging the BnF's digitised Latin books of the 10th to 13th centuries for cipher that the catalogue does not mention?
Claude session, model claude-opus-5-6. Sister sweep for the 5th to 9th centuries: `sweep_2026-12-25_bnf_latin_early`.

## Result
**No new cipher in 50 manuscripts.** With 0 finds in 50, the true rate for this kind of page could still be up to about 6% (95% upper limit, if the
50 were a random sample, which they are not). The two rows in `candidates.json` came from the BnF catalogue, not from the paging.

**Recommendation: do not page the rest.** Follow the catalogue's own cryptography entries instead; they gave every item below. Bischoff
(MIOeG 62, 1954, p. 22) also calls the 12th century a lull in medieval cipher use, and 30 of the 50 books are 12th century.

## Rows
1. **Latin 2335 f. 106r** (11th c. part). One faint line at the foot: `kttfrb cflbtps hfc mxtb fbtftxr bmprfs`. The BnF notice says only "note en
   cryptographie". Vowel cipher (b=a, f=e, k=i, p=o, x=u): **"[L]ittera celatos hec muta fatetur amores"**, a hexameter ("this silent letter confesses hidden loves").
   Made after Ovid, *Metamorphoses* 9.516 ("littera celatos arcana fatebitur ignes"). Written up as [`targets/latin2335/`](../../targets/latin2335/). The initial L is not visible: the stroke
   first taken for its top is the upright of the k.
   **Already deciphered in print:** É. Pellegrin, *Bulletin d'information de l'IRHT* 9 (1960), 1961, pp. 31-32, found after the reading here (see Prior art).
2. **Latin 2819 f. 84v** (13th c. addition). Thirty single red letters down the margin: `e R a v a d a F/P a s c a n t a z s e i o n/r h(x?) e e/F f/e s t a e/f s`. **Read on 28 Dec 2026 as Old Occitan, not a cipher:** *Era va d'a pas: cantaz, seior, ke festa es* (`targets/latin2819`).
   The BnF notice: "probablement formule magique cryptographique : Era, vada, pascant [...]". **Unread**, and perhaps not a cipher. The openings before and after have no
   matching column, so it is not a text split over neighbouring margins as in Bischoff no. 4.

## What was read
- 50 digitised manuscripts: 1 of the 10th century, 10 of the 11th, 30 of the 12th, 9 of the 13th (catalogue dates). List with arks and views: `manuscripts.json`.
- 481 page images: up to four written views from the front and four from the back of each book, plus faint flyleaves. Blank and marbled leaves were skipped by a
  pixel test, 187 of them as blank.
- Two books through all their openings, head and foot margins only: NAL 239 (85 views) and Latin 2987 (133 views).
- Eleven batches, each read by a separate agent that was not told of the planted pages.

## Control
Latin 2335 f. 106r was planted in six batches and Latin 2819 f. 84v in five. All eleven were reported, and the vowel cipher was recognised each time.
The test is weaker than it looks: the planted pages carried a different label ("extra view") from the others, and both are
known to be visible at this size. It shows that the readers looked, not that they would catch every fainter note.

## Limits
- The 50 were picked with provenance searches (Foucarmont 16, Echternach 12, Saint-Victor 8, Silos 7, Corbie 6, Moissac 1). Not a random sample.
- Inner pages were not seen, except the two books above, and there the side margins were not.
- Pages were read at about 750 to 900 px wide. A single short word in a margin can be missed.

## Seen, not cipher or not settled
| Shelfmark | What it is |
|---|---|
| Latin 2987 view 132 (f. 126r) | two lines in Hebrew letters by a pledge note; for a Hebrew reader, not taken as cipher |
| Latin 476 view 186 | three lines upside down at the foot, later cursive ("monpouze ..."?); enlarged: ordinary letters, not read |
| Latin 3836 view 213 (f. 104) | flourish or shorthand after a leaf count |
| Latin 10195 view 303 | short row of letters, not explained |
| NAL 235, 237, 239 | initials of a cataloguer of 1772 |
| Latin 473, 476, 505 | Bible quotations cut to initials, ordinary practice |
| Latin 14194 | the pages seen are later than the catalogue date (cursive, notes to 1687) |

## Other catalogue entries under cryptography, not rows
- Latin 3277 f. 62v (13th c.): the notice prints "Df rfbts Lkxp"; no digital copy found.
- Latin 3528 f. 119v: "deux exemples de cryptographie a resoudre", but the volume was copied in 1469/70. Out of range (`btv1b9067644c`). Viewed on 28 Dec 2026: the notice gives the sentence itself (*Pica habet tot pennas albas ...*); see `sweep_2026-12-27_coptic`.
- Latin 1877 f. 12v: a 13th-century key, no text. Latin 10207 (14th c.): "codes cryptographiques" on the back pastedown, not seen online.

## Prior art
- Bischoff, "Uebersicht ueber die nichtdiplomatischen Geheimschriften des Mittelalters", MIOeG 62 (1954), read through: neither row is in it.
- `archive_sweep_2026-10/known.py`: Latin 2335 only in the sister sweep's list of items too late for it; Latin 2819 nowhere.
- Web searches for both rows: nothing. **Pellegrin's decipherment of Latin 2335 was found through the BnF's scanned bibliography cards** ("Consulter la fiche bibliographique numérisée", linked from the notice in
  Archives et manuscrits). Open those cards for every BnF item before calling it unread. The notice of Latin 2819 links none.
- For Latin 2335 the project's DECODE harvest and Tomokiyo's index were searched later: nothing.
- **Not checked:** DECODE and Lasry directly, Tomokiyo for Latin 2819, Walther's *Initia* and *Proverbia*, the literature on Latin 2819.

## Routes
- Archives et manuscrits search: open a session, POST `resultatRechercheSimple.html`, then page the results. Accented words must be percent-encoded as UTF-8, or they return 0.
- `openapi.bnf.fr` answers 429 to four connections at once, and to one connection every 1.3 or 3 seconds. **One connection, 5 seconds apart**, gave a single 429 in 485
  requests. Bot check not met; Chrome was not needed.
- Scripts: `fetch_pages.py`, `reading_sheets.py`, `margin_strips.py`. They expect a working folder outside the repository; no page images are kept here.

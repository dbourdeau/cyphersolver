# BnF Greek manuscripts sweep (25 Dec 2026)

Goal: old Greek ciphertext in the BnF (Grec, Supplément grec, Coislin), above all unread pieces. Claude session, model claude-opus-5-6.
The BnF Greek collections had not been swept before (the Omont passes covered the French ones).

## What was found and read

| Shelfmark | What | Result |
|---|---|---|
| Grec 1038 f. 152v | charms in invented signs (volume of the 14th c.) | key recovered; `targets/grec1038/` |
| Grec 2228 ff. 12v-13v | 23 remedies and love charms, second half of the 15th c. (Pinakes; catalogued 14th) | read with the five alphabets on f. 12v; `targets/grec2228/` |
| Suppl. gr. 223 f. I and f. 64v | two riddles and a letter address in invented signs (volume of the 16th c.) | key recovered; `targets/supplgrec223/`. Not mentioned in any catalogue; found on the end leaves |
| Coislin 126 f. 86r | a prayer in clear, in the numeral cipher and in invented signs (book of the 10th-11th c.) | key recovered; `targets/coislin126/` |
| Suppl. gr. 636 ff. 133r, 137r | charm and remedy with words in the numeral cipher (volume of the 16th or 17th c.) | the usual key fits; `targets/supplgrec636/`. Not mentioned in any catalogue |

None of the five notes is dated by itself except as far as its volume is; the dates are the catalogue's unless noted.

## Still unread

- **Grec 2558 f. 42r**: one red line above the title of a grammatical treatise, monk Niphon, 14th c.; printed by Montfaucon in 1708, listed by Ruelle (1913) as unidentified. Transcribed here: 22 signs, 13 kinds,
  pattern `abacdedecf ghgdihjifkal`. Too short to solve without a crib. The one row of `candidates.json` that stays open.
- **Grec 2421 f. 34r** (view 40): two lines of about 23 separate signs headed "Indian alphabet", in a book of lots. Probably a garbled foreign alphabet; too short.

## How far the sweep went

1. **Finding lists.** C.-E. Ruelle, "La cryptographie grecque" (Mélanges Picot I, 1913, archive.org `mlangesofferts01picouoft`), every BnF item; Omont's Inventaire sommaire, index volume
   (`inventairesomma00manugoog`), s.vv. Alphabeta, Cryptographica.
2. **Catalogue text.** BnF Archives et manuscrits: about 50 search terms, then all Greek notices fetched (`bam_harvest.py`) and searched as text: 4,428 notices (3,086 Grec, 975 Supplément grec, 367 Coislin),
   3,600 of them with images. Not in that harvest: 111 Grec numbers (mostly 2674-2780) and 452 Supplément grec numbers (1-150 and scattered), covered only by Omont's index.
3. **Opening and closing leaves.** The first five and last six images (`flyleaves_get.py`) of the 258 digitised volumes whose notice names medicine, magic, astrology, alchemy, divination or the like: about 2,860 images,
   seen on contact sheets by five AI agents, doubtful ones enlarged. This gave Suppl. gr. 223 and 636.

**Not swept:** the insides of these volumes, and any leaf of the other 3,300 or so digitised volumes (theology, liturgy, classics) whose notices say nothing of cipher. Both finds of step 3 were in no catalogue, so more
notes of this kind are likely there. The end leaves alone would be about 36,000 images. Also not seen: about 800 volumes without images, Greek papyri, and Greek manuscripts under other shelfmarks.
A mark on a contact sheet is easy to miss, so "nothing found" is weaker than "nothing there".

## Looked at and left out

| Shelfmark | What it is |
|---|---|
| Grec 2510 ff. 22-25, 2537 f. 119v; Suppl. gr. 338, 696 view 5 | magical characters in recipes, not text |
| Grec 2316 ff. 418v-419r; 2091 f. 117v; Suppl. gr. 475 f. 68r, 684 ff. 207v-209r | alphabets without a text |
| Grec 2314 ff. 323ff. | treatise on the symbolism of the letters |
| Grec 1332 p. 483, 2024 f. 194v | cited by Montfaucon; no cipher visible on the film (Ruelle found 1332 erased). 2024 seen at low resolution only |
| Grec 1630 f. 101v, 2705 f. Bv | alphabets explained on the page |
| Grec 2419 f. 273v; ff. 311v-312r | resolved in print (Preisendanz 1922, Delatte 1927); angel names in Hebrew-looking letters in a conjuration |
| Grec 2419 ff. 40v, 144v | charms with a few words in cipher, resolved by Delatte 1927 |
| Grec 2506 | cipher words resolved by the editors of the Catalogus codicum astrologorum Graecorum |
| Grec 568 f. 530 | alphabet named in the notice, not located on the film |
| Grec 985 view 367 | badly spelled notes in ordinary letters, not read through |
| Grec 1935 f. 1r, 2154, 2230 f. 220r, 2244 f. 319v, 2256 view 6, 2417 f. 173r, 2425 view 6, 2500 f. A, 2671 | pen trials, foreign words or plain Greek, by eye |
| Coislin 265, Suppl. gr. 1262 | tachygraphic colophons, read in the notices |
| Suppl. gr. 78, 82 | "tomb of Constantine" oracle inscription, explained in the text; 82 f. 20v colophon read in the notice |
| Suppl. gr. 689 f. 1v | treasure riddle by initial letters, solved on the page |
| Suppl. gr. 1148 views 84-86, 1185 f. 64v | tables and pen trials |
| Suppl. gr. 1302, 1321, 1135, 1136, 1139, 1140 | false hits: "Cryptensis" (Grottaferrata) |

Colophons in the common numeral cipher were not collected; they are read routinely.

## Practical

- Images: `openapi.bnf.fr` IIIF by curl. Ask for the region's own width and height; `max` gives half size on these films. A size larger than the region returns 400.
- The Archives et manuscrits search shows 50 results at most and returns 0 for some accented phrases, so a zero is weak evidence.
- The project's DECODE harvest has no record for any of the shelfmarks above that became targets. Tomokiyo and Lasry were not searched.

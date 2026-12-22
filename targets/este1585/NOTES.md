# este1585: seven cipher passages in Cardinal Luigi d'Este's cipher, 1584-85 (BnF Cinq Cents de Colbert 338, pp. 513, 517-518 and 523; BnF fr. 16041 ff. 271, 272 r and 272 v; catalogue 1572)

Status: in progress (the gaps can still be worked: a contemporary clear copy of the whole letter pp. 517-518 stands on p. 515 (found at the integration check of PR #557, 14 Nov 2026) and can settle its probable and unresolved words; the probable words of p. 523 could be settled by a palaeographer; a blind shape sheet, second reader on shapes only, settled the doubtful signs of pp. 518 and 513 on 14 Nov 2026). All seven passages read in part (README read bar applied strictly: sure words only; probable, restored and unresolved words are holes): **p. 517 203/231 = 87.9%** (201/231 = 87.0% at the check of 13 Nov; the two 'Espagne' words count as sure since y is attested, see the integration check of PR #557), **p. 523 146/200 = 73.0%**; pp. 518 and 513: **p. 518 87/108 = 80.6%**, **p. 513 39/47 = 83.0%**; BnF fr. 16041 f. 271: **136/160 = 85.0%**, f. 272 r **125/179 = 69.8%**, f. 272 v **79/120 = 65.8%** (PR #767). Key: Satoshi Tomokiyo's table; K-C02 passed its pre-registered held-out test on p. 517 (M5 0.509 against 0.067, bar 0.45), K-C01 was partial on p. 523 (M5 0.457 against 0.078, bar 0.60), K-C03.1 passed on fr. 16041 f. 271 by 0.001 (M5 0.451 against 0.077, bar 0.45), K-C04 was partial on f. 272 r (M5 0.414 against 0.097), K-C05 failed on f. 272 v by 0.004 (M5 0.391 against 0.095). The frozen files of the tests up to f. 271 are not in the repository: their order of events is by the contributor's record; those of K-C04 and K-C05 are (dudout/kc04-frozen/, kc05-frozen/).

Contributor's status line (Brice Dudout, counting certain + probable words): **p. 517 read** (Brice Dudout, 13 Nov 2026; 223 of 231 words = 96.5%; key K-C02 validated by one pre-registered held-out measurement, M5 0.509 against 0.067). **p. 523 read in part** (5 Nov 2026; 177 of 200 words = 88.5%; key K-C01, partial by our protocol, M5 0.457 against 0.078). **p. 518** (end of the p. 517 letter, 13 Nov 2026): 103 of 108 words = 95.4% (after a blind shape sheet, 14 Nov 2026), so the **letter pp. 517-518 is read (326 of 339 words = 96.2%)**. **p. 513** (cipher block of a letter of 2 January 1585, 13 Nov 2026): 43 of 47 words = 91.5%, read in part; its margin carries a contemporary decipherment, which agrees with our reading. **BnF fr. 16041 f. 271 read** (14 Nov 2026; 152 of 160 words = 95.0%; key K-C03.1 validated by one pre-registered held-out measurement, M5 0.451 against 0.077).

Contributed by Brice Dudout (Europe chiffrée), with AI agents. Catalogue entry 1572 (BAM sweep: "Luigi, card.le
d'Este, 9 lettres en partie chiffrées"). **The key is not ours**: it is Satoshi Tomokiyo's reconstruction of "Cardinal
d'Este's Cipher (1584-1586)" on Cryptiana, made from BnF fr. 16041-16042 (Luigi d'Este to Villeroy). Colbert 338 is not cited
there.

## Document

Paris, BnF, Cinq Cents de Colbert 338, p. 523 (Gallica btv1b10033937d, view 275, right page). The whole page is in cipher:
22 lines, 777 signs, no contemporary gloss, no signature on the page. The surrounding pages (about pp. 430-525) mix letters
of Cardinal Luigi d'Este, protector of France at Rome, and French dispatches from Rome of 1584-85, in the same cipher. The
writer of p. 523 reports to a correspondent ("vous") who is to inform "le Roy" (Henri III). Date: not on the page; 1584-85
by the file.

The page is written up at `docs/este1585.html` (5 Nov 2026) with two crops of the Gallica scan (`docs/este1585_lead.jpg`, `docs/este1585_page.jpg`), credited to the BnF via Gallica (BnF crops allowed with credit, George Lasry, 22 Sept 2026). No full image is kept in the repository. No portrait: neither the writer nor the correspondent is named on the page (`docs/_explore_skip.json`).

## Key (`key.tsv`)

Tomokiyo's table, with our names for the shapes (fixed on pp. 435-438, 453-454 and 504 of this volume against their
glosses) and three changes of ours: alpha with a descending tail = f (probable words "differer / difficultes"), the large
looped rho = a, and the barred dumbbell = e (a null in Tomokiyo's table: **left open**). After the measurement the reading
added newt (thin c + barred t) = nn. Code words: th = [Roy], Xs = [le pape], Z7 = [qui], MR = [Monsieur], venT = [faire],
BIGA = [pour] (doubtful). M and Z are nulls. `key.tsv` gives the measured and the reading value of each token.

## Validation (`validation.txt`)

1. **Against the glosses of the volume** (29 Oct): five tests, none passing (V2 p. 504: 0.777 on characters vs 0.332 for
   the best control, thresholds 0.85 / 0.75); the last two not admissible because the glosses are not literal. All five
   pieces are used.
2. **One held-out page** (5 Nov): key K-C01 frozen, p. 523 transcribed by shapes and hashed before decoding, one
   measurement: **M5 = 0.457** against **0.078** for the best of 200 shuffled keys (gap 0.379). Our thresholds: >= 0.60 and
   >= +0.30. **Partial by our protocol.** We declared before the measurement that the period glosses themselves score
   0.50-0.73 on M5, so 0.60 is near the ceiling.

## Reading (`reading.md`, `translation.md`)

| words | certain | probable | restored | unresolved | certain + probable | with restored |
|---|---|---|---|---|---|---|
| 200 | 146 | 31 | 1 | 22 | 177 = 88.5% | 89.0% |

Strict share (README read bar, integration check of 13 Nov 2026): 146/200 = **73.0%** (certain words only). The 88.5% above is the contributor's figure (certain + probable).

Under 95%: **read in part** (`reading_review` grade B). A blind shape sheet of 14 questions, answered by Brice Dudout, settled
"l'a", "il", "premier" and removed one stray sign (86.6% before). The pre-registered maximum of that sheet was 89.4%.

**Content.** A prince ("le Roy d'{y}", name in a code word not read) had the pope asked for the title of king; the pope
flatly refused, and the prince turned to the emperor. To the objection that the emperor could not grant it without his
electors, the writer was told that the emperor alone gave Cosimo of Florence his grand-ducal title. He asks that the King
be told, and that no one learn the news came from him, since it reaches him through "people of the pope's".

## Declared deviations

1. **The key is not validated by any of our tests**: five gloss tests failed or were not admissible, and the held-out
   page gives "partial" (0.457 < 0.60).
2. **Three remarks on the shape sheet were not foreseen** by its pre-registration and were applied as written: q05 ("it is
   shape 1 of question 8") made L1 t1 = m; q01 ("p") made a new sign p with no value; q02 ("a stroke from below, then an s:
   two signs mixed") set the stroke aside and left s with no value. None changed a count.
3. **The barred dumbbell is e in our key and a null in Tomokiyo's**: not settled; it touches lines 1 and 22.
4. **One reader**: an AI agent transcribed and read; Brice Dudout answered the shape sheet only. No palaeographer checked
   the page.
5. **Only pp. 513, 517-518 and 523 are read** (p. 517 added 13 Nov 2026; pp. 518 and 513 the same evening, see below). pp. 435-438, 453-454 and 504 were used to fix the
   shapes (their ciphers read as French, but they were deciphered at the time and we do not count them); the
   other letters of entry 1572 (pp. 433, 459, 491, 503, 511 ff.) are **not read**. Entry 1572 stays open apart from pp. 513, 517-518 and 523.
   Outside Colbert 338, only BnF fr. 16041 f. 271 is read (14 Nov 2026, see below).
6. **p. 517 thresholds changed before its test**: 0.45 instead of 0.60 for M5, declared in the pre-registration with the reasons
   (validation.txt, section 3). Under the old 0.60, p. 517 (0.509) would also be "partial".

## Remaining gaps

- p. 523: 22 unresolved words, mostly line 1 (the prince's name: code word y, two barred dumbbells) and the ends of lines 3-4 - blocker: open-codes.
- p. 523: the code word y (twice) not re-read with its attested value Espagne ("le Roy d'Espagne"?); the content, who seeks the royal title, would change - blocker: not-attempted.
- p. 523: a contemporary clear copy elsewhere in Colbert 338 (as p. 515 is for pp. 517-518) not searched - blocker: not-attempted.
- The barred dumbbell (e or null; p. 517 L1 and L29 favour null) and the Venus sign (o, a or [faire]) - blocker: open-codes; needs a separate, hashed key amendment and a fresh glossed page.

- p. 517: 22 probable words, 1 restored word (que) and 5 unresolved words (end of L4, last words of L29) - blocker: not-attempted; the contemporary clear copy on p. 515 gives the text of the whole letter and can settle them word by word (not yet done; e.g. the unresolved "court de ‹t…›" is "court de Savoye" there). The two "Espagne" words of y are no longer holes (y attested, integration check of PR #557).
- p. 523: 31 probable words - blocker: not-attempted; as for p. 517.
- p. 518: 16 probable, 1 restored and 4 unresolved words (L3, L8, L11, L16 end) - blocker: not-attempted; they rest on the new shapes of p. 518, whose values are probable only (`key-p518-513.tsv`), but the clear copy on p. 515 gives the text: "suivant" for `suldant`, "fermer" before "mes letres", "m'a donné de tant plus grand suspect" for `docue de tant`, "en tel pays" at the end, "[Sa] Saincteté" as restored (spot checks at integration, not a word-by-word comparison).
- p. 513: 4 probable and 4 unresolved words (Espagne for y now sure), mostly the first words of the cipher block (end of L7, start of L8; first sign cut at the margin) - blocker: open-codes.
- fr. 16041 f. 271: 16 probable, 3 restored and 5 unresolved words (line 1, the start of the page continuing f. 271 r, and two line ends; "d'Espagne" now sure) - blocker: not-attempted (the start of the letter on f. 271 r is not transcribed); ff. 271 r and 273 r of the same letter are not transcribed (f. 272 r and v are, since PR #767).
- The frozen files of the three tests (PREREG-KC02 with the hashed key file and the frozen block bab39c61...; PREREG-KC03 and the K-C03 key b734cb37...; PREREG-KC03b, AVENANT-1, K-C03.1 eddc33b7..., the frozen f. 271 block 1bd8bb77... and the tool mlex2.py) - blocker: not-attempted; still not in the repository after PR #557: the committed `key-p517.tsv` quotes the frozen hash aa7d73db in its own header and hashes to 98ef85f6, and `key-f16041-271.tsv` and `transcription-f16041-271.txt` carry headers and do not hash to the stated values, so they are copies, not the hashed files; the contributor can send them.
- f. 272 r: the interlinear marks (above lines 6-10, 12, 13, 15 and 20) are not transcribed, and it is not known whether they are contemporary - blocker: not-attempted (no transcription made; the dating of the hand and ink was not attempted either, and we cannot judge it from the Gallica image); see "Interlinear marks of f. 272 r" below. Accepted as a recorded gap at the integration of PR #767 (decision by Daniel Bourdeau, 2 Dec 2026): the Gallica image is public, so it is not an outside blocker; the transcription is asked for as follow-up work.
- f. 272 r and f. 272 v: the four g8 words of the shape sheet (maniere, frere, repos, "et" L23) - blocker: open-codes; the checker matched neither candidate shape.

Not gaps of this reading: the other letters of entry 1572 (pp. 433, 459, 491, 503, 511 ff.). They are other documents of the volume, not transcribed in this round (no reserve with a literal gloss is left in this volume to test a new key); this target is Colbert 338 pp. 513, 517-518 and 523 and fr. 16041 ff. 271, 272 r and 272 v only. The many other cipher letters of fr. 16041 (ff. 269-280) and fr. 16042 (1585-86) are not gaps of this reading either.

## Escalation

- [x] siblings: the neighbouring pages of Colbert 338 (pp. 435-438, 453-454, 504) opened and used for shapes; Clairambault 348 ff. 304-305 checked (the same letter as Clairambault 349 f. 3, already read).
- [x] clear-pages: the clear lines at the foot of pp. 436-437 and 453 checked as decipherments (V3, V5).
- [x] known-keys: Tomokiyo's d'Este key (the series' key) applied; it fits the whole file.
- [x] print: no edition of Colbert 338 or of fr. 16041-16042 found; Favalli 2024 (CHMO 49/2) read in full text: it covers 1569-1580 and does not mention this request; Favalli's thesis (Teramo / École des chartes 2021, HAL tel-03435435, 1559-1580) not read in full (HAL blocked our fetch), its abstract covers 1559-1580 only.
- [x] key-rebuild: probable words placed on the training pages (aj = f); newt = nn found by reading; K-C02 (sig = m, A = [fait]) on 13 Nov, validated on p. 517.
- [x] retry: every unresolved word retried with the reading key after the shape sheet.
- [ ] clear-pages (again, 14 Nov 2026): p. 515 (view 271, right page) is a contemporary clear copy of the letter pp. 517-518, found at the integration check of PR #557; the word-by-word comparison with the readings of pp. 517 and 518 is the next step. A clear copy of p. 523 was not searched for.

## Prior work

Catalogue 1572 was open, and there was no target, PR or issue for Colbert 338 p. 523, when checked through the GitHub API
(origin/main e2315f8a, 5 Nov 2026). Cryptiana (Tomokiyo, henryiii.htm, re-read 5 Nov 2026) uses fr. 16041-16042 only and
gives the table, no edition of a letter, and nothing on a royal title. Alessandra Favalli, "Questo titolo conosciuto da
tutto il mondo…", *Cuadernos de Historia Moderna* 49/2 (2024): full text read; it treats the Este-Medici precedence quarrel
up to 1580 and does not mention a request for a royal title in 1584-85, Luigi d'Este's dispatches of those years, or any
cipher. Favalli's doctoral thesis *Il rango e la dinastia* (Teramo / PSL École nationale des chartes, 2021; HAL
tel-03435435): **not read** (the HAL page blocked our fetch, and the API lists no file); its abstract covers 1559-1580.
WAINUT and Brackx have no part in this target. No edition of fr. 16041-16042 found. If either source prints this advice,
we will credit it.

## p. 517 (added 13 Nov 2026)

**Document.** p. 517 (Gallica view 272, right page): the whole page in cipher, 29 lines, 1,094 signs, no gloss, no signature; the
letter runs on to p. 518 (about 17 cipher lines, not transcribed). Same hand and system as p. 523.

**Key K-C02** (`key-p517.tsv`). K-C01 plus four changes made only on pages already seen: sig = m ("mesmes" twice, "Maiesté", "de Mets",
"s'em-", p. 436), A = [fait] (seven places on pp. 436, 438, 453, 523), Venus sign = [faire] (one place, p. 523), newt = nn. Frozen and
hashed before p. 517 lines 4-29 were transcribed.

**Validation** (`validation.txt`, section 3). Pre-registration hashed before transcription; block = p. 517 lines 4-29 (979 signs; lines
1-3 had been seen in October and were left out); two transcription passes, 17 differences settled on the image, frozen before decoding;
one run: **M5 = 0.509** against **0.067** for the best of 200 shuffled keys; thresholds >= 0.45 and >= +0.30, fixed before from the clear
texts of the volume (which themselves score 0.50-0.73) and from a sensitivity test (5% wrong tokens already give a median of 0.35).
**Validated.** After the measurement, the reading contradicts one change: the Venus sign is o in L1 and a in L28, not [faire].

**Reading** (`reading-p517.md`, `translation-p517.md`). 231 words: 201 certain, 22 probable, 3 restored, 5 unresolved = **96.5%: read** by the contributor's count (certain + probable)
(`reading_review` grade A). Strict share (README read bar): **201/231 = 87.0%, read in part**; see the integration check below. Each probable word is justified in the reading file. The writer heard that the pope was told, from the court of
‹T…›, that "this duke" had letters from the King of [Spain] urging him to make war on Henri III and protect Marshal de Montmorency
(Damville); he doubts it, explains Montmorency's fears of Joyeuse around Clermont-de-Lodève and his letters to [Spain], and hopes that
Poigny's mission has calmed him, as the levy of 4,000 foot in the State of Milan has melted away. "Spain" is the code word `y`
(also on p. 523, unread there), restored by sense only and not counted at that check (since attested by pp. 513 and 515 and counted as sure: see the integration check of PR #557 below).

**Prior work for p. 517.** No edition of Colbert 338 found (see above); one web search on Poigny, Montmorency, Joyeuse and
Clermont-de-Lodève in 1584 found nothing printing this advice. Tomokiyo's table is again the key; we claim only the transcription, the
added values and the reading.

## Integration check (13 Nov 2026, PR #546)

Done on the files as submitted.

- **Own decoder** (written from `key-p517.tsv`, not the contributor's code): `transcription-p517.txt` decoded line by line equals the letter lines of `decryption-p517.txt` on all 29 lines. 1,092 signs in the file (the profile says 1,094), 979 in lines 4-29 as stated.
- **M5, own implementation.** No measuring script is in the PR. Re-implemented from the description in `validation.txt` (French lexicon of the repository, frequency >= 5, words of 5+ letters, accents removed, j->i, v->u, y->i; dynamic programming over lines 4-29; code words spelled out as letters; 200 shuffles of the letter values, seed 517): **M5 0.509**, best control 0.068, median 0.025 (contributor: 0.509, 0.067, 0.025). With the code words dropped instead: 0.525 against 0.054. The test reproduces.
- **Hashes and order of events.** By the contributor's record only: the pre-registration, the frozen key file and the frozen block are not in the PR, so their hashes cannot be recomputed, and no external timestamp exists. The committed `key-p517.tsv` hashes to 98ef85f6...; it carries the frozen value aa7d73db in its own header, so it is a later copy of the key. The M5 bar of 0.45 (0.60 for p. 523) was set before the test by the contributor's record; under 0.60 the p. 517 result would also be partial.
- **Images.** Gallica IIIF through `openapi.bnf.fr` (btv1b10033937d, f272, no bot check): lines 1, 2 and 20 at full resolution, about 110 signs, all agree with the transcription (the code word y stands in L20 as transcribed, "escript en y"; L5's y was not looked at).
- **Strict share.** p. 517: 201 certain of 231 words = **87.0%**; holes: 22 probable, 3 restored (Espagne twice from the code word y by sense, que), 5 unresolved. p. 523: 146/200 = **73.0%** (31 probable, 1 restored, 22 unresolved). The contributor's figures, 96.5% and 88.5%, count probable words as read; they are theirs. Both pages are read in part. "Spain" for y is a sense-only value and stays a hole.
- **Reading.** The p. 517 decryption reads as French in its certain words (que le pape a esté advisé de la court de ... que ce duc auoict eu letres du Roy d'[y] de vouloir resolument mouvoir guerre au Roy; la levée des quatre mil hommes de pied qui se faisoict sur l'estat de Milan); the translation follows it.
- **Prior art and duplicates.** Colbert 338 p. 517 is in no other target, lead or catalogue entry than 1572 (grep of the shelfmark and view). Key credit stays with Tomokiyo.

## pp. 518 and 513 (added 13 Nov 2026, after PR #546)

**Documents.** p. 518 (view 273, left page): lines 1-16 in cipher, the end of the p. 517 letter (490 signs), then two nulls and a
postscript in clear Italian. p. 513 (view 270, right page): a letter of 2 January 1585 signed by Luigi d'Este, in clear French
except a cipher block from the end of line 7 to line 13 (208 signs); the left margin carries a contemporary decipherment of that block,
partly lost in the binding.

**Transcription.** Two passes for each page: pass A by one AI agent, pass B by a second AI agent working blind (own crops, no key,
no access to pass A); 17 differences on p. 518 and 11 on p. 513, settled on zoomed crops (sense used only as a tie-break, declared).
The margin of p. 513 was not looked at until the transcription was frozen and the no-test decision recorded.

**Key.** The pages were decrypted with K-C02 **unchanged** (`decryption-p518.txt`, `decryption-p513.txt`). Values for the shapes K-C02
leaves open or contradicts were gathered from p. 517 (after its test) and p. 518 and listed in `key-p518-513.tsv`: Venus sign = o,
barred dumbbell = null, y = [Espagne], and five new shapes of p. 518 (X with a curved stroke = o, f crossed by a double = = f, plain long s
= u, three tight loops = p, cross with a looped head = a) each from one place. They were frozen as key K-C03 with a pre-registration naming p. 513 as held-out block, but
that block has 208 signs, under the 300 the pre-registration required, so **no test was run** and these values are **probable only**
(validation.txt, section 4).

**Reading.** p. 518 (`reading-p518.md`, `translation-p518.md`): 108 words, 87 certain, 16 probable, 1 restored, 4 unresolved = 95.4%
(grade B as a page); with p. 517 the letter is 326/339 = 96.2%. These are the contributor's figures (certain + probable); by the strict
README count of the integration check above, **p. 518 is 87/108 = 80.6%**, read in part. **Shape sheet (14 Nov 2026)**: three doubtful signs (p. 518 L1 "6",
p. 513 L8 "r2" and its first sign) were shown blind to Brice Dudout as shape thumbnails (no values, two controls, both right): "6" = plain o
(d), giving "[pour] estre de la nature" (was 101/107 = 94.4%, letter 95.9%); p. 513: N and the section sign, no change in the count. The writer asks that the news be referred to His Majesty, doubts the
pacification with Montmorency will succeed, then reports his audience: discussing Languedoc with the Pope, who ordered him to do all he
can so that the King comes to terms with Marshal de Montmorency to calm the troubles. p. 513 (`reading-p513.md`, `translation-p513.md`):
47 words, 38 certain, 5 probable, 4 unresolved = 91.5% (contributor's count; strict **38/47 = 80.9%**, read in part): according to the sieur de Longlée, in [Spain] they are scheming in case the Church
changes its shepherd, strengthening their designs and weakening the others', and express orders have been sent to Rome. The margin
decipherment reads "…oy qu'en Espaigne [le sieur] de Longlée [m'a]dvise qu'ilz font [pra]tiques si l'eglise [chan]geoit de pasteur …
ordre exprès … pour le service du Roy", which also gives **Spain for the code word y** (restored by sense only on p. 517).

**Prior work.** p. 513 was deciphered at the time (margin), so its text is not new; we add the transcription and the check of the key.
p. 518: no gloss, no edition found (three web searches on Luigi d'Este's letters to Henri III / Villeroy, Longlée in 1585, and Desjardins'
*Négociations diplomatiques de la France avec la Toscane*, whose tome IV prints the Florentine envoys' dispatches, not d'Este's French
letters; not checked page by page). Tomokiyo's table is again the key.

## BnF fr. 16041 f. 271: a new letter in the same cipher, and a held-out test of K-C03.1 (14 Nov 2026, after PR #546)

- Source: BnF fr. 16041 (Gallica btv1b9060909s; images: source gallica.bnf.fr / BnF, not reproduced), Luigi d'Este's letters to Villeroy.
  Tomokiyo built his table on this volume but cites only ff. 259 and 264 and prints no decipherment; views 524-537 were excluded.
- f. 271 (view 551) is a whole page in cipher (23 lines, 677 signs) of a letter signed by the cardinal on f. 273 r (April 1584). Unlike Colbert 338,
  the groups are separated by vertical strokes (word separators, no value).
- K-C03.1 (the probable values of pp. 517-518 frozen as K-C03, plus a clerical fix) was pre-registered against this page and measured once:
  M5 0.451 vs 0.077 (gap 0.374), thresholds 0.45 / +0.30: validated at the bar, by a margin of 0.001 only (validation.txt section 5).
- Read (`reading-f16041-271.md`, `translation-f16041-271.md`): 160 words, 135 certain, 17 probable, 3 restored, 5 unresolved. Contributor's
  count (certain + probable) 152/160 = 95.0%; strict README count, as in the integration check above, **135/160 = 84.4%, read in part**.
  Content: the Pope's failing health, his stay in the country, and d'Este's plan to plead the King's case against
  Montmorency "as of himself", Montmorency being backed by "someone greater" (Spain). New on this page: g8 = m, X with doubled arms = u.
- Open: ff. 271 r and 272-273 of the same letter (cipher, partly glossed between the lines) not transcribed; many more cipher letters in
  fr. 16041 ff. 269-280 and fr. 16042 (1585-86).

## Integration check (14 Nov 2026, PR #557)

Done on the files as submitted (three commits rebased on our integration of PR #546).

- **Own decoders.** Written from `key-p517.tsv` (K-C02) and `key-f16041-271.tsv` (K-C03.1), not the contributor's code: `transcription-p518.txt` (490 signs), `transcription-p513.txt` (208) and `transcription-f16041-271.txt` (677, separators removed) decode to exactly the letter lines of `decryption-p518.txt`, `decryption-p513.txt` and `decryption-f16041-271.txt`.
- **M5 on f. 271, own implementation** (as at the p. 517 check, with the Italian lexicon added and the higher of the two taken, separators removed, code words spelled out): **0.451 (fr), 0.374 (it)**, as stated; 660 of 677 signs with a value or a null, as stated. The best of 200 shuffled keys is 0.110 with seed 271 in our shuffling and 0.080-0.106 with three other seeds (contributor: 0.077), so the gap stays above 0.30 whatever the shuffle. The pass is at the bar, 0.451 against 0.45, by the contributor's pre-registration; the score itself reproduces to the third decimal.
- **Frozen files.** Not supplied by this PR either, for any of the three tests (p. 517's PREREG-KC02, key and block; PREREG-KC03 and K-C03; PREREG-KC03b, AVENANT-1, K-C03.1, the f. 271 block and mlex2.py). The committed key and transcription of f. 271 carry headers and do not hash to the values stated (0a8af863 and bd37a157 for the files; the stated values are eddc33b7 and 805a826f / 1bd8bb77). The order of events, the 300-sign rule for p. 513 and the thresholds are by the contributor's record.
- **Images** (Gallica IIIF through `openapi.bnf.fr`, full resolution, no bot check): p. 518 (btv1b10033937d f273, left page) lines 1, 2, 8 and 9, about 125 signs, agree (the "6" of L1 is an o with a tick, as the shape sheet found); p. 513 (f270, right page, numbered 513 in the series 511 / 513 / 515 / 517) lines 8 and 9, about 60 signs, agree, with the code word y the ninth sign of L8; f. 271 (btv1b9060909s f551) lines 1, 2 and 10, about 80 signs, agree, with the three interlinear glosses where stated.
- **The margin of p. 513**, read on the image: "…oy qu'en Espaig[ne] / …de Longlée / …dvise qu'ilz font / …tiques si l'eglise / …geoit de pasteur / …tiffiant leurs / …saings et / …oiblissant ceulx / …aultres, et / …a esté envoy[é] / ordre exprès / …pour ce que / …chose tant / …portant pour / …ruice du Roy". It agrees with the reading where both are legible, and "qu'en Espaig[ne]" stands where the cipher has `x f oo N y`.
- **p. 515: a contemporary clear copy of the letter pp. 517-518.** The right page of view 271, numbered 515, is in clear French, headed "Ce memoire doit suivre apres la letre de Cardinal de Pellevé qui est cy dessus pag. 425", and begins "Depuis vous avoir escript presentement je viens d'estre adverty d'une personne qui aultrefois m'a dict des choses qui sont reussies veritables, que le pape a esté advisé de la court de Savoye, que ce duc avoit eu letres du Roy d'Espaigne de vouloir resolument mouvoir guerre au Roy…"; it runs through "…et appaiser les troubles qui sont en tel pays" (the end of p. 518's cipher) and then gives the postscript, in French, that p. 518 has in clear Italian. Looked at on the image at integration line by line, but not transcribed in full; not used by the contributor (nothing in the PR mentions it) and not used for any count except to attest y. Consequences: (1) the text of pp. 517-518 was known at the time, as that of p. 513 was; (2) "court de ‹t…›" is the court of Savoy, and since the copy begins "Depuis vous avoir escript" like p. 517, p. 517 is the start of the memoir (not the continuation of a lost page, as `reading-p517.md` supposed); (3) the filing note ties the memoir to Cardinal de Pellevé's letter at p. 425: whether Pellevé or d'Este wrote it is not settled here; (4) every probable and unresolved word of pp. 517-518 can now be checked against it (a gap, not done).
- **y = Espagne is attested.** Two contemporary witnesses of this cipher give the value at the places where y stands: the margin decipherment of p. 513 ("qu'en Espaig[ne]") and the clear copy p. 515 ("du Roy d'Espaigne", p. 517 L5; "escript en Espaigne", p. 517 L20). A value given by a contemporary decipherment of the same cipher is not a sense-only value, so the y words count as sure: **p. 517 203/231 = 87.9%** (was 201/231), **p. 513 39/47 = 83.0%** (the contributor had 38/47 with Espagne probable), **f. 271 136/160 = 85.0%** (contributor 135/160 with "d'Espagne" probable); p. 518 has no y (87/108 = 80.6%, recounted, unchanged). p. 523's two y words are a reading question, not a recount (the word list has no "Espagne"): left as a gap. The contributor's own figures stay as he gave them.
- **Strict counts recomputed by script** from the word lists of `reading-p518.md`, `reading-p513.md` and `reading-f16041-271.md` (bare word certain, `{}` probable, `[]` restored except code words, `‹›` unresolved): 87/16/1/4, 38/5/0/4, 135/17/3/5 before the y change, as the contributor stated.
- **Second reader.** The blind shape sheet of 14 Nov 2026 was answered by Brice Dudout, the contributor himself, a person, from shape thumbnails with no values and two controls; it is a second human look at three signs, not an independent palaeographer.
- **Prior art and duplicates.** fr. 16041 is not in `catalogue.json` or `research/leads.json` except as the source of Tomokiyo's table in the vetting of entry 1572; f. 271 is in no other target. It shares the key, so it stays in this target (one key, one entry). Colbert 338 pp. 513 and 518 belong to entry 1572.

## BnF fr. 16041 f. 272 r: the next page of the f. 271 letter, a held-out test of K-C04 (17 Nov 2026)

- f. 272 r (view 552; source gallica.bnf.fr / BnF, not reproduced) continues f. 271 v: a whole page in cipher, 24 lines, 752 signs, with the same word separators.
  Never transcribed or decoded before; prior art checked first (no other target, PR or issue on fr. 16041 f. 272; Tomokiyo cites ff. 259 and 264 only).
- Key K-C04 (K-C03.1 + g8 = m and new3 = u, learned on f. 271 after its test) was pre-registered against this page and measured once:
  **M5 0.414 vs 0.097 (gap 0.317): partial** (bar 0.45 / +0.30; the stricter bar asked for in the brief, 0.85 of the lexical ceiling, was not met either:
  R = 0.65). Two blind transcription passes by AI sub-agents, 92 differences settled by written rules before decoding (validation.txt section 6).
- Read **in part** (`reading-f16041-272r.md`, `translation-f16041-272r.md`): 179 words, **125 certain = 69.8% strict** after the blind shape check of 18 Nov 2026 (114 = 63.7% before), 33 probable, 21 unresolved
  (certain + probable 88.3%). After the test the reading found g8 = e on this page (not m) and several = transcribed for // (t): these are reading
  values only, and every word that needs one is counted probable.
- Content: the writer fears his words will be "thrown to the wind" with a man "so cold"; the King of Spain, beyond his eighty galleys, wants two hundred
  and has ordered work "at Naples, Sicily" and wherever timber is to be had; Cardinal Madruzzo ("Madrusi"), brother of the Emperor's ambassador, asked about
  "the marriage of him and the daughter of Spain", had word that the business... (continues on f. 272 v). The match is most likely Savoy's with the
  Infanta Catalina Micaela (married March 1585): an inference, not on the page.
- Blind shape check (18 Nov 2026): Brice Dudout answered a sheet of 25 boxed signs (4 controls on sure words, all as expected); // (t) and
  o-with-stem (l) confirmed in 11 words of f. 272 r and 6 of f. 272 v, now certain; the small looped sign (g8) in maniere, repos, frere and "et" (L23)
  matched neither candidate shape for him, so those words stay probable (`reading-f16041-272r.md`, `reading-f16041-272v.md`).
- Open: f. 271 r and f. 273 r of the same letter (images at full resolution on the contributor's disk, not transcribed). f. 272 v: see below.

## BnF fr. 16041 f. 272 v: key K-C05 tested once on a new page, failed by 0.004 (17 Nov 2026, evening)

- K-C05 = K-C04 + five values learned on f. 272 r after its test (g8 = e, new4 = l, new6 = u, ß = x, sdot = m; counts in validation.txt section 7),
  frozen and pre-registered with the same metric and bars as section 6 before f. 272 v (view 553) was transcribed. f. 272 v was never transcribed
  before, here or by anyone else in this repository; f. 273 r (mostly clear) was kept aside.
- Interlinear glosses masked on every image used; two blind transcription passes (AI sub-agents), 60 differences settled by a third blind AI sub-agent
  with written shape rules; 522 signs frozen before decoding. One measurement: **M5 0.391 vs 0.095 for the best control, gap 0.296: FAILED**
  (bar 0.45 / +0.30 missed by 0.004 on the gap; R = 0.62 against 0.85). The key still ranks first of 201; the page decodes into French that reads in places.
- Read **in part** (`reading-f16041-272v.md`, `translation-f16041-272v.md`): 120 words, **79 certain = 65.8% strict** after the blind shape check of 18 Nov 2026 (73 = 60.8% before), 13 probable, 1 restored,
  27 unresolved (certain + probable 76.7%). After the test the reading found new3 = o here and, again, o transcribed for o-with-stem in about ten words.
- Content: the business (the marriage of f. 272 r) "was cooling off"; asked whether the King had asked to be vicar of the Empire ("vicaire de l'Empire"),
  he answered that he knew nothing, that it looked to the Emperor alone, but that the Electors would have to be dealt with, and that it could never succeed.
  Which king is meant is not on the page.
- Frozen files of this test (pre-registration in French, key, block, script, measurement, hashes) are in `kc05-frozen/`.

## Credits

- `tomokiyo`: key or decipherment used (the table; we do not claim the key).
- `dudout`: transcription, shape names, the added values, the test and the reading.
- `bourdeau`: pointer (catalogue entry 1572).

## Files

`transcription.txt`, `decryption.txt`, `key.tsv`, `validation.txt`, `reading.md`, `translation.md`, `profile.json`; for p. 517: `transcription-p517.txt`, `decryption-p517.txt`, `key-p517.tsv`, `reading-p517.md`, `translation-p517.md`; for pp. 518 and 513: `transcription-p518.txt`, `decryption-p518.txt`, `reading-p518.md`, `translation-p518.md`, `transcription-p513.txt`, `decryption-p513.txt`, `reading-p513.md`, `translation-p513.md`, `key-p518-513.tsv` (probable values); for fr. 16041 f. 271: `transcription-f16041-271.txt`, `decryption-f16041-271.txt`, `key-f16041-271.tsv` (K-C03.1), `reading-f16041-271.md`, `translation-f16041-271.md`; for fr. 16041 f. 272 r: `transcription-f16041-272r.txt`, `decryption-f16041-272r.txt`, `key-f16041-272r.tsv` (K-C04), `reading-f16041-272r.md`, `translation-f16041-272r.md`; for fr. 16041 f. 272 v: `transcription-f16041-272v.txt`, `decryption-f16041-272v.txt`, `key-f16041-272v.tsv` (K-C05), `reading-f16041-272v.md`, `translation-f16041-272v.md`, `kc05-frozen/`.


## Review limits for f. 272

The bare words promoted after the shape sheet can differ from the frozen decoder output: eleven on f. 272r and six on f. 272v. The reading files list those decisions. The frozen transcriptions and decodes still represent the materials used for the measurements.

For f. 272v the interlinear notes were masked on every image used, and their text was not read. For f. 272r see "Interlinear marks of f. 272 r" below. Added on 2 Dec 2026 in `dudout/` (README there):
- `tools_metric.py`, the loader that `mlex2.py` imports. With it, both frozen measures rerun to the same figures: K-C04 0.414 against 0.097, K-C05 0.391 against 0.095.
- `kc04-frozen/`, the frozen files of the K-C04 test on f. 272r: the pre-registration, the key, both blind passes, the arbitration, the block, the output and the tools. They check against the `SHA256SUMS` of the time.
- `shape-sheet-1711/`: the shape sheet with its images removed, its answer key, the exported answers with their hashes, and our application note.
The order of events still rests on our record: local hashes, no external timestamp.

## Interlinear marks of f. 272 r

- The marks were not masked for the K-C04 transcription. The line crops were cut from the full image (`kc04-frozen/tools/cropm.py`), so both blind passes saw them.
- Neither pass read them:
  - Pass B's header says that small "9"s, dots and letters above the signs are interlinear writing, to be ignored. The exception is an o topped by a small 9, read as the cipher sign dl.
  - Pass A ignored the "interlinear letters". Its notes name only an interlinear "t" above a sign in L09 and a cross, perhaps a "+", at the top of L24.
  - The arbitration rule for L09 calls the cross above a "marque interlinéaire".
- No text of a mark was read or used before the measure. The agent who wrote the pre-registration had seen the page only at 900 px.
- The shape sheet masked the notes nearest its targets: above "oultre" (L10-11), below "frere" (L19-20) and above "tel" (L09). One target, "qu'il" (L12), was set aside because a stem and a note overlap there.
- **Not done:** the pre-registration says the notes would be transcribed after the cipher was frozen. That was not done for f. 272 r. For f. 271 v, the notes were transcribed after its freeze.
- **Not known:** whether the marks are contemporary. Some may be letters written by a decipherer, as on f. 271 v, and others may be checking marks. We have not examined the hand or the ink, and we do not claim either way.
- A transcription now would be informative only, because the page was used for the K-C04 measure.

## Integration check (2 Dec 2026, PR #767)

By Claude (AI agent) for Daniel Bourdeau; decisions by Daniel Bourdeau, 2 Dec 2026.

- **Files checked, not rerun.** `dudout/kc04-frozen/SHA256SUMS`: 14/14 (13 directly; pass A is listed under an absolute path on the contributor's disk and its committed copy hashes to the listed `195f1adf...`; the file is the frozen record and is left as it is). `kc05-frozen/SHA256SUMS`: 6/6. The shape-sheet answers (sha256 `3cfa97b9...`, sha1 `8d352502...`) and answer key (`dbdc4f57...`) hash as stated in `dudout/README.md`; no hash was posted before 2 Dec, so the order answers-then-key rests on the contributor's record. `kc04-frozen/tools/mlex2.py` is identical to `kc05-frozen/mlex2.py`. The reruns of both M5 measures with `tools_metric.py` (0.414 against 0.097, 0.391 against 0.095) are the contributor's: the contributor's scripts were not run here. Our own M5 of 17-18 Nov gave 0.414/0.08 and 0.382/0.084, the same verdicts.
- **Reading reviews.** f. 272 r and f. 272 v were read as sentences by the reviewer against their translations and graded B (coherent but raw, many marked holes; strict 125/179 = 69.8% and 79/120 = 65.8%, read in part). The Codex grades of 29 Nov, run for the contributor, are kept as author notes in `profile.json`, not as the reading review (decision by Daniel Bourdeau, 2 Dec 2026). The transcriptions were not compared with the images.
- **Interlinear marks of f. 272 r** stay a recorded gap, `blocker: not-attempted` (decision by Daniel Bourdeau, 2 Dec 2026): they are not part of the counted cipher text and K-C04 was frozen before the blind passes, so they could not have entered the measured key; they matter only if they prove to be a contemporary decipherment, a second witness. Their transcription is asked for as follow-up work.
- Class unchanged: all seven passages read in part.
- Page: `docs/este1585.html` updated 2 Dec 2026 for f. 272 r and v (seven passages); claims review by a separate reader owed.

## Further reading (21 Dec 2026, #2991)

By KubaFracek, with AI agents (Gemini Helium High orchestrated by Gemini Neon). All images fetched via public BnF Gallica IIIF (`btv1b10033937d` views 260-280 and `btv1b9060909s` views 551-553; source gallica.bnf.fr / BnF, reuse allowed with credit; no image committed). Frozen transcriptions, decryptions and `dudout/` / `kc05-frozen/` archives were **not** modified; `reading_review` entries were left untouched for maintainers to grade.

### Summary of strict read shares (certain words only, README bar)

| Passage | Before (PR #767) | After (21 Dec 2026) | Change | Breakdown (C / P / R / U = total) | Certain + probable |
|---|---|---|---|---|---|
| Colbert 338 p. 523 (`reading.md`) | 146/200 = **73.0%** | 165/195 = **84.6%** | **+11.6 pp** | 165 / 16 / 2 / 12 = 195 | 181/195 = 92.8% |
| Colbert 338 p. 517 (`reading-p517.md`) | 203/231 = **87.9%** | 207/229 = **90.4%** | **+2.5 pp** | 207 / 20 / 2 / 0 = 229 | 227/229 = 99.1% |
| Colbert 338 p. 518 (`reading-p518.md`) | 87/108 = **80.6%** | 96/108 = **88.9%** | **+8.3 pp** | 96 / 7 / 5 / 0 = 108 | 103/108 = 95.4% |
| Colbert 338 p. 513 (`reading-p513.md`) | 39/47 = **83.0%** | 41/47 = **87.2%** | **+4.2 pp** | 41 / 2 / 0 / 4 = 47 | 43/47 = 91.5% |
| fr. 16041 f. 271 v (`reading-f16041-271.md`) | 136/160 = **85.0%** | 137/160 = **85.6%** | **+0.6 pp** | 137 / 15 / 3 / 5 = 160 | 152/160 = 95.0% |
| fr. 16041 f. 272 r (`reading-f16041-272r.md`) | 125/179 = **69.8%** | 128/179 = **71.5%** | **+1.7 pp** | 128 / 30 / 0 / 21 = 179 | 158/179 = 88.3% |
| fr. 16041 f. 272 v (`reading-f16041-272v.md`) | 79/120 = **65.8%** | 82/120 = **68.3%** | **+2.5 pp** | 82 / 11 / 1 / 26 = 120 | 93/120 = 77.5% |

All seven passages stay **read in part** (under 95% strict). On pp. 517-518 each of the 337 words has its counterpart in the contemporary clear copy on **p. 515** (`p515-clear-copy.md`); words garbled or cut in the cipher are restored from that copy, not confirmed by it. Note that p. 517's denominator drops 231 -> 229 because the three broken fragments `‹ue› ‹iles› ‹?e›` are the single word `[vueillez]`; p. 523's drops 200 -> 195 after removing 5 non-word null tokens (`oob` x4, L4 `M`).

### Key and visual audit across all 7 passages

- **`oob` = null (23/23 places)**: confirms Tomokiyo's table and refutes K-C01's `e`. Appears on p. 523 L1 (x2) and L22 (x3), p. 517 L1 (x2), L2 and L29 (x2), p. 518 L5 (x3, giving `com` matching f. 272 r/v), f. 271 L01 (x2) and L23, f. 272 r L01 (x2) and L24 (x2), and f. 272 v L01, L04 and L18 (`M eps oob Z` immediately before clear French).
- **`ven` = `o` (3/3 genuine places)**: p. 517 L1 (`avoir`), p. 518 L5 (`l'on`), f. 271 L23 (`coustumiers`). Zoomed inspection of `btv1b10033937d/f275` shows p. 523 L15 is **`venT` = `[faire]`** (square/hooked foot), and `f272` shows p. 517 L28 is a distinct double-barred sign **`‡`**, not `ven`.
- **`y` = `[Espagne]` (8/8 places)**: attested by p. 513 margin (`en Espaigne`) and p. 515 clear copy (`d'Espaigne`, `en Espaigne`). On p. 523, zoomed inspection shows **`th o y M`** at both L1 and L4 end (L4 t32 had been mis-transcribed `Z7`; L4 t4 is large `M` = null, not `m`). Whether the clerk wrote `y` accurately for Philip II or substituted it for another prince is left open as a historical question beyond the cipher text.
- **`A` = `[fait]`**: confirmed directly by the contemporary interlinear gloss on f. 272 v L07 (**`destre fait vicaire`** over `tt 13 g8 A nvA2 k al 13 g8`). Exceptions kept honest: p. 523 L11 (boxed `A` between `de` and `fut`, restored as `[Florence]`, not entered in `key.tsv`) and p. 517 L18 (`feu[A]t` = `fut`, slip).
- **`g8` (37 places audited)**: two distinct glyphs share one transcription label — theta-like `m` on f. 271 (2 places: `retombe`, `maladies`), small looped `e` on f. 272 r (11 places) and f. 272 v (24 places). The 4 blind-sheet words on f. 272 r (`maniere`, `repos`, `frere`, `et` L23) remain probable.
- **Single-place shapes attested by p. 515 / p. 513**: `dag = a`, `Xc = o`, `feq = f`, `fnb = u`, `ssi = p`, `eqtt = f` (p. 513 margin).
- **Reading copy of p. 523 updated**: `transcription.txt` updated at L4 (`m` -> `M`, `Z7` -> `y`) and L15 (`ven` -> `venT`); `key.tsv` `value_reading` updated (`value_measured` untouched); `decryption.txt` regenerated mechanically.

### Negative result: clear-copy search for p. 523

Colbert 338 views **f260-f269**, **f274** (p. 521, a letter of January 1585 mentioning Brulart and absolution, unrelated to p. 523), and **f276-f280** were inspected on Gallica contact sheets and zoomed crops. **No contemporary clear copy of p. 523 was found** in that span.

### Interlinear glosses of f. 272 r and f. 272 v (informative only)

Zoomed Gallica IIIF crops (`btv1b9060909s`, views 552 and 553) show that the recorded interlinear marks on **f. 272 r** are a **contemporary 16th-century decipherment** in the same Italian-French secretarial hand as f. 271 v (`silestura`), including `doute` (L03), `tel` and `nostre parti[...]` (L09), `si a napgles reci[?] ee` (L14, `a Naples Sicile`, final letters of `Sicile` faint), and `gli n di` (L20, `d'indisposition`). On **f. 272 v** (unmasked public scan; K-C05 remains failed by 0.004 as originally measured on masked images), the same hand writes `destre fait vicaire` (L07), `resp[o]nd[i]` (L09), `d'entretan[i] en cor[es]` (L13), `est ... respe[ct]` (L14), `troit` / `jamai` (L15), and `reus` (L16). The clear French foot immediately following `M eps oob Z` on f. 272 v L18 was also partially transcribed (`reading-f16041-272v.md`, not pooled).

### Updated remaining gaps (21 Dec 2026)

- **Closed (6)**: (1) p. 523 `y = [Espagne]` re-read (L1 and L4 end); (2) p. 523 clear-copy search in Colbert 338 f260-f269, f274, f276-f280 (negative result); (3) p. 517 word-by-word check against p. 515 (0 unresolved left); (4) p. 518 word-by-word check against p. 515 (0 unresolved left, French postscript transcribed); (5) p. 523 probable-word audit (15 promoted, 16 stay probable); (6) f. 272 r interlinear marks transcribed (plus f. 272 v glosses & clear foot).
- **Substantially narrowed, still open**: `p. 523` 12 unresolved words (L1 cipher name `{longmnna}` `{quiuigdage}` and short slips; `blocker: open-codes`); `p. 513` opening three groups `sin [Roy] o nmi` and lone `x` after `Longl` (`blocker: open-codes`); `g8` 4 blind-sheet words on f. 272 r (two distinct glyphs sharing one label; `blocker: open-codes`); `p. 523` boxed `A` = `[Florence]` at L11 (restored, not in `key.tsv`); `f. 271 r` and `f. 273 r` not transcribed (outside the 7 measured passages).
- **Still open (external)**: frozen pre-registration files of `K-C02`, `K-C03`, and `K-C03.1` (held only by contributor Brice Dudout).

### Transcription doubts (21 Dec 2026)

- `p. 523 L4 t32` visually `y` (was `Z7`), `L4 t4` visually large `M` null (was `m`), `L15 t24` visually `venT` (was `ven`).
- `p. 517 L4 end` and `L28 t10` show a distinct double-barred sign `‡` (not `tt`, not `ven`); `p. 517 L29` final `z` of `vueillez` is cut/faint.
- `f. 272 r L14` gloss over `Sicile` reads `reci[?] ee` / `seci[?]`, faint at the end.
- `p. 515` postscript secretary name reads `sr Tassot [?]`, uncertain reading of the surname.

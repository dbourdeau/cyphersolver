# bonus1453: four postscripts of Johannes Bonus on messer Tiberto (DECODE R5516, R5519, R5522, R5445), read with the key page Cremona, ms. Albertoni 97, f. 47r (catalogue 2634, family G; R5445 from catalogue 2403)

Status: in progress. **Read in part** (method: read after matching with key from external sources). Contributed: the sign lists, key table and readings are by Jakub Frąckiewicz (issues #2556 and #2553, 16 Dec 2026; one AI-assisted reader, Claude), folded in here on 17 Dec 2026 by a PR-review agent for the maintainers. The signs of R5516, R5519 and R5522 were checked against the DECODE images on 22 Dec 2026 (see "Independent check"); R5445 was not. The key page is dated 6 February 1453 on the library's scan; the letters carry no year.

**Result first.**
- **Reading.** Connected Italian with English for all four postscripts (his reading texts: R5516 243 words, R5519 296, R5522 337, R5445 357; `outside_KubaFracek_2026-12-16/sforza_bonus.md`, `sforza_r5445.md`). Marked gaps are few (R5516 one guess, *[concetto?]*), but the class stays *read in part* because the identification of the key page is not confirmed by a test, two letter values (both e) are set by sense, and the signs of R5445 have not been compared with the image.
- **Reproduced here** (17 Dec 2026). His two scripts (`run.py`, with the decoder of his exp27), run in a scratch copy of his folder layout, reproduce each edition from its sign list and key with no departure. A re-decode of the sign blocks by the PR reviews of #2556 and #2553, with his key tables (65 and 46 labels), matched his decodes at 0.998 (R5516), 1.000 (R5519), 0.999 (R5522) and 1.000 (R5445) sequence ratio.
- **Content.** Johannes Bonus is with the condottiere "messer Tiberto" (Tiberto Brandolini, by the names) and reports to the Duke of Milan: Tiberto exaggerates his losses; offers of fortresses near Brescia and of help in Verona; a plan to take Soncino by deceit; an attempt by Count Jacopo Piccinino to win Tiberto over (R5516, R5519, R5522); in R5445 a plan to take Castelbaldo through the lands of the Duke of Modena, and the Marquis of Mantua's own plot for the same place.

## The documents
- **Letters:** Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1598 nos. 42, 45 and 48 (DECODE R5516, R5519, R5522; catalogue 2634, family G, in `targets/sforza1598`), and R5445 (cart. 1597, in `targets/sforza1597`, sign family E1, catalogue 2403). Each is a postscript ("Post datum") signed "Servitor Johannes Bonus" in clear; R5522 names Messer Tiberto in clear. The lower slip on the R5516 image, signed "Idem Servitores", is in another cipher and is not covered. R5445 sits in catalogue 2403 with Pietro Cotta's letters, which use another key (`targets/cotta1453b`); it is signed by Bonus and read with this key, so it belongs here (one key, one entry).
- **Key:** Biblioteca Statale di Cremona, ms. Albertoni 97 (the Milanese chancery's key register), f. 47r, headed "Cum Johanne bono de Mortario", Milan, 6 February (DECODE R2853, whole volume, image P59 or PDF page 60 by the two descriptions; the year is unclear on the small image). Contents as he reads it on the enlarged image: the alphabet including the last letters (x, z, con), the doubles nn and ss, 45 signs for names and words (messer Tiberto, conte Jacomo Piccinino, Duca de Modena, la Signoria de Venetia, Sigismondo Pandolfo, Bressa, perche, quanto, como, dinari, cavalli ...), a set of nulls, and the note "quicquid ponetur inter hec duo signa ... nil importat" (everything between two given signs counts for nothing, in cipher or in clear; R5516 uses it five times).
- **Who read them before.** prabal-rje recovered letter keys for R5516, R5519, R5522 from the ciphertext alone and decoded them without word division ("decoded, not read"; PR 825, `targets/sforza1598/outside_prabal-rje_2026-11-19/`); his R5445 decode (also PR 825, `targets/sforza1597`) used another key and found a link by his statement. Andrew Beling proposed f. 47 as the probable key on 12 Dec 2026 (PR 1990, `targets/sforza1598/cremona_key_f47.md`): his two frozen decoding tests **missed** on DECODE's small image (R5516 0.086, bar 0.15; R5522 0.174 and 0.041, bar 0.20 in both arms), so he called the identification probable. No complete reading found by the contributor or the review. Cerioni 1970 and the printed Sforza correspondence are not checked by either side.

## What is new here, and what is not established
- **New:** the signs of the four letters read again with an enlarged image of f. 47r, the signs for names and words, the null signs and null passages, word division, sentences and translations.
- **The page fits the letters** in ways a key guessed from letter counts cannot, he argues: its signs for the names and for *perche*, *quanto*, *como*, *dinari*, *cavalli* fall where the sentence needs them, and the null rule explains passages that would otherwise run on. He therefore calls the identification established. **This project does not yet:** Beling's frozen tests missed, he did not rerun them, and a second reader on an enlarged f. 47r has to confirm the new letters (z, x, con, nn, ss) before the identification is recorded as confirmed. Questions put to him: for z, x, con, nn and ss, the place on the page and one place in the letters that fixes each independently of the sense.
- **Values set by sense, not on the page:** the plain p, the ring with a tail to the right (e) and the upright with one bar (o). He flags them; they also hold in R5445. Questions put to him: a second place where each is fixed independently.
- **R5445:** he built the key from sense (starting from prabal-rje's partial decode) and only then compared it with the page without knowing Beling's proposal; it confirmed most letters (*f* in *fo*, the nulls, *che*, *non*) and supplied the names *Duca de Modena* and *Marchese de Mantoa*. A different, shorter key table (`key_r5445.tsv`, 46 labels) is kept with it; the p and the ring with a tail rest on sense.

## Year
**Update, 22 Dec 2026:** on the scan sent by the library the key page is dated 6 February 1453 (`beling2026/`). The paragraph below was written before that.

He reads the page as 1453; Beling leaves it open and three blind readers of the small image leaned to 1462/63. Tiberto Brandolini, captain of Venice until November 1452, was arrested in April 1462 and died in September 1462 (`targets/brandolini1453/NOTES.md`, from the DBI as cited there): a key of February 1462 naming him is possible, one of 1463 unlikely. Nothing in the letters dates them. The folder name carries 1453 as an inference only; no reading header asserts a year.

## Reading review (provisional; PR reviews of #2556 and #2553, AI agent for the maintainers, not a person, 17 Dec 2026)
Grade B for R5516, R5519, R5522 and R5445: connected Italian with English; decode reproduced mechanically; key page and images not checked; year open. A grade A needs a person or a second blind reader.

## Doubtful places (his list, not checked here)
See "Doubtful places" in `sforza_bonus.md`: R5516 *[concetto?]*, *quessto mod[o]* and similar emendations, the lower slip of R5516 (other cipher); R5445 *in[p<s]resa* written with the sign for s, one upright with three bars treated as a null, row 5 one struck sign.

## Independent check, December 2026 (Andrew Beling, with AI agents: Claude Opus 5.5 and 5.6; `beling2026/`)
No person has checked the images. The reading stays Jakub Frąckiewicz's, unchanged: **we propose no correction.**
- **Worked from:** the DECODE images of R5516, R5519 and R5522 (every cipher line, copied blind as sign shapes) and the
  whole key page, read blind from a scan the Biblioteca Statale di Cremona sent on 16 Dec 2026, for private study and research.
  The scan is not in this repository; our transcription of the page is in `beling2026/tests/test3_R5519/`.
- **Agrees:** 439 of 467, 867 of 894 and 541 of 581 of his signs. A second reader's blind copy of 218 signs gives 214 of
  his. That reader also told his f from his a on shuffled crops, 55 of 55.
- **Differs:** in 114 places. In 113 his sign stands. One is open: in R5519 row 11 the first sign of *gli* looks like the
  key's x, though the word needs g.
- **Key page:** dated 6 February 1453. It gives his values, and the upright with one bar (o) is on it. The plain p and the
  ring with a bar on its right (both e) are not.
- **His doubts settled his way:** *Bressa*, not Roma; *Sigismondo Pandolfo*; *concetto*, written with the 9-shaped sign for *con*.
- **Suggestion on word division:** *colui* for *co lui* in R5522 row 10.
- **Limits:** two frozen decoding tests of the page missed their bars (0.130 against 0.20; 0.084 against 0.25;
  `beling2026/tests/`), and the figures above come after them. His reader and ours are models of one family. R5445 was not checked.

## Remaining gaps
- the identification of f. 47r as the key is not confirmed: Beling's frozen tests missed, on the small image and again on the library's scan (0.130 against 0.20; 0.084 against 0.25), although a blind reading of the page gives the contributor's values except both e - blocker: workable (a passed frozen test)
- his sign list of R5445 not compared with the DECODE image (R5516, R5519, R5522 and the key page: done, `beling2026/`) - blocker: workable; image: DECODE login (a second reader)
- plain p, ring with a tail (both e): values by sense, not on the page (the upright with one bar, o, is on it: `beling2026/`) - blocker: workable
- year of the letters: they carry no date (the key page is dated 6 February 1453 on the library's scan: `beling2026/`) - blocker: workable
- the lower slip of R5516 ("Idem Servitores") is another cipher, unread - blocker: workable
- Cerioni 1970 and the printed Sforza correspondence not seen by anyone here - blocker: needs-physical-access
- the four letters are not counted in `profile.json` as read; word shares to be measured with `docs/_replay.py` after a second reading of the signs - blocker: workable

## Escalation
[x] known-keys: f. 47r applied (identification probable, not confirmed). [x] siblings: the other Bonus postscripts are the four letters; prabal-rje's ciphertext-only keys are the comparison. [ ] second reader on an enlarged f. 47r not yet made. [ ] better image of f. 47r not requested. [ ] Cerioni 1970 not seen.

## Credits
Andrew Beling (identification of f. 47, PR 1990); prabal-rje (ciphertext-only keys and first decodes, PR 825, and the first R5445 decode); Jakub Frąckiewicz (enlarged reading of the key page, signs, readings, translations); the Milanese chancery's register (key); DECODE (images). Files from the contributor are copied under the MIT licence of his repository (`outside_KubaFracek_2026-12-16/README.md`).

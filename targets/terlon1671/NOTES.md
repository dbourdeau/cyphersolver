# Terlon to Queen Christina, Copenhagen, 24 January 1671 (despatch B, Montpellier H 258 t. 4 ff. 375-376; lead 1171)

Status: decoded, not read. The key is **not validated**: it was rebuilt from the two sibling despatches A and C and their
period clears, and its one held-out test failed (0.740 against a bar of 0.85). Despatch B has no clear. 98 cipher words:
**58 sure (0.592, strict count, recount of 24 Dec 2026**; 69 = 0.704 before the recount, see "Escalation pass"), under the
60% of a counted document. By letters, 360 of 444 are sure (0.811) and 410 give sense with the probable ones (0.923). No
new held-out test was possible: the images of the whole collection were searched on 28 Dec 2026 and hold no other
despatch in this key (second escalation pass, below). Brice Dudout, with Claude agents.

## Sources

- Montpellier, BU historique de médecine (Université de Montpellier), **H 258** (papers of Queen Christina), t. 4,
  the three cipher despatches of Hugues de Terlon, French envoy in Copenhagen, to Christina in Rome:
  - **A**, 13 December 1670, ff. 372-373 (views 389-391). Its period clear is letter no. 233 in **H 258 t. 5**,
    ff. 289-290 ("Lettere communi"), not in t. 4.
  - **B**, 24 January 1671, ff. 375-376 (views 393-394): **this target**. No clear known.
  - **C**, 10 March 1671, ff. 377-378 (views 395-396). Its period clear is t. 4 f. 379 (view 397).
- Foli@ 3642 (H 258 t. 4): https://folia.scdi-montpellier.fr/recherche-folia/3642; IIIF manifest
  https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/3642/manifest.json (t. 5 is 3643, t. 8 3646,
  bis 1 3648, bis 2 3649). The 19th-century index of t. 4 (view 5) gives "Lettres ... de M. de Terlon" at ff. 369-384
  (views 385-403). Calames notice of no. 268:
  https://calames.abes.fr/pub/ms/Calames-201911811411115657.
- The scans are of a microfilm. The IIIF manifests say "Domaine public", but Calames says reproduction needs
  permission, so **no image or crop is committed here**. Several final digits sit in the binding fold of the volume.

## System

- Two-digit codes: letters with homophones (a 12/29, e 62/92, i 47/56, n 52/76, r 67/71, s 19/64, t 75) and short
  syllables or words (son 00, si 01, se 02, sa 04, qui 05, pas 06, ou 09, on 10, ne 22, ce 25/42, les 49, le 50, la 55,
  de 61/69, je 70, aux 72, et 74, en 77, au 79, du 90, qu 94, des 96).
- Three-digit nomenclator in alphabetical order (101 Altenau, 110 Catholique(s), 115 Dannemarque, 121 Eglise, 144
  France, 152 Jesuite, 160 Maistre, 162 Ministre(s), 164 Monsieur, 176 Pape, 195 Prince, 197 Privilege, 201 Religion,
  204 Rome, 205 Roy, 209 Sieur, 221 V.M.), each followed by a null: a final 3 (four-digit groups such as 2043) or a
  final 80-89 (five-digit groups such as 16480). The same idea as the Italian tables of H 258 t. 10 (see delmonte1672),
  but another table.
- Terlon says in A that Christina had sent him "un chiffre". None of the five period tables of H 258 t. 10 is this one.
- Key files: `key/key.tsv` (value, votes in A and C, decisions), `key/key.json` (the same for the script),
  `key/align_A.tsv` and `key/align_C.tsv` (the alignments of A and C on their clears; working notes partly in French).

## What was done

1. **Transcription** (1 Dec 2026). A, B and C transcribed digit by digit by a Claude sub-agent that had no key; the
   clears of A and C by another sub-agent. Frozen files: `test/RELEVE-A-13dec1670.txt`, `test/RELEVE-B-24jan1671.txt`,
   `test/RELEVE-C-10mar1671.txt`, `test/CLAIR-233-13dec1670.txt`, `test/CLAIR-C-10mar1671.txt` (French working files,
   kept as frozen). Format: view|column (g left, d right)|line, then the tokens; `[..]` = clear text of the letter.
2. **Key v1** from A and its clear only (`test/KEY-terlon-v1.json`).
3. **One pre-registered measurement** (`test/PREREG-terlon-v1.md`, a French note kept as frozen;
   `test/MANIFEST-v1.sha256`, RFC 3161 token from freetsa, **1 Dec 2026 18:22:07 GMT**, `MANIFEST-v1.tsq`, `.tsr`).
   Key v1 applied to C, scored against C's period clear cut into 32 units (`test/REF-C-unites.tsv`) by character
   agreement (`test/tools/mesure.py`). Bar: 0.85 **and** best of 200 permuted keys + 0.30. Result
   (`test/RESULTAT-v1.json`): **0.740**, best control 0.149 (mean 0.085). The margin holds, the level does not:
   **fail**, reported as it is. Missing codes and names in an A-only key explain much of it, after the fact; that is
   an explanation, not a new test. C is spent.
4. **Key v2** (after the measurement): votes of A and of C, each aligned on its clear.
5. **Three blind digit checks on the images** (1-2 Dec 2026), shape sheets answered by Brice Dudout, rules and
   thresholds fixed and hashed before the sheets were built, hidden controls all passed:
   - B, 21 questions (3 controls): 7 of 13 suspect digits were misread (96→56, 94→97, 91→51 twice, 69→64 three times),
     6 were as transcribed. The threshold set in advance (8 of 13) was not reached, so the explanation "4 and 5 misread
     as 9" was **not** adopted for B.
   - A and C, 27 questions (3 controls): 18 of 24 suspect 9s were a 4 or a 5 (threshold 15): adopted for A and C.
     Settled: Monsieur 164, Dannemarque 115, Roy 205; 59 = f only, 19 = s only, 97 = o only. Key v3.
   - B, 12 questions (4 controls): 16980 is 16480 (Monsieur), so 169 leaves the key (**key v4**); 7 digits were as
     transcribed. Announced before the sheet: it could not raise B above 92.1% by letters, and it did not.
   The corrected transcriptions are `transcription_A.txt`, `transcription_B.txt`, `transcription_C.txt`; their
   headers list every change. The frozen originals are untouched in `test/`.
6. **Decode and reading** of B with key v4: `scripts/decode.py` (output `decryption_B.txt`, unedited), reading by
   sense `reading_B.md`, translation `translation_B_en.md`.
7. **One independent model reading** (3 Dec 2026): Claude Fable 5.2 through the Anthropic API, from the text files only
   (the run failed to analyse any image). One proposal accepted, as probable: `{39}` at 394|g|2 is a misread 54 = d
   ("{d}'aller"); 39 = d was **not** added to the key, because the only other `{39}` (in A) is glossed c. Rejected:
   "je pretands" for ‹pettass› (it needs a 5 where the image check confirmed a 9, and 74 = et cannot give "re"), and
   "d(e)cate" / "l'estat de ce paye" for ‹?cate› (not a word; two unsupported changes to the frozen transcription).

Reproduce (from `targets/terlon1671`):

    cd test && shasum -a 256 -c MANIFEST-v1.sha256
    python3 -I tools/mesure.py KEY-terlon-v1.json REF-C-unites.tsv --mesure
    cd .. && python3 -I scripts/decode.py key/key.json transcription_B.txt

## The reading (decoded, not read)

Terlon has had favourable answers from the Pope, from the nuncio "who is at {Paris}" (code 177, not in the key, read
from its place between 176 Pape and 195 Prince) and from "sa M." (most likely Christian V). He will "adroitement
travailler a la reucite" of the affair (by the clears of A and C: the Catholics' worship in Copenhagen, a privilege, a
former cloister for a church). Once it succeeds he means to go to Rome and pay his respects to Christina and the Pope,
bringing the "previleige" with him, and to keep his post until all is carried out. He asks for secrecy. The full text,
the count and every hole with its reason are in `reading_B.md`.

The count, strict (a word with any probable, supplied or unresolved letter is a hole): **58 of 98 cipher words sure =
0.592** since the recount of 24 Dec 2026 (it was 69 of 98 = 0.704; the eleven words it moved are listed under
"Escalation pass"). Our working sheet had counted "tenir" sure; its `{96}` decodes "des" where the sense wants i, so it is
a hole here.

## Transcription doubts

- 393|d|4 {96} (B) - read: 56; checked: image (blind sheet, Brice Dudout), decode; corrected in transcription_B.txt.
- 394|g|3, 18, 19 69 (B) - read: 64 = s; checked: image (blind sheet), decode; corrected.
- 394|g|6 {94} (B) - read: 97; checked: image (blind sheet), decode; corrected.
- 394|g|8 and 10 91 (B) - read: 51 = g; checked: image (blind sheet), decode; corrected.
- 393|d|8 16980 (B) - read: 16480 (Monsieur); checked: image (blind sheet, 2 Dec), decode; corrected.
- 393|d|7, 393|d|4, 394|g|8, 394|g|10, 394|g|16, 394|g|20, 394|g|24 (B, six digits) - read: as transcribed; checked: image (blind sheet), decode.
- 394|g|5 {75}, 394|g|3 {55}, 394|g|19 {19} (B) - read: as transcribed (t, la, s); checked: image (blind sheet of 2 Dec), decode.
- 394|g|24 97 of {c}hose, 394|g|16 {74}, 394|g|17 56 (B) - read: as transcribed; checked: image (blind sheet), decode; the sense is not given.
- 393|d|7-8 09 02 (B) - read: 09 02 as transcribed, not 04 04; checked: image (look after the decode, 28 Dec 2026, so probable only), decode. "Sa Sa" stays a hole.
- 393|d|10 {17} (B) - read: unresolved; the second digit has the shape of the 4 of the 04 before it, not of the 7 of the 70 in the same line, so 14 is possible; checked: image (look after the decode, 28 Dec 2026), decode. Open.
- 394|g|25 17 (B) - read: 17 as transcribed (the same 7 as the 97 beside it); checked: image (look after the decode, 28 Dec 2026), decode.
- 394|g|2 and 22 {39} (B) - read: unresolved (39 has no value; 394|g|2 read probable d by the model reading); checked: decode; image look of 28 Dec 2026 at 394|g|22: a 3, unlike the 5 of the 57 beside it (after the decode, so probable only). Open.
- 394|g|24 {96} (B) - read: as transcribed ("des" where "tenir" wants i); checked: decode only. Open.
- 393|d|8 {61} and 394|g|21 {97} (B) - read: 61 = de, 97 = o as transcribed; checked: decode only (both give the sense); not on the image. Open; "de" stays a hole, "porteray" is a hole for its 14 anyway.
- 394|g|14 6? (B) - read: unresolved, inside "plaind?rois" (62 = e likely); checked: image (28 Dec 2026: the second digit is under the dark band of the binding on the microfilm), decode; the earlier reading had dropped the group. Open.
- final digits in the binding fold (394|g|1, 3, 8, 9, 13, 14, 16, 17, 18, 24, 25) - read: `?`; checked: image, illegible on the microfilm.

## Remaining gaps

- The key is not validated: fitted on A and C, the one held-out test failed, and B has no clear - blocker: no-key-material; another Terlon despatch in this cipher with a period clear would allow a test.
- Codes with no value in the key: 17 (twice; the one at 393|d|10 looks more like 14 on the image), 39 (twice), 177 (read Paris by alphabetical place; Terlon's clear of 24 Sept 1670 speaks of "le nonce qui est en France", context only) - blocker: no-key-material.
- Final digits lost in the binding fold of the microfilmed volume (eleven places) - blocker: illegible; the original volume, not the microfilm, may show them.
- ‹pettass› and ‹ejepsif› (394|g|16-17): digits confirmed on the image, values in the key, no sense - blocker: workable.
- The two `{39}`, the `{17}` of 393|d|10 and the `9?` of 394|g|16: a small blind digit sheet (gain at most 13 letters, so not to 95%); my looks of 28 Dec 2026 came after the decode and count as probable only - blocker: workable.
- Probable words read by sense against the decode ({Sa Sa}inteté 09 02, written so on the image, ten{i}r with {96}, prev{ile}i{g}e 96 90, {desire}, {c}hose with 97) - blocker: workable.
- No person has read the reading; no second transcription of the digits - blocker: workable. Runs for a blind copyist (no key, no reading shown): Foli@ 3642 view 393, right page, cipher lines 3-13; view 394, left page, lines 1-25 (image URLs under "Escalation pass 2"); the doubtful groups are 393|d|8 `{61}`, 393|d|10 `{17}`, 394|g|2 and 22 `{39}`, 394|g|8 `{69}`, 394|g|16 `{74}` and `9?`, 394|g|21 `{97}`, 394|g|24 `{96}`.
- Choices by sense between the two values of 14 (s/y) and 99 (f/z) in ten words: marked since 24 Dec 2026; a rule of the encipherer's use (in A and C, 14 after a is always y, 7 of 7) is a regularity of French spelling, not a key value, so it was not put in the key - blocker: workable; the maintainer may rule that a choice between two values the key lists is not marked (then 69 of 98).
- More siblings and a new held-out test of key v4 (Terlon's other despatches in this key, any clear of B, any reply): searched on the Foli@ images on 28 Dec 2026 (see "Escalation pass 2"): the collection holds no other despatch in this cipher and no clear of B - blocker: no-key-material; another archive (Terlon's own papers, the nunciature in Paris, the Danish Rigsarkivet) might hold a copy, not identified; the Calames notices (calames.abes.fr, refused by this session's network) were not read.
- Print: Arckenholtz, *Mémoires concernant Christine* (1751-1760), not reached (archive.org and the Google Books API refused from this session, 24 Dec 2026); two web searches found no print of despatch B or of a reply to it - blocker: workable. Terlon's own printed *Mémoires* (1681) are said to cover his negotiations up to 1661, before these despatches (not checked here).

## Escalation

- [x] siblings: A and C, the two other Terlon despatches of the series, gave the key; Christina's own 1668 letters to Rosenbach (t. 8 no. 176; bis 1 ff. 110-111; bis 2 no. 30) are in another system, which neither this key nor the five t. 10 tables read.
- [x] clear-pages: clears found for A (no. 233, t. 5) and C (t. 4 f. 379); none found for B.
- [x] known-keys: the five period tables of H 258 t. 10 (ff. 257-261) compared: none is this cipher (it is Terlon's own table, sent by Christina).
- [ ] print: two web searches (24 Dec 2026) found no print of B; Arckenholtz's *Mémoires concernant Christine* could not be opened from this session (archive.org, Google Books API refused). Open.
- [x] siblings, second round (24 Dec 2026, images refused; done 28 Dec 2026): the Terlon run of H 258 t. 4 (ff. 369-384), the unsigned letters of t. 5, the index of t. 8 and thumbnails of bis 1 and 2 searched: no other despatch in this key, no clear of B (see "Escalation pass 2").
- [x] key-rebuild: v1 (A), v2 (A + C), v3 and v4 (after the digit checks).
- [x] retry: B re-decoded with each key version and after each digit check; one independent model reading.
- [x] retry, 24 Dec 2026: every hole retried in context (see "Escalation pass"); none could be closed from the files alone.

## Escalation pass, 24 Dec 2026 (this project)

An escalation pass by this project on the files in the repository, with the images out of reach.

- **Strict recount.** The 98 cipher words were recounted on `reading_B.md` by script (every word of the bold runs with
  `{`, `}`, `[` or `‹` is a hole). The 29 marked holes were confirmed, but eleven words counted sure were not sure by the
  README rule: nine take by sense one of the two values of 14 (s/y) - *j'ay*, *vais*, *y* (394|g|2), *j'avay*, *nanty*,
  *reviendray*, *j'y*, *porteray*, *moy* - and *fait* one of the two of 99 (f/z); the file had marked the same choice
  once (*pa{ye}*). *plaindrois* (394|g|14) had silently dropped the group `6?` at the line end. All eleven are now marked:
  **58 of 98 = 0.592** (letters 360 of 444 sure). Counted the other way (a choice between two key values unmarked),
  69 of 98 = 0.704 with *paye* sure and *plaind‹?›rois* a hole. Either way under 80%; the class does not change.
- **Siblings and clears.** The Foli@ record page of H 258 t. 4 loads, but its images (IIIF on ged.scdi-montpellier.fr,
  viewer on mirador.scdi-montpellier.fr) and the Calames notice (calames.abes.fr) were refused by this session's network.
  No new despatch, clear or reply was reached; **no new held-out test** could be built, so nothing was frozen. Key v4 is
  unchanged and still not covered by any test (the 1 Dec test was of key v1).
- **Print.** Two web searches found no print of despatch B or of a reply; a Danish church-history article (Kirkehistoriske
  Samlinger, on tidsskrift.dk, not reachable here) is reported in a search summary to cite a royal grant to Terlon of
  26 Sept 1671 for a chapel, which fits the "privilege" of B (not checked here). Arckenholtz could not be opened.
- **Key rebuild from A and C.** (1) Despatch A writes "de sa sa inteté" with 04 04 (389|d|6): B's `09 02` before
  *inteté* may be 04 04 misread; that needs the image. (2) 39 is glossed c once in A (`{39}` in *suspect*, 390|g|30) and
  gives no consistent value in B (d? in *d'aller*, nothing in *?cate*): all three are braced as doubtful digits, so they
  may be different codes misread. (3) 17 (twice in B, never in A or C) would be m in both places (*sa M.*, *moy*), a
  homophone beside 16 = m; a value taken from B's own context, so not added. (4) 177 stays "Paris" by alphabetical place
  (Pa- right after 176 Pape; Pologne would also fall before 195 Prince). (5) 14 after a is y in all 7 cases of A and C,
  never s: a regularity of the spelling, not of the key, so not used to unmark anything.
- **Language model.** `lang` model `fr-grand-siecle` (the only French model whose corpus could be fetched here;
  fr-1650-rome needs archive.org) scored every letter and short syllable for 39 and 17 in their contexts: it did not pick
  d for *d'aller* nor m for *moy* in its top choices, so it gives no evidence either way. Failure recorded.
- **Retry in context.** ‹pettass›: with each key value for the lost `9?` (90 du, 91 u, 92 e, 94 qu, 95 f, 96 des,
  97 o, 99 f/z) it gives *pettaudes*, *pettaedes*, *pettaodes* ... and no French word; 93 and 98 have no value.
  ‹ejepsif›: its four spellings by the two values of 14 and 99 (*ejepsif*, *ejepyif*, *ejepsiz*, *ejepyiz*) are not
  French either; *{desire}* (s e s r e i e), *{gardaer}*, *prev{ile}i{g}e* (96 90), *ten{i}r* (`{96}` for 56, the same 9-for-5
  misreading corrected once in B by the image check), *{c}hose* (97 confirmed, one digit from 57; the one-digit rule
  does not apply to a rebuilt key): none can be closed without the image or new key material.

## Escalation pass 2, 28 Dec 2026 (this project)

A second escalation pass by this project, with the Foli@ images now reachable (IIIF manifests on
ged.scdi-montpellier.fr; full scans 3200x2352 of the microfilm, kept outside the repository). Every look at the image
was made after the decode, so what it suggests is probable, not sure, and the count does not change: **58 of 98
(0.592)**.

- **Images of B.** View 393: https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/013286926/doc/first/original;
  view 394: https://ged.scdi-montpellier.fr/florabium45/rest/bium/iiif/presentation/ark:/85504/013286927/doc/first/original.
  (1) 393|d|7-8 is written **09 02**, a clear 9 then 02, so the guess of the first pass (04 04 misread, as in A's "sa sa
  inteté") is refuted; *{Sa Sa}inteté* stays a hole. (2) 393|d|10 `{17}`: its second digit has the shape of the 4 of
  the 04 just before it, not of the 7 of the 70 in the same line; 14 (s/y) would give "a sa S." or "sa Y.", and "sa
  {M}" stays a probable reading by sense. (3) 394|g|25 17 has the same 7 as the 97 beside it. (4) 394|g|22 `{39}` is
  written with a 3, unlike the 5 of the 57 beside it. (5) The `6?` of 394|g|14 lies under the dark band of the binding:
  illegible on the microfilm.
- **Siblings.** The index of t. 4 (view 5) gives Terlon's letters at ff. 369-384 (views 385-403). They are three
  cipher despatches (A, B, C, all used already) and clear letters: Hamburg 24 Sept 1670 (views 386-387), Copenhagen
  27 Dec 1670 (views 392-393), 20 Nov 1671 (views 387-388), 5 Jan 1672 (view 398) and later ones to view 403. The index
  of t. 5 lists signed letters and "24 lettres séparées" whose signatures were unknown; that run (views 293-321)
  holds A's clear (no. 233) and no clear of B. The index of t. 8 (Christina's letters to her ministers) has no Terlon.
  bis 1 and bis 2 have no index; their thumbnails show no cipher pages, and bis 1 view 102 is Christina's letter to
  Terlon of 1686 (a clear copy). **No fresh material in this key exists in the collection, so no new held-out test was
  built and nothing was frozen.** Key v4 is still not covered by any test.
- **Clear letters as context.** The Hamburg letter of 24 Sept 1670 asks Christina to send him a cipher and says he
  has "un chiffre avec le nonce qui est en France" (so the nuncio of B, "qui est a {Paris}", is the nuncio in France);
  the letter of 20 Nov 1671 says the King of Denmark has granted him the privilege of building a house and a church
  for Catholic worship in his capital, a design that may take him to Rome. Both fit the reading of B; neither gives a
  key value, so no word moves.
- **Hosts.** Reached: folia.scdi-montpellier.fr, ged.scdi-montpellier.fr (IIIF), mirador.scdi-montpellier.fr. Still
  refused by this session's network: calames.abes.fr.

## Prior art

- Lead 1171 (research/leads.json, Calames/Biblissima/FranceArchives sweep): no decipherment noted, not on DECODE.
- Checked 19 Dec 2026 on dbourdeau/cyphersolver main (10b6e5b): no target on Terlon's 1670-71 despatches; pull requests
  and issues searched for "Terlon", "Montpellier", "1171": only our own notes (issues #1135 and #1215) and krag1660,
  another document. `targets/delmonte1672` is catalogue 1172 (same collection, other cipher).

## Credits

Images found on Foli@, transcriptions, key, pre-registered test, decode, reading and translation: Claude agents
(Anthropic, Opus 5.5) run by Brice Dudout (`dudout`); the three blind digit checks were answered by Brice Dudout. One
independent reading by Claude Fable 5.2 (Anthropic API), not checked by a person. The key rests on the period clears of
despatches A (no. 233) and C (t. 4 f. 379). Lead entry and its prior-art checks: Daniel Bourdeau's leads (1171).

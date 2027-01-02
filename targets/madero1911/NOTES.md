# madero1911 - Madero-era telegrams of May-July 1911 in the key sheets of CMXV.16.1557.1 (catalogue 7102, 7103; 7104, 7107, 7108; 4442)

Status: in progress (round-32 review, 9 Dec 2026). 32 read of 43 total cipher words (7102: 5 of 5; 7103: 27 of 38, sheet 1 10 of 17 after its image check of 14 Dec 2026, 8 of 17 before; sheet 2 17 of 21). The
pre-registered measure on the contributor's lot FAILED and the pieces were chosen after it; on 14 Dec 2026 the contributor
checked the faulty letters of 7103 on the image (section "Image check of 7103" below); its second sheet was transcribed, measured (pre-registered, not validated: too short) and read on 14 Dec 2026 (section "Sheet 2 of 7103" below).
13 Dec 2026: a second contributor folder (`contributor_yoon_7104_7107_7108`, issue #2196) adds 7107 (read, five letters
supplied) and partial readings of 7104 and 7108 with sheet v19; see its section below. The whole target stays in progress. 17 Dec 2026: the printed excerpt of catalogue 4442 (Sirión Sarabia to Madero, 8 Oct 1911, issue #2530) is read in the v19 sheet by the short-text floor (section "Catalogue 4442" below), outside these counts.

Contributed by Brice Dudout (PR #1654, 9 Dec 2026), with AI agents (Claude Opus for two transcription passes, Claude Sonnet
for arbitration, protocol, measure and reading). No human palaeographer checked the transcriptions.

## The documents

- **7102**: Francisco I. Madero (Ciudad Juárez) to Alfredo Robles Domínguez, Mexico City, 24 May 1911. Biblioteca Nacional
  de México, Archivo Francisco I. Madero, AMA Ms.M/T.1419 (https://repositorio.unam.mx/contenidos/3212). Two cipher spans,
  30 + 24 letters, in clear Spanish.
- **7103**: F. Werther (Mexico City, via Galveston) to A. Wagner, Hotel Sheldon, El Paso, 24 May 1911, Western Union copy.
  AMA Ms.M/T.1442 (https://repositorio.unam.mx/contenidos/3240). 271 cipher letters in clear Spanish on the captured sheet;
  the catalogue calls it a two-sheet telegram, and the other sheet was not captured.

The BNDM/UNAM images are CC BY-NC-ND 4.0: captured by the contributor in his browser for study and not redistributed.

## The key

The archive key sheet "R. Domínguez" (v22) of CEHM-Carso CMXV.16.1557.1 (Archivo Federico González Garza), as transcribed
by Brice Dudout on 12 Nov 2026 (`contributor_dudout_7102_7105/key_v22_dominguez.tsv`): a digraphic table, a plain letter
written as one of three row letters of its row followed by its column letter. Applied as it is, chosen before decoding:
for 7102 by its addressee, for 7103 by structural fit only (92 % of its letters parse as pairs of the sheet). Outcome
method: read after matching with key from external sources (a sheet in another archive, matched here to these telegrams).

## Result, stated plainly

- The contributor's pre-registered measure (`PREREG-0912.md`, DigiCert RFC 3161 stamp `PREREG-0912.tsr`, 9 Dec 2026
  22:02 UTC; one run, `MESURE-0912.txt`) on six letter telegrams with three sheets gave car 0.516 over 436 decoded letters
  against a best control of 0.266 of 200 shuffled keys: margin +0.250, thresholds 0.85 and +0.30. **Not validated.** The
  frozen inputs it names (the arbitrated transcription file and the key tables as JSON) are not in the repository, so the
  run cannot be repeated here as frozen.
- Only after the measure were the pieces whose output is plainly Spanish read: a post-hoc selection, not validation.

## Readings (`contributor_dudout_7102_7105/reading.md`, `translation.md`)

- **7102**: "Procure evitar vaya gobierno **Oaxaca Félix Díaz**. Debemos apoyar **Benito Juárez**." Try to prevent Félix
  Díaz from going to the governorship of Oaxaca; we must support Benito Juárez. 5 read of 5 cipher words, all 27 pairs fit.
- **7103**: "Número 4 encarga **Barra** ponga su conocimiento **plan {elecciones}** al recibirse **[ejecutivo]** presentará
  **congreso {iniciativa}** de **convocatoria {tres}** meses después **[expídase] [mínimo] [legal]** cinco **noviembre
  primarias dos** semanas después **secundarias** revisión etc quince **[diciembre] [declaración]** acepta a Hernández."
  An election calendar. 8 read of 17 cipher words (reading of 9 Dec 2026, before the image check; see "Image check of
  7103" below for the current reading, 10 of 17).

## Checked in the round-32 review (9 Dec 2026)

- Both telegrams re-decoded with the sheet by script (greedy pairing and least-leftover pairing): 7102 as above with no
  leftover letter; every cipher span of 7103 decodes. The earlier note that only "the first 146 of 271 letters" of 7103
  were decoded compared plain letters with cipher letters: the 271 cipher letters give 147 plain letters (the n=147 of
  `MESURE-0912.txt`), and the clear words between the spans complete the calendar. The count is unchanged (8 of 17).
- The 7102 translation was corrected ("vaya gobierno Oaxaca Félix Díaz" is about the governorship of Oaxaca).
- The contributor's second sheet, v12 "Clave G.A.", is the card of `targets/mccarty1911` pair for pair (150 of 150), so
  **7105** (Madero to Vázquez Gómez, 29 May 1911) was moved there, `targets/mccarty1911/dudout_7105/` (one key, one target).
- Not in this folder of Dudout's: **7104, 7107, 7108**, tried by him with sheet v19 "Bonilla Gobernadores" (car 0.22-0.57,
  not read; Carranza's relay of 30 May, Ms.M/T.1804, says he lacked the key); they are read in part or in full in the
  contributor folder of 13 Dec 2026 below. **7106** is a numeric code ("Uso clave Secretaría Gobernación"), no key. v19
  and the numeric code are other keys.
- Prior art: no reading of these telegrams in the repository (PRs, issues, targets) or in the catalogue entries; the printed
  editions of the Madero archive were not checked for these telegrams.

## Contributor folder `contributor_yoon_7104_7107_7108` (issue #2196, 13 Dec 2026)

Youngwoo Yoon (GitHub yyw0220-rgb), with OpenAI ChatGPT (Codex): catalogue **7107** (Madero to Carranza, México, 3 July 1911,
Ms.M/2509 c.23), and partial readings of **7104** (Madero to Carranza, Ciudad Juárez, 29 May, Ms.M/T.1762 c.16) and **7108**
(Madero to Federico González Garza, Ciudad Juárez, 30 May, Ms.M/T.1838 c.17). The key is the Bonilla Gobernadores sheet
(CEHM-Carso, CMXV.16.1557.1 image 19; sheet v19), which Brice Dudout had identified and tried on all three (PR #1654 and its
follow-up); the sheet is the archive's, and its layout was seen here (the ninth column heading is a loop, read as e: a
reconstruction). The folder holds the transcription, the key as a table, the literal decryption, the readings and
translations, the contributor's script (`reproduce.py`, run here: it prints every figure of the issue) and `check_files.py`.

- **7107**: proposes Francisco Rivas as interim governor of Coahuila; the policy sentence is that the government has
  named impartial interim governors. 69 cipher letters, 64 literal, 5 supplied (nombrar twice, gobernadores twice,
  gobernador once; 92.8% literal, 5 of 8 cipher words literal). The 4 July letter (Ms.M/2513, clear, "se nombre como
  Gobernador Interino á Francisco Rivas") supports the content; the match 26 of 27 against a next best 10 is a retrospective
  check. Read with five letters supplied. The telegram reports a proposal and does not show who took office.
- **7104**: 85 signs, 64 with a key value (75%); the first passage gives conspiración contra nuestro Gobierno (a CON
  repeated); the names (Andrés, Adolfo Garza Galán) rest on twelve question marks filled from the 30 May relay and
  conjecture. Read in part; the allegations are the writer's.
- **7108**: 19 letters, 16 with a value; only VERACRUZ is exact; PUEBLA, PUEKLA and PUESLA are the three readings of the
  second run; "gober" is an expansion left open. Read in part.
- **o and e**: both earlier passes (Dudout's) collapsed e and o; Yoon separates them by shape on the images (not checked
  here: the UNAM images were not opened, only the 500-px cover; the repository serves no larger copy by script).
  The count of 64 matches against 47 and 58 measures agreement with the editorial reading, not accuracy.
- **Table-order search**: the displayed table order is the unique best fit of the 3! x 9! = 2,177,280 orders (64 of 69
  against 62 for 7107; 50 of 50 against 47 for a selection of May runs, which are readable stretches and not a blind
  sample). It tests the table order; it does not validate the emendations or the names.
- Prior art: Dudout's `MESURE-0912.txt` got "pue?la veracru??" for 7108 and a partial "conspiracion" for 7104 with v19, and
  e/o unresolved for 7107, so the 7108 place names were reached before this. No earlier continuous reading of 7107 found in
  the repository; the printed Madero letters were not searched (the contributor says so too).
- Transcriptions not compared with the scans here (UNAM viewer; Madero images are CC BY-NC-ND 4.0 and not redistributed).
  The ninth column and the five emendations are the contributor's.

## Image check of 7103 (14 Dec 2026, contributor follow-up to PR #1654)

Asked in the round-32 review: "the faulty pairs of 7103 checked on the image". Brice Dudout read 13 letters on his capture
(UNAM 3240, sheet 1). Nine letters change; with the sheet as it is, seven faulty spots become valid pairs and diciembre and
declaración decode in full. 7103 now: **10 sure** of 17 (barra, plan, congreso, convocatoria, noviembre, primarias, dos,
secundarias, diciembre, declaración), **7 probable** (six with one letter emended: elecciones, ejecutivo, iniciativa, tres,
expedirase, legal; minimun decodes in full, kept probable for its spelling), none restored or unresolved. The text: "Número 4 encarga Barra ponga su conocimiento plan
elecciones, al recibirse ejecutivo presentará congreso iniciativa de convocatoria tres meses después; expedirase mínimun
legal cinco noviembre primarias, dos semanas después secundarias, revisión etc., quince diciembre declaración. Acepta a
Hernández." The key is not changed and this is not a measure (the portion was seen before); the lot measure still failed,
the second sheet was unread at that point (see "Sheet 2 of 7103").

## Sheet 2 of 7103 (14 Dec 2026)

The second sheet ("pv sheet 2", signed P. Werther; UNAM 3240 image 2, 500 px) was transcribed by two blind passes (no key,
no reading of sheet 1), which agree on 303 of 304 cipher letters; the one difference was settled on the typewriter pitch
before decoding. A measure was then frozen and timestamped (PREREG-F2, DigiCert 14 Dec 2026 08:19:31 UTC): sheet v22 as
it is, the statistic and threshold of PREREG-0912, 200 matched controls. One run: car 0.911 against 0.509 at best for the
controls (margin +0.402), but n = 157 decoded characters < 300, so the frozen script says NOT VALIDATED; no validation is
claimed (`contributor_dudout_7102_7105/prereg_7103_sheet2/MEASURE-NOTE.md`).
Reading (`reading_7103_sheet2.md`): **17 sure** of 21 cipher words, **4 probable** with one emendation each (padre,
gobernadores, Sinaloa, gobernador), none restored or unresolved: "Ya se procedió hablarle conducto padre ordele todos
ministros estén aquí viernes. Ya procedió Barra gobernadores Sinaloa Sonora, gobernador Distrito renuncia. Pregunta Barra
García Cuéllar mientras toma posesión ministro Gobernación. Deséalo por garantías Díaz. Sigo arreglos pacificación. Diez
últimas palabras son, fíjese: Vázquez Bonilla gobernadores a la vez ministros. Corrija anomalía." The ten words announced
are exactly ten. Whole telegram: 27 of 38 sure, 38 of 38 with probable. Hostile re-read by a fresh agent: accepted with
corrections, grade B. 7103 stays read in part: four emended words, no validated measure.
Image check of sheet 2 (14 Dec 2026, after the measure; `contributor_dudout_7102_7105/image_check_7103_sheet2.md`): Brice
Dudout read the four word-bearing letters on his capture (blind form, 2 of 2 controls right). The a of TSHAPOQDCO, the s of
TOCS and the single m of TMPRTINSHMTOCI are confirmed; the letter of TRYCHD cannot be decided on the image (e, c or o)
and is left as typed, so gobernador stays probable. No letter and no word change: 17 of 21 sure.

## Catalogue 4442: an excerpt of the Sirión Sarabia letter of 8 Oct 1911 (issue #2530, 16 Dec 2026)

William L. L. Williams V (GitHub willwilliams111; Google Gemini found the match, Claude checked) matched the Bonilla Gobernadores sheet (v19) to
the five cipher groups that Roberto Narváez prints from a letter of Antonio Sirión Sarabia to Madero, Parras, 8 Oct 1911 (FHFM
folio 19930; Narváez 2011, p. 27 n. 3). Folder `contributor_williams_4442/` (transcription of the printed excerpt, decryption,
`decode.py`, reading, translation). One key, one target: it belongs with the v19 documents; its sibling 4443 (another system) is in
`../mccarty1911/williams_4443/`.

- **What was checked here** (PR review of #2530, 17 Dec 2026): the Narváez article (Documenta & Instrumenta 9, 2011) opened, text layer, pp. 27-28:
  the excerpt and the folio match the issue. The contributor's snippet was run against `key_v19_bonilla_gobernadores.tsv`
  (`python targets/madero1911/contributor_williams_4442/decode.py` from the repository root): HRFMTI TLKMFA PRTISOPR OTOHRFM PMFMHAPO
  give tro pas conc ?ntr arse, all 17 complete pairs decode (the chance of 17 pairs falling inside the sheet's 9 x 9 letters is
  about 1e-15), the bare O gives no pair. The Clave G.A. card on the same groups gives question marks only, and v19 on 4443
  likewise: the two letters use different systems, as Narváez says.
- **Reading**: "Suplícote telegrafiarme motivo Emilio ordena, (Clave Adrian) **tropas** esta **conc[?e]ntrarse**": 2 cipher words, 1 hole
  (the letter before ntr; only e makes a word). Read by the README short-text floor (under 40 words, at most 2 holes), outside the
  count of the lot above. "esta" is clear text between the groups and is not glossed. The excerpt is 35 cipher letters of a letter we do not have.
- **Outcome method**: read after matching with key from external sources (a sheet filed elsewhere, matched to these letters); the contributor agrees.
- **What is not shown**: that v19 is the "Clave Adrian" of the clear text rests on the decode alone, the card does not carry the name Adrian.
  The Fondo Histórico Francisco I. Madero originals are not online (needs-physical-access); the full letter stays unread.
- **Prior art**: none found by the contributor or at the review (Narváez prints no decipherment; the catalogue lists no exact decipherment).
- **Credits**: willwilliams111 (the match); Youngwoo Yoon (v19 transcription, #2196) and Brice Dudout (identified v19, #1654) for the sheet;
  Narváez as the source of the excerpt.

## Second look at 7104 and 7103 (29 Dec 2026, PR #4894)

Brice Dudout, with Claude agents, had both pieces transcribed again by a model reader without context (`contributor_dudout_2912/`).

- **7104**: the last sign of `krsi?` is read s ("very pale"), so the first passage gives *conspiración con contra* in full with v19. 7104 is not among the 43 words, so the count stays 32 of 43.
- **7103, sheet 1**: eight pencil letters stand under `ARPSTEHBPDYOTDPS`. Read with the key they are *congreso*, which is what v22 gives. This is not a blind test: without the key they were read "con que se" (catalogue entry 7103, 8 Dec 2026), `t e n o ? ? s` and `t o n q u e s o`. The writer and the date are not known.
- The images were not opened at review.

## Added on 29 December 2026

- [gustavomadero_oct1911_beling/](gustavomadero_oct1911_beling/NOTES.md): CMXV.22.2160.3-3 (Gustavo A. Madero to Federico González Garza, 26 October 1911): deciphered at the time in pencil over the cipher; sheet v19 gives 6 of its 8 cipher words. Not in the counts above. It confirms the ninth column of the sheet, headed e. By Andrew Beling, with AI agents (PR #5152).

## Added on 2 January 2027

- [valades_1911_beling/](valades_1911_beling/NOTES.md): five telegrams of June and September 1911 in sheet v19, known from print only (J. C. Valadés). 8 June: read in part, 3 of 5 cipher words exact with the sheet. 17 September (0 of 3) and Madero's answer of 18 September (1 of 5): decoded, not read. No. 10 of 18 September and 21 September: already solved by the decipherments printed in the book, which agree with the ninth column of the sheet, headed e. Not in the counts above. By Andrew Beling, with AI agents.

## Remaining gaps

- 7103: four faulty pairs left after the image check (elecciones, ejecutivo, tres, legal), the missing letter of expedirase, iniciativa (the sheet gives o) - blocker: workable; the letters are as typed on the image, so only another
  copy (the sender's draft, a CEHM copy) would settle them
- 7103 sheet 2: four emended words (padre: ha; gobernadores: cs; Sinaloa: et; gobernador: yc) and the clear word "ordele" - blocker: workable; a and s confirmed as typed on the image (14 Dec 2026), the letter of yc cannot be decided
  on the image, et was not asked (a swap); only another copy would settle them
- the key: no held-out test of sheet v22 on this traffic - blocker: workable; a glossed telegram in the R. Domínguez key,
  or a decipherment of the time in BNDM or CEHM, would test it
- 7104: twelve signs without a value in the middle passage, the names Andrés and Garza Galán (tentative) - blocker: workable;
  the relay Ms.M/T.1804 and the UNAM image of Ms.M/T.1762
- 7108: the first run (gober?), the Puebla/Puekla/Puesla reading and the start of the verb phrase - blocker: workable;
  Madero's reply or González Garza's answer of 30-31 May in the same series
- 7107: the five supplied letters and the o/e shapes against the image - blocker: workable; open Ms.M/2509 on the UNAM
  viewer (system 000041911)
- the ninth column heading of sheet v19 (a loop, read as e) - blocker: workable; the sheet's other uses in the CMXV file
- 4442: the rest of the letter of 8 Oct 1911 (FHFM folio 19930) and the link of v19 to the name "Clave Adrian" - blocker: needs-physical-access; the Fondo Histórico Francisco I. Madero originals are not online, the card does not carry the name

## Escalation

Recorded 14 Dec 2026 from the repo and one web search; no image was opened by this check.

- [x] siblings: the telegrams of the same fonds and key box are already separate targets here and were opened for this record: `mccarty1911`, `dallas1911`, `duron1911`, `hernandez1911`, `mexico1911`, `nuevaclave1911` (CMXV.16.1557.1 cards and CEHM telegrams of March-May 1911) and `madero1910` (campaign telegrams of 1910, key from the AMA series); none is a Madero-to-Carranza or Robles Domínguez text, so none supplies a clear copy of 7103, 7104, 7107 or 7108. Catalogue 7102-7108 are the whole family in the catalogue. Not yet searched: other Robles Domínguez telegrams of May-June 1911 and the Madero-to-Carranza telegrams of June-July 1911 in the AMA series (UNAM repository search; blocker workable, listed below).
- [x] clear-pages: the second sheet of 7103 transcribed and read (14 Dec 2026); the typed list CMXV.18.1795.1 holds glosses of other telegrams of the fonds (see `mccarty1911`) and none of these.
- [x] known-keys: sheets v22, v12 and v19 of CMXV.16.1557.1 tried by the contributor; v22 fits 7102 and 7103. The other cards of the box, the Elisa shift and the Clave G.A. were run once on a sibling (`duron1911`, preregistered: none applies) and the cards on `nuevaclave1911` (none reads them); they are not reapplied here.
- [x] print: web search of 14 Dec 2026 (Spanish) for encoded telegrams, a key or an edition of the 24 May 1911 traffic found only UNAM repository catalogue records of Madero's clear telegrams to Robles Domínguez and a secondhand account of a plain-language exchange; no printed decipherment or key. The printed Madero correspondence (the 4 July letter to Carranza in an edition) was not read.
- [n/a] key-rebuild: the sheet is the archive's; no values were added
- [x] retry: after the image check (14 Dec 2026: 10 of 17 sure, 7 probable)

## Transcription doubts

- 7103, checked on the image by Brice Dudout on 14 Dec 2026 (`contributor_dudout_7102_7105/image_check_7103.md`; blind form,
  2 of 2 controls right): t?hl read o (pass A), yo?d read o (pass B); gn -> gm, hn -> hm, yc -> yo, el -> ol (span 11),
  pc -> po, tc -> to, el -> cl (last span); de, lr, the h of tscho and the o of tdco confirmed. With v22 as it is, the faulty
  pairs go from 11 (+1 missing letter) to 4 (de, lr, od, ol; +1 missing letter between c and h of tscho, not seen).
- 7103 the four pairs left (de, lr, od, ol) - read: as typed on the image; they are errors of the copy or of the cipher
  clerk (two are an o where the sheet needs a c); emended one letter each, the words are counted probable.
- 7103 sheet 2, checked on the image by Brice Dudout on 14 Dec 2026 (`contributor_dudout_7102_7105/image_check_7103_sheet2.md`;
  blind form, 2 of 2 controls right): the a of TSHAPOQDCO, the s of TOCS and the m of TMPRTINSHMTOCI (one letter, 14 in
  all) confirmed; the letter of TRYCHD undecidable on the image (e, c or o), left as typed. Pairs with v22 as it is,
  unchanged: 3 invalid (ha, et, yc), 1 valid but wrong (cs).

## Credits

7104, 7107, 7108 (13 Dec 2026): reading, o/e split, relay and 4 July checks and the table-order test by Youngwoo Yoon
(issue #2196, with OpenAI ChatGPT/Codex); the Bonilla Gobernadores sheet identified and first tried by Brice Dudout.

4442 (16 Dec 2026): the match of sheet v19 to the excerpt of the letter of 8 Oct 1911 by William L. L. Williams V (issue #2530; Google Gemini and Claude as disclosed); the excerpt is printed in Narváez 2011.

Key sheet: the archive's (CMXV.16.1557.1); sheet transcription by Brice Dudout (12 Nov 2026), earlier used in
`mccarty1911` (v12) and `dallas1911` (v04); catalogue entries 7102-7108 by Daniel Bourdeau.

## Seven more telegrams, 23 May to 7 June 1911 (issue #5461, Tarruck Wheeler, 30 December 2026)

Tarruck Wheeler, with Claude (Anthropic), found eighteen more cipher telegrams in Madero's archive (Biblioteca Nacional de México). Seven are in the two cards of
this folder. They stay outside the count at the head of this file. Three more are in [mccarty1911](../mccarty1911/NOTES.md); the other eight use plain shifts
and have their own folders: [ernestorafael1911](../ernestorafael1911/NOTES.md), [villarreal1911](../villarreal1911/NOTES.md), [salvadormadero1911](../salvadormadero1911/NOTES.md),
[rafaelhernandez1911](../rafaelhernandez1911/NOTES.md), [aguilar1911](../aguilar1911/NOTES.md), [patoni1911](../patoni1911/NOTES.md).
All are on one [page](../../docs/maderotelegrams1911.html).

Card v22, R. Domínguez: [transcription](contributor_wheeler_5461/transcription.txt) · [words](contributor_wheeler_5461/words.tsv) · [output](contributor_wheeler_5461/decryption.txt) · [reading](contributor_wheeler_5461/reading.md) · [English](contributor_wheeler_5461/translation.md)
Card v19, Bonilla Gobernadores: [transcription](contributor_wheeler_5461_v19/transcription.txt) · [words](contributor_wheeler_5461_v19/words.tsv) · [output](contributor_wheeler_5461_v19/decryption.txt) · [reading](contributor_wheeler_5461_v19/reading.md) · [English](contributor_wheeler_5461_v19/translation.md)

| sheet | telegram | cipher words | from the card | from the pencil | holes | class |
|---|---|---|---|---|---|---|
| [Ms.M/552 c.5](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000072331) | Madero to Robles Domínguez, 1911-05-23 | 22 | 21 | 0 | 1 | read |
| [Ms.M/T.1367 c.13](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000103649) | Durán Tinoco to Olliphant, 1911-05-24 | 12 | 4 | 5 | 3 | read in part |
| [Ms.M/T.1655 c.15](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000076473) | Robles Domínguez to Madero, 1911-05-27 | 11 | 8 | 0 | 3 | read in part |
| [Ms.M/T.1656 c.15](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000076481) | Robles Domínguez to Madero, 1911-05-27 | 21 | 8 | 0 | 13 | decoded, not read |
| [Ms.M/T.2001 c.19](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000077426) | Madero to Robles Domínguez, 1911-06-02 | 3 | 2 | 0 | 1 | read |
| [Ms.M/870 c.8](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000061561) | Robles Domínguez to Madero, 1911-06-07 | 5 | 2 | 2 | 1 | read |
| [Ms.M/T.1832 c.17](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000074696) | Madero to Carranza, about 1911-05-30 | 10 | 8 | 0 | 2 | read |

Holes (what the card gives, or the doubtful sign):

- Ms.M/552 c.5: inspector (the key gives tnspector)
- Ms.M/T.1367 c.13: Terna (the key gives teon?); de (the key gives fe); Furlong (the key gives furlonr)
- Ms.M/T.1655 c.15: Valle (doubtful sign x/t); nombramiento (doubtful signs e/a a/q t/h); acuerdo (the key gives ac?erdo)
- Ms.M/T.1656 c.15: Barra (the key gives ba??a); para (doubtful signs p/n g/q); términos (doubtful sign e/o); elecciones (doubtful signs y/v b/h h/n; the key gives eldccio?s); veinticuatro (doubtful signs b/h c/o g/r; the key gives veinticuytro); septiembre (the key gives septiembte); primarias (the key gives otimarias); secundarias (doubtful signs b/h h/q); presidente (doubtful signs s/p h/n; the key gives presqde?te); electo (doubtful sign c/e); posesión (doubtful signs s/p a/o; the key gives potestoe); noviembre (doubtful signs m/p e/a a/s h/p e/a d/q o/d; the key gives ?oviemare); convocatoria (doubtful sign c/o; the key gives co?vocatoria)
- Ms.M/T.2001 c.19: gobernador (the key gives g?bbrnador)
- Ms.M/870 c.8: esperarlo (the key gives nsperatlo)
- Ms.M/T.1832 c.17: aprehender (the key gives fprehender); complot (the key gives domplot)

**What they add.** The telegram to Carranza (Ms.M/T.1832) repeats the request of 7104 in the same card, and here *Andrés y Adolfo Garza Galán* comes out without a
slip. That supports the names marked as tentative in 7104. It is not proof of the damaged signs there. A telegram of the same day to Emilio Vázquez Gómez
(Ms.M/T.1850, in mccarty1911) says in clear that Cabrera would like to go to Puebla and in cipher that Madero prefers him for Veracruz. That supports *Puebla* in 7108.

**The pencil of the time** on Ms.M/T.1367 and Ms.M/870 has the receiver's words. Where it gives a word that the pairs do not give exactly (*Barrientos*, *del*, *Pozo*,
*llegada*, *hora*), the word counts, by the rule of 28 December 2026. *Teonfe*, *Furlonr* and *nsperarlo* in the pencil are not words, so *terna de*, *Furlong* and *esperarlo* stay holes.

**Checked.** The cards were run over the signs by script. Of the eighteen sheets, Ms.M/552, Ms.M/T.2001 and
Ms.M/T.1850 were not compared (the library gave no file); Ms.M/T.1388 and Ms.M/T.1921 are faint and agree as far as they can be made out. The others agree with the issue. On Ms.M/T.1655 the enlarged scan settles
*Ahumada* and the second *nombramiento*. On Ms.M/T.1832 no date is typed; the library's record says 1910, but Carranza was governor only from the end of May 1911.
A short web search found no print. The printed letters of Madero for 1911 were not seen. No person has checked the sheets.

Gaps, blocker needs-physical-access: the holes above. The slips stand on the only sheets known; a sender's form or a clear copy would settle them.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [F. Werther to A. Wagner, Hotel Sheldon, El Paso, 24 May 1911](https://www.ww1ciphers.com/m/4211). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 13% letter for letter. State kept.
- [Dr. A. Durán Tinoco, Puebla, to William Olliphant, El Paso, 24 May 1911](https://www.ww1ciphers.com/m/15727). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 33% letter for letter. State kept.

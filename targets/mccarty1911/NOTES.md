# mccarty1911: two telegrams of the Maderista junta read with the archive's "Clave G.A." card (CEHM-Carso CMXV.15.1432.1-4 and CMXV.16.1561.7-13), March-April 1911; two more in the card of 5 May 1911 (CMXV.17.1695.1-2 and 1695.2-2)

Status: read in part (Brice Dudout, 12 Nov 2026; corrected at the integration check, 12 Nov 2026). Two telegrams of the San Antonio - El Paso traffic, read with the
archive's own "Clave G.A." card, which was validated once on 769 cipher letters of eight sibling telegrams against their decipherments of the time (`VALIDATION.md`):

- CMXV.15.1432.1-4 (29 March): all six coded words decode; by the README rule 18 of 20 words are read (90%), because GALEANA and GUERRERO each rest on a faulty or lost pair repaired by the sense (the contributor counts 19 of 20).
- CMXV.16.1561.7-13 (19 April): all four coded words decode, 21 of 21 words read.

Together 39 of 41 words (95.1%), but 1432.1-4 alone is under the bar, so the target is read in part. Two telegrams of 5 May 1911 in the same card were filed here on 21 Nov 2026 from PR #831 (Daniel Jalkut), outside that count: CMXV.17.1695.1-2 is read from the decipherment of the time (the pencil gloss "Jose Pineda" and the typed list CMXV.18.1795.1, entry 113), which the card confirms, and 1695.2-2 is decoded with the card, not read (section "Two telegrams of 5 May 1911" below). A different cipher of the same traffic, the "nueva clave" turning grille of 18-20 April 1911 (three telegrams, read in part, key not validated), was split out on 12 Nov 2026 and has its own folder and page: `../nuevaclave1911/`.

## The document

Centro de Estudios de Historia de México (CEHM), Fundación Carlos Slim, Archivo Federico González Garza (Fondo CMXV), CMXV.15.1432.1-4, two images (front, blank back; CEHM record 12730, https://www.cehm.org.mx/Buscador/FichaBasica/12730?Tipo=A). The CEHM holds the original; its images are viewed on the public CEHM viewer for study and are not redistributed here. A Texas Telegraph Company sending form, typed: the sender's copy of a telegram from Federico González Garza at El Paso, Texas, 29 March 1911, to "John McCarty", 437 Main Ave., San Antonio, Texas, the cover name of Adolfo González (as the typed list CMXV.18.1795.1 and the CEHM record give it). The CEHM record calls it "en clave"; no decipherment stands on the sheet, and the telegram is not in 1795.1, the typed list of the telegrams of 1911 with the coded ones deciphered (all 45 pages searched). Maintainers' note, 21 November 2026: this line said "66 coded telegrams"; the CEHM scans number the entries to at least 116 (143 in the main series by the count of PR #831), many in clear and some in English. Catalogue 1462 lists it as undeciphered.

## What it says

"On the 13th, Dr and Ag separated at Galeana; the latter took the road to Guerrero and the former the road to Chihuahua, camping on the 23rd at Encinillas." Six words are coded: GALEANA, DR, AG, GUERRERO, CHIH (Chihuahua) and ENCINILLAS; the rest is clear. "Dr" is probably "Doctor", the cover name for Madero in this traffic: in the period decipherments of siblings, the gloss "Dr" stands where 1795.1 types "Madero" (CMXV.14.1392.1-2, 1411.4-4), and 1795.1 adds "(Madero)" after "matar doctor" (CMXV.15.1458.4-6). "Ag" is not identified. No further history is claimed here.

## The cipher

The "Clave G.A. (una de las usadas en San Antonio)" card, CMXV.16.1557.1, scans 12-13 (signed "Dr. V.G."): a digraphic table of two rows and fifteen columns. A plain letter is written as one of the five row letters of its row (W Z C T G, or M V P K I) followed by its column letter (B L R A F Q E N H D X Y O S J); `key.tsv`. The coded words of a run are read together, two letters at a time (`decryption.txt`). Two pairs are faulty in transmission: PACA ends in CA (m) for n, and KHTNI BGBTB PBEBP J has a stray EB; the sense fixes both (Galeana, Guerrero).

## Validation

The card was transcribed from the CEHM image the day before this reading and not changed since. A first measure on two telegrams (30 held-out letters) was too short to validate. The second, preregistered and run once (`VALIDATION.md`): the cipher of eight sibling telegrams of March-April 1911 was transcribed blind (pencil glosses filtered out of the scans), the pencil decipherments of the time were transcribed separately, and the card, as is, was applied. Agreement with the period clear A = 0.866 on 769 cipher letters, against at most 0.257 for 400 controls (permuted tables, shuffled text); thresholds 0.85 and +0.30 were fixed in advance. The card is therefore the key of this traffic, and 1432.1-4 is read with a validated key.

## The second telegram in the Clave G.A.: CMXV.16.1561.7-13 (19 April 1911)

A typed copy of a telegram from González Garza at El Paso to Adolfo González, 437 Main Ave., San Antonio; no gloss, not in 1795.1. Four coded words: KNGB = DR, PYZYG HVRIB = CLAVE, PLMJP AVNVJ ZF = FONDOS, MFZHC BZDCN PB = PARQUE (`decryption_1561-7-13.txt`). "Dr wants Elías to come too. While the crisis lasts, go on using the old key, since it is quicker. Send funds and ammunition of all kinds at once." All 21 words read. An earlier attempt of ours (12 Nov) had decoded group by group and failed: the pairs run across the five-letter groups (PY ZY G|H VR IB); the model pointed this out. The card is the one validated in `VALIDATION.md`, unchanged.

## Two telegrams of 5 May 1911 (PR #831, Daniel Jalkut)

Daniel Jalkut transcribed both from the CEHM images with Claude Code and applied the card (20 Nov 2026). His files hold ten telegrams of catalogue 1462 and stay in `../duron1911/siblings/` (the blocks or sections headed with each shelfmark); `profile.json` points to them, and the English of 1695.1-2 is `translation_1695-1-2.md`.

- **CMXV.17.1695.1-2** (CEHM record 12896): J. González, Marfa, 5 May 1911, 8:58 pm, to "Mr. W. Alliphant" (W. Olliphant, González Garza), El Paso. Clear Spanish with four coded groups, `kopjg Ftskf Tlkap Lvnme`; the pencil gloss "Jose Pineda" stands over them, and the typed list CMXV.18.1795.1 gives the whole telegram as entry 113 (CEHM scan 21): "Nemi informa mercancías enviadas capitán Lewis decomisadas. Envíen facturas José Pineda para reclamarlas. Conviene llamen Lewis. Esperen carta." The card, the coded groups joined and read in pairs, gives `josepinfda` (pL = f is a slip for e). Read from the decipherment of the time (part 2 in `profile.json`), 2 of 2 cipher words; catalogue 1462 had it as partly read, after the CEHM record, which already prints José Pineda. What PR #831 adds is entry 113 and the check with the card. The image carries the pencil label "1695 (2-2)" and the image of 2-2 "1695 (1-2)"; the shelfmarks here follow the CEHM records.
- **CMXV.17.1695.2-2** (CEHM record 12897): "J. Gouzateo", Presidio, 5 May 1911, 11:31 pm, to "W. Ollithant", El Paso. Garbled clear Spanish about Luque and Mulato, then eight coded groups (42 letters). The card gives only `aton` (offset 1) and `...l..v..oucsenn?s` (offset 0), where the broken pencil gloss of the time also stops; entry 114 of 1795.1, right after 1695.1-2, is blank. Decoded, not read; not counted.

Checked at the review (PR #831, an AI agent, two rounds): own decoder from `key.tsv` equal to both filed lines; the four groups and the gloss of 1695.1-2 on the CEHM image; entry 113 on scan 21, word for word, and entry 114 blank. The image of 1695.2-2 was not looked at. No person has compared either telegram with the images.

## A telegram of 29 May 1911 in the same card (PR #1654, Brice Dudout)

Brice Dudout (with AI agents) transcribed BNDM 7105 twice from the UNAM images and decoded it with the Clave G.A. card, which
he filed as sheet v12 in `targets/madero1911/` (PR #1654); the round-32 review (9 Dec 2026) found that sheet equal to
`key.tsv` pair for pair (150 of 150) and moved the telegram here (`dudout_7105/`; one key, one target).

- **BNDM 7105** (Biblioteca Nacional de México, Archivo Francisco I. Madero, AMA Ms.M/T.1782; catalogue 7105): Madero,
  Ciudad Juárez, to Dr Francisco Vázquez Gómez, Eliseo 20, Mexico City, 29 May 1911. "No **acepta** [..] **{o}
  {Ca[r]bre[r]a}** Sub-Secretaría, deseo espere mi llegada, pues tengo un excelente candidato que proponer. Convendría esperar
  igualmente para **subsecretaría fomento**." The card was chosen by addressee (it is signed "Dr. V.G."). 3 sure of 6 cipher
  words: the second span builds its sentence, the first does not yet (KM after *acepta*, and G and B left over in
  *ca?bre?ra*). Decoded, not read; not counted. The contributor's pre-registered measure on a lot of six telegrams with three
  sheets failed (0.516 against a best control of 0.266, margin under +0.30), and 7105 was picked after it; the card itself
  is validated on its own traffic (`VALIDATION.md`). The UNAM image was not opened at the review (proxy).

## Four printed groups of 9 July 1911 (issue #2530, William L. L. Williams V, 16 Dec 2026)

William L. L. Williams V (GitHub willwilliams111; Google Gemini found the match, Claude checked) matched this card to the four cipher
groups that Roberto Narváez prints "por ejemplo" from a letter of Francisco Vázquez Gómez to Madero, Mexico City, 9 July 1911 (FHFM
folio 8502; Narváez 2011, p. 28 n. 4). Folder `williams_4443/` (transcription of the printed groups, decryption, `decode.py`, reading).
His sibling excerpt 4442 (another system, sheet v19) is in `../madero1911/contributor_williams_4442/`.

- **Checked here** (PR review of #2530, 17 Dec 2026): the Narváez article opened (text layer, p. 28): groups and folio match. The
  contributor's snippet run against `key.tsv` (`python targets/mccarty1911/williams_4443/decode.py` from the repository root):
  GATHI NKBCB = GA TH IN KB CB = m a d e r (the pair IN runs across the two groups, so they are consecutive in the letter), BTFCO ZBGQT = ? s t r o ?
  (BTFCO opens on a column letter). 9 of 9 complete pairs decode (chance about 5e-4 per five pairs). Sheet v19 on the same groups gives
  question marks only, as Narváez says the system was not that of the Sirión Sarabia letter.
- **Result: decoded, not read**: mader[?] (almost certainly Madero) and [?]stro[?], no sentence; 9 letters, not counted. It shows that
  the letter is in the Clave G.A. card ("Dr. V.G."), the card used for 7105 above. Method: read after matching with key from external
  sources. The full letter (FHFM folio 8502) is not online: blocker needs-physical-access.
- **Prior art**: none found (Narváez prints no decipherment; the catalogue lists none). Credits: Williams for the match, Narváez as the source of the groups.

## Earlier work in this fonds

Catalogue 1462 (Daniel Bourdeau) pointed to the key cards CMXV.16.1557.1 and the typed decipherments CMXV.18.1795.1. Two telegrams of the fonds were read before with other cards of the same box: CMXV.15.1420.3-6 by William Echols with the Hernández card (`../hernandez1911/`, issue #351) and CMXV.18.1770.2-4 by Prabal Gupta with the "Herrera. Moreno." card (`../mexico1911/`, issue #330). This telegram uses neither of those cards.

## One wire of 19 April 1911 in CMXV.16.1561.12-13 (issue 2215, 14 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) pointed to the wire of 19 April 1911 from Francisco Vázquez Gómez (Washington) to Madero, care of Federico González Garza in El Paso, received at 4:08 p.m., which the CEHM lists as partly read (CMXV.16.1561.12-13) and which Vázquez Gómez gives in his *Memorias políticas 1909-1913*, part I, chapter XI (armistice section; antorcha.net, the text was not opened here). With `key.tsv` (the Clave G.A. card, transcribed by Dudout), pairs of the groups IEGBT AZLWF COGLP YTLWO give IE GB TA ZL WF CO GL PY TL WO = *armisticit* (one letter off the memoir's *armisticio*, o written t); PNIBK FIEMS give *de paz* and GOWBT HZOCQ give *trato* (the memoir has *tratos*). Reproduced here by hand from the card. He says the references to Chihuahua, Sonora, Coahuila, peace terms and commissions follow in the same order; that was not checked here.

This is recorded as the sender's version of the wire, decoded in part (three words and *armisticio*), with the rest of the lot open. Credit: Craig Vander Galien (pointer to the wire and the memoir, application of the card), Brice Dudout (the card).

Issue #2636 (Vincent Johansson, GitHub OrjanLax345, AI-assisted, 17 Dec 2026) transcribed the whole wire and decoded the other runs with `key.tsv` unchanged (`transcription_1561-12-13.txt`, `decryption_1561-12-13.txt`, `reading_1561-12-13.md`): ZTWBG LZNKA MLMK PBZF GOTH = *triunfo está* (two pairs repaired, zt for zo and mk for mj), GTHBI BKHZN = *tregua* (gt for go, hb for wb; its a fused to the clear *atratare*), PYZQN ZAIBX = *con Méx* (n and x clear inside the run). Checked at the round-14 review: the typed text compared with the CEHM scan line by line and every pair redecoded from the card. The pencil notes of the time over the runs (*armisticio*, *riunf*, *esta*, *co mex*) and the vertical "(No se entiende)" show the receiver got that far and stopped. The contributor's statement that the wire had no mention in this repository is wrong (this section). Count 45 of 48 words (93.8%); not added to the 39 of 41 above, class unchanged (read in part). Credit: Vincent Johansson (full transcription and the remaining runs).

## Added on 29 December 2026

- [gonzalezgarza_mar1911_beling/](gonzalezgarza_mar1911_beling/NOTES.md): CMXV.14.1348.2-5 (12 March 1911): 2 of 2 cipher words with this card, read, not in the counts above. It is the earliest use of the card known here. By Andrew Beling, with AI agents (PR #5045).

## Remaining gaps

- "Ag": the letters are certain, the person is not identified - blocker: needs-physical-access; the period sources that might name him (the recipients' papers, Narváez 2011 and 2019) were not searched
- Whether the telegram is in print - blocker: needs-physical-access; the books are not available to the project
- A second reader's check of the transcriptions and of the card against the CEHM images - blocker: needs-physical-access; the images may not be redistributed, and visor.cehm.org.mx failed TLS verification in the integrating session of 12 Nov 2026, so 1432.1-4 and 1561.7-13 were not compared there; the PR #831 review reached the images over plain http and compared 1695.1-2 (a model's comparison, no person's)
- 1432.1-4: GALEANA (the last pair CA, m for n) and GUERRERO (a stray EB, one pair lost) repaired by the sense - blocker: needs-physical-access; only the original telegram form would show whether the slip is the sender's or the typist's
- 1695.2-2: the eight coded groups give only fragments with the card - blocker: too-short; 42 coded letters, the pencil gloss of the time stops at the same places and entry 114 of CMXV.18.1795.1, right after 1695.1-2, is blank, so the decipherer of the time did not finish it either; too little text to rebuild what the card does not give
- BNDM 7105: KM after *acepta* and the stray G and B in *ca?bre?ra* - blocker: needs-physical-access; the two transcriptions agree, so the letters stand in the typed copy; only the sender's form would show the slip (the UNAM image was not opened at the review)
- 1561.12-13: *armisticio*, *triunfo* and *tregua* rest on repaired pairs (five one-letter slips in the received copy) - blocker: needs-physical-access; only the sender's form, or the memoir's printed text (not opened), would settle them
- FHFM folio 8502 (catalogue 4443): the rest of the letter of 9 July 1911, of which only four groups are printed - blocker: needs-physical-access; the Fondo Histórico Francisco I. Madero originals are not online

## Escalation

- [x] siblings: eight telegrams of the same traffic with period decipherments used to validate the card (`VALIDATION.md`); two more telegrams in the card, of 5 May 1911, filed from PR #831
- [x] clear-pages: neither 1432.1-4 nor 1561.7-13 is in the typed decipherments CMXV.18.1795.1 and neither carries a gloss; 1695.1-2 is there (entry 113) and carries a gloss; 1695.2-2 has a broken gloss and entry 114 is blank
- [x] known-keys: the "Clave G.A." card of the fonds is the key; the Hernández and Herrera Moreno cards do not read these telegrams
- [n/a] key-rebuild: the key is the archive's card; nothing to rebuild, and the 42 letters of 1695.2-2 are too few to rebuild what it does not give
- [x] retry: all ten coded words of 1432.1-4 and 1561.7-13 decoded; 1561.7-13 re-decoded with the groups joined; 1695.2-2 tried at both offsets of the pairs
- [n/a] print: no printed edition of these telegrams is known to the project; the likely books (Narváez 2011, 2019) are not available (see gaps)

## Integration check (12 Nov 2026)

Done by an independent session after the PR was merged into the branch.

- Own decoder from `key.tsv` reproduces both decryptions (GALEANm, GUERRE?O with one pair lost, CHIH, ENCINILLAS, DR, AG, CLAVE, FONDOS, PARQUE).
- The validation of the card: A = 0.8655 recomputed from the 28-segment table of `VALIDATION.md` (all 28 edit distances right); the contributor's figure is 0.866. The scripts and the clear and cipher files of that test are kept outside the repository, so it was not re-run.
- Strict word count (README rule): 1432.1-4 18 of 20 = 90%, 1561.7-13 21 of 21; class read in part.
- Split: the turning-grille telegrams moved to `../nuevaclave1911/` (one key, one entry). The images were not compared (CEHM viewer TLS failure in that session).

## Files

| File | Content |
|---|---|
| `transcription.txt` | the telegram of 29 March as typed (coded words in capitals) |
| `decryption.txt` | each coded run, its pairs and letters |
| `reading.md`, `translation.md` | Spanish and English |
| `key.tsv` | the "Clave G.A." card |
| `VALIDATION.md` | the preregistered test of the card on sibling telegrams |
| `transcription_1561-7-13.txt`, `decryption_1561-7-13.txt`, `reading_1561-7-13.md`, `translation_1561-7-13.md` | the telegram of 19 April in the Clave G.A. |
| `transcription_1561-12-13.txt`, `decryption_1561-12-13.txt`, `reading_1561-12-13.md` | the wire of 19 April 1911 from Vázquez Gómez (Washington), CMXV.16.1561.12-13, in full (issue #2636, 17 Dec 2026) |
| `translation_1695-1-2.md` | English of the telegram of 5 May 1911 (Marfa), made at the integration of PR #831 |
| `../duron1911/siblings/` | the two telegrams of 5 May 1911: transcription, decryption, readings (Daniel Jalkut's files, PR #831, referenced from `profile.json`) |
| `williams_4443/` | catalogue 4443 (9 July 1911): the four groups printed by Narváez 2011, decryption, `decode.py`, reading (issue #2530, 17 Dec 2026) |
| `profile.json` | the target profile |

## Three more telegrams in the Clave G.A., 28 to 31 May 1911 (issue #5461, Tarruck Wheeler, 30 December 2026)

[transcription](wheeler_5461/transcription.txt) · [words](wheeler_5461/words.tsv) · [output](wheeler_5461/decryption.txt) · [reading](wheeler_5461/reading.md) · [English](wheeler_5461/translation.md)

| sheet | telegram | cipher words | from the card | from the pencil | holes | class |
|---|---|---|---|---|---|---|
| [Ms.M/T.1725 c.16](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000075982) | Madero to Vázquez Gómez, 1911-05-28 | 4 | 4 | 0 | 0 | read |
| [Ms.M/T.1850 c.17](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000074833) | Madero to Emilio Vázquez Gómez, 1911-05-30 | 11 | 11 | 0 | 0 | read |
| [Ms.M/T.1869 c.17](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000074974) | Aguirre Benavides to Madero, 1911-05-31 | 16 | 8 | 1 | 7 | decoded, not read |

Tarruck Wheeler, with Claude (Anthropic), matched them to the card of this folder, without a change to it. Madero himself calls the key "Clave doctor" in clear at the end of
Ms.M/T.1850. They stay outside the count at the head of this file. The other telegrams of the issue are in [madero1911](../madero1911/NOTES.md); all are on one [page](../../docs/maderotelegrams1911.html).

Holes (what the card gives):

- Ms.M/T.1869 c.17: hermanos (the key gives permanor); Belden (the key gives bflden); conspiración (the key gives cons?iracion?); autoridades (the key gives autor?dad); aprehensión (the key gives a?rxhen?ion); proseguir (the key gives prost?ir); extradición (the key gives extradicio?)

*Testigos* counts because the pencil of the time on the sheet has "tes ti gos". The middle of Ms.M/T.1869 is garbled in the clear words too.

**Checked.** The card was run over the signs by script. Ms.M/T.1725 and Ms.M/T.1869 were compared with the library's scans by an AI agent: they agree. Ms.M/T.1850 was not compared:
the library gave no file. No person has checked them.

Gap, blocker needs-physical-access: the holes of Ms.M/T.1869. A clear copy or the sender's form would settle them.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Francisco I. Madero to Dr Francisco Vázquez Gómez, 29 May 1911](https://www.ww1ciphers.com/m/4223). 83% of the words of his text stand without brackets. Our own key on our own transcription gives 83% letter for letter. State kept: the document has no text of its own in our profile.

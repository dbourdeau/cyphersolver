# Clave "Damasco": confidential telegram of 5 March 1917 from the Under-Secretary of the Interior to General Manuel M. Diéguez, Governor of Jalisco (catalogue 10815)

Status: read in part (sure words only: 111 of 119 cipher words = 93.3%, under the 95% bar; with the 4 probable words 115 of 119 = 96.6%; with the 3 restored words too, 118 of 119 = 99.2%; 1 word unresolved). **Key recovered from the ciphertext alone**, by a measured test (below). Transcription, search, measurement and reading by the AI agent (Claude, Anthropic) for Brice Dudout (Europe chiffrée), who chose the target and set the rules and is not independent of the reading. Nothing here has been reviewed by a second human; `reading_review` is left to the reviewer.

## The document

FAPECFT (Fondo Plutarco Elías Calles), El Colegio de México, CM_CFCE_0020_1919, scan tt44ps16j, pages 1-2 (the 13-page file also holds other, plain-text pieces of the same dossier, not transcribed). Typed telegram, "MUY URGENTE. CLAVE "DAMASCO".", from Mexico City, 5 March 1917, to Guadalajara, to General Manuel M. Diéguez, Governor and Military Commander of Jalisco; closing formula "El Sub-Srio. Encargado del Despacho" (Acting Under-Secretary in charge of the Office), no name. 685 two-digit groups (values 10 to 36) in 32 cipher passages of 6 to 54 groups, separated by plain Spanish words and phrases (34 segments in the model, because two illegible groups cut one passage).

## System and key

Additive polyalphabetic cipher of period 7. Number n = group - 10 (0..26); plain letter index = (n - k_j) mod 27, in the 27-letter Spanish alphabet a b c … n ñ o … z; j = position of the group in its passage, mod 7; the key restarts at the first group of **every** cipher passage. The key is D A M A S C O (shifts 3, 0, 12, 0, 19, 2, 15), the code word written in the telegram's own heading, "CLAVE "DAMASCO"". The search was not given the word. `key.tsv` is the 27 x 7 substitution table.

## How it was found, and how it was checked

1. Free substitution (hill-climbing, quadgram letter model built on the text of Don Quijote, 1,651,361 letters, `targets/esp318/lit/quijote.txt`): failed; the held-out score was no better than shuffled controls (7 of 200 equal or better), and the key was degenerate.
2. 54 structured keys (shifted and reversed 27-letter alphabets): failed (best -8.565; 192 of 200 controls equal or better). It was run before the periodicity look of step 3, and it is recorded.
3. Descriptive look (`verification/periodicite.log`, not a measurement): with the key restarting at each passage, the index of coincidence by column is 0.0728 at period 7 and 0.044-0.054 at every period from 2 to 12 except 7; repeats of 5 to 8 groups sit at the same positions modulo 7; two passages open with the same five groups 29-10-13-30-10.
4. Test (`verification/PROTOCOLE-3.md`, SHA-256 ddcb87ea…ca1b; `scripts/damasco3.py` 6fe0d78d…02b8; `scripts/damasco.py` f41dc1e4…de71): additive key of period chosen by the index of coincidence, 11 of the 34 segments held out (`random.Random(20261218)`), key learned on the other 23, one measurement, 200 controls (the 685 group values shuffled over the 34 segments, each control choosing its own period by the same rule); criterion fixed in advance: held-out score at least -3.2 nats per window and more than 0.5 above the best control. **Result: period 7, held-out -2.495, training -2.390; controls: maximum -7.794, mean -8.872, minimum -9.944; 0 of 200 at or above the real score. Success.** (For scale, Spanish prose measured the same way scores about -1.77; shuffled letters -5.84.) The key was then refitted on all 34 segments by the same procedure and gave D A M A S C O (`scripts/decode2.py`).

Departures from the project's rules, said plainly: (a) the protocol was hashed on the machine before the calculation, but no freeze comment was posted on the registry issue #1023 before the run, so this is a notice and not a registered freeze; (b) the hold-out was drawn by the script after the protocol was hashed, but the period 7 had already been seen on all segments in the descriptive step (the controls re-choose their period to neutralise that); (c) the language model is Quijote (1605), a different register from a 1917 political telegram; (d) tentatives 1 and 2 are failures, kept in `verification/`. The files under `verification/` are in French, as written.

## Reading

`reading.md` (Spanish), `translation.md` (English), `decryption.txt` (group by group). Count over the cipher words (119): **111 sure; 4 probable {x}; 3 restored [x]; 1 unresolved ‹adalli›.**
- Probable: {s}olicitado, inju{s}to, e{s}crúpulo: the group decrypts to r and the transcription, written before any decipherment, had recorded the alternative that gives s (31/32 at P1-14; 20/21 at P1-20; 28/29 at P1-22; the image shows two superimposed strikes in each case); {g}uerra: the first group of P2-09 is half hidden by a punch hole, read 16 by an independent blind re-read of the image (top of the 6 visible; 18 or 19 not excluded).
- Restored: o[f]icial (the group 17 decrypts to v; 27 would give f, both readers see 17, so it may be the clerk's slip); rea[c]cionario (first group of P2-10 illegible, only the "1" is visible; 12 would give c); vot[o] (the passage ends after 'vot', no group for the o).
- Unresolved: "triunfante ‹adalli›", read "triunfante a dalli" (name or place?).
Blind re-read: a Sonnet-model agent that saw neither the transcription nor the reading re-read 14 lines on the images (236 groups): 232 identical, 4 left as "?" (no contradicting value); it read no group after the last number of P2-20 (`verification/relecture-image-aveugle.txt`).

## Transcription doubts

- 31? (P1-14, 1st group) - read: 31; checked: image (superimposed strikes), decode, blind re-read; 32 gives "solicitado": probable.
- 20? (P1-20, 5th group) - read: 20; checked: image, decode; 21 gives "injusto": probable; the blind re-read proposes 28 or 29 under the overstrike, which would not.
- 28? (P1-22, 2nd group) - read: 28; checked: image, decode; 29 gives "escrúpulo": probable.
- 1?? (P2-09, 1st group) - read: illegible; blind re-read 16; checked: image, decode; 16 gives g: probable.
- 1?? (P2-10, 1st group) - read: illegible; checked: image, decode; 12 would give c: restored.
- 17 (P1-14, 17th group) - read: 17 by both readers; checked: image (transcriber and blind re-read, which also gives 17, not re-opened in the maintainers' review), decode (17 gives v in "oficial"; 27 would give f); restored.
- 12 (P2-17, last group, edge of the page) - read: 12; checked: image (transcriber, and the blind re-read gives "13 or 12", cut by the right edge, 13 retained, not re-opened in the maintainers' review), decode (13 gives "revoludionarias", 12 gives "revolucionarias"); 12 kept (sure by sense).
Other doubts of the transcription (P1-08, P1-11, P2-03, P2-07, P2-20 and the left-edge cuts) change no word and are listed in the transcription notes.

## Remaining gaps

- ‹adalli› (P1-11, one word; letters certain, read "a dalli") - blocker: workable; a name or place: a search of the 1917 Jalisco candidates and officials could name it.
- Three restored letters (o[f]icial, rea[c]cionario, vot[o]) and the four probable words - blocker: needs-physical-access; the watermarked scan does not settle 17/27, the P2-10 group or the overstruck groups; a reading of the original would.
- Who signed the 5 March telegram, and who "Joaquín" is (from the pp. 3-7 reading): p. 5 quotes a reply of 7 March 1917 signed "Aguirre Berlanga" by the Under-Secretary in charge of the Office, which is consistent with, but does not prove, that he signed the 5 March telegram (first name not given on these pages; the lead "Joaquín Aguirre Berlanga" above stays unverified and the "Manuel" of the other source is not settled either). It does not say who "Joaquín" is nor which election the cipher telegram means. - blocker: workable; pp. 8-13 of the PDF are not yet read, and a source naming the signatory and the election may settle it.

The unresolved word; the three restored letters; a reading of the 17 / 27 and the P2-10 group on the original (not the watermarked scan) would settle them. A second human reading is missing. Who "Joaquín" is and which election this is are not established: the text says only "diputado" and "the sixteenth electoral district". A possible lead, unverified (one weak secondary source, a Wikipedia mirror, and not confirmed for 1917): a "Joaquín Aguirre Berlanga" is listed for the 16th federal district of Jalisco (1916-17, constituent congress); a Manuel Aguirre Berlanga is described as Under-Secretary of the Interior under Carranza in 1917 (dates not confirmed for 5 March). The sheet is not read as saying more than the text.

## Neighbours

Other Mexican cipher telegrams in the repository: `targets/dieguez1914` (Diéguez to the Governor of Chihuahua, July 1914, catalogue 1462; its system was not compared with this one), `targets/rubio1913`, and the open pull request #2587 (`obregon1916`).

## Images and credit

Images: the FAPECFT/El Colegio de México scan, from the public catalogue link; not copied here; no reuse terms known beyond that. Credit as Brice Dudout (Europe chiffrée) with Claude (Anthropic).

Files: `transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, `translation.md`, `profile.json`, `scripts/` (Python, standard library only; paths are relative: the scripts read `verification/TRANSCRIPTION-PROFIL.md`, the working transcription in French, and `targets/esp318/lit/quijote.txt`), `verification/`.

## Escalation
- [x] siblings: pp. 3-7 of CM_CFCE_0020_1919 (the 13-page PDF scan tt44ps16j) were read page by page at 300 dpi on 18 Dec 2026, from the local copy of the public PDF (no network request), read by an AI agent at 300 dpi, not by a person. The other pages, pp. 8-13, were opened at low resolution only (quick pass by the AI agent that made the transcription, 17 Dec 2026, recorded in `verification/TRANSCRIPTION-PROFIL.md` section 4; not read at 300 dpi). No human opened them: not documented. What pp. 3-7 show (observed on the scan; confidence: sure unless marked):
  - pp. 3-4: a typewritten telegram form, Mexico D.F., 6 March 1917, to General Manuel M. Diéguez, Governor and Military Commander, Guadalajara (the 5 March telegram of this target is not this page; earlier notes called it a letter). Signed "El Subsecretario Encargado del Despacho de Gobernación" (no name typed). It transcribes his own answer to "el señor J. Pedroza, de Encarnación", quotes Pedroza's telegram ("Subsecretario imitando Jesús Acuña pretende inmiscuirse elecciones este Distrito, recomendando al porfirista Gaspar Bolaños al Presidente Municipal ..."), calls it a calumny and asks Diéguez to have its origin investigated. All plain text. Marginal pencil marks: "Ped" (p. 3, probable), a red tick.
  - p. 5: telegram of 7 March 1917, same addressee. It quotes Pedroza's message (signed "Secretario Club Madero") and the Under-Secretary's reply, which says it answers a message "dirigido a mí con fecha 5 del presente" and ends "Aguirre Berlanga" inside the quotation. The covering text ends "El Sub-Secretario Encargado del Despacho" with no name. Plain text.
  - p. 6: shorter telegram of 7 March 1917, same addressee, same reply without the quoted Pedroza message and without the name "Aguirre Berlanga". Plain text.
  - p. 7: Telégrafos Nacionales form (Modelo C-3), received at Mexico, stamp "MAR 9 1917" (the 9 is probable), "Nro. 128" (probable), Guadalajara to the Subsecretario de Gobernación, signed "M Dieguez", in reply to "su telegrama relativo" about the message signed by Pedroza and the answer sent. Plain text.
- [x] clear-pages: no plain-text rendering, decipherment slip or paraphrase of the 5 March cipher telegram (Under-Secretary to Diéguez, code DAMASCO) was found on pp. 3-7, and none of these pages mentions a ciphered telegram of 5 March. The only 5 March item named is a different message: Pedroza's plain-text telegram of 5 March to the Under-Secretary ("con fecha 5 del presente", pp. 5-6), whose text is quoted on pp. 3-5. Analysis, not established: it deals with the same kind of affair (pressure on a district election in Jalisco), so the cipher telegram may belong to the same exchange, but nothing on these pages says so. Scope: pp. 8-13 are not covered by this tick for the high-resolution reading (low-resolution pass only; they carry other dates, 1913, 1923, 1931); no archive was asked and no other copy was consulted.
- [x] known-keys: the key is the heading's code word DAMASCO.
- [x] print: web search 17 Dec 2026 (Jalisco 16th district 1917, Aguirre Berlanga): no published decipherment.
- [n/a] key-rebuild: a 7-letter keyword recovered whole; every group decodes.
- [x] retry: the probable and restored groups retried with the alternatives recorded before decipherment (Transcription doubts).

- **"adalli" (unresolved, one word, P1-11):** the decoded letters are certain as typed and are read as "a dalli" after "triunfante"; no Spanish word or name was found for them. What was tried: reading the string in two words and checking the sense of the sentence (it needs a name or a place: "bring out victorious … X"). What was NOT tried: a search of Jalisco place names and 1917 political figures for a match, and a second reading of the digits on the original. Blocker: no candidate; a historian of the Jalisco 1917 elections could name the person or place.
- **Three restored letters** (oficial f, reaccionario c, voto o): each is a letter whose group was unreadable or absent in both readings (17 read by both readers where 27 would give f; first group of P2-10 illegible, 12 would give c; final o absent). Blocker: image resolution; a second reader on the original would settle each.
- **Overwritten groups:** the groups listed under "Transcription doubts" carry the alternatives recorded before decipherment (32 / 21 / 29 for the three probable words). Blocker: the same, the scan.
- **Frozen files:** the protocols and scripts frozen before each measurement are committed byte for byte in `verification/frozen/` with their manifests (`PROTOCOLE.sha256`, `PROTOCOLE-2.sha256`, `PROTOCOLE-3.sha256`, which name the files without a folder: run `sha256sum -c` inside `verification/frozen/`). These three manifests were moved, unchanged, from `verification/` to `verification/frozen/` so that each sits next to the files it froze. The scripts in `scripts/` are later copies with relative paths (hashes differ on purpose: damasco.py f41dc1e4 frozen / ca199f07 committed; damasco2.py 2a724bdc / 46d4ebe1; damasco3.py 6fe0d78d / 75c74e60; periodicite.py 0b7e7cfd / 24e960de); `verification/TRANSCRIPTION-PROFIL.md` is a later copy (7b0ffdf0) of the frozen file (513ac213) whose only change is one path.

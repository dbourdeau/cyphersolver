# dallas1911: F. González Garza ("Olliphant") to F. I. Madero, 17 March 1911, in the "clave de Dallas"

Contributed by SeldomPhooey (issue #520, 13 Nov 2026; transcription, key rebuild, decoding, reading, translation and a
blind second reading by AI agents). Integrated 13 Nov 2026; the contributor's two files (transcription.txt with the clear
text, decryption.txt with the reasons for each emendation) followed the same day as gists and are in `contributor/`.

Status: in progress. Not written up: by the README read bar 91 of the 114 cipher words read as typed (79.8%) since the
period key card CMXV.16.1557.1 scan 4 (issue #520, 14 Nov 2026) confirmed the values that rested on row structure and
context (67/114 = 58.8% before); the other 23 rest on emendations, one value not on the card (bk) or an illegible end,
and the emendations can still be tested against other letters in the same key (see Remaining gaps), so the gaps are workable.
Next step (write-up pass, 24 Nov 2026, still no page): search the CEHM catalogue (Fondo CMXV) for further letters marked
"Clave: la de Dallas" and test the 22 emended or bk words on them; the Oct 2026 CEHM sweep hits hold no other letter in this key.

## Documents

- **Top copy:** Biblioteca Nacional de México (IIB-UNAM), Archivo Francisco I. Madero, **Ms.M/40**, 3 pp. typed;
  UNAM digital repository record 700 (images `https://repositorio.unam.mx/covers/700/<0|1|2>/500.png`, 500 px wide).
  The shelfmark comes from the BNM catalogue summary as reported by the contributor; the repository record carries
  none (not checked here).
- **Carbons:** CEHM-Carso, Fondo CMXV (Archivo Federico González Garza), **CMXV.14.1370.1**, 7 pp. (CEHM record
  8,907, "EL TEXTO INCLUYE PALABRAS EN CLAVE", no decipherment). Pp. 1-4 a later clean retyping headed "(COPIA)"
  (typing A); pp. 5-7 a carbon of an earlier typing with struck-out and retyped blocks (typing B). Images:
  `http://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/14/1370/1/CMXV.14.1370.1.000<1-7>.jpg` (plain http
  answers; the https host fails TLS verification, as in targets/duron1911).
- Heading (typing B, p. 5): "17 de Marzo 911 - Correo: Escudero. Clave: la de Dallas." Signed "Olliphant." The alias
  W. Olliphant = Federico González Garza is glossed in CMXV.18.1795.1 (per the contributor) and on CMXV.18.1770.2-4
  (targets/mexico1911). Addressed "Señor Presidente" (Madero, in Chihuahua after Casas Grandes, 6 March 1911).
- Spanish, 1,785 words in the reading (counted here from reading.md); 69 cipher runs, 114 cipher words, 681 bigrams
  (1,362 letters, `_check_profile.py --measure transcription.txt --letters`).

Not in the catalogue or leads: catalogue 1462 (the El Paso junta) lists CMXV.14.1354.1 and other telegrams, not
1370.1; `research/latam_mexico/cehm_hits.json` has the CEHM record of 1370.1 (8,907) and of 1395.1 (8,932) from the
Oct 2026 sweep, but neither went into candidates. So this enters as a new target folder.

## System and key

Each plain letter is two cipher letters. Three rows of first letters (h/y/ñ, j/p/v, l/q/t) share second-letter columns
(x u w i z k a e o), so the homophones of a letter differ in the first letter only. Accents are not written; ll is one
sign (yw). The key is the period "clave de Dallas", named on the letter itself. It was rebuilt by the contributor from
CEHM **CMXV.14.1395.1** (González Garza to Madero, El Paso, 21 March 1911, "Correo: Hon. Mason. Clave: la de Dallas",
record 8,932), whose period typed transcription (pp. 5-6) gives the plaintext of its cipher runs: 54 bigrams for 21
plain letters (key.tsv, source `table`). Values added for this letter (key.tsv): row structure je=l, tx=g, hk=h,
vz=j; consistent in context jw=b, ho/yo/ño=z, yu/ñu=x; single context values lz=k, jx=f, ti=y, bk=p; typed errors
hb, uo, js read u, n, s.

Not a duplicate key: the other Maderista keys in this repository are the Clave G.A. card (targets/mccarty1911, row
letters WZCTG/MVPKI), a turning grille (targets/nuevaclave1911), simple substitutions or swaps (mexico1911,
hernandez1911, duron1911) and, later, Clave Extra 3 (carranza1914 and siblings). One key, one entry: 1395.1 belongs
here as the key source; it was deciphered at the time.

## Prior art

The contributor searched this repository, Narváez 2011 (Documenta & Instrumenta 9), the CEHM and BNM catalogues and
HathiTrust full text of Fabela, *Documentos históricos* vols. 5-9 (no hit for Caracristi or Olliphant), and found no
print or decode of this letter. Not read: Narváez 2019 (*Criptografía diplomática, política y militar en México*) and
González Garza 1936 (*La Revolución Mexicana: mi contribución político-literaria*). Parallels in clear: CEHM
CMXV.14.1351.1 (González Garza to F. Vázquez Gómez, 12 March 1911: the Caracristi-Knox "15,000 Japanese" story) and
CMXV.14.1383.1-2 (19 March 1911, Escudero with about fifty men; checked here on the image: a telegram to "John
McCarty" with a pencil decode "cincuenta hombres", in a different key). Repository check here (13 Nov 2026): no target,
catalogue entry or lead names 1370.1, 1395.1, Caracristi or the clave de Dallas.

## Integration check (13 Nov 2026)

First pass from issue #520 alone (the two attachments answered 403); second pass with the gists, below. The issue body carries
the 54-bigram table, every cipher run as typed, the raw decode, the reading, the full Spanish and English texts and the
counts, which is enough to reproduce.

1. **Own decoder** (scripts/decode.py over key.tsv, written from the issue's table): all 69 raw decodes identical to
   the issue's column, 681 bigrams, 0 differences.
2. **Images.** CEHM 1370.1 pp. 2, 5 and 6 fetched (plain http) and compared run by run: runs 1-26 on typing B p. 5
   (about 220 bigrams) and runs 39-51 on typing B p. 6 and typing A p. 2 agree with the issue's cipher. One variant:
   run 43 word 2 ends -lk (r) in typing A and -lw (e) in typing B; the issue follows typing A (MILITAR), which reads.
   BNM 500 px images fetched; too small to read the cipher letter by letter, not compared.
3. **Key source.** CEHM 1395.1 pp. 1 and 5 fetched: p. 5 is the typed transcription ("Correo: Hon. Mason. Clave: la de
   Dallas"; "Tengo vehementes sospechas que este correo enseña a Caracristi ..."); spot-check of the first cipher line
   of p. 1 against it: lwjoyztw = este, tuhaqktklwña = correo, twlo = en, volwjiyx = seña, ...qulkyivohzyi = caracristi
   (its first bigram tw for tu, the same u/w slip as in 1370.1). The table is consistent where checked; the full
   1395.1 alignment was not redone here.
4. **Count (README read bar, cipher words).** Own count from the issue's reading: 114 cipher words, 67 sure (every
   bigram in the 1395.1 table, no emendation, no mark) = **58.8%**, the contributor's own cipher-word figure. The
   contributor's headline, 97.4% (1,738 of 1,785 words of the whole letter, clear text counted as read; 99.9% with
   the probable words), is theirs and counts the clear text; the bar counts cipher tokens. Class: read in part.
5. **The reading reads.** The Spanish reads as continuous sentences and matches the English; the context values
   (BATALLA, SUBALTERNOS, BENEVOLENCIA, FUERZAS, EXPEDICIÓN) make sense at every occurrence, and the parallels in
   1351.1 and 1383.1-2 support KNOX, NIPONES and CINCUENTA. That is support, not proof: 17 words stay `[?...]`.
6. **Sibling search, started here.** CMXV.14.1352.1 (Douglas, 13 March 1911, to Olliphant, "palabras en clave y
   descifradas") and 1383.1-2 were opened: both use other systems, not the clave de Dallas.
7. Blind second reading: by the contributor's record, a second AI agent of the same family, without the first reading,
   agreed on 99.5% of cipher letters (1,355 of about 1,360). Not model-independent; not re-run here.

## Contributor's files (13 Nov 2026, second pass)

SeldomPhooey answered on #520 with the two files as gists (fetched 13 Nov 2026, read as text, kept unchanged under a header
line): `contributor/transcription.txt` (gist 31cbb06db3e6a89cf694874376263489; witnesses A = CEHM 1370.1 pp. 1-4,
B = pp. 5-7, AMA = BNM Ms.M/40; base text A with B/AMA variants; the 69 runs as `[n] <<...>>`) and
`contributor/decryption.txt` (gist 119fbb8b1673340f47d0ece4b88da249; per run: context, bigrams, raw decode, reading,
witness notes and the reason for each emendation; statuses 45 read, 17 emended, 6 doubtful, 1 unresolved).

1. **Runs, gist against this folder.** 69 runs in both. Identical except line-end hyphens (runs 20, 24, 41-43, 46, 47,
   53, 61: layout only) and three runs where the folder (from the issue) has typing B and the gist's base text has typing
   A: run 21 (folder adds B's final `po`), run 30 (A `teñzvoyato`, folder/B `teñxvoyato`), run 49 (A `jayavepoyzhxvu`,
   folder/B `jayaveheqoyzhxvu`). The gist itself records these B readings as variants and its decryption uses them. Runs
   43 (A `-lk`, B/AMA `-lw`), 55 (A `julwja-`, B `julwya-`) and 68 (A final `ña`, B `ña` overtyped with x) follow A in
   both. The folder's transcription.txt keeps the issue's runs and now lists these witness choices in its header.
2. **Decodes.** scripts/decode.py over key.tsv, run on the cipher of each run in the gist decryption: 69 of 69 raw
   decodes identical to the gist's raw column once its notation is matched (table / {row} / [?xy] for every other value).
   On the gist's A-only runs the decode differs only where expected: 21 `diplomati co` (no final s), 30 `mtson`, 49
   `volstad`. One slip in the gist: run 55's raw is A's `eampodeveraciones` while its note calls it B's `oeraciones`.
3. **Emendation reasons and the strict count.** The reasons are the ones the issue implied (u/w, k/z, e/i, o/a, y/j, p/q
   typing slips; a dittography in run 2; a doubled n in run 62); none turns a hole into a sure word. What changes is the
   witness rule: the count of 67 took B for runs 21, 30, 49 but A for runs 43 and 68. Read consistently from the earlier
   typing (B, with the BNM top copy where legible), MILITAR (run 43) becomes a hole (B and BNM give `militae`) and
   CINCUENTA (run 68) becomes sure (B's typist overtyped `ña` with x, giving `ñx` = a, checked here on CEHM p. 7). The
   total stays **67 of 114 = 58.8%**; the composition changes by those two words. For the record: typing A alone gives
   64/114 (56.1%), any witness 68/114 (59.6%). Class unchanged: read in part.
4. **Clear text.** The clear text is now transcribed (the folder said it was not). Checked against the CEHM images: A p. 1
   from "Como creo que mis correos" to "su carta no ha llegado" (10 lines) agrees word for word; accents are normalised
   in places (the typing has `Envie`/`Envíe` where the gist has `Envié`, not settled at this resolution). B p. 5: the
   struck-out block is where the gist puts it, about eight lines crossed with x from "aseguró que en el programa" to "a
   que se refiere lulkyijohzyi", after run 15, then typed again further down; a short struck-out group before "Veo que en
   ella hay una" on the same page is not mentioned in the gist (clear text only).

## Key card CMXV.16.1557.1, scan 4 (issue #520, 13-14 Nov 2026)

Brice Dudout (comment of 13 Nov 2026, 23:33 UTC) pointed to a period key card in the same fonds, CEHM **CMXV.16.1557.1,
scan 4**, headed "P.", which his project had transcribed on 12 Nov 2026 for catalogue 1462 (frozen by SHA-256 before
issue #520, by his record) without trying it on any Dallas letter; he says the same table is on scans 15 and 18 and that
scan 6 ("Clave Madero, letras más frecuentes") agrees. Checked here, 14 Nov 2026:

1. **Image.** Scan 4 fetched over plain http (`.../CMXV/16/1557/1/CMXV.16.1557.1.0004.jpg`, 1145 x 526): a typed card,
   columns W K Z X A E I O U, rows P V J / Ñ H Y / Q T L, and the typed note "Clave para traducir toda mi correspondencia
   con D. Pancho mientras estuve en El Paso." (D. Pancho = Francisco I. Madero). Transcribed here as
   `key_card_1557-1.tsv`; it equals the table in the comment cell for cell. Scans 6 and 15 were fetched, not compared.
2. **Against key.tsv** (own script): all 67 bigrams of key.tsv that the card covers agree, 0 disagree: the 54 values of
   the 1395.1 table and the 13 values rebuilt from row structure or context (je, tx, hk, vz = row; jw, ho/yo/ño, yu/ñu
   = context; lz, jx, ti = single). Not on the card: bk (p by context; on the card p is pk/vk/jk) and the three typo
   readings hb, uo, js. The card has 14 bigrams not in key.tsv (pw, pz, px, pa, vw, vx, ñw, ñk, hw, hu, qz, qi, tz, li).
   The comment's claim that seven other tables of 1557.1 agree on 0-2 of the same bigrams was not checked here; with
   67 of 67 agreeing on a 27-cell card the identification does not rest on it.
3. **Strict recount** (README read bar, cipher words, own script over decryption.txt with card and table values as the
   period key; same witness rule as before): 21 unmarked words that needed a value outside the 1395.1 table become sure
   (ORIGINAL, AMENAZA, KNOX, DIAZ, MIL twice, FUERZAS, LOS, LE three times, BATALLA, SUBALTERNOS, BENEVOLENCIA,
   ADVERTIRLE, AL, EXPEDICION twice, ORGANIZANDO, PALOMAS, BLANCO), and three words marked `[?...]` for context values
   now decode letter for letter from the card: HIZO (run 13), MAYOR (run 47, `ma y o r`, the r typed apart) and EXIGE
   (run 43, spelled `exije`). No emended word decodes without its emendation under the card's 14 new bigrams.
   **91 of 114 cipher words = 79.8%** (58.8% before). Class unchanged: read in part.
4. **Credit.** The reading and the key rebuild are SeldomPhooey's, made without the card; the card confirms 13 values
   that rested on structure or context. Pointer to the card: Brice Dudout. Dudout's offered card JSON and comparison
   script were not needed (the card is transcribed here from the image).

## Two more letters in this key (2 January 2027)

- [gonzalezgarza_30mar1911_beling/](gonzalezgarza_30mar1911_beling/NOTES.md): González Garza to Madero, 30 March 1911, CMXV.15.1440.1, page 3: read, 10 of 12 cipher words exact with the period card.
- [olliphant_8mar1911_beling/](olliphant_8mar1911_beling/NOTES.md): the same to the same, 8 March 1911, known from print only: decoded, not read, 0 of 6.

Not in the counts of the main letter. The carbon of the first has two typing slips in 74 pairs, so the sender's own typing can be the cause of slips like those supposed above. By Andrew Beling, with AI agents.

## Remaining gaps

One line per open piece, with its blocker type.

- 22 cipher words resting on emendations, on one value not on the key card or on the later typing - blocker:
  not-attempted; 14 marked `[?...]` (DECLARACIÓN, PELIGROSA, COLONOS, MÉXICO, ATACAR, AMERICANOS, NUESTROS, DISCIPLINA
  (bk = p, not on the card), RIGUROSO, PELIGRO, MÁS, OPERACIONES, OBEDIENCIA, JUNTARA), 7 other emended words (CARTA,
  CRISTI twice, NIPONES twice, COMPLACENCIAS, CAMPO) and MILITAR (sure in typing A only; B and the BNM copy give
  `militae`). The 21 words that needed row or context values and HIZO, MAYOR, EXIGE are read from the period key card
  since 14 Nov 2026. Workable: further "clave de Dallas" letters (CEHM CMXV catalogue, the 1795.1 list of
  decipherments) would test the typing-slip emendations.
- REMESA MAU[...] - blocker: illegible; the run ends after three letters (leyxhe = m a u), with nothing further on either
  typing, per the contributor.
- Narváez 2019 and González Garza 1936, not read for a prior decode - blocker: needs-physical-access.

## Escalation

- [x] siblings: CMXV.14.1395.1 (same key, the key source) opened; 1352.1 and 1383.1-2 opened, both in other systems; a
  catalogue-wide search for "Clave: la de Dallas" not yet done here; the contributor is searching for further letters
  in the key (issue #520, 13 Nov 2026)
- [x] clear-pages: the letter's clear text and the clear parallels 1351.1 and 1383.1-2 (pencil decode) checked; none is
  a decipherment of these runs
- [x] known-keys: the other Maderista keys of this repository (Clave G.A., grille, swaps, shifts) differ in form; the
  key card CMXV.16.1557.1 scan 4 ("P.", for the correspondence with Madero from El Paso) is the clave de Dallas: 67 of
  67 shared bigrams agree (issue #520, Dudout's pointer, checked here 14 Nov 2026)
- [ ] print: Fabela vols. 5-9 searched by the contributor (HathiTrust full text); Narváez 2019 and González Garza 1936 not seen
- [x] key-rebuild: 17 values added from row structure and context; 13 of them confirmed by the period card (bk and the
  three typo readings are not on it)
- [ ] retry: the 22 emended or bk words not retried, waiting on further letters in the key (the card's 14 new bigrams resolve none of them)

## Two more messages in this key, 30 December 2026 (issue #5407, Tarruck Wheeler)

[Transcription in pairs](wheeler_2026-12/transcription.txt) · [words](wheeler_2026-12/words.tsv) · [output](wheeler_2026-12/decryption.txt) · [reading](wheeler_2026-12/reading.md) · [English](wheeler_2026-12/translation.md)

| message | cipher words | exact | class |
|---|---|---|---|
| Madero to his wife Sara Pérez, 15 December 1910 (catalogue 7281), A.F.I.M. SH. 429338/45, known in print only | 4 | 0 | decoded, not read |
| José Garibaldi to Madero, Madera to Bustillos, 5 April 1911, [BNM Ms.M/79](https://repositorio.unam.mx/contenidos/910) | 21 | 10 | decoded, not read |

Tarruck Wheeler, with Claude, tried the period card (scan 4 of CMXV.16.1557.1) on both. By letters it fits: 21 of 27 and 105 of 120 by the contributor's
count, where the best of 20,000 and of 4,000 shuffled cards gets 14 and 42. By whole words both stay under 60%, because of slips in the print, the
sheet or the sender's work. The sense is still plain: Madero wants to go to *Ojinaga*, and the word he could not decipher is a name, *Casimiro Montalvo, Mier*.
Garibaldi will wait at the place named and wants *Creighton* sent out to stop the trains towards Juárez.

Three signs of Garibaldi's sheet are doubtful in a way that matters: *hilor* or *hilov*, *jtwto* or *itwto*, *qkvcya* or *qkveya*. With the second form of each,
three more words are exact and the share is 13 of 21 (62%). The last sign of *hilor* does look like the clerk's v. The lower number is kept.

Earlier work on the letter of 15 December: the editor, R. R. Narváez, suggested Ojinaga with a question mark; minimumnz, with OpenAI Codex, backed it from other
letters (issue #1678). The card was pointed out by Brice Dudout, and the key first rebuilt by SeldomPhooey (issue #520).
The pair `li` = y is on the card and not in `key.tsv`; Garibaldi's sheet has it twice.

These messages do not change the count of the main letter. They do show the typing and copying slips that its 22 open words suppose. The review compared both
printed passages and both leaves (500-px scan) with the transcription, by an AI agent. No person has checked them.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [José Garibaldi, Madera, to Francisco I. Madero, Bustillos, 5 April 1911](https://www.ww1ciphers.com/m/15730). 95% of the words of his text stand without brackets. Our own key on our own transcription gives 48% letter for letter. State kept: no more sure words than ours.

## Catalogue 7281 (2 January 2027)

The letter of 15 December 1910 (catalogue 7281), listed above as decoded, not read, is recorded as read on The WWI Cipher Repository (https://www.ww1ciphers.com/m/7147) by Tarruck Wheeler, and independently by George Lasry, in December 2026 with the card of the "clave de Dallas"; minimumnz identified the letter (R0012). The catalogue entry is closed on that record. The reading itself was not in the list and was not checked here.

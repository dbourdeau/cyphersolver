# pesqueira1920: the MASTUERZO telegrams of Roberto V. Pesqueira, Obregón and Torreblanca, November 1920

Status: read with the known key (MASTUERZO, key sheet in the same file). Andrew Beling, with AI agents, 27 Dec 2026. Thirteen cipher passages, 1,884 groups (9,418 letters), 10 to 23 November 1920. Of 1,743 words of the reading, 1,543 (88.5%) are exactly the key's output (u/v and i/j folded, as docs/_replay.py does); the other 200 hold a letter garbled, lost or added in sending and are marked [ ] in reading.md. 187 of those are given by the copies made in 1920, which survive in the same files (3 of them as a full stop where the cipher has PUNTO); 13 are mended from the cipher alone, where the 1920 copy has a different word or none (listed below), and are counted as holes: 1,730 of 1,743 words read (99.3%). From the image alone: 1,726 of 1,743 (99.0%), leaving out four words that rest on an overstruck or faint letter (listed under Transcription doubts). [marked.tsv](marked.tsv) lists all 200 marked words with the key's output, the word of the 1920 copy and its page; [plain1920.txt](plain1920.txt) is our transcription of the 1920 copies. docs/_replay.py prints 1,553 exact and 190 marked: it does not count against a word the extra letters of the key's output that the reading passes over beside a mark (10 words: está, dichos, dada, con, a, presente, ocupan, podrá, este, propaganda; for example PREESENTE for *presente*). Every message was deciphered or enciphered by hand in 1920: the copies are the 1920 decipherments and worksheets, and this folder adds the cipher text, the checked key and a reading from the cipher. No person has checked the images, the reading or the table.

[Reading](reading.md) · [marked words](marked.tsv) · [1920 copies as text](plain1920.txt) · [English](translation.md) · [output of the key](decryption.txt) · [key](key.txt) · [groups](transcription.txt) · [decoder](decode.py)

## How the pages were seen

An AI agent (Claude Opus 5.6) opened El Colegio de México's public repository in Andrew Beling's own Chrome browser, with his permission, on 26-27 Dec 2026: one page at a time, at least 8 seconds apart, no script, and downloaded the two PDFs with the pages' own Descargar buttons. This repository decided on 23 Dec 2026 that El Colegio stays closed to scripts and agents (`research/hunt_2026-12-23/mexico/README.md`); these files were reached by an agent browsing in that way, and the maintainers may weigh that. The site footer gives the licence as Creative Commons BY-NC-ND 4.0; this folder holds no image, only links.

- MX CM_FCE_0011_2654_2_3 (Fondo Fernando Torreblanca): https://repositorio.colmex.mx/concern/archival_documents/xs55mf44k
- MX CM_FCE_0011_2654_3_3: https://repositorio.colmex.mx/concern/archival_documents/4f16c521n

## The documents

Each message is listed with its form and the copy made at the time (PDF pages). Three pages in these files are later typed transcriptions by the archive (white paper, modern typeface, initials BMO/hsb): 2_3 p. 45 (C) and 3_3 pp. 31 (H2, H3) and 52 (K). They are not used here; the 1920 copies of those messages are the senders' worksheets.

| id | date, sender, receiver | cipher form | plain copy |
|---|---|---|---|
| A | 10 Nov, Pesqueira, New York, to Obregón | 2_3 p. 20 (sender's confirmation); telegraph form no. 860 pp. 21-23; repeat no. 397 of 12 Nov pp. 25-27 | 2_3 pp. 20, 28 |
| B | 12 Nov, Pesqueira, New York, to Obregón | 2_3 p. 31 (sender's confirmation); form no. 555 pp. 33-35 | 2_3 pp. 31, 36 |
| C | 17 Nov, Torreblanca, Mexico City, to Pesqueira, Washington | 2_3 pp. 41-42 | 2_3 pp. 43-44 (sender's worksheet) |
| D | 17 Nov, no. 543, Pesqueira, Washington, to Obregón | 3_3 pp. 1-6 | 3_3 pp. 7-8 |
| E | 17 Nov, no. 184B, Pesqueira to Obregón | 3_3 pp. 9-11 | 3_3 p. 12 |
| F | 18 Nov, no. 849, Pesqueira to Obregón | 3_3 pp. 14-18 | 3_3 p. 19 |
| G | 19 Nov, no. 909, Pesqueira to Torreblanca | 3_3 p. 24 | 3_3 p. 25 |
| H1 | [19 Nov], Obregón to Pesqueira | 3_3 p. 26 | 3_3 pp. 27 (worksheet), 28 |
| H2, H3 | 20 Nov, Obregón to Pesqueira | 3_3 p. 29 | 3_3 p. 30 (sender's worksheet) |
| I | 22 Nov, no. 10-K, Pesqueira, New York, to Torreblanca | 3_3 pp. 32-35 | 3_3 p. 36 |
| J | 22 Nov, no. 593K (497 words), Pesqueira, New York, to Obregón | 3_3 pp. 38-47 | 3_3 pp. 48-49 |
| K | 23 Nov, Torreblanca (for Obregón) to Pesqueira, New York | 3_3 p. 50 | 3_3 p. 51 (sender's worksheet) |

The received forms are those of the Compañía Telegráfica Mexicana (via Galveston), stamped in Mexico City; H and K are Obregón's carbon copies, with clear words and cipher groups mixed.

## How the cipher works

A columnar transposition. The key word MASTUERZO is numbered 3 1 6 7 8 2 5 9 4 on the key sheet (2_3 p. 32). The clear text is written in rows of nine under the key word, in blocks of five rows (45 letters), the last block padded with X; each column, five letters, is sent as one group, in the order of the figures. So each run of nine groups is one block. Obregón's telegrams H1-H3 and K put short pieces of cipher into otherwise clear telegrams and fill the groups with X. Torreblanca's message of 23 Nov ends with the block padded with X as usual. The short last block of 184B (E) is written in four columns only.

The key sheet's worked example is the whole of message B, so the sheet is a second plain copy of B; its covering note is signed "Joaquín" and proposes the names "Cuadrícula", "Berry" and "RATBERRY". The key sheet and the plain copies show that the key was used by both sides. An earlier key of October 1920, eight columns numbered 2 3 4 7 1 8 6 5, is on 2_3 pp. 10-11; it is not used in these messages.

## What was done

1. All 1,884 groups copied from the forms by a Claude Opus 5.6 agent (transcription.txt). Three groups typed over on the forms (3_3 pp. 3, 15 and 34) are marked ~struck and skipped.
2. decode.py applies the key. Telegraph losses are corrected only where listed in decode.py: one group of B (12 Nov) is missing on the sender's confirmation and on the received form no. 555 (2_3 p. 33, where the 1920 decipherer's pencil numbers under that block run only 1 to 8), and is put back as a gap at block 5, column 5; blocks whose groups were split wrongly in sending (groups of 4 or 6 letters) are joined and cut again into nine equal columns when the length allows; the four-column last block of E.
3. reading.md was written from the key's output, with the plain copies of 1920 as the guide where letters were garbled; mkreading.py marks every word that differs from the key's output (u/v and i/j folded; until 27 Dec 2026 it did not fold them and so also bracketed four words the key gives exactly, PVNTO twice, EUITAR and QVE). docs/_replay.py: every difference marked.
4. The 1920 copies transcribed as text (plain1920.txt); mkmarked.py lines up every marked word with them and writes marked.tsv: key output, reading, 1920 word, page, and whether the copy gives the word (given) or not (hole).

## Where the cipher and the 1920 plain copy differ

The decipherers of 1920 made a few slips. The reading follows the cipher, and these 13 words are counted as holes because no 1920 copy gives them:

- J (593K): the plain copy has "Prensa hoy anuncia que lo que dijo Harding habíase obligado..."; the cipher reads *que LOBGE dijo que Harding*: "the press announces that Lodge said that Harding had pledged himself ...". The next sentence begins "Declaración Lodge".
- J: plain *derechos connacionales*; cipher *derechos HUS nacionales* (= sus nacionales). The H (group ANNHA, 3_3 p. 46) is typed over another letter, possibly S.
- J: plain *que se resuelva este asunto* (an *a* struck through after *resuelva*); cipher *que se REFIERNA este*. The group ENAC (3_3 p. 43) has four letters; with the lost letter put back the block reads *que se refiera a este asunto en forma categórica* exactly. One hole, *refiera*; the *a* is the key's output.
- D (543): plain *es motivo de desconfianza para México*; cipher *motivo de DONFIANZA* (= confianza, one letter): "grounds for confidence". The sentence that follows praises McAdoo.
- I (10-K): plain *con la entrega de la Nota del veintiocho*; cipher *DELANARTA* (= de la carta, one letter). J speaks of Pesqueira's letter of 28 October.
- I: plain *afectuosas. Es que yo pensé*; cipher *AFECTUOSAS SSNO QUE PENSE* (= sino que pensé).
- I: plain *deseaba ranudar relaciones*; cipher *DESEABA RNANUDARANSE* (= reanudáranse relaciones).
- F (849): plain *Parker quien a pesar*; cipher *PARKED QU A PESAR*. The group ERID (3_3 p. 14) has four letters; with the lost letter put back the block reads *Parker qu a pesar de ser*: the cipher has *qu* (read *que*), and the D of PARKED comes from the lost letter.
- D (543): plain *reanudar deuda exterior*; cipher *REAUUSTE DEUDA* (= reajuste deuda exterior, one letter).
- D: cipher *ECCNOMICAS* (= económicas); the plain copy has no such word (*las condiciones de los ferrocarriles*).
- I (10-K): the copy skips a phrase: *si Adolfo no encuentra mexicano rehusar reconocimiento*; the cipher reads *si Adolfo no encuentra APROPSADO ese DOCUORNTO quedará de parte del GOBSERNO mexicano rehusar reconocimiento* (= apropiado, documento, gobierno: "if Adolfo does not find that document suitable, it will be for the Mexican government to refuse recognition"). Three holes; the other words of the phrase are the key's output.

Other wording follows the cipher where the plain copy differs and the cipher is exact: D *deben de usarse* (plain *debe*), *etc.* in *rehabilitación etc. balanceando* (blank in the plain copy), *debido esta infame intriga* (plain *a esta*), *obstrucciónase todo, razón por la cual* (plain *toda razón por lo cual*), *lléguese alguna finalidad* (plain *a alguna*); E *es denigrante* (plain *sería*), *su discurso* (plain *sus discursos*); A *South Building* (plain p. 20 *Southern Building*; p. 28 has "South" by hand).

## What was happening

Pesqueira, Obregón's agent in the United States, was negotiating United States recognition of Mexico in the last weeks of the De la Huerta interim presidency, after Harding's election (2 Nov 1920) and before Obregón took office (1 Dec 1920). The telegrams name Edward L. Doheny and the oil companies, Senator Albert B. Fall and his committee on Mexico, the lawyer Parker ("licenciado Parker"; first name not established here), Joseph E. Davies, McAdoo's commission, Thomas Lamont and the International Committee of Bankers, Fernando Iglesias Calderón's mission, George Creel, King (a Republican lawyer, "Lic. King") and Senator Lodge. Pesqueira's letter of 28 October to the Secretary of State with the bases of a protocol, and Obregón's answer of 23 Nov refusing to buy recognition with a contract, are the core of the exchange. The historical frame is from general histories; this folder does not check it against a source.

## What was read at the time

Every message: the plain copies in the files are the 1920 decipherments, typed or written beside or after the forms, with worksheets for H1, H2-H3, K and C. Obregón complains on 11 Nov (2_3 p. 24) that only the first part of one message could be made out. Nothing of these telegrams was found published: this repository (gh search code for FCE_0011_2654 and MASTUERZO, 27 Dec 2026; pesqueira1916 and pesqueira1917 are other telegrams), its pull requests, and web searches.

## What was checked

All steps were run by Claude Opus 5.6 agents in Andrew Beling's session of 26-27 Dec 2026: the copy of the groups, the decoder, the reading, the translation and the count. docs/_replay.py reproduces the reading with every difference marked. Independent check (27 Dec 2026), by a Claude Opus 5.6 agent that built none of this: it copied five stretches of the forms blind before opening transcription.txt (one disagreement, GCAIB, corrected); confirmed the key on the key sheet image; checked on the images the cipher letters and the 1920 plain copy for each word where the reading follows the cipher; and checked about 45 other marked words against the plain copies. It found four words in message D where the reading had taken the plain copy's wording against the cipher (reajuste, económicas, todo, la) and an added *a*; all corrected, and every marked word of D then rechecked. The other marked words of A, B, C, E, G, H and K were checked against the plain copies by the building agent only.

Review round of 27 Dec 2026 (pull request #4423): a Claude Opus 5.5 agent transcribed the 1920 copies (plain1920.txt), built marked.tsv and recounted the marked words by the rule that a word comes from the key only when the key's output gives it exactly. A second Claude Opus 5.5 agent, which had not seen plain1920.txt or marked.tsv, read 51 of the marked places on the page images blind (all 13 holes, the full stops, the copy's spelling slips and 30 others drawn at random): it agreed with every 1920 word and found two page numbers wrong in the table (3_3 p. 49, not p. 48), now corrected; it also confirmed that 2_3 p. 45 and 3_3 p. 52 are modern transcriptions and that the copy of I skips *apropiado ese documento quedará de parte del gobierno*. The other 149 rows of marked.tsv rest on the building agent's transcription. No person has checked the images.

## Transcription doubts

- ANNHA, 4th letter, typed over another letter (3_3 p. 46, *sus*) - read: H; checked: image, decode, transcription (1920 copy has *connacionales*); the word is one of the 13 holes.
- NSNES, 2nd letter, faint (3_3 p. 46, *país*) - read: S; checked: image, decode, transcription (1920 copy); not counted image-only.
- UENIN, 4th letter, typed over (3_3 p. 43, *si*) - read: I; checked: image, decode, transcription (1920 copy); not counted image-only.
- IRMNA, 3rd letter, typed over (3_3 p. 43, *francamente*) - read: M; checked: image, decode, transcription (1920 copy); not counted image-only.
- INLLS, 4th letter, typed over (3_3 p. 2, *la*) - read: L; checked: image, decode, transcription (1920 copy); not counted image-only.

The forms are typed and mostly clean. Five letters are typed over another letter or faint, and each falls in a word the sentence fixes: 3_3 p. 46 ANNHA, 4th letter (*sus*, already a hole); p. 46 NSNES, 2nd letter, faint (*país*); p. 43 UENIN, 4th letter (*si*) and IRMNA, 3rd letter (*francamente*); p. 2 INLLS, 4th letter (*la*). The count from the image alone leaves out the last four words. A garbled letter in the key's output may be a slip of the 1920 telegraph or a slip in our copy; either way the word is marked, and the 187 marked words given by the 1920 copies are read whichever it is. The independent check found one slip of ours (GCAIB copied as CCAIB, 3_3 p. 38), now corrected. The three struck groups are not legible and are not needed (the blocks read without them).

## Remaining gaps

- **The 13 words mended from the cipher alone** (listed above) - blocker: needs-physical-access; the original sending forms in New York and Washington would show whether each slip is the telegraph's. The sense is fixed by the cipher's letters in each case.
- **The lost group of B (12 Nov)** - blocker: needs-physical-access; missing on both surviving copies (the 1920 decipherer counted 8 groups in that block); only the New York sending form could hold it; the plain copy gives the five words it touches, so they are read.
- **What Pesqueira meant by "el alacranero que me encomendaron" (F)** - blocker: needs-physical-access; not a reading question; the rest of the Torreblanca papers (about 455 files, closed to agents) may say.

## Open avenues

- The earlier key of October 1920 (eight columns, 2 3 4 7 1 8 6 5; 2_3 pp. 10-11) may have traffic of its own in other files of the Torreblanca papers. Not part of these thirteen messages and not searched here.

## Escalation

- [x] siblings: the earlier part of the same file (2_3 pp. 1-45) and its other key (October 1920) looked at; 0011_2654_1_3 not opened.
- [x] clear-pages: plain copies of all thirteen messages found and compared.
- [x] known-keys: the key sheet of the same file (2_3 p. 32) used; no other key needed.
- [x] print: this repository and web searches: nothing on these telegrams.
- [x] key-rebuild: not needed: the key sheet reads every block.
- [x] retry: the two struck groups and the doubtful places looked at again on the page images.

# DECODE R10176 (ACA Sástago 193, lío B, nº 79/71): working notes from issue #2460

Contributor: Feng-Yi (Hamilton) Wang (Taiwan). The work was done with an AI coding agent (Antigravity) under the contributor's direction.

## What is here

- `decode_10176_v1_blind.txt`: the Pass 1 transcription (55 cipher lines, 1,809 cipher tokens, 45 cipher labels; 56 file lines, 1,818 whitespace tokens, 46 distinct strings including the `*` sentinel used once as a page-break line at line 41 between P1 and P2 and 8 times inline for unenciphered nomenclator/plaintext slots), unedited, made from DECODE's images before Parisi (2004) was found. `Crack10176.cs` (line 63) treats `*` as an n-gram boundary (`seq[i] = -1`, rendered as the 9 `|` separators in `annealing_10176_v1_blind.log`) and excludes it from `N=1809` and `S=45`.
- `annealing_10176_v1_blind.log`: the simulated-annealing run on Pass 1 (`Crack10176.cs`, models from `build_esp_lm.py`).
- `decode_10176_key_v1.txt`: the key sent to DECODE. The annealing left eight rare labels wrong (the log shows them); they were set by context afterwards: `O-`=F, `E`=B, `A^`=Z, `+`=X, `R#`=G, `m`=G, `n`=G, `P2`=C.
- `relabel_proposals_v2.tsv`, `decode_10176_v2_proposed.txt`, `decode_10176_key_v2.txt`, `decode_10176_paired_v2.txt`: Pass 1 with 106 relabels proposed from the decrypted reading (see below), and the unedited decryption under the v2 key.

## How the v2 relabels were made

Pass 1 gave one label to signs that the reading shows must stand for different letters. Where the decrypted text needs M, P, Q or D but Pass 1 has `4` (L), `g` (A) or `q` (A), the sign was relabelled: `M1` (M, 30), `9` (P, 28), `9b` (P, 11), `Z2` (Q, 23), `gD` (D, 14). The last sign of P2 L15 was changed from `F2` to `F3` (Y, *al Rey*).

These relabels come from the reading, and the reading was made knowing Parisi (2004). They have not been checked sign by sign against the images, so each one stays a doubt below. Because the labels were grouped by the letter the reading wants, an annealing run on v2 recovering M, P, Q and D for them would be circular, so no v2 run is given as evidence.

The v2 decryption still has many local non-words (for example `ESARITO` for *escrito* in P1 L01, `ENXAAXIDA` for *embaxada* in P1 L04). Those places point to further transcription or key errors that need the images.

## Transcription doubts

- g -> 9 (P1 L01, token 3) - read: P in `DES[P]UESDEE`; checked: decode only; image not yet checked
- g -> gD (P1 L01, token 7) - read: D in `ESPUES[D]EESARI`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L01, token 18) - read: Q in `RITOLO[Q]UEPORL`; checked: decode only; image not yet checked
- g -> 9 (P1 L01, token 21) - read: P in `OLOQUE[P]ORLASO`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L02, token 15) - read: M in `ONANOS[M]OSEDEC`; checked: decode only; image not yet checked
- g -> gD (P1 L02, token 19) - read: D in `OSMOSE[D]ECLARI`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L02, token 30) - read: M in `RIUSED[M]AESTRE`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L03, token 5) - read: M in `ARTLE[M]OYNEEN`; checked: decode only; image not yet checked
- g -> gD (P1 L03, token 21) - read: D in `ADORES[D]E[be]LAOS`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L03, token 28) - read: Q in `E[be]LAOS[Q]UALAES`; checked: decode only; image not yet checked
- g -> 9 (P1 L04, token 0) - read: P in `[P]ONDIEN`; checked: decode only; image not yet checked
- g -> gD (P1 L04, token 3) - read: D in `PON[D]IENDOA`; checked: decode only; image not yet checked
- g -> 9 (P1 L04, token 21) - read: P in `AAXIDA[P]OSTRER`; checked: decode only; image not yet checked
- q -> 9b (P1 L05, token 4) - read: P in `OSA[be][P]IDIEND`; checked: decode only; image not yet checked
- g -> 9 (P1 L05, token 14) - read: P in `ENDOLE[P]AZOTRE`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L06, token 6) - read: Q in `XIERON[Q]UELATR`; checked: decode only; image not yet checked
- q -> Z2 (P1 L06, token 24) - read: Q in `ENERAL[Q]UENOSO`; checked: decode only; image not yet checked
- g -> gD (P1 L07, token 1) - read: D in `S[D]EMANDA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L07, token 3) - read: M in `SDE[M]ANDACA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L07, token 10) - read: M in `ANDACA[M]OUNOHA`; checked: decode only; image not yet checked
- g -> 9 (P1 L07, token 20) - read: P in `OHAUDA[P]ORGUEA`; checked: decode only; image not yet checked
- 4 -> 9 (P1 L07, token 33) - read: P in `AZERLA[P]O`; checked: decode only; image not yet checked
- g -> 9 (P1 L08, token 13) - read: P in `ETIENE[P]ORFIIO`; checked: decode only; image not yet checked
- g -> gD (P1 L08, token 23) - read: D in `IIOOBE[D]IENTEO`; checked: decode only; image not yet checked
- 4 -> 9 (P1 L10, token 4) - read: P in `IENE[P]ORAMIG`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L10, token 8) - read: M in `NEPORA[M]IGODEL`; checked: decode only; image not yet checked
- q -> 9b (P1 L11, token 21) - read: P in `SELAES[P]ERADEF`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L12, token 28) - read: Q in `ICON[bur]Y[Q]UELO`; checked: decode only; image not yet checked
- g -> 9 (P1 L13, token 6) - read: P in `UTIENE[P]ORAMLG`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L13, token 10) - read: M in `NEPORA[M]LGOUYQ`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L13, token 16) - read: Q in `MLGOUY[Q]UENOQU`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L14, token 6) - read: M in `SUSENE[M]IGOSAL`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L14, token 15) - read: Q in `OSALOU[Q]UETIEN`; checked: decode only; image not yet checked
- g -> 9 (P1 L14, token 23) - read: P in `ETIENE[P]ORAMIG`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L14, token 27) - read: M in `NEPORA[M]IGO`; checked: decode only; image not yet checked
- g -> 9 (P1 L15, token 5) - read: P in `UIGUE[P]OREUTO`; checked: decode only; image not yet checked
- g -> gD (P1 L15, token 16) - read: D in `TONOHA[D]EAUENT`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L16, token 7) - read: Q in `INOCON[Q]UIENTI`; checked: decode only; image not yet checked
- g -> 9 (P1 L17, token 17) - read: P in `ROSEES[P]ONDIMO`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L17, token 22) - read: M in `SPONDI[M]OUQUEN`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L17, token 31) - read: M in `QUENOS[M]A`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L18, token 9) - read: M in `ILLAUA[M]OSDELA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L19, token 9) - read: M in `OHAZIA[M]OSLAGU`; checked: decode only; image not yet checked
- g -> 9 (P1 L19, token 19) - read: P in `AGUERA[P]OEINTE`; checked: decode only; image not yet checked
- q -> 9b (P1 L20, token 5) - read: P in `OSINO[P]ORLAAU`; checked: decode only; image not yet checked
- q -> 9b (P1 L20, token 18) - read: P in `GLEUIY[P]ORGUEE`; checked: decode only; image not yet checked
- g -> 9 (P1 L21, token 26) - read: P in `ADOSDE[P]ENSARE`; checked: decode only; image not yet checked
- q -> 9b (P1 L22, token 23) - read: P in `SOTROS[P]ARAQCE`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L22, token 27) - read: Q in `OSPARA[Q]CESOCO`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L23, token 5) - read: M in `ORDEA[M]IUOSGC`; checked: decode only; image not yet checked
- g -> 9 (P1 L24, token 6) - read: P in `AULAES[P]UDIESE`; checked: decode only; image not yet checked
- g -> gD (P1 L24, token 8) - read: D in `LAESPU[D]IESEHA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L25, token 8) - read: M in `OHAUIA[M]OSDESA`; checked: decode only; image not yet checked
- g -> gD (P1 L25, token 11) - read: D in `UIAMOS[D]ESAZER`; checked: decode only; image not yet checked
- q -> 9b (P1 L25, token 18) - read: P in `ESAZER[P]OECOUA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L25, token 28) - read: M in `OUADEL[M]UNDONI`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L26, token 4) - read: M in `AUIA[M]OSDEHA`; checked: decode only; image not yet checked
- g -> 9 (P1 L26, token 14) - read: P in `EHAZER[P]AZNITR`; checked: decode only; image not yet checked
- g -> gD (P1 L29, token 5) - read: D in `ERAAN[D]OIEDUR`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L29, token 25) - read: Q in `REGUAU[Q]CEPORI`; checked: decode only; image not yet checked
- q -> 9b (P1 L29, token 28) - read: P in `UAUQCE[P]ORI`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L30, token 1) - read: M in `A[M]OSINCL`; checked: decode only; image not yet checked
- g -> 9 (P1 L31, token 1) - read: P in `S[P]ORNCES`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L31, token 26) - read: M in `AOOSDE[M]ANERAQ`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L31, token 32) - read: Q in `MANERA[Q]`; checked: decode only; image not yet checked
- q -> 9b (P1 L32, token 26) - read: P in `EGUAXI[P]RAX`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L33, token 16) - read: M in `ESDEXI[M]OSCOUO`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L33, token 28) - read: M in `OHAUIA[M]OSDEN`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L35, token 25) - read: Q in `XIERON[Q]UESIUQ`; checked: decode only; image not yet checked
- q -> Z2 (P1 L35, token 31) - read: Q in `QUESIU[Q]`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L37, token 16) - read: M in `AALAOU[M]ASDELL`; checked: decode only; image not yet checked
- 4 -> Z2 (P1 L37, token 32) - read: Q in `UIENDO[Q]U`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L38, token 19) - read: M in `EHAUIA[M]OUDEMA`; checked: decode only; image not yet checked
- 4 -> M1 (P1 L38, token 24) - read: M in `AMOUDE[M]ANDADO`; checked: decode only; image not yet checked
- g -> gD (P1 L38, token 27) - read: D in `UDEMAN[D]ADOUQ`; checked: decode only; image not yet checked
- q -> Z2 (P1 L38, token 32) - read: Q in `NDADOU[Q]`; checked: decode only; image not yet checked
- q -> 9b (P2 L01, token 14) - read: P in `ASEOES[P]ECIALA`; checked: decode only; image not yet checked
- g -> 9 (P2 L01, token 28) - read: P in `ORAQUE[P]IZEQUE`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L01, token 35) - read: Q in `IZEQUE[Q]U`; checked: decode only; image not yet checked
- g -> 9 (P2 L02, token 32) - read: P in `SOTROS[P]E`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L03, token 3) - read: M in `DCA[M]OSYUIE`; checked: decode only; image not yet checked
- g -> gD (P2 L03, token 19) - read: D in `IENATO[D]OSLAOS`; checked: decode only; image not yet checked
- q -> 9b (P2 L04, token 2) - read: P in `AL[P]IDIENC`; checked: decode only; image not yet checked
- g -> 9 (P2 L04, token 19) - read: P in `LNONOS[P]ARECEQ`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L04, token 25) - read: Q in `PARECE[Q]UEHAYA`; checked: decode only; image not yet checked
- g -> 9 (P2 L05, token 5) - read: P in `RAZON[P]ARADES`; checked: decode only; image not yet checked
- g -> 9 (P2 L05, token 21) - read: P in `ARLAAC[P]ORESTO`; checked: decode only; image not yet checked
- g -> 9 (P2 L05, token 31) - read: P in `STODES[P]UE`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L06, token 24) - read: M in `ACORDI[M]OSPARA`; checked: decode only; image not yet checked
- g -> 9 (P2 L06, token 27) - read: P in `RDIMOS[P]ARALLE`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L07, token 29) - read: Q in `RNAODU[Q]U`; checked: decode only; image not yet checked
- g -> gD (P2 L08, token 7) - read: D in `CONLOS[D]ICHOSA`; checked: decode only; image not yet checked
- g -> 9 (P2 L08, token 33) - read: P in `ANBIEO[P]OR`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L09, token 0) - read: Q in `[Q]UEENOE`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L09, token 12) - read: M in `ENGUOA[M]ANERAC`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L10, token 28) - read: Q in `SIAERY[Q]`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L11, token 9) - read: M in `AEHARE[M]OSSABE`; checked: decode only; image not yet checked
- g -> 9 (P2 L11, token 27) - read: P in `ELERES[P]ONDIE`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L12, token 4) - read: M in `REOY[M]ANDAMO`; checked: decode only; image not yet checked
- 4 -> M1 (P2 L12, token 9) - read: M in `YMANDA[M]OSIAER`; checked: decode only; image not yet checked
- g -> gD (P2 L12, token 19) - read: D in `AERNAO[D]UQUEQU`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L12, token 24) - read: Q in `ODUQUE[Q]UESIPU`; checked: decode only; image not yet checked
- g -> 9 (P2 L12, token 29) - read: P in `EQUESI[P]U`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L13, token 20) - read: Q in `NLUGAR[Q]UEOSFI`; checked: decode only; image not yet checked
- q -> 9b (P2 L14, token 21) - read: P in `LAHAZE[P]ARAQUE`; checked: decode only; image not yet checked
- 4 -> Z2 (P2 L14, token 25) - read: Q in `ZEPARA[Q]UELOD`; checked: decode only; image not yet checked
- F2 -> F3 (P2 L15, token 9) - read: Y in `YSALRE[Y]`; checked: decode only; image not yet checked

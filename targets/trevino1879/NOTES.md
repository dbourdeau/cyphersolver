# trevino1879: General Gerónimo Treviño, Monterrey, to the Minister of War, corrected telegram of 11 June 1879, with four sibling telegrams in the same key: key recovered, read in part

Status: read in part

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9924 (catalogue 11502); siblings in exp. 9925, 11652 and 11665. The scans are linked, not copied.

**Key recovered, read in part.** 96 of 101 cipher words are sure (95.0 %) over five telegrams; the target itself reads 13 of 16 (81 %). The key found by machine on the target alone (22 Dec 2026) decodes four other Treviño telegrams of 1879 into the Ministry's decipherments of the time, which were found beside them in the escalation pass of this project on 24-25 Dec 2026. Every remaining hole is blocked from outside (Remaining gaps).

| Text | Groups | Cipher words | Sure | Not sure | Reading |
|---|---|---|---|---|---|
| t1 Corrected telegram, 11 June 1879, exp. 9924 p. 107 (the target) | 72 | 16 | 13 | 3 | [reading](texts/t1_reading.md), [English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9924.pdf#page=107) |
| t2 17 April 1879, exp. 9925 pp. 15-16 (decipherment of the time p. 17) | 207 | 48 | 46 | 2 | [reading](texts/t2_reading.md), [English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=15) |
| t3 16 May 1879, exp. 11652 p. 33 (p. 35) | 108 | 21 | 21 | 0 | [reading](texts/t3_reading.md), [English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11652.pdf#page=33) |
| t4 24 January 1879, exp. 11652 p. 9 (p. 10) | 35 | 8 | 8 | 0 | [reading](texts/t4_reading.md), [English](texts/t4_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11652.pdf#page=9) |
| t5 Chihuahua, 26 October 1879, relayed by J. M. Flores, exp. 11665 p. 150 (p. 153) | 40 | 8 | 8 | 0 | [reading](texts/t5_reading.md), [English](texts/t5_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=150) |
| **Total** | 462 | 101 | 96 | 5 | |

Counted by the README word rule (recount of 24 Dec 2026): every word inside the cipher stretches counts; a word is *sure* when every letter comes from the key as written, or, in the siblings, when a letter the key does not give (a slip, a hidden digit, a number missing from the key) is settled by the decipherment of the time on the facing page (marked [x] in the readings, as in canales1879). A word restored by sense alone, or a group that makes no word, is a hole. Groups counted by script from the transcriptions (bracketed clear text left out). The decipherments of the time are transcribed in texts/t2-t5_contemporary.txt.

## Key
Same model as our pull request #3059 (mierteran1879, also of 1879): three alphabetical rows and the same order of the units; the rows of the tens differ.

Units 2, 8, 3, 9, 1, 5, 7, 0, 6, 4 stand for a to j when the tens figure is 1, 3 or 8, for k, l, ll, m, n, ñ, o, p, q, r when it is 2, 4 or 7, and for s, t, u, v, x, y, z when it is 5 or 9. The tens figure 6 does not occur in the target; in the siblings 62 s, 63 u and 68 t follow the s-z row. These three were added to [key.tsv](key.tsv) on 25 Dec 2026 from the decipherments of the time, after the held-out freeze of v2: no held-out test covers them. The key as found on 22 Dec 2026 is kept unchanged in verification/key_frozen.tsv. SHA256SUMS records the files as submitted on 22 Dec 2026 and is not updated.

Found by machine on the first 59 groups: annealing over a table of three alphabetical rows (order of the units, row of each tens figure), scored with Spanish five-letter sequences. The order of the units is the one of the Mier y Terán key of the same year (pull request #3059); only the rows of the tens differ. That was noticed after the search, not used in it.

## Test of 22 Dec 2026 (on the target)
| Held-out passage | |
|---|---|
| Groups (in the key) | 13 (13) |
| Score with the frozen key | -3.953 |
| Best of 2000 shuffled keys | -3.344 |
| Shuffled keys at or above | 5 |
| Words read strictly | 2 of 3 (bar 60 %) |

**The test failed**: 5 of the 2000 shuffled keys score higher. The passage has only 13 groups, too few for this test. Details in [verification/README.md](verification/README.md).

## Held-out test v2 (frozen 25 Dec 2026, not yet measured)
Frozen with tools/holdout/ in commit 35d7a6d8947: verification/PROTOCOL_v2.json, MANIFEST_v2.sha256 (frozen 2026-12-25T04:01:49Z), holdout_v2.txt (the 315 groups of t2 and t3) and reference_v2.txt (the clerk's decipherments over the cipher stretches). Key: key_frozen.tsv of 22 Dec. Metric char, threshold 0.85, margin 0.30, 200 controls. The protocol discloses that the transcriber knew the key and had partly decoded p. 15 before the freeze. The RFC 3161 stamp was refused (freetsa.org is not allowed by this session's network) and the commit is not pushed from here, so measure.py has not run: the order rests on a push of 35d7a6d8947 before `python tools/holdout/measure.py targets/trevino1879/verification/PROTOCOL_v2.json`. t4 and t5 were transcribed after the freeze and are not in the test.

## A second solution
Bernardo Montalvo (0xmontalvo, issue #3264, 22 Dec 2026) found the table separately and reads the same text. The units and the rows of the tens 1, 2, 3, 4, 7, 8 and 9 are the same. Montalvo puts the tens figure 5 in the row a to j; we have it in the row s to z. Only 53 and 59 decide it: our row gives the u of *ninguno* and the v of *va*, the other gives *ningcno* and *da*. 71 of 72 groups agree; the tenth is 36 on the scan, not 56. This supports the key, but it is not a held-out test, and the failed test stands. The siblings settle the tens 5: 52 s, 53 u, 58 t and 59 v all read in the s-z row against the decipherments of the time (t2, t3). The scan has *dé* with its accent before *U.*

## Context
*Gral Ord* fits General E. O. C. Ord, who commanded the Department of Texas in 1879. The telegram does not give his first names.

## Limits
- No person has checked the transcriptions or the readings. The readers are models of this project; the readings of t2-t5 were made in the same session as their transcriptions.
- The end of the telegram was read with the machine-made table before the key file was frozen.
- *insertó* could also be *inserta*.

## Prior work
None found on 22 Dec 2026: catalogue 11502 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same; it shares the order of the units with #3059. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.


## Siblings (escalation pass of this project, 24-25 Dec 2026)
- Exp. 9925 pp. 15-16: Treviño, Monterrey, 17 April 1879, received 19 April; decipherment of the time on p. 17. A band of rebels in Durango; asks for the 6th cavalry from San Luis.
- Exp. 11652 p. 33: Treviño, 16 May 1879, received 19 May; decipherment on p. 35. Ceballos hiding in San Luis Potosí.
- Exp. 11652 p. 9: Treviño, 24 January 1879; the clerk struck out each group; decipherment of the cipher part on p. 10. Withdraw cavalry from the Bravo line for San Luis?
- Exp. 11665 p. 150: J. M. Flores, Durango, 26 October 1879, relaying Treviño from Chihuahua; decipherment on p. 153. Governor Trías carried off by the rebels. Pointed to by the project hunt of 23 Dec 2026 (research/hunt_2026-12-23/mexico2/attach.json), which had decoded it with key.tsv; transcribed here.
- research/hunt_2026-12-21/digital/ready.json (entry for the 1878 telegram of exp. 9920) notes that the 9925 p. 15 and 11652 p. 33 telegrams have decipherments "but use other values" than 1878. That is so: they use this key of 1879.
- Not this key: exp. 9924 p. 54 (Treviño, 20 May 1879, four-digit code); exp. 11652 p. 7 (Naranjo, Monterrey, 21 Jan 1879), which is in the one- and two-figure table of targets/trevino1878; the Mier y Terán June table (exp. 9924 ff. 76-101: a=30/80/50, g=82 against a=12/32/82, g=17/37/87 here; unit order and tens rows both differ).
- Exp. 11665 pp. 97-98, 115, 120-121 (Treviño, Zacatecas and Durango, October 1879, with clear copies pp. 99, 116-117, 122-123, 126) were seen at low resolution only; not transcribed. Left for a later pass: they could confirm more numbers but cannot settle the holes of t1, which are slips of numbers the key already gives, not unknown numbers.

## Transcription doubts
- ?6 (t2, 9925 p. 15 line 4, second group) - read: 16 or 76, illegible first digit; checked: image, decode; "part[i]da" in the decipherment of the time (p. 17); counted read from it.
- 68 (t2, p. 16 line 1) - read: 68 (63 possible); checked: image, decode; 68 = t gives "estar", as on p. 17.
- ?4 (t2, p. 16 last line) - read: overwritten, first digit lost; checked: image, decode; "monta[r]lo" from p. 17.
- 59 (t2, p. 16 line 3) - read: 59, first digit overwritten; checked: image, decode; v of "noveno", as on p. 17.
- mark "1 over //" (t2, p. 16 line 2, clear) - read: not read; checked: image, decode; the decode of the next group (20, p) makes no word, and the decipherment of the time leaves a blank there; 20 stays a hole.
- 89 (t2, p. 16 line 4, in "pie á [89] tierra") - read: 89; checked: image, decode; no letter fits; left out by the clerk; a hole.
- "con mi" (t2, p. 15, clear) - read: "con mi"; checked: image, decode; clear text between two cipher stretches, so the decode does not touch it; the decipherment of the time has "con un"; not counted.
- 27 (t3, 11652 p. 33 line 7, ninth group) - read: 27, overwritten; checked: image, decode; o of "revolucionario", as on p. 35.
- 28 53 (t3, p. 33 line 7) - read: 28 53, the 3/8 shapes close; checked: image, decode; "lu" fits "revolucionario" on p. 35.
- ?8, 4?, ?7, 7?, ?2 (t4, 11652 p. 9) - read: digits under the clerk's strike-through; checked: image, decode; letters taken from the decipherment of the time on p. 10, marked [x].
- 95, 14 (t5, 11665 p. 150) - read: 95 and 14, clear on the scan; checked: image, decode; slips for v (59) and re; settled by p. 153.
- 36 (t1, 9924 p. 107, tenth group) - read: 36; checked: image, decode, transcription; the blind second transcription of 22 Dec (verification/second-reading.txt, 72 of 72 groups agree) has 36, Montalvo (issue #3264) 56; 36 gives the i of "oficio".

## Remaining gaps
- t1 (the target): insgrto (37 for e), vatmr (98 29 for l o), proxmo (i missing) - blocker: needs-physical-access; tried: the full 282 pages of exp. 9924, the covers of 9915-9932, exp. 9925, 11652 and 11665 for a decipherment, minute or second copy of the 11 June telegram; none online. The words are restored by sense only (insertó, valor, próximo); a decipherment of the time or the unrectified original would be in the paper files of AHSEDENA, if anywhere.
- t2: the group 20 before "en la línea Bravo" (the regiment number, where the clerk also left a blank) and the stray 89 in "pie á tierra" - blocker: illegible; the mark beside 20 cannot be read on the scan and the clerk did not read it either; no second copy.

## Escalation
- [x] siblings: four sibling telegrams in this key found and read (exp. 9925 pp. 15-16, 11652 pp. 9 and 33, 11665 p. 150), each with its decipherment of the time; exp. 9924 viewed in full (282 pages); 9915-9932 covers, 11959 and 12065 opened, nothing.
- [x] clear-pages: the clear Ministry drafts to Treviño in 9924 (pp. 6, 106 of 11 June 1879, 219) checked; none is a decipherment of the target or quotes its note to Ord.
- [x] known-keys: the Mier y Terán June table (9924 ff. 76-101) ruled out; trevino1878 (one- and two-figure table) fits Naranjo's 11652 p. 7, not this cipher; the keys of the other Mexican targets compared on 22 Dec.
- [x] print: no printed edition of these telegrams known; the 22 Dec prior-art search (Narváez 2015, Cryptiana, DECODE catalogue entry) stands; Narváez's Historia Mexicana articles and book of 2019 not reachable.
- [x] key-rebuild: 62 s, 63 u, 68 t added from the decipherments of the time; slips seen (66 for u, 54 for r, 48 for e, 95 for v, 14 for re). Not covered by a held-out test.
- [x] retry: t1 rerun with the extended key: none of 62, 63, 68 occurs in it, and none of the observed slips repeats there; its three words stay holes. The three October telegrams in 11665 (pp. 97-121) could add further numbers but cannot settle t1's slips, which are errors of the sender or the telegraph, not unknown values.

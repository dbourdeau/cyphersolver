# condestable1675: the Constable of Castile and José de Mendieta to the Duke of Villahermosa, Madrid 1672-1677 (BNE Mss/2408-2414, lead 3981)

Status (1 Jan 2027, key v9d): **read in part: 6,336 of 6,909 cipher words (91.7%) over seventeen letters**, by the key alone. All seventeen are over 75% and read by the bar of 1 January 2027. Eleven other letters, which have a translation of the time and served to build or test the key, are decoded, not read. The cipher was used by the Constable of Castile and by José de Mendieta, the duke's agent in Madrid. The three letters of Mendieta were found, copied and read by Carlos Ortega (coforfe): see `## José de Mendieta, 1675-1676`. Ortega also read an unsigned sheet of autumn 1674: see `## An unsigned sheet on Oudenaarde, autumn 1674`.

Earlier status (26 Dec 2026, late, key v9d): **read in part: 5,232 of 5,584 cipher words (0.937) over thirteen letters**, from the image and the key alone. Seven letters are read (at least 95% each): 1672, 1 Feb 1673, 28 Feb, 19 Jun, 28 Aug and 20 Nov 1675, and 1676 (Mss/2411 f. 1). Two more pass only when doubtful signs are settled with the sentence as well: 11 Sep 1675 (0.9495 from the image alone, 0.957 with the sentence) and 13 Feb 1675 (0.940 and 0.976); see `## Fifth follow-up of 26 Dec 2026`. The letter of **2 Jan 1675** survives in two copies, each under 95% alone (0.903 and 0.887); **750 of its 774 words (0.969) are read in at least one copy**. Also under 95% from the image alone: 13 Sep 1673 (0.944), 8 May 1675 (0.927; 0.960 with the sentence). See `## Fourth follow-up of 26 Dec 2026`. The status of 22 Dec 2026 follows as written then: every bare letter located was read in part. Counted share, one definition for every counted letter (the bare cipher letters read by the key alone, each word judged by `scripts/judge.py` against the counted key, key v9): **5,027 of 5,728 words (0.878)** over thirteen letters of 1672-1676 (`scripts/count_all.py`, table under `## Follow-up of 22 Dec 2026, second part`). The count was made stricter on 22 Dec 2026: every group of a judged line now belongs to a word, so a word whose group was dropped at a line edge is a hole (5,023 before; see under the table). Key v9 passed held-out C12 (13 Jan 1677 letter, char 0.9071 against a best control of 0.2194); key v8 passed C11 (0.8688). Shown separately and **not** in the share: the letters read from their translations of the time (11 Sep and 9 Oct 1675, 25 Oct 1673 and its postscript, 9 May 1674), whose words rest on those translations. Before this round: 1,543/1,770 (0.872) over four letters with key v7, counted by hand.

History in brief: key v2 missed its 1673 held-out test (C2, 0.6134) and keys v3 and v4 failed C5 and C6 (0.6083, 0.6683); keys v1, v3 (C3, C4), v4 (C8), v5 (C7), v7 (C9), v8 (C11) and v9 (C12) passed theirs (table under `## Held-out tests`). The earlier status paragraphs follow, as written at the time.

AI agents did all of this work on 3 Dec 2026, from about 00:45 to about 03:00 Eastern time (05:45-08:00 UTC). No person has checked any of it.
- A lead agent (Claude Opus 5.5) settled the training letter, built the keys, wrote the protocols, ran the tests, read the bare letter and wrote this folder.
- Two helper agents (Claude Opus 5.5), RA and RB, transcribed every cipher text and translation, each blind to the key and to the other's files.
- A third helper agent (Claude Opus 5.5) settled the disputes of the second held-out letter on the images, blind to every key, decode and reading.
- A cold check by a further agent of ours is recorded under `## Checks`.
- **6 Dec 2026, about 02:00-03:00 UTC:** a lead agent (Claude Opus 5.5) compared the 1673 alignment with the 1675 key, built key v3, wrote protocol C3, settled the f. 119r disputes, ran C3, decoded and re-read the 13 Sep 1673 letter and wrote the additions here; two blind helper agents (Claude Opus 5.5), readers C and D, transcribed f. 119r. A further agent of ours cold-checked the additions (`## Checks`).

## The letters

- **Holder and shelfmarks.** Biblioteca Nacional de España (BNE), Madrid, Mss/2408 (vol. 1), Mss/2409 (vol. 2), Mss/2410 (vol. 3), Mss/2411 (vol. 4), Mss/2412, Mss/2413 and Mss/2414 (vol. 7) of the letters to the Duke of Villahermosa. The table below lists the letters of the first round (3 Dec 2026); the thirteen counted bare letters are in the table under `## Follow-up of 22 Dec 2026, second part`, the letters with a translation of the time under `## Escalation`. Catalogue: Inventario general de manuscritos de la Biblioteca Nacional, vol. VII.
- **Images.** BNE Digital record https://bnedigital.bne.es/bd/card?oid=0000010219, licence given there as CC BY 4.0. Viewer `https://bnedigital.bne.es/bd/es/viewer?id=<volume>&page=N`: vol. 1 `c8c4fef0-4231-43f0-9270-c8a6f84a4215` (image N right = f. N-4 recto), vol. 2 `b24aab54-49de-4e16-b3f0-ee2107c099f9` (image N right = f. N-4 recto, read from the folio numbers of images 112-122 and 240-243), vol. 3 `bfbd5a5a-eabd-48d4-8a19-702b9371b46c` (image N right = f. N recto). No image is in this folder.
- **The system.** The Constable's letters (subscribed "El Condestable"). Not Monterrey's 1674 system (`targets/monterrey1674`; 53-63% of these groups are not in that key) and not Monterrey's 1675 system (`targets/monterrey1675`, sent in a separate pull request).

| Letter | Folios (images) | Translation of the time | Used for |
|---|---|---|---|
| 11 Sep 1675 | Mss/2408 f. 117r-v (vol. 1 images 121 R, 122 L) | f. 118r (image 122 R), the cipher part | training key v1 and v2 |
| 9 Oct 1675 | Mss/2410 ff. 217r-219r (vol. 3 images 217 R to 219 R) | ff. 215r-216r (images 215 R, 216), dated 9 Oct 1675 | held-out C1; then training key v2 |
| 25 Oct 1673 | Mss/2409 f. 117r-v (vol. 2 images 121 R, 122 L) | f. 118r-v (images 122 R, 123 L), undated | held-out C2 |
| 13 Sep 1673 | Mss/2408 f. 50r-v (vol. 1 images 54 R, 55 L) | none seen | read with key v2 |

The date of 25 Oct 1673 is the Inventario's (Mss/2409 no. 77); neither the cipher leaf nor the translation carries it. The letter's clear opening answers a letter of Villahermosa "de 4 de Otubre" and refers to the Constable's own "Carta de 13 del passado", which fits October 1673 and points to the 13 Sep 1673 letter (f. 50) read here.

## José de Mendieta, 1675-1676

Three letters in the same cipher, with no text of the time. Found, copied and read by Carlos Ortega (coforfe) with Claude (issues #5925 and #5939, CC BY 4.0). No value of key v9d was changed. Outcome of these letters: read with known key.

| Letter | BNE | Words | Files |
|---|---|---:|---|
| 8 May 1675 | Mss/2414 no. 88, ff. 267r-269r ([image 270](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=270)) | 232 of 289 (80.3%) | [signs](transcription/2414n088_cipher.tsv), [Spanish](reading/2414n088_reading_keyv9d.txt), [English](translation/2414n088.md) |
| 4 July 1675 | Mss/2414 no. 90, ff. 273r-276v ([image 276](https://bnedigital.bne.es/bd/es/viewer?id=2b5b7bdd-08b6-420d-b885-c8aef73140c3&page=276)) | 350 of 420 (83.3%) | [signs](transcription/2414n090_cipher.tsv), [Spanish](reading/2414n090_reading_keyv9d.txt), [English](translation/2414n090.md) |
| 15 April 1676 | Mss/2413, ff. 139r-141r ([image 145](https://bnedigital.bne.es/bd/es/viewer?id=8031b9ef-a852-409e-a9be-e8a85a62a894&page=145)) | 353 of 423 (83.5%) | [signs](transcription/2413f139_cipher.tsv), [Spanish](reading/2413f139_reading_keyv9d.txt), [English](translation/2413f139.md) |

`python scripts/mendieta.py --check` applies the key and repeats the count.

- **May 1675.** Bills for the allies: 60,000 escudos for the Prince of Orange, 85,000 for Denmark, 50,000 for the Dutch.
- **July 1675.** Bills that turned out uncertain. Mendieta protests to the President of Finance and in the Council of State. Flanders, Catalonia, Messina and the siege of Oran must all be paid at once. The letter of Francisco de Borja of 3 July 1675 (`../borja1675`, another key) tells of the same days.
- **April 1676.** The house of Cortizos offers an asiento of 500,000 or 600,000 escudos if 150,000 of an old loan are paid.

The duke is not named in them; the volumes, the dates and the matter point to him. "S.E." (six times in 1676) is written *s* + V.E.; if these six are taken as holes the count is 347 of 423.

Most holes are line ends under the fold. Signs the key does not have, no value given: a *c* with a tail (four times in July; the sense asks for *e* three times), `X`, `tt`, `666`, `P`, `X3`, `98`, `2t`, `ao`, `dan`. The sign `(` is *e* in the key; twice in July the sense asks for *n*.

The contributor's test on a letter model of Spanish: -3.74, -3.83 and -3.84 bits a letter; the best of 200 shuffled tables -4.03 and -4.07 (not run again). The images were not opened in the review; the signs were copied once by an AI model; no person has checked them.

## An unsigned sheet on Oudenaarde, autumn 1674

BNE Mss/2409 no. 45, f. 66r-v ([image 70](https://bnedigital.bne.es/bd/es/viewer?id=b24aab54-49de-4e16-b3f0-ee2107c099f9&page=70)). One sheet wholly in cipher, with no date, no name and no text of the time. The Inventario lists it "sin nombre". Found, copied and read by Carlos Ortega (coforfe) with Claude (issue #6030, CC BY 4.0), with key v9d unchanged: **169 of 193 words (87.6%)**. Outcome of this sheet: read with known key. Files: [signs](transcription/2409n045_cipher.tsv), [key output](decryption/2409n045_keyv9d.txt), [Spanish](reading/2409n045_reading_keyv9d.txt), [English](translation/2409n045.md); `python scripts/mendieta.py --check` repeats the count.

- The writer thinks that the siege of Oudenaarde was badly chosen. He would have made a front towards Cambrai, Aire or Saint-Omer. "That gentleman" will soon leave.
- **Inferred, not read:** the addressee (from the volume), the year (from the siege, September 1674) and the writer. The Constable and Mendieta both used this cipher. The docket on f. 65v ("El S.r Condestable, 10 de oct.e 1674?") may belong to it or not.
- The sheet was not used to build the key, so it is a check of it. The contributor's test: -3.84 bits a letter; the best of 200 shuffled tables -4.13 (not run again).
- No value: `#Bbar` (a sign like a struck-through B, five times, like a full stop), `2a`, `pn`. The group 505 is *leuan* in the key; here the sense needs *van*.
- The copy is by one AI model that knew the key. The image was not opened in the review.

## The cipher

- A syllabic nomenclator: 139 codes in key v2, 257 in key v9 (the counted key). Numbers of one or two digits (rarely three) stand for syllables or letters (9 r, 10 s, 36 de, 17 a, 5 n, 38 do, 120 V.E.).
- Vowel-consonant letter pairs stand for other syllables (`en` re, `et` es, `or` lo, `ol` no, `ep` me); single letters too (`y` s, `v` y, `f` que). Barred signs (`#sbar`, `#cbar`) are mostly nulls or separators. The word "tres", written out, is a code word (it aligns to "-sejo" in training; read as "Consejo" by sense in the 1673 reading). Key v9 gives `tres` = conde and a separate sign `tris` = -sejo.
- Everything here is inferred from the alignments; no key sheet of the time was found.

## How the cipher works

The Constable's secretaries wrote a syllabary nomenclator. Each group stands for a syllable, a letter or a short word, and the
groups are written one after another with no sign of where a word ends. There are four kinds of group:
- numbers of one to three figures (36 = de, 38 = do, 17 = a, 5 = n, 9 = r, 120 = V.E.);
- vowel-consonant pairs written in ordinary letters, which never mean themselves (`et` = es, `en` = re, `or` = lo, `ol` = no, `ep` = me);
- single letters (`y` = s, `v` = y, `f` = que);
- a few written-out syllables (`gan`, `gen`, `nen`, `tres`) and barred signs that open and close a cipher passage and mean nothing (`#sbar`, `#cbar`).

A worked line, 28 Aug 1675, Mss/2410 f. 169r line 8 (`decryption/0828_keyv9.txt`; key v9 gives the same values):

| groups | #sbar | 36 | 3 | et | 75 | 38 | 36 | l | ad | y | 43 | ad | 10 | #sbar | op |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key values | - | de | l | es | ta | do | de | e | sa | s | co | sa | s | - | mo- |

*del estado de esas cosas, mo[vimientos ...]*, "of the state of those affairs, the movements ...". The key values come only from passages the secretaries
deciphered at the time, except the few named in `verification/KEY_V9D.md`. `tres` is Conde and a separate sign written `tris` is Consejo.

**Three pairs of signs look almost alike and were first transcribed as one** (found on 26 Dec 2026, each tested blind, `verification/KEY_V9D.md`):

| written | what the ink shows | value | its twin | what the ink shows | value |
|---|---|---|---|---|---|
| `uy` | two short strokes, long tail | por | `uuy` | three short strokes, long tail | lla |
| `y` | a narrow fork | s | `ij` | two separate strokes | qui |
| `ax` | closed a, then x | la | `ox` | open curve, then x | lo |

A z or a 7 with a bar through it (`#rep`) repeats the group before it (`ed #rep 5 75`, *se-se-n-ta*). A flourish written over a group cancels it; over a plain number it marks the number.

## What was happening

Carlos de Gurrea, Duke of Villahermosa, governed the Spanish Netherlands from 1675 in the Dutch War against France; the
Constable of Castile wrote to him from Madrid as a member of the Council of State. What the letters themselves say (folios of
BNE Mss/2410 unless stated; translations in `translation/`):
- **2 Jan 1675** (Mss/2409 nos. 144 and 156, original and duplicate): how the Council came to recall the Count of Monterrey and name Villahermosa governor for the time being, until Don Juan (of Austria) arrives;
  what Monterrey had left in disorder; relations with the Dutch and Don Manuel de Lira at The Hague; Agustín Espínola, who gets the finance post and asks for the war one.
- **13 Sep 1673** (Mss/2408 f. 50): a treaty with the Dutch "of union and rupture"; "within fifteen days we shall enter a war that is of choice and not of necessity".
- **19 Jun 1675** (ff. 304r-307r): advice to share military decisions with the commanders "so that the others share the error";
  the treaty for Denmark's break with Sweden ("dudo mucho que Dinamarca y Suecia se muerdan"); ships for the Baltic and for
  Messina; and a demand for returns of troops by every post, because the Council never knew the size of the Count of Monterrey's
  army (Monterrey was Villahermosa's predecessor).
- **28 Aug 1675** (ff. 169r-170r): news from Alsace and Trier, where "the French have been defeated in both places", and the
  hope that the Prince of Orange would act.
- **20 Nov 1675** (ff. 78r-80r): the tobacco payment for Ruyter's ships; Messina consuming the funds; keeping the Admiralty of
  Amsterdam favourable; one matter per letter to the Council.
- The 1676-1677 letters used for the key (Mss/2411-2414, read from their translations of the time) carry the story on: the
  500,000 reales de a ocho of the Villaflores contract and Wismar (30 Jan 1676), Ruyter's orders and Messina (11 Mar 1676), the
  silver from Seville and Bilbao (1 and 15 Jul 1676), and ships hired from the Dutch Admiralties for Italy (10 Mar 1677).
Outside context, from pages read on 22 Dec 2026: Messina revolted against Spain on 7 July 1674 (Wikipedia, "Messina revolt",
https://en.wikipedia.org/wiki/Messina_revolt); Ruyter was mortally wounded off Augusta on 22 April 1676 and died a week later at
Syracuse (Wikipedia, "Battle of Augusta", https://en.wikipedia.org/wiki/Battle_of_Augusta). The Count of Monterrey governed the
Spanish Netherlands from June 1670 until he was recalled on 8 February 1675 and was succeeded by Villahermosa (Wikipedia, "Juan Domingo
de Zuñiga y Fonseca", https://en.wikipedia.org/wiki/Juan_Domingo_de_Zu%C3%B1iga_y_Fonseca). The earlier mention of a Venetian dispatch
(British History Online) is withdrawn: the page could not be read.

## Method

1. **Upstream check** (3 Dec): no target, claim or pull request on the Constable's letters; lead 2253 (Brice Dudout, 4 Nov 2026, issue #254) covered them; the maintainers re-issued the system as lead 3981 the same day.
2. **Transcription.** Two blind AI readers per text, shapes only. Training letter settled with reader A as pivot; the lead agent decided 12 disputes on image strips before building the key (`transcription/0911_settle_decisions.tsv`).
3. **Key v1** (85 codes, `verification/key_v1.tsv`): an unseeded EM alignment collapsed into many nulls with four-letter segments; seeded with 12 values read off the first line against the translation (`key_build/seed.json`), the monotone EM alignment (`scripts/em_align2.py`) gave a coherent segmentation; each code's value is its majority Viterbi segment.
4. **Held-out test C1.** Protocol stamped 06:18:04 UTC, before key v1 was frozen (it was written before the key was built; the stamps show only that it preceded the freeze); key v1 stamped 06:25:29 UTC; held-out manifest stamped 06:39:00 UTC; scored once.
5. **Key v2** (139 codes; `key.tsv` = `verification/key_v2.tsv`): the same alignment on 11 Sep plus 9 Oct 1675. Protocol v2 stamped together with key v2, 06:45:12 UTC.
6. **Held-out test C2.** Two blind readers given the folio extent; 75 disputes settled on the image by a third agent blind to the key; manifest stamped 07:18:28 UTC; scored once.
7. **Bare letter** (13 Sep 1673): key v2 applied unchanged (`decryption/0913.txt`, `reading/0913_aligned_keyv2.tsv`), read as sentences with every departure marked (`reading/0913_reading.md`).
8. **1673 comparison** (6 Dec): `scripts/compare_1673.sh` aligns the 25 Oct 1673 groups to their translation, anchored on key v1 or v2 (`scripts/anchored_align.py`: each group is pulled towards its key value with probability 0.6, free otherwise), and lists per code whether its aligned segments agree with the key; the same is run on 9 Oct 1675 with key v1 (control) and with three shuffled keys (null). Findings and limits in `reading/compare_1673_1675.md`; `scripts/c2_posthoc.py` gives the post hoc C2 score with the reference cut.
9. **Key v3** (157 codes, `verification/key_v3.tsv`, `scripts/build_key_v3.sh`): the key v2 alignment run on 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673 (reference cut after "no puedo conformarme"); 6 values changed from v2 (55 a, 46 ge, ~z r, 12 u, im pi, 24 u), 18 codes added (ax la among them). Frozen with protocol C3 and stamped (FreeTSA 2026-12-06 02:28:12 UTC) before the held-out page was transcribed. `key.tsv` stays key v2.
10. **Held-out test C3.** Two blind AI readers (C and D, Claude Opus 5.5; 6 Dec) transcribed f. 119r; the lead agent settled 6 places on the image before any decode (`verification/heldout_decisions_v3.tsv`: four `ox` named `ax` as both 1673 readers named that sign in C2, one `uy`, one colon made a point); manifest stamped 02:31:51 UTC; scored once with `tools/holdout/measure.py`.
11. **13 Sep 1673 again**: key v3 applied unchanged (`decryption/0913_keyv3.txt`, `reading/0913_aligned_keyv3.tsv`) and read with departures marked (`reading/0913_reading_keyv3.md`, translation `translation/0913_keyv3.md`). The postscript decodes with key v3 at 181 of 184 groups (`decryption/1025ps_keyv3.txt`); its words rest on the translation of the time.
12. **Statistical validation** (`docs/_validate.py`, `validation.tsv`): key v1 on the C1 held-out (1,014 read tokens, 77 types): -2.146 per letter, against -3.375 for random keys (z 7.2) and -2.368 at best for keys annealed onto shuffled ciphertext (z 9.2): pass.

## Follow-up of 6 Dec 2026: the 13 Sep 1673 letter with key v3 (a proposal)

Key v3 (which passed C3 on a 1673 text) applied unchanged gives values to 272 of the letter's 282 groups (key v2: 257). Read with every departure marked, it gives **84 of 126 words strictly (0.667)**, against 70 of 147 (0.476) with key v2 (`reading/0913_reading_keyv3.md`, `decryption/0913_keyv3.txt`, `reading/0913_aligned_keyv3.tsv`; English `translation/0913_keyv3.md`). It builds sentences through most of the letter (Don Manuel de Lira and the conclusion of the treaty of union and rupture; "dentro de [...] dias entraremos en una guerra que conoce V.E. es voluntaria y no de necesidad", partly doubtful; dispatches seen in the Council; how badly the orders were received). This is offered for the maintainers to judge: `profile.json` still records the 3 Dec class (decoded, not read) and `fraction_read` 0.476 as they set them.

## Held-out tests

Upstream `tools/holdout/`, metric `char`, 200 shuffled-key controls, bar 0.70 and a margin of 0.30, as in monterrey1674. The order rests on the RFC 3161 stamps; the manifests were first committed in a local repository.

| Test | Key | Held-out | Groups | Char score | Best of 200 controls | Result |
|---|---|---|---|---|---|---|
| C1 | v1 (11 Sep 1675) | 9 Oct 1675 | 1,185 legible (1,187 in RESULT_v1, 2 illegible; 1,014 in key) | 0.7599 | 0.1965 (mean 0.1119, z 20.67) | pass |
| C2 | v2 (11 Sep + 9 Oct 1675) | 25 Oct 1673 | 560 legible (562 in RESULT_v2, 2 illegible; 524 in key) | **0.6134** | 0.1888 (mean 0.1061, z 16.12) | **missed** (below 0.70; margin met) |
| C3 | v3 (v2 + 25 Oct 1673) | postscript of 25 Oct 1673, f. 119r | 184 | 0.8671 | 0.2931 (mean 0.1826, z 13.72) | pass |
| C4-C8 | v3-v5 | 9 May 1674; 10 Apr and 27 Mar 1675 | see the follow-ups of 20 Dec | | | C4, C7, C8 pass; C5, C6 fail |
| C9 | v7 (all 1673-1675 passages) | 17 Jun 1676, Mss/2411 f. 83r-v | 555 | 0.8910 | 0.2245 (mean 0.1352, z 20.07) | pass |
| C11 | v8 (all passages 1673-1676) | 10 Mar 1677, Mss/2414 no. 160 | 811 (9 lost) | 0.8688 | 0.2027 (mean 0.1204, z 21.18) | pass |
| C12 | v9 (all passages 1673-1677) | 13 Jan 1677, Mss/2414 no. 210 | 744 | 0.9071 | 0.2194 (z 23.03) | pass |

The freezes were not posted to the freeze registry (#1023), so under CONTRIBUTING they count as notices; the FreeTSA stamps give the times.

The C2 miss does not rule the key out for 1673: the score is far above every control, and 524 of 560 groups have a code in the key. Examined on 6 Dec (`reading/compare_1673_1675.md`): the reference runs on past the cipher into the postscript's translation; with it cut, the alignment agrees with key v2 as well as a 1675 letter does; the remaining differences are few (55 ha/a, 12 ue/u, a frequent code ax = la not in key v2). The C3 freeze is a FreeTSA notice like C1 and C2 (not posted to #1023). The translation was not settled on the image (36 word-level differences between the readers, some substantive).

## Departures from the protocols

- **C3 (6 Dec): no blind settler.** The agent that built key v3 also settled the six disputes of f. 119r, and it had read the C3 reference translation (part of the C2 reference) before f. 119r was transcribed; the two readers had not. With reader C's own naming kept at the four `ox` places, C3 scores 0.855 against a best control of 0.290 (computed in the cold check; still a pass). On 3 Dec reader A had looked at f. 119r and noted its opening groups in its working notes (not transcribed or used); key v3 uses no f. 119r text.
- **C3 (6 Dec).** Protocol C3 says "written about 02:30 UTC"; it was written about 02:27 UTC (stamp 02:28:12). The lead agent who built key v3 settled the six disputes (not a blind settler); four of them only name a sign (`ox` written `ax`, as both C2 readers named it), one reads `uy` for `y?`, one makes a colon a point. The lead agent had read the reference (it was part of the C2 reference) before the cipher page was transcribed; the readers had not.

1. **C1 settling.** None of the C1 disputes was settled on the image (the pivot stands); C2 was settled by an agent blind to the key.
2. **Translation settling** was not done on the image in either test.
3. **Times.** Protocol v2 says "about 07:00 UTC"; it was written about 06:44 UTC (corrected in the v2 addendum). The protocol stamps cover a `.sha256` file holding the protocol's hash.

- **Frozen files and working paths.** The frozen protocols name the working folders (`reader_A`, `reader_B`, `output/monterrey1674_2026-12-02/scripts/em_align.py`). The alignment actually run is `scripts/em_align2.py` with its default null prior 0.2, which computes exactly what `em_align.py` does (the only change is that the prior can be set). The raw readings are in `transcription/raw/` and `verification/heldout*_readings/` here.

- **Names unified by the key's builder.** Before measuring, the lead agent (who built the key) unified sign names that the two readers wrote differently for the same shape: C1 51 positions (`verification/heldout_naming_v1.tsv`), C2 by `apply_settler.py` after the blind settler's decisions (j = f, #obar = #theta, brackets as points).
- **Extent cuts by hand.** `verification/heldout_settled_raw_v2.txt` was cut from the settled file by hand: image 121 R lines 8-22 and image 122 L lines 1-20 (a stray group "2" after the clear "de V.E." on 121 R line 5, reader A only, left out).

## Who read what

- **Lead.** Brice Dudout found lead 2253 (4 Nov 2026, issue #254); this system is lead 3981.
- **Translators of the time.** The translations made for the Duke of Villahermosa of the letters listed under `## Escalation` (1673-1677). Every word of those letters rests on them, not on our key; they built and tested the keys.
- **The thirteen counted bare letters.** No translation known; every counted word rests on the key alone (key v9). Transcribed by blind AI readers (19 Jun, 28 Aug and 20 Nov 1675: P, Q, R and the third caller T, the lead on the last leaves; the nine letters of 22 Dec: V and W, and W and X for Mss/2411 f. 1r-v), read and translated by AI lead agents (20-22 Dec), judged word by word against key v9, and the counts checked by AI agents that did not build them (22 Dec).
- **Key v8 training letters of 1676** (cipher and translation): transcribed by the lead agents of the seventh (three pages) and eighth rounds; one reader each.
- **Held-out C11:** reader V (seventh round, blind) and the eighth round's lead; V alone read the translation.
- **The 13 Sep 1673 letter.** No translation seen; its words rest on our keys alone: key v2 (3 Dec draft), then key v3 (6 Dec), which passed its 1673 test (C3); now counted with key v9 (96 of 125 words, 22 Dec).
- **The postscript of 25 Oct 1673 (f. 119r).** Read by the translator of the time (end of f. 118r-v); our two blind readers transcribed the cipher on 6 Dec 2026 for C3.

## Escalation

- [x] siblings: letters with a translation of the time, all now used: 9 May 1674 (Mss/2409 f. 113, held-out C4, then training); 27 Mar and
  10 Apr 1675 (Mss/2414 ff. 135-138 and 181-184, held-out C5-C7, then training); 17 Jun 1676 (Mss/2411 no. 21, held-out C9, then
  training); 30 Jan, 11 Mar, 1 Jul and 15 Jul 1676 (Mss/2411 nos. 36, 53; Mss/2413 no. 18; Mss/2412 no. 24; training for key v8,
  transcribed 21-22 Dec); 10 Mar 1677 (Mss/2414 no. 160, held-out C11). Then (22 Dec) 26 Feb and 29 Jul 1676 (Mss/2411 no. 2, Mss/2412 no. 88; training for key v9) and 13 Jan 1677 (Mss/2414
  no. 210, held-out C12). Looked at, no code added: Mss/2414 no. 37 (in clear), no. 79 (3 Jul 1675) and Mss/2411 no. 18 (8 Sep
  1676; its cipher groups are inked over).
- [x] clear-pages: every item the Inventario lists as translated for this writer was looked at (22 Dec, `key_build/v9/inventario_translated.tsv`); none belongs to the thirteen bare letters.
- [x] key-rebuild: keys v1 to v9, each extended by translated letters and tested on one it was not built from. The 1673 question: done 6 Dec (`reading/compare_1673_1675.md`); same key.
- [x] known-keys: none found; the two Monterrey keys do not fit.
- [x] print: none found (lead 2253 prior-art search, 6 Nov 2026; web searches of 21 Dec by the checker).
- [x] retry: done, with keys v3, v5, v7, v8 and v9.

## Follow-up of 20 Dec 2026: sources located, no new count

An AI agent (Claude Opus 5.5), 20 Dec 2026. No count in this folder changed.
- **A translated Constable letter of 1674 is already held.** Mss/2409 no. 74 (Inventario VII: the Constable, Madrid 9 May 1674, "parte en cifra, con su traducción": the Duke of San Germán in Catalonia, troops by sea, the King and Queen at Aranjuez) is on volume 2 image 117 right (two cipher blocks of vowel-consonant pairs and numbers, about 25 lines), and the facing page, image 116 right, carries a clear text on the same matters ("Por Cataluña se halla el Duque de San German con ...") that looks like its translation. Both images were fetched on 3 Dec (`sources/raw/villahermosa_siblings_2026-12-03/`). Seen at viewing size only; not transcribed or aligned (workable). It would give the first key material between 1673 and 1675.
- **Cipher items of the Constable in the Inventario** (split into its 1,384 items on 20 Dec): with translation, Mss/2409 nos. 74, 77 (used, C2); Mss/2410 no. 66 (used, C1); Mss/2411 nos. 18, 21, 53; Mss/2412 nos. 24, 88; Mss/2413 no. 18; Mss/2414 nos. 37, 50, 59, 160, 210; bare, Mss/2408 no. 27 bis (13 Sep 1673, read here); Mss/2409 nos. 54, 123, 144, 156; Mss/2410 nos. 24, 40, 50, 90. Mss/2409 ff. 66, 79, 107 (nos. 45, 53, 70) are "sin nombre" or Borja's, not the Constable's by the Inventario.
- **Held-out test C4** (protocol `verification/PROTOCOL_C4.md`, stamped 20:41:15 UTC before any transcription; manifest `MANIFEST_v4.sha256` stamped 20:46:41 UTC; measured once): key v3 unchanged on the 9 May 1674 letter (vol. 2 image 117 R, 243 groups: blind reader X, pivot; the lead agent read it too, and at this resolution none of the 14 differing places clearly excluded the pivot) against its translation of the time on image 116 R (reader X): **char 0.7601** against a best of 200 controls of 0.2534 (pass). The Constable's key v3 thus reads letters of 1673, 1674 and 1675.
- **Count.** As the protocol fixed beforehand, the 13 Sep 1673 letter is now counted with its key v3 reading of 6 Dec (`reading/0913_reading_keyv3.md`): **84 of 126 words (0.667)**, all read by our key on bare cipher (no clear known). Denominator 147 -> 126: the key v2 reading counted runs of decoded syllables as words where they made no sense; the 9 May 1674 letter has 2.27 cipher groups per word of its translation (243 groups, 107 words), so the 282 groups of 13 Sep 1673 stand for about 124 words.
- The 13 Sep 1673 letter has no clear listed in the Inventario.

## Second follow-up of 20 Dec 2026: key v4, held-out tests C5 and C6 on the 10 April 1675 letter (both fail)

An AI agent (Claude Opus 5.5) that had not worked on this target before, 20 Dec 2026, about 21:20-22:10 UTC. No count in this folder changed.
- **Protocol C5/C6** (`verification/PROTOCOL_C5.md`, stamped by FreeTSA 21:24:14 UTC before key v4 was built and before any held-out page was fetched): held-out the Constable's letter of 10 April 1675 with its translation (Inventario VII, Mss/2414 no. 59, fol. 181), fallback no. 50 (27 March 1675, fol. 135); C5 key v3, C6 key v4.
- **Key v4** (`verification/key_v4.tsv`, 171 codes; `scripts/build_pairs_v4.py`, `key_build/pairs_v4.json`): the key v3 procedure on the key v3 pairs + the C3 held-out (25 Oct 1673 postscript) + the C4 held-out (9 May 1674). Ten values differ from key v3 (24 u→null, 4 ci→m, 55 a→ha, 68 wi→w, 89 zien→hazi, ax la→lo, c nz→n, gan erci→rcit, #delta am→tam, un null→to); 14 codes added. Frozen and stamped (`MANIFEST_key_v4.sha256`, 21:26:24 UTC). Not used for any count: it has no held-out test yet.
- **The volumes.** The BNE Digital record lists eight volumes; volume 7 (`2b5b7bdd-08b6-420d-b885-c8aef73140c3`, 681 images) is Mss/2414, where image N right is f. N-3 recto (image 185 right is stamped 182). The volume ids of Mss/2411-2415 are in the work folder's `NOTES_access.md`.
- **The 10 April 1675 letter** (Inventario no. 59; volume 7 images 184-187 fetched as JPEG from BNE Digital, `sources/raw/villahermosa_finish_2026-12-20/mss2414_v7_p184.jpg` to `p187.jpg`): the translation of the time is ff. 181r-v (images 184 R, 185 L); the cipher letter is ff. 183r-v with the close and signature on f. 184r (images 186 R, 187 L-R); f. 182 is a thin blank leaf through which f. 183r shows.
- **Transcription.** Cipher: blind helper Y (Claude Opus 5.5; pivot) and the lead agent L (shapes only; saved before Y's file was opened), 355 groups; 322 of 356 positions agree (`scripts/compare_C0410.py`); settling rule stamped before the comparison (`transcription/SETTLE_RULE_C0410.md`, 22:09:03 UTC): 28 places, 4 changed on the image, 7 only named differently (Y's names kept), the rest pivot (`transcription/C0410_decisions.tsv`); settled text stamped 22:18:41 UTC. Translation: one reader (Y; saved after the cipher), `transcription/raw/C0410_translation_RY.tsv`.
- **Held-out tests C5 and C6** (`verification/PROTOCOL_v5.json`, `v6.json`; manifest `MANIFEST_v5.sha256` frozen, stamped 22:19:09 UTC and committed before measuring; each measured once; `scripts/build_holdout_C5.py`: 353 groups against 799 reference letters). **C5, key v3: char 0.6083** against a best of 200 controls of 0.2466: **fail** (below the 0.70 bar). **C6, key v4: char 0.6683** against 0.2203: **fail** (below 0.70). Both are far above every control (z 13.6 and 14.8), so both keys read this letter well beyond chance, and key v4 reads it better than key v3, but neither passes the bar fixed beforehand. As the protocol fixed, key v4 is not used and the 13 Sep 1673 count stays with key v3 (84 of 126, 0.667).
- **Why it fails (post hoc, not a test).** 30 of the 353 groups have no value in key v4 (46 in key v3): signs never seen in training (~e 4, ~o 3, gen 2, pen 2, 105, 465, soz, teg, iv, ~7) and numbers seen rarely (86 3, 47 2); 14 groups of the long-tailed sign that reader Y names `j` are absent from key v3 (the 1673/1675 training readers named it differently) and present in key v4 only from the 9 May 1674 pair. The reference also keeps the translation's heading "Excelentisimo señor" (the pairing rule did not remove it); without it, post hoc, the scores are 0.6223 and 0.6825. A translation read by one reader, not settled, adds noise. The letter is now a training pair for a key v5, to be tested on a further translated letter (Mss/2414 no. 50, 27 Mar 1675, f. 135; or no. 160, 10 Mar 1677, f. 495).

### Third follow-up of 20 Dec 2026: j/f naming settled, key v5, C7/C8 not run

Done 20 Dec 2026 (about 23:00-23:30 UTC) by a lead AI agent (Claude Opus 5.5). No person and no agent that did not make it has checked it. Count changed on 21 Dec after C7 (below).

- **The y/j naming, settled on the image** (`verification/naming/NAMING_RULE_jf.md`, FreeTSA 23:05:20 UTC; exemplar crops `ex217.png`, `ex186.png` kept in the work folder `output/villahermosa_finish3_2026-12-20/c1675/`, not here). The sign reader Y wrote `j` on the 10 Apr 1675 letter (13 places; the 9 May 1674 readers 5) is a single tall stroke descending below the line with a small hook at the foot, the same shape the 1673-1675 training readers wrote `f` (9 Oct 1675, f. 217r: "ob f 120", "eb f 43"). Their `y` is a different, looped sign, and reader Y's `y` ("ar y 105") is that sign. Decision: `j` = `f` (naming only; no reader's file changed). This explains part of the C6 miss: key v4 held `j` as a separate code learnt from five places.
- **Key v5** (`verification/key_v5.tsv`, 190 codes; `scripts/build_pairs_c5.py`, `key_build/pairs_v5.json`): the key v4 procedure on the key v4 pairs plus the 10 Apr 1675 letter (the C5/C6 files, heading "Excelentisimo senor" removed from the reference), j → f in every pair (19 places). 4 values differ from key v4 (28 ui→u, un to→u, #delta tam→null, t u→null), 20 codes added, `j` gone; `f` = que (87 occurrences, 80 agreeing). Protocol C7/C8 (`verification/PROTOCOL_C7.md`, 23:05:20 UTC) and key v5 (`MANIFEST_key_v5.sha256`, 23:08:05 UTC) frozen before any held-out page was fetched; held-out Mss/2414 no. 50 (27 Mar 1675, fol. 135, image 138), bar 0.70 and best control + 0.30.
- **C7/C8 (21 Dec 2026, after BNE Digital answered again).** Held-out Mss/2414 no. 50: the Constable, Madrid 27 Mar 1675; cipher ff. 135r-136r and the cipher postscript on f. 136v (volume 7 images 138 R, 139 L-R, 140 L), translation of the time ff. 137r-138r (images 140 R, 141 L-R), fetched after the freeze. Readers Z (pivot, blind; told the series' names for the f and y signs only) and L (lead, who built key v5; shapes only, saved before Z's file was opened): 859 of 1,004 positions agree; settled under `verification/SETTLE_RULE_0327.md` (stamped 00:27:06 UTC): 122 places, 4 changed on the image (35 -> 37, y -> f, 25 -> 75, 53 -> 57), gutter groups normalised, the rest pivot (`verification/decisions_v7.tsv`). Three of Z's sign names were unified with the series' names on exemplar crops of the 10 Apr 1675 letter before the freeze (`verification/NAMING_C7.md`, stamped 00:33:55 UTC: to = 10, b = 6, #paren = l). Translation one reader (Z). 1,003 groups (27 lost) against 1,769 letters (`scripts/build_holdout_C7.py`). Manifest `MANIFEST_v7.sha256` stamped 00:34:09 UTC and committed before measuring. **C7, key v5: char 0.8180** (best control 0.2018); **C8, key v4: char 0.8123** (best control 0.2063): both pass.
- **13 Sep 1673 re-judged with key v5** where it differs from key v3 (`reading/0913_reading_keyv5.md`): Haya, rompimiento, una, han and "ha ordenado" become strict; four la/las (ax = lo in key v5) and "unos" (24 null) become departures: **85 of 126 (0.675)**, was 84. Counted from 21 Dec, as PROTOCOL_C7.md allowed (not lower).

## Follow-up of 21 Dec 2026: key v7, held-out C9, three bare letters read

AI agents only; no person has checked any of it, and no agent other than the one that made them has yet checked the counts.
- **Transcriptions** (fourth and fifth rounds, 20-21 Dec): the bare letters of 19 Jun, 28 Aug and 20 Nov 1675 (Mss/2410 ff.
  304r-307r, 169r-170r, 78r-80r) were read by two blind AI readers each (P and Q; R and P); every differing place went to a
  fresh third blind call (reader T); two of three agreeing calls settle (`transcription/settling/SETTLE_RULE_bare.md`, amendment
  and second addendum, all FreeTSA-stamped before any decode). The last leaves (images 80 and 307) were read by T and by the
  lead (reader L); places the lead named on a crop are marked `lead` in `transcription/*_decisions.tsv` and the words resting
  on them carry † in the readings. The sixth round re-derived the settled files from the readers' files and rules: identical
  bytes. A spot check on the image (19 Jun, 305R l.11, the call "49") agreed with reader T.
- **Key v7** (`verification/key_v7.tsv`, 219 codes; `key_build/v7/`): the key v3-v5 procedure run on every passage of this
  cipher deciphered at the time (11 Sep and 9 Oct 1675, 25 Oct 1673 with its postscript, 9 May 1674, 10 Apr and 27 Mar 1675).
  A curation rule written in advance (`PROTOCOL_C9.md`) allowed a weak code to take another segment it had received in
  training if that completed more words; it changed no value (`key_build/v7/curation.tsv`), so C10 (the uncurated key) is the
  same key and was not run separately. Key v7 was frozen and stamped (FreeTSA 21:52:23 UTC) before the lead transcribed the
  held-out cipher.
- **Held-out C9** (`verification/PROTOCOL_v9.json`, `PROTOCOL_C9.md`): the Constable's letter of 17 Jun 1676 (Mss/2411 no.
  21, cipher f. 83r-v, translation of the time f. 81r). Pivot reader U (a blind helper agent, Claude Opus 5.5) and the lead
  (shapes only, file stamped 21:55:08 UTC before U's file was opened): 530 of 561 positions agree; of 24 differing places one
  was changed on a crop (`verification/decisions_v9.tsv`), one gutter group became `[lost]`. Manifest stamped 22:03:28 UTC;
  measured once: **char 0.8910, best of 200 shuffled controls 0.2245 (z 20.07): pass.** The 1676 letter is used only as a
  test and is not counted.
- **Readings with key v7 unchanged** (translations in `translation/0619.md`, `0828.md`,
  `1120.md`): 19 Jun 1675 851/973, 28 Aug 1675 161/180, 20 Nov 1675 439/492. The 13 Sep 1673 reading took the fifth round's
  third blind calls on its seven reader disputes (`reading/third_calls_2026-12-21.tsv`; 5 words plain) and was re-judged
  where key v7 differs from key v5 (net +1; one split word merged): 92/125.
- **Count** (`scripts/count_all.py`): **1,543 strict words of 1,770 (0.872)** over the four bare letters, all on our key; was
  85/126 (0.675) over one letter. The letters read from translations of the time stay outside the figure, as before.
- The code `tres` stands for "Consejo" in most places and for "Conde" before "de Monterrey" (19 Jun 1675, 307R l.4; probably
  also 13 Sep 1673, 54R l.20, where the earlier reading has "Consejo de Monterrey"); both are counted as departures.

## Follow-up of 22 Dec 2026: key v8, held-out C11, recount under one definition

Eighth Villahermosa round; lead agent Claude Opus 5.5, one blind helper (reader W, Claude Opus 5.5). No person has checked it.
- **Training transcriptions** (lead, by shape, each cipher file saved and hashed before its translation page was opened;
  `key_build/v8/`): 30 Jan 1676 (Mss/2411 no. 36, ff. 139r-143v, 2,787 groups; images 141 R-142 R read by the seventh round's
  lead and spot-checked here on the image), 11 Mar 1676 (no. 53, ff. 218r-220r, with its postscript leaf f. 219r, rendered by the
  P.D. of the translation), 1 Jul 1676 (Mss/2413 no. 18) and 15 Jul 1676 (Mss/2412 no. 24, with its cipher postscript leaf); the
  translations of the time read by the lead from the images. One known departure: seven lines at the foot of 2411 image 145 R
  (a short cipher passage after the clear "El sucesso de Wismar") were added after that letter's translation pages had been opened.
- **Key v8** (`verification/key_v8.tsv`, 247 codes; `key_build/v8/`): the monotone EM alignment seeded with key v7, segments up
  to 5 letters, on 23 passages (9,648 groups, about twice key v7's material). Curation by the rules of `PROTOCOL_C11.md` changed
  three values (`key_build/v8/curation.tsv`). Frozen and stamped (FreeTSA 22 Dec 00:18:00 UTC) before the held-out was decoded.
- **Held-out C11** (`verification/PROTOCOL_v11.json`, `PROTOCOL_C11.md` stamped 21 Dec 23:22:30 UTC by the seventh round): the
  10 Mar 1677 letter (Mss/2414 no. 160). Pivot reader V (seventh round, blind) and the lead (stamped 00:05:41 UTC before V's file
  was opened): 793 of 810 positions agree; of 17 differing places, two were changed on a crop and six gutter groups became
  `[lost]` (`verification/decisions_v11.tsv`, rule `SETTLE_RULE_C160.md`). Manifest stamped 00:18:38 UTC and committed before the
  run; measured once: **char 0.8688, best of 200 shuffled controls 0.2027, z 21.18: pass.**
- **Recount** (`scripts/judge.py`, `scripts/count_all.py`): the four readings were judged word by word against key v8,
  whichever way the count moved (this replaces the one-sided rule of PROTOCOL_C9 for 13 Sep 1673, checker's defect 17). The
  judge reproduces the hand counts of 21 Dec within three words per letter with key v7. Places that key v8 newly reads were re-read
  by hand: "villa de" (305R l19), "a-/-yuden" (306L l20-21), "hecha" (307L l23), "hombres" (79L l9); "Marques" (three places),
  "Holanda" (two) and "Flandes" (170L l22) are now read but stay holes (each code lacks a syllable in key v8). Result 1,552/1,772
  (0.876). The 13 Sep 1673 transcription now carries the five third calls its reading used (`transcription/0913_decisions_2026-12-22.tsv`).
- **Corrections from the independent check of 21 Dec** (output/constable_check_2026-12-21): the three unmarked departures
  (reducir, -gos, lo) are now marked by the judge; the bracket at 304R l20 is punctuation, not a hole; "almiranta" read as
  [Almirantazgo?]; the doubled "tobacco"; "in both places"; the misplaced parenthesis in the 19 Jun English; unmarked guesses
  in the summaries ("[...] thousand", "[well?]", "[Holland?]", "[Marqués?]"); each translation now lists its departure words.

## Follow-up of 22 Dec 2026, second part: nine more bare letters

- **Transcription.** Eight bare letters read by two blind AI readers, V (seventh round) and W (this round); Mss/2411 f. 1r-v (found
  in round 7) by W and a third blind reader, X. They agree on 93-98% of positions. The 415 differing places were settled under
  `transcription/bare8/SETTLE_RULE_BARE.md` and its addendum (FreeTSA 00:09:46, 00:35:49, 00:37:13 UTC), all before any of these
  letters was decoded: 69 places where both readings give the same key value and 37 where neither is in the key kept the
  pivot; 79 partly visible gutter groups became `[lost]`; 7 z/4 shapes were kept as two readings; 223 were looked at on enlarged
  crops (`transcription/*_decisions.tsv`): 102 kept the pivot, 33 took the second reader, 3 combined the two, and 85 stayed
  undecided (kept as a|b; a word with one counts as a hole unless both give the same value).
  The crop sheets often missed the place
  (the line finder is approximate); those places are among the undecided. The settled files were hashed and stamped (00:41:44 UTC)
  before reading.
- **Two copies of one letter.** Mss/2409 nos. 144 and 156 are the original and the duplicate of the letter of 2 Jan 1675 (no. 144
  announces the duplicate). They were read and counted separately; each fills some of the other's gaps, but no word was taken across.
- **Readings and translations** with key v8 unchanged: `reading/2409n123`, `2409n054`, `2409n144`, `2409n156`, `2414n073`,
  `2414n034`, `2414n089`, `2410n040`, `2411f001` (now `_reading_keyv9.md`), `translation/<same>.md`.

| letter | strict | holes | words | share |
|---|---|---|---|---|
| 13 Sep 1673 (Mss/2408 f. 50r-v) | 96 | 29 | 125 | 0.768 |
| 19 Jun 1675 (Mss/2410 ff. 304r-307r) | 880 | 95 | 975 | 0.903 |
| 28 Aug 1675 (Mss/2410 ff. 169r-170r) | 165 | 15 | 180 | 0.917 |
| 20 Nov 1675 (Mss/2410 ff. 78r-80r) | 455 | 37 | 492 | 0.925 |
| 1672 (Mss/2409 no. 123) | 113 | 7 | 120 | 0.942 (26 Dec 2026, key v9a: 114, 6; 113 of 119 with *quanto* counted once; later that day 114 of 119 with key v9b and 114 of 118 with key v9c, see the second and third follow-ups) |
| 1 Feb 1673 (Mss/2409 no. 54) | 23 | 5 | 28 | 0.821 |
| 2 Jan 1675 (Mss/2409 no. 144) | 730 | 149 | 879 | 0.830 |
| 2 Jan 1675, duplicate (Mss/2409 no. 156) | 752 | 134 | 886 | 0.849 |
| 13 Feb 1675 (Mss/2414 no. 73) | 215 | 40 | 255 | 0.843 |
| 28 Feb 1675 (Mss/2414 no. 34) | 260 | 17 | 277 | 0.939 (26 Dec 2026: 265 of 273, 0.971, see the third follow-up) |
| 8 May 1675 (Mss/2414 no. 89) | 267 | 38 | 305 | 0.875 |
| 11 Sep 1675 (Mss/2410 no. 40) | 827 | 108 | 935 | 0.884 |
| 1676 (Mss/2411 f. 1r-v) | 244 | 27 | 271 | 0.900 |
| **total, key v9** | **5027** | **701** | **5728** | **0.878** |

- **Strict count (22 Dec 2026, after the independent check).** The table is the strict count. `scripts/judge.py` now aligns each letter as one stream: every group of a judged line belongs to a word, so a word whose group was dropped at a line edge is a hole; the last word of a line and the first of the next may share the groups around the line end (only where the two lines follow each other in the transcription with no clear text between them), so a word broken across a line end, whether the reading writes it in halves or whole on one line, is judged with the groups on both sides; a final m is read as n only before the next half of a broken word; a reader dispute between punctuation and nothing gives no letters; where two alignments give the same count, the one whose strict words spell more groups is listed. Effect: 5,023 -> 5,027 of 5,728. 20 words became holes, where a lost group, a disputed group or a code the key lacks stands at the line edge next to the word, or where the judge had dropped a group (e.g. 20 Nov 79L l10-11 "ma-/-r", 28 Aug 169R l14-15 "es-/-ta"); 24 became strict, nearly all words broken across a line end that the earlier judge could only count as holes (e.g. 19 Jun 305L l20-21 "poder", 306L l13 "aproua-", 28 Aug 169R l12-13 "fluyr"). Every change, with the groups the word now takes: `reading/strict_count_changes_2026-12-22.tsv`. The departure marks of the thirteen readings were set again by the judge; their words, and so the English, are unchanged.

## Key v9 and held-out C12 (22 Dec 2026)

- **Protocol first** (`verification/PROTOCOL_C12.md`, FreeTSA 01:07:29 UTC): training = every passage of key v8 + the C11 letter + two further letters
  with a translation of the time, fetched from BNE Digital one page at a time (own browser tab, at least 6 s apart): 26 Feb 1676 (Mss/2411 no. 2,
  cipher ff. 7r-11r, translation ff. 3r-6v; vol. 4 images 9 R-13 R and 5 R-9 L, image 9 R stamped 7, corrected 22 Dec) and 29 Jul 1676 (Mss/2412 no. 88, cipher ff. 422r-423r, translation ff. 420r-421r). Mss/2414 no. 37
  ("fragmentos en cifra traducidos") was not fetched. Segments up to 8 letters, so that word-codes (gan exercito, nen despacho, 108 stad, van
  correo, 93 marques, 86 holanda, tros cuydado, gon flandes) receive whole words. Held-out fixed in advance: 13 Jan 1677 (Mss/2414 no. 210).
- **Order:** held-out cipher transcribed by the lead and stamped (01:17:49 UTC) before its translation was opened; each training cipher hashed
  before its translation; key v9 frozen (02:18:38 UTC; `key_build/v9/`, curation of 4 values in `curation.tsv`); then the translation read;
  manifest stamped 02:20:50 UTC and committed; measured once: **char 0.9071, best of 200 shuffled controls 0.2194, z 23.03: pass.** One reader
  only for the C12 cipher and both new training letters (a limit). Two clear phrases in the 26 Feb cipher file were first braced across lines;
  the as-hashed copy is kept beside the corrected one (`key_build/v9/training/`), and the alignment was rerun on the corrected file.
- **Effect:** every counted letter judged again against key v9, whichever way it moved: +87 words (4,936 -> 5,023); after the independent check of 22 Dec one place was set back to undecided (B034, -1) and one reading word made plain (B156, +1): 5,023 (5,027 under the strict count, above). Key v9 gives `uy` = por
  (56 of 113 training places; lla in 40), so words with uy = lla (villa, halla, aquella) became holes while por became plain; a genuine double use.
- **Which unread codes would open most words:** ranked lists with every context for the top thirty, all three targets, in
  `key_build/v9/*_ranked.tsv` and `*_contexts.txt`. For the Constable the top ones are now given by key v9 (uy, 108, gan, van, 87, tris, 93,
  81, tros, nen, 94, 86); those left (82, 101, ec, #vbar, #ploop, ~6) occur in no deciphered passage we hold.

## Follow-up of 26 Dec 2026: codes 109 (the Emperor) and 108 (the King), key v9a

Key v9 gave 109 as "stadces" and 108 as "stad", slices of the phrases the alignment met them in; the readings had *Estado* at
those places by sense, marked as holes. Key v9a (`verification/key_v9a.tsv`) is key v9 with these two values changed, and it
is now the counted key (the name key v10 stays with PROTOCOL_C13, below, which did not build one). No other value changed and
no new held-out test was run.

- **109 = S. M. Cesárea** (Su Majestad Cesárea, the Emperor). Two translations of the time: the cipher of 25 Oct 1673
  (Mss/2409 f. 117r, image 121 R line 17, both blind readers `10 . 36 109 .`, by key v9 "... antes que los tropas de [109]")
  against its translation (f. 118r, image 122 R: "antes que las tropas de S. M. Cesª huviesen empezado"; after "S. M." one
  capital with a superscript a); and the cipher of 30 Jan 1676 (Mss/2411 no. 36, image 142 R line 15, `... p 109 v ...`,
  "que se embio de [109] y no") against its translation (image 138 L line 17: "de S. Mag.d cessarea, y no hemos oydo"),
  found by the independent check.
- **108 = S. M.** (Su Magestad, the King). In the key v9 training alignment (`key_build/v9/em_v9_viterbi.tsv` against
  `pairs_v9.json`) 108 stands 23 times: 22 times on "su magestad" in the translations ("de su magestad", "ordenes de su
  magestad", "de la casa de S. M."), and once in a misaligned stretch of 26 Feb 1676 where the cipher "para que 108 las
  enuie a Ruyter" stands against "para que su magestad las embie a Ruyter". No code stands for *Estado* except gin
  (*estados*); "Consejo de Estado" is spelled out. The two are a pair: 108 the King, 109 the Emperor.

The eighteen places (sixteen of 108, two of 109) read naturally: "despacho de S. M." (19 Jun 1675, 11 Sep 1675), "las ordenes de S. M." (19 Jun 1675),
"el decreto en que S. M. nonbro a V.E." (both copies of 2 Jan 1675), "hauiendose S. M. conformado", "propuse a S. M."
(11 Sep 1675), "los despachos de S. M." (28 Feb and 8 May 1675), "de orden de S. M." and "lo que S. M. a mandado" (1676),
"ha sido absoluta de S. M. Cesárea" (1672), "se pidan a S. M. Cesárea algunas tropas" (1676).

| letter | key v9 | key v9a |
|---|---|---|
| 1672 (Mss/2409 no. 123) | 113 of 120 (0.942) | 114 of 120 as the judge counts; **113 of 119 (0.9496) with *quanto* counted once: read in part** |
| 19 Jun 1675 | 880 of 975 | 885 of 975 |
| 2 Jan 1675 (no. 144) and duplicate (no. 156) | 730 of 879; 752 of 886 | 731 of 879; 753 of 886 |
| 28 Feb 1675 (Mss/2414 no. 34) | 260 of 277 | 261 of 277 |
| 8 May 1675 (Mss/2414 no. 89) | 267 of 305 | 268 of 305 |
| 11 Sep 1675 (Mss/2410 no. 40) | 827 of 935 | 832 of 935 |
| 1676 (Mss/2411 f. 1r-v) | 244 of 271 | 247 of 271 |
| all thirteen counted letters | 5,027 of 5,728 (0.878) | 5,045 of 5,728 (0.881) |

Seen on the images: 109 plain at 121R l17, 195R l22, 2411 3R l19 and 142R l15 (where the independent checker found the last
figure close to a 3; 103 = *pays* gives no sense there). The 108 values rest on the training alignment, not on a fresh look.
Decryptions `decryption/<letter>_keyv9a.txt` (key v9 output with the two values changed); readings and translations corrected
in place; `scripts/count_all.py` counts with key v9a. The 1672 letter was then just under the bar. `scripts/judge.py` takes `[?: 27] uanto` (*quanto*) as one hole and one word read; a word
with a letter missing is one hole, so the letter is at 113 of 119 (Brice Dudout's agents, reviews of PR #4148 and PR #4213). The six holes stay (the
opening mark #vbar, a mark or a group, not settled; 27, ban and nra^ with no value; Reyna, where f stands for *que*; the
trailing 51, later read as 71). The count was checked by an AI agent that had not built it (word list by its own script; it agrees: 114 of
120, 5,029 before the 108 step). Work by AI agents for Andrew Beling.

## Second follow-up of 26 Dec 2026: the 1672 letter is read; a sign for i hidden under f; code 27

**The 1672 letter (Mss/2409 no. 123): 114 of 119 words (0.958), read.** It was 113 of 119 (0.9496). All thirteen letters:
5,059 of 5,728 (0.883); it was 5,045. Counted with key v9b (`verification/key_v9b.tsv`).

- **Line 19 ends in 71, not 51.** The two first blind readers differed (V 71?, W 51) and the crop was settled as 51 before
  decoding. The foot of the *p* of "ip" at the end of line 18 runs into the head of the figure and gives it the top of a 5.
  Two new AI readers, who saw only eight unnamed tiles of this page and knew neither the key nor the text, both gave 71 first
  and 51 second. The 1 has the shape of the 1 in 21, 41 and 81 on the same page. Key v9 has 71 = *xe* from the translations of
  the time (seven places in the training alignment: xe 3, ge 2, ie 1, se 1), so `52 p 71` gives *ui-a-xe*: "librar seis mil
  reales de a ocho para hacer su uiaxe" (viaje). The other readings the two allowed give no word (51 *ue*, 74 *iu*, 54 *bu*).
  Record: `verification/LOOK_195R_l19.md`.
- **The f with a bar is i.** The readers had written two signs as f: a plain one, *que*, and one with a bar across the stem. Twelve
  places in letters with a translation of the time give the second i or y (*conseguir*, *maxima*, *imaginaria*, *accidentes*). Two blind readers
  sorted 25 tiles, ten of these places among them, into the same two kinds without an error. On line 15, `en #fbar al` is *re-i-na*, given by the key. In the
  other letters it gives thirteen more words, among them *cuidado*, *juicio*, *paises*, and in the letter of
  11 Sep 1675 "letras ... de los correspondientes de los Coimans de cuenta de el asiento de los negros": bills from the
  correspondents of the Coimans (probably the Coymans, merchants of Amsterdam), on account of the contract for the slave trade. Record: `verification/FBAR.md`; every changed
  group: `transcription/fbar_2026-12-26.tsv`.
- **150 is a hole.** Key v9 had 150 with an empty value, so "en Flandes 150 en esto" (line 14) counted without a hole. That empty value
  came from one place in the letter of 1 Jul 1676 (Mss/2413) where it is the number ("se valga de 150 mil"). Here it is a code with no
  known value. It stands nowhere else in the counted letters. Found by the independent checker.
- **Count of the 1672 letter.** From 113 of 119: *Reina* is one hole less and one word more; *uia* and the group after it are one word,
  not a word and a hole; 150 is one hole more. 119 words with *quanto* counted once and as a hole. Five holes: the opening mark #vbar; 27 (*quanto* by
  sense); ban; 150; nra^ (*nuestra* by sense; it looks like the usual abbreviation written in clear). `scripts/judge.py`, which takes
  `[?: 27] uanto` as a hole and a word, gives 115 of 120. With the halves of words broken at a line end joined as well: 106 of 111 (0.955).
- **Code 27 stays a hole.** The maintainers asked whether a translation of the time shows its value. It does not: 27 stands
  once in all the cipher of the Constable that we have transcribed, here, in a letter with no translation. *q* or *qu* is the
  sense of the sentence and nothing more. So the letter does not pass because of 27, which is still counted as a hole. It passes
  because the key now gives two other words: *uiaxe* (71) and *Reina* (the barred f).
- **Stamped files.** The seven settled files changed today are listed as they stood before in the manifests of `transcription/bare8/`
  (19 Jun 1675: `transcription/settling/`); with the changes of `fbar_2026-12-26.tsv` and the group 51 put back they are the files of that day.

## Third follow-up of 26 Dec 2026: the letter of 28 February 1675 is read; three blank signs; 68 = ol

**The letter of 28 Feb 1675 (Mss/2414 no. 34): 265 of 273 words (0.971) from the image alone, read.** It was 261 of 277 (0.942). With the
sentence as well, 269 of 273 (0.985). All thirteen letters: 5,068 of 5,703 (0.889); it was 5,059 of 5,728 (fewer words, because blank
signs no longer count as words, and because pieces such as *su-ya* and *so-lo* are now one word). Counted with key v9c.

- **Three ornamental signs are blanks** (#vbar, #ploop, #tbar). The letter of 2 Jan 1675 survives in two copies, and where one has such a sign
  the other has a blank the key already knew, or nothing. A blank above a group cancels the group, except over plain numbers; three cancelled words of other
  letters that had been counted are now holes. The 1672 letter opens with one of the three signs, so it has one hole fewer: 114 of 118 (0.966), with *quanto* counted
  once and as a hole (`scripts/judge.py`: 115 of 119).
- **68 is *ol***. Its empty value came from the number in "año de 1668" and from an 18 misread as 68 in *Brunsuic*. The value is inferred
  from three letters without a translation of the time (*olgareme*, *no oluidando*, *me olge*), fits the order of the key (65 *al*, 66 *el*, 69 *ul*) and the writer's *olgarê* in clear (13 Feb 1675), and reads *olgareme* here.
- **Two groups corrected on the image**: *la suya* (94R l10) and *solo* (95L l1). The first blind reader had both right on 22 Dec.
- **Two words were already given by the groups**: *tamuien* (we had written *tanuien*) and *comviene* (blanks after it had been joined to it).
- **Four words stay holes in the main count** because one sign in each leaves a second shape open: *Conde*, *tenido*, *negocios*, *planta*.
- Four holes no reading of ours closes: *te-ga* for *tenga*, a *li* in the margin, *que* written twice, a 12 among the closing blanks.

Records: `verification/KEY_V9C.md`, `verification/LOOK_2414n034.md`. The settled file of this letter is listed as it stood before in the
manifests of `transcription/bare8/`. Work by AI agents for Andrew Beling; no person has checked it.

## Fourth follow-up of 26 Dec 2026: the letter of 2 January 1675 from its two copies; three signs that were six; a sign that repeats

**All thirteen letters: 5,232 of 5,583 words (0.937); it was 5,068 of 5,703 (0.889).** (5,229 before every f was looked at, see the end of this section.) The number of words falls because pieces of one word written as two holes, passages the clerk
struck out and blank signs are no longer counted. Key v9d (`verification/key_v9d.tsv`) is key v9c with twenty-one values changed or added: evidence for each in `verification/KEY_V9D.md`,
every changed group in `transcription/v9d_changes_2026-12-26.tsv`. No new held-out test was run.

| letter | strict | holes | words | share | was (v9c) |
|---|---|---|---|---|---|
| 13 Sep 1673 | 117 | 7 | 124 | 0.944 | 0.768 |
| 19 Jun 1675 | 932 | 38 | 970 | 0.961 | 0.912 |
| 28 Aug 1675 | 179 | 4 | 183 | 0.978 | 0.917 |
| 20 Nov 1675 | 466 | 22 | 488 | 0.955 | 0.925 |
| 1672 | 115 | 4 | 119 | 0.966 | 0.966 |
| 1 Feb 1673 | 25 | 0 | 25 | 1.000 | 0.889 |
| 2 Jan 1675, no. 144 | 765 | 82 | 847 | 0.903 | 0.846 |
| 2 Jan 1675, no. 156 (duplicate) | 736 | 94 | 830 | 0.887 | 0.861 |
| 13 Feb 1675 | 236 | 14 | 250 | 0.944 | 0.850 |
| 28 Feb 1675 | 265 | 8 | 273 | 0.971 | 0.971 |
| 8 May 1675 | 279 | 22 | 301 | 0.927 | 0.884 |
| 11 Sep 1675 | 864 | 46 | 910 | 0.949 | 0.892 |
| 1676 | 253 | 10 | 263 | 0.962 | 0.915 |
| **total, key v9d** | **5232** | **351** | **5583** | **0.937** | 0.889 |
| 2 Jan 1675, read in at least one copy | 750 | 24 | 774 | 0.969 | - |

- **The letter of 2 Jan 1675.** The clerk enciphered it twice, with other spellings and other groups, so each copy shows what the other must say. Where they disagreed the image was looked
  at again, and two blind readers judged 137 single groups (`verification/LOOK_2409n144_156.md`). No word was taken from one copy into the count of the other; the 750 words are
  those the key gives in one copy or both (`scripts/combine_copies.py`). The thirteen letters are twelve texts, because this one is counted in both copies in the total.
- **Three signs were two signs each**: `uy` *por* and `uuy` *lla*; `ax` *la* and `ox` *lo*; `y` *s* and `ij` *qui*. Each pair was tested by blind readers against the translations of the time
  (71 of 72, 18 of 18, 49 of 50 places agree; the 50th is a misread f). The earlier notes that a key cannot separate the two uses of `uy` are superseded.
- **A barred z or 7 repeats the group before it** (`#rep`), and `26` is *b*, not *in*.
- **Five values rest on the sense of the untranslated letters alone** (82 *gouierno*, cin *auiso*, 20: *Don*, ec *ye*, 62 *chi*). Without them: 5,193 of 5,583 (0.930), 2 Jan 1675 740 of 774 (0.956);
  the seven letters stay at 95% or more (the lowest, 20 Nov 1675, 465 of 488, 0.953).
- **1 Feb 1673**: *del* (twice) and *suplira* had been marked as departures by mistake; the groups give them.
- **Second figure, with the sentence.** Where two blind readers listed several shapes for a cut or blurred sign and only one makes sense, the letter of 13 Feb 1675 has 244 of 250 (0.976)
  and that of 8 May 1675 285 of 297 (0.960). The table does not use these (`verification/edge_look_2414.tsv`).
- **Broken words.** The table counts a word broken at a line end once per half, as every earlier count here did. Counted once per word (`scripts/count_whole_words.py`, last column), the total is
  4,793 of 5,140 (0.932) and the seven letters are still at 95% or more; the closest is 20 Nov 1675, 428 of 449 (0.953). It has no margin.
- **Slips, one rule.** A word counts only if its values spell it in the spelling of the time. Words that had been written in the reading as the slip stands (*cun efecto*, *detecion*, *hatraydo*, *parlamentease*,
  *aduitro*, *innstancia*, *imfinitos despacho*, *midios*, *casas* where the sentence wants *cosas*) and two places in no. 144 whose values make no sense there ("a su que" for *aunque*, "a se cargar" for *encargar*,
  both plain in the other copy) are now holes.
- **Independent check.** An AI agent of ours that built none of this recounted everything with its own counter, looked at 84 places on the images (50 drawn at random; it would read one otherwise) and
  read the key file against the training letters. The counts agreed. It found the slips above treated unevenly, words of no. 156 cut in the gutter but counted or passed over, contrary places for `62` and `#rep` not stated, and four signs
  misjudged against us; all are corrected in the figures here, after a second round by the same checker. A second blind look at ten doubtful groups is in `verification/doubt_look_2026-12-26.tsv`.
- **What was tried and not adopted.** `t` has no value: the two places that want *un* and the one translated *unas* are different shapes for blind readers (`verification/t_test.tsv`), so *unos* and
  *quan* (13 Sep 1673) are holes. A scan of every code for a second recurring value found no other pair of signs.

- **Every f was looked at** (the maintainers asked, PR #4301). Two blind AI readers confirm all 17 barred f as barred; 353 plain ones are plain; six signs we had as `f` are other signs (three `y`, two `p`, one barred f), and the
  sentence is better with each: *no obstante*, *los mas que se pueda*. The total rises by three words. `verification/FBAR.md`, `transcription/f_check_2026-12-26.tsv`, `verification/f_check/`.

Work by AI agents for Andrew Beling; no person has checked it. The changed settled files are listed as they stood before in the manifests of `transcription/bare8/` and `transcription/settling/`.

## Fifth follow-up of 26 Dec 2026: the letters of 13 Feb, 11 Sep 1675 and 13 Sep 1673 looked at once more

| letter | before | image and key alone | with the sentence as well |
|---|---|---|---|
| 11 Sep 1675 (Mss/2410 no. 40) | 864 of 910 (0.949) | **865 of 911 (0.9495)** | 872 of 911 (0.957) |
| 13 Feb 1675 (Mss/2414 no. 73) | 236 of 250 (0.944) | **235 of 250 (0.940)** | 244 of 250 (0.976) |
| 13 Sep 1673 (Mss/2408 f. 50) | 117 of 124 (0.944) | **117 of 124 (0.944)** | the same |

No key value changed. All thirteen letters: 5,232 of 5,584 (0.937). The tables above keep the earlier figures.

**The rule for the two columns.** From the image alone, a cut or blurred sign counts only if no other shape the readers named has another value in the key. In the second column it also counts when the readers' shapes were
listed without knowing the text, the key does not rest on that place, and one shape alone makes sense. The second column never repairs a slip of the clerk or fills a lost group.

- **Words gained.** *yo* and *de* (11 Sep, 124R l13, l15) stand on either side of a passage the clerk crossed out; `scripts/judge.py` had taken the struck groups nobody can read (`~??`) for unread signs. That changes no other
  letter. *y* (124R l16): the stroke after it is the tail of the *f* in the line above, two blind AI readers are certain. *que* (125L l22): the sign after the bracket is `f`, so *enuarazo (que puede atraher*, not
  *enuarazos puede*. *a* and *preuenir* (13 Feb, 221R l6 and 221L l9): `17` and `en`, "fairly sure" for both blind readers (`verification/tails_look_2026-12-26.tsv`); the checker agreed.
- **Words given up.** The checker found cut signs treated unevenly. By the rule above *partencia*, *alguna* and *huuiera-* (11 Sep, 125L l1, l5, l10) and *se*, *a-* and *cu-* (13 Feb, 221L l6, l17, l19) are now holes in the first count.
- **What the second column adds.** 11 Sep: *partencia*, *alguna*, *huuiera-*, *corientes* (124L l22, `in` or `m`), *Estados* (125L l12, `gon` or `gin`), *canpo* (126L l3, `am` or `om`) and *V.E.* (125L l23, `12` and a cut figure).
  13 Feb: *se*, *a-*, *cu-*, *sa-*, *poder*, *ellos*, *es-*, *pre-*, *esta-* (`verification/edge_look_2414.tsv`).
- **`20:` *Don* has outside evidence after all.** It was listed among the values that rest on sense alone. The translations of the time give it: *Don Pedro* (`20: em 20 on`, 11 Mar 1676, Mss/2411 image 220R l10, with a plain `20` *d*
  inside *Pedro*) and *Don Manuel de Lira* twice (`20: ap ul 66 36`, 26 Feb 1676, images 10L l8 and 12R l25). The two points are on the page at all three; our training transcription had left them out.
- **Four values still rest on sense alone** (82 *gouierno*, cin *auiso*, ec *ye*, 62 *chi*). Without them the total is 5,208 (0.933) and 11 Sep 1675 is 859 of 911 (0.943).
- **13 Sep 1673.** Its seven holes are clear signs that do not spell the word (`ix am` for *Lira*, `ib` for the end of *uoluntaria*, `20` with one point for *Don*); both readers confirm the two they were shown, `am` and `ib`. Only
  another copy or a decipherment of the time could close them.
- **Check.** An AI agent of ours that built none of it recounted both letters with its own counter (same totals as the judge, before the words above were given up), looked at 40 counted words drawn at random (all as transcribed) and at
  the places in dispute. No person has checked the readings.

## Remaining gaps

The three letters of Mendieta, 197 holes:
- about 140 words at line ends under the fold - blocker: needs-physical-access
- words with a sign without a value, or that the key does not spell - blocker: open-codes

The Constable's thirteen letters:

352 holes in the 5,584 counted words (key v9d), sorted by `scripts/hole_causes.py`. Outside blockers only:
- 174 words with a sign that is lost, cut in the gutter, or left open by the ink between shapes with different values - blocker: needs-physical-access; a sharper, gutter-safe image or the volume. 105 of them are in the
  two copies of 2 Jan 1675, where the other copy usually gives the word. The passage inked over in Mss/2410 no. 40 (f. 124r, lines 13-15) was cancelled by the clerk and is not counted.
- 16 words with a clear sign or code that has no value (27, 29, 92, 150, i, iz, con, ben, ae, min, cancelled or abbreviated signs) - blocker: open-codes. Each stands once or twice and in no
  letter with a translation. Every translated Constable item in Inventario VII has been looked at (`key_build/v9/inventario_translated.tsv`): all are in the key except three fragments that hold none of
  the missing codes (`verification/C13_RESULT.md`). What would settle them: a decipherment of the time of the bare letters, or a key sheet; none is listed.
- 47 words cut off - blocker: needs-physical-access; the clear groups give only the beginning or the end, or nothing (*con-ce-r-ni-en-te* at the page edge of no. 156): the rest is past the edge of the page in the image, or the clerk left it out;
  the volume or a gutter-safe image would show it; 33 are in the two copies of 2 Jan 1675.
- 115 words not spelled by their clear groups - blocker: open-codes; the groups have values, but the values do not spell the word (*su-p-li-ci-do* for *suplicado*, *ca-n* for *con*, *orden-s* for *ordenes*):
  slips of the clerk, or a second value nothing outside the letters can show. Another copy would settle them; only the letter of 2 Jan 1675 has one.
- `25` *m* / *ta* - blocker: open-codes; it still has two uses in the training letters.

## Work still open (ours)

- The remaining `y` of the counted letters were not each looked at again for the wide sign `ij`; 15 drawn at random were all narrow. The key v9 decodes of the letters with a
  translation have not been made again with key v9d.
- The Count of Monterrey's letters (`targets/monterrey1674`, `targets/monterrey1675`) use related ciphers: look there for the same look-alike signs and the repeat sign.
- **How the 92 undecided reader places were handled, disclosed.** They were looked at again on whole-line crops (`transcription/bare8/dec2.tsv`,
  `dec2_map.tsv`) at about 01:04 UTC on 22 Dec, after the nine letters had already been decoded and read with key v8 (commit 303f9018f8b,
  00:49 UTC); this second look was not stamped. 53 were decided and 39 stay undecided (counted as holes unless both readings give the same
  value). An independent blind check of 15 of the decisions (output/constable_check9_2026-12-21) found one, Mss/2414 no. 34 f. 95L l13
  (38 or 58), that the image does not settle: it is now undecided (`transcription/bare8/dec2_map_checked.tsv`; the stamped
  `dec2_map.tsv` is kept unchanged; the rebuilt files were stamped by FreeTSA at 03:08:46 UTC, `transcription/bare8/MANIFEST_bare_settled_3.sha256`), and "tenido" there is a hole. At Mss/2409 no. 156 f. 275L the checker's call "no f before the gutter"
  was withdrawn on a recheck: V's f is the first sign of line 2 (same shape as the f on 274R l.2, read f by both readers), so the
  settled file keeps "37" at the end of line 1 and "f il ..." on line 2, as reader V had it; the f reads "que" (looked at on the image by the checker and by the lead, 22 Dec). Manifest 3 and the map it
  stamped (`dec2_map_checked.tsv`) are kept unchanged; the correction is in `transcription/bare8/dec2_map_checked2.tsv` (read first by `apply_bare.py`), and the
  rebuilt no. 156 files, that map and the script were stamped by FreeTSA at 06:17:53 UTC (`transcription/bare8/MANIFEST_bare_settled_4.sha256`).

## Key v10 and held-out C13: not run (22 Dec 2026)

PROTOCOL_C13 (`verification/PROTOCOL_C13.md`, FreeTSA 02:59:17 UTC; the "about 03:35" written inside it is wrong) fixed the held-out
before any fragment page was fetched or opened. None of the three fragments could be held out (no. 37 has no cipher; no. 79 and no. 18
carry their translation in the margin beside the cipher) and none holds a code that key v9 lacks, so key v10 was not built and **key v9
stays the counted key**. No. 79 decoded with key v9 gives its marginal translation almost word for word (a confirmation, not a test:
the margin was seen first). It is not fully read: an independent recheck corrected two signs (`fragments13/F0703_cipher_checked.tsv`:
`eb` for `ep`, and one group at the page edge unsettled), and two words still differ from the margin. Details: `verification/C13_RESULT.md`.

## Maintainer review, round 5 (3 Dec 2026, PR #1218)
Integrated from PR #1218 (Andrew Beling), after PR #1217, by Claude (AI agent) for Daniel Bourdeau, maintainer review
(round 5):

- **Checked.** `sh scripts/check_all.sh` reproduces every derived file; `tools/holdout/check.py`: valid (C1 passed,
  C2 missed, the miss stated first above); the 13 Sep 1673 count (70 strict words of 147, 0.476) recomputed with
  `scripts/count_reading.py`; `_check_profile.py`: valid.
- **English translations** written in review (`translation/0911.md`, `1009.md`, `1025.md` from the translations of the
  time; `translation/0913.md` from the draft reading).
- **Reading reviews**, by Claude (AI agent) for Daniel Bourdeau: **A** for 11 Sep 1675, 9 Oct 1675 and 25 Oct 1673
  (texts of the time). The 13 Sep 1673 draft reading is **decoded, not read** (decided 3 Dec 2026, maintainer's delegation): its
  second half builds in part ("se vieron en el consejo [los] despachos tocantes a este punto ... pues se opone tan enteramente
  a ..."), its first half does not, 70 of 147 words read strictly (0.476), and it rests on key v2, which missed its 1673 test. It
  gets no reading review and is not counted as a reading.
- **Credit.** Brice Dudout keeps the `new cipher` credit as finder of lead 2253 (issue #254), re-issued as lead 3981.
- **Write-up held** (Status: in progress): the 1673 code comparison, the Constable's other translated letters and the
  bare letters are untried and have no outside blocker.

## Transcription doubts

- 26 Feb 1676 (key v9 training, Mss/2411 no. 2), image 12 L line 17, group 10 - read: `in` or `en`, open; checked: image, decode; key v9 gives ri for one and re for the other; one reader; the image does not settle it (training only, no effect on the count).

13 Jan 1677 (C12) and the 26 Feb and 29 Jul 1676 training letters were read by one reader (the lead); an independent blind check of 82 of their groups found none wrong and one unsettled.
- f. 119r (C3), `ax` / `ox` - read: `ax`; checked: image, decode, transcription; key v9 has `ax` (lo) and no `ox`; reader C wrote `ox`, reader D `ax?` in four places; at this resolution the first letter is not decided; named `ax` as in C2 (checked: image). Line 5 "37 6" / "376" and line 12's closing signs (#dbar, #abar, #cbar, a flourish) as reader C read them (checked: image, undecided).

Naming rules:

- marks above i-groups - read: the ordinary i-dot, dropped; checked: image, decode; key v9 has values for `ip` and `id` and no marked form; reader A writes marks above i-groups (`ip^`, `id^`); the C2 settler found them to be the ordinary i-dot. Marks above are dropped throughout.
- `ax` and `ox` (since 26 Dec 2026) - read: two signs, *la* and *lo*; checked: image, decode; this supersedes the `ax` / `ox` entry above, reader C was right. `verification/KEY_V9D.md`.
- `or` / `er` - read: `or` in the four training places looked at; checked: image, decode; key v9 has both, `or` lo and `er` le; the readers often differ; in training the lead agent read `or` on the image in four places.

The barred c (€-like) is `#cbar` in reader A's names and `e` in reader B's; unified to `#cbar` where they align.

## Checks

- Follow-up of 6 Dec 2026: `sh scripts/check_all.sh` step 8 rebuilds key v3 (identical), the settled f. 119r text, holdout and reference files, the v3 decodes and aligned table, verifies both v3 manifests and recounts the key v3 reading; `tools/holdout/check.py`: C3 ok (order shown by the local commits and the FreeTSA stamp); `_check_profile.py`: valid; `_check_writeup.py --gate`: 0 new violations. **Cold check of the 6 Dec additions:** an AI agent of ours (Claude Opus 5.5) that built none of it, on 6 Dec 2026 about 02:58-03:15 UTC, reran every script twice on copies (check_all.sh, build_key_v3.sh, compare_1673.sh, c2_posthoc.py, measure.py as a dry run on C3; all identical to what is shipped), verified every FreeTSA stamp against its manifest with the CA chain, recounted every figure, and checked about 300 groups on the images (no settled group found wrong; the differences are the shape ambiguities listed under `## Transcription doubts`). Verdict: ready with fixes; the fixes (this proposal kept apart from the recorded class, the settler disclosure, wording) are applied in this version. No page exists yet, so `_check_terms.py` has nothing to check.

- `sh scripts/check_all.sh`: every derived file reproduces from the raw readings.
- `sh scripts/build_key.sh`: rebuilds key v1 and key v2 with every code and value the same (85 and 139 codes, 0 differences).
- **Cold check.** An AI agent of ours (Claude Opus 5.5) that did none of the work checked both folders from the commits alone on 3 Dec 2026, about 07:20-07:50 UTC: it reran `check_all.sh` and `build_key.sh` twice, the four checkers and `_validate.py`; recomputed the four held-out scores with measure.py's own functions (all agree to 4 decimals), the stamp order and imprints, and the counts; and checked five places on the images (four agree; one bare-letter line favours reader B at two groups already marked as disputed or unread). Verdict: ready after fixes. Its 20 points (times, stamp wording, missing Escalation and registry lines, the miss not first in the Constable folder, counts, an over-sure "Oran") are fixed in this version.
- **Independent check of 22 Dec 2026 (after the profiles and translations were brought up to date).** An AI agent of ours that built none of it reran the count scripts and reproduced every count; compared the profile with these NOTES field by field and the new English with the counted Spanish word by word. Its corrections to the profile, the English and these NOTES are applied. It also found that the word judge (`scripts/judge.py`) counted a few words at line edges and at broken words as given by the key where the key does not spell them (e.g. 20 Nov 1675 79L l10-11 "ma-/-r", 28 Aug 1675 169R l14-15 "es-/-ta"), and estimated about 5,012-5,015 of 5,728. **Corrected the same day** by the strict count (under the table in `## Follow-up of 22 Dec 2026, second part`): 5,027 of 5,728 (0.878). It is higher than the estimate because the words broken across a line end, which the earlier judge could only count as holes, are now judged with the groups on both sides.
- **Independent rerun of the strict count (22 Dec 2026).** An AI agent of ours (Claude Opus 5.5) that built none of it reran the count scripts and the 1674 merge and checked every letter with a verifier of its own (its own token preparation, key lookup and alignment): no strict word is left unspelled by its groups, every group of a judged line is taken exactly once, only the last word of a line and the first of the next share groups across a line end, and its own optimum equals the judge's count in every letter. It checked every 1674 and 1675 change and 27 of the Constable's against the reading, the transcription and the key and found them right under the rule; several are same-count swaps chosen by the tie-break, none a net gain. It reproduced 5,027 of 5,728. It also noted two runs that cross a line end where clear text lies between the two lines but the transcription leaves the clear rows out (20 Nov 1675 80L l11 to 80R l10; in 1674 the merged files drop clear rows, so the rule cannot see them); only null groups cross there and no count changes. `sh scripts/check_all.sh` passes: its step 2 now applies the five third calls of 22 Dec to the rebuilt 13 Sep 1673 transcription (`scripts/apply_decisions.py`, `transcription/0913_decisions_2026-12-22.tsv`) and checks the key v2 and key v3 decodes of 3 and 6 Dec against the transcription before those calls; it had stopped at step 2 since 22 Dec.
- Checkers on main at ea8775f5dc plus this commit: `tools/holdout/check.py`: valid; `_check_profile.py`: valid (5 unknown fields); `_check_terms.py`: 0 hits; `_check_writeup.py --gate`: 0 new violations.

## Files

- Follow-up of 6 Dec 2026: `reading/compare_1673_1675.md`, `key_build/compare_1673/` (alignment tables, from `scripts/compare_1673.sh`), `scripts/anchored_align.py`, `scripts/c2_posthoc.py`, `scripts/build_key_v3.sh`, `scripts/build_pairs_v3.py`, `key_build/pairs_v3.json`, `verification/` v3 files (protocol, key v3 and its table, manifests and stamps, the two readings of f. 119r in `heldout3_readings/`, disputes, decisions, settled text, holdout and reference, RESULT_v3.json), `decryption/0913_keyv3.txt`, `decryption/1025ps_keyv3.txt`, `reading/0913_reading_keyv3.md`, `reading/0913_aligned_keyv3.tsv`, `translation/0913_keyv3.md`.

- `transcription/raw/`: two blind readings of the training letter (cipher and translation) and of the 13 Sep 1673 letter. Held-out readings in `verification/heldout_readings/` (C1) and `verification/heldout2_readings/` (C2).
- `transcription/`: settled training cipher, disputes and image decisions, translation of the cipher part; settled 13 Sep cipher and disputes.
- `key.tsv`, `key_build/`, `verification/`, `decryption/0913.txt`, `reading/`, `validation.tsv`, `scripts/` (as in `targets/monterrey1675`, sent in a separate pull request).
- Night of 26 Dec 2026: `verification/key_v9d.tsv`, `KEY_V9D.md`, `LOOK_2409n144_156.md`, the tables of the blind tests (`uy_split_test.tsv`, `ax_ox_test.tsv`, `y_ij_test.tsv`, `barred_sign_test.tsv`,
  `t_test.tsv`, `look_2409n144_156.tsv`, `edge_look_2414.tsv`, `doubt_look_2026-12-26.tsv`, `tres_tris_tros_look_2026-12-26.tsv`), `decryption/*_keyv9d.txt`, `transcription/v9d_changes_2026-12-26.tsv`, `scripts/combine_copies.py`, `scripts/decode_settled.py`, `scripts/hole_causes.py`.
- Rounds of 20-22 Dec 2026: keys v4-v9 in `verification/key_v*.tsv` (key v9 counted; `key.tsv` stays key v2), their builds in `key_build/v7/`, `v8/`, `v9/`; held-out tests C4-C12 in `verification/` (protocols, manifests and stamps, RESULT files); the thirteen bare letters in `transcription/*_cipher_settled.tsv` and `transcription/bare8/`, `decryption/*_keyv9.txt`, `reading/*_reading_keyv9.md`, `translation/<letter>.md`; the counts by `scripts/judge.py` and `scripts/count_all.py`; the words whose judgement the strict count of 22 Dec 2026 changed, in `reading/strict_count_changes_2026-12-22.tsv`.
- Removed on 22 Dec 2026 at the maintainer's request, replaced by key v9 and in the git history: the readings and decodes with keys v7 and v8, and the alignment output of keys v5 and v7 (`em_v5*`, `em_v7*`). No time-stamped manifest names them. To make the alignments again: `SEED=key_build/seed.json LMAX=4 P0=0.2 python3 -I scripts/em_align2.py key_build/v7/pairs_v7.json OUT/em_v7 40` (key v5: `key_build/pairs_v5.json`); `key_build/v7/ctx7.py` reads that output. The keys, their tables and curation stay.

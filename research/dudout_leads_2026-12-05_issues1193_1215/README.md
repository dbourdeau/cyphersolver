# Brice Dudout, issues #1193 and #1215 (3 Dec 2026): leads and where every point is recorded

Recorded 5 Dec 2026 (maintainer review, round 13) from the issue text only: none of the contributor's files (K3 key,
transcriptions, protocols, TSVs) reached the repository, and no image was opened here. Everything below is his report.
`candidates.json` holds seven rows (merged into `research/leads.json` as 4015-4021): TKUA unit 261375 letter B and
two bare sheets (issue #1193), and the pointers of issue #1215 notes 2-4 and the closing notes (Osuna 3911018 and
Peñaranda 3939341 EXISTING; Grana 9 Apr 1650 open; Ronquillo 1675; Khevenhüller 1623; Ancel 1612). Letter A of
unit 261375 is not a lead: its clear copy is in the same unit.

## Where each point of issue #1215 stands

| Note | Subject | Recorded in |
|---|---|---|
| 1 | AGS PTR,LEG,52,191 holds more than Cg.3 | `research/pares_ags/README.md` (PR #1267, earlier) |
| 1a | Six corrections to the Cg.3 key used for Chantonnay (Besançon, Ms Granvelle 52-55): clo = frontera (Florencia = cla), gru = observancia (todo = pru), sol = resolución, ot = ple, am = cru, nol = religión (anomalous, reading keeps "y"); θ+ = mm; four codes confirmed (=49 cardenal, nem reyno, mir Roma, tran Ungría); f. 199 308/323 groups sure (95.4 %), Notes 971/1,017 (95.5 %); "K7" key not measured; TSV of the printed table "on request" | Here only: there is no Chantonnay target in the repository (the Chantonnay letters are not a target folder), so no key to correct; the TSV was not sent. The table of the sheet and these six differences wait for his PR with K7 |
| 2 | PARES 3911018 (Osuna: Philip III 1616-20), 3911330 (Philip IV to Castel Rodrigo, 28 Aug 1642: K4b decodes 42 % of tokens at 0.930 character precision, p99 of controls 0.687, so the "Genoa 1643" table already served in 1642; extra values g = a, 17 = l, 138 = despacho, 222 = Roma), 3911325 (Philip IV to Siruela, 12 Dec 1644: K3 scores 0.500 against p99 0.451 on 16 lines, probably the K1/K3 family; nine pages of cipher, seven of plain copy) | Lead 4016 for 3911018. 3911330 and 3911325 are key evidence for catalogue 730/747 (already in `research/sweep_2026-11_spain_nobility_aca/screen.json`); nothing in a catalogue entry changed (catalogue.json is not edited by hand) |
| 3 | Ronquillo to Balbases 1675, two systems; Balbases 1677 key does not fit (0.06-0.14 against controls 0.20-0.27); draft key A of about 70 values (self-score 0.63-0.84, controls 0.27-0.54); 25 Mar passage held out | Lead 4019 |
| 4 | Peñaranda 1649 (K2, EXISTING), Grana 9 Apr 1650 (open), Luque "Tabla para descifrar" (PARES 3993075: syllabic table of K2 type, different table, nomenclator 113-529, reads neither the Peñaranda nor the Grana cipher) | Leads 4017 and 4018; 3993075 is already in `sweep_2026-11_spain_nobility_aca/key_leads.json` |
| 5 | matignon1586c3: reading v4 with an independent reading by Fable folded in (632 sure / 62 probable / 23 restored / 36 unresolved = 95.2 % against v3 641 / 35 / 11 / 59 = 92.1 %; status stays decoded, not read; five Fable proposals rejected) | `targets/matignon1586c3/NOTES.md` (new section, his report; the v3/v4 files are not in the repository) |
| 6 | Catalogue 3900 (Wellcome MS.105): Fable's sign inventory, nothing read (0 %), flyleaf 20-21 signs, f. 101v col. 2 eight groups (44 tokens, 12-13 shapes), natural-order alphabet negative (36 variants), "ypd / ypo" maybe xpc / xpo | This file only (catalogue.json is not edited by hand; no target folder exists for 3900) |
| 7 | Lead 1171 (Terlon to Christina, 24 Jan 1671, Montpellier H 258, despatch B): letters read by sense 409/444 -> 410/444 = 92.3 % (371 sure, 39 probable, 15 restored, 19 unresolved), words 92/98; `{39}` at 394\|g\|2 read as 54 (= d) by Fable, probable, "39 = d" not added to the key; "je pretands" and the "?cate" readings rejected; best case 421/444 = 94.8 % | This file only (a lead row; its text is not edited by hand) |
| 8 | Catalogue 582 (Mörmann, Vienna 1730-35): one-part code key of about 160 entries (45 sure, 49 probable), core an independent Fable reading of 11 Nov; held-out test 14 Nov on Wien 227 views 085R-095 (211 groups): rank 1/201, z = 4.82; 1061 = lettre (probable) after la/une, checked on every place, clerk's own use at Wien 226/31; about 25 % of cipher words read by sense, read in part; wanted: the finding aid's cipher table or more glosses in Wien 227/096-146 or Wien 239 | This file only (no target folder exists) |
| 9 | Egerton MS 2550 is on DECODE as R3053-R3105 (metadata only seen): R3071 = f. 31 (The King; Sir Edward Nicholas to Ormonde), R3076 = ff. 36-37 (BL catalogue files f. 36 under Ormonde, DECODE gives it to Nicholas writing to others: check the image), R3069 = f. 29, R3072 and R3073 = f. 32r/v (enciphering and deciphering tables); no key in `targets/charlesi`, `rupert` or the 1634/1678 Ormonde targets fits ZSW 554/1 (0 or 1 of 12); a test protocol was frozen and timestamped (RFC 3161) before looking at R3071 | This file. Leads 861 and 1141 say "not on DECODE": that is now contradicted by his report of the metadata (not checked here); the two rows' text is not edited by hand. R3053 already appears in `research/vetting_2026-10/in_L01.json` and `catalogue.json` |
| 10 | `gordonmudir1884`: probable date 16 Muharram 1302 = 4/5 Nov 1884 (steamer Bordeen); address "Mustafa Pasha Yawar"; "بختم غوردون" makes the sheet a copy; Slatin's letter (Hake App. R p. 520) and the Mahdi's list (App. U p. 528: "the cipher dated Sept. 22, 1884, sent to Mustafa Jawer") bear on the system; closing "حال حضورهم لنا" | `targets/gordonmudir1884/NOTES.md` (new section, his report, not checked here) |
| later | R10024 on PARES and printed in Gayangos 1875; Φ = m against the hooked sign; Adrian's 1520-21 code is another system | `targets/ayala1516/NOTES.md` (R10024 line since PR #1267; the Φ point now added) |
| later | Khevenhüller 1623, Ancel 1612 (Tiroler Landesarchiv) | Leads 4020 and 4021 |
| later | `bernstorff1917`: the pencil correction "6064 5756" above "5965 4003" (groups 429-430, NARA RG 59 763.72111/4443, M367 roll 166, sheet 2, row 10) | `targets/bernstorff1917/NOTES.md` (new section) |

## Issue #1193 (unit 261375): what stands

The maintainer's request of 3 Dec (a PR with `candidates.json`, the README, the two transcriptions of letter A, the
frozen numbers of letter B, K3 with its evidence counts, the protocol and the stamps) has not been met. Reported
without the files: K3 about 70 homophone values and about 75 codes; corrections to the earlier key (82 = g, 77 = f,
69 = b, 58 = u, 7 = p; 30, 45, 80 nulls); three failed pre-registered tests (0.723 / +0.243; 0.690 / +0.252; 0.755 /
+0.329 against the 0.85 / +0.30 bar). The unit-261383 pages v358g, v360d, v361g and v365g are in K3 (see
`../dudout_leads_2026-12-04_charisius1659/README.md`).

Brice Dudout (with AI agents, Claude); recorded by Claude (AI agent) for Daniel Bourdeau.

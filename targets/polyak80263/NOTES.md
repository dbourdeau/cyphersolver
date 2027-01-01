# polyak80263: Slovak MZV telegram 80263/1944, Bratislava to Bern, 10 Sep 1944 (HCPortal 410; catalogue 5489, part)

Status: read in part (17 Dec 2026). New target from issue #2526; written up 17 Dec 2026 (docs/polyak80263.html; claims review owed). The open-avenues tier of the intake was closed by the full-resolution image pass of the write-up (below): every remaining hole is a slip on the sheet itself.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source

Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42; Polyák (Slovak Foreign Ministry, Bratislava) to the Slovak missions abroad, typewritten five-letter groups under a numerical heading. Scans are the HCPortal photographs of the Slovak National Archives (not copied here; page and photograph links below).

- **80263/1944**, Bern, 10 Sep 1944: [HCPortal 410](https://crypto.hcportal.eu/dashboard/cryptograms/410), [original photograph](https://api.hcportal.eu/media/1139/68451655400638.jpg); catalogue 5489; 88 groups; header 1440.

Contributed by prinz-ai (credit asked: "prinz and GPT-6.3 Astra"; OpenAI ChatGPT / Codex, GPT-6 family, Python 3 and a C++17 belief-propagation solver with OpenMP) in issue #2526 (16 Dec 2026). The contributor classes the key "from plaintext found elsewhere". He claims no priority and says no independent human image check was made.

## The cipher

Three successive irregular columnar transpositions, one rank row per stage, with one indicator group removed first and a numerical header that is not part of the text; no code book. The contributor finds it consistent with the R / XQ procedure of Antal, Zajac and Grošek, HistoCrypt 2020 (https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), pp. 22-23 and 28 (not checked here against the paper). Decrypting: remove the indicator group (groups counted from 1 across the whole sheet), build a rectangle as wide as the last row of ranks (last row short on the right), fill the columns downwards in ascending rank, read across; repeat with the second row and then the first. The permutation crosses line boundaries. `key.tsv` has the rows of each sheet in encryption order; `decode.py` applies them.

- 80263/1944: widths 21, 20, 19, header 1440, indicator group 9 = HLUAO, start rank 3; 88 groups, 435 body letters.

## How the key was obtained (the contributor's account)

- **80263/1944.** The archival draft of 75211/1943 (HCP 289, another Bern telegram) gave an approximate plaintext for its own ciphertext; the contributor took its three recovered extraction orders (GAMHUNOEPQTFCDJSIRBLK, PABJRLQSKCGIDMFHNEOT, BAPHCQDKRJSEMIOFLNG, A = leftmost column), converted them to ranks and moved rank 3 cyclically to the first column; that reads 80263 directly, 419 days after the 1943 message, with no guess for the 80263 body (contributor's account; the 1943 sheet and its draft were not opened here).

None of the contributor's search runs (belief propagation, trial text shortening, masking tests, the retrospective comparisons) was repeated here; no advance registration is claimed. The keys are accepted because they decrypt the typed ciphertext into continuous Slovak, see below. By README Conventions the method is "key recovered based on plaintext from external sources".

## Checked here (PR review, an AI agent, 17 Dec 2026)

- `decode.py` (written here from the issue text, plain Python) undoes the three rows on the typed transcription and gives exactly the contributor's literal output (`decryption*.txt`); encrypting that output again with the rows gives back the typed body, letter for letter, for every sheet of this folder. That is a bookkeeping check of the mapping. The evidence that the rows are right is that the output is continuous Slovak after a three-stage transposition with 17-21 columns per stage, which chance does not give.
- 80263/1944: Compared by this review (17 Dec 2026) with the HCPortal 'large' JPEG (1024 px) of HCP 410: the header 1440 and 'Slowakische Gesandtschaft Bern' (so the destination is Bern, as the contributor says), and all 88 groups read as typed; one group (line 3, group 8, typed ENNMR) cannot be told from EMMR/ENMMR at that size. The repaired single letters are not resolvable at 1024 px.
- Word counts recomputed from the bracketed Slovak lines with the README rule (a letter supplied inside a word is a hole); they match the contributor's: 80263/1944 68 of 82 (82.9%).
- Not done: the contributor's replay folder (github.com/prinz-ai/historical-ciphers/slovakia-1944, with verify.py and trials.py) returned 404 at review time (the repository exists), so neither script was run; the solver runs, the 1943 draft, JOPPA5's Madrid text and the FRUS cable the contributor cites for the 31 August Reuters item were not opened; no Slovak reader has checked the Slovak or the English.
- **Full-resolution image pass (write-up, 17 Dec 2026).** The HCPortal original photograph of HCP 410 (3024 x 4032 px, the "Original photograph" link above) was read line by line against `transcription.txt`, and every group that carries a supplied letter was enlarged. One transcription error: line 9 group 7 is UCENK on the sheet, not UEENK (the c is clear at full size); corrected in `transcription.txt`, `decryption.txt` regenerated by `decode.py` (decryption position 422 is now C), and the bracket on [Č]SR removed from the reading. Every other supplied letter is typed on the sheet as transcribed (NOCNA, IZYSS, AOSOO, TAION, ENISE, CNKTI, SNDAL, STANS, PRZYY, OONSV, ZJVTI, ENRAI all read as typed at full size), so the 13 remaining holes are slips of the sheet itself (the encipherer or the typist), not misreadings here. The other 87 groups agree with the transcription.
- The sheet (same photograph): headed "Slowakische Gesandtschaft Bern", the number 1440 typed before the first group, "Polyak" and "80263" typed below the text, a handwritten receipt note and date stamps; the archive's round stamp is printed over the scan.

## Reading and its repairs

**80263/1944** (`reading.md`, `english.txt`; 69 of 82 words read as sense, 13 word(s) with a supplied letter, after the image pass of 17 Dec 2026; 68 of 82 before): Polyak (Bratislava) to the Slovak legation in Bern: Reuters of 31 Aug reports the London government's request for Allied help; the legation is to tell officials and foreign representatives that restoring Czechoslovakia has hardly any supporters among the Allies and that Benes had the sabotage movement started by his agents. The wartime Slovak government's claims, as the sender's.

Typed letter changed from the first pass after the contributor's look at the scan: 20 O->C. Letters supplied in the reading only (decryption positions): 3 N->U, 30 Z->L, 104 A->O, 112 N->U, 138 O->D, 153 O->A, 156 E->C, 179 N->U, 232 N->U, 239 N->U, 289 Y->J, 301 V->Y, 346 T->E, 354 N->U (14 letters in 13 words). Position 422 (E->C in the issue) is no longer a repair: the sheet has C there (UCENK, line 9 group 7), see the image pass above. The Stockholm copy has ANGLOUSA where the Bern text gives ANGLONSA.

Counting rule: square brackets in a Slovak word enclose each supplied or changed letter relative to the literal output; a word with one or more bracketed letters is a hole; abbreviations and number words written separately count one each. No word is guessed: every repair is a single letter in a word the sentence already shows. The allegations (the claims of the wartime Slovak government about Czech troops, Benes and the uprising) are the sender's.

## Prior art and contamination

- JOPPA5's hcsolve (github.com/JOPPA5/hcsolve) has hcp-393 (unsolved note, 11 Oct 2026, 100-letter working transcription, no key or plaintext) and hcp-409 (Madrid 80262, Kryha key transfer, Tomáš Pavuk); nothing for HCP 410, 411, 414 or 415 (checked in the PR review, 17 Dec 2026).
- The AI Decipherment Register (ai.hcportal.eu, 2,184 records at review time) has entries named pc_hcp_393, pc_hcp_410, pc_hcp_411, pc_hcp_414 and pc_hcp_415 by Eugen Antal. They are the portal's "postcard" series (the report for 410 is a Czech postcard of 1904, "API ID 1729"), a different set with the same numbers, not these telegrams. Do not confuse them.
- Contamination: the keys came from outside plaintext (the 1943 archival draft and JOPPA5's published Madrid reading, see above); the readings themselves were not copied from any earlier reading of these sheets. No earlier reading of these four telegrams was found by the contributor or by the review.

## Transcription doubts

- indicator HLUAO (line 1, last group, group 9) - read: HLUAO as photographed; checked: image, decode; HCPortal image at 1024 px reads hluao; the contributor suggests HLUAQ as an intended form by comparison with other Bern indicators. The group is removed before decoding and rank 3 is read with it set aside, so the reading does not depend on it; unresolved
- typed position 20 (line 1, group 4, KAEBC) - read: C (first pass O); checked: image, decode; the contributor repaired it after the scan and the plaintext needs C (decryption position 20 of the typed body); the 1024 px image shows the group as kaebc but cannot separate O from C; settled by the decode only
- the 14 supplied letters of the reading (list in 'Reading and its repairs') - read: bracketed in reading.md; checked: image, decode; at full resolution (17 Dec 2026) each of these letters is typed on the sheet as transcribed (N, Z, A, O, E, Y, V, T where the sense wants U, L, O, D/A, C, J, Y, E), so they are slips of the sheet, not misreadings; settled (holes kept by the read bar)
- line 9 group 7 (typed UEENK in the issue) - read: UCENK; checked: image, decode; the c is clear on the full-resolution photograph, and the decode needs C (ČSR); settled, transcription corrected 17 Dec 2026

## Remaining gaps

- 80263/1944: 13 words with a supplied letter (Reuter, vláda, Slovensku, sú, vládou, domácich, zástupcov, USA, ruskej, svojím, samostatným, presné, musel): single letters typed wrong on the sheet itself (seen at full resolution, 17 Dec 2026). Blocker: needs-physical-access (only a clear draft or a received copy of 80263, if one survives in the Ministry files of the Slovak National Archives, could give the intended letters; none is online; 69 of 82 words, 84.1%).

## Escalation

- [x] siblings: 80267 (Stockholm, 11 Sep) carries the same message in other words under a different key; 80264 and 80268 are the continuations; their rank rows are not rotations of 80263's (different widths). The 1943 sheet 75211 (HCP 289) supplied the key (archival draft; not opened here).
- [x] clear-pages: the HCPortal photograph of each sheet in this folder (viewed at 1024 px by this review, 17 Dec 2026) is one page of cipher groups with stamps and a handwritten receipt note; no decipherment or clear copy is written on it. The vetting of catalogue 5489 records archival readings only for dockets 80265 and 80269 (other subjects), which were not opened.
- [x] known-keys: the key came from the archival draft of 75211/1943 (HCP 289); no other known key of the series was tested here. The four September rank sets are distinct from each other (no rotation relation among 80263, 80267 and 80268, or between those and 80264).
- [x] print: one web search (17 Dec 2026, Slovak Foreign Ministry telegram of Sep 1944, Bern, Stockholm, Reuters, Benes) found no printed edition or reading of these telegrams; it surfaced the HistoCrypt 2020 paper on the Slovak diplomatic ciphers (Antal, Zajac, Grosek), cited by the contributor and not read here, and FRUS 1944 vol. III documents on the uprising (not opened). Slovak document editions (the Slovak National Archive and Military History Institute collections) were not searched.
- [x] key-rebuild: the rows were recovered by the contributor (see above) and replayed here by `decode.py`; nothing further to extend.
- [x] retry: 17 Dec 2026, full-resolution HCPortal photograph: every group re-read, the supplied letters enlarged; one transcription error found and corrected (UCENK), which reads ČSR; the rest are slips of the sheet.

## Catalogue and ledgers

Catalogue 5489 (the four September sheets as one case) and 5488 (80226) were removed from catalogue.json on 17 Dec 2026 (integration commit c2c06838bd9), now that the sheets are read; SOLVED_CATALOGUE carries them as "catalogue 5489, removed" (and 5488 for 80226). Under the one-key-one-entry rule (Lasry, 14 Oct 2026) the case is four keys: 80263; 80264 with 80226; 80267; 80268. Each has its own SOLVED_CATALOGUE row (718-721); ids 5488 and 5489 are not reused.

No DECODE record is involved (HCPortal material); nothing is queued for DECODE. Page: docs/polyak80263.html (17 Dec 2026); the claims review and the shared-ledger records are applied by the lead of the integration branch.

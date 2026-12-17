# polyak80267: Slovak MZV telegram 80267/1944, Bratislava to Stockholm, 11 Sep 1944 (HCPortal 414; catalogue 5489, part)

Status: read (17 Dec 2026), key recovered from external plaintext. New target from issue #2526; written up 17 Dec 2026 (docs/polyak80267.html; claims review owed).

## Source

Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42; Polyák (Slovak Foreign Ministry, Bratislava) to the Slovak missions abroad, typewritten five-letter groups under a numerical heading. Scans are the HCPortal photographs of the Slovak National Archives (not copied here; page and photograph links below).

- **80267/1944**, Stockholm, 11 Sep 1944: [HCPortal 414](https://crypto.hcportal.eu/dashboard/cryptograms/414), [original photograph](https://api.hcportal.eu/media/1148/46031655400650.jpg); catalogue 5489; 92 groups; header 6460.

Contributed by prinz-ai (credit asked: "prinz and GPT-6.3 Astra"; OpenAI ChatGPT / Codex, GPT-6 family, Python 3 and a C++17 belief-propagation solver with OpenMP) in issue #2526 (16 Dec 2026). The contributor classes the key "from plaintext found elsewhere". He claims no priority and says no independent human image check was made.

## The cipher

Three successive irregular columnar transpositions, one rank row per stage, with one indicator group removed first and a numerical header that is not part of the text; no code book. The contributor finds it consistent with the R / XQ procedure of Antal, Zajac and Grošek, HistoCrypt 2020 (https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), pp. 22-23 and 28 (not checked here against the paper). Decrypting: remove the indicator group (groups counted from 1 across the whole sheet), build a rectangle as wide as the last row of ranks (last row short on the right), fill the columns downwards in ascending rank, read across; repeat with the second row and then the first. The permutation crosses line boundaries. `key.tsv` has the rows of each sheet in encryption order; `decode.py` applies them.

- 80267/1944: widths 19, 18, 20, header 6460, indicator group 9 = QDBNZ, start rank 4; 92 groups, 455 body letters.

## How the key was obtained (the contributor's account)

- **80267/1944.** The reading of 80263 (Bern) supplied an approximate trial: even the first-pass Bern output with 17 filler letters before it and three after it recovers the Stockholm key; the wording differs from Bern at the opening, in the reference to agents and at the end (contributor's account; not reproduced here).

None of the contributor's search runs (belief propagation, trial text shortening, masking tests, the retrospective comparisons) was repeated here; no advance registration is claimed. The keys are accepted because they decrypt the typed ciphertext into continuous Slovak, see below. By README Conventions the method is "key recovered based on plaintext from external sources".

## Checked here (PR review, an AI agent, 17 Dec 2026)

- `decode.py` (written here from the issue text, plain Python) undoes the three rows on the typed transcription and gives exactly the contributor's literal output (`decryption*.txt`); encrypting that output again with the rows gives back the typed body, letter for letter, for every sheet of this folder. That is a bookkeeping check of the mapping. The evidence that the rows are right is that the output is continuous Slovak after a three-stage transposition with 17-21 columns per stage, which chance does not give.
- 80267/1944: Compared by this review (17 Dec 2026) with the HCPortal 'large' JPEG (1024 px) of HCP 414 (header 6460, 'Slowakisches Generalkonsulat Stockholm'): all 92 groups read as typed at that size; groups in lines 3-5 are faint or overstruck and individual letters there are not resolved, so the seven typed repairs are not checked.
- Word counts recomputed from the bracketed Slovak lines with the README rule (a letter supplied inside a word is a hole); they match the contributor's: 80267/1944 81 of 84 (96.4%).
- Not done: the contributor's replay folder (github.com/prinz-ai/historical-ciphers/slovakia-1944, with verify.py and trials.py) returned 404 at review time (the repository exists), so neither script was run; the solver runs, the 1943 draft, JOPPA5's Madrid text and the FRUS cable the contributor cites for the 31 August Reuters item were not opened; no Slovak reader has checked the Slovak or the English.
- **Full-resolution image pass (write-up, 17 Dec 2026).** The HCPortal original photograph of HCP 414 (3024 x 4032 px) was read line by line against `transcription.txt`: all 92 groups agree. The seven letters changed from the first pass are overstrikes, visible at full size: in XEBUB an x and an r, and a b and an h, struck at one place, in MVNNS an m and a u, and an n and an r (line 3); which stroke is on top cannot be seen, and in each pair the transcribed letter is the one the decode needs; SIPMT, VCIHP (line 3) and MACCM (line 7) read as transcribed. The letters the reading supplies are typed as transcribed in VUUVV (line 2, fifth letter V, decryption position 15) and VCIHP (line 3, fourth letter H, position 409): slips of the sheet. In JOSES (line 4, second letter, position 171) a grey stamp line crosses the right side of the letter, which could be the c the sense wants (domácich) or the o of the transcription; it stays O and a hole. No change to the transcription.
- The sheet (same photograph): headed "Slowakisches Generalkonsulat Stockholm", 6460 before the first group, "Polyák" and "80267" typed below, a handwritten receipt note and date stamps; the archive's round stamp printed over the scan.

## Reading and its repairs

**80267/1944** (`reading.md`, `english.txt`; 81 of 84 words read as sense, 3 word(s) with a supplied letter): Polyak to the Slovak consulate general in Stockholm, 11 Sep 1944: the Stockholm copy of the 80263 message (Reuters of 31 Aug, Benes and the uprising), differently worded at the start, at the mention of agents and at the end.

Typed letters changed from the first pass after the contributor's look at the scan (positions from the start of the sheet): 91 R->X, 93 H->B, 96 U->M, 98 R->N, 109 N->M, 112 O->C, 245 N->M. Letters supplied in the reading only (decryption positions): 15 V->A, 171 O->C, 409 H->A. The contributor notes that the faint and overstruck forms in groups 19-23 need particular care.

Counting rule: square brackets in a Slovak word enclose each supplied or changed letter relative to the literal output; a word with one or more bracketed letters is a hole; abbreviations and number words written separately count one each. No word is guessed: every repair is a single letter in a word the sentence already shows. The allegations (the claims of the wartime Slovak government about Czech troops, Benes and the uprising) are the sender's.

## Prior art and contamination

- JOPPA5's hcsolve (github.com/JOPPA5/hcsolve) has hcp-393 (unsolved note, 11 Oct 2026, 100-letter working transcription, no key or plaintext) and hcp-409 (Madrid 80262, Kryha key transfer, Tomáš Pavuk); nothing for HCP 410, 411, 414 or 415 (checked in the PR review, 17 Dec 2026).
- The AI Decipherment Register (ai.hcportal.eu, 2,184 records at review time) has entries named pc_hcp_393, pc_hcp_410, pc_hcp_411, pc_hcp_414 and pc_hcp_415 by Eugen Antal. They are the portal's "postcard" series (the report for 410 is a Czech postcard of 1904, "API ID 1729"), a different set with the same numbers, not these telegrams. Do not confuse them.
- Contamination: the keys came from outside plaintext (the 1943 archival draft and JOPPA5's published Madrid reading, see above); the readings themselves were not copied from any earlier reading of these sheets. No earlier reading of these four telegrams was found by the contributor or by the review.

## Transcription doubts

- seven typed letters changed from the first pass (typed positions 91, 93, 96, 98, 109, 112, 245, counted over every letter of the sheet; lines 3 and 7) - read: as in transcription.txt (X, B, M, N, M, C, M); checked: image, decode; at full resolution (17 Dec 2026) 91, 93, 96 and 98 are overstrikes (x and r, b and h, m and u, n and r at one place each) and the transcribed letter of each pair is the one the decode needs; 109, 112 and 245 read as transcribed; settled
- the 3 supplied letters of the reading (decryption positions 15, 171, 409) - read: bracketed in reading.md; checked: image, decode; at full resolution (17 Dec 2026) positions 15 (VUUVV) and 409 (VCIHP) are typed as transcribed, slips of the sheet; position 171 (JOSES, second letter) is crossed by a stamp line and could be c or o; unresolved

## Remaining gaps

- 80267/1944: 3 words with a supplied letter ([a]ugust, domá[c]ich, vyvol[a]ť): 81 of 84 words = 96.4%, above the bar. Blocker: needs-physical-access (two are slips of the sheet, seen at full resolution on 17 Dec 2026; the third, JOSES, is crossed by the archive's stamp on the photograph; only the paper or a clear draft in the Slovak National Archives could settle them).

## Escalation

- [x] siblings: 80263 (Bern, 10 Sep) is the Bern copy of this message; the rank rows are not related (different widths). 80268 is the continuation of the Stockholm pair; its key differs.
- [x] clear-pages: the HCPortal photograph of each sheet in this folder (viewed at 1024 px by this review, 17 Dec 2026) is one page of cipher groups with stamps and a handwritten receipt note; no decipherment or clear copy is written on it. The vetting of catalogue 5489 records archival readings only for dockets 80265 and 80269 (other subjects), which were not opened.
- [x] known-keys: the trial text was the reading of 80263; no other known key was tested here.
- [x] print: one web search (17 Dec 2026, Slovak Foreign Ministry telegram of Sep 1944, Bern, Stockholm, Reuters, Benes) found no printed edition or reading of these telegrams; it surfaced the HistoCrypt 2020 paper on the Slovak diplomatic ciphers (Antal, Zajac, Grosek), cited by the contributor and not read here, and FRUS 1944 vol. III documents on the uprising (not opened). Slovak document editions (the Slovak National Archive and Military History Institute collections) were not searched.
- [x] key-rebuild: the rows were recovered by the contributor (see above) and replayed here by `decode.py`; nothing further to extend.
- [x] retry: 17 Dec 2026, full-resolution HCPortal photograph: every group re-read and the supplied and overstruck letters enlarged; no change to the transcription (two slips of the sheet, one letter under the stamp).

## Catalogue and ledgers

Catalogue 5489 (the four September sheets as one case) and 5488 (80226) were removed from catalogue.json on 17 Dec 2026 (integration commit c2c06838bd9), now that the sheets are read; SOLVED_CATALOGUE carries them as "catalogue 5489, removed" (and 5488 for 80226). Under the one-key-one-entry rule (Lasry, 14 Oct 2026) the case is four keys: 80263; 80264 with 80226; 80267; 80268. Each has its own SOLVED_CATALOGUE row (718-721); ids 5488 and 5489 are not reused.

No DECODE record is involved (HCPortal material); nothing is queued for DECODE. Page: docs/polyak80267.html (17 Dec 2026); the claims review and the shared-ledger records are applied by the lead of the integration branch.

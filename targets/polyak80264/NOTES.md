# polyak80264: Slovak MZV telegrams 80264/1944 (Bern, 10 Sep 1944, HCPortal 411; catalogue 5489, part) and 80226/1944 (Bern, 7 Aug 1944, HCPortal 393; catalogue 5488), one key

Status: read in part, open avenues (17 Dec 2026). New target from issues #2526 and #2527; no page yet (write-up and claims review owed).

## Source

Slovenský národný archív, Bratislava, Ministerstvo zahraničných vecí, box 42; Polyák (Slovak Foreign Ministry, Bratislava) to the Slovak missions abroad, typewritten five-letter groups under a numerical heading. Scans are the HCPortal photographs of the Slovak National Archives (not copied here; page and photograph links below).

- **80264/1944**, Bern, 10 Sep 1944: [HCPortal 411](https://crypto.hcportal.eu/dashboard/cryptograms/411), [original photograph](https://api.hcportal.eu/media/1141/92821655400640.jpg); catalogue 5489; 54 groups; header 3370.
- **80226/1944**, Bern, 7 Aug 1944: [HCPortal 393](https://crypto.hcportal.eu/dashboard/cryptograms/393), [original photograph](https://api.hcportal.eu/media/1094/59011655400569.jpg); catalogue 5488; 20 groups; header 3100.

Contributed by prinz-ai (credit asked: "prinz and GPT-6.3 Astra"; OpenAI ChatGPT / Codex, GPT-6 family, Python 3 and a C++17 belief-propagation solver with OpenMP) in issue #2526 and #2527 (16 Dec 2026). The contributor classes the key "from plaintext found elsewhere". He claims no priority and says no independent human image check was made.

## The cipher

Three successive irregular columnar transpositions, one rank row per stage, with one indicator group removed first and a numerical header that is not part of the text; no code book. The contributor finds it consistent with the R / XQ procedure of Antal, Zajac and Grošek, HistoCrypt 2020 (https://ep.liu.se/ecp/171/004/ecp2020_171_004.pdf), pp. 22-23 and 28 (not checked here against the paper). Decrypting: remove the indicator group (groups counted from 1 across the whole sheet), build a rectangle as wide as the last row of ranks (last row short on the right), fill the columns downwards in ascending rank, read across; repeat with the second row and then the first. The permutation crosses line boundaries. `key.tsv` has the rows of each sheet in encryption order; `decode.py` applies them.

- 80264/1944: widths 17, 19, 20, header 3370, indicator group 9 = GSBRK, start rank 4; 54 groups, 265 body letters.
- 80226/1944: widths 17, 19, 20, header 3100, indicator group 8 = OTGSB, start rank 2; 20 groups, 95 body letters.

## How the key was obtained (the contributor's account)

- **80264/1944.** Trial text: JOPPA5's published Madrid reading of HCP 409 (80262, a Kryha-machine telegram, different system) shortened in two different ways, one for 80264 and one for 80268; a three-stage belief-propagation search over widths 16-22 and start ranks 1-9 gave rows whose best fixed trial matched 219 of 265 letters of 80264 (the contributor: scores against imperfect guesses), and the rows then read the whole sheet (contributor's account; his solver was not run here). The same rows, rotated, read 80226.
- **80226/1944.** The key of 80264 (rows FPHAELQBGINKDOMCJ, KGFAORPJEQDHMCINSBL and TDIAQKEOCJNRGBHFLSPM as extraction orders, A = leftmost column) rotated so that rank 2 starts each row instead of rank 4. The contributor says this needed no guess for the August plaintext and that the same setting also reads all 19 groups of 75261/1943 (HCP 311), which has an archival draft (not checked here). A retrospective letter-pair comparison with the Madrid text ranked the recovered setting first of 6,460 rotations; made after the key was recovered, not used here as evidence.

None of the contributor's search runs (belief propagation, trial text shortening, masking tests, the retrospective comparisons) was repeated here; no advance registration is claimed. The keys are accepted because they decrypt the typed ciphertext into continuous Slovak, see below. By README Conventions the method is "key recovered based on plaintext from external sources".

## Checked here (PR review, an AI agent, 17 Dec 2026)

- `decode.py` (written here from the issue text, plain Python) undoes the three rows on the typed transcription and gives exactly the contributor's literal output (`decryption*.txt`); encrypting that output again with the rows gives back the typed body, letter for letter, for every sheet of this folder. That is a bookkeeping check of the mapping. The evidence that the rows are right is that the output is continuous Slovak after a three-stage transposition with 17-21 columns per stage, which chance does not give.
- 80264/1944: Compared by this review (17 Dec 2026) with the HCPortal 'large' JPEG (1024 px) of HCP 411: header 3370, 'Slowakische Gesandtschaft Bern', and all 54 groups read as typed. The two overtyped groups are visible: IVVYR (line 5, group 6, typed position 187) and AIHLY (line 6, group 6, typed position 228) show a second character struck over a letter; the second letter cannot be read at 1024 px.
- 80226/1944: Compared by this review (16 Dec 2026) with the HCPortal 'large' JPEG (1024 px) of HCP 393: header 3100, 'Vase 21', Bern, Polyak, 80226, and 19 of 20 groups as typed; group 17 CBPVY matches the repair; group 5 of line 1 looks like VEEPS at this size where the typing has VAEPS, and the sense ('dva sto') needs the A, so the typed letter stays.
- Word counts recomputed from the bracketed Slovak lines with the README rule (a letter supplied inside a word is a hole); they match the contributor's: 80264/1944 40 of 45 (88.9%); 80226/1944 19 of 20 (95.0%).
- Key relation (reproduced here): the three rank rows of 80226 are cyclic rotations of the rows of 80264 (by 15, 6 and 3 places in the column lists of widths 17, 19 and 20; the start rank changes from 4 to 2). So 80226 and 80264 are one key and sit in one folder; the other three September sheets have other widths and no rotation relation.
- Not done: the contributor's replay folder (github.com/prinz-ai/historical-ciphers/slovakia-1944, with verify.py and trials.py) returned 404 at review time (the repository exists), so neither script was run; the solver runs, the 1943 draft, JOPPA5's Madrid text and the FRUS cable the contributor cites for the 31 August Reuters item were not opened; no Slovak reader has checked the Slovak or the English.

## Reading and its repairs

**80264/1944** (`reading_80264.md`, `english_80264.txt`; 40 of 45 words read as sense, 5 word(s) with a supplied letter): Polyak to Bern, the continuation: no Czechoslovak or Czech troops in Slovakia, only bands of saboteurs and misled Slovaks; the whole population except the Czech agents is for independence; the 'cleansing' is nearly complete (the sender's claims).

Typed letters changed from the first pass: none listed. Letters supplied in the reading only (decryption positions): 20 E->C, 28 H->O, 34 E->C, 58 L->I, 262 V->C (5 letters in 5 words). The overtyped letters at typed positions 187 and 228 are kept as typed (V and H). 270 letters are visible; the text reaches a coherent ending and no extra groups were supplied.

**80226/1944** (`reading_80226.md`, `english_80226.txt`; 19 of 20 words read as sense, 1 word(s) with a supplied letter): Polyak to the legation in Bern, 7 Aug 1944: communicate instruction No. 80216 and take back the diplomatic passport; this also deals with your No. 22 (the heading says 21).

Typed letter changed from the first pass: 81 O->C (the first letter of CBPVY, group 17, which gives DIPLOMATICKY). The literal output has TY after the X; the reading supplies M after decryption position 74 (Ty[m]). The sheet says Vase 21 in the heading while the body ends 'vase dva dva' (22): open.

Counting rule: square brackets in a Slovak word enclose each supplied or changed letter relative to the literal output; a word with one or more bracketed letters is a hole; abbreviations and number words written separately count one each. No word is guessed: every repair is a single letter in a word the sentence already shows. The allegations (the claims of the wartime Slovak government about Czech troops, Benes and the uprising) are the sender's.

## Prior art and contamination

- JOPPA5's hcsolve (github.com/JOPPA5/hcsolve) has hcp-393 (unsolved note, 11 Oct 2026, 100-letter working transcription, no key or plaintext) and hcp-409 (Madrid 80262, Kryha key transfer, Tomáš Pavuk); nothing for HCP 410, 411, 414 or 415 (checked in the PR review, 17 Dec 2026).
- The AI Decipherment Register (ai.hcportal.eu, 2,184 records at review time) has entries named pc_hcp_393, pc_hcp_410, pc_hcp_411, pc_hcp_414 and pc_hcp_415 by Eugen Antal. They are the portal's "postcard" series (the report for 410 is a Czech postcard of 1904, "API ID 1729"), a different set with the same numbers, not these telegrams. Do not confuse them.
- Contamination: the keys came from outside plaintext (the 1943 archival draft and JOPPA5's published Madrid reading, see above); the readings themselves were not copied from any earlier reading of these sheets. No earlier reading of these four telegrams was found by the contributor or by the review.

## Transcription doubts

80264/1944:
- typed position 187 (line 5, group 6, IVVYR, second letter) - read: V as typed; checked: image, decode; HCPortal image at 1024 px shows a second character struck over the group (iuvyr/ivvyr); the contributor keeps V in the literal output; unresolved
- typed position 228 (line 6, group 6, AIHLY, third letter) - read: H as typed; checked: image, decode; HCPortal image at 1024 px shows an overstruck letter (aiqly); the contributor keeps H; unresolved
- the 5 supplied letters of the reading (list in 'Reading and its repairs') - read: bracketed in reading_80264.md; checked: image, decode; each is a letter the typed ciphertext gives differently; the 1024 px image does not resolve them; unresolved
80226/1944:
- group 5 of line 1 (typed VAEPS) - read: VAEPS; checked: image, decode; HCPortal image at 1024 px looks like VEEPS; the plaintext needs A ('dva sto'), so the typed letter is the better reading; a full-size image would settle it; unresolved
- first letter of group 17 (typed position 81, CBPVY) - read: C (first pass O); checked: image, decode; the contributor read C on the photograph, this review's 1024 px view agrees, and the decode gives DIPLOMATICKY; settled
- 'Vase 21' in the heading against 'vase dva dva' (22) at the end of the body - read: both as written; checked: image, decode; the heading and the decryption disagree by one; the contributor leaves it open; unresolved
- supplied M in Ty[m] (after decryption position 74) - read: bracketed; checked: image, decode; the literal output has TY; the M is absent from the key output; unresolved

## Remaining gaps

- 80264/1944: 5 words with a supplied letter (vôbe[c], aleb[o], český[c]h, záškodn[í]kov, dokon[č]uje) and the two overtyped letters at typed positions 187 and 228 in 80264. Blocker: workable (second image pass at full resolution on the HCPortal 'Original photograph' of HCP 411; no outside blocker. Closing them would lift 80264 from 40 of 45 words (88.9%) over the 95% bar).
- 80226/1944: one word with a supplied letter (Ty[m]) and the heading/body number mismatch (21 against 22). Blocker: workable (full-size image of HCP 393; one hole in 20 words is within the short-text floor (at most 2 holes under 40 words)).

## Escalation

- [x] siblings: 80226 and 80264 share this key (rotation, reproduced here); 80263, 80267 and 80268 have their own rows; the contributor reports that the 80226 setting also reads all 19 groups of 75261/1943 (HCP 311), not checked here; docket 80216/1944 (HCP 388) has an archival clear copy of the earlier instruction that 80226 cites (the match of the number 80216 is the independent check of the content).
- [x] clear-pages: the HCPortal photograph of each sheet in this folder (viewed at 1024 px by this review, 17 Dec 2026) is one page of cipher groups with stamps and a handwritten receipt note; no decipherment or clear copy is written on it. The vetting of catalogue 5488 records archival readings only for dockets 80265 and 80269 (other subjects), which were not opened.
- [x] known-keys: the key of 80264 was recovered with JOPPA5's published Madrid reading (HCP 409, a Kryha-machine text of a different system); no other known key was tested here.
- [x] print: one web search (17 Dec 2026, Slovak Foreign Ministry telegram of Sep 1944, Bern, Stockholm, Reuters, Benes) found no printed edition or reading of these telegrams; it surfaced the HistoCrypt 2020 paper on the Slovak diplomatic ciphers (Antal, Zajac, Grosek), cited by the contributor and not read here, and FRUS 1944 vol. III documents on the uprising (not opened). Slovak document editions (the Slovak National Archive and Military History Institute collections) were not searched.
- [x] key-rebuild: the rows were recovered by the contributor (see above) and replayed here by `decode.py`; nothing further to extend.
- [ ] retry: the supplied letters and the overtyped or faint groups are not retried on a full-resolution image.

## Catalogue and ledgers

Catalogue 5489 (the four September sheets as one case) and 5488 (80226) are refreshed with known/open text; 5489 counts as one entry what the one-key-one-entry rule (Lasry, 14 Oct 2026) splits by key: 80263, 80264 together with 80226, 80267 and 80268 are four keys, so four entries are proposed (new ids, 5489 not reused). Adding entries is for the maintainers through the sanctioned route; nothing was added by hand.

No DECODE record is involved (HCPortal material); nothing is queued for DECODE. No page exists yet: the write-up, the claims review and the results record are owed.

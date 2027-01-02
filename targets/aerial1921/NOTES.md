# Intercepted cipher telegram of 28 October 1921: "room at your station to mount an aerial fifty yards long"

Status: read (Andrew Beling, with AI agents, 14 Dec 2026). 14 of 14 words come out of the key uncorrected (62 of 62 letters; the first three and last three letters are dummies by the period rule). Two words carry slips (aeraial, fity), one perhaps the encipherer's and one perhaps the copyist's (below). The first planned test (six keywords: four G.H.Q. circulated in 1921 and two we found in the same papers) missed; the second, a search of every dictionary word in the period layout under the same frozen and timestamped plan, gave the keyword MICHAEL, 1.15 per scored quadgram above the best of 20 shuffled controls. No person has checked the reading; the second transcription and the reading check were made by independent AI readers of ours (below).

## Who read it before

**Published first by Drew Carlson, *Police and army ciphers of the Irish War of Independence, 1920-1921*, version 1.0, Zenodo, 11 December 2026 (https://doi.org/10.5281/zenodo.25100937)**, who reads this telegram (keyword MICHAEL). Our first version is of 14 December 2026, a few days later and, as far as our notes show, without sight of his paper: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

No reading is in the file. The Intelligence Officer of the 2nd Southern Division, I.R.A., typed it into his despatch No. 132 to G.H.Q. of 29 Oct 1921 among "messages [that] have been intercepted"; the other messages in that paragraph are in clear and this one is given only in cipher. He adds: "Of course you have already received them from the several Bdes.", so G.H.Q. may have read it from another copy; we have not found one. The rest of the file (IE-MA-CP-05-02-01, 110 pages) was searched by machine-read text for a reading or the keyword, without result. It is not in this repository (catalogue, targets, issues and pull requests searched 14 Dec 2026). The only other police ciphers of this period here are `targets/gowna1920` (Larry Beck; Brandon Murphy) and, in a separate pull request of ours, `nenagh1921` (16 May 1921, keyword PASTURE).

## Document

- **Archive:** Military Archives (Óglaigh na hÉireann), Dublin, Collins Papers, IE-MA-CP-05-02-01: communications between 2nd Southern Division (Ernie O'Malley's division) and the Director of Intelligence, G.H.Q., 5 Jul 1921 to 16 Jan 1922. The cipher is on PDF p. 70 (archive number LXX): https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_01.pdf#page=70
- **Images:** the archive's free online PDF. No image or crop is copied here.
- **The sheet:** typed purple carbon on 2nd Southern Division letter paper, "Oct. 29th", No. 132, to "D. I/O, G.H.Q.", stamped 2 NOV 1921. Para. 3 lists intercepted police messages of 24-28 Oct 1921 (concentration orders for Co. Clare stations, Carrick-on-Suir, courthouses at Gowran and Gorey, and on Oct. 26th a "wireless message picked up in Ennis" on the truce); the last item is "Oct. 28th." and this cipher, with no sender or addressee.
- **Date:** 28 Oct 1921, during the truce (from 11 Jul 1921) and the treaty talks in London.

## System and key

- **Simple substitution with a reciprocal alphabet** (`key.tsv`): A-V, B-S, C-X, D-R, E-U, F-Q, G-P, H-W, I-Y, K-O, L-T, M-Z; N stands for itself; there is no J.
- **The key is the keyword MICHAEL in the period layout:** MICHAELBDFGKN over ZYXWVUTSRQPO, N standing for itself. For MICHAEL both of G.H.Q.'s set-ups (the 22 Jan 1921 way and the 9 Mar 1921 layout) give this same alphabet, so the telegram cannot tell which the sender used. The 9 Mar layout is the one G.H.Q. Intelligence sent Tipperary No. 1 Brigade on 9 Mar 1921 (Collins Papers IE-MA-CP-05-02-18, PDF p. 18: PERSIANGULFBC over ZYXWVTQOMKHDC) and Sharkey printed with CUMBERLAND (BMH WS 1100 p. 9). `build_key.py` rebuilds `key.tsv` from MICHAEL. The search found it; nobody chose it. MICHAEL is the first name of the Director of Intelligence, Michael Collins; that is a coincidence of the name as far as anything here shows.
- **What the telegram itself fixes:** 18 distinct cipher letters occur (17 in the 62-letter body; cipher S only in the dummies); cipher A, C, F, G, H, J, M, O never occur, and their values (v, x, q, p, w, j, z, k) come from the reciprocal pairing and the MICHAEL layout alone.
- **Dummies:** the first and last three letters are both SDP (brg). G.H.Q.'s letter of 22 Jan 1921 (IE-MA-CP-05-02-18, PDF p. 6) says "the first three letters and the last three letters are invariably dummies"; here the same three were used at both ends.
- **Spelling:** "suficient" (a doubled letter written once, as in gowna1920 and nenagh1921), "aeraial" (one letter too many: the cipher VUDVYV for AERAIA), "fity" (FITY, the F of fifty missing). Two groups have four letters, IIVD (just after the slips) and the last, PSDP. A 69-letter original with "aeraial fifty" would group as ... VUDVY VTQYQ LIIVD RBTKN PSDP, which fits the typed grouping from RBTKN on exactly; so "fity" may be a letter (cipher Q) dropped by the I.R.A. copyist, while the extra A of "aeraial" fits the original grouping and so was probably the encipherer's. This is an inference from the grouping, not seen.

## Method

All work was done on 14 Dec 2026 by AI agents (Claude Opus 5.5) run by Andrew Beling. Files are in `work/` (see `work/README.md`).

1. **Find.** The 2nd Southern Division file came up in the Military Archives' Collins Papers search for intercepted police codes and ciphers; machine-read page text flagged p. 70.
2. **Transcription.** Two transcriptions from 4x renders: the lead agent's, and a blind one by an independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026) given only the images. Both have 68 letters and agree on all of them (`transcription.txt`; `work/blind_transcription_T2.txt`).
3. **Plan.** `work/PLAN.md` (T1 known keywords in both G.H.Q. set-ups, T2 dictionary search in both set-ups, T3 reciprocal annealing; controls; pass mark) was hashed with the transcription and the code in `work/FREEZE.sha256` at 06:43:45 UTC and timestamped by DigiCert (RFC 3161), before any decoding. The page had been opened and transcribed before the plan was written. The plan miscounts this message's body as 57 letters; it has 62 (the code uses the real length).
4. **Tool first.** The dictionary search recovered the exact plaintext of 5 of 5 planted messages at 57 letters and 5 of 5 at 28 (`work/run_plants.txt`).
5. **Run** (`work/run_target.txt`). T1, the six keywords: four G.H.Q. circulated in 1921 (PORTSAID, PERSIAN GULF, CUMBERLAND, SICAMORE) and two we found in the same papers (PASTURE, INTERVAL): best -6.969 per scored quadgram, no English: missed. T2, every word in /usr/share/dict/words (235,974) in both set-ups: MICHAEL in the 9 Mar layout, -4.448. T3, reciprocal annealing with no keyword, 40 restarts: the same text in 39 of 40, with the values of cipher Z and Q (m and f, two occurrences each) exchanged; that swapped text (sumicient, roof, fount, mity) even scores a hair higher (-4.44804 against -4.44812), so annealing confirms the text except m and f, and only the keyword settles those two.
6. **Controls.** 20 shuffles of the same 62 letters through T2: best -5.601 (`work/run_controls_S1_T2.txt`). Margin 1.153 per scored quadgram (pass mark 0.25).
7. **Reading check.** An independent AI reader (Claude Opus 5.5 subagent, 14 Dec 2026), given only the decode, split it into the same 14 words, with 62 of 62 letters in words whose meaning is clear (`work/independent_reading.txt`).
8. **Pass mark:** met (margin, reading by us 100% and by the independent reader 100%, against 80% and 70%).
9. **Repository validation:** `docs/_validate.py` returns "too short" (under its 80-letter floor), so it neither confirms nor refutes; the frozen controls above are the statistical test.

## Transcription doubts

- N on the worn typewriter (YUNLD, NLKZK, ENLVN twice, RBTKN) - read: N; checked: image, decode. N prints as a dense block; M or H are possible shapes. Both readers read N; the decode needs N (n in "sufficient", "mount", "an", "long" and N standing for itself).
- E in BEQYX - read: E; checked: image, decode. Faint; F less likely. Cipher E gives the u of "suficient"; F (= q) would give "sqficient".
- Short groups IIVD and PSDP (line 2, groups 4 and 7) - read: four letters each; checked: image, decode, transcription; both readers counted four letters. IIVD decodes 'yyar' (the end of 'fity', the start of 'yards') and PSDP is the closing dummies brg, so the decode does not need a fifth letter; a letter dropped in typing cannot be excluded for IIVD (see Spelling).
- Struck-out group after KKZVL (line 1) - read: none, left out; checked: image, decode, transcription; seven or eight characters under x's, not legible to either reader. The decode runs on without it (oomat | yours reads 'room at your'), so it is a typing slip, not text.
- '%' typed after PSDP (end of line 2) - read: none, left out; checked: image, decode, transcription; not a cipher letter (cipher letters are A-Z only) and the decode ends cleanly in the dummy brg without it; its meaning was not checked.

## Outside check, 29 December 2026

Bryce Adams, with Antigravity / Gemini, copied all 68 cipher letters from PDF p. 70 before opening the files here, by their account, and found no difference (issue #4989). They report a new search of all 235,974 dictionary words with another English model: MICHAEL first, far above ten shuffled controls; the maintainers did not run it. They also saw the day on the stamp (2 NOV 1921; seen on the scan here) and read the start of the struck-out group as `IKED`, the group typed again after it; this was not confirmed here. The check was made by an AI model under a person's direction.

## Remaining gaps

- Sender and addressee: not in the copy. Probably police or military wireless arrangements in the 2nd Southern Division area (Tipperary, Kilkenny, Limerick), not established.
- The telegram form: the text is the I.R.A. typist's copy; no police or Post Office form is known.

## Escalation

- [x] siblings: the other intercepts in this file were looked at: p. 94 (Dec 1921) holds a 34-letter police cipher from Mitchelstown (missed T1 and T2 of the same plan; MICHAEL gives CVS NOSAHNNGLISHLOCAFNXINGALBALY VXO, and the ending IN GALBALY is the station of the addressee, pointed out by Andrew Sabo, issue #3573, 24 Dec 2026: the key is probably right, the text is decoded, not read) and a 105-letter message to POLAD Dublin that is a transposition (a frozen single-columnar test missed; solved by Andrew Sabo, issue #4302, 26 Dec 2026: 16 columns, keyword IRISHPARLIAMENTS, see [polad1921](../polad1921/NOTES.md)); p. 104 (Dec 1921) holds military messages of the Oxfordshire Regiment (digraphic, not this system).
- [x] clear-pages: the clear messages in the same paragraph were read for context.
- [x] known-keys: PORTSAID, PERSIAN GULF, CUMBERLAND, SICAMORE, PASTURE, INTERVAL are not this key.
- [x] print: Archer (BMH WS 819 pp. 18-19), Sharkey (WS 1100 pp. 9-11) and Mulcahy (WS 1468 p. 8) describe the system; none gives this message.
- [x] key-rebuild: found by the frozen dictionary search; keyword-free annealing confirms every value except the m/f pair, which the keyword settles.

## Independent verification (1 January 2027)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The transcription and the comparison were made by an AI model. In the review the replay gave the figures below. The scan was not opened in the review.)

Verified by Jakub Frąckiewicz (`kubafracek`) with Gemini (Google Antigravity). This is an AI-assisted blind verification against the primary archive scan and repository scripts, not a human sign check.

- **Blind transcription:** Military Archives PDF `IE_MA_CP_05_02_01.pdf` p. 70 (archive no. LXX) was downloaded directly from the archive URL, rendered at 300 DPI, and transcribed visually from zoomed line and group crops before opening `transcription.txt`, `key.tsv`, `reading.md`, `decryption.txt`, or `NOTES.md`. The blind transcription matched `transcription.txt` on 68 of 68 letters (14 of 14 groups: 7 in L1, 7 in L2; 0 discrepancies). The struck-out overtyped group between `KKZVL` and `IKEDB` in L1, the trailing `%` after `PSDP` inside the closing quotation mark, the two four-letter groups (`IIVD`, `PSDP`), the dense `N` impressions (`YUNLD`, `NLKZK`, `ENLVN` twice, `RBTKN`), `L` in `YUNLD`, and the lighter `B`/`E` in `BEQYX` were all confirmed independently against typewriter exemplars on the same page.
- **Key, counts, and frozen hashes:** `build_key.py MICHAEL` reproduced `key.tsv` (`MICHAELBDFGKN` over `ZYXWVUTSRQPO`, reciprocal, `N` to `n`, `J` omitted). All 26 letter occurrence counts in `key.tsv` matched `transcription.txt` (68 total letters, 18 distinct cipher letters; 62 body letters, 17 distinct; cipher `S` appears only in the opening and closing `SDP` dummies). Applying `key.tsv` to `transcription.txt` reproduced `decryption.txt` letter for letter (`brg` + `istheresuficientroomatyourstationtomountanaeraialfityyardslong` + `brg`). All four committed files listed in `work/FREEZE.sha256` (`transcription.txt`, `PLAN.md`, `wsolve.py`, `run_s.py`) matched their recorded SHA-256 digests byte for byte (`quadgrams.json` is omitted from git as documented in `work/README.md`).
- **Replay and validation:** `docs/_replay.py aerial1921 --check` reproduced 14 of 14 words and 62 of 62 units (100.0% exact, 0 unmarked differences). `docs/_validate.py aerial1921` returned `-2.689` per letter (claimed per occurrence `-2.578`, polyphony `0.044`, verdict `too short`), matching `profile.json`.

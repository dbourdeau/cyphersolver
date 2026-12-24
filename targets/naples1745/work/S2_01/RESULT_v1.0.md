# S2-01 RESULT v1.0, 22 Dec 2026 (internal; no key values in this file)

Task S2-01, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE records R8090 to R8145 (56 records, 101 images), research use only, images kept in the workspace. Nothing sent, posted or published.

## 1. Bottom line

1. [measured] The main cipher of this volume gave way to a ciphertext-only attack. A key of 57 groups (43 two-digit, 14 four-digit) was built from four late letters (R8142 to R8145, 1752 to 1753) with no gloss and no key leaf, frozen and stamped, and then applied once to three held-out letters and a two-line fragment.
2. [measured] First-pass held-out figures (figure of record, per letter, per unit): R8140 150/163 = 92.0%; R8137 129/145 = 89.0%; R8130 225/248 = 90.7%; R8102 fragment 20/22 = 90.9%. All are above our 65% line. The harsher whole-word count (any word holding one unread group counts as wholly unread) gives 91.4%, 75.9%, 70.2% and 72.7%.
3. [measured] Controls: the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001 for each of the three full letters. The 22-unit fragment ranks 1, 2 and 1 (too short to carry weight alone).
4. [derived] The same key reads letters from 19 Oct 1745 to 4 Sep 1753, so it looks like one long-lived key for the Rome to Naples line. About 48 of the 56 records appear to be in this system. Only 8 records (4 training, 3 held out, 1 fragment) are transcribed so far: the bottleneck is transcription, not the key.
5. [sourced] This is a lead, not a find. The BL catalogue says the volume also holds "decipherings of letters", which I have not seen, and the DECODE records were created in 2024 by another user. Someone may already hold readings. See PRIOR_ART.md.
6. Check tool: there is no project check tool for this folder. The scripted counts and controls are in D1_decode and were run, not estimated.

## 2. What the documents are

1. [sourced] BL catalogue (searcharchives.bl.uk, record 040-002090951): "LETTERS in cipher, and decipherings of letters, of Card. Valenti to the Archbishop of Myra, while Papal Nuncio at Naples; 1 Jan. 1744 to 4 Sept. 1753. Ital. Paper. Quarto." Part of the Gualterio papers, Add MS 20584 to 20686.
2. [measured] Every image seen is headed "Roma" with a date and most are endorsed "Mons. Nunzio / Napoli". Writer: the Secretariat of State (Cardinal Silvio Valenti Gonzaga). Recipient: Lodovico (Luigi) Gualterio, Archbishop of Myra, nuncio at Naples. Language: Italian.
3. [measured] No interlinear decipherment and no key leaf appears in any of the 101 images. 16 records mix clear words with cipher (DECODE "Inline Cleartext: Yes"), which helped as context.

## 3. Triage of the 56 records

Dates and folios were read from reduced contact sheets and are [unverified] unless the record was transcribed (marked T). System A is the cipher solved here. Hand B is a neat upright hand with dots over some digits and no word terminator. Hand C is a third look (many 1, 3, 9; odd-length runs between terminators).

| Record | Date as read | Pages | System by look | Clear words mixed in | Work done |
|---|---|---|---|---|---|
| R8090 | 19 Jan 1745 | 1 | A? (hard hand) | no | looked at, not parsed |
| R8091 | Feb 1745 | 4 | A? | no | none |
| R8092 | Feb 1745 | 2 | A? | no | none |
| R8093 | 24 Sep 1745 | 3 | C | no | none |
| R8094 | 27 Sep 1745 | 2 | A | no | none |
| R8095 | 28 Sep 1745 | 2 | A | no | none |
| R8096 | 1 Oct 1745 | 2 | A | no | none |
| R8097 | 5 Oct 1745 | 1 | C | no | 3 lines looked at |
| R8098 | 5 Oct 1745 | 1 | A | no | none |
| R8099 | 8 Oct 1745 | 2 | A | no | none |
| R8100 | 12 Oct 1745 | 1 | B | no | 5 lines looked at |
| R8101 | 15 Oct 1745 | 2 | A | no | none |
| R8102 | 19 Oct 1745 | 1 | A | no | T, 2 lines held out |
| R8103 | 22 Oct 1745 | 2 | A | no | none |
| R8104 | 29 Oct 1745 | 2 | A | no | none |
| R8105 | 5 Nov 1745 | 2 | A | no | none |
| R8106 | 12 Nov 1745 ("con un foglio") | 4 | B | no | none |
| R8107 | Nov 1745 | 2 | A | no | none |
| R8108 | Dec 1745 | 2 | A | no | none |
| R8109 | 21 Dec 1745 | 1 | A | no | none |
| R8110 | Dec 1745 | 2 | A | no | none |
| R8111 | 17 Dec 1745 | 2 | A | no | none |
| R8112 | 28 Dec 1745 | 1 | B | no | none |
| R8113 | 11 Jan 1746 | 2 | A | no | none |
| R8114 | 14 Jan 1746 | 2 | A | no | none |
| R8115 | 21 Jan 1746 | 2 | A | yes | none |
| R8116 | 28 Jan 1746 | 1 | A | no | none |
| R8117 | 4 Feb 1746 | 1 | A | no | none |
| R8118 | 8 Feb 1746 | 1 | A | no | none |
| R8119 | 1 Mar 1746 | 3 | A | no | none |
| R8120 | 4 Mar 1746 | 2 | A | no | none |
| R8121 | 8 Mar 1746 | 1 | B | no | none |
| R8122 | 8 Mar 1746 | 1 | A | yes | none |
| R8123 | 11 Mar 1746 | 2 | A | no | none |
| R8124 | 15 Mar 1746 | 1 | A | no | none |
| R8125 | 22 Mar 1746 | 3 | A | yes | none |
| R8126 | 22 Mar 1746 | 1 | C | no | none |
| R8127 | 25 Mar 1746 | 3 | A | no | none |
| R8128 | 29 Mar 1746 | 2 | A | no | none |
| R8129 | 5 Apr 1746 | 3 | A | yes | none |
| R8130 | 8 Apr 1746 | 1 | A | yes | T, held out |
| R8131 | 12 Apr 1746 | 1 | A | no | none |
| R8132 | 15 Apr 1746 | 2 | A | yes | none |
| R8133 | 22 Apr 1746 | 1 | A | yes | none |
| R8134 | 29 Apr 1746 | 2 | A | yes | none |
| R8135 | May 1746 | 3 | A | yes | none |
| R8136 | 3 Jun 1746 | 1 | A | yes | none |
| R8137 | 10 Jun 1746 | 1 | A | yes | T, held out |
| R8138 | Dec 1746 | 2 | A | no | none |
| R8139 | 9 Jun 1747 | 1 | A | yes | none |
| R8140 | 8 May 1750 | 2 | A | yes | T, held out |
| R8141 | 8 May 1750 | 2 | B | no | 3 lines looked at |
| R8142 | 31 Oct 1752 | 1 | A | no | T, training |
| R8143 | 10 Nov 1752 | 1 | A | no | T, training |
| R8144 | 24 Nov 1752 | 3 | A | yes | T, training |
| R8145 | 4 Sep 1753 | 2 | A | yes | T, training |

Count by look [measured from the table]: B = 5 (R8100, R8106, R8112, R8121, R8141); C = 3 (R8093, R8097, R8126); A or A? = 56 - 5 - 3 = 48.

## 4. The cipher system (structure only)

1. [measured] The text is a run of digits. One digit acts only as a word terminator and never begins a group. Between terminators the digits pair off into two-digit groups: in the training set every word had an even digit count once the terminator was removed.
2. [derived] Two-digit groups stand for single letters, for syllables and for short common words. Four-digit groups beginning with 9 are a small nomenclator (word stems, titles and names), and can take a letter ending.
3. [measured] A lone digit before a terminator is a stop mark (two different digits are used this way).
4. [derived] In the 1752 to 1753 letters the clerk also leaves a visible gap after each terminator. In 1745 to 1746 the digits run on without gaps and the terminator is sometimes left out between short words.
5. [derived] The structure is of the same family as the papal ciphers already described in print (two-digit syllabary plus a numbered nomenclator), but the group values differ from the 1736 Spain key held in the Cyphersolver checkout (targets/nunzio1736), so this is a different key.

## 5. Method and order of events (all stamped)

1. Triage of all 101 images on contact sheets, then full-resolution strips for the letters worked.
2. Training transcription v1.0 (R8142 to R8145) saved and stamped at 12:37 UTC before the key was written down.
3. Key v1.0 built from repeated words and the clerk's in-clear context, with an evidence line per value, frozen and stamped at 12:38 UTC.
4. Held-out transcription v1.0 (R8140, R8137, R8130, two lines of R8102) frozen and stamped at 12:42 UTC.
5. One scripted decode, count and controls, stamped at 12:45 UTC.

## 6. Held-out figures with arithmetic

Unit = one cipher group (two-digit, or four-digit 9xxx). Terminators, stop marks and words the clerk wrote in clear are not units. S = group in the frozen key and inside a word that reads as Italian in context. E = reads only if a digit is taken differently. N = group not in the frozen key, or inside a word that gives no sense, or a letter ending stuck on an unread stem.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8140 (8 May 1750) | 163 | 150 | 0 | 13 | 163 | 150/163 = 92.0% | 149/163 = 91.4% |
| R8137 (10 Jun 1746) | 145 | 129 | 0 | 16 | 145 | 129/145 = 89.0% | 110/145 = 75.9% |
| R8130 (8 Apr 1746) | 248 | 225 | 1 | 22 | 248 | 225/248 = 90.7% | 174/248 = 70.2% |
| R8102 fragment (19 Oct 1745) | 22 | 20 | 0 | 2 | 22 | 20/22 = 90.9% | 16/22 = 72.7% |

1. [measured] Command: `python3 -I score_v1.0.py <key> <held-out transcription>` in D1_decode; output in score_v1.0.txt.
2. [measured] Where the N units come from. R8140: 7 unread nomenclator groups, 2 endings on unread stems, 1 nonsense word of 4 groups (7 + 2 + 4 = 13). R8137: 5 uses of one two-digit group not in the key, 1 damaged group, 5 unread nomenclator groups (11 not in key), plus 5 key groups inside one unread word (11 + 5 = 16). R8130: 19 groups not in the key (6 uses of the same two-digit group, 2 damaged pieces, 11 nomenclator: 6 + 2 + 11 = 19), plus 3 key groups standing directly after an unread stem (19 + 3 = 22); 1 E.
3. [derived] The pooled figure (524/578 = 90.7%) is given for completeness only. The per-letter figures bind.
4. [measured] Training set, for information only and not a held-out figure: 1,187 of 1,205 groups are in the key (the key was built on this text, so this is circular).

## 7. Controls

Metric: mean log-probability per character of the decoded cipher words under the shared Italian model `it-cinquecento` in the Cyphersolver `lang/` folder. [measured] Command: `python3 -I controls_v1.0.py <key> <held-out transcription>`; output in controls_v1.0.json.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8140 | -1.57 | -3.43, rank 1 | -3.33, rank 1 | -3.63, rank 1 |
| R8137 | -2.16 | -3.38, rank 1 | -3.41, rank 1 | -3.57, rank 1 |
| R8130 | -1.87 | -3.49, rank 1 | -3.51, rank 1 | -3.60, rank 1 |
| R8102 fragment | -2.19 | -2.40, rank 1 | -2.13, rank 2 | -2.29, rank 1 |

1. [derived] Held-out test: the three letters and the fragment were not used to build the key, and they span 1745 to 1750 while the key was built on 1752 to 1753.
2. Not done: a matched-length solver run on shuffled ciphertext. The key was built by hand reasoning from repeats, not by a solver, so there is no solver to re-run. The ciphertext-shuffle control above is the nearest substitute.

## 8. Leads (none is a find)

1. Key A appears to read the whole 1745 to 1753 run. Transcribing the other 40 or so system-A records would give a full set of readings. Largest first: R8091 (4 pages), R8119, R8125, R8127, R8129, R8135 (3 pages each).
2. Hands B and C (8 records) look like one or two other systems. Not attempted. R8106 is endorsed "con un foglio", so hand B may be the cipher used for enclosures.
3. The "decipherings" named in the BL catalogue are the obvious outside check. Asking the BL which folios hold them is an Outlook draft for the owner to send, not something done here.
4. Content leads from the gists (see READINGS_INTERNAL): the 1752 Naples to Vienna marriage talk, the 1746 Holy Week prayer dispute and the Parma investiture, the 1753 search for an Archbishop of Naples.

## 9. Failures and limits

1. The transcriber already knew the key when reading the held-out digits. The digits were taken from the images, but this is not a blind transcription. A blind second reader is still owed for every letter.
2. R8090 (Jan 1745): the hand writes two digits so alike that I could not parse it. Not transcribed.
3. Hands B and C: structure not worked out.
4. About 25 four-digit nomenclator groups are still unread, and seven nomenclator values in the key are context guesses (marked tentative in the key file).
5. One two-digit letter group, one two-digit vowel group and a second stop mark turned up only in the held-out letters. They are proposed for key v1.1 in the internal file and were NOT applied to the figures above.
6. R8137 line 2 has one run I could not read; R8140 has one word that gives no sense as transcribed; training spots still unread are listed in K1_key (emendations file).
7. Dates in the triage table come from reduced images and are unverified for untranscribed records.
8. Prior art is a quick check only: see PRIOR_ART.md for what was NOT CHECKED.
9. No profile.json, NOTES.md or Cyphersolver write-up was made: this is an internal lead and the brief did not ask for one.

## 10. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_train_transcription | training transcription v1.0 freeze | 1adbef39b0213893f4c5eaabde5fbbd3f5d9123a2cfed3327e9a020bc4e911a5 | 4/4, 12:37:10 UTC |
| K1_key | key v1.0 freeze before held-out decode | 201a6630e256a7fd6b3a61f4ff7ee7f2366d71df9df1d40ca77f63da79922854 | 4/4, 12:38:34 UTC |
| T2_heldout_transcription | held-out transcription v1.0 freeze | 736fb89d85d1f19b0015cb59d420eccb7286c385c06870515274fc8cfc1f9c70 | 4/4, 12:42:17 UTC |
| D1_decode | first-pass decode, count, controls | afd14a5e579cb97afabf53bc36288cc845a4ca61d9c9cb761a49a61ce7fdede3 | 4/4, 12:45:15 UTC |

The stamp for this report folder as a whole is in out/S2_01/stamps (see STAMP_LOG.txt there). OpenTimestamps proofs were submitted and are pending.

AI-checked; no person has checked this by hand.

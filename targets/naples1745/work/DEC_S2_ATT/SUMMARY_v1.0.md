# DEC-S2-ATT: DECODE attachments, BL Add MS 20620 and Add MS 20681 (v1.0, 23 Dec 2026)

AI-checked; no person has checked this by hand. Read-only: nothing on DECODE was changed, uploaded, edited or commented. Only text was saved; no images were copied out.

## Bottom line

1. [measured] No documents of any type (cleartext, key, transcription, translation, deciphered text, other) are attached to any of the 66 records. No associated records are listed for any of them. No key-description fields are filled, and the "Available Documents" field is blank on all 66.
2. [derived] Contamination check: DECODE held no attached clear text, decipherment, transcription or key file for these records before our decode on 22 Dec 2026 (or at the time of reading, 23 Dec 2026 about 01:00 Brisbane).
3. [measured] Two things on the records still matter for contamination: (a) 16 records are flagged "Inline Cleartext: Yes, Italian", meaning clear-language words inside the letter images themselves; (b) R8371 (Add-MS-20681_1) is itself a record of type **Key** (1 page, image only, no attached documents). So a key image for the Add MS 20681 group has been in DECODE since 20 Sep 2024.

## Method

1. [measured] Signed in as malcolmmcbratney (navbar user menu and Administration menu visible). No bot check or CAPTCHA appeared. (An early stop was a false positive from my own check matching a "clickrecaptcha" UI language string in the page source. I confirmed it was not a challenge and restarted the run with a check for an actual challenge widget.)
2. For each record, three pages were fetched in Malcolm's Chrome at one request per 5.5 s or slower: `RecordsView/<id>`, `DocumentsList?showmaster=records&fk_id=<id>&cmd=reset`, `AssociatedRecordsList?showmaster=records&fk_id=<id>&cmd=reset`. 66 × 3 = 198 requests, 0 errors.
3. [measured] The Documents list had a stale session search filter ("rome") that hid rows. `cmd=reset` cleared it on every request.
4. Positive controls:
   1. [measured] Documents: R2 (Copiale) returned 4 documents with the same parser before and after the run (IDs 1 Transcription, 2 Translation, 3 Deciphered text, 1805 Key). The session stayed signed in to the end.
   2. [measured] Associated records: R2232 returned 1 link (to R2233, relation "Key") with the same parser. Links are one-way: R2233 shows none. So a link that another record holds to one of ours would not show on our records' pages. That gap is not closed (see Remaining gaps).
   3. [measured] Independent cross-check: the global Documents list, sorted by record ID descending, 20 pages = 400 rows, monotonic. The record IDs that have documents jump from 8387 to 8355 (none in 8371-8382) and from 8166 to 7966 (none in 8090-8145).

## Counts (arithmetic)

| Group | Records | Record pages (sum of "No. of Pages") | Documents | Associated | Inline Cleartext = Yes |
|---|---|---|---|---|---|
| Add MS 20620 (R8090-R8145) | 8145 − 8090 + 1 = 56 | 101 | 0 | 0 | 15 |
| Add MS 20681 (R8371, R8374-R8382) | 1 + (8382 − 8374 + 1) = 1 + 9 = 10 | 34 | 0 | 0 | 1 |
| **Total** | 56 + 10 = **66** | 101 + 34 = **135** | **0** | **0** | 15 + 1 = **16** |

1. [measured] Add MS 20681 pages: 1+1+4+1+4+7+9+2+2+3 = 34. The 101 for Add MS 20620 is summed in code from the 56 values in the TSV. In-page and Python sums agree.
2. [measured] Inline Cleartext = Yes (Italian), Add MS 20620 (15): R8115, R8122, R8125, R8129, R8130, R8132, R8133, R8134, R8135, R8136, R8137, R8139, R8140, R8144, R8145. Add MS 20681 (1): R8380.
3. [measured] Every record: Status N/A; Symbol Set Numerical; Cipher Type Unknown (R8371 blank, record type Key); Inline Plaintext No; Private Ciphertext True; Access Mode "Authentication required"; Sender, Receiver and Author blank. Created 28 Aug 2024 (20620) and 20 Sep 2024 (20681), owner/creator id 243 (from v1 note, R8090).
4. [measured] Records with a cleartext, transcription or key attachment: **none**. Uploader, file name and upload date are therefore not applicable.

## Side note (outside the brief's range)

1. [measured] R8372 and R8373 (skipped in the brief) are Add MS 8294 (Add-MS-8294_2, _3), dated "1600 -", record type Key, 3 and 15 pages, Inline Cleartext Yes (Italian). They belong to a different manuscript and are not linked to these records.

## Remaining gaps

1. Inbound associations: a record outside these 66 could link to them one way. The global AssociatedRecordsList returned only 1 row, so it can't be used to sweep this. Not closed.
2. Not checked: the R8371 key image content, and whether it matches our key for Add MS 20681. Out of scope here (no detailed reading); it is a contamination question for the 20681 work.
3. The global sorted list shows only documents visible to this account. Private documents of other users, if hidden from this account, would not appear.

Files: out/DEC_S2_ATT/ATTACHMENTS_v1.0.tsv (66 rows + header), this summary. Supersedes BLOCKED_v1.0.md (kept).

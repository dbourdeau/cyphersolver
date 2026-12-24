# Letter on a truce or peace, undated (ASMi cart. 1597 no. 157; DECODE R5457, catalogue 2413)

Status: read in part, open avenues (113 of 127 cipher words, 89.0 %)

## Document

One leaf, 414 signs in 127 cipher words, 14 holes, with clear Italian words between the runs. Writer, place and date are not known; the 1450 of DECODE is a placeholder. The writer speaks to *la S.V.*, was asked to bind himself to a truce, and says that it was concluded all at once.

## Cipher

Letter signs with two or three signs for all but two of the letters, signs for *che*, *como*, *non*, *per*, *et* and *quello*, and a few nulls. `key.tsv` has the values. The nulls are inferred from the sense.

Six signs are open, and three of them have a probable value, counted as holes:

- q with a raised a: *quella*, the polite address (maintainers' proposal, parallel to the sign for *quello*).
- v with a dot: q, in *supplicando quela* (maintainers' proposal; the contributor has *uela*).
- barred q with a raised a: *quale* (contributor's proposal).

## Test

`python docs/_validate.py r5457` (401 read signs, 52 types, it-cinquecento: key -2.022 a letter, random keys -4.219, z 10.1; key fitted to shuffled text -2.676 at best): **pass**. `python targets/r5457/decode.py --check` reproduces the decryptions, checks that every departure of the reading from the key is marked, and prints the counts.

The contributor's held-out test gives 312 of 357 letter signs in agreement (87 %), and none of 8,000 shuffled keys reached the real score. It was not run again here.

## Transcription doubts

- `Cb` (row 4, *obligar*) - read: b; checked: image, decode; the contributor's list had CT (u). Enlarged, the sign is c with a plain tail, as in *debea* (row 7); the CT signs of rows 1 and 3 have a second stroke below the tail. Changed on 23 December 2026, so the word needs no correction (113 words read, not 112).
- `?` (row 8, *desidero*) - read: open; checked: image, decode; a blot covers all but a stem, a short bar and a dot. The word needs r.
- `+` (row 9, *stato*) - read: c by the key, t in the word; checked: image, decode; a cross with a very short left arm, so it may be the dotted t with its dot run into the stroke. Kept as a hole.
- `V.` (row 12, *uela*) - read: open; checked: image, decode; v with a dot below, clear on the leaf. q is a proposal.
- `q-a` (row 5) and `qa` (rows 7, 9, 11, 12) - read: open; checked: image, decode; only the sign of row 5 has a bar, so they are two signs.

## Remaining gaps

- Six open signs, 12 places - blocker: workable; no key sheet with these signs has been found.
- Two letters supplied or corrected (*desidero*, *stato*) - blocker: illegible; a blot, and a sign that may be a clerk's slip.
- One AI-assisted reader - blocker: workable; a blind second transcription.

## Open avenues

- Compare the alphabet and the name signs with Albertoni 97 (DECODE R2853) and the Tranchedino codex (Vienna, Cod. 2398), and look at the sideways key sheets of cart. 1598 at full size.
- A blind second transcription of a sample of the signs.

## Escalation

- [x] siblings: the leaf stands alone in catalogue 2413; no other record of cart. 1597 in this hand was found when the box was sorted (targets/sforza1597).
- [x] clear-pages: no clear copy; the clear words between the runs agree with the reading.
- [x] known-keys: the alphabet rows of the key sheets of cart. 1597 (115) and cart. 1598 (93) were looked at on contact sheets on 23 December 2026 and none matches. This was a quick look, not a sign-by-sign comparison, and about a dozen sheets of cart. 1598 lie sideways and are too small to read there; the sheets of cart. 1598 that carry a date or a known name are of the 1520s or later. Albertoni 97 and the Tranchedino codex have not been compared.
- [x] print: no edition of the text found; see Prior art.
- [ ] key-rebuild: the open signs were tried from the sentence only.
- [ ] retry: a blind second transcription has not been made.

## Prior art

DECODE has the record without a decipherment (status N/A). No reading was found in this repository, in the AI Decipherment Register (HCPortal, copy of 23 December 2026) or, by the contributor's report, in Tomokiyo's Cryptiana and by phrase searches. Cerioni (1970), who edits Sforza keys, was not seen.

## Provenance and licence

Transcription, key, reading and translation are by Mikael Hammarlind (issue #3333, 23 December 2026), who gives them under CC BY 4.0. Claude was used for the work. An AI agent for the maintainers put the text into the files here, marked every place where the reading departs from the key, counted the words and looked at samples on the image. No person is recorded as having compared the signs with the images. The images are DECODE's and none is in this folder.

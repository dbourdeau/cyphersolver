# Letter on a truce or peace, undated (ASMi cart. 1597 no. 157; DECODE R5457, catalogue 2413)

Status: read in part, open avenues (112 of 127 cipher words, 88.2 %)

## Document

One leaf, 414 signs in 127 cipher words, 15 holes, with clear Italian words between the runs. Writer, place and date are not known; the 1450 of DECODE is a placeholder. The writer speaks to *la S.V.*, was asked to bind himself to a truce, and says that it was concluded all at once.

## Cipher

Letter signs with two to five homophones for the common letters, signs for *che*, *como*, *non*, *per*, *et* and *quello*, and a few nulls. `key.tsv` has the values. The nulls are inferred from the sense.

Six signs are open, and three of them have a probable value, counted as holes:

- q with a raised a: *quella*, the polite address (maintainers' proposal, parallel to the sign for *quello*).
- v with a dot: q, in *supplicando quela* (maintainers' proposal; the contributor has *uela*).
- barred q with a raised a: *quale* (contributor's proposal).

## Test

`python docs/_validate.py r5457` (401 read signs, 52 types, it-cinquecento: key -2.036 a letter, random keys -4.218, z 10.0; key fitted to shuffled text -2.701 at best): **pass**. `python targets/r5457/decode.py --check` reproduces the decryptions, checks that every departure of the reading from the key is marked, and prints the counts.

The contributor's held-out test gives 312 of 357 letter signs in agreement (87 %), and none of 8,000 shuffled keys reached the real score. It was not run again here.

## Remaining gaps

- Six open signs, 12 places - blocker: workable; no key sheet with these signs has been found.
- Three letters supplied or corrected (*obligar*, *desidero*, *stato*) - blocker: illegible; clerk's slips.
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

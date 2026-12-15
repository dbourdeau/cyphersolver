# gameiro1824: addendum of 9 Dec 2026 (two more AHI pieces read with the same key)

Credit first: the key is ajbeling's (PR #1583, merged in `targets/gameiro1824`). Nothing here changes `key/key_v1.tsv`; `key/key_additions_0912.tsv` lists the few extra values.

## New pieces (private images taken at the AHI; no image is published)
1. **AHI 271-4-3 (18)** (not in the catalogue), no. 16, London, 20 May 1825, Gameiro Pessoa to Resende, on Brant's departure: a cipher of 422 groups, same mixed nomenclator (letter pairs, numbers 1-62, drawn signs). Read: the Portuguese court's decision to recognise the Empire by a diploma (Sir Charles Stuart), with the concessions Portugal wants. Cipher about 98 % read; the first ten groups and one sign (`pe`) are not.
   - Two blind AI transcriptions (Claude Opus, no key): 509 tokens, 7 disagreements, settled on the full-resolution image (two heavy-end signs read DASHC on both lines; the others by sign vocabulary).
   - Measure registered (DigiCert RFC 3161, 09/12/2026 19:06:56 GMT; `verification/oficio16_prereg/`). **It missed the registered bar:** word share S = 0.743 with the transcribers' letter-shape names mapped to the key's (br = lr, rp = rx, np = nx, dp = dx), 0.635 with the names as written; threshold 0.85; the best of 200 shuffled-key witnesses scored 0.20. The word-share metric ignores words under 4 letters and period spellings, and about 3 % of the groups have no key value. Disclosure: one exploratory decode was made before the registration, to see why the sign names did not match; the mapping and the arbitrations were chosen after it.
2. **AHI 233-1-3 (23)**, Secreto no. 1, Vienna, 8 Oct 1829, Maceio to Aracati, paragraph II (333 groups, 13 lines) with a period "Decifrado" of the same text (PDF pp. 9-10, bleed-through, strike-outs). The 1824 key, unchanged, decodes it (coverage 0.94, S = 0.717 against 0.29 for the best witness; post hoc, since the decode was seen before the check). The decipherment gives 36 = v, 34 = f, 42 = z, 62 = h. So the legation of Vienna still used the London nomenclator in 1829.

## Not read
AHI 224-4-13 (24), Paris 12 Mar 1823 (numeric cipher, numbers 1-25 with key markers K18, K4, K21): the 1824 key does not apply (15 is the most frequent number there; it is a null in this key). The "draft translation" the AtoM mentions is not on the three pages. See the HANDOFF of the working folder.

## For the maintainers
AtoM `Lon-Ofic_271-4-3_1826-11-02` is catalogue 4298 (contents: the fall of Recife, 1824); its AtoM date 1826 is wrong.

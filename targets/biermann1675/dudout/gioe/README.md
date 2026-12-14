# Biermann to Gioë in England, 1675: ten letters read in part with the image-55 key (K55), unchanged

Contributed by Brice Dudout, 17 Nov 2026. Same key as this folder (`../key_K55.tsv`, frozen 26 Oct 2026, SHA-256 10bb44c8…;
additions file `../key_K55_additions.tsv` unchanged). No value was added for these letters.

- Letters: 23 Jan, 30 Jan, 6 Feb, 13 Feb, 9 Mar, 15 May, 22 May, 1 June, 5 June, 11 June 1675 (images 28-29, 36, 46, 56,
  86, 185, 195-196, 207, 219, 229). The 12 January letter is Tomáš Pavuk's (issue #720) and is not here.
- Correction to our survey of 27 Oct: the letter of 9 January on images 11-12 is addressed "Gioë en Moscow"; it belongs to
  the Moscow family (numbers to ~760), not to the England letters. The 2 and 5 January letters to England are in clear.
- Protocol: preregistration frozen before any transcription (SHA-256 d4bdc0c2…); two blind transcription passes by two
  readers who saw neither the key nor each other's file (1,375 of 1,433 aligned groups agree, 96%); disagreements
  settled on the image; files frozen before the count. Readers and arbitration: Claude (Anthropic) models; no human
  palaeographic check.
- Count: 515 cipher words, 451 sure on the sheet alone (0.876), read in part; 499 (0.969) with the additions file and
  forms identified by shape. Per letter 0.851-0.900 (`count_words.txt`).
- Descriptive check (not a validation): coverage of the 1,535 groups by the sheet 96.3% (99.0% with additions); 4-gram
  French model, K55 against 200 permuted keys: rank 1/201, z 3.5 (`witness_lm.txt`).
- Confirmations of open values: 123 = King of England (7 occurrences), 419 = flotte (2). 154 is the Swedish ambassador, as
  the sheet says ("Svenske Ambr."); our frozen `../key_K55.tsv` still labels 154 "d'Espagne"
  (a slip of 27 Oct). We leave that file unchanged so that `../decode.py` keeps its hash check; `key.tsv` of this
  folder already has "Svenske Ambr.". 154 is a whole-word code, so no decoding changes.
- Reading and English translation: `reading_1675_gioe_england.md`. Transcriptions: `transcription_gioe_<ID>.txt`
  (decode with `python ../decode.py <file>`).
- Images: Rigsarkivet Arkivalieronline, linked only.

## Prior public readings (added 7 Dec 2026)

These readings were made on 17 Nov 2026 and held back while #720 was open; they are sent only now. In the meantime
**minimumnz** published readings of four of these letters with the same key: Gioë 23 Jan (#1287), 30 Jan (#1292),
6 Feb (#1293) and 13 Feb (#1296), all of 5 Dec 2026, now in `../../minimumnz/`. His are the first public readings of
those four letters. Ours are filed here as an independent confirmation only: they agree on 123 = King of England
(7 contexts), 419 = flotte, 273 (in the West Indies), "dilatoire", "asseurez"/"menagerez" and 279 = Suédois. The other
six letters (9 Mar, 15 May, 22 May, 1, 5 and 11 June) are not read elsewhere in this folder, as far as we can see on
main of 7 Dec 2026.

# fuentes1605: Philip III to the Count of Fuentes, governor of Milan, 1604-1607 (BNE Mss/8695, vol. 1): royal cipher, key v4 passed a fourth held-out test after three failures

**Decoded, not read. The first three held-out tests failed; the fourth passed (see the update below).** Each letter has a clear leaf of the time beside it in the volume (Fuentes's chancery decipherment, it seems). The text is theirs; no new reading is claimed. This folder gives a proposed key of the cipher and ten transcriptions. The key fell short of the similarity bar on each of the three letters it had not seen (0.796, 0.766, 0.764; bar 0.80), and the third test was flawed. **Current state: key v4 and a second, independent transcription of N4, N7 and N23 are in `v4/` (see `v4/NOTE.md`), and they replace the first transcriptions of those letters. When `v4/` was filed, key v4 had not been tested; its test is in `v5/`.**

**Corrected on 23 December 2026, after the tests:** the other seven letters were reread against the images (`ERRATA.md`). The cipher of N19 (test 2) had its first lines out of order and its clear text had wrong words; N20 and N6 had wrong signs; N8, N9 and N16 had words in the clear text that are not on the leaf. Use `v4/transcriptions/` where a file exists there. Three values were added to key v4. No test was run again.

**Update, 23 December 2026, afternoon: key v4 passed a fourth held-out test (letter of 8 April 1604, N15): coverage 0.948, similarity 0.834, best shuffled key 0.298. It is a fourth try after three failures. Key v5 (346 values, 348 with the erratum on N10 in `v5/ERRATUM-N10.md`; from N15 and four more letters, including a copy of a letter of Baltasar de Zúñiga and a letter of the Duke of Lerma in the same cipher) is proposed, not validated. See `v5/NOTE.md`.**

## Documents

Biblioteca Nacional de España, Mss/8695, vol. 1 (papers of the Count of Fuentes). "PDF" is the page of the library's file; folios are the modern pencil numbers. All letters are from Philip III. They are countersigned by Pedro Franqueza, except N20 (Andrés de Prada) and N16 (a copy without signature).

| here | date | cipher | clear leaf | groups | use |
|---|---|---|---|---|---|
| N8 | Valladolid, 2 June 1605 | PDF 855 (f. 899) | PDF 856 (f. 901) | 237 | learning |
| N9 | Valladolid, 2 June 1605 | PDF 858 (f. 903) | PDF 859 (f. 904) | 509 | learning |
| N16 | El Pardo, 30 Nov. 1606, copy of the letter to the Count of Benavente | PDF 881 (f. 930) | PDF 882 (f. 931) | 348 | learning |
| N17 | El Pardo, 30 Nov. 1606 | PDF 884 (f. 934) | PDF 885 (f. 935) | 327 | learning |
| N6 | Valladolid, 20 Jan. 1605 | PDF 848 (f. 891) | PDF 849 (f. 892) | 249 | test 1, then learning |
| N19 | Valladolid, 6 Jan. 1605 | PDF 898 (f. 950) | PDF 899 (f. 951) | 266 | test 2, then learning |
| N20 | Madrid, 18 April 1607 | PDF 901 (f. 954) | PDF 902 (f. 955) | 222 | learning (round 3) |
| N23 | Valladolid, 20 March 1605 | PDF 910-911 | PDF 911-912 | 759 | learning (round 3) |
| N7 | undated copy: the Duke of Bouillon's offers, sent with N6 | PDF 850-851 | PDF 851-852 | 619 | learning (round 3) |
| N4 | Valladolid, the 22nd (month not read; probably 1604, as the siege of Sluis is current) | PDF 33-34 (ff. 31-32) | PDF 34-35 (ff. 32-33) | 862 | test 3 |

Subjects: Dutch settlements planned with French leave and the galleys of Genoa (N16, N17); the Duke of Lorraine's heir and the Mantua match (N9); the King of France and the English Catholics (N8); a paper sent by Archduke Albert (N6); the Duke of Bouillon and a letter of Baltasar de Zúñiga (N19); the Pope and Venice (N20); French designs on Italy and the Grisons (N23); the Duke of Bouillon's offers (N7); Carlos Henart, once secretary of Biron, and the Duke of Bouillon at Sedan (N4).

The clear leaves are transcribed as running text, without the crossings-out, and without the words that are already in clear in the letter. In N8 the clear leaf starts after the clear part of the letter. In N9 a few words of the clear leaf could not be read and are left out.

Images: the PDF was downloaded by hand from bnedigital.bne.es on 23 December 2026. Its pages carry "© Biblioteca Nacional de España" and the file states no licence; the reuse terms were not established. No image is in this folder.

## The system

Syllabic and homophonic, with a nomenclator (`key.tsv`, 252 values):
- numbers 1-89 in rows of five, consonant + vowel, some rows forward and some backward: 1-5 sa se si so su, 6-10 tu to ti te ta, 16-19 ma me mi mo, 20-24 bu bo bi be ba, 25-29 da de di do du, 50-54 cu co ci ce ca, 60-64 na ne ni no nu, 65-69 pu po pi pe pa, 70-74 ru ro ri re ra, 80-84 lu lo li le la. The rows 11, 30, 35, 40, 45, 55, 75 and 85 are less sure (status `grid` means the value is inferred from the row and was never seen in a learning letter);
- signs for single letters: q n, V and a crossed 4 e, 90 e or a, 97 and 289 s, 311 and f r, r o, m i, 94 l, 95 m, 99 y, d u, D d;
- words: 101, 500-502 que, 504-506 de, 237 para, 172 duque, 212 estado, sas *rey de Francia*, dir *Francia*, Ko pro, Ke pre, and so on;
- two dots over a syllable double its consonant (81: llo, 84: lla, 72: rri); a long curl or a small o above marks a null.

`status`: `attested` (seen twice or more in the learning letters), `once`, or `grid`.

## Method and tests

1. N8, N9, N16 and N17 were transcribed with their clear leaves; `learn.py` aligns them (hand seeds, then repeated best alignment); the table was set by hand in `build_key.py`.
2. **Test 1** (`PROTOCOL.md`, `MEASURE-N6.txt`). Key v1 (213 values, kept as `v2/key_v1.tsv`), scorer and protocol hashed before PDF 848-849 were opened by this agent; the cipher of N6 was transcribed and hashed before its clear leaf. Coverage 0.844 (bar 0.90), similarity 0.796 (bar 0.80), best of 200 shuffled keys 0.309. **Failed.** Most of the groups without value belong to a run of 300-series numbers (302-310) that the learning letters did not have.
3. N6 then became a learning letter (`v2/align_N6.txt`): 22 values added (key v2).
4. **Test 2** (`PROTOCOL-2.md`, `MEASURE-N19.txt`). Key v2 hashed before PDF 898-899 were opened. Coverage 0.908, similarity 0.766, best of 200 shuffled keys 0.306. **Failed** on similarity. The decode follows the clear leaf closely in its second half; in its first lines the cipher order and the clear leaf differ in places (the later rereading showed that our transcription of those lines was at fault, and that the reference had wrong words: `ERRATA.md`).

5. N19 then became a learning letter, with three more letters and their clear leaves (N20, N23, N7; `v2/align_v3.txt`): 20 values added by hand (key v3, 252 values; key v2 kept as `v2/key_v2.tsv`, its build script as `v2/build_key_v2.py`).
6. **Test 3** (`PROTOCOL-3.md`, `MEASURE-N4.txt`), the last one. Key v3, scorer and protocol hashed before PDF 33-35 were opened. Coverage 0.957, similarity 0.764, best of 200 shuffled keys 0.295. **Failed** on similarity. 37 groups had no value (marked signs, rare words). **The test was also flawed** (`DEVIATIONS-3.md`, written after the measure): parts of the clear leaf were seen before the cipher was transcribed, and our transcription of the clear leaf, the reference of the test, has words that are not on the leaf. The figure says little about the key; the test stays a fail and was not scored again.

`python3 score.py N4` repeats test 3. To repeat test 2, use `v2/key_v2.tsv` as `key.tsv`. To repeat test 1, run `score.py N6` in a copy of the folder where `v2/key_v1.tsv` is renamed `key.tsv`. All hashes are in `FREEZE.txt`; a trailing space was later removed from `learn.py`, so its hash differs.

With key v3 the first five learning letters score 0.98-1.00, but the four added in round 3 score only 0.84-0.89 (N19 0.836, N20 0.894, N23 0.853) and N7 0.564, although the key was drawn from them. All three test letters are far above the shuffled keys (about 0.30). Three tests, three failures at about the same level (0.76-0.80) while the key grew from 213 to 252 values: the gap is probably not only missing values. Likely causes, not separated here: known errors in our transcriptions (N4 clear leaf, N7, N23; see `DEVIATIONS-3.md`), homophones and word signs still unknown, and clear leaves that do not follow the cipher word for word (N7 is a copy whose clear may be a different version). The key works in the main, but it was not shown to be complete enough at the bar set beforehand.

## Limits

- AI agents did the transcriptions, the key and the tests. N4, N7 and N23 have a second transcription by another agent (`v4/`). For the other seven, another agent transcribed the clear leaves again and five cipher lines each without seeing ours; the other cipher lines were only compared with ours in view (`ERRATA.md`). No person has checked the signs.
- Hashes stayed on our machine.
- Some signs are uncertain: the long curl (null), the "L" sign (a), the hooked 4.

## Prior art (23 December 2026)

- This repository, pull requests and issues: nothing on Mss/8695 apart from #3283 (`vivas1610`, another cipher of the same volume). No target on Philip III's letters to Fuentes. The key tables of `sessa1593` (1592) and `sessa1593/binasco1592` were looked at: they are other ciphers. Other Spanish keys of the repository were not compared one by one.
- Cryptiana `spanish4.htm` (Philip III): describes Cg.48 (1604-1618, from Devos), a general cipher whose nomenclator also uses numbers in the 200s and 400s. Its tables are not printed there, so we could not compare; Cg.48 may be this cipher or a relative. Cp.58 (1604) and Cg.47 (1604) are described as different in structure.
- DECODE public list of records (metadata, checked the same day for #3283): no entry for Mss/8695 or the Count of Fuentes in 1605.
- Not consulted: Devos 1950, the source of Cg.48. A comparison by someone with the book would settle whether this key is already printed.

## Other ciphers in the same volume

- **The letter of 1593** (Philip II to Fuentes, PDF 22-32): its cipher looks to be the "Syllabic Numerical Cipher (1593)" between Fuentes and Philip II published by S. Tomokiyo on Cryptiana (`spanish3.htm`, = Nevers no. 59): the word signs *sos*, *sis* and *vul* of that table occur in it. Only seen, not checked against the table. The key is published, so it was not rebuilt here.
- **The letters of 1602** (PDF 868, 895-896): three-digit groups only. Not worked on.

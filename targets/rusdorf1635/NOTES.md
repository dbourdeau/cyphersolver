# rusdorf1635: Rusdorf's letters from London, December 1635 to 1636, with number cipher (BSB Clm 10424, f. 219-251)

Status: in progress. **Decoded, not read; one test failed and one was inconclusive.** The key is proposed, not validated. Counted strictly, 323 of 578 cipher items are sure (55.9%). No second blind reading was made and no human has read the manuscript.

Before relying on this, two things were not done: no biography was searched for a clear text of these letters (two printed editions were, by OCR: nothing found, see Prior print), and views 484-491 were not opened for this work (an earlier survey saw no cipher there).

The copies were made from images 800 pixels wide; the library serves 1,868. The review of PR #3402 (an AI agent) compared views 453 and 454 with the large images: all 97 cipher groups agree. The other views were not compared.

Prepared with Claude agents, for Brice Dudout (23 Dec 2026). The working files are in French.

## The document
Munich, Bayerische Staatsbibliothek, Clm 10424 (Collectio Camerariana), digitised microfilm [bsb00116472](https://www.digitale-sammlungen.de/en/view/bsb00116472?page=445). The library calls the volume copies of the French correspondence of Baron de Rusdorf. No image is in this folder.

- French with Latin and a little German, in clear, with numbers inside the sentences. No decipherment is written over them.
- Cipher was seen in views 445-458, 459, 469-473, 475-479 and 507-512 (f. 219-251). The letters are dated London, December 1635 to spring 1636, then a later undated one (f. 249).
- **Recipient not established.** The letters open "Monsieur". A margin on view 465 speaks of writing "ad Theobaldum Mauritium", and the section that starts at view 483 is headed "A Mons.r Maurice", so Theobald Maurice is probable. Two letters printed by Loen point the same way (see Prior print).
- An earlier note in this repository's working papers dated the series 1625-26. The leaves say 1635 and 1636.

## Prior print (searched 23 Dec 2026, by the public OCR of the BSB scans)
**No printed text of these cipher letters was found.** OCR can miss words and dates, so this is not proof that none exists.

- **Cuhn, *Memoires et negociations secretes de Mr. de Rusdorf*, 1789**, vol. I (bsb10717032) and II (bsb10717033). Vol. I closes with a letter from London of January 1627 (view 826). The last dateline found in vol. II is The Hague, May 1630 (view 819). Opened: vol. I views 5-14 and 822-830; vol. II views 5-12 and 638-646, and views 812-830 for their datelines only.
- **Loen, *Consilia et negotia politica*, 1725** (bsb11056958). Every OCR hit for 1635 and 1636 was looked at in its line. Opened: views 670-677 and 734-742, with the catalogue of recipients on view 742; views 517-521 and 713-733 for headings and datelines only. The London letters of these months are other letters: to Camerarius (CXXX, 10 Dec 1635; CXXXI, early 1636), Janson (XCIII), an unnamed "Monsieur" (XCIV, 6 Feb 1636, in French, about employment in France), Alting (XCV), Perrot (XCVI), Dury (XCVII) and Rumpf (XCVIII). Two letters headed to Theobald Maurice, CXIX and CXXI, are dated January and March 1637.
- Words searched in all three volumes with no hit: Stralendorf, Fugger, Weckherlin, Weckerlin, Arondel, Hausman, Rhenen, Genevensis. "Geneve" has one hit (Cuhn I, view 675, in a volume that ends in 1627).
- Not searched: the 1727 issue of Loen (bsb10491499) and biographies.
- DECODE, searched as Rusdorf and as Rusdorff: the same five records, R4333-R4337, all from the Oxenstierna papers in Stockholm.

Two printed letters support Maurice as the recipient, without proving it:
- To Camerarius, London, 10 Dec 1635 (CXXX): Rusdorf says that he has written at more length to Theobald Maurice. The first letter here is dated London, 9/19 December 1635.
- To Alting, February 1636 (XCV): Maurice is to keep only his name and authority in the church collection while a substitute does the work. The clear end of the letter of 3 February 1636 here (view 471) gives its recipient the same advice.

Rusdorf's other ciphers in this repository use another key: [`rusdorff1625`](../rusdorff1625/NOTES.md) (letters 16-87 with homophones 24 apart, codes 187-760, Latin) and [`rusdorff1628`](../rusdorff1628/NOTES.md) (R4334-R4335 are a one-letter shift; R4333 is unread, so its key is not known).

## The cipher
- **Numbers 20 to 97 are letters, in blocks of consecutive numbers**: 20 f, 23-25 m, 26-28 s, 29 z, 34-35 y, 36-38 r, 40-41 l, 42-45 e, 46-47 d, 49 k, 52 q, 55 x, 61-63 p, 64-67 i, 69-70 c, 71-72 b, 74-76 h, 77-80 o, 81-84 u/v, 85-87 t, 88-90 n, 93 g, 94-97 a. Numbers under 20 mean nothing, unless they have a stroke above (see "Numbers with a stroke").
- **Numbers from about 100 to 3200 are words and names, in the alphabetical order of the French** as far as the proposed values go: 214 Allemagne, 226 ambassadeur, 1109 Espagne, 1269 France, 1719 main, 2100 Palatinat, 2473 Roy, 2755 teste. Several numbers can share one value (2502-2507 are the writer).
- A clear ending can follow a code: 574 + "ain" = chapelain, 668 + "oit" = conseilloit.

### Numbers with a stroke (24 December 2026, after the tests)

The review of #3402 noticed a stroke above the 19 of `46.77.19.45` on view 453. We looked again at the enlarged strips kept from the first copy (from the 800-pixel images; not every cipher line has a strip). Three numbers have a stroke; our transcription had left it out:

| View | Numbers | Unmarked value | Proposed | Ground |
|---|---|---|---|---|
| 453 | 46, 77, **19**, 45 | null: *doe* | nn: *donne* | the review's reading; "ou au moins donne de 1912 pour faire de 1622" |
| 451 | 26, 44, 70, 42, **37**, 81 | r: *seceru* | ss: *secessu* | "Quis mihi vitio igitur vertere potest si cogito de secessu": good Latin, a withdrawal |
| 450 | 2443, **2308** (stroke above the 8) | open code | - | "de leurs 2443, 2308, et maximes"; not explained |

So a stroke may give a number a second value, a double letter, and a marked number under 20 need not be a null. The unmarked numbers under 20 on the strips still read as nulls (*sed*, *train*, *froid*). **Two words are not a proof.** Nothing is added to the key, both words stay holes, and the count is unchanged. The frozen transcription is left as made. Next step: look for strokes on every cipher line of the 1,868-pixel images.

No key file of this repository matches (script over 7,217 key-like files; best agreement 27% on shared numbers).

## Why the letter key is credible
Spelled words fit the clear sentence around them in three languages:
- "nolunt **redargui** et **cogi**"; "ut **auerso** animo ita vultu"; "il n'aime pas **seria rerum**"
- "l'agent **nicolaldi**", "au sieur **gerbier**", "Mr **senetere** en France", "aux **puritains**", "lettres de **repressa**illes"
- "es wechst ihm **ubern kopf**"

Two code values are supported by a clear passage: a courier is "natif de 1327" on view 453 and "natif de Geneve" on view 457; letters go "au 2241 et au Vice 564" on view 453, and view 456 names the King of Hungary, Baron Stralendorf and Count Fugger.

## Tests (protocol hashed before views 508-518 were opened by the author of the key)
| test | result |
|---|---|
| Held-out passage, chosen by view number only | views 508-518; cipher on 508-512 |
| Two blind copies without the key | 60 of 60 groups identical |
| 1. Letters, frozen key | **inconclusive**: 32 letters, 40 required. Score -1.355; none of 5,000 value permutations and 2 of 5,000 block permutations do as well |
| 2a. Codes, blind guesses against alphabetical order | **failed**: rho -0.10, 3,291 of 5,000 permutations do as well |
| 2b. Same guesses against the key (descriptive, judged by the author of the key) | same person or country for 14 of 18 shared codes |
| `docs/_validate.py`, mostly on the text the key comes from | **weak**: z 6.6 against random keys, 1.5 against a key refitted to shuffled text |

On test 2a: the blind reader answered with full titles ("Prince Electeur", "Roy d'Espagne") where the key has "Altesse" or "Espagne", which breaks an alphabetical comparison. This is an explanation found afterwards; the test stays failed.

## Count
| part | spelled groups sure | strong codes | proposed codes | open codes | strict |
|---|---|---|---|---|---|
| views 445-507 | 63 of 77 | 230 | 104 | 107 | 293 of 518 |
| views 508-512 (held out) | 2 of 8 | 28 | 3 | 21 | 30 of 60 |
| all | 65 of 85 | 258 | 107 | 128 | **323 of 578 = 55.9%** |

"Strong" means two separate contexts, or a clear passage nearby, in the judgement of one AI reader who made the key. Proposed codes count as holes. Views 445-507 were transcribed by that same reader, once.

## Seen after the tests
`key_after_test.tsv` holds five values noticed in the held-out passage, among them 60 = w ("le sieur **wekerin** m'assiste bravement": Weckherlin). They are not in the frozen key and not counted.

## Remaining gaps
- 128 open and 107 proposed code occurrences: workable, by a second blind reader and by the alphabetical order.
- Second blind transcription of views 445-507, and a blind reading: not attempted.
- Biographies and the 1727 issue of Loen: not attempted.
- 20 spelled groups that are not clean as written (scribal slips, doubtful figures, abbreviated names).

## Files
`key.tsv` letters, `codes.tsv` code values with their status and basis, `decryption.txt` and `counts.json` (from `build.py`), `validation.tsv` (from `make_validation.py`), `verification/frozen/` protocol, copies, tests and hashes as made. Hashes were made on one machine, with no outside timestamp.

`verification/test1_portable/`: the script of test 1 (added 24 December 2026). The hashed `test1.py` (listed in `verification/frozen/GEL-3.sha256`, kept by the author unchanged) holds a path of the author's machine and reads two private corpora, so it is not published. This version has the same key, copies, scoring and seed, and reads the letter counts of the same corpora from `fr_la_counts.json.gz` (runs of one to four letters; French diplomatic letters of about 1700-1710 and printed Latin documents, largely medieval charters). `python test1.py` prints the figures and compares them with `frozen/resultat-test1.json`: **the same**, so test 1 stays inconclusive (32 letters, 40 required). `tools/frozen_attributes.py --verify` skips the absent hashed file.

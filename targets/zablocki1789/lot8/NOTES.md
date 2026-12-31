# Lot 8: Zabłocki, Berlin 1780–1785 (ZbPop 20)

**Status: decoded, not read.** One AI reader made the transcriptions. There is no blind second copy, and no person has checked anything. No share of words read is given. Three despatches have a full French reading and an English translation (No 32 of 14 October 1780, No 47 of 30 December 1780, No 2 of 13 January 1781: `texts-french.md`, `texts-english.md`). For the others there are only line-by-line decryptions and Polish summaries.

* Source: AGAD Warszawa, Zbiór Popielów 20, 352 scans (`scan-links.tsv`). Catalogue 422. Bernard Zabłocki, Polish resident in Berlin, to the minister in Warsaw ("Monsieur", from late 1780 "Monseigneur"); in 1785 several despatches go to the King ("Sire").
* 163 cipher despatches: 1780 (Nos 13–47; Nos 27, 35, 36, 45 are not in the volume), 1781 (Nos 2–63), 1783, 1784, 1785, and one stray despatch of 20 December 1788. The AGAD inventory gives "163 sztuk" for this unit, the same number.
* Follows lot 6 (#4493, #4811) and lot 7 (#4961). Contributed by Krzysztof Atlasiewicz, with Claude (Anthropic). Transcriptions, decryptions, summaries and added values CC BY 4.0. Images are linked, not included; their reuse terms were not confirmed.

## The key
Not ours: key B v4, `../lot4/key/key_B_v4.tsv` (Malcolm McBratney's key B, completed by Brice Dudout), used unchanged. It fits every despatch of 1780–1785 without change.

Decryptions were made with `../lot6/decode.py`, key B v4, `../lot7/added-values-no1-66.tsv` and `added-values-zbpop20.tsv` (25 new values, A/B/C as in lot 7). Marks: `*` added value, `~` status T in key B, `<x|code>` value of the group without its letter, `[code]` no value, `[TEXT_IN_CAPITALS]` clear text in the despatch. About 1.4 % of the tokens have no value.

Abbreviation letters under a number cut letters from the end of the value: a = 1, b = 2, c = 3, d = 4, e = 5. A small curly tail under a number is the letter d (written `_d`).

## Test
Same test as lots 6 and 7: French letter 4-grams across group junctions, S and P values of key B v4 only (no added value), against 1,000 shuffled keys. Not pre-registered. All 163 despatches rank 1/1001. The weakest are short texts: 20 December 1788 (40 groups, z = 3.1), 17 May 1785 (159 groups, z = 4.9) and the annex of 30 July 1785 (203 groups, z = 7.1).

## Outside checks
Blind historical queries (questions only, no deciphered text) were answered from Politische Correspondenz 44–46, Rödenbeck's Tagebuch III, Dohm, Reimann and the Deboli correspondence 1781–1782. Matches with sources independent of Zabłocki, among others:
- 19 Sept 1780: "on Saturday count Reuss, grand marshal, died aged 69": Heinrich IX Reuss died Saturday 16 Sept 1780, aged 69. This sentence stands in clear in the despatch, so it confirms the date and not the key.
- Nov 1780, on "De la littérature allemande": the phrase the King gave to Heineccius was really by "Eberti"; L. Geiger's edition shows it was by Adolf Ebert. Hertzberg's objection about Thomasius, refused by the King: Rödenbeck III 241–242.
- Dec 1780: on the first news of Maria Theresa's death the King invited the Prince of Prussia to dinner "on Sunday": the first, premature news reached the King on Saturday 2 Dec (PC 45, 75).
- 1780: the King angry that Russian troops leave Poland (PC 44, 487, 544); resident Axt neglecting his work and recalled (PC 44, 517–518); Hertzberg's haemorrhage, late Nov (PC 45, 63; this stands in clear, so it does not test the key).
- 1783: the Prussian envoy at Constantinople working against Russia (Gaffron affair, Dohm II 42–44); 3751 = Panin, death reported 29 April 1783.
- 1785: the King's night attack 18/19 Sept (Rödenbeck III 336); the Black Eagle for the Duke of Courland reported early in October, then called false, granted 26 Oct.
Dependent matches (Warsaw repeating Zabłocki): the white lady of January 1781 (Deboli 1781, 49–50) and the household dismissals of Dec 1780 (ibid. 31). These two come from the answer to a blind query. The contributor has not seen the pages of the edition, so the quotations are not verified.

## Doubts and disagreements
- 615 is "vienne" in key B, but in 1780 No 39 (postscript) and No 40 it must be "vous" (615_a = vou-). Not put in the values file, because that would override the key elsewhere.
- 3747 = Cobenzl is a guess (grade C). 2105_b may be "nay" (de Launay) in No 41, against 2105 = naissance in lot 7.
- 25 Jan 1783: the cipher spells "Raynal" by syllables: the King kept him two and a half hours, over a hundred questions. The known audience is 18 May 1782; a second talk in January 1783 is not confirmed elsewhere.
- 1781 No 2 (white lady): the second sighting is 2 days after the first in the cipher ("10 jours", "8 jours"), 4 days in the Warsaw letter.
- Wedding of Frederick of Württemberg: "at Brunswick on the 13th" (Oct 1780); other sources give 15 or 27 October.
- 14 Feb 1785, scan 12 right, line 15: the Polish letter "ą" is written in clear between the numbers (ch r z ą s z c z = "chrząszcz"; 721_e = br in "brzmienie"); Zabłocki underlined both words.
- Not done: a second transcription by a reader who does not know the text, and a search for Warsaw clear copies. In the 1780s the Warsaw chancery had decipherers, so period clear copies may exist; we do not claim a first reading.

## Files
- `transcriptions/DATE.txt`: one line per cipher line, `sNNNL01` = scan NNN, left/right page, line 01.
- `decryptions/DATE.txt`: unedited decryption, same line ids.
- `summaries-polish/odczyt-YEAR.md`: Polish summary of each despatch.
- `texts-french.md`, `texts-english.md`: three despatches read in full.
- `added-values-zbpop20.tsv`, `scan-links.tsv`.

## Test table
| Despatch | Scans | Groups | z | Rank |
|---|---|---|---|---|
| 1780-07-22 | 285 right–287 left | 927 | 18.7 | 1/1001 |
| 1780-07-29 | 287 right–288 right | 795 | 15.4 | 1/1001 |
| 1780-08-05 | 289 right–290 right | 474 | 12.3 | 1/1001 |
| 1780-08-08 | 291 right–292 right | 452 | 11.2 | 1/1001 |
| 1780-08-19 | 293 right–294 right | 532 | 13.4 | 1/1001 |
| 1780-08-22 | 295 right–296 right | 532 | 13.7 | 1/1001 |
| 1780-08-26 | 297 right–298 left | 384 | 14.2 | 1/1001 |
| 1780-09-02 | 299 right–300 left | 406 | 14.0 | 1/1001 |
| 1780-09-05 | 301 right–303 left | 892 | 14.4 | 1/1001 |
| 1780-09-09 | 304 right–305 right | 703 | 14.7 | 1/1001 |
| 1780-09-12 | 307 left–307 right | 324 | 12.4 | 1/1001 |
| 1780-09-16 | 308 right–310 left | 920 | 14.3 | 1/1001 |
| 1780-09-19 | 311 left–311 right | 579 | 13.7 | 1/1001 |
| 1780-09-23 | 312 right–313 left | 200 | 10.7 | 1/1001 |
| 1780-09-30 | 314 right–315 right | 542 | 12.1 | 1/1001 |
| 1780-10-03 | 316 right–317 right | 619 | 13.4 | 1/1001 |
| 1780-10-07 | 318 right–319 right | 763 | 15.0 | 1/1001 |
| 1780-10-10 | 320 right–321 left | 283 | 13.8 | 1/1001 |
| 1780-10-14 | 322 right–323 right | 595 | 13.6 | 1/1001 |
| 1780-10-21 | 324 right–325 left | 203 | 10.5 | 1/1001 |
| 1780-10-24 | 326 right–327 right | 715 | 13.8 | 1/1001 |
| 1780-11-04 | 328 right | 150 | 9.0 | 1/1001 |
| 1780-11-07 | 330 right–331 left | 384 | 11.7 | 1/1001 |
| 1780-11-11 | 332 right–333 right | 152 | 9.4 | 1/1001 |
| 1780-11-18 | 334 right–336 left | 1069 | 14.3 | 1/1001 |
| 1780-11-25 | 337 right–340 left | 1505 | 16.1 | 1/1001 |
| 1780-12-02 | 342 left–342 right | 244 | 7.7 | 1/1001 |
| 1780-12-09 | 343 right–344 left | 279 | 12.3 | 1/1001 |
| 1780-12-16 | 345 right–347 right | 1166 | 13.8 | 1/1001 |
| 1780-12-23 | 349 left–349 right | 254 | 9.4 | 1/1001 |
| 1780-12-30 | 350 right–351 left | 409 | 10.2 | 1/1001 |
| 1781-01-13 | 150 left–151 left | 487 | 12.5 | 1/1001 |
| 1781-01-20 | 152 right–153 left | 190 | 8.6 | 1/1001 |
| 1781-01-27 | 154 right–155 left | 431 | 9.9 | 1/1001 |
| 1781-01-30 | 156 right–157 right | 659 | 14.0 | 1/1001 |
| 1781-02-10 | 158 right–159 right | 708 | 13.7 | 1/1001 |
| 1781-02-13 | 160 right–161 right | 340 | 9.6 | 1/1001 |
| 1781-02-24 | 162 right–163 right | 835 | 12.4 | 1/1001 |
| 1781-02-27 | 164 right–166 left | 308 | 11.1 | 1/1001 |
| 1781-03-06 | 166 right–169 left | 830 | 15.3 | 1/1001 |
| 1781-03-10 | 170 right–171 right | 270 | 9.7 | 1/1001 |
| 1781-03-17 | 172 right–173 left | 154 | 7.9 | 1/1001 |
| 1781-03-20 | 174 right–175 right | 563 | 12.1 | 1/1001 |
| 1781-03-27 | 176 right–178 left | 680 | 13.3 | 1/1001 |
| 1781-04-03 | 179 right–181 right | 825 | 15.7 | 1/1001 |
| 1781-04-07 | 182 right–183 left | 197 | 9.0 | 1/1001 |
| 1781-04-10 | 184 right–186 left | 993 | 17.0 | 1/1001 |
| 1781-04-21 | 186 right–187 right | 670 | 12.1 | 1/1001 |
| 1781-04-28 | 189 left–190 left | 567 | 11.6 | 1/1001 |
| 1781-05-01 | 191 left | 201 | 10.4 | 1/1001 |
| 1781-05-08 | 192 right–193 left | 287 | 11.6 | 1/1001 |
| 1781-05-15 | 195 left–196 left | 588 | 13.0 | 1/1001 |
| 1781-05-19 | 197 left | 203 | 11.4 | 1/1001 |
| 1781-05-22 | 198 right–199 left | 300 | 11.3 | 1/1001 |
| 1781-05-26 | 200 right–201 right | 453 | 13.4 | 1/1001 |
| 1781-05-29 | 202 right–203 left | 418 | 12.6 | 1/1001 |
| 1781-06-02 | 204 right–205 left | 393 | 11.1 | 1/1001 |
| 1781-06-05 | 206 right–207 right | 650 | 13.7 | 1/1001 |
| 1781-06-09 | 208 right–209 left | 172 | 8.5 | 1/1001 |
| 1781-06-16 | 210 right–211 right | 584 | 14.8 | 1/1001 |
| 1781-06-23 | 212 right–214 left | 907 | 14.9 | 1/1001 |
| 1781-06-26 | 215 left | 238 | 10.5 | 1/1001 |
| 1781-07-07 | 217 left–218 right | 1071 | 15.2 | 1/1001 |
| 1781-07-10 | 219 right–220 right | 712 | 14.3 | 1/1001 |
| 1781-07-14 | 221 right–222 left | 260 | 9.3 | 1/1001 |
| 1781-07-21 | 223 right–224 left | 365 | 10.1 | 1/1001 |
| 1781-07-28 | 226 left–227 left | 553 | 10.5 | 1/1001 |
| 1781-07-31 | 227 right–228 right | 582 | 12.8 | 1/1001 |
| 1781-08-07 | 229 right–231 left | 988 | 13.5 | 1/1001 |
| 1781-08-14 | 231 right–233 left | 707 | 13.5 | 1/1001 |
| 1781-08-21 | 234 right–235 right | 509 | 13.9 | 1/1001 |
| 1781-08-28 | 236 right–237 right | 467 | 13.0 | 1/1001 |
| 1781-09-01 | 238 right–239 right | 630 | 13.4 | 1/1001 |
| 1781-09-04 | 241 left–241 right | 372 | 11.3 | 1/1001 |
| 1781-09-08 | 242 right–243 left | 304 | 9.3 | 1/1001 |
| 1781-09-11 | 244 right–245 right | 553 | 12.3 | 1/1001 |
| 1781-09-18 | 246 right–247 right | 647 | 13.8 | 1/1001 |
| 1781-09-25 | 248 right–251 right | 605 | 14.1 | 1/1001 |
| 1781-10-02 | 252 right–254 left | 899 | 14.9 | 1/1001 |
| 1781-10-09 | 254 right–256 left | 875 | 14.2 | 1/1001 |
| 1781-10-20 | 256 right–258 left | 1027 | 14.7 | 1/1001 |
| 1781-10-23 | 259 left–259 right | 300 | 11.5 | 1/1001 |
| 1781-10-30 | 261 left–261 right | 385 | 11.9 | 1/1001 |
| 1781-11-06 | 262 right–264 left | 899 | 13.5 | 1/1001 |
| 1781-11-13 | 264 right–265 left | 389 | 13.4 | 1/1001 |
| 1781-11-17 | 267 left–267 right | 409 | 12.9 | 1/1001 |
| 1781-11-23 | 268 right–270 right | 871 | 17.1 | 1/1001 |
| 1781-12-04 | 271 right–273 left | 762 | 12.9 | 1/1001 |
| 1781-12-11 | 273 right–274 left | 324 | 13.1 | 1/1001 |
| 1781-12-15 | 275 right–278 right | 612 | 13.4 | 1/1001 |
| 1781-12-18 | 276 right–277 right | 493 | 13.0 | 1/1001 |
| 1781-12-22 | 280 left–280 right | 455 | 13.7 | 1/1001 |
| 1781-12-25 | 282 left | 237 | 10.1 | 1/1001 |
| 1783-01-07 | 84 right–85 right | 529 | 13.7 | 1/1001 |
| 1783-01-18 | 86 right–88 left | 920 | 17.1 | 1/1001 |
| 1783-01-25 | 89 left–90 left | 654 | 10.4 | 1/1001 |
| 1783-01-28 | 91 left–92 left | 402 | 13.4 | 1/1001 |
| 1783-02-01 | 92 right–93 left | 293 | 13.3 | 1/1001 |
| 1783-02-08 | 95 left–95 right | 180 | 10.1 | 1/1001 |
| 1783-02-11 | 97 left–99 left | 746 | 15.7 | 1/1001 |
| 1783-02-22 | 100 right–101 right | 564 | 13.7 | 1/1001 |
| 1783-02-25 | 102 right–103 right | 637 | 13.1 | 1/1001 |
| 1783-03-04 | 104 right–105 right | 662 | 15.0 | 1/1001 |
| 1783-03-11 | 106 right–108 left | 920 | 14.0 | 1/1001 |
| 1783-03-18 | 108 right–110 left | 1036 | 15.5 | 1/1001 |
| 1783-03-22 | 110 right–111 left | 190 | 10.5 | 1/1001 |
| 1783-04-22 | 112 right–114 right | 1045 | 14.5 | 1/1001 |
| 1783-04-29 | 115 right–116 left | 478 | 10.2 | 1/1001 |
| 1783-05-06 | 117 right–119 left | 748 | 15.5 | 1/1001 |
| 1783-05-13 | 119 right–121 left | 677 | 15.5 | 1/1001 |
| 1783-05-24 | 121 right–123 right | 592 | 13.4 | 1/1001 |
| 1783-05-27 | 124 right–125 left | 369 | 11.1 | 1/1001 |
| 1783-06-10 | 126 right–127 right | 519 | 14.2 | 1/1001 |
| 1783-06-17 | 128 right–130 left | 1272 | 14.8 | 1/1001 |
| 1783-06-21 | 130 right–131 right | 700 | 12.7 | 1/1001 |
| 1783-06-28 | 132 right–133 right | 655 | 13.7 | 1/1001 |
| 1783-07-05 | 134 right–135 right | 870 | 14.6 | 1/1001 |
| 1783-07-12 | 136 right–137 left | 522 | 14.9 | 1/1001 |
| 1783-07-22 | 138 right–139 left | 207 | 11.1 | 1/1001 |
| 1783-08-23 | 140 right–142 left | 1182 | 14.5 | 1/1001 |
| 1783-08-30 | 142 right–144 left | 1217 | 14.5 | 1/1001 |
| 1783-09-16 | 144 right–145 right | 1109 | 16.3 | 1/1001 |
| 1783-12-13 | 146 right–147 right | 678 | 14.3 | 1/1001 |
| 1784-03-06 | 67 right–68 right | 763 | 14.3 | 1/1001 |
| 1784-03-30 | 69 right–70 right | 1046 | 14.7 | 1/1001 |
| 1784-04-10 | 71 right–72 left | 722 | 12.7 | 1/1001 |
| 1784-05-11 | 73 right–74 right | 590 | 14.2 | 1/1001 |
| 1784-05-25 | 75 right–76 left | 275 | 7.8 | 1/1001 |
| 1784-07-17 | 77 right–78 right | 572 | 13.3 | 1/1001 |
| 1784-12-31 | 79 right–80 left | 918 | 10.9 | 1/1001 |
| 1785-01-08 | 4 right–5 left | 580 | 12.1 | 1/1001 |
| 1785-01-11 | 6 right–7 left | 770 | 14.4 | 1/1001 |
| 1785-01-22 | 8 right–9 left | 646 | 12.4 | 1/1001 |
| 1785-01-25 | 10 right | 145 | 9.7 | 1/1001 |
| 1785-02-14 | 11 right–13 left | 1605 | 14.9 | 1/1001 |
| 1785-02-19 | 13 right–14 right | 1148 | 13.0 | 1/1001 |
| 1785-02-22 | 15 right–16 left | 395 | 15.0 | 1/1001 |
| 1785-03-08 | 17 right–18 right | 1050 | 15.3 | 1/1001 |
| 1785-04-09 | 19 right–20 left | 535 | 13.2 | 1/1001 |
| 1785-04-12 | 21 right–22 right | 1108 | 12.2 | 1/1001 |
| 1785-04-26 | 23 right–24 right | 1108 | 16.1 | 1/1001 |
| 1785-05-07 | 25 right–26 right | 770 | 13.3 | 1/1001 |
| 1785-05-10 | 27 right–28 left | 535 | 12.5 | 1/1001 |
| 1785-05-17 | 29 right–30 left | 159 | 4.9 | 1/1001 |
| 1785-05-21 | 31 right–32 left | 501 | 11.7 | 1/1001 |
| 1785-05-24 | 33 right–35 left | 735 | 12.4 | 1/1001 |
| 1785-06-14 | 35 right–37 left | 1087 | 12.7 | 1/1001 |
| 1785-06-25 | 37 right–38 right | 891 | 13.6 | 1/1001 |
| 1785-07-05 | 39 right–41 left | 931 | 12.0 | 1/1001 |
| 1785-07-23 | 41 right–42 right | 974 | 13.9 | 1/1001 |
| 1785-07-30-aneks | 43 right | 203 | 7.1 | 1/1001 |
| 1785-08-09 | 44 right–45 right | 1144 | 14.5 | 1/1001 |
| 1785-08-16 | 46 right–48 left | 1329 | 12.8 | 1/1001 |
| 1785-08-27 | 48 right–49 right | 1053 | 14.6 | 1/1001 |
| 1785-09-06 | 50 right–51 left | 417 | 12.4 | 1/1001 |
| 1785-09-17 | 52 right–53 right | 615 | 11.6 | 1/1001 |
| 1785-09-24 | 54 right–55 left | 259 | 10.4 | 1/1001 |
| 1785-10-01 | 56 right–57 right | 294 | 10.8 | 1/1001 |
| 1785-10-08 | 58 right–59 right | 410 | 13.5 | 1/1001 |
| 1785-10-25 | 60 right–61 right | 343 | 9.4 | 1/1001 |
| 1785-11-19 | 62 right–63 left | 605 | 12.1 | 1/1001 |
| 1785-11-26 | 64 right–65 left | 360 | 10.2 | 1/1001 |
| 1788-12-20 | 81 right | 40 | 3.1 | 1/1001 |
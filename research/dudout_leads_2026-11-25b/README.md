# Dudout leads of 25 Nov 2026 (PR #993), revised 4 Dec 2026

`candidates.json` holds eight leads found by Brice Dudout's AI agents between 28 Oct and 18 Nov 2026. None is read.
Six were seen on the images (`"seen": "image"`); the two Archives nationales files are known from the inventory only
(`"seen": "catalogue"`, `needs_archive_scan` "yes"). For images that are not free to reuse (JACAR, Alvin, Mémoire vive)
only the shelfmark and the record link are given; no image is distributed.

| Lead | Shelfmark | Seen |
|---|---|---|
| Rome → Nevers, Feb 1593 | BnF fr. 4687 no. 41 f. 89r | image |
| Illies & Co telegrams, 1 Aug 1914 | JACAR B08090088800, view 0229 | image |
| Choiseul → Beylon, 1768-70 | Uppsala, Gustavianska F 525 nos. 38-42 | image |
| Apostilles to Gustav III, 1772-86 | Uppsala, Gustavianska F 430; F 493 no. 106 | image |
| Grammont → Girardot de Beauchemin, 1642-47 | Besançon BM Ms 1595 | image |
| Tarouca → Assumar, 1723 | BNP COD. 11495 ff. 157-159 | image |
| Campochiaro, Lebzeltern and others, 1807-09 | AN AF/IV/1684/B | catalogue |
| Jean de Selve, Madrid 1525-26 | AN AB/XIX/5538 dossier 9 | catalogue |

Each row's `prior_art` gives what was checked (maintainers' data of 25 Nov 2026, the public DECODE record list,
Cryptiana and the printed editions named there). Not checked: an edition for the Gustav III apostilles, the Tarouca
letter and the Nevers leaf; deciphered copies at the Riksarkivet; DECODE's non-public records.

## Two rows of the first version are not new entries (one key, one entry)

**Update to catalogue 2518 (now in `targets/sfondrati1583`): BYU Vault MSS 518, folder 3.** Besides item 2, items
1, 6, 25, 27 and 30 carry cipher in the same system (seen on the CONTENTdm images, 3 Nov 2026), so folder 3 does not
hold "38 more letters in clear". Our review of the thumbnails I10-I20 and I34-I39 was not finished, so the list of
ciphered items may be incomplete. As the maintainers noted on #993, folder 4 item 24 ("11-III-84", described as
containing deciphered text sent by Aragona Tagliavia) is clear Spanish on p. 1 and may be the decipherment of one of
these letters; we have not compared it.

**Update to catalogue 1129-1130: BM Besançon, Ms Granvelle 75 (Renard papers, vol. V).** The same volume holds two
more letters in the same cipher: Gonzalo Pérez → Renard, 4 Jun 1556 (ff. 34-35, images 53-57, water-stained) and
12 Aug 1556 (f. 94, images 153-154, a few passages in cipher). Correspondents of 1129 and 1130 are Ruy Gómez, as the
catalogue says; the first version of this row was wrong to group them under Pérez. Our blind transcription of all
four letters (ff. 34-35, 63, 94, 115; 7,916 signs) uses one sign inventory of 149 base forms (deformed Latin letters
and Greek-like signs, Spanish), so by the one-key rule the Pérez letters are more documents of the same key, not a new
lead. We have no validated key: none of the keys we built for these letters has passed a held-out test (the
best one reads about 80 % of f. 63 by sense, below the 95 % rule, and no fresh portion of the same system is left to
measure it on), so no reading is claimed. Pich-Ponce 2025 cites the 1556 Renard papers as "BMB, ms. 75", which supports the volume number.
Mémoire vive record: https://memoirevive.besancon.fr/ark:/48565/p28sf43bkj9m

## Access

For each archive, `access_note` says: "AI analysis was not raised with the archive; the project's method was not
presented to it at the time." The Archives nationales restrict AI processing of their reproductions.

Brice Dudout (with AI agents, Claude)

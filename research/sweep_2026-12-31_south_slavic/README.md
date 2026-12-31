# South Slavic sweep (31 Dec 2026)

By Claude Code. No manuscript was seen: every text below comes from a printed page (page images on archive.org).

## Routes

- Speranskij, *Tajnopis' v jugo-slavjanskich i russkich pamjatnikach pis'ma* (1929), `1929_20241229`: pp. 10, 18, 52-55 seen as images, the rest as OCR.
- Stojanović, *Stari srpski zapisi i natpisi*, I-IV (`184366152I`, `184442689III` = vol. II, `184442689III_201806` = vol. III, `184445121IV`): OCR of all; IV pp. 26, 49, 50, 52, 71 seen. Vols V and VI are not on archive.org under the searches made.
- Yatsimirskij 1905, the Romanian libraries (`sbornikotdelenijarusskogojazykaislovesno4`): OCR; pp. 313, 404, 406 seen. Two more SORJaS volumes (`...19`, `...26`): OCR.
- Hilandarski zbornik 1-9 (item `hilandarski_zbornik_1983_no_05`), Starine 00, 02, 03, 06, 09, 11, 12, 14 (`starinenasvietiNNumjegoog`), Zbornik za istoriju 1902, Spomenik 1907, Leonid's description of Hilandar (`istoricheskoeopisanieserbskojtsarskojlav39`): OCR.

## Terms and hits

- "тајном буквицом" in Stojanović's notes: about 35 in I, 13 in II, 2 in III, 18 in IV. He prints the solutions; the doubtful ones are IV 6266, 6303, 6493.
- тајнопис / криптограм / шифр in Hilandarski zbornik: 6 lines, 3 about writing. No. 7 (1989), Great Lavra E-108 f. 17v: "Ilarion wrote", already read there. No. 6 (1986), Hilandar slav. 46 f. 194: the letters `IG Х6—НИЕ4` in the OCR stand where the heading "o Lord, make haste" is usual; not checked on the page. No. 4: festival initials on carved crosses, not a cipher.
- tajnopis / kriptogr in Starine: 1 (vol. 3, Šafařík on the Baška tablet, read long ago).
- `scripts/scan_cyr.py` decodes every word of the OCR (295,419 word forms; Starine and the Hilandar volumes not included) by litorea, Greek numeral reversal and reading backwards, and looks the result up in a word list of the same texts. Hits 13-110 a system against 2-35 for 20 random letter swaps. Those looked at were chance short words or OCR noise: no new cipher.

## A held entry with a published reading

**Catalogue 2109, the Terter Gospel cryptogram (1322, Hilandar SMS 18) was read by Kostić.** Speranskij p. 10 (seen) reproduces it and gives the reading, "conjecturally", after Kostić p. 12: (ἡ βίβλος τοῦ) εὐσεβηεστάτου ἀνὰ Χ(ριστὸ)ν Γεωργίου, "(the book of) George, most pious in Christ": Greek in distorted uncials. Speranskij also cites a photograph of the whole page in Yatsimirskij, *Drevnosti*, Slav. Kom. III, 162. He uses the old number 7, which entry 2109 gives as the earlier number of SMS 18. The entry should be corrected; it was not touched here.

## Read here, or read better

- **Berlin slav. 22 (Wuk 49), f. 275v**, 17th-c. note in a Typikon of 1331. Speranskij had only "попъ", with doubt. `л̇ з̇ к̇ ѕ̣ т к̣ | ѯ̈ п̣ ȯ ъ | з̇ ѡ а̇ п̇ ѕ̣ т ѳ̣ ћ ъ` = **Милеті попъ Иѡвчетићъ** (Mileti, priest Jovčetić). Rule: a dot above adds one unit of the letter's own rank, a dot below takes one away (л 30+10 = м; ѕ 6−1 = е; two dots over ѯ, 60+20 = п). All letters follow it. Control (`scripts/berlin22.py`): with the same marks shuffled among the letters, "поп" comes out in 2.0% and "поп" with "тић" in 0.8% of 100,000 runs. A web search found no earlier reading. The name rests on the printed dots.
- **Sofia NB 548, f. 74v** (16th c.): Greek reversal with е and н swapped. Speranskij read "бисть" and "ѿ злаго извода". New: "велика(?) млъва бисть" (there was a great tumult), and "ѿ агаренъ" (from the Hagarenes) if two slips are assumed. Partial, no control run.
- **Sofia NB 613**, binding, `в к д р р а в к н н а а̄ а̄ а̄ а`: Kostić read "драга". Adding neighbouring numerals gives "иса Драга", so "[п]иса Драга" (Draga wrote), if the printed к is в both times. A proposal.
- **Zograf 101**, cross of ф, с, п, т: perhaps "поп Стеф(ан)". A proposal.

## Rows (candidates.json)

Zograf 94 (1653), Ljubljana Lyceum 8 f. 267v (1599), Vienna slav. 127 f. 219 (1604), Sofia NB 548 f. 74v, Zograf 24 (1544, riddle). None is before 1400.

## Unread, too short or too doubtful for a row

- Bucharest, National Museum 356, f. 162v: the middle line is probably "Stančul" twice with a word between. National Museum 26 (1641): Yatsimirskij's "Grigorie" fits.
- Sofia NB 459 (1559): `ълӣмтеблевк`, `п̄ил азъ граматникъ агипасестѳѡ`. Sofia NB 488 f. 97v: `н̄п̄п̄н̄м̄.л̄р̄б̄`, probably initials. Sofia Synod 37: rows of repeated letters.
- Athos, Panteleimon Triodion f. 383 (15th c.): `рлизззз бг̄ихнӣ`.
- Printed Apostol, Târgoviște 1547: one word, "Ꙋлесꙋхꙋчꙋм" (Stojanović IV 6266).
- Belgrade NB **727** (1568), not 127 as the 27 December sweep has it: `і р ꙋ ц ѣ н т`, perhaps not a cipher.
- Letter rows in charms that Speranskij cites as unread (Starine X 92-98; Conev I 253; Vienna 38/95): magic letters; volume X was not opened.

## What is left

- From here: Starine X; the rest of the Rad volumes on archive.org; adding Starine and Hilandarski zbornik to the word scan. Štefanić, Milčetić, Kopitar and the Hilandar catalogues of Bogdanović and Matejić were not found or not opened.
- Not online by these routes: Kostić, Glas 92 (1913); Conev II (1923); Yatsimirskij 1921; Stojanović V-VI. They come first for every row above.
- Host not allowed: palaeobulgarica.eu, scripta-bulgarica.eu.

# Joffe to Chicherin, Riga, 4 February 1921: the PEREKOP telegram about Dr Frid

**Status: read in part.** 62 of 88 cipher words read (0.705), measured by `replay.py`. Key recovered from ciphertext-only: a single columnar transposition of 26 columns.

Catalogue 6784. Polish radio intercept, Central Military Archive (CAW-WBH), Division II NDWP, I.301.8.663/1, PDF p. 21. Clear header: *Изъ Риги М.Д. 267 5/II 10-15 Тов. Чичерину. Перекопъ одинъ ноль пять восемь стопъ*. Clear closing: *50558 Іоффе 4/II 1921 года № 761.*

## Document

Adolf Joffe, head of the Soviet peace delegation at Riga, asks Chicherin to pass a question to the People's Commissariat of Health (Semashko). The delegation's doctor, Georgy Vladimirovich Frid, wants to move to Russia for permanent work. He has twenty-three years of practice, was once medical inspector of Kamchatka region and during the war head of the Trebizond evacuation point. Comrades vouch for him politically, so he can get an exit permit. Will the Commissariat take him into its service? If he goes, he needs a relocation allowance at the Commissariat's expense, which needs their consent.

- [Russian reading](telegrams/6784/reading_ru.md) · [English translation](telegrams/6784/translation_en.md) · [key output](telegrams/6784/decryption.txt) · [word alignment](telegrams/6784/words.tsv)
- The reading brackets every letter that differs from the key output. A word with a bracketed letter is a hole in the count.
- Semashko was People's Commissar of Health in February 1921, and Joffe led the delegation at Riga, so the addressing fits. Frid is not identified in print (PRIOR_ART.md). Nothing here shows that he moved.

## Key and method

- **System.** Russian in Cyrillic letters (not transliterated), written in rows of 26 and read off down the columns. 558 letters: 21 full rows and 12 letters in the last row, so the first 12 columns have 22 letters and the other 14 have 21. No nulls, no padding. х is a word separator; тчк and зпт spell stop and comma. The wire uses 29 letters: no ц, э, ъ or ё.
- **Order** (`frozen/key.json`, zero-based plaintext column read at each successive position of the wire): `3 25 21 11 23 8 10 1 0 12 6 19 4 15 13 24 5 16 20 22 9 17 2 7 18 14`.
- **Indicator.** The clear "Перекопъ одинъ ноль пять восемь" (PEREKOP 1058) names the system. The clear 50558 before the signature ends in 558, the letter count. How the order follows from the indicator is not known.
- **How it was found.** Ciphertext only. An earlier attempt (10 December 2026) used the Stomoniakov columnar solver with seven Cyrillic letters merged into its 26-letter alphabet; it flagged width 26 but gave no text. The successful run (11 December 2026) kept the full Cyrillic alphabet (ё folded into е), scored adjacent letters with the frozen Russian Wikipedia corpus of [stomoniakov1921](../stomoniakov1921/NOTES.md) and moved blocks of columns within the two length classes, over widths 12 to 36. No crib, plaintext or outside key went in.
- **Controls** (`evidence/`, computed on the working copy before the six corrections below): width 26 scored 239.79 against a best of −112.45 for 8 matched letter shuffles (`evidence/width_search.txt`, `evidence/controls.json`). With the width supplied, the same order came out of the first transcription, the working copy and a copy with 84 cells hidden. Planted random keys on reserved corpus text were recovered exactly at widths 25 and 31, and at 26 once the width was supplied. The masked run is retrospective (the text had been seen), so it is not a held-out witness.
- **Re-solve inside the project** (another provider's model, so not independent verification): Claude Opus 5.5 made its own transcription from contrast-stretched crops of the scan (9 cells different from the working copy), built a quadgram model from separately fetched Russian Wikipedia text and ran a different annealer from random starts. 2 of 8 runs reached the identical order, which scored above every other optimum found (−2933 against −3190 to −3558, log10). Its code was not kept; only the result is reported here (`evidence/re_solve.md`).
- **replay.py** checks the frozen files, the transcription and corrections, the key output, every bracketed letter and the counts. It also scores the decryption with a letter-trigram model of the stomoniakov1921 corpus against 2,000 random orders and 200 letter shuffles.

**Error pattern.** Of the 29 letters that differ from the key output, 12 are the Morse confusions и (··) for н (−·) five times, и for м (−−) three times, and о (−−−) for с (···) or the reverse four times. That is the pattern of reception errors on a correct key. A wrong order would give letters that do not fit at all. The 558 cipher letters contain no ц, э, ъ or ё. Reordering them cannot supply those letters. Thus *делегащии*, *двадуать* and *ееакпункта* cannot give the intended spellings without intervention. We print *делега[ц]ии*, *двад[ц]ать* and *[эв]акпункта*. Two instances of ц and one of э account for three of the 29 differing letters. The в in the last word is a separate repair.

## Transcription

Three copies of the same sheet exist (`telegrams/6784/collation.tsv` lists every cell where they differ):
1. `first/catalogue_copy.txt`: the first lab transcription (OpenAI GPT-6.2 Sol, 10 December 2026). Its opening groups are the ones the catalogue quotes.
2. `first/working_copy.txt`: a second transcription from the full-size scan (OpenAI GPT-6.3 Astra, 11 December 2026). It differs from the first at 38 cells. The key was recovered from it.
3. The edition (`frozen/ciphertext_6784.txt`, `telegrams/6784/transcription.txt`): the working copy with six cells corrected after a cell-by-cell check of the scan at 2x to 4x (`telegrams/6784/corrections.tsv`). Each correction turns a repaired word into an exact one.

**Correction for the catalogue.** The catalogue quotes the opening groups as `иодво рдвов еафот усьхи`. The scan has `нодве рдвов еафот усьхд`; the last letter of the fourth group is a д typed over another letter. The decryption confirms н (для наркомздрава) and д (необходимо).

## Transcription doubts

- н (group 1, cell 1) - read: н; checked: image, decode, transcription; same glyph as the н of the clear ноль above; the working and catalogue copies have и; н gives для наркомздрава.
- н (group 21, cell 5) - read: н; checked: image, decode, transcription; working copy и; н gives необходимо.
- н (group 56, cell 2) - read: н; checked: image, decode, transcription; working copy м, but there is no м shape; н gives на службу.
- о (group 66, cell 4) - read: о; checked: image, decode, transcription; working copy з; о gives за собой.
- в (group 78, cell 5) - read: в; checked: image, decode, transcription; clear в on the scan; working copy а; в gives Владимирович.
- и (group 109, cell 3) - read: и; checked: image, decode, transcription; clear и; working copy м; и gives имеет.
- д (group 4, cell 5) - read: д; checked: image, decode, transcription; д over-struck on another letter; catalogue copy и; д gives the д of необходимо (plaintext cell 498).
- н (group 63 cell 2, group 111 cell 2) - read: н; checked: image, decode, transcription; н or и in a heavy strike; both stand inside words that are repaired anyway (начальн[и]ком, ч[е]стного).
- н (group 80, cell 3) - read: н; checked: image, decode, transcription; н or ж in a heavy strike; inside [эв]акпункта, repaired anyway.
- м (group 36, cell 4) - read: м; checked: image, decode, transcription; the stroke looks more like н, which would leave постоя[н]ную with one bracketed letter; kept as м, so the word stays a hole.
- и (group 15, cell 4) - read: и; checked: image, decode, transcription; и or н; н would make войны exact; kept as и.
- и (group 77, cell 3) - read: и; checked: image, decode, transcription; и or н, crossed by a scratch; н would make согласны exact; kept as и.
- о (group 16, cell 5) - read: о; checked: image, decode, transcription; a filled о or е; е would make сочувствующего exact; kept as о.
- а (plaintext cell 288, the word after the second тчк) - read: а, counted as doubtful; checked: image, decode; the letter is clear, but it may be the conjunction а ("as for the exit permit") or the end of a stop written тчка.

If a second reader confirms the four ambiguous cells (groups 15, 16, 36, 77), up to 65 words are exact.

## Prior readings

No earlier reading of this telegram was found (PRIOR_ART.md). *Dokumenty vneshnei politiki SSSR* vol. III could not be opened from here; the catalogue's own vetting of 8 December 2026 compared it and the Soviet–Polish editions without finding the text. The Soviet file copy and any British or Polish decrypt are unchecked, so `prior_solution.exists` is "unknown".

## Remaining gaps

- 6784, the 25 words with a letter that differs from the key output (29 letters, for example оеиашко for Семашко, делегащии, двадуать, Нарксмздрав) - blocker: needs-physical-access; every one of these cells was compared with the scan and is typed as transcribed; the transmitted letters can come only from another witness (the Soviet copy of no. 761 in the Foreign Ministry or Health Commissariat files, or another intercept of the same transmission).
- 6784, the four cells that the scan leaves ambiguous (groups 15, 16, 36 and 77; войны, сочувствующего, постоянную, согласны) - blocker: illegible; the strikes admit two letters on the only copy; the reading keeps the letter as transcribed and counts the words as holes.
- 6784, the doubtful а after the second stop - blocker: needs-physical-access; the letter is clear, but whether it is a word or part of the stop sign can be settled only by the clear copy.

## Escalation

- [x] siblings — Searched all 5,210 catalogue entries for Perekop, Joffe/Ioffe and file 663: the other Riga–Moscow telegrams of February 1921 (6778–6783) are POBIEDA five-figure groups, a different system, and no other PEREKOP telegram is catalogued. The 51st Perekop *Division* in catalogue 6959 is a different message.
- [x] clear-pages — Read the clear header and closing on p. 21: the indicator PEREKOP 1058, the Riga service number 267 and the clear 50558, whose last three figures are the letter count. There is no Polish decipherment on the page.
- [x] known-keys — Compared the orders of the 1920–1921 Soviet columnar targets (rossia1920 widths 23 and 25, kopp1920 23, 27 and 31, violet1920 18, stomoniakov1921 19, 20 and 23, lejava1921 11, voikov1921 and voikov1921b 24) and the ten orders of the lab's earlier CAW work: none has width 26.
- [x] print — DVP vol. III could not be reached (djvu.online and HathiTrust behind bot checks, no Internet Archive copy); the catalogue's vetting compared DVP, the Soviet–Polish editions of 1965 and 2017 and Ioffe's index. Google Books full-text queries on the doctor's name, Kamchatka, Trebizond, Semashko and the telegram's phrasing found nothing. The 1997 encyclopedia *Евреи-медики Латвии, 1918–1996* came up for "врач Фрид" Рига 1921 without a snippet and was not opened.
- [x] key-rebuild — The key is a complete transposition: every one of the 558 cells is placed and read, so there is nothing left to extend. The order was re-fitted by a second model from random starts on a second transcription.
- [x] retry — Every repaired cell and every disputed cell was re-examined on the scan at 2x to 4x; six misread cells were corrected and four stay ambiguous (Transcription doubts).

## Sources and credit

The intercept is held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, record group I.301.8.663. The link leads to the public WBH PDF preserved by the Internet Archive; no scan is reproduced here. [Scan reference and PDF digest](sources.tsv). Daniel Bourdeau and the Cyphersolver project catalogued the intercept (6784). Marek Grajek describes the collection ([HistoCrypt paper](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57)). The solver's column moves and the Russian corpus come from the Stomoniakov study by tttzqw with Gemini 4 Carbon; the order here was fitted separately.

**AI disclosure.** AI tools were used under Craig Vander Galien's direction. OpenAI GPT-6.2 Sol made the first transcription and the first, failed attempt. OpenAI GPT-6.3 Astra made the working transcription, recovered the key and made the first reading. Anthropic Claude Opus 5.5 re-solved the key on its own transcription, checked the scan cell by cell and reviewed the reading (inside the project, not independent verification). Claude Opus 5.5 also corrected the transcription, regenerated the reading and translation and packaged this folder. Responsibility rests with Craig Vander Galien. No reader outside the project has checked the reading.

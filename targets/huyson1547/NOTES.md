# Henry II to Suleiman the Magnificent, 1547: Malvezzi's enciphered Latin copy (catalogue 500, HHStA Türkei I 7-2-18)

Status: read in part (18 Nov 2026, recounted over cipher words, sure words only: 1,424 of 1,562, 91.2%). Was read (Brice Dudout, 27 Oct 2026; about 97.5% of about 1,550 cipher groups read (counted group by group in part, estimated line by line elsewhere), 18 unresolved; certain, probable and restored groups not counted separately for the whole item; words not counted; Daniel Bourdeau's 95% rule).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 27 Oct 2026. Write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#huyson-1547

## Document

Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv (Vienna), Staatenabteilungen, Türkei I, box 7, file 2, fols. 143r–146r (“7-2-18”); 207 ciphered lines. Henry II’s letters: summer–autumn 1547 (undated: Malvezzi notes that the French hand in their letters without a date); ciphered copy: enclosure “A” of Malvezzi’s dispatch of 8 March 1548 (the AIS inventory dates it September 1547). Henry II, King of France (letters); Giovanni Maria Malvezzi, Ferdinand I’s resident at the Porte (copy, notes and cipher) to Suleiman the Magnificent (letters); Ferdinand I, King of the Romans (copy).
AIS: https://www.archivinformationssystem.at/detail.aspx?ID=6567149 (marked "Inhalt nicht dechiffriert"; images not reproduced).

In the autumn of 1547 Henry II, king for six months, sent his pantler, the sieur d’Huyson, to Constantinople with a letter of credence for Suleiman and instructions: join the truce that Charles V and Ferdinand had just made with the Porte, but have the king’s allies — the Swiss first — included in it, and expose imperial bad faith. Ferdinand’s resident in Constantinople, Giovanni Maria Malvezzi, got hold of the text, translated it back “from Turkish into Latin, word for word” and sent it to Vienna in cipher, together with a second, longer letter and a third, carried by a captain, about the Diet of Augsburg and asking for the Ottoman fleet. These four ciphered pages had never been read.

## System and key

Malvezzi’s cipher alphabet: homophonic graphic signs (two to four per letter, numbers for double letters), nulls (syllables Dac, Der, Dam… and whole Latin words cum, etiam, porro), a few code words (Bi = King of France, Ras = the Sultan, Ab = the French)

The key is Malvezzi's alphabet (DECODE R367/R386, as in this repository's `malvezzi1548`), calibrated on 7-3-20
f. 44 against its contemporary decipherment (f. 45) and frozen as K-C01 (`key_KC01.json`, French labels; SHA-256 in
`key_KC01.json.sha256`). Values added later are justified in the reading notes; K-C01 itself was not changed.

## Reading

First published decipherment of this item, as far as we know. All 207 lines are read; about 97.5% of the groups (≈ 1,550). By section: 143r ll. 1–17, 94%; 143r l. 18 – 143v l. 16, ≈ 94%; 143v ll. 17–32, 97.5%; 144r, 98.8%; 144v, 98.6%; 145r, 99.6%; 145v ll. 1–27, 97.4%; 145v ll. 28–30 and 146r, ≈ 95–97% (the last four figures estimated line by line, the others counted group by group). Eighteen groups remain unresolved and are marked ‹…›; probable readings are in braces. The content of the letter of credence and of d’Huyson’s instructions has been known in French since 1666 (Ribier); the Latin text actually delivered to the Porte, Malvezzi’s notes and the third letter were not.

Files: `transcription.txt` (last sign-by-sign reading of every line), `decryption.txt` (mechanical, word by word),
`reading.md` (established Latin/Italian text), `translation.md` (English).

## Prior work

Ribier (1666) prints d'Huyson's credence and instruction in French, not this Latin text sent to the Porte;
Charrière II gives summaries. Austro-Turcica 1995 not consulted.

## Notes

- The bearer. “Duson”, “Dusson”, “Dussun” is the sieur d’Huyson, Henry II’s ordinary pantler. According to the letters printed by Charrière he passed through Venice in September 1547, sailed in October, fell gravely ill in Constantinople and left again at the end of January 1548; the ambassador at Venice, Morvilliers, reported his arrival in March 1548 “with Captain Bartholomeo, who is going ahead to bring you M. d’Aramon’s dispatch”. Ribier prints the letter of credence in French, naming “our beloved and loyal ordinary Pantler the Sieur d’Huyson, bearer of this”.
- The Latin is a back-translation. Malvezzi says so himself: the French have the king’s letters translated into Turkish, undated, “per posser negare”, and he renders them “dal turchesche in latino de uerbo ad uerbum”. Hence the wavering syntax (from “we” to “I”, from “Your Majesty” to the third person) and the formula “et {loco suo}”, read twice before the subscription “Francie rex Enricus”: probably the place of the seal or monogram in the Turkish version, rendered literally. Comparing Ribier’s French (“Très-Haut, Très-Excellent… Soltan Soliman Sach”) with the ciphered Latin (“Serenissime Ottomanorum Imperator… mi frater carissime”) shows that this is not a translation of the French text.
- The truce. The second letter recalls the one-year truce obtained through Francis I, then the five-year truce signed at Adrianople in June 1547 by the envoys of Charles V and Ferdinand (Gerard Veltwyck), “without the knowledge” of the late king, and its imperial ratification, of which the king says he obtained a copy “from the very chanceries of the King of Spain”. Charles V’s Latin letter to the Sultan “de confirmatione induciarum” (Augsburg, 4 February 1548) is also printed by Ribier. The arguments peculiar to the Latin — no imperial oath “as is the custom of emperors and kings”, the Crépy articles slipped in “at the end” of the ratification for want of interpreters, the comparison with the English peace, thirty thousand florins for places in Hungary — are not in the printed French instructions.
- The promises of Crépy (1544). The marriage of Charles of Orléans, Henry II’s brother, to a daughter or niece of the Emperor with Milan as dowry, and the restitution of places by France, lapsed with the death of Charles of Orléans (September 1545) and then of Francis I (31 March 1547). The king asks the Sultan not to allow these articles into the ratification.
- The allies. The French instructions printed by Ribier ask that “the thirteen cantons of the Swiss leagues and the two of the Grey League” be included in the peace. The Latin develops the Swiss argument (“michi iam multis annis confederati”); the Grey League is not named. The group ‹…› between “populi” and “Suiceri” is unresolved.
- The third letter is not in Ribier as a letter to the Sultan: the Diet of Augsburg (“in ciuitate Augusta”, September 1547 – June 1548), a request to keep the Ottoman fleet ready, a promise to send the French fleet if the Spaniards raid Barbary, and the confirmation of Gabriel d’Aramon, “dominus de Ramon”, as ambassador. Captain {Bartolomeo}: the signs of the name read b‑a‑r‑e‑o l‑a‑m‑i‑o; reading the fourth sign, of very similar shape, as t (its value elsewhere on the same page) gives “Bartolamio”, a Venetian form of Bartolomeo — the Captain Bartholomeo who reached Venice with d’Huyson in March 1548 according to Morvilliers, and the “capitaine Barthélemy” whom d’Aramon was expecting at the Sultan’s camp.
- Code words. Bi (King of France), Ras (the Sultan), Ab (the French) and Mes ({His Majesty}, Malvezzi’s addressee) belong to Malvezzi’s small repertory; the nulls are syllables (Dac, Dar, Der, Dam, Dem, Dim, Dom, Dum; Dem added on review, 27 Oct 2026: 7 times in the transcription), single letters (b, d, n, z) and whole Latin words (cum, etiam, idcirco, atque, porro), which makes reading treacherous: cum and etiam are sometimes null, sometimes meaningful. “Itcirco” (146r) opens a sentence and has been kept.
- Unresolved groups (18). Italian heading, 143r l. 2 (two and a half groups: “portata per ‹d s› ‹…› de la ‹…› Ras”); 143r ll. 10 and 12 (one each); 143v l. 30 (three groups after “ne deceptione”); 144r ll. 4 and 6 (three); 144v l. 1 (two) and ll. 25–26 (one); 145r l. 4 (one); 145v l. 3 (two), l. 15 (a final abbreviation) and l. 17 (one). No value was added to the key to force them.

## Method

Method: (1) starting key = Malvezzi’s alphabet preserved with Ferdinand I’s letter to Malvezzi of 23 January 1548 (DECODE R367, read by Daniel Bourdeau), calibrated on another ciphered copy in the same series whose contemporary decipherment survives (7-3-20), then frozen (SHA-256 fingerprint) before any reading of 7-2-18; (2) held-out validation: on an unglossed copy of a ciphered letter of 1550 (8-3-8), decoding frozen before its contemporary decipherment was opened: 92.5% of letters agree with the gloss (84.3% mechanically from the key alone), against 20% on average and 31% at most for permuted keys; (3) atlas of the copyist’s letter forms (the “8” family is told apart by its foot); (4) line-by-line reading of 7-2-18 on the native AIS images, with no known text, counting sure, probable and unresolved groups; the show-through on 145v was digitally subtracted for reading; (5) blind visual review by Brice Dudout of 20 doubtful signs presented as shapes, on two sheets that AI agents built and scored (19 confirmed, one re-examined; see "Sign checks" below); (6) Ribier and Charrière were used to identify people and check the sense, never to fix a value.

## Second look at fol. 143r lines 1-5 (issue 2384, 15 Dec 2026)

Craig Vander Galien (issue #2384, 14 Dec 2026; Gemini and OpenAI Codex as tools under his direction, all model work internal; he reports reviewing the check) compared the first five lines of the right leaf (fol. 143r) with Brice Dudout's transcription of Malvezzi's copy (`transcription.txt`), the K-C01 chart and the extended working values in `decryption.txt`. He proposes no key value:

- **143r.2**: at about (2520-2620, 165) on the 3652 x 2692 spread the dotted A-like shape leads straight into the two P signs; he would shorten `‹A· 8̊ P P›` to `‹A· P P›`. At about (2985, 145) a small raised v-shaped mark sits between the final grid and *Ras*, with an unclear attachment; the heading stays unresolved.
- **143r.5**: at about (2895, 355), above the loop after `P F h`, a small angular 7 like the ordinary i sign; read as an insertion it gives *omni* before the doubtful loop, which supports the beginning of the edition's *omni{que}* (the ending still depends on context). He agrees on the h near (3140, 390).

The image is behind the Archivinformationssystem session route and was not opened here, so none of the three points was checked against the scan. Not applied: `transcription.txt` (143r.2 still has `‹A· 8̊ P P›`), `decryption.txt`, the counts and the read share are unchanged. Open the spread at the cited places if the sign needs a decision.

## Remaining gaps

- 18 groups left unresolved (4 in Malvezzi's Italian heading, 143r l. 2); {Bareo} and one group in 145v l. 17 not identified.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

Malvezzi's copy is wholly in cipher, so every word of `reading.md` (sections h1-h6, headings left out) counts.
**1,562 words, 1,424 sure, 138 holes** (every word marked probable {x}, restored [x] or unresolved ‹…›):
h1 13/23, h2 87/98, h3 97/113, h4 991/1,078, h5 14/18, h6 222/232. **91.2%**: class **read -> read in part**. The old
figure (about 97.5% of about 1,550 groups) was counted in groups, partly estimated line by line, with probable groups as
read. Counted by a script that takes every marked word as a hole (words split on spaces), not checked word by word
against the decryption; one reviewer, no image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## Sign checks: moved from human_check (19 Nov 2026)

Daniel Bourdeau's review of PR #789 (19 Nov 2026) asked who prepared the sheets behind `outcome.human_check`, which the schema defines as a check against the image without AI help. Here AI agents prepared them: they chose the questions, cut the thumbnails from sure words of the same hand, built the two HTML sheets (C05b and C12, 27 Oct 2026) and scored the answers; Brice Dudout, the contributor of the reading, only chose the shapes. The record therefore moves to `outcome.sign_check`, two sheets: C05b, 12 signs, 11 as transcribed, 1 answered "other" with a remark (143r l. 12, second sign), which an agent then re-examined on a zoom and read as the transcribed o; C12, 8 signs, all 8 as transcribed. Neither sheet had a control, and no selection rule was written or hashed apart, so neither meets the level "AI decipherment, human-checked on a sample of signs". The sheets, thumbnails and answer files stay in the contributor's working folder; nothing in the reading changes.

## 25 Nov 2026 - held-out re-test of the frozen key on a 1550 letter (Brice Dudout, with Claude)
The blind check of 27 Oct covered only 148 signs of 8-3-8. The key was tested once more, on new material, under the
current rules (held-out portion of at least 300 cipher signs, pass mark 0.85 on characters and a margin of 0.30 over the
best of 200 shuffled keys, fixed before decoding). The material comes from **Andrew Beling's vetting of lead 892
(PR #945)**: he identified the clear draft 8-2-10 fol. 74 (AIS 7048141) of HHStA Türkei I **8-2-24** (AIS 7048241,
Ferdinand I to Malvezzi, Vienna, 25 Mar 1550) and transcribed it; his transcription is the reference.

| Measure | Value |
|---|---|
| Portion | 9 cipher lines of fol. 123r, **354 cipher signs**, never measured before |
| Character agreement | **0.887** (pass mark 0.85) |
| Best of 200 shuffled keys | 0.421 (mean 0.332): margin needed 0.721 |
| Word agreement (reported, not decisive) | 51/70 = 0.729 |
| Result | **PASS** |

Hashes: key `cle_K1547_consolidee.json` 8fbf1dd2...d4bcceb (K-C01 plus the sign atlas and the later values of the
published reading), plan PREREG.md fcd2c149..., transcription b4110051..., decode 8d61ebc1... Before decoding, the system
was checked: the nulls (spu, atq, etiam, Dec, cum, z), the code Ras and the doubled-letter numbers 12-16 are the same in
1547 and 1550, and the value-class frequency cosine is 0.909 against a shuffled maximum of 0.827. The decode runs from
"a quondam rege Ioanne tentum et possessum fuit apud [Ras] agere et instare deberes..." to "...in Dalmatia, Croatia et
Sclauonia alias possedi[mus]". In passing: the word of the draft left as "ats" before *possedimus* is enciphered
*a l i a s*, so the abbreviation is *alias*.

The frozen key now passes a held-out test that meets the current rules; nothing in the published reading of 7-2-18
changes. Limits: the 1550 transcription was made by one AI agent and has not been reviewed by a human; the test covers
the key and the system, not the 1547 hand. Files: `validation_8-2-24/` (no image; Andrew's reference stays in his PR).

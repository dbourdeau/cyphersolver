# Roch Lasocki to Teodor Wessel, Pera 1771 · System B

Allen Matheson (GitHub akmathes)

Status: decoded, not read

Nos. 19 and 23 are both **decoded, not read**. The key produces Polish words, but the sentence check found 0 of 20 clean sentences in No. 19 and 6 of 57 in No. 23. The Polish texts and English translations are provisional. A Polish reader could help judge whether the passages form coherent sentences.

| Dispatch | Grade | Cipher words | Holes | Words read | Word share |
| --- | --- | ---: | ---: | ---: | ---: |
| No. 19 (4690) | decoded, not read | 230 | 75 | 155 | 67.39% |
| No. 23 (4691) | decoded, not read | 672 | 252 | 420 | 62.50% |
| Combined | | 902 | 327 | 575 | 63.75% |

I recounted the cipher passages in [No. 19](reading_19.md) and [No. 23](reading_23.md), excluding headings and editorial comments. After applying [the ledger’s `holes()` rules](../../research/reading_audit/v2_score.py), I counted each run of letters as one word and each `[?]` as one hole. Sized gaps count at their stated minimum and unsized gaps count as one. The routine counts some capitalized words supplied by the editor, such as `[Turka]`, as words read. The brackets still mark them as uncertain.

The combined `fraction_read` is 575/902 = 63.7472% or **63.75%** rounded, matching the maintainers’ 63.75%. The frozen key maps 2,176 of 2,507 groups (86.80%). All 357 mechanical lines reproduce, and the reading replay finds zero unmarked differences. Those checks establish what the key gives, independently of sentence quality.

Anthropic Claude and OpenAI ChatGPT/Codex assisted with manuscript transcription, alignment, cryptanalysis, controls, skeptical and blind checks, editorial reading and translation under Allen Matheson's direction. The image checks were model-assisted. The record contains no human audit of the complete cipher transcription or reading.

## Source and scope

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, Teki Wessla, 39/592/0/1.4/138. Lasocki reported from Pera, near Constantinople, to Crown Treasurer Teodor Wessel during the Bar Confederation and the Russo-Ottoman War. The original scans are publicly viewable. Reuse terms were not established and no separate reproduction order is documented. Frame numbers refer to the gallery. [Archive unit 6537284](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537284) · [Direct image URLs](witnesses/frames.tsv)

| Dispatch | Role and cipher frames | Transcription and frozen replay | Polish edition or period crib |
| --- | --- | --- | --- |
| No. 19, 3 October | Catalogue 4690, s98–s99. Opening s96 and signed close s100 in clear. | [Cipher](transcription_19.txt) · [Key output](decryption_19.txt) | [Polish](reading_19.md) · [English](translation_19.md) |
| No. 20, 17 October | Crib ciphertext, s101–s102 and s106 | [Cipher](transcription_20.txt) · [Crib replay](decryption_20.txt) | [Two copies of the period decipherment, s103–s104 and s105](clear_20.txt) |
| No. 21, 24 October | Crib ciphertext, s108–s112 and postscript s117 | [Cipher](transcription_21.txt) · [Crib replay](decryption_21.txt) | [Period decipherment, s113–s116](clear_21.txt) |
| No. 23, 18 November | Catalogue 4691, s126–s130. Dated opening s123 and signed close s130 in clear. | [Cipher](transcription_23.txt) · [Key output](decryption_23.txt) | [Polish](reading_23.md) · [English](translation_23.md) |

Direct archive photos for the cited frames

- No. 19 · [s96](https://photos.szukajwarchiwach.gov.pl/a2a8b254604b4ddbd394b896d9845004187b49cacf3f9cd04cdbb078b8284770_max) · [s98](https://photos.szukajwarchiwach.gov.pl/b08a86bc21f0a88d6f433da3956f8a2ebb428fdef5b7357a30aed0c33d4bd0fd_max) · [s99](https://photos.szukajwarchiwach.gov.pl/80e228ebdcf00f9e408bc85f5f81cd691ba08ad64df5314d62e7576d53456762_max) · [s100](https://photos.szukajwarchiwach.gov.pl/f1bc3ea9745baee48b24ac0307339972a85d15626eade3fdc51d549271233d13_max)
- No. 20 crib · [s101](https://photos.szukajwarchiwach.gov.pl/9ae9c90a2a4e19f6dc2767ce76ae8cc2ae334c4e95712db65f17077da32401eb_max) · [s102](https://photos.szukajwarchiwach.gov.pl/141b56eaa2df7429fc1da3f40b26cbbd7acd4108aeae5875d9cc8905a765cbc7_max) · [s103](https://photos.szukajwarchiwach.gov.pl/3d34c41a9947d368d0e23267d5605b7952fc720542e2dcdb3ec79892d5d55284_max) · [s104](https://photos.szukajwarchiwach.gov.pl/431719da0dcae1659e1270f6f3a40587494f5331e002ddf349fdbf7cea99337d_max) · [s105](https://photos.szukajwarchiwach.gov.pl/e2f83116e654e3d4b4d465eaf348ef96c1c28aa5edc99e42470ba8ead5f6f91c_max) · [s106](https://photos.szukajwarchiwach.gov.pl/b1b19a1e24969b346eef55401e357bc69091850e3b41547a19ec4ad377bebc6f_max)
- No. 21 crib · [s108](https://photos.szukajwarchiwach.gov.pl/95ad70a7396f5bd5648cd0ae9f7dab4d02727b8f77dcd2edad5fa9c95e396120_max) · [s109](https://photos.szukajwarchiwach.gov.pl/154a8a6ab57ce04ff6b92526f871ffa42baabff4e99f6fcdedcb8d92c03603ab_max) · [s110](https://photos.szukajwarchiwach.gov.pl/a1d229a61b51a7109ac59746983baff80c6a3668d80379dbcb0b827ca92baacd_max) · [s111](https://photos.szukajwarchiwach.gov.pl/7af1b35b030c08d8e9699c5ba27c5edafd61bf553b5aa1167f086926bdf7f340_max) · [s112](https://photos.szukajwarchiwach.gov.pl/919c88243710fcb7599faea2a7d49a544061d463fc761d0f5f77a28b4588b7b1_max) · [s113](https://photos.szukajwarchiwach.gov.pl/09e34e2e6887c07c1e3cccdf85e1cee75ca2079deb73bea8c8fedd69f837da4b_max) · [s114](https://photos.szukajwarchiwach.gov.pl/f6618df94f24b6984e07b8441dfa40bff3766a87abfc48dd91928d07a09d4539_max) · [s115](https://photos.szukajwarchiwach.gov.pl/48fa4f24b8d384af3dbcca0b8e56869caa3ed086a8d83ba50dc624679da403d7_max) · [s116](https://photos.szukajwarchiwach.gov.pl/f8000377e145d98074e96bed3b370009f315931ea6040291e99fb66cff675324_max) · [s117](https://photos.szukajwarchiwach.gov.pl/0de7a7406c7f77d04f292e45c8fbd1672059a4edfad18c805e0a5899fee5fd6b_max)
- No. 23 · [s123](https://photos.szukajwarchiwach.gov.pl/cdd20d12be803ea5f523260b888c17891e987019835ba03c49cb639494dd7207_max) · [s126](https://photos.szukajwarchiwach.gov.pl/a82c12b99f06ed455f866247ac9532a394504ec2827abdb432f3c1ad209b286b_max) · [s127](https://photos.szukajwarchiwach.gov.pl/6f23f5cc7f49bfed7183526d9c49cbe2b7b392615bc3383abbac090502ae1ff9_max) · [s128](https://photos.szukajwarchiwach.gov.pl/03377d1b54e605c73e921c39090375e377c0a02d36e99bac761a9e08c4962b83_max) · [s129](https://photos.szukajwarchiwach.gov.pl/9305c59ca334b3a800ea988921378bad9c16ef3a7150a62c200f5126f5faa6bc_max) · [s130](https://photos.szukajwarchiwach.gov.pl/e0161bbb99fcf626bdfd99b56d3865350716dad9deee96cae887ec4c469042b9_max)

The transcriptions cover the full cipher insertions. Clear prose around them is described in the [frame and context notes](witnesses/README.md). The October diplomatic transcriptions retain the contemporary witnesses' lineation, abbreviations, manuscript corrections and marginalia as read. The last six cipher lines on s117 extend beyond the surviving parallel.

No. 19 gives Vienna's reply, Kaunitz, the Muscovite envoy and the attitude of the French envoy. Several clauses about the proposals and the actors' actions remain uncertain. No. 23 discusses Prussia, mediation and Russian peace proposals. It asks Wessel to bring the matter before the Generalność and complains that nothing is said about Poland in the negotiations. Its reference to peace in winter is a contemporary expectation.

Brice Dudout's PR #1536 distinguished Systems A and B and inventoried their frames. The System A work was cherry-picked through #1540 and is already in `targets/lasocki1771/`, whose own scope expressly sets aside 4690 and 4691. This folder gives the two Polish System B catalogue entries their own profile, text editions and key, following the ledger's one-folder-per-target convention. The ledger's Wessel follow-up sweep located and catalogued both targets, identified their boundaries and pointed to the October comparators. [System A PR](https://github.com/dbourdeau/cyphersolver/pull/1536) · [System A target](https://github.com/dbourdeau/cyphersolver/tree/main/targets/lasocki1771) · [Wessel follow-up sweep](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-12-07_500_wessel_followup) · [4690](https://cyphersolver.com/solve/4690.html) · [4691](https://cyphersolver.com/solve/4691.html)

## Prior work

**Prior solution unknown.** I found no earlier reading of the cipher passages in Lasocki’s letters to Teodor Wessel from Pera on 3 October 1771 (No. 19) and 18 November 1771 (No. 23). I have not seen the full 1936–38 edition of Konopczyński’s *Konfederacja barska*. The contemporary clear copies in this unit cover Nos. 20 and 21.

### Cipher sources checked on 12 December 2026

#### [DECODE](https://de-crypt.org/decrypt-web/RecordsList)

I ran separate basic searches against the public metadata.

- `Lasocki`, `Lasock`, `Lasocki Wessel`, `Wessla`, `Teodor`, `Bartoszewicz`, `Łódź`, `Lodz`, `39/592`, `39/592/0/1.4/138`, `6537284`, `1771-10-03` and `1771-11-18` returned no records.
- [Wessel](https://de-crypt.org/decrypt-web/RecordsList?cmd=search&search=Wessel&searchtype=) returned only Ferenc Wesselényi’s Hungarian records R674 and R675 (1664–70).
- [1771](https://de-crypt.org/decrypt-web/RecordsList?cmd=search&search=1771&searchtype=) returned six records. They were four British Library keys (R7673–75 and R7825), an 1804 Fagel letter (R2238) and a Viennese key ([R1771](https://de-crypt.org/decrypt-web/RecordsView/1771)). `Pera 1771` returned only that key.
- Of the 113 [Pera](https://de-crypt.org/decrypt-web/RecordsList?cmd=search&search=Pera&searchtype=&recperpage=ALL) result rows, the only one showing Pera as a separate word was [R1490](https://de-crypt.org/decrypt-web/RecordsView/1490), a key dated 1545–46.

#### Satoshi Tomokiyo

I searched the text of the [Cryptiana article index](https://cryptiana.web.fc2.com/code/crypto.htm) and [Unsolved Historical Ciphers](https://cryptiana.web.fc2.com/code/unsolved.htm) for `Lasock`, `Lasocky`, `Lasotzki`, `Wessel`, `Wessla`, `Bartoszewicz`, `Łódź`, `Lodz`, `39/592`, `6537284`, `1771`, `Pera` and `Constantinople`. Only `Constantinople` matched as a whole word. Both pages refer to Louis XIV’s instructions of 1690.

Site searches for `"Lasocki" OR "Wessla" OR "Wessel"` on both `cryptiana.web.fc2.com` and `cryptiana.blogspot.com` returned no results.

#### [George Lasry’s list on Cryptiana](https://cryptiana.web.fc2.com/code/GL.htm)

I searched the list’s text, excluding embedded images, for the same terms as the article index plus `Poland` and `Polish`. Only the last two matched as whole words. The hits concern Brienne’s letter to the Queen of Poland (19 May 1646), Batory and the Polish royal election. Neither 1771 dispatch appears in the text.

### Printed sources

I looked for printed text of No. 19 (Pera, 3 October 1771) and No. 23 (Pera, 18 November 1771), including excerpts of the cipher passages. For both scanned books I extracted the embedded OCR with `pdftotext -enc UTF-8 -layout` and searched names and variants (`Lasocki`, `Wessel`, `Wessla`, `Wesslowi`), place names (`Pera`, `Pery`, `Stambuł`, `Konstantynopol`), Polish, Roman and old-style date forms (including `3 X`, `18 XI`, `8bris`, `9bris`) and the cipher openings (`odpowiedź dworu wiedeńsk-`, `nie podchlebować`). I checked date and name matches in context and used page images to check the entries below.

- Kazimierz Pułaski, *Szkice i poszukiwania historyczne*, series IV (Lwów, 1909), *Z dziejów konfederacyi barskiej. Teki Teodora Wessla, podskarbiego w. kor. (1769–1772)*, Radom digital copy PU-352. I searched the OCR across all 430 PDF pages, with particular attention to ch. VI, printed pp. 146–189, ch. IX, pp. 290–342, the *Akty i listy* appendix starting on p. 343, and the names index and contents. I examined images of the sectional title, the letter and dating cross-reference (pp. 151, 155), the later Lasocki correspondence (p. 338), appendix item 28 (p. 389), the Lasocki index entry (p. 409) and contents (PDF pp. 425–426). The letter to Wessel that starts on p. 151 is explicitly dated **18 November 1769** on p. 155. Page 338 quotes August and September **1771** letters and February **1772** correspondence about debts. Appendix item 28 is Lasocki's **26 February 1770** memorial to the Porte. I found neither target dispatch in the OCR and selected page images. [PU-352](https://bc.radom.pl/Content/44376/PU-352.pdf) · [18 November 1769](https://bc.radom.pl/Content/44376/PU-352.pdf#page=161) · [Later correspondence](https://bc.radom.pl/Content/44376/PU-352.pdf#page=344)
- Władysław Konopczyński, ed., *Konfederacja barska. Wybór tekstów* (Kraków, 1928, Biblioteka Narodowa I.102), Jagiellonian University V 2736. I searched the OCR across all 268 PDF pages (introduction and printed text through p. 208) and inspected the complete contents images (printed pp. 209–215, PDF pp. 257–263) and the page images of the closest date or addressee matches. Page 67 prints a letter to Wessel from Dzierżanowski, Bierzyński and Walewski dated **18 March 1770**. Page 87 gives Dumouriez's reply from Preszów dated **3 October 1770**. Neither dispatch appears in this selection. [Edition](https://iura.uj.edu.pl/dlibra/publication/5627/edition/4593?language=pl) · [Contents](https://iura.uj.edu.pl/Content/4593/PDF/440.pdf#page=257)
- Konopczyński, *Konfederacja barska* (Warsaw, 1936–38). I checked the University of Warsaw's public contents for the 1991 Volumen reissue, including the Lasocki chapter XIII (starts p. 341) and chapters XX–XXII (starts pp. 558, 580 and 600), and searched the accessible, unpaginated HTML preview of vol. II (Zysk i S-ka, 2017), book IV, chapter XVI and its notes. The preview refers to Lasocki and Saint-Priest on Ottoman loans through August 1770. I found no matching text in the preview. The relevant later chapters and full 1936–38 volumes were unavailable for full-text inspection. [1991 contents](https://www.abc.uw.edu.pl/katalog/ksiazka/11744) · [2017 preview](https://www.legimi.pl/ebook-konfederacja-barska-tom-2-wladyslaw-konopczynski,b180785.html)
- For a separate Wessel–Lasocki correspondence edition, I checked the bibliography of Wacław Szczygielski's *Polski Słownik Biograficzny* entry on Roch Lasocki and searched public Polish library records and indexed references for `Roch Lasocki` with `Wessel` or `Wessla` and `listy`, `korespondencja` or `korespondencya`, and for `Lasocki Wessel Pera` with the two dates. Pułaski's volume above is the selection of this correspondence I located and checked. The search leaves undigitized material and the uninspected portions of Konopczyński's monograph open. [Lasocki bibliography](https://www.ipsb.nina.gov.pl/a/biografia/roch-lasocki-1741-1791-podkomorzy-sochaczewski-konfederat-barski)

## Method and freeze

Method — **key recovered from adjacent plaintext**. The period decipherments of Nos. 20 and 21 are the crib. The files named `clear_20.txt` and `clear_21.txt` are diplomatic witness transcriptions. The corresponding `decryption_*.txt` files record mechanical crib replays. The proposed Polish readings and English translations cover Nos. 19 and 23.

The line-by-line matches between the October originals and clear copies recover a Polish nomenclator. One group represents a letter (88 *m*, 287 *p*), a syllable (188 *prze*, 351 *rze*) or a lexical entry (81 *Krasiński*, 106 *pokój*, 194 *Generalność*). The figures run in manuscript order and homophones occur, including 83 and 711 for *c*. High groups remain unclassified. No null values are assigned.

No. 20 starts with the Vienna court urging the Porte to set a congress for peace negotiations. Its numbered proposals anchor *pierwszy* (758), *drugi* (13), and *trzeci* (453 351 711 326). No. 21 anchors the common letter and syllable values independently, including *do pokazania* (37 762 272 710 485 552) and the instructions for milk writing. The two No. 20 witnesses vary in wording and expansion, so the alignment records representative spans and lets the local figure and clear contexts govern the value. [October alignment notes](witnesses/october_alignment.md) · [Cipher-line alignments](witnesses/alignment.tsv)

The local record dates the 217-value table to 19:13 UTC on 11 December 2026, before the saved target replays. The only freeze evidence is a local SHA-256 and local records. There was no DigiCert RFC 3161 token or freeze registry #1023 post before the key was applied to Nos. 19 and 23. The test is retrospective under the ledger rules. The separate rebuild reproduced the hash, the 2,345 cited October figure positions and the 184 target replay lines. The two later values are recorded separately. [Freeze](keys/FREEZE.md) · [Frozen table](keys/system_B.tsv) · [Post-freeze table](keys/POST-FREEZE.tsv) · [Freeze registry](https://github.com/dbourdeau/cyphersolver/issues/1023)

Run `python targets/lasocki1771_b/replay.py --check` from the ledger root to check all four literal outputs and the 2,507 validation pairs for Nos. 19 and 23. Run `python docs/_replay.py lasocki1771_b --check` for the two marked readings. [Replay script](replay.py) · [Validation pairs](validation.tsv)

## Controls and witnesses

| Dispatch | Frozen group coverage | Mean cross-group 5-gram log score | Shuffle mean / best | Empirical p |
| --- | ---: | ---: | ---: | ---: |
| No. 19 | 552/612 (90.20%) | −0.879 | −1.362 / −1.294 | 0.001 |
| No. 23 | 1,624/1,895 (85.70%) | −0.903 | −1.333 / −1.293 | 0.001 |

The original 999 shuffles preserve frame, code width and the mask of unmapped positions. The skeptic's independent 4-gram and word-hit measures beat all 999 trials in each of four controls, including length-matched random tables and a shuffle that kept the longer values in place. The signal persisted when the 43 October singletons were omitted. The planted Polish passage decoded with its own key also scored strongly, and the same text encrypted through a random table failed under B. Applying B to the ten published System A pages mapped 1,190/3,797 groups and gave much worse Polish scores. That system has French plaintext and lower coverage under B. The tests measure Polish language structure. Group coverage is distinct from the ledger's strict cipher-word read share. [Recorded controls](witnesses/controls.txt) · [Skeptic summary](witnesses/skeptic/summary.md) · [Blind replay-only reading](witnesses/blind_reader.md)

Of 30 October alignments re-derived by the skeptic, 28 agreed, one was conditional and one changed the reading of 595. The blind image sample covered 21 lines, three per target frame. It agreed exactly at 68/72 positions in No. 19 and 169/210 in No. 23. Including compatible doubts gives 71/72 and 182/210. The separate reader saw the target replays and proposed vocabulary, some of it conjectural. The edition retains uncertain details as gaps. [Image sample](witnesses/skeptic/blind_target.txt) · [Audit](witnesses/skeptic/audit.json)

## Transcription doubts

All marked numeric doubts and changes of figure segmentation are indexed in the [doubt register](witnesses/doubts.tsv), with references to the visual passes and the independent sample where one exists. October clear-copy doubts are marked in the diplomatic text itself. Named readings below illustrate the limits of the collation. A mark in the frozen transcription remains open where the evidence is split or the independent sample is unavailable.

- 689/684 (s98.03.13) - read: {689|684}?; checked: image, decode, transcription; the independent image pass allows 684. The frozen replay excludes either choice pending agreement.
- 209/309 (s99.24) - read: 309 in the reconciled transcript; checked: image, decode, transcription; the independent pass gives 209. Neither result makes the connective unequivocal.
- 508/588/500 (s127.22 and s127.28) - read: {508|588}?; checked: image, decode, transcription; the independent pass gives 500. The reading does not adopt any as secure.
- 340/370 and 445/475 (s127.30) - read: 340 and 445 in the reconciled transcript; checked: image, decode, transcription; the independent pass gives 370 and 475 in the compared positions. The grammar suggests an emendation in *względem* and the text marks it.
- 556 (s128.08) - read: 556 in the reconciled transcript; checked: image, decode, transcription; the independent pass splits the ink into two groups. The clause stays open.
- 686 and following figure (s130.06) - read: separate groups in the reconciled transcript; checked: image, decode, transcription; the independent pass joins a disputed sequence as 6864. The clause stays fragmentary.
- 711/771 (s102.07.06 and s102.16.01) - read: 771; checked: image, decode, transcription; reread shows sloping sevens and the clear copy supplies *Konfederacya* or its inflection.
- 714/716 (s112.04.11) - read: {714|716}?; checked: image, decode, transcription; heavily corrected final digit, with a same-reader reread and no independent ruling for this position.

The doubt register records the retained forms, alternatives and checks. The index below gives its locations as row.group, or just row for a segmentation issue affecting the whole line.

| Dispatch and frame | Doubt locations |
| --- | --- |
| No. 19, s98 | 03.13, 04.1, 04.7, 05.3, 08.6, 12.10, 18.9, 23.13, 24.12 |
| No. 19, s99 | 01.5, 04.8, 11.11, 12.13, 13.7, 15.1, 17.8, 20.11, 21.14, 24 |
| No. 20, s102 | 06.15, 07.6, 13.16, 16.1, 24.6 |
| No. 20, s106 | 04.11, 08.3 |
| No. 21, s109 | 10.9, 15.8 |
| No. 21, s110 | 02.7, 15.12, 30.5 |
| No. 21, s111 | 19.7 |
| No. 21, s112 | 04.11 |
| No. 21, s117 | 01.14, 21.5, 28.13 |
| No. 23, s126 | 01.4, 01.7, 01.8, 01.7–8, 03.3, 08.5, 08, 10.6, 13.9, 17.8 |
| No. 23, s127 | 01.1, 03.11, 05.7, 05.12, 05.13, 07.1, 07.3, 08.2, 08.10, 09.4, 09.6, 09.9, 09.12, 10.11, 11.7, 15.1, 16.12, 17.11, 18.1, 18.8, 19.2, 20.11, 22.10, 22.11, 22.12, 22.10–12, 22.10–11, 22, 23.5, 23.9, 26.11, 26.13, 28.13, 28, 29.8, 30 |
| No. 23, s128 | 02.10, 06, 07.5, 08.3, 08, 11.3, 13.1, 20.7, 24.4, 31.10 |
| No. 23, s129 | 01.6, 07, 09.8, 09, 10.12, 11.15, 15.1, 20.14, 23.4, 24 |
| No. 23, s130 | 01.15, 02.3, 04.10, 06.3, 06, 07.14, 08.1, 08.14, 08, 10.8, 10.10, 10.15, 11.6, 12.5, 13.5, 13.6, 13.12, 13.15, 14.7, 14.15, 18.12, 19.5, 20.1 |

## Remaining gaps

- Nos. 19 and 23, unvalued groups and high-number clusters, especially the close of No. 23 - blocker: no-key-material. Settling these values and whether all the high groups belong to the nomenclator needs a period key sheet or another same-key cipher and clear-text pair. The available October alignments leave them open.
- No. 19, the precise role of the Muscovite envoy and the wording of the Vienna proposals, and No. 23, the fragmentary mediation clauses and unsized gaps - blocker: no-key-material. A contemporary decipherment or a parallel copy of the same passages is needed to fix the wording and the extent of the unsized gaps. The current replays allow competing readings.
- Nos. 19 and 23, disputed digits and segmentation, including the end of No. 23 - blocker: needs-physical-access. The surviving digital witnesses leave the ink ambiguous at the locations in the doubt register. A clearer photograph or inspection of the Łódź originals is needed to settle those figures.
- Crib No. 21, last six cipher lines on s117 - blocker: no-key-material. A continuation of the period decipherment or a parallel copy of the postscript is needed to align these lines. The surviving clear witness ends before them.

## Escalation

- [x] siblings — The frame inventory and Wessel sweep identified the neighbouring dispatches and the two October comparators. [Frame inventory](witnesses/frame_notes.md) · [Wessel sweep](https://github.com/dbourdeau/cyphersolver/tree/main/research/sweep_2026-12-07_500_wessel_followup)
- [x] clear-pages — Aligned the separate October period decipherments with their figure sheets. The cited clear passages of Nos. 19 and 23 surround their cipher insertions. [Clear context](witnesses/clear_context.md) · [October alignment](witnesses/october_alignment.md)
- [x] known-keys — The Wessel sweep tried the published Polish and French Ogiński keys on the opening figures. The System A reverse test also failed to recover connected Polish. [Historical and key checks](witnesses/skeptic/history.md) · [Control results](witnesses/controls.txt)
- [x] print — Checked the two scanned books, the available part of Konopczyński's monograph and bibliographic leads. [Prior work](#prior-work)
- [x] key-rebuild — Rebuilt the October table separately and recorded two later values with October support. [Rebuild audit](witnesses/skeptic/summary.md) · [Post-freeze values](keys/POST-FREEZE.tsv)
- [ ] retry — The later values and independent image sample inform the bracketed notes. A complete retest and regrade of the disputed passages awaits a new witness or firmer image readings.

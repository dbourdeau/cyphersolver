# Dispatch 53 and the first continuation of 75810, January 1920

Status: read in part.

## Chicherin to Litvinov, dispatch 53, 7 January

The report describes the Soviet withdrawal from Dvinsk, fighting in Ukraine, the occupation of Mariupol and gains on the southeastern and Turkestan fronts. It ends with a report about a British railway mission near Novonikolaevsk and Taiga. The news items were public Field Staff communiqués from 5–7 January 1920. This edition recovers the cipher order and shows how the news was sent to Litvinov. [Prior art](PRIOR_ART.md).

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Word alignment](alignment.tsv).

## Petrograd to Copenhagen, 26 January, indicator 75810

The first continuation (K1) mentions Krasin and the forwarding of cargo. In the replies to a proposal for joint action against Denikin, two phrases survive letter for letter, «принцип невмешательства» and «о добрососедских отношениях». The personal addressee and several names are uncertain. The edition covers only the first continuation, from `chail` through `neldo`.

[Russian reading](reading_ru_k1.md) · [English translation](translation_en_k1.md) · [Lwów](page121.txt) · [Kraków](page091_092.txt) · [Cipher grid](ciphertext_k1.txt) · [Mechanical decryption](decryption_k1.txt) · [Word alignment](alignment_k1.tsv).

Lwów dates the typescript 26 January 1920 and records “Wysłano Hughem”. The Kraków forms carry the same 03:40 time and the same irregular groups. The tape begins with a Lwów header and ends with Lwów report 86 signed by Corporal Markowski. These papers document one reception and its Hughes relay.

## Cipher and key

The manuscript gives indicators 69540 and 69494. The search on part B used the width found on A, 27 columns, and returned the same order without taking A’s permutation as input. The single order in `key.json` replays A, B and K1. Part B’s variable-width search did not give a reading. The two parts form one text. The break comes after “выдвигаются на берег” and before “моря западнее и восточнее … Мариуполя.” The numeric indicators and the continuation notice mark the service break. The order differs from the other orders in the ROSSIA target and the 27-column SALAMBO order. [Key and block boundaries](key.json).

Dispatch 53 now has two transcriptions of all 207 groups. The [blind sample](blind_sample.txt) covered 54 groups ([collation](sample_collation.tsv)). The [second pass over the remaining 153](second_pass.tsv) used enlargements of pp. 50–52 after the first transcription, proposed reading and Daniel Bourdeau’s observations were known. It was a directed recheck. The table records each first and second reading and the letters adopted for replay. The four page files preserve the first pass.

The second pass covers 47 groups on p. 50, 74 on p. 51 and 32 on p. 52. It agrees with the first at 91 groups. Of the other 62, 38 have a revised reading and 24 retain 26 unknown letters. At the same word boundaries, 16 words gain exact support and five lose it. The count rises from 57 to **68 of 159**. The withdrawal clause now gives `voiska` and `ostavili dvinsk otoshli na novye` directly. The mission’s size remains doubtful.

For K1, fill 30 cells down each column in the published order and read across. Keep the ten letters of `estizooprx`. The pairs `aongexa fkv`, `ohleao nzii` and `jiychx dsrp` each give ten letters without a change. Erase fields 42, 45, 61, 135 and 142 as five unknown cells apiece. The indicator and clear continuation notice lie outside the grid.

[Replay](replay.py) counts 68 of 159 words in dispatch 53 and **61 of 123** in K1 from Lwów alone. The denominator for K1 fixes the original word divisions in the unspaced stream. Count `stop` and `abzac`, exclude 23 name markers, and count each unresolved span once (extent unknown). Corrected and doubtful words remain holes even where later readings suggest a better division. The generic replay folds letters and includes markers, so its match total serves a different purpose.

For comparison only, align each unmatched field at its right edge, padding or trimming on the left, and erase every position where the two papers differ. This gives **62 of 123** words. With the same whole-field erasures as the Lwów count, agreement falls to **56 of 123**. The relay supplies no letters to the primary text. The [order comparison](check_order.py) tests each full block separately against 2,000 random orders and all 351 single swaps. The published order scores highest in each test.

## Transcription doubts

- KIREN and MUITAN (A5 and A16, p. 50) - read: `kvrsa` and `mitaa`, as Daniel Bourdeau suggested. Checked against the enlarged image, first transcription and decode. A5 has an undotted second sign and a final a. A16 shows one dotted i and one crossed t. It fills the former five-cell mask and supports `nami`, `protivnik` and, with A96, `parohodah`.
- Doubtful c/e/s, o/e, r/z and joined strokes (pp. 50–52) - read: question marks at the unresolved positions listed in the second pass. Checked against the images, first transcription and decode. The last sign of B13 falls at a presumed name marker and stays masked. No doubtful letter earns an exact word.
- Terminal OLHE (B99, p. 52) - read: retain the four terminal signs. Checked against the image, second transcription and 494-cell decode.
- BTEIPS and UPIP (part B p. 52) - read: bkips and icpip; checked: image, decode, transcription; the second reader saw five letters in each. The alternatives for individual strokes are in the sample.
- R or Z in the manuscript (both blocks) - read: retain the transcribed r in forms of raniat; checked: image, decode, transcription; the hand makes the signs similar. The Russian reading brackets the forms of занят.
- Overwritten or confusable letters in the pencil sample (pp. 50, 52) - read: forms in the collation, uncertainties retained in the sample; checked: image, decode, transcription; words requiring a change or a conjecture are bracketed.
- Opening front label, several place names, beginning of the mission formula and first digit of its strength (pp. 50–52) - read: gaps or marked proposals; checked: image, decode; the latter figure could be 30, with the initial digit doubtful. The railway mission and dispatch to Omsk are supported by the sample.
- Short group after `aerap` (K1, p. 121) - read: cancelled, possibly `ak`; checked: image, decode, transcription; a strike covers it and the tape leaves a space.
- `tincm` and `hnada` (K1, fields 5 and 31) - read: retain both on Lwów; checked: image, decode, transcription; Kraków has `tinom` and `hnadd`, supporting the bracketed `protiv` and `dalneishei` respectively.
- `intuvs oeom olri neon ne` (K1, irregular lengths) - read: erase each field; checked: image, decode, transcription; both papers have the same lengths. Neither establishes the missing or extra positions.
- Pale type and tape joins (K1) - read: keep both transcriptions separate; checked: image, decode, transcription; compare Lwów `kdlet euaii dxniu ssced icvey rhisy vcxoe nsaij oisor` with Kraków `kalet enaii dyniu ssoed icvex rhisv ucxoe nsalj cisor`. The tail of the last sign in `rhisv` is clipped. The tape also gives `fku` for `fkv` and `oecm` for `oeom`. The alignment shows each difference after erasures.

## Remaining gaps

- Unassigned phrases and doubtful strokes in the place names, the first word and strength of the mission report, and the remainder of the Achinsk clause - blocker: illegible. Faint and overwritten pencil leaves competing readings. The reading preserves that uncertainty.
- Reception errors where the visible letters break a word - blocker: needs-physical-access. A contemporary decrypt or the sending copy would distinguish a reception slip from a reading of the pencil strokes.
- K1, letters lost in the irregular fields and broken phrases around Krasin, the proposed visit and the Caucasus replies - blocker: needs-physical-access. The relay reproduces the same defective grouping. A sending copy or original station pad could settle the missing letters. The final word breaks off at the boundary of this continuation.

## Escalation

- [x] siblings — Compared the same Copenhagen link, January shelfmark sequence and later ROSSIA telegrams. The catalogue and surviving pages used here give no second reception of dispatch 53.
- [x] clear-pages — Read the boundary indicators and the continuation notice on p. 51 and the closing signature on p. 52. There is no clear copy of the report on these pages.
- [x] known-keys — Compared the archived single and small double searches and the published orders of the same correspondence. The 27-column order for these blocks is distinct.
- [x] print — Checked the Soviet diplomatic index, indexed newspaper material and Okunev’s contemporary diary. The searches and their limits are recorded in PRIOR_ART.md.
- [x] key-rebuild — Recovered the order from the first block and repeated the search at the same width on the second block. The frozen order reverses both full streams.
- [x] retry — Applied the blind second transcription of 54 groups and aligned the whole report. Rechecked the remaining 153 groups on the three manuscript pages and repeated both full decryptions. The Soviet file and any contemporary decrypt are still needed to settle the worst passages.

For K1, a blind transcription of the Lwów typescript corrected many pale letters in the first pass. We checked the enlarged scans and collated all fields with the Hughes tape. We looked for another copy, a key or a Bureau decipherment across the six parts of file 653. The OCR search found no separate K1 copy or decipherment and can miss handwriting. The published diplomatic accounts describe the replies in different words. They cannot settle the damaged groups.

## Sources and credit

CAW-WBH, Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, PDF pp. 50–52, sheets 179–181. The catalogue links a publicly archived WBH PDF. The edition contains transcriptions and links to the scans. [Archive PDF, p. 50](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=50) · [Cyphersolver catalogue 6242](https://cyphersolver.com/solve/6242.html).

[Catalogue 10616](https://cyphersolver.com/solve/10616.html), CAW-WBH I.301.8.653, [part 1, p. 121](https://web.archive.org/web/20200703161835id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_1.pdf#page=121). K1 on the Hughes relay spans part 2, [p. 91](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=91) and [p. 92](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=92). [Page 22](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=22) supplies the report footer.

AI tools were used under Craig Vander Galien’s direction. OpenAI Codex provided the earlier transcription. GPT-6.3 Astra recovered the order and read both blocks. Claude Fable 5.2 read the blind sample from the scans and reviewed the text and the order. OpenAI Codex rechecked the remaining 153 groups, prepared the edition and replay, and applied the existing key to K1. Google Gemini supplied the blind K1 transcriptions and reviewed the reading. Both model reviews are internal. Daniel Bourdeau and contributors catalogued the intercept. The column search builds on the Stomoniakov solver by tttzqw with Gemini 4 Carbon. Please credit Craig Vander Galien, who takes responsibility for the submission. [Stomoniakov study](../stomoniakov1921/NOTES.md).

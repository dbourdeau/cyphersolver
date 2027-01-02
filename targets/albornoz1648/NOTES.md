# Albornoz embassy cipher K2, 1648: Philip IV to Cardinal Albornoz, Madrid, 24 July 1648 (catalogue 747), and the Count of Oñate to Albornoz, Naples, 20 October 1648 (catalogue 4139)

Status: read in part (24 Dec 2026: two letters in K2; the letter of 24 July 1648 is read, the Oñate letter of 20 October 1648 is read in part; 180 of 189 cipher words sure, 95.2% — 24 July 1648 129/133 = 97.0%, 20 Oct 1648 51/56 strict; previously 8 Dec 2026: 177 of 189, 93.7%, after 74 = como and 124 = ello were found glossed in the Oñate dispatches of OSUNA,CT.8,D.5; the 20 October 1648 Oñate letter, catalogue 4139, added from issue #1478 by Craig Vander Galien, 51 of 56. Before: 18 Nov 2026, recounted over cipher words, sure words only: 123 of 134, 91.8%). Was read (Brice Dudout, 28 Oct 2026; 353 of 359 cipher groups read, about 97% certain, about 1% probable, 6 unresolved (4 of them code signs); restored groups not counted separately; counted in groups, not words; Daniel Bourdeau's 95% rule). A third letter in K2, catalogue 4138 (Oñate to Albornoz, Naples, 20 Oct 1648, old item 80), is filed as work in progress and not counted (9 Dec 2026, round 32; section "Third letter in K2: catalogue 4138").

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#albornoz-1648

## Document

Archivo Histórico de la Nobleza (Toledo), OSUNA,CT.2,D.32(1-2) (PARES 3939398): copy A ff. 1r–2r (images 2–3), copy B (image 5). Key: OSUNA,CT.11,D.1(1-6) (PARES 3939336), images 1 and 3.
24 July 1648; two copies (original and duplicate) in the same chancery hand. Madrid → Rome.
Sender: Philip IV (“Yo el Rey”), countersigned by Pedro Coloma, secretary. Recipient: Gil de Albornoz (1581–1649), cardinal, Councillor of State, Spanish ambassador to the Pope.
PARES record and images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939398 (key document: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3939336). Images are not reproduced here.

In 1648 Innocent X was renewing his nuncios. Philip IV wanted to keep his own: Giulio Rospigliosi, Archbishop of Tarsus, nuncio at Madrid since 1644 – the future Pope Clement IX. He wrote so to his ambassador to the Pope, Cardinal Gil de Albornoz, in a cipher nobody had read: “there can be no instrument more suitable” for the service of both courts, so the ambassador must not desist “in any case”. The letter survives in two ciphered copies with no decipherment; the key came from another paper in the same family archive, a chapter of a letter by Luis de Haro enciphered for Albornoz in 1649, whose plain-text copy was kept.

## Historical summary

In 1648 Innocent X was renewing his nuncios. Philip IV asked his ambassador in Rome,
Cardinal Gil de Albornoz, to obtain that Giulio Rospigliosi (1600-1669), titular Archbishop of Tarsus and nuncio at
Madrid since 1644, stay at his post. A first letter of 10 January 1648 (OSUNA,C.1983,D.7, not digitised) had made the
request; Albornoz reported on 24 March what the Pope had answered. In this reply the King insists: Rospigliosi is
"muy digno de favor", no one could serve better the interests of both courts, and the ambassador must press "por
ningún caso" without giving up. Rospigliosi did stay in Madrid until 1653; he later became Cardinal Secretary of State
and, in 1667, Pope Clement IX. Albornoz left Rome in 1649 and died in December of that year; the embassy papers
passed to the Dukes of the Infantado and then to the Osuna archive, now in the Archivo Histórico de la Nobleza.

## System

syllabic cipher: syllables “disguised” as other syllables (consonant changed, vowel kept: mo = co, ne = de, ra = sa, la = pa, ti = mi), numbers in series of five (35–39 = la le li lo lu; 45–49 = ra…ru; 50–54 = ta…tu), single letters (2 = n, n = s, m = r, g = y/p) and a few code signs (✗ = que, sal = Su Santidad).

## Keys and how they were obtained

Two ciphers occur in the digitised pieces of no. 747 (only four of its 69 shelfmarks have images).

- **K1** (`key_K1.tsv`), the royal cipher of 1644-1645: rebuilt from OSUNA,CT.2,D.16 (12 Dec 1644), whose cipher
  original (images 2-4) was aligned on the contemporary plain copy in the same file (images 6-8;
  `keydocs/D16_alignment.txt`). Frozen (SHA-256 08fd8533...) and validated on OSUNA,CT.2,D.20 (26 Jan 1645), whose
  cipher (`keydocs/D20_cipher.txt`) was transcribed before its plain copy (`keydocs/D20_plain.txt`) was opened:
  0.638 of characters recovered, against a median of 0.467 and a 99th percentile of 0.550 for 200 control keys with
  permuted values. D.20 shifts the number series, so K1 is a family key. **K1 does not read the 1648 letter**, which
  is in another cipher.
- **K2** (`key_K2.tsv`), the cipher of the Albornoz embassy, 1648-1649: rebuilt from OSUNA,CT.11,D.1 image 3, a chapter
  of a letter of Luis de Haro to the Count of Peñaranda (Madrid, 25 Sept 1649) enciphered "to send to Cardinal
  Albornoz", whose plain copy is image 1. The phrase "dentro de Cataluña y", enciphered twice the same way
  (`2 ℓ48 ne ma so 39 40 g`), opened the alignment. Learnt on lines 1-12 only (`keydocs/CT11_cipher.txt`), frozen
  (SHA-256 f4a84e1c...), then validated on held-out lines 13-23 against the period plain text
  (`keydocs/CT11_plain_13-23.txt`): 0.859 of characters recovered, against a median of 0.419 and a 99th percentile
  of 0.476 for 200 permuted-value control keys.
  **K2 was still in use in London in 1650**: it is table A of the letters of Alonso de Cárdenas to the Duke of the Infantado, September to
  4 November 1650 ([cardenas1650](../cardenas1650/NOTES.md)). Carlos Ortega rebuilt that table from the decipherments of the time without
  knowing K2 (issue #4794, 28 Dec 2026); 81 of 91 shared signs have the same value. `cardenas1650/key_A.tsv` has word signs that K2 lacks.
  The secretary of the embassy in Genoa used it too, on 18 March 1650 ([laura1650](../cardenas1650/laura1650/NOTES.md), Carlos Ortega,
  issue #6037): with table A that makes Rome, London and Genoa.
- **K2b** (`key_K2b_additions.tsv`): the values added on the 1648 letter after the freeze, each with its evidence.

Departure from the protocol written before computing: it specified a word-level score; the validation used a
character-level score (longest common subsequence over normalised letters), because the word division of a
mechanical syllabic decoding is not reliable. Both validations clear the 99th percentile of the controls by a wide margin.

**Existing decipherments.** CT.2,D.16 and CT.2,D.20 each have a contemporary decipherment (plain copy in the same
file), so they are not new readings; they were used only to rebuild and test K1. CT.11,D.1 likewise has its
plain copy. The 1648 letter, CT.2,D.32, has none: two cipher copies and no decipherment.

## Reading

First published decipherment, to our knowledge. 359 cipher groups (copy B, checked group by group against A). Read: ≈ 98% of the groups (≈ 97% certain, ≈ 1% probable {x}); six groups remain unresolved ‹…›, four of them code signs (‹74›, ‹A›, ‹124› twice, ‹✗11›). The two copies agree, apart from copying variants (notes).

Files: `transcription.txt` (copies B and A), `decryption.txt` (each line, its token values and, for B, the
established text of the line), `reading.md` (Spanish), `translation.md` (English).

## Notes

- The Archbishop of Tarsus. Giulio Rospigliosi (1600–1669), titular Archbishop of Tarsus, apostolic nuncio in Spain from 1644 to 1653, later Cardinal Secretary of State and Pope Clement IX (1667). The letter of 10 January 1648 to which this one follows up is catalogued in the same fonds: Philip IV already asked Albornoz to obtain from Innocent X that “the Archbishop of Tarsus, nuncio of Spain, continue his residence” (OSUNA,C.1983,D.7, not digitised).
- “His prince and mine”. The nuncio serves two masters: the Pope, whom he represents, and the King at whose court he resides. The King argues that keeping Rospigliosi serves the “interests of the service” of both courts. Rospigliosi did in fact remain at Madrid until 1653.
- The recipient. Cardinal Gil de Albornoz, former governor of Milan, ambassador in Rome and Councillor of State, left Rome soon afterwards (licence to return to Spain, 1649) and died in December 1649. The embassy papers passed into the archives of the Dukes of the Infantado – the seventh Duke succeeded him in Rome in 1649 – and then of Osuna.
- The key. The same fonds keeps (OSUNA,CT.11,D.1) a chapter of a letter from Luis Méndez de Haro to the Count of Peñaranda (Madrid, 25 September 1649) on the army of Catalonia, “to send to Cardinal Albornoz”, in plain text (image 1) and in cipher (image 3): it is the cipher of this letter. The phrase “dentro de Cataluña y”, enciphered twice in the same way (2 ℓ48 ne ma so 39 40 g), opened the alignment.
- The two copies. Copy A (images 2–3) repeats half a line, cancelled by “4”s written above it; B likewise cancels one group in “sujeto”. Copying variants: “el respondió” (A ni = di; B mi), “Su Santidad” (A ra = sa; B ne), a g (y) doubled at a line break in both. We follow A where B departs from the key.
- Still unresolved. Four code signs occur only here: ‹74› (“Veo ‹74› pasastis”, probably “que”), underlined ‹A› (“mostrando los ‹A›s”, perhaps “inconvenientes”), ‹124› (twice: “que en ‹124› considera”, “se fuere ofreciendo en ‹124›”) and ‹✗11› (“su detención ‹✗11› en conformidad”); and the word ‹el› before “respondió”. The b of “sobre” is written with the sign for a; the “Be” of “Beatitud” with the syllable bo/vo.

## Method and prior work

Method (protocol written before computing): (1) inventory of the 69 shelfmarks of no. 747: only four are digitised; two letters of 1644–1645 (CT.2,D.16 and D.20) have their plain-text copies and served to rebuild the royal cipher of those years (key K1, validated on D.20), but the 1648 letter is in a different cipher; (2) that second cipher is the one of CT.11,D.1 (1649), whose plain-text copy survives: key K2 built on lines 1–12 of that piece only, frozen (SHA-256); (3) held-out validation: lines 13–23, decoded mechanically with the frozen K2, recover 0.859 of the letters of the period plain text, against 0.476 at the 99th percentile of 200 control keys with permuted values; (4) transcription of both copies of the 1648 letter, reading with K2, additions (single letters, series numbers) each established on several occurrences and listed separately. Rate: see Reading above.

Prior work, checked on 28 October 2026. Daniel Bourdeau’s catalogue lists these letters as unsolved; his repository holds nothing on this fonds. The PARES record gives only the subject (“para que continúe en sus funciones el Nuncio”). X. Arriazu García’s thesis on Albornoz’s mission (Barcelona, 2024) cites other cipher letters from the Osuna fonds, not this one. Web searches: nothing. To our knowledge this is the first published reading.

## Remaining gaps

24 July 1648 letter:
- underlined A ("los [A]s", perhaps "inconvenientes") - blocker: no-key-material; the only glossed occurrences reachable, in the Oñate dispatches, read "Italia" (frame 204 "en toda Italia"; 228 "como Italiano", A + 43 no), which gives no sense here; copies A and B re-read on 8 Dec 2026 (PARES 3939398 images 2 and 5): the same underlined A in both; every glossed K2 frame of OSUNA,CT.8,D.5 has been read, so only a gloss in another archive would settle it
- ✗11 - blocker: no-key-material; one group in both copies (copy A separates groups with dots and writes ✗11 without one); 11 alone is c in the glossed dispatches (175 "escritorio", 227 "credito", 229 "discreto", "creo"), so "que c" gives no sense; not found in any of the 50 glossed K2 frames of OSUNA,CT.8,D.5 (175-188, 199-300), all read on 8 Dec 2026
- the group read "el" before "respondió" (copy B el, copy A ol; the sense wants él) - blocker: no-key-material; a writer's variant between the two copies
- one restored word ([de], B09) - blocker: no-key-material; [de] before 'su príncipe' is restored from the sense, not written; the key cannot change it (the three formerly probable words so{b}re, Ve{o}, {Be}atitud were resolved on 24 Dec 2026; see below)
Closed 8 Dec 2026: 74 = como (frame 280, "como lo espero", "tanto como"), 124 = ello (frames 228 "para ello", "con ellas" with a stroke; 229 "a ello haze merito"; 231 "todos ellos"); "Veo como pasastis" no longer needs the restored [que]

20 October 1648 letter:
- 70 et (line 2) - blocker: no-key-material; literally *bien el*; the clear parallel on 287 has *clamores que vienen
  ... contra el Principe*; a probable slip, and the key is rebuilt, so the one-digit rule does not apply; a duplicate
  would settle it
- r m (line 3) before a struck sign - blocker: no-key-material; false start or word, extent unknown
- da 2? ni? 2 (line 4) under the fold - blocker: illegible; a better image or the original
- 169 (line 7) - blocker: no-key-material; once, no glossed occurrence; not seen in the 50 glossed K2 frames of
  OSUNA,CT.8,D.5 read on 8 Dec 2026 (read for the royal letter's code signs, so a 169 could have been passed over)
- 57 in *quejas* (line 2) - blocker: no-key-material; series value, no glossed 57

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

Counted on `reading.md`, with the italic clear formulas (opening sentence and closing) left out: **134 cipher words,
123 sure, 11 holes** — three words with a probable letter (so{b}re, Ve{o}, {Be}atitud), two restored words ([que],
[de]) and six unresolved groups (‹74›, ‹el›, ‹A›s, ‹124› twice, ‹✗11›; four of them code signs). **123 of 134 = 91.8%**,
under the bar: class **read -> read in part**. The key stays recovered. The old figure (353 of 359 groups, 0.983)
counted cipher groups, with the probable groups as read. Counted by a script that takes every marked word as a hole,
then checked by eye; one reviewer, no image re-read. The 91.8% is an upper bound: the holes were counted by a script and by one reviewer, no second reader has checked the count word by word against the decryption, and a probable or restored word counted as sure elsewhere would lower it. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup (it gives 0.989 over the whole file).

## Second letter in K2: Count of Oñate to Albornoz, Naples, 20 October 1648 (catalogue 4139)

From issue #1478 by Craig Vander Galien (CraigVG), 8 Dec 2026; filed and reviewed here the same day. His edition is in
`onate_1648-10-20/` as sent (CC BY 4.0; https://github.com/CraigVG/onate-1648-4139-cipher, Zenodo
10.5281/zenodo.24965255): transcription, unedited decryption, key with witness table, word ledger, Spanish reading,
English translation, doubts. `ciphertext.txt` there is the eight cipher lines without the clear prose (derived here).

**Document.** AHNOB, OSUNA,CT.8,D.5(1-91), old item 83 (PARES 3939460): docket frame 282, eight cipher lines on frame
283 after "que V.Em.a se dexe entender", clear continuation, date and signature on 284. Íñigo Vélez de Guevara, Count of
Oñate, viceroy of Naples, to Cardinal Gil de Albornoz. Not item 82 of the same date, a different dispatch with a
contemporary reading. Catalogue 4139, from the PARES Osuna sweep of 6 Dec 2026.

**Key.** The letter is in K2: the contributor applied Dudout's `key_K2.tsv` and `key_K2b_additions.tsv`, and every K2
value in his `key.json` agrees with them except two he records as alternatives, 0 = u (K2: b; frame 297 *uno*) and 40 =
na (K2: ña; frame 297 *oficinas*). He extended K2 from the marginal decipherments of the September-October dispatches in
the same unit: 207 Señor and ceg Cardenal (259, 264, 269), pon Príncipe (261 *el Príncipe Saveli*), fe che (228 *noche*;
the clear Chesi on 286), mil -mente (261 *verdaderam.te*), 70 bien (227, 268), 152 ocasión and BBAR aquella (261, 230),
144 mucho (281), 153 orden (228, 280), V b (230 *objecion*), 58 xe (210 *dexen*). 57 = ja is inferred from the number
series (58 xe, 60 jo, 61 ju) and has no glossed occurrence. The 4136 letter of 29 August 1648 is in another key
(`targets/onate1648`, its own page).

**Reading** (`onate_1648-10-20/reading_es.md`, cipher in bold): *con el Señor Cardenal Chesi que verdaderamente las
quejas que [?vienen] contra el Príncipe Saveli y las desórdenes que [ar] ay ocasionadas de los muchos [?bandidos] que
se van juntando, a que ha dado lugar el haverse el Príncipe arrimado a una de las parcialidades que ay en aquella [169],
obliga a ser necesaria su mudança.*

**Count.** 56 cipher words. The contributor counts 52 (92.9%): holes [?vienen], [ar], [?bandidos], [169]. By the 19 Nov
2026 rule (only sure words; a value inferred from alphabetical position is grade I and a hole) *quejas* is a hole too:
**51 of 56 = 91.1%**, read in part (the contributor gives this figure as his own lower bound). Target over both
letters: 174 of 190 = 0.916 (before the search below; after it 177 of 189 = 0.937).

**Integration review (8 Dec 2026).** `key.json` applied mechanically to the eight lines reproduces `decryption.txt`
(129 tokens; 169, 2? and ni? unassigned; own script). The transcription was compared with PARES frame 283 (1014 x
1337 px, fetched 8 Dec 2026): the groups agree as far as that resolution shows; on line 4 the small signs between
*da* and *55*, at the paper fold, look like 2 mi 2 or 2 ni 2 at this resolution and are not settled. The witnesses on the other frames were not re-opened. Prior art: catalogue 4139 vetting (DECODE,
Cryptiana, Lasry, literature: nothing) and the contributor's search of catalogue, issues and PRs; a clear copy
elsewhere or a printed text is not excluded. Outcome method of the target unchanged (K2 rebuilt from the 1649 plain
copy); for this letter K2 was applied and extended from glosses of the time in its own file.

## Search of the Oñate dispatches for the four code signs (8 Dec 2026)

Asked by the claims review of the page: the glossed September-October 1648 dispatches of Oñate to Albornoz in
OSUNA,CT.8,D.5 (PARES 3939460) seemed to use K2 and had not been searched for 74, underlined A, 124 and ✗11. Frames 199,
200, 204-206, 208, 210-212, 215, 217, 227-232, 238-240, 258, 259, 261-264, 268, 269, 280, 281, 286, 287, 296-300 were
fetched from PARES (about 1040 x 1340 px) and read by eye against their marginal glosses; in a second pass the same day
frames 208 and 299 (a clear letter and a docket), the 8 and 11 September dispatches at 175-184 and 186-188 (the other
glossed frames the sweep table lists after August; the July-August glosses, frames 49-140, are in the other key) and
copies A and B of the royal letter (PARES 3939398 images 2 and 5) were read too. Most are in K2; 199-200, 287 and 296 are in Oñate's other key (`targets/onate1648`).

- 124 = ello: frame 228 "no tenian orden 146/ 177 124 ni la tuvieron" beside "no tenian orden ning[un]a pa ello, ni la
  tuvieron", and "mo 2 124/ 8 3 ri la m 52 17 48 2" beside "con ellas y asi partieron"; frame 229 "re 3 124 xa me be 47
  53" beside "a ello haze merito"; frame 231 "124 4" beside "todos ellos". Fits the royal letter twice ("que en ello
  considera", "se fuere ofreciendo en ello").
- 74 = como: frame 280 "sal (74 38 el le 4?) ni x 46 el so le m ti ri or" beside "y si S. Sd (como lo espero) diere
  esta permision", and "tas 79 74" beside "conviniendo tanto como". Fits the royal letter: "Veo como pasastis los
  oficios", so the restored [que] is dropped. (Shapes like 74 on 228, 229 and 268 decode as 34 = gu from their glosses.)
- underlined A: glossed "Italia" on 204 ("er tin A" beside "en toda Italia") and 228 ("A 43" beside "como Italiano");
  "los Italias" gives no sense in the royal letter, so it is not adopted there.
- ✗11: not found. Copy A writes it as one dotted group, as does copy B; 11 alone is c in the glosses (175, 227, 229).
- 74 in the royal letter: copy A has "de 23. 74 La ra", a clear 74 (copy B writes the 7 open, like the 74 on 280).
- 124 recurs on 176, 177, 178 and 187 (178 "ne 124 177 35", 187 "206 124 8" beside "sobre ello").

Key additions appended to `key_K2b_additions.tsv`; `reading.md`, `decryption.txt` and `translation.md` updated.
Recount of the royal letter (script over `reading.md`, italic clear text left out): 133 cipher words, 126 sure, holes
so{b}re, Ve{o}, ‹el›, ‹A›s, [de], {Be}atitud, ‹✗11›: **126 of 133 = 94.7%**, still under the bar. Both letters:
177 of 189 = 0.937. One reviewer, at the published resolution; a sign may have been missed. After the second pass every glossed K2 frame of the unit and both copies had been read; the underlined A and ✗11
have no further material within reach, and every remaining gap has an outside blocker.

## Third letter in K2: catalogue 4138 (work in progress, not counted)

**Document.** AHNOB, OSUNA,CT.8,D.5(1-91), old item 80 (PARES 3939460): docket frame 270, two cipher passages on frames
271-272 and 274-275, clear text between them (273) and at the end. Count of Oñate to Cardinal Albornoz, Naples, 20 October
1648. Not item 83 (catalogue 4139, above), which is another dispatch of the same date.

**Two contributors, independently.** Charles Bartenbach V (GitHub: @cmerchant98) announced work on 4138 in issue #1552
on 9 Dec 2026 (01:46 UTC; the claim was recorded with `_check_catalogue.py --claim`, until 23 Dec 2026). At 17:26 UTC the
same day he corrected his first statement that the letter was in the `onate1648` key: two blind transcriptions of the four
cipher frames (54 lines, 821 tokens) decode as Spanish with K2 and K2b (about 79% of tokens valued; "el estado en que",
"Su Santidad", "con la espada en la mano") and not with key v8 (58-61%, no Spanish). His files are to come as a PR under
this folder. Brice Dudout's PR #1641 (19:16 UTC) brings his own work on the same letter, in `contributor_dudout_4138/`:
two blind model transcriptions and a consensus (798 groups), a pre-registered measurement of K2 + K2b unchanged, a reading
and a table of signs outside the key. His pre-registration (frozen 18:50 UTC) still cites the #1552 statement that the
letter was in the `onate1648` key, so he reached K2 without the 17:26 correction. Both found the letter to be in K2;
Charles Bartenbach V said so first in public. Neither has seen the other's transcription. Both are credited for
it; the claim stays with Charles Bartenbach V until 23 Dec 2026, and nothing in his announced work is replaced by this
filing.

**Brice Dudout's result (PR #1641), as filed.**
- Key: `key_used_K2_K2b.tsv` is `key_K2.tsv` with `key_K2b_additions.tsv` (K2b wins on a duplicate), unchanged: checked
  here value by value against the two key files (0 differences).
- Decryption: `scripts/decode.py transcription.txt key_used_K2_K2b.tsv` reproduces `decryption.txt` exactly.
- Pre-registered measurement (`verification/`, RFC 3161 DigiCert 18:50:24 UTC, one run): lex 0.457 against a best of 200
  controls 0.261 (z 7.8), NOT VALIDATED at the bar (0.85 and best control + 0.30). It shows K2 is far from random on
  this letter; it is not a reading count.
- Reading (`reading.md`, version 2, post hoc, a second model instance, text only, no image): 231 sure of 379 units
  (0.609), 43 probable, 105 unresolved, by the reader's segmentation. Units are not cipher words counted from the
  decryption; a count by the read-bar rules would be lower (probable words are holes; words outside his lexicon are
  counted unresolved even when right). Three new values called sure (144 = mucho, glossed on frame 281 and already in
  `onate_1648-10-20/KEY_EVIDENCE.tsv`; 24 = u, from context only; mil = mente, glossed on 261); none added to the key
  files. The English translation is a gist.
- Not checked here: the transcription against frames 271-275 (no frame opened in this review); the glosses cited for
  the new values.

**State.** Read in part at most, far under the bar; not counted in this target's figures, and not in `outcome.texts`.
What would move it: reconciling the two independent transcription sets (Charles Bartenbach V's two blind readings, Brice
Dudout's A1/A2) sign by sign on the frames, then one decryption and one reading counted in cipher words. Catalogue 4138
stays in the catalogue, claimed for Charles Bartenbach V.

**Open items for 4138** (from issue #1552, closed 18 Dec 2026; not counted here, so outside `## Remaining gaps`):
- Charles Bartenbach V's two blind transcriptions of frames 271-272 and 274-275 (54 lines, 821 tokens; issue #1552) (workable: announced on 9 Dec 2026, never sent; #1552 closed under the four-day rule on 18 Dec 2026, reopenable)
- Reconciling the two transcription sets (Bartenbach's, if sent; Brice Dudout's A1/A2 in contributor_dudout_4138/) sign by sign against PARES 3939460 frames 271-275 (workable: the frames are online)
- One decryption and one reading counted in cipher words (Dudout's reading.md counts 231 sure of 379 of his own units, not cipher words) (workable: after the reconciliation)
- Values 144 = mucho, 24 = u, mil = mente called sure in Dudout's reading (workable: glosses (frames 281, 261) not checked here, 24 = u from context only)

## Escalation

Both letters (the 24 July 1648 letter: K2 rebuilt from the 1649 plain copy, K1 tried; the 20 October 1648 letter: see above).

- [x] siblings: the glossed September-October dispatches of OSUNA,CT.8,D.5 (frames 210-300) are the source of the extensions
- [x] clear-pages: no clear copy of item 83 in the unit (sweep of 6 Dec 2026); item 82 is another dispatch
- [x] known-keys: K1 (1644-45) does not read the 1648 royal letter; K2/K2b fit both letters; Oñate's other key (onate1648) does not fit the 20 October letter
- [x] print: catalogue vetting and contributor's search, nothing
- [x] key-rebuild: K2 extended from the glosses
- [x] retry: every hole re-run with the extended key by the contributor; none closes
- also for the royal letter's code signs (8 Dec 2026): 74 and 124 found glossed and read; underlined A conflicts; ✗11 not found; all 50 glossed K2 frames of OSUNA,CT.8,D.5 and both copies read

## Transcription doubts

The 24 July 1648 letter predates the 20 Nov 2026 rule; its doubts are in "Notes" above. The 20 October 1648 letter,
from the contributor's `onate_1648-10-20/TRANSCRIPTION_DOUBTS.md` (image, decode, independent Gemini transcription);
the review compared all eight lines with frame 283 and found no disagreement:

- fe / line end (lines 1-2) - read: fe ri = che-si; checked: image, decode, transcription; 228 and 268; clear Chesi on 286
- g / q (several lines) - read: g = y; checked: image, decode, transcription; K2 forms and *ay*
- 57 (line 2) - read: ja by series; checked: image, decode, transcription; no glossed 57; counted as a hole here
- 70 et (line 2) - read: bien el; checked: image, decode, transcription; et is not er (compare er in line 7); [?vienen] is conjectural
- 4' and r m (line 3 end) - read: struck sign, ar kept; checked: image, decode, transcription; only the 4-like sign is struck
- da 2? ni? 2 (line 4) - read: unresolved; checked: image, decode, transcription; under the fold
- n^4, 2^4 (line 6) - read: raised cancellation signs; checked: image, decode, transcription; compare 227 and 228
- 0 40 (line 6) - read: u, na; checked: image, decode, transcription; 297 uno, oficinas; K2's b and ña kept as alternatives
- 152, 153, 144 (lines 3-4) - read: ocasión, orden, mucho; checked: image, decode, transcription; witness table
- 169 (line 7) - read: unvalued; checked: image, decode, transcription; no glossed occurrence
- V (line 7) - read: b; checked: image, decode, transcription; 230 objecion; ob-li-ga across the line break
- opening and closing 4-like marks and curls (lines 1, 8) - read: boundary marks; checked: image, decode, transcription

## July 1648 re-check (24 Dec 2026)

- *Ve{o} → Veo* (B03/A03): both copies read `de 23` (`ve` + `o`); `de = ve` is in frozen K2 and `23 = o` is attested in ≥9 other words of this letter and in Oñate 4139.
- *{Be}atitud → Veatitud* (B11/A13): Copy A (`A13`) already reads `de r 52 54 12` (*veatitud*), and direct inspection of Copy B (`B11`) shows open cursive `de` rather than closed `do` (compare `du et do` directly above on B10). Every sign is in frozen K2 or multi-word attested (`54 = tu` in *nunciaturas* and K2 50–54 series).
- *so{b}re → sobre* (B01): internal blind reading of Copy B (`B01`, between `ro` and `46`) confirms small cursive `v` (high confidence), matching `V = b` attested in OSUNA,CT.8,D.5 frame 230 (*objecion*) and Oñate 4139 (*obliga*; `onate_1648-10-20/KEY_EVIDENCE.tsv`), with frozen K2 `ro = so` and `46 = re`. Copy A image 2 was not re-examined in this pass, so `A01` is left unchanged in `transcription.txt`.
- Recount of the 24 July 1648 letter: **129 of 133 cipher words (97.0%)** (remaining 4 holes: `‹el›`, `‹A›s`, `[de]`, `‹✗11›`). Combined with Oñate 20 October 1648 (51/56 strict): **180 of 189 (95.2%)**.

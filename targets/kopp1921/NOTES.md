# Kopp ↔ Chicherin radiograms, 1921 (NARA M316 rolls 40–48; catalogue 669)

Status: read in part (2 Jan 2027), for Lutovinov's Nr 417 only: 23 May 1921, 13 of 23 words (56.5%), 10 holes. Kopp's sheet of 16 April 1921 is decoded, not read: 28 of 91 words (30.8%) in our count, 58 of 91 (63.7%) on the contributor's figures. Key state: recovered, one key for both.

Key, transcription of Kopp's sheet, reading and English by prinz / GPT-6.3 Astra ([issue #6194](https://github.com/dbourdeau/cyphersolver/issues/6194), 2 January 2027; [original edition](https://github.com/prinz-ai/historical-ciphers/blob/fd6f7376941da8c37c16b729ce303d33dc287d25/kopp-lutovinov-1921/README.md)). Used here under the MIT licence of this repository with the contributor's permission (issue #6194, 2 January 2027). Daniel Bourdeau's work of November 2026 set the two telegrams apart as one small table and first transcribed them; its attempts on the key all failed and are kept below.

Catalogue 669 stays open for the other messages of the file. Until 2 January 2027 this folder was "attempted, open: no group value recovered for the figure traffic". The letter traffic in the same file is split off per key: `lejava1921`, `voikov1921` (keys recovered, deciphered), `voikov1921b` (decoded, not read), `stomoniakov1921` (unbroken). The Karakhan table is in `karakhan1921`. Two figure messages in a different system (a digit-pair table in a square transposition), Krassin Nr 451 and Lutowinoff Nr 523 on roll 43, were deciphered by Harumi-Matsuba (issue #370, 10 Nov 2026) and split off into `krassin1921`; the four-figure table of Kopp and Nr 417 below is not that system.

The DJIM substitution in `djim1921` was applied to two blocks of this file, the undated Kopp block 2 and no. 91 (15 March 1921). Both are decoded, not read there; the proposals are in `targets/djim1921/`.

## The key (2 January 2027)

One group is one letter. The first pair names one of 12 rows, the second pair a place in that row. The rows are the 28-letter
alphabet А Б В Г Д Е Ж З И К Л М Н О П Р С Т У Ф Х Ц Ч Ш Щ Ы Ю Я (no Й, no Ь), turned so that they begin with the letters
П Е Т Р И В А Н О В И Ч: Petr Ivanovich. `key.tsv` has the table, `apply_key.py` the rule.

- Rank of a pair: one digit beside a zero counts as itself (03 and 30 are both 3). Two digits xy count 9x + y (11 = 10, 31 = 28).
- Example: 9020 1104 1211 8040 = row 9 place 2, row 10 place 4, row 11 place 10, row 8 place 4 = П Е Т Р.
- Second rule, for a group that the first rule cannot place: drop the zeros and take the only split that fits (9100 = 9, 1 = О).
  It gives 16 letters of Kopp's sheet, marked + in `decryption_kopp.txt`. The contributor calls it an inference. We count every
  word that needs it as a hole.

How it was found, by the contributor's account: a search from the ciphertext alone for twelve turned alphabets, scored with Russian
letter statistics. A run on Nr 417 alone gave ПНЫРИВАНОВИЧ, which suggested ПЕТРИВАНОВИЧ; that table then gave Russian on both
telegrams. A later run on Kopp's sheet with no name given found all twelve letters. We did not repeat these searches, and no blind
test is claimed.

## The key on our own transcription

Our three files (`kopp0876_ct.txt`, `kopp0877_ct.txt`, `lutowinoff417_ct.txt`) were made on 2 November 2026, two months before the key reached us.
`apply_key.py` applies the key to them unchanged (`older_transcription.tsv`):

| File | Groups | Letter by the first rule | Same figures as the contributor | Same letter |
|---|---|---|---|---|
| kopp0876_ct.txt | 379 | 360 | 298 | 292 |
| kopp0877_ct.txt | 193 | 186 | 154 | 151 |
| lutowinoff417_ct.txt | 145 | 143 | 145 | 143 |

- Nr 417 is the same text in both, group for group. The contributor started from our transcription of Nr 417; `apply_key.py` has no second copy to compare, so 145 of 145 is not an independent check. So its 13 sure words come from our transcription too.
- On Kopp's sheet our figures agree for 452 of 572 groups (79%) and give the same letter for 443. Long stretches read without any change:
  ВТОРОЕ, ВЕРХ, ТРЕТИИ, ПЕРВОИ, РАИОНЕ, КРАКОВ, ДО ПЕТРОВИЦ, НАЗНАЧЕН, ГАЛЛЕР, ТОГО ВХОДЯТ, ЧАСТИ.
- Nineteen of the 58 words of Kopp's sheet that are sure on the contributor's figures stand letter for letter in our transcription as well.

This supports the key, because these figures were written down before anyone knew it. The contributor worked from them too, so it is not an independent test. It does not confirm every figure of Kopp's sheet: see
"Transcription doubts".

## The count

`words_kopp.tsv` and `words_417.tsv` divide the whole text into words; `python apply_key.py` counts. A word is sure only when the first rule
gives every letter of it; for Kopp's sheet there is one more condition, below. Holes on the text as given: every word with a wrong, lost or repaired letter, every word with a letter from the second rule, the two groups
without a letter at the start of Nr 417, and ПОЧ, whose sense is open. Not counted: stops, dashes and the colon, the seven repeated groups 158-164, and
the words in [ ] that the editor adds and the cipher does not have (в, на, с, "in the area of"). ШТАДИВ, ВОСФРОНТА and other shortened
words count as one word and as sure when all their letters stand.

- On the contributor's figures and with the second rule accepted, Kopp's sheet would have 66 of 91 (72.5%).
- **Why Kopp's sheet counts 28 words and not 58.** On the contributor's figures 58 of 91 words (63.7%) come out of the first rule in full. The contributor names
  80 groups where the sense helped to choose the figures (`context_groups.txt`). Thirty-two of the 58 words have at least one of them, and only two of these 32 stand in our
  older transcription too. The other 30 are holes in our count, because nobody has compared those figures with the image without knowing the text. That leaves 28 of 91
  words (30.8%), under the 40% bar: the sheet is decoded, not read (maintainers' decision, 2 January 2027). Of the 28, nineteen stand in our older transcription; the
  other nine (ЛИТБЕЛ, СОСНОВИЦЫ, ОЛКУШ, ЕТОИ, РАСПОЛОЖЕНЫ, НА, ДИВ, КРОМЕ, УЖЕ) rest on the contributor's figures, with no group where the sense is named.
- **What would raise it:** a second reading of those groups on the NARA image (roll 41, frames 0876 and 0877) by someone who does not see the decryption.
  `words_to_recheck.tsv` lists the 30 words, their groups, and the figures of both transcriptions.
- `counted_kopp.txt` is the text as counted. `reading_kopp.txt` and `translation_kopp.txt` are the contributor's fuller text; they are kept beside it and not counted.
- The review had 61 of 93 and 13 of 23, counted by eye on the contributor's text. The count by script is used here.

## What they say

**Kopp**, in the contributor's text, which is not counted as read, reports Polish troop movements near Upper Silesia: the 13th Division arriving from the eastern front, with its headquarters at Częstochowa;
units there going back to Sosnowiec; the 21st Division with its headquarters at Olkusz; the Mountain Division gathered in Cieszyn Silesia; transports from the
eastern front by way of Kraków; Józef Haller named to a command. The start is lost. **Lutovinov** reports Polish troops gathering near Kraków
in connection with a rising in Eastern Galicia that he links with Petrushevych. Whether these reports were true was not checked. Files:
`reading_kopp.txt`, `reading_417.txt`, `translation_kopp.txt`, `translation_417.txt`.

## Transcription doubts

No image was opened in the review or for this write-up.

- 80 groups of Kopp's sheet (numbers in `kopp_ct.txt`: 008, 014, 018, 019, 021, 026, 029, 031, 065, 077, 079, 080, 087, 092, 106, 115, 121, 134, 137, 141, 143, 146, 149, 157, 164, 171, 182, 185, 190, 201, 214, 217, 224, 230, 239, 242, 243, 245, 254, 260, 261, 270, 302, 319, 322, 339, 340, 341, 348, 349, 360, 396, 402, 403, 412, 415, 416, 417, 427, 430, 437, 440, 456, 461, 469, 481, 482, 491, 497, 498, 511, 518, 521, 541, 555, 559, 560, 565, 571, 579) - read: as in `kopp_ct.txt`; checked: image (contributor), decode; the sense and the shape of the figures were both used. The contributor says that the two cannot be told apart in the record.
- groups 481 and 482 (1328 1208, Ф Р of ФРНТОМ) - read: as given; checked: image (contributor), decode; the contributor calls them particularly tentative. Inside a hole.
- groups 197 (1150), 232 (1318), 300 (8050), 324 (1318) - read: as given; checked: image (contributor), decode; the contributor calls them ambiguous. All stand in words counted as holes. At 300 the figure 7050 would give the Д of Бендзин; that is a suggestion.
- groups 408-409 (9800 1207, Х П) - read: as given; checked: image (contributor), decode; 9400 1201 would give С И, the start of Силезии; a suggestion, not a reading. Hole.
- groups 327, 330, 331 (??25, 1???, ????) - read: lost figures; checked: image (contributor), decode (no letter); two words, holes.
- groups 158-164 - read: the same seven groups as 151 and after, sent twice; checked: image (contributor), decode, transcription (ours has the repeat too); left out of the reading.
- group before 9603 in Nr 417 - read: 7??7, struck and overtyped; checked: image (contributor and ours), decode (no letter); hole. 9603 itself gives no letter. Hole.
- 2055 (group 119 of Nr 417) - read: 2055; checked: image (contributor), decode, transcription (ours is the same); out of range, 2015 would give У. Hole.
- 125 places where the copy of the WWI Cipher Repository (George Lasry) has other figures, or no group - read: as in `kopp_ct.txt`; checked: image (contributor), decode; the list is in the contributor's edition. We did not open the Repository's page.

## Source

Typed copies of radio traffic intercepted at the US High Commission, Constantinople, sent to State by Admiral Mark
L. Bristol. NARA RG 59, Central Decimal File 861.00, microfilm M316 rolls 40–48 (digitised as RG 64 copies); naIds in
`extract_ocr.py`. Covering despatch: 861.00/8575, Bristol No. 153, 20 Apr 1921 (M316-041-0871/0872).

The Russian radio operator's statement in No. 153: the bulk of Kopp–Chicherin traffic is in Russian; messages signed
like "Tchicherin Maerz 16-1921 number ..", and Hilger's and Staehler's, are in German; the Bolsheviks "use old Russian
code books and sometimes apply Captain Murashenko coding method", a numerical key "subtracted or added to the coded
original (double coding)"; Nauen sometimes withholds Kopp's messages. Bristol could not vouch for this.

## Prior work

- No earlier reading of these two telegrams was found by us or, as of 14 December 2026, by the contributor. The WWI Cipher Repository (George Lasry) holds
  both as unidentified messages, by the contributor's account; its copy of Kopp's sheet was used by the contributor for comparison.
- Tiltman, "Experiences 1920-1939" (NSA release, Doc ID 6618711): GC&CS read Moscow-London traffic from 1920.
  Columnar transposition of transliterated Russian, then from about Nov 1920 dinomes (variants by frequency) before
  transposition, dinomes not split; early 1921 a new table with the discriminant DELEGAT, first entry about April 1921;
  keys from George Wither. A footnote notes a similar system on another link with split dinomes. Nothing there on
  Moscow-Berlin.
- HW 12 (GC&CS decrypts) and RG 457 6707N not seen. No published reading of this traffic found by web search
  (2 Nov 2026).

## The corpus

`extract_ocr.py` keeps 625 frames with figure runs from the cached NARA OCR; `segment.py` splits 1,478 runs, 66,640
groups (OCR only, provisional, includes retransmissions and traffic that is not Soviet). The OCR reads the blurred
carbons badly: frames are checked by eye before anything is claimed. Measured so far, on OCR:

- The file holds several unrelated systems. Clear counters 00025, 00050 ... mark every 25 groups in the 5-figure
  traffic. Discriminant words precede the groups (SWET, MISTERIA, PALLADA, FORUM, ANCHAR, SIRIUS, SOLNZE ...).
- `AUSSENAMT WIEN` / Pohl and the Austrian POW mission use groups 0000-19999 with no leading zero.
- `RETRANSMISSION ANGORA` and `Christiania` runs have many repeats: other plain codes.
- `dinome_ic.py`: aligned dinome IC well above 1.0 in many 5-figure runs (RUDII 3.2, SIRIUS 2.8), consistent with the
  dinome systems Tiltman describes, though no table or key is recovered here.
- The Berlin → Moscow 4-figure runs share a clustered first pair (64, 74, 75, 85, 86 ...): `stat5.py`.

## Two small plain systems

Both show literal phrase repeats, so no additive is on them.

1. **Karakhan → Kopp, 29 Apr 1921, Nr 1979/S** (M316-042-0255, `karakhan_ct.txt`, 179 groups read from the image).
   First pair almost always in 4-7 × odd digit; second pair almost always two adjacent digits.
2. **Kopp 16 Apr 1921 and Lutovinov 23 May 1921, Nr 417** (M316-041-0876, 0877, 042-0953; `kopp0876_ct.txt`,
   `kopp0877_ct.txt`, `lutowinoff417_ct.txt`). First pair in 01-09, 10-13, 15, 20, 30 ... 90; second pair in 01-31, 40,
   50 ... 90. 042-0953 is sharp; 0876/0877 are blurred and 3/5/6/8 are uncertain. One partial last line of
   0876 is not transcribed.
   Both were deciphered by prinz / GPT-6.3 Astra (issue #6194): see "The key". The repeats seen here are words that come twice: СВЕДЕНИ[Я] in Nr 417.

## Failed attempts (2 November 2026, before the key)

These are kept as they were. The real system, one letter per group from two coordinates, was among the ideas tried ("each group as one letter"), but
without the order inside the rows there are too many free values for so short a text.

- Two-table consonant + vowel syllabary (`cv_solve.py`, `cv_solve2.py`, `tworun.py`): scores no better than shuffled
  controls (Karakhan -4.93 vs -5.08; Lutovinov -5.42 vs -5.54); no Russian.
- `mi.py`: context is strong inside a group and weak from one group's second pair to the next group's first pair
  (Karakhan z 0.0, family 2 z 2.2), which argues against chained consonant + vowel signs.
- `mono.py`: second-pair stream as monoalphabetic Russian scores -3.69 per character, the same as its shuffled control
  and far from -2.11 for real text.
- `dinome_mono.py`: aligned dinomes of the 5-figure runs annealed to Russian; no text.
- `period_hi.py`, `solve14.py`, `em.py`, `relkey.py`: clustered 4-figure messages as table code + periodic numerical
  key. On Nr 461 (042-1265) period 14 scored z 11.2, but 14 is the typed line length and the even harmonics point to 2.
  Stripping gives 9-15% of groups in the known vocabulary, and no single odd-even difference stands out. An idea that
  14 was twice the length of a discriminant word is withdrawn: the discriminant on that frame is inked out. No key.
- The OCR stream of 042-1265 starts with the date `1921` as if a group; those frames need checking before reuse.

## Clear material in the file

- 041-1069 to 1078: Bristol No. 160, 25 Apr 1921: "confidential copies of what he described to me as code telegrams",
  from the local Russian Political Mission, mostly Lomonosov, Dec 1920 to Jan 1921, one to Kopp. English only, and Bristol
  would not vouch for them. No matching ciphertext seen: the intercepts in the file start in March 1921.
- 043-0936: Bristol No. 336, 1 July 1921: anti-Bolsheviks gave "positive assurance" that they had secured the Bolshevik
  code in Berlin; it never arrived. The American Mission in Berlin got the same promise, also unmet.
- Many messages are in clear, some marked "translated from Russian by P.S." (042-0863, 042-0616, 043-0440, 043-1088):
  context, and possible cribs, not yet tested.

## Crib search

- Lenin, PSS 52 no. 314, written 7 May 1921, "send in cipher to Kopp", 91 words, about 489 letters transliterated; a note
  by Chicherin adds that it goes to Lutovinov in Kopp's absence. Moscow serials run 2006/S (1 May) to 2220/S.
  Nearest Moscow to Berlin messages: Nr 180 to Kopp, 7 May, 2157/S, and Nr 184 to Lutovinov, 8 May, 2188/S, both signed
  Karakhan, SWET, 45 and about 36 groups. Those are short for 91 words in letters, and the SWET groups are flat (position
  IC 1.03). No fit is shown, and without a code book a crib here could not be confirmed.
- DVP IV (istmat.org nodes from about 50521): 22 pages fetched before the site closed connections, then refused WebFetch,
  curl and Chrome from this machine, probably because of that crawl. Search results show mostly notes, plus a radiogram of
  2 April to several missions (node 50549) and a telegram to Brodovsky. Neither text has been read.
- Politburo decision "Predlozhenie t. Koppa", 16 April 1921, same date as frames 041-0876/0877: the notes tie it to goods
  exchange. Text not seen. The decision approves a reply to Kopp, so its date alone does not identify the Berlin to Moscow
  intercept.

## Dating and duplicates (5 Nov 2026)

Checked against the cached NARA OCR of M316 roll 42 after an outside check of the same texts by a correspondent (name
held until credit is agreed; no plaintext from their tests):

- Nr 417 sits on a sheet headed "MAY 26th 1921 / FROM BERLIN TO MOSCOW" with the message line "FUNKSPRUCH Nr 417 VOM
  23 MAI 1921". The sheet date is the intercept date; 23 May is the message date.
- It belongs to Bristol No. 246, Constantinople, 31 May 1921, stamped 861.00/8742 (object 604704182), enclosure "Cipher
  telegrams exchanged between Moscow and Berlin, etc. May 26th-31st inclusive". Roll 42 covers 861.00/8623-8773.
- Our three transcriptions total 717 positions; the small table is the 715 complete groups. Not in them: one partial last
  line of 041-0876 and an overwritten group before 9603 in Nr 417.
- No parallel copy: runs of three groups from each text match only their own frame in rolls 40-48.
- Nr 421 and 427 (23 and 24 May, Berlin to Moscow) are five-digit SWET messages, not four-figure like Nr 417.

## Figure traffic after the letter break

`fig.py`: the small table (715 groups) with each group as one letter, corrected model: real -2.43 to -2.50, shuffled -2.40 to -2.54, and the text collapses into repeated letters. No support. The pair `9030 7010` occurs 7 times; its neighbours vary, and reading it as `zpt` is untested. (2 Jan 2027: it is РА.)

## Different systems

These are different tables, so a later reading of one should split it into its own target (one key, one entry).

## Remaining gaps
- Kopp's sheet: 24 words with a wrong, lost or repaired letter (seven of them also need the second rule), among them the first place name, two names of towns near Sosnowiec and the command given to Haller - blocker: illegible; blurred carbon and copying errors on the only copy known
- Kopp's sheet: 8 words that need the second rule and nothing else, and ПОЧ at the end - blocker: too-short; the rule rests on 16 groups, and ПОЧ stands once
- Kopp's sheet: the lost start, and three or four groups lost between the two frames - blocker: no-key-material; not in the copy
- Kopp's sheet: 30 words with figures chosen with help from the sense (`words_to_recheck.tsv`) - blocker: illegible; the carbon is blurred; a second reading of those groups on the NARA image by someone who does not see the decryption would settle them
- Nr 417: two groups at the start and eight words with a wrong or lost letter - blocker: illegible; errors of sending or typing, the sheet itself is clear
- HW 12 (GC&CS decrypts, April and May 1921) - blocker: needs-physical-access; not online, not seen by us or the contributor
- RG 457 6707N, War Department copies - blocker: needs-physical-access; not digitised

The other figure traffic of catalogue 669 is not part of this key and stays open there.

## Escalation
- [x] siblings: reels 40-48 scanned by OCR; four frames viewed closely; 041-1071 to 1078 are English versions of telegrams, see "Clear material in the file". No further telegram in this key was looked for with the key in hand
- [x] clear-pages: covering despatch 041-0871/0872 read, no decipherment; the other despatches in the catalogue entry not read closely
- [x] known-keys: the key of Nr 451 and Nr 523 and the SOLNZE table of Nr 461 are other systems
- [x] print: Dokumenty vneshnei politiki SSSR IV not fully checked: istmat.org refuses this machine after 27 fast requests; Lenin PSS 52 no. 314 checked; no print of the two telegrams found
- [x] key-rebuild: our annealing, EM and period searches failed; the contributor's search for turned alphabets found the key
- [x] retry: the key was applied to our older transcription; it agrees for 452 of 572 groups of Kopp's sheet; for Nr 417 the contributor kept our 145 groups

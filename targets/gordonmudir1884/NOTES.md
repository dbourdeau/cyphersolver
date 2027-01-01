# Gordon's numeral note to the Mudir of Dongola, 1884 (Durham SAD.250/1/550)

Status: read in part, 20 Dec 2026 (the letter key recovered from the note with a French translation printed in 1884 as crib; the
core key gives 114 of 120 groups and 18 of 24 cipher words; see the section of 20 Dec 2026 at the end)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Statistical test, 24 Dec 2026 (`validation.tsv`, core values only, Mamluk Arabic letter model): **weak**. Reading -2.667 per letter, best
of 200 random keys -3.405, best of 6 fits to shuffled text -2.751; the margin over those fits is 1.8 sd, and a pass needs 3. The note
is short. The key rests on the French translation of 1884, not on this test.

Earlier status, 14 Nov 2026: closed from the evidence (not read; the leads left were physical sources). Everything from here to
the section of 20 Dec 2026 is kept as written on 14 Nov and 3 Dec 2026; where it says the note is not read, or is probably a code,
the later section replaces it.

A single leaf from the siege of Khartoum: an Arabic note from General Gordon to Mustafa Pasha, Mudir of Dongola,
made of two-digit Arabic-Indic numeral groups with a few words and two closing lines in clear Arabic. Nothing is
read. This folder holds the transcription, the statistics and the first test of the Durham key table. Catalogue
entry 2939.

## The document

- **Shelfmark.** Durham University Library, Archives and Special Collections, Sudan Archive, Wingate Papers,
  SAD.250/1/550, with the covering letter SAD.250/1/549 (Elwin Palmer to Grenfell, 15 Nov 1886).
- **Images.** Free on Durham's IIIF server, no login. Manifest
  `https://iiif.durham.ac.uk/manifests/trifle/32150/t2/mq/j7/t2mqj72p714z/manifest` (leaves 549, 549v, 550); leaf 550 is
  2107 x 3264 px. The server returns at most 1024 px a side per request, so the leaf was read in tiles and row strips.
  Images are not kept in the repository.
- **What Palmer says (leaf 549).** The scrap "containing figures signed by Gordon" was found among papers from Dongola;
  Gordon "evidently had a code"; a Dongola employee, Khalil Ibrahim, "has the key". The finding aid says only "a note
  written in code by Gordon".
- **What is on the leaf.** A clear Arabic address line at the top (to His Excellency Mustafa Pasha, Mudir of Dongola);
  about 15 rows of six to eight groups; clear Arabic words between groups in five rows ("as previously written"
  among them); two closing lines of clear Arabic with a few groups in them; a date at the foot whose year digits are
  not clearly legible (1300-1302; day read as 16) and Gordon's signature. Some groups are struck under a bar and
  corrected above it; a few are in a lighter brown ink.

## Prior work

Nothing found. DECODE, Tomokiyo and Lasry have nothing on Gordon or Khartoum. Hake's edition of the Khartoum journals
(Appendix U) prints Gordon's plain-Arabic notes to the Mudir of 8 Aug and 28 Sep 1884 and says the Mahdi seized a
cipher to the Mudir dated 22 Sep 1884 without printing it; this leaf is probably not that item (it was found at Dongola).
See `research/sweep_2026-11-14_africa_north_east_literature/` and `research/vetting_2026-11-14_*`.

## Transcription (`transcription.txt`)

119 groups, 26 distinct values, read from the images on 14 Nov 2026 (`docs/_check_profile.py --measure`). Reading
order is right to left, as for the Arabic; each group is two numerals written left to right.

Glyph classes in this hand: tall stroke 1; hook 2; two-prong 3; epsilon-shaped 4; ring 5; six-shape 6; V 7; caret 8;
9-shape 9. Zero does not occur. **Uncertain pairs:** the two-prong and epsilon glyphs (3 and 4) and the hook and
six-shape (2 and 6) are the easiest to confuse; every reading is a best reading, not a checked one. A second reader
should check the groups before anyone relies on single values.

Corrected groups (struck value, then what stands above the bar), entered in `transcription.txt` as the final value:
92 to 62 in rows 1, 3, 6 and 8 (once more bare 92 stands in row 5 and bare 62 in rows 5 and 7); 99 to 64 to 54 in the
cell between rows 3 and 4 (entered as row 4's fifth group, leaving row 3 with seven groups). Lighter-ink groups: 35 in
row 1 (first digit uncertain, 35 or 45), 69 in row 4, 38 in row 10, 39 in row 12.

## What the statistics show

`python analysis.py` prints them.

- 119 groups over 26 distinct values; coincidence index 0.065 against 0.036 for 28 equally likely symbols, so the
  values repeat the way letters of a text do, not like unique codes.
- The values are structured: the first digit is 1, 2, 3, 5, 6, 7 or 8 in 116 of 119 groups (3 alone in 44), the second
  digit 2, 4, 5, 7, 8 or 9 in 116 of 119; 20 of the 26 distinct values (113 of the 119 groups) lie inside the 7 x 6 grid
  those digits make (42 cells). That points to a table with row and column labels, not 100 arbitrary codes; the six
  values outside the grid (36, 47, 49, 63, 86, 92, each read once or twice) are the likeliest transcription errors.
- Most frequent: 38 (20), 27 (12), 82 (10), 34 (8), 74 (7), 14 (7), 39 (7), 62 (6), 57 (5), 84 (5).
- The same short runs return across rows (for example 27 74 27, 14 39 82), which a codebook for words would also show.

## The test of the Durham key table (SAD.250/1/81)

Leaf 81 (also in the Wingate Papers, `https://n2t.durham.ac.uk/ark:/32150/t1m6969z078q.html`) is a pencil table:
Latin letters against two-digit numbers in several columns headed with officers' names (Wolseley, Kitchener, Nubar,
Hunter among them) and, on the right, two Arabic-alphabet columns, each a column of letters followed by a column of
two-digit numbers (N1 beside the rightmost letters, N2 at the left edge). Both were read at 1.5x from native-resolution
crops on 14 Nov 2026 into `table_key.tsv`: 27 of the 28 letters (sin not read), each reading marked H, M or L
(most are L for N1: the numbers are small, in grey pencil, with small letters written under some cells and several
numbers that look alike under the 3/4 and 2/6 glyph confusions). `python analysis.py` runs everything below.

- **N2 does not read the note.** In all four variants (as read, digits reversed, each with and without 3=4 and 2=6)
  random reassignment of the same letters scores as well or better in 65 to 88 percent of 4000 draws. The most
  frequent group, 38 (17 percent of the note), is dhal in N2, and alif is 56, which never occurs (nor 65). N2 does
  share part of the note's digit pattern (78 percent of its values lie in the grid the note keeps to, against 52
  percent by chance and 95 percent for the note), so it may be a keying of the same family, not the same key.
- **N1 does not read it either, with one marginal hint.** As read, 41 percent of the note's groups map and only 2.5
  percent of random reassignments of the same letters score as well (38 maps to shin, kaf or lam, 74 to mim or ha, 35
  to alif); that is one of eight variants (about 0.2 after correcting for them), disappears when 3=4 and 2=6 are
  allowed (18 percent), and rests on low-confidence readings. The note's next most frequent values, 27, 82 and 34,
  are not in N1 at all, and N1's own digit pattern (44 percent inside the grid) looks like chance.
- **The Latin-letter columns were not tested** against the Arabic note (wrong script); an earlier look at the third
  column (26 numbers) found 5 values in common and a different second-digit spread.
- **Verdict.** The table, as read, does not decipher the note. It does show the family: pairs of digits from 1-9 for
  letters, one keying per correspondent. The note is probably another keying (Gordon's own, or the one Khalil Ibrahim
  held) that the table does not record.

## The crib attack (14 Nov 2026)

`crib_attack.py` and `crib_drag.py`; plaintext model: a letter trigram trained on the first 85 percent of the
`ar-wikipedia-sample` corpus (modern prose, held-out 15 percent used for controls). All results are from the
transcription as it stands (119 groups; the uncertain 3/4 and 2/6 readings are not corrected for).

- **Frequency profile.** Sorted by frequency the note's 26 values track Arabic letters closely (top four 16.8, 10.1,
  8.4, 6.7 percent against alif, lam, ya, mim 17.6, 11.1, 8.9, 6.8; correlation 0.995). That proves little: any skewed
  profile correlates that well. "38 27" (alif-lam if 38 and 27 are those letters) occurs twice, as often as independence
  predicts.
- **Key-free structure test.** Against 3000 shuffles of the note the repeated bigrams (31 against 22) and repeated trigrams
  (7 against 1.7) are 3.2 and 4.0 standard deviations high, so the order of the groups is not random: it repeats like
  language or a code. Against 3000 real 119-letter Arabic slices the note is ordinary on repeats (z about -1) but has
  no dominant bigram (its commonest occurs 4 times, real Arabic about 9, z -2.2) and uses more distinct symbols (26
  against 22, z +2.2; transcription errors would add symbols).
- **Substitution attack with controls** (annealing, 10 restarts x 20,000 steps, 20 controls each). Best score -311 for the
  note, against -334 to -317 for shuffled notes and -308 to -253 for held-out Arabic slices enciphered with random keys:
  better than every shuffle, worse than every real control. The best decode is not Arabic (a few short words that the
  corpus favours, such as مصر, appear by chance). Splicing the clear words in as known plaintext does not improve it.
- **Repeats inside the note** (possible repeated words): 27 59 38 34 (rows 9 and 15), 75 27 74 39 (rows 9/10 and 14/15),
  27 74 39 (three times), 74 27 38 (twice), and 38 75 34 (end of row 10 and start of the closing groups, followed by 14
  and by 49 respectively: a stem with different endings).
- **Crib dragging** on the four closing groups 38 75 34 49, which follow the clear words "did not give them":
  each of the 156 commonest four-letter Arabic words (four distinct letters, frequency 20 or more) was forced onto
  them and the rest optimised, against 156 random four-letter strings through the same procedure. Real cribs average
  -354.1, random -354.9; 12 of 156 real cribs beat the random 95th percentile where about 8 are expected, and the best
  (اصبح, يوسف, ابرز) leave the rest of the decode unreadable. No crib stands out.

**Reading of the results.** The note's order has real structure, so it is not noise, but it does not behave like a
letter-for-letter substitution of running Arabic prose: no dominant article bigram, an inflated symbol count, and an
attack that cannot get above the middle of the null-to-real range. Together with the clear words (men, a payment "to
each") the likelier reading is a code or a mixed system in which the groups carry names, titles, ranks or sums, with
repeated units (27 59 38 34, 27 74 39, 38 75 34) as the repeated words. A letter-substitution attack needs a longer text
or a trusted crib; neither exists here.

## Step 2: other Arabic-numeral material (14 Nov 2026)

Aim: find the repeated units (27 59 38 34, 27 74 39, 38 75 34) in other numeral text of the same milieu, or the earlier
letter the note cites. `survey_durham.py` reproduces the survey.

- **Digitised Durham units scanned leaf by leaf (278 leaves):** SAD.250/1/1-58 (Oct 1884), 59-96 (Nov-Dec 1884, with
  the table at 81), 97-133 (Jan-Feb 1885) and 528-606 (1886-87, with the note). The only leaf of numeral groups is
  SAD.250/1/550 itself. The rest are English letters and orders, maps, returns, Arabic letters (SAD.250/1/31, 39, 102,
  104-106: plain Arabic, among them Gordon's of 21 Oct 1884 to Muhammad Khashm al-Mus), and the table 81/81v.
  Other leaves with figures (125, 133) are supply returns and a memo.
- **Not digitised, so not reachable from here:** TNA PRO 30/57/4/75-109 (Kitchener's telegrams in Arabic script, and
  4/77-78 "please use Arabic cipher", 24-25 Aug 1884; Kew), Durham SAD.101/15/1-25 (the pouch of fragments "with
  handwritten Arabic words and numerals" found on the Khalifa, 1899), the Hicks Pasha registers (SAD.866, SAD.600), the
  Arab Bureau files with coded Arabic messages of 1916 (SAD.138/10, SAD.141/3; Durham reading room).
- **Digitised but not scanned:** the Khalifa's papers SAD.101/12 (letters, lists and returns of 1898-99; numerals in
  lists, not expected to be a cipher) and the later Wingate series (1894 on), too late to hold the earlier letter.
- **The earlier letter the note cites** ("as previously written") was not found: nothing in 250/1 from Oct-Nov 1884 is a
  Gordon numeral text, and the four "Arabic cipher letters" Gordon sent by Kitchener's messenger in Nov 1884
  (Hansard 14 Nov 1884) are not in the digitised units.
- **Result.** No second numeral text online to compare with; the repeated units could not be tested against a
  codebook. The leads left are physical: Kew (PRO 30/57/4) and the Durham reading room.

## 14 Nov 2026: remaining gaps (replaced on 20 Dec 2026 by the list at the end; kept as written)

- No key: Khalil Ibrahim's key is not known to survive, and the table does not list a column that reads the note.
  Blocker: no-key-material.
- A human Arabic reader for `clear_words.md` (the clear lines were read by the model, the last words of both closing
  lines and the signature block not at all) and a second reader for the groups. Blocker: not-attempted.
- The table readings are low-confidence (N1 mostly L, sin missing). A colour or raking-light image of SAD.250/1/81 would
  settle the grey pencil. Blocker: illegible.
- The year digits at the foot of the leaf (1300-1302). Blocker: illegible.

## 14 Nov 2026: escalation (replaced on 20 Dec 2026 by the checklist at the end; kept as written)

Done (14 Nov 2026): images read at native size; DECODE, Tomokiyo, Lasry and Hake searched; transcription, statistics,
both Arabic columns of the table read and tested against Arabic letter frequencies (corpus
`ar-wikipedia-sample` in `lang/sources.json`); the clear Arabic read (`clear_words.md`).

Next, in order:

1. (Done online, negative.) Look for the earlier letter and for the repeated units in the digitised Durham units.
   Left: TNA PRO 30/57/4/75-109 at Kew (Kitchener's Arabic-script telegrams, "please use Arabic cipher"), Durham
   SAD.101/15 (the Khalifa's pouch of Arabic words and numerals) and SAD.866/SAD.600 (Hicks Pasha registers), which
   need a visit or an order for images; a shared codebook would show the same units there.
2. Find the four "Arabic cipher letters" of Nov 1884 and any decode of Gordon's: ask Durham and TNA.
3. Have a human Arabic reader check `clear_words.md` and the groups; correct the 3/4 and 2/6 readings and rerun
   `python crib_attack.py` (about 2 minutes).
4. Ask Durham whether the Sudan Archive holds Khalil Ibrahim's key or a decode (reading room), and for a better image
   of SAD.250/1/81.

## 3 Dec 2026, four additions from Brice Dudout (issue #1215 note 10; his report from the Durham image and printed sources, not checked here)

These do not reopen the closed target; nothing above is changed.

1. **Probable date: 16 Muharram 1302 = 4/5 Nov 1884.** The foot of the sheet reads "١٦ م" under a year he reads ١٣٠٢ (1301 excluded: Gordon was not yet at Khartoum). The steamer *Bordeen* left Khartoum with the mail at dawn on 5 Nov 1884 (Gordon's journal), so the note probably went with it. Compare the "year digits 1300-1302" gap above.
2. **Address:** "لسعادة مصطفى باشا ياور مدير دنقلة", i.e. Mustafa Pasha *Yawar*, mudir of Dongola; the transcription here has the address without "ياور".
3. **"بختم غوردون"** ("under Gordon's seal"), in lighter ink on the left, is a scribe's formula, so the sheet is a **copy**: copying errors in the groups are possible.
4. **Contemporary break.** Slatin's letter to Gordon (Hake, *The Journals of Major-Gen. C. G. Gordon at Kartoum*, App. R, p. 520) says Gordon's scribe wrote a dispatch "half Arabic and half cipher" so badly that they could decipher it; the Mahdi (App. U, p. 528) lists among the seized papers "the cipher dated Sept. 22, 1884, sent to Mustafa Jawer, Mudir of Dongola" (on the rank of Liwa). On that report the mixed system was broken at the time, which suggests a weak system, and "كما سبق التحرير" may point to the 22 Sept letter, which makes "لواء" a crib to test. The Prior work section above says this leaf is probably not the 22 Sept item; both statements stand: the leaf may be a later or a copy of a different letter.

He also reads, in the closing lines, "حال حضورهم لنا" ("on their arrival with us"). Not tested against the groups.

## 20 Dec 2026: the letter key, from the note and a translation printed in 1884

Work of fauxnatty: the printed translation was found with OpenAI Codex; the key, the reading and the replay were made
with Anthropic Claude. Model work throughout; no Arabic reader has checked the reading or the clear words. Files:
`key.tsv`, `decryption.txt`, `reading.md`, `contemporary_fr.md`, `key_replay.py`; `transcription.txt` and
`clear_words.md` are updated.

### The printed translation

*Le Bosphore Égyptien* (Cairo), no. 923, 20 Nov 1884, p. 1 (foot of column 2, head of column 3), reprints from the
official *Moniteur Égyptien* the French translation of a telegram of the Mudir of Dongola dated 15 Nov 1884: two
messengers sent to Gordon had come back, and "quatre dépêches chiffrées identiques en date du 16 Moharrem 1302
(4 novembre 1884)", addressed by Gordon to "Moustapha Yawer pacha", had been passed on from the station of Debbeh.
Their text follows in French (`contemporary_fr.md`, transcribed from the page image; scan at
`https://pfe.cealex.org/diffusion/PFEWeb/pfe_018/PFE_018_355_w.pdf`). So the dispatch was deciphered at Dongola at the
time, and a translation of that decipherment was in print within sixteen days. The Arabic decipherment and the key
are not printed there. The *Moniteur Égyptien* issue itself was not seen.

This fits what was already here: the foot of the leaf has ١٦ م (Brice Dudout's date, 3 Dec 2026, now confirmed), the
address has ياور, and Hansard (14 Nov 1884) has Kitchener's messenger reaching Debbeh with "four Arabic cipher
letters". Leaf 550 is one of the four, or a copy of one (بختم غوردون). A web search on 20 Dec 2026 for an English
version of the text (Hansard, Hake's edition, the catalogue of TNA PRO 30/57/4) found none.

### The transcription: one cell re-read

The stack between rows 3 and 4 was entered on 14 Nov as one cell, 99 to 64 to 54, in row 4. On the native crop it is
two groups: 54 stands on row 3's line, in the gap row 3 otherwise has in its fifth place; under it 69 is written
above a bar, and 99 under the bar stands on row 4's line. Row 3 is 62 27 59 85 54 82 57 34 and row 4 is
14 57 14 38 69 69: 120 groups, 26 distinct values. Nothing else in `transcription.txt` changed.

### How the key came out

The system is a letter-for-letter substitution, one two-digit value for each Arabic letter, with one value (89) for
the ligature lam-alif. No word division in the cipher; the clear Arabic words stand where they fall in the sentence.

1. The four closing groups 38 75 34 49 follow the clear لم يعطهم ("he did not give them") where the French has
   "n'ont pas reçu de salaire": ا ج ر ه, اجره ("a wage"). The same 38 75 34 stands in rows 10 and 11 followed by 14 39 82.
2. Row 1 and the start of row 2 against "Khartoum est en bon état": 38 63 32 34 35 62 82 | 57 32 74 34 = الخرطوم بخير,
   with 38 = ا and 34 = ر already fixed by step 1.
3. Those letters carry the rest. Rows 3 to 5 give برتبت اللوا before the clear كما سبق التحرير ("comme Liwa ainsi que
   je vous l'ai écrit précédemment"; "liwa" is the crib Brice Dudout proposed on 3 Dec 2026). Rows 8 and 9 give
   تنين انفار after a group that stands once ("deux messagers"), rows 9 to 11 جنيه باقي اجرتهم, rows 11 and 12 منهم خمسه ("5 pour chacun"), rows 13 to 15
   اعطيناهم تمانيه جنيه ("je leur ai également donné huit Livres").
4. 89 has to be two letters: 92 89 14 28 35 84 62 38 is ولا تقطعوا only if 89 is لا, and the same value then gives
   الاخبار (row 6) and الانفار (row 15).

The key is in `key.tsv`: 20 values that the reading uses in more than one word or that have no rival (the "core"), and
6 values that stand once each (below). On the digit grid the letters follow neither the hijāʾī nor the abjad order
(`python3 key_replay.py` prints the grid), so the cells the note does not use cannot be filled by rule.

### The reading

`reading.md` (Arabic, English, row by row). In short: Khartoum is well; consider yourselves at the rank of Liwa, as
previously written; do not cut off the news from us; give the two men ten pounds, the rest of their wage, five each;
we gave them eight pounds here; since they told us they were given no wage on coming to us, each is to have fifteen
pounds, including the ten already mentioned. The spelling is colloquial and chancery by turns: تمانيه for ثمانية,
اتنين for اثنين, open ta in برتبت, no hamza.

Count by the strict rule: 24 words are in cipher, 18 are given whole by the core key, 6 carry one letter from a group
that stands once: 0.75, so "read in part". By groups the core key gives 114 of 120. The sense of every sentence is
the one the 1884 translation gives.

### Six groups that stand once

63 (row 1), 92 (row 5), 47 (row 7), 86 (row 8), 36 (row 13) and 49 (closing line) each stand once, and each is one
digit away from the usual value of the letter the sentence wants there (69 lam, 62 waw, 27 nun, 89 lam-alif, 38 alif,
39 ha). On the native crops they are written as transcribed, so they are not misreadings here. They are either slips
of the copyist (the sheet is a copy, and he corrected 92 to 62 four times elsewhere) or second values of the key; one
occurrence each cannot settle it. They are left as written in `transcription.txt`, not applied in `decryption.txt`,
and marked `[x]` in `reading.md`. 54 (kaf, in نفسكم) also stands once, but it is the only value met for its letter.

### Checks (`python3 key_replay.py`)

- Replay: `decryption.txt` is rebuilt from `key.tsv` and `transcription.txt` with 0 differing lines, and the cipher
  words of `reading.md` match the key output letter for letter with 0 mismatches; the six bracketed letters stand
  exactly where the six single values are.
- Words the key was not fitted on: خمسه and تمانيه come out where the French has 5 and 8; جنيه, انفار and اجر repeat.
  Reassigning the same 20 letters to the same 20 values at random finds at most 3 of those words in 20,000 draws; the
  key finds 8.
- Shuffled order: fitting the same reading to the groups in shuffled order, one letter per value, explains at most
  0.417 of them in 20,000 shuffles (median 0.333). For the real order the figure is 1.000 by construction: it is the
  replay, not a second test.
- No held-out passage was frozen before the key was made, so there is no pre-registered test. The outside evidence is
  the printed translation.

### The Durham table again

The recovered key is not on SAD.250/1/81: of the 19 letters in both, column N1 agrees on none and N2 on two (kaf 54
and ha 39, both low-confidence readings of the table). The 14 Nov verdict stands: same family of two-digit letter
keys, a different keying.

### 24 Dec 2026: the Durham table re-read, and compared once more

Work of Brice Dudout with Anthropic Claude. Both Arabic columns of SAD.250/1/81 were read again from a larger colour view
of the leaf (about 0.48 of the original scale; Durham University Library, CC BY-NC-ND 4.0, so no image or crop is kept
here: `https://n2t.durham.ac.uk/ark:/32150/t1m6969z078q.html`). Two blind model copyists worked apart, without the key,
the note or the earlier reading. No person has checked the readings.

- **`table_key.tsv` is replaced.** The copyists agree on 56 of the 58 cells from alif to ya and on all six cells below ya.
  A value is entered only where both agree, with the lower of their two confidences. Against the reading of 14 Nov 2026,
  10 cells of N1 and 3 of N2 change.
  N1: zay 94 to 92, shin 38 to 58, dad 53 to 55, ta2 94 to 49, fa 36 to 62, qaf 33 to 24, lam 38 to 17, mim 74 to 72,
  nun 47 to 37, ya 42 to 25. N2: ba 35 to 45, ha2 39 to 49, ya 24 to 35.
- **New rows.** The sin line is legible (N1 28, N2 65); lam-alif stands between waw and ya (36, 22); three more lines follow ya,
  letters with three dots read as چ, پ and ڤ (`jim3`, `ba3`, `fa3`).
- **Left empty.** N2 of sad (35 or 95) and of dad (19 or 14), on the worn fold, where the copyists differ.
- **Still doubtful.** N1 has 28 for both ha and sin, which a usable key would not have: one of them (sin, the first digit is
  rubbed) is probably misread. N1 of sad is low.
- **One test, its rule hashed before the copyists read.** Pass mark: a column gives the letter of `key.tsv` (core) for at least 60 of
  the 120 groups, with p below 0.005 against 20,000 shuffles of its own values. N1 gives 0 of 120 (p 1.0), N2 gives 1 of 120
  (kaf 54; p 0.34; shuffles reach 11 at the 95th percentile). Of the 20 core signs N1 shares none, N2 one. No variant was tried.
  The session that wrote the rule had seen the key and part of the table; only the copyists were blind.
- **Verdict unchanged, on a firmer reading:** the table is not the key of this note. The grid shares and frequency scores
  in "The test of the Durham key table" above belong to the old reading (git history) and were not recomputed.

### What the 14 Nov 2026 analysis got wrong, and why

It concluded that the note "does not behave like a letter-for-letter substitution of running Arabic prose" and was
more likely a code for names or sums. It is a letter substitution. Three things misled the attack: the article and
most connectives are in the clear words or inside the lam-alif sign, so lam is rare (3 of 120) and there is no ال
bigram to find; lam-alif is one sign, which a one-letter-per-value model cannot place; and 120 groups of colloquial
chancery Arabic are far from the modern-prose trigram model used. The readings of three clear words (عتق, وفر,
وجلسان) were also wrong (`clear_words.md`).

## Transcription doubts

Checked on 20 Dec 2026 against native-resolution crops of the Durham IIIF image with no overlay, and against the
decode. No second transcription exists: the other three copies of the dispatch are not found.

- stack 54 / 69 over a barred 99 (rows 3 and 4, fifth place) - read: 54 on row 3, 69 on row 4; checked: image, decode; 54 stands on row 3's line and fills its gap, 69 above the bar replaces the 99 on row 4's line; the decode has نفسكم and اللوا.
- 63 (row 1, second group) - read: 63; checked: image, decode; the second digit is a chevron with a spur, not the looped 9 of the two 69s in row 4; the decode wants lam, so the group stays 63 and its letter is marked in the reading.
- 92 (row 5, first group after the clear words) - read: 92; checked: image, decode; a clear 9 and hook with no correction above it, unlike the four corrected cells; the decode wants waw (62).
- 47 (row 7, fourth group) - read: 47; checked: image, decode; a clear epsilon 4 and V; the decode wants nun (27).
- 86 (row 8, fourth group) - read: 86; checked: image, decode; caret and a 6-shape (hook and stem), without the loop of the 9 in 89; the decode wants lam-alif (89).
- 36 (row 13, first group) - read: 36; checked: image, decode; two-prong and 6-shape, not the caret of 38; the decode wants alif (38).
- 49 (closing line, fourth group) - read: 49; checked: image, decode; a clear epsilon 4, unlike the two-prong of 39 in rows 10 to 15; the decode wants ha (39).
- 35 in lighter ink (row 1, fifth group) - read: 35; checked: image, decode; the first digit is malformed and could be taken for 4; the decode has ط in الخرطوم, and 35 is ط in rows 6, 8 and 13.
- the 3/4 and 2/6 pairs in the other groups (all rows) - read: as in transcription.txt; checked: image, decode; every row was looked at again on strips at half scale and the cells above at native scale; each of the other 113 groups gives a letter that builds a word, so a wrong 3/4 or 2/6 would show as a broken word, and none does.

## Remaining gaps

- the six groups that stand once, 63 92 47 86 36 49, one letter each in الخرطوم, ولا, منا, لاتنين, اعطيناهم, اجره - blocker: too-short; each occurs once in 120 groups, so the note cannot show whether it is a copyist's slip or a second value of the key; another copy of the dispatch would.
- the letters the note does not use (ث ح ذ ز ش ص ض ظ غ and any separate hamza or ta marbuta sign) have no value - blocker: too-short; the grid is not in alphabetical order, so they cannot be placed by rule.
- the other three of the four identical dispatches, the earlier cipher letter this one cites, and Khalil Ibrahim's key - blocker: needs-physical-access; none is in the digitised Durham units (survey of 14 Nov 2026); TNA PRO 30/57/4 and the Durham reading room are the places to look.
- the signs after ذكرها at the end of the last line and the words beside معلوم at the foot (clear writing, not cipher) - blocker: illegible; not made out at native resolution by the model; an Arabic reader may read them from the same image.

Also owed, and not a gap in the text: an Arabic reader's check of `reading.md` and `clear_words.md`, and a look at
the issue of the *Moniteur Égyptien* that the *Bosphore* reprints.

## Escalation

- [x] siblings: the digitised Durham units around the leaf were surveyed on 14 Nov 2026 (278 leaves, no other numeral leaf); the three sister copies of this dispatch are not among them.
- [x] clear-pages: the covering letter SAD.250/1/549 and the clear lines of the leaf were read; neither is a decipherment (Palmer only says Khalil Ibrahim "has the key").
- [x] known-keys: both Arabic columns of SAD.250/1/81 were tested on 14 Nov 2026 and compared with the recovered key on 20 Dec 2026, and again on 24 Dec 2026 after a better reading of the table; not this key.
- [x] print: Le Bosphore Égyptien of 20 Nov 1884 has the dispatch in French (used here); Hake's edition, DECODE, Tomokiyo and Lasry were searched on 14 Nov 2026 and a web search on 20 Dec 2026 (Hansard, Hake, the TNA catalogue) found no other text of it.
- [x] key-rebuild: the key was rebuilt from the cribs and carried through all 120 groups; the six single values and the unused letters cannot be extended from this text.
- [x] retry: every group was decoded again with the finished key and each single value looked at on the image; the six stay marked.

## Independent verification (29 December 2026)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity), starting from fresh Durham IIIF downloads of SAD.250/1/549 and SAD.250/1/550 (`manifest` `t2mqj72p714z`, native-resolution 2107 x 3264 region crops and 1:1 tiles for rows 1-16 and the margins) before inspecting `transcription.txt` or `key_replay.py`:

- **Covering letter (`SAD.250/1/549`).** Independently confirmed Elwin Palmer's letter to Grenfell (endorsed in blue pencil `Returned 15/11/86`, plus the `16/11/86` left-hand return note) reporting the Dongola scrap of Arabic figures signed by Gordon and naming `Kalil Ibrahim` as holding the key.
- **Blind transcription & native-crop reconciliation (`SAD.250/1/550`).** An initial pass on the 1024 px full view captured all 16 rows and 120 groups, including all clear Arabic insertions (`كما سبق التحرير`, `عشره`, `كل`, `ومن`, `وحيث ان`, closing lines, `١٦ م`, and lighter-ink `بختم غوردون`), while illustrating the known `3`/`4` hand confusion on the lower-resolution view. Re-examining all 120 groups on native-resolution IIIF strips and margin tiles resolves every two-prong `٣` (`3`) versus epsilon `٤` (`4`) cleanly and confirms `transcription.txt` 120/120:
  - **Row 3/4 stack (`54` / `69` over barred `99`).** Confirmed at 1:1 scale that `٥٤` (`54`) sits on row 3's baseline between `85` and `82`, while `٦٩` (`69`, lighter brown ink) sits directly above the cancellation bar over `٩٩` (`99`) on row 4's baseline (20 Dec 2026 split from 119 to 120 groups confirmed).
  - **All four `92` -> `62` corrections** (rows 1, 3, 6, 8) and the lighter-ink groups (`35` row 1, `69` row 4, `38` row 10, `39` row 12) are confirmed as recorded.
  - **Six singletons (`63`, `92`, `47`, `86`, `36`, `49`).** Five are unambiguously written as transcribed on 1:1 crops: uncorrected `٩٢` (`92`, row 5), epsilon `٤٧` (`47`, row 7), caret + open hook-stem `٨٦` (`86`, row 8), two-prong + angular hook-stem `٣٦` (`36`, row 13), and epsilon `٤٩` (`49`, row 16). On row 1 group 2 (`63`), the 1:1 tile shows a thick ink-filled chevron/wedge with a slight upper-right spur — unlike the curved `٣` (`3`) in adjacent `38`/`32`/`34` yet lacking the open loop of `٩` (`9`) in row 4's `69` (possibly a blotted `9` or a copyist slip); keeping it transcribed as `63` and bracketed `[ل]` in `reading.md` remains the right conservative choice.
- **Replay reproduction (`python -B key_replay.py`).** Reproduced cleanly with 0 differing lines in `decryption.txt`, 0 mismatches across 123 letters/bracketed letters in `reading.md` (114/120 core groups, 18/24 whole cipher words = 0.75, 6 singletons bracketed), 8 held-out word hits vs max 3 in 20,000 random key permutations, and 0/20,000 shuffled-order fits reaching 1.000 (median 0.333, max 0.417). Existing transcription, key, and reading files are left untouched.


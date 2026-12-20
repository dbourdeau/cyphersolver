**Status: read in part — 41 of 63 cipher words (65.1%) read, strict count by words (`python measure_words.py`), 20 Dec 2026**
(was "246 of 275 cipher tokens (89.5%) inside words read as sense", `measure_sense.py`, 5 Oct 2026: a token count, kept
beside the word count; it does not decide the class). First reading of the letter; key rebuilt here (`key.json`, 73 values after later additions such as 12 = p) from context cribs. It reads: Banér
means "nach der Oberpfaltz und gegen die [442]" to march; the enemy will gather against him "und etwa auch die in
Schlesien agirende [361] dazu ziehen"; Stålhandske is to "gute acht geben" and, when the enemy moves, follow "mit
einer guten Fürsichtigkeit"; report "durch Espionen"; and tell Banér "wohin er seine Marche zu richten". Open: the
second courier's name (S2), one corrupt stretch in S5 (both confirmed on the manuscript: the copy is corrupt), and all
14 code words (no key). Reading of record: `reading.md`.

22 Oct 2026, reading audit (George Lasry's test: can sentences be built and translated?): graded C, overturned on
re-reading. The cipher runs are inserted in clear German sentences, and with the clear context each sentence can be
built: S1, S3, S4, S7 read whole, S5 and S6 mostly; open are the courier's name (S2), the corrupt stretch in S5 and
the code words. Kept read in part (reviewed B). Still to do: a full English translation of the letter with the runs
in place, not only the sense paragraph in `reading.md`.

Catalogue: "Intercepted letter, Banér to Stålhandske" (new-solves sweep, 22 Sept 2026). Session 2026-09-22.

## Source

- Klaus Schmeh, "An unsolved encrypted letter from the 17th century", Cipherbrain, 2 June 2019
  (https://scienceblogs.de/klausis-krypto-kolumne/2019/06/02/an-unsolved-encrypted-letter-from-the-17th-century/).
  Two page images (617 x 935 and 655 x 901 px, plus a crop of the top of p. 2), sent by Philip Neal via Tony Gaffney,
  and Neal's transcription of the whole letter. Caption: "Copia litterarum interceptarum Generalis Baners Hoff in
  Silesia 29 Decembr. 1640 [568 239r, 568 239v, see also 239r, 239v]".
- "568 239r" is Archivio della Pontificia Università Gregoriana (APUG) 568 f. 239r, the last volume of Athanasius
  Kircher's correspondence (APUG 555-568). The copy of an intercepted Swedish letter was evidently sent to Kircher.
  The Museo Galileo image database of the Kircher correspondence (archimede.imss.fi.it/kircher) needs a registered
  login; not reached here. EMLO has no record of the item.
- Heading: "Copia Intercipirtes Schreibens General Baners an General Major Stallhausen" (= Torsten Stålhandske,
  commanding the Swedish forces in Silesia). Dated "Hoff den 29 Decem. A. 1640", signed "B".
- Comments on the post: Stålhandske identified (Thomas; Krajcovic); Richard SantaColoma tried Selenus 1624 (fail);
  Neal tried and failed, noting that "464 18 16 772" looks like two words round a two-letter word, and that Banér
  was about to march on Regensburg.

## The cipher

German letter in clear with seven enciphered passages (S1-S7 in `ct_neal.txt`, from Neal's transcription): 274
two-digit numbers (74 distinct, 2-98) and 14 three-digit numbers (361, 442, 464, 508, 513, 568, 766, 767, 770, 772,
773, 775, 778, 783). The two-digit numbers behave as a homophonic letter alphabet (no long repeats, flat profile);
the three-digit numbers are nomenclator words or names (508 and 568 are the two routes the duplicate of Banér's
letter of the 16th went by; 442 is what Banér means to march on, "... 442 loszugehen").

## Work log

- Transcription: Neal's, checked against the blog images where legible (the images are too small to verify every
  figure; "9?" in S7 is unreadable).
- Unseeded homophonic annealing (`solve.py`, de-1500s 5-gram): overfits to "en/ne/sie" strings. Not a solution.
- Crib "auf den 442": gives "d u e" elsewhere; dropped.
- Keys on DECODE (Riksarkivet, Chifferklaver låda II, R4103-R4329, 100+ records) scanned via the archivists' cover
  labels. Banér keys found and tested, none fits:
  - R4122 "Ciphera cum Dno Gustavo Horn, Dn. Johanne et Carolo Bannerio" (a = 76, 33, 34; early 1630s).
  - R4123 "J. Banér" code in use from late 1634 (a = 10, 41, 55, 83; words 106-862), same as R4325's "Generalis
    Campi Marschalli Johan Banneris Cyffer".
  - R4325 (1640, Kansliet) third alphabet (a = 5, 29, 55, 102) and fourth (a = 24, 54, 78, 102, 122).
  - R4266 (1640, Ekehielm; a = 20, 76, 44).
  Each tried as is and with value offsets -30..+30: all score as gibberish (about -6 nats/char).
- Cribs from context: S6 follows "mich aber von zeit zu zeit" and starts 40 16 23 28 29 = "durch"; "28 29" occurs
  seven times (ch). S7 has 26 18 23 28 81 ("durch"?). 18 64 26 and 16 64 40 both fit "und"; but "464 18 16 772"
  then gives "uu", so 18 and 16 are not both u.
- New shared model `de-1640s` (lang/: Theatrum Europaeum I 1635, Olearius 1647, Simplicissimus 1669 + the
  1470-1610 DTA prints).

## The break (22 Sept)

- Controls first (`ct_synth.txt`, `pt_synth.txt`): Theatrum Europaeum text of the same segment lengths enciphered
  with the R4123 key. The true plaintext scores -279 (de-1640s 5-gram), unconstrained optima -390 to -430: the LM
  alone is underdetermined at 274 tokens / 74 values, but with about 8 crib values a multiset annealer (every
  letter at most 4-6 homophones, `solve3.py --nb 1 --copies N`) lands on the true key (-275).
- Banded model (four bands, each a permutation, as in R4123/R4325): scanned b0 0-3, widths 24-27 with cribs; no
  layout scores near a solution. The key is not banded.
- Cribs "durch" (S6, after "mich aber von zeit zu zeit") and "und" gave, in the multiset annealer, "nach der ...
  pfaltz und" in S3. **S3 = "nach der Oberpfaltz und gegen die [442]"** fixes 20 values, every one consistent with
  durch/und. From there the key was extended word by word, each value checked in at least two words:
  S4 "etwa auch die in Schlesien agirende [361] dazu ziehen"; S5 "gute acht geben und sobaldt", "ehender",
  "solche", "Fürsichtigkeit nachvolgen"; S7 "wohin er seine(n) Marche zu richte(n) ... entgegen wolten"; S2
  "Johann ... über [568]".
- Slips of the copy or the transcription found by the reading: S4 first figure 66 (p) for 86 (e) ("etwa"); "d e i n"
  for "die in"; "Schlesien" has 36 (s) for an e and 93 (i) for n; "seine(n) (M)arche" and "E(sp)ionen" each lack a
  letter; "sobaldt e ich" has a stray e (for "er sich"?).
- The key (`key.json`): a 18 39 46 74 85; b 42 70 78; c 28 73 82 87; d 15 30 40 63; e 19 27 41 62 75 86;
  f 50 80; g 33 51 79; h 29 43 81; i/j 32 34 44 77 93; k 31; l 21 52 53 68; m 67; n 11 26 49 64 92 98;
  o 20 24 88; p 66; r 23 69; s 13 36 83; t 25 57 71 97; u/v 7 16 48 84 90; w 38 96; z 10 37 55.
  Unassigned: 2, 12, 60, 9? (illegible). Not in alphabetical or banded order.
- Code words: 361 (troops acting in Silesia: "Völker"?), 442 (what Banér marches against: Regensburg, or the
  Bavarians/imperialists), 464, 508 and 568 (routes or places of the two copies), 513, and the 7xx group, which
  falls where letters are missing: "darau[778]" (darauff), "au[772]" (auss), "ko[770]en" (kommen/können),
  "?o[783]en" (sollen/wollen?). The 7xx codes may be syllables or double letters; not settled.

## The manuscript (22 Sept, second pass)

The Museo Galileo serves the Kircher scans openly at `https://archimede.imss.fi.it/kircher/568/large/239r.jpg` and
`239v.jpg` (1469 x 2304 px; the login page only guards the search database). Every cipher line re-read from them:
Neal's transcription is right except S4 first figure 86 (Neal 66, now "etwa" needs no emendation), S4 "Schl-86-sien"
(Neal 36), S5 "g u 47 e n" (Neal 57; 47 = t, new value) and S7 figure = 92 (n, "richten"). `ct_neal.txt` carries the
corrections. S1 "34 20 78 83 [508]" reads "Jobs[508]" = Jobst + a surname in code (M). With the figures confirmed,
the remaining stretches (S2 name, S5 "eisen o vi rechte", S6 "? o") use values fixed by other words: this copy is
corrupt there. Re-measured: 246 of 274 (89.8%).

Digit-confusion search (`emend.py`: up to two confusable figures per stretch, ranked by de-1640s in context) finds
no reading for the S5 stretch. Hypothesis, not counted: the 7xx codes are letters, giving "au[772] solche [766]eise"
= "auf solche Weise" and "darau[778]" = "darauf".

## The 7xx codes are letters (22 Sept, third pass)

Freeing every value used in the unread stretches and treating the 7xx codes as letter symbols (`solve3_7x.py`, rest
of the key fixed), the annealer returns "auf solche Weise" (772 = f, 766 = W) on its own, and "sie ko[m]en, dass sie
mö[g]en" in S6 (770 = m, 60 = m, 783 = g), which fits the clear "wie seine und des feindes gelegenheit sey ...
berichten". 778 = f (darauf). Treating all three-digit numbers as letters does not read (361-568 stay word codes).
Re-measured: 246 of 274 (89.8%); codes read as letters 5 of 14.

## Push to 95% (5 Oct 2026)

- Image re-transcription: every unread stretch re-read from `img/239r.jpg` (Museo Galileo, 1469x2304) at 2x zoom
  (S2 line 2, S5 lines 6-8, S6). All figures confirm `ct_neal.txt` except S6, where the manuscript has "13. 12. 32":
  Neal dropped the 12. "E-s-p-ionen" is now complete and **12 = p** (key.json). In S2 the name reads "ohrs p acbuet"
  with every value fixed: still no name, so the copy is corrupt there.
- S5 "[766]eise n o u i r e c h t e zu": tried "auf solche Weise movirte/moviret", "nachrichte", "noch richte" in
  context with de-1640s; none fits the confirmed figures and none scores clearly best. "o 2 ein guten" = "mit einer
  guten" needs two figures changed. Not counted.
- Measure check: `decode.py` counts every token outside hand-marked unread spans; the lone "n" after [513] in S2 was
  counted though it makes no word. New `measure_sense.py` splits the decrypt into the reading's words (asserting the
  split equals the decrypt) and counts tokens inside sense words only: **246 of 275 (89.5%)**; de-1640s -1.49/char on
  the sense words. The target stays below 95%: the 29 open tokens are the corrupt name (11+1), the S5 stretch (14+2)
  and the stray e (1), all with confirmed figures and fixed values.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit` re-applied `key.json` to `ct_neal.txt` and compared the letters with
`APUG568-239_reading.md`: 14 of 57 words depart (25%), five unmarked gaps and one marked.

Mechanical decrypt (key.json on ct_neal.txt, nothing edited, codes as [nnn]):

    S1 iobs[508]
    S2 in[513]niohannohrspacbuetuber[568]
    S3 nachderoberpfaltzundgegendie[442]
    S4 etwaauchdeinschlesieiagirende[361]dazuziehen
    S5 darau[778]guteachtgebenundsobaldteichseingegen[773]ehender[464]au[772]solche[766]eisenouirechtezu[775]dem[767]o?eingutenfursichtigkeitnachuolgen
    S6 durchespionensieko[770]endassiemo[783]en
    S7 wohinerseinenarchezurichtenentgegenwolten

Causes:

- Clear text and markers (most of the 14 words): the reading file sets the seven cipher spans in the clear words
  around them, in ⟨ ⟩ ("⟨So wollt der herr General Major⟩", "⟨mich aber von zeit zu zeit⟩"), and prints […] for the two
  unread runs. The audit takes the ⟨ ⟩ words for text the key should give. Nothing wrong.
- Unmarked emendation, 3 words in `APUG568-239_reading.md`, whose header says "no letter changed":
  "die in" where the decrypt has d e i n (line 13); "Schlesien" where the decrypt has schlesiei, 93 = i (line 13);
  "Marche" where the decrypt has arche, the M supplied (line 18). All three are named as slips of the copy above and
  marked in `reading.md` ({n}, (M)arche) and in `decode.py` (EMEND); only the sentence reading prints them bare.
  Not bracketed here: the wording of reading files is not changed in this pass.
- Key file incomplete: the five codes read as letters on 22 Sept (766 = w, 770 = m, 772 = f, 778 = f, 783 = g) were
  held only in `decode.py` (CODELETTERS) and `validation.tsv`. They are now in `key_codeletters.tsv`, listed with
  `key.json` in `outcome.key_file`. Neither reading file applies them (both keep [778] and the rest as codes).
- Reading files behind the key and the transcription: `key.json` has 60 = m and 12 = p, so the decrypt gives
  "mo[783]en" and, in S2, "ohrspacbuet"; `APUG568-239_reading.md` and `reading.md` print "[?]o[783]en" / "?o[783]en",
  and `reading.md` still shows "?" under the 12 of S2. `reading.md` also prints figure rows older than `ct_neal.txt`
  (S4 "66 ... 36" for 86 and 86, S5 "48 57" for 48 47), with the letters of the corrected figures under them.

Changed: `key_codeletters.tsv` added, `outcome.key_file` now lists both files. Figures after: 14 of 57, unchanged (the
audit tries each key file apart, and the departures are clear text and the three words above). Unexplained: nothing.

Marked on 16 Nov 2026: three places in `APUG568-239_reading.md`, in [ ] as the file already uses them: "d[i]e in",
"Schlesie[n]", "[M]arche". No letter was added, removed or changed. Its header line "Word division and capitals only;
no letter changed" now says that three letters are changed or supplied and names them with the decrypt beside each.
Left unmarked: nothing. Not done: "[?]o[783]en" still stands where `key.json` gives m (a letter the key gives and the
reading withholds, not a departure to mark), and `reading.md` was not touched. Page (`docs/baner1640.html`): the
sentence that the copy drops a 12 from Espionen now says Neal's transcription dropped it and the manuscript has it;
"E(sp)ionen" in the page's reading now reads "Espionen". The audit now finds 0 of 45 compared words departing (was
14 of 57). Hole rate of the reading file (`research/reading_audit/v2_score.py`, de): 0.147 before, 0.171 after;
the text was already read in part, and `read_share` was not changed.

## Key replay (1 Dec 2026)

`replay.py` lets `python docs/_replay.py baner1640` apply key.json and key_codeletters.tsv to `ct_neal.txt` with
decode.py's rule and compare the output with `APUG568-239_reading.md`, the letter as one run (the seven spans run on
into clear text; the reading's clear words in ⟨ ⟩ are left out). The tokens of decode.py's UNREAD spans (the corrupt
name in S2, "eisen o vi rechte", "o ?" and the stray e in S5) are holes, one per span, as the reading's […] and [?];
the nine open codes are holes; decode.py's EMEND (93 read n) is not applied, since it is an emendation. The reading
keeps the five letter codes as [766] etc., so they count as unread. Of 252 units, 245 give the reading's letter, one
differs with a mark, six are unread and 13 are open. Over the 53 words of the reading in the cipher passages: 41 are
the key's output (77.4%), 5 differ with a mark (d[i]e, Schlesie[n], [M]arche from 16 Nov, the partial [?sich]) and 7
are unread; one word ([?er]) has no sign behind it. Only one difference had no mark: *dass*, where the key gives
*das*. It is now *da[ss]* in the reading, with a note in its header; no letter changed. The replay now finds every
difference marked. Weakness: the key was rebuilt from this one letter, so this is a check of consistency between key,
transcription and reading.

## Strict recount, 20 Dec 2026

`measure_words.py` counts the words written in cipher in `APUG568-239_reading.md` (clear words in ⟨ ⟩ out, README
Conventions 16 Nov 2026), by words (14 Nov 2026), with only sure words read (19 Nov 2026): **63 cipher words, 41 read,
22 holes, 0.651** (S1 0/1, S2 3/6, S3 6/7, S4 6/9, S5 14/25, S6 5/7, S7 7/8). The 5 Oct figure, 246 of 275 figures inside
sense words (89.5%), counted figures, so the letters of words that hold a code (darau[778], gegen[773], au[772],
ko[770]en) or lack a letter (d[i]e, Schlesie[n], [M]arche) counted as read; the 24 Oct read_share 0.846 counted holes by
marks. Holes now: the nine code words; the five 7xx codes read as letters (each occurs once, value from context only);
Jobs[t] [508] (one word: the t is not in the cipher and the surname is in code); [513]n (the lone n after 513 is taken
as the code word's ending, one word, not two); the S2 name and the S5 run, each counted as one word, the least the decode
shows (an estimate: the S5 run "[766]eise n o u i r e c h t e" is counted as two holes, [766]eise and the rest); [?er]
[?sich] for the decrypt "e ich"; d[i]e, Schlesie[n], [M]arche; "[?] o ?" before "ein guten". The figure falls from 89.5%
to 65.1%. The class stays read in part: every gap is blocked from outside (below), so the open-avenues tier (80%) does not
apply, and the target is not workable.

## Remaining gaps

- S2 name after "Johann" (11 figures, read "ohrspacbuet") and [513]n - blocker: needs-physical-access; the figures are confirmed on the manuscript and every value is fixed by other words (12 = p since 5 Oct), so the only known copy is corrupt; Banér's drafts (Riksarkivet, Banérska samlingen SE/RA/720066/E 3150, "Johan Banérs koncepter och brev" 1626-1640) and the letters to him S-Ö (E 3153, where Stålhandske's would be) are not digitised (no image link in the APE EAD, 20 Dec 2026). 513 has no key.
- S5 "[766]eise n o u i r e c h t e" (14 figures), "o ?" before "ein guten" (2), the stray e read [?er] [?sich] (1) - blocker: needs-physical-access; figures confirmed on the manuscript, values fixed elsewhere, so the copy is corrupt; only another witness (the sent original or Banér's draft, E 3150) would settle them.
- Supplied or corrected letters: Jobs[t] [508], d[i]e, Schlesie[n], [M]arche - blocker: needs-physical-access; the copy drops or miswrites one letter in each (S7 checked again 20 Dec on the page crop: no figure between 26 and 18); only another witness shows the letter.
- Code words 361, 442, 464, 508, 513, 568, 767, 773, 775, and the letter codes 766, 770, 772, 778, 783 - blocker: no-key-material; no key survives (none of the Banér keys on DECODE is this one), each occurs once, and context gives only the sense; a value taken from context alone is a hole.

## Escalation

- [x] siblings: DECODE has no record of this letter; the Riksarkivet key box II (R4103-R4329, 100+ records) scanned
  by API and cover labels; Banér keys R4122, R4123, R4325 and R4266 opened and transcribed. 20 Dec 2026: Riksarkivet
  search API (data.riksarkivet.se) for Stålhandske and Banér: the Banérska samlingen (SE/RA/720066) holds Banér's drafts
  and letters 1626-1640 (E 3150) and the letters to him (E 3151-3153); none is digitised (the APE EAD records carry no
  image link), so a draft of this letter or a Stålhandske letter in the same key cannot be reached online. The
  Thomas Stålhandske archive in the search results is a later family. `baner1627` (Banér 1627) is another table (2 of 40
  shared groups agree).
- [x] clear-pages: the letter's clear text used throughout as context (every crib comes from it); no decipherment
  on the pages posted.
- [x] known-keys: R4122 (Horn-Banér), R4123 and R4325 (Banér 1634), R4325's third and fourth alphabets, R4266 tried
  as is and at offsets -30..+30: no fit.
- [x] print: web search for the letter, Cipherbrain comments, EMLO, Oxenstierna's printed letters (only Banér to
  Oxenstierna): no reading. 20 Dec 2026: searches in German for the intercepted letter (Theatrum Europaeum, "Stalhansch"):
  nothing; Banér's letter of 1 Jan 1641 from Bayreuth (Dutch extract, *Briefwisseling van Hugo Grotius* 12, bijlage 7 bij
  no. 5048, DBNL) has him marching on Regensburg four days on, and a Nuremberg report has him feint at Amberg and cross
  the Danube at Donaustauf on 21 January: this fits "nach der Oberpfaltz und gegen die [442]" (442 = the Danube, *die
  Donau*, or Regensburg) but gives no code value, so 442 stays a hole.
- [x] key-rebuild: key rebuilt from cribs by multiset annealing and word-by-word extension (above).
- [x] retry (5 Oct 2026): unread stretches re-transcribed at 2x from the scan; S6 12 restored (12 = p); S5 candidate
  readings scored in context, none fits; sense measure written (`measure_sense.py`).
- [x] retry: manuscript scans fetched (Museo Galileo) and every line re-read; four figures corrected; every unread
  stretch re-run with the full key and with digit-confusion emendation (`emend.py`); S1 read (Jobs[t]), S7 completed.
- [x] retry (20 Dec 2026): strict recount (`measure_words.py`); "das" restored (period spelling, not a supplied
  letter); the Museo Galileo server did not answer (connection timed out), so S1, S2 and S7 were re-read on the page's
  crops (`docs/baner1640_lead.jpg`, `docs/baner1640_s7.jpg`): figures as `ct_neal.txt`.

## Transcription doubts

- 86 (S4, first figure) - read: 86 (e, "etwa"); checked: image (Museo Galileo scan, 22 Sept 2026), decode; Neal 66.
- 86 (S4, in "Schl-86-sien") - read: 86; checked: image (22 Sept), decode; Neal 36.
- 47 (S5, "g u 47 e n") - read: 47 (t, "guten"); checked: image (22 Sept), decode; Neal 57.
- 92 (S7, "richten") - read: 92 (n); checked: image (22 Sept), decode; Neal could not read it ("9?").
- 12 (S6, "13. 12. 32") - read: 12 (p, "Espionen"); checked: image at 2x (5 Oct 2026), decode; Neal dropped it.
- S7 gap between 26 and 18 ("seinen [M]arche") - read: no figure; checked: image (22 Sept, page crop 20 Dec 2026), decode; the copy omits the M.
- S2 name, 11 figures (93 88 43 ... 24 29 23 13 12 85 28 70 16 27 25) - read: as `ct_neal.txt`; checked: image at 2x (5 Oct), page crop (20 Dec), decode; figures sure, the copy corrupt.
- S5 "eisen o vi rechte" and "o ?" (88 2) - read: as `ct_neal.txt`; checked: image at 2x (5 Oct), decode, digit-confusion search (`emend.py`); figures sure, no emendation reads.

## Maintainer decisions, 20 Dec 2026

- The class is decided by words, not figures: 41 of 63 (0.651) replaces 246 of 275 (0.895) as the headline; the token
  figure is kept beside it, labelled.
- The five 7xx codes read as letters (766 = w, 770 = m, 772 = f, 778 = f, 783 = g) are holes: each occurs once and its
  value comes from the context of that one word; they stay in `key_codeletters.tsv` as hypotheses. `codes_open` is now
  14 of 14.
- "das" (decrypt) is read: it is the normal 1640 spelling of the conjunction, a spelling convention, not a supplied
  letter; the reading's "da[ss]" (1 Dec) is undone and its header says so.
- The lone n after 513 is taken as the ending of the code word ("[513]n", one hole), not a separate word.
- Jobs[508] is one hole word (Jobs[t] with the surname in code), the least count.
- The two unread runs are counted at the least number of words the decode shows (S2 name one word; S5 run two words
  with [766]eise): an estimate. Counting the S5 run as three words would give 41 of 64 (0.641); the class is the same.
- 442 = the Danube or Regensburg from Banér's 1 Jan 1641 letter is recorded as context, not counted.
- Every gap has an outside blocker, so the target stays read in part (not the open-avenues tier, not workable).

- `outcome.fraction_coherent` removed (it held 0.898, the token share), so the site's extent badge follows `fraction_read`, the strict word count (coordinator, 20 Dec 2026).

## DECODE update queued

`decode_updates/queue.json` (baner1640): the letter is not on DECODE; the four key records tried get their own metadata: R4122 = Horn / Johan and Carl Banér cipher, c. 1630-31 (Pomeranian nomenclator); R4123 = Banér-Oxenstierna code from late 1634 (AOSB II:6 nos. 116-118); R4325 = 1640 chancery register containing a copy of R4123 as "Generalis Campi Marschalli Johan Banneris Cyffer"; R4266 = Clavis Num. 2 cum Ekehielm, 1640. Alphabet transcriptions attached for R4122, R4123, R4325. Not sent: needs write access.

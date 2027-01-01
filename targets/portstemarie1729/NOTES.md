# Port Sainte-Marie spy report, c. July 1729 (catalogue 826)

Status: read in part (88 of 106 cipher words read, 0.830; 126 of 141 groups carry a glossed value, 0.894; 19 Dec 2026), key rebuilt from the glossed siblings in the same file. Every remaining hole is a group glossed nowhere in the surviving correspondence (no key material). Before 19 Dec 2026: 116 of 141 groups (0.823); the strict recount of 12 Nov 2026 had corrected an earlier "134 of 141, 95%, read" that counted the context-filled groups as read.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Huntington Library, William Blathwayt papers addenda, mssBLA 191, p. 5 (HDL p15150coll7 id 61005;
compound object 61008). Enclosure to a covering letter to the Duke of Newcastle of 8 Aug 1729. French,
numerical one-part code (groups 1-1370), alphabetical: syllables, words and names in one sorted list
(18 a, 278 de, 580 je, 581 ie, 585 ig, 1154 vous ...). 1240-1370 unglossed separators/nulls.

## Method

1. Transcribed p. 5 from the HDL image (`ct_p5.txt`, 141 groups, 13 lines).
2. Transcribed the glossed siblings in the same series (`pairs_A.tsv`, `pairs_B.tsv`, running texts in
   `pairs_*_text.md`): mssBLA 187 p. 3 (HDL 60963, cipher of the letter of 23 June, deciphered 19 July 1729),
   the 29 June letter (60917-60920), the 14 July letter (60887) and the letters on 60907-60909
   (incl. 3 Nov 1729). 1,055 glossed pairs in the two files (first reported as 942; recounted 12 Nov 2026), 364 distinct codes.
3. `decode.py` applied the table: 116/141 groups valued directly (strict count; `decode.py` now prints the inferred ones as `[?word]`).
4. Filled 15 more codes (18 tokens) from context plus the alphabetical order of the code (`pairs_zinf.tsv`); under the read bar (README Conventions) a value given by the sense or by position alone is a hole, so these are not counted:
   585 ig (ig-no-re, ig-no-ra-n-ce), 275 dans, 222 conduite, 816 ordre, 666 lu, 1118 trouver, 689 m (de m-ar-s),
   460 fe (fe-re-z), 84 apres, 1152 vos, 1210 six (between 1209 cinq and 1211 sept), 805 obligation,
   285 di, 711 maine (se-maine-s), 1250 separator.

## Reading (`texts/p5_reading.md`, strict marking, 19 Dec 2026)

L'[?obligation] que je vous ai, Milord, est bien grande pour votre lettre du [6]. J'y ai répondu ce [?six] de [?m]ars
à la première adr[es]se. Quand vous me [?ferez] sçavoi[r] comme je [?do]is agi[r] après le départ du [214]. Car Monsieur
Keene m'aime, mais il n'a aucun ordre des se[?maine]s pour moi, quoyque dans l'affaire passée je lui ai fait [1118] bon
[1052]ce, sans qu'il m'ait jamais dit ce que je pouvois faire pour le mieux à l'accommodement. [836]es je [?ig]nore [?vos]
intentions, et je serai inutile dans l'[?ig]norance. Mandés-moi donc quelque ordre pour ma [?conduite] ...

English (words in [?...] are filled from the sense only and count as unread): The [?obligation] I owe you, my Lord, is
very great for your letter of the [?]. I answered it this [?sixth] of [?M]arch at the first address. [I await the time]
when you [?will] let me know how I [?must] act after the departure of the [?]. For Mr Keene is fond of me, but he has no
order for me these [?weeks], although in the past affair I did him [?] good [?service], without his ever telling me what
I could do for the best towards the accommodation. [?] I do not [?know] [?your] intentions, and I shall be useless in this
[?ignorance]. Send me then some order for my [?conduct] ...

The agent complains that Benjamin Keene (British envoy in Madrid), though well disposed to him, leaves him without
orders during the accommodation (the Treaty of Seville talks) and asks Newcastle for instructions. Same agent and code
as the 29 June letter, which asks for a new cipher, an address and money, and as the 11 Aug letter (below).

## Sibling sweep and new glosses, 19 Dec 2026

An AI agent for the maintainers, one reader, on the Huntington IIIF images (3000 px; hdl.huntington.org).

- Listed all 195 items of the Blathwayt addenda through the CONTENTdm API and looked at every page of the items not
  used before that have cipher or come from Port Sainte-Marie: mssBLA 179 (Pareti, 1725), 184, 185, 186, 192, 193.
- **The cipher sheet filed in mssBLA 185 (HDL 61081; the item is catalogued "Jan 1728") belongs to the letter of
  11 Aug 1729 (mssBLA 192, HDL 61085-61088).** That clear letter puts in square brackets the passages that were sent
  in code: "je n'ai pu trouver aucun secours dans Monsieur Kenne quoyque le temps d'avoir besoin des autres ne soit pas
  passé pour lui", "auprès de Monsieur Patigno", "moyennant son affection pour moi", "Sans les Garnisons mis en caution
  par avance c'est inutile d'esperer de rien faire de concluant ... quand on voudra l'apliquer". The sheet 61081 has
  exactly these passages in code with an interlinear decipherment, and the glosses agree word for word with the clear
  letter (the code leaves out "Monsieur" before Kenne). The clear letter is independent of the glosses, so it checks
  them. Transcribed in `pairs_C.tsv` (12 lines, 113 glossed groups).
- Values this gives the report: **275 dans** (2 tokens), **84 aprez**, **666 lu** (lu-i: the pair 666 576 as in the
  report's "je lui ai"), **937 quoyque** (between 932 quelque and the end of the Q block), and 754 n', 926 que again.
- mssBLA 179 p. 6 (HDL 61122, Pareti, 7 June 1725, same code): **816 ordre** ("commencé à négocier avec ordre et
  pouvoir secret de la Reine"; 2 tokens in the report).
- mssBLA 194 l. 5 (HDL 60893): **65 aime** ("il n'aime pas de faire la première proposition"). This folder had 65 =
  avoit from 60918 l. 2; on the image that group is 69 (the second figure is this hand's tailed 9, as in 599 on the
  same line), so `pairs_B.tsv` now reads 69 avoit. The report's "Monsieur Ken-ne m'[65]" is "m'aime"; the old
  "ne m'avoit [rien]" used 756 twice and supplied a word.
- **1250 is a stop**: glossed with a dash on HDL 60907 l. 4 and l. 15, where the clear copy 60903 has a full stop
  ("ma bonne envie. c'est icy"). It is not a word and is printed as a full stop.
- 1118: "trouver" is dropped as a proposal, the writer spells it 1137 941 (trouve-r) on 61081. The group stays open.
- No new value: mssBLA 186 (Madrid, 13 Sept 1728) has two unglossed code lines in the same code (737 278 822 1109 506
  758 = Monsieur de Patigno) without any open group of the report; 184 is a partial decipherment with 1240-1290 left as
  numbers; 192 has no code; 193 is a wrapper. None of 805, 6, 1210, 689, 460, 285, 214, 711, 1118, 1052, 836, 585, 1152,
  222 occurs glossed or in clear in any item.
- Issue #2377 readings checked and applied: L6.1 214, L6.10 754, L9.11 926 (`ct_p5.txt`, `texts/p5_transcription.txt`).
- Measured: 126 of 141 groups glossed (`decode.py`, was 116); 88 of 106 cipher words read, 18 holes, 0.830
  (`research/reading_audit/v10_relabel.py` measure on `texts/p5_reading.md`; the reading line of 16 Nov measured 80
  words and 32 holes, 0.714). `texts/key.md` is now written by `make_key.py` (393 glossed values).
- No held-out test was run on the added values: they are contemporary glosses, not values rebuilt here, and the
  glosses of 61081 are checked against the clear letter of 11 Aug.

## Group 1118: two values on record

- Here 1118 was filled as "trouver" from the sense ("je lui ai fait trouver bon"), with no gloss behind it; the alphabetical
  bracketing does not help (neighbours 1114 tout, 1121 tache; a tr- word is no better placed than a ta- word).
- `../newcastle1729/` (the duplicate folder, Beling's checks) records the one glossed occurrence of 1118 anywhere in the file:
  mssBLA 194 (HDL 60893, line 14), "974 163 1118" glossed "reponse cer-tain", the gloss "tain" in darker ink written over an
  earlier one and the first figure of 1118 retouched in the same ink (`../newcastle1729/beling/transcription/sib194_60893.txt`).
  Checked here on the HDL image (12 Nov 2026): the last line of 60893 carries a gloss ending "-tain" under 163 1118, with the
  overwriting visible; I did not settle what stood under it before.
- "tain" has a gloss behind it; "trouver" has the sense only. But "tain" does not make "fait [1118] bon" read, and the
  retouching leaves open that the clerk corrected the gloss. Neither is adopted: 1118 is a hole, marked `[?trouver / ?tain]`
  in the reading. The files support "tain" better as a value of the code, "trouver" better as the word of this sentence; the
  conflict is unresolved (the same group may even be misread in the report).

## Other evidence in the duplicate folder (not adopted here)

`../newcastle1729/` rebuilt a table of 420 groups from the same five siblings plus glossed groups of mssBLA 185, 194 and 179
supplied by Michael Brackx (issue #189, not re-checked on the images there), and a 4 Aug clear copy (60903-60904) used as a
held-out check (158 of 170 tokens, 0.929) and mssBLA 194 (89 of 93, 0.957). It gives glosses for 84 apres and 816 ordre (mssBLA 185, 179, Brackx's
transcription) and, by reading two digits of the 188 lines differently (275 dans where this folder has 255; 937 monsieur
where this folder has 737, 60919 L11), for 275 and 937; 666 lu is blotted on 60918 L18 and doubtful there. On the Huntington
images (60917 L4, 60919 L11, seen 12 Nov 2026) those two digits cannot be settled at this resolution. It keeps 805, 6, 1210, 689, 460, 285, 711, 1152, 222, 585, 1052, 726, 836 open ("context only"). Those
glosses are not in this folder's pairs_*.tsv, so they are not counted here. If the digits of 275 (2 tokens) and 937 (1 token)
are as newcastle1729 reads them, 119 of 141 would be valued (0.844); folding in 84, 816 and 666 as well would give about 122
(0.865): not the bar either way.

## Decrypt audit, 16 Nov 2026

`research/decrypt_audit/` applies `texts/key.md` to `texts/p5_transcription.txt` and compares the letters with `texts/p5_reading.md`.
First run: 13 of 81 compared words depart (16%). After the change below: 7 of 83 (8%).

Causes found:

- Audit artefact (6 of the 13 words). The value column of `texts/key.md` carried remarks on the 16 inferred rows
  ("[?fe] (inferred, 0 attestations)", "[?separator] (position only, 0 glossed here)"), and the script took the remark for
  letters of the value. Repair: `texts/key.md` now has a fourth column `note`; the value column holds the value only, and
  1250 has the value "—" (nothing printed). No value was added or changed; the 364 glossed and 15 inferred values are as before.
- Unmarked emendation, 4 words, all on glossed groups, none bracketed in the reading:
  - "adresse": 21 945 1017 give ad-ri-ser (945 "ri" three times in pairs_B.tsv, 1017 "ser"/"se" in pairs_A.tsv); the reading prints "adresse".
  - "[?fe]rez": 945 gives "ri"; the reading prints "rez".
  - "sçavoir": 1038 is glossed "sçavoi" (pairs_A.tsv, 60907 l. 6) and the next group is 208 comme; the final r is supplied.
  - "Mandez": 694 282 give man-des (282 is glossed "des" and "de"); the reading prints z.
  943 "re" and 945 "ri" differ by one digit and pairs_B.tsv already carries "re (read 945?)" at 60920 l. 1, so the groups read 945 on
  p. 5 may be 943, or the gloss "ri" may be a misreading of "re"; this was not checked on the image.
- Not seen by the script: on line 7, group 1019 (glossed "se"/"sse") stands between 282 des and 711; the reading prints
  "des [?maine]s" where the groups give "des se[?maine]s". Method step 4 above has it right ("se-maine-s"); the syllable "se" is missing from the reading file.
- Normalisation, 2 words: "Keene" for 647 756 Ken-ne; "accommodement" for 46, whose two glosses are "accomodement" and
  "accommodement" (the script takes the first).

Not changed: the reading, decryption and translation files. The five cases above (four emended words and the dropped "se")
are reported to the audit for a central decision. Nothing else in the 141 groups is unexplained.

Marked on 16 Nov 2026. In `texts/p5_reading.md` four words now carry [ ] round the letters the glosses do not give:
adr[es]se, [?fe]r[ez], sçavoi[r], Mande[z]. No letter of the text was changed. Left unmarked: the syllable "se" of group 1019
before "[?maine]s", because marking it would mean adding letters; the header now says the group is not printed. Header: the
sentence "Everything else carries a value glossed in the sibling letters" now names the four exceptions, the unprinted group
and the two normalised spellings (Keene, accommodement). The copy of the reading in the `## Reading` section above was not
changed. On the page (`docs/portstemarie1729.html`) the same four marks were put in the quoted reading and the sentence on
brackets now mentions supplied letters; the file header shown lower on the page is in a generated block and follows the file
at the next build. The audit script now gives 4 of 83 words. `v2_score.py` hole rate: whole file 0.199 before, 0.193 after
(the header is scored with the text); the reading line alone 0.259 before, 0.286 after. The profile figures were not changed.

## Second look at p. 5 (issue 2377, 15 Dec 2026)

Craig Vander Galien (issue #2377, 14 Dec 2026; Gemini and OpenAI Codex as tools under his direction, all model work internal; he reports reviewing the check) compared all 13 lines (141 groups) with `ct_p5.txt`. He agrees with 138 entries after revisiting L3.2 (`163`; his first pass had `103`; `ct_p5.txt` already has 163). Three places differ, and he proposes no key value:

1. **L6.10**: `754` (*n*) in place of `254`; the angular turn is the same as the 754 on L12.
2. **L9.11**: `926` in place of `726`; the head turns back down on the left and the tail drops well below the other figures. The value is *que* in *dit ce que je pouvois faire*.
3. **L6.1**: `214` for `274`; the middle figure has a short tick like the next 1, unlike the wide 7 in 278 on L3. The group stays open.

The same leaf in `newcastle1729` already has both L6 readings; Andrew Beling's discussion there keeps 726 on the sheet and suggests *que* from the context. With `pairs_A.tsv` and `pairs_B.tsv` alone the direct count would go from 116 of 141 to 117 with 754 and to 118 with 926 as well. Our look (15 Dec 2026, an AI agent for the maintainers, one reader, crops of L1.3, L3, L6.1, L6.10, L9.11 and L12 from the Huntington IIIF image) : L6.10 shows a 7 with an angular turn and no bottom bar, the same as 754 on L12 (agrees with him); L6.1 shows 2, a tall stroke with a flag like the 1 of the next group, then 4 (agrees with 214); L9.11 shows a hooked head and a long tail like a 9 (agrees with 926 at that crop; it is a close call and Beling read 726).

Not applied: `ct_p5.txt`, `texts/key.md`, the counts and the read share are unchanged (116 of 141, 0.823). If L6.10 and L9.11 are accepted, 754 = n and 926 = que are already rows of the key, so the count would be 118 of 141 (0.837), still well short of 95% of the groups, so the class would not change; 214 has no key value, so it would stay open as 274 is.

## Transcription doubts

- 386 (L1.11, first figure overwritten) - read: 386 est; checked: image, decode; the decode gives "est" in "Milord, est bien grande".
- 1201 (L2.10, on a blot) - read: 1201 y; checked: image, decode; "J'y ai répondu".
- 214 (L6.1) - read: 214 (was 274); checked: image (19 Dec 2026), decode (unglossed either way, [214] in the reading), independent transcription (issue #2377).
- 754 (L6.10) - read: 754 n (was 254); checked: image, decode, independent transcription (issue #2377); "il n'a aucun".
- 926 (L9.11) - read: 926 que (was 726); checked: image, decode, independent transcription (issue #2377); first figure with a long descender like the 9s of 929 on the same line; Beling read 726; close call.
- 275 (L7.10, L12.6) - read: 275 dans; checked: image, decode ("dans l'affaire", "dans l'ignorance"); the 7 has the angular turn of this hand.

## Remaining gaps

- 15 word-holes on 14 groups glossed nowhere: 805 (obligation), 6 (a day), 1210 (six), 689 (m-ars), 460 (fe-rez), 285 (do-is), 214, 711 (se-maine-s), 1118, 1052 (servi-ce?), 836 (pr-ès?), 585 (ig-nore, ig-norance), 1152 (vos), 222 (conduite) - blocker: no-key-material; every item of mssBLA 170-195 catalogued as in cipher, and every Port Sainte-Marie letter, was examined on the images (19 Dec 2026) and none glosses or writes them in clear; 1118's one gloss ("tain", mssBLA 194) does not read here; the code book is lost; no print or DECODE record
- 3 emended words on glossed groups: adr[es]se (ad-ri-se), sçavoi[r] (1038 sçavoi), agi[r] (58 agit) - blocker: no-key-material; only the lost code book could show whether the groups stand for the whole words

## Escalation

- [x] siblings: all glossed items used: mssBLA 187-190 (60887, 60907-60909, 60917-60920, 60963) and, since 19 Dec 2026, the 185 cipher sheet (61081, the 11 Aug 1729 letter), 179 p. 6 (61122), 194 (60893); 184, 186 (same code, unglossed), 192, 193 checked, no value
- [x] clear-pages: the 21 July clear letter, the 4 Aug clear copy (60903-60904) and the 11 Aug clear letter (mssBLA 192, 61085-61088, the clear text of the 61081 code) checked; nothing from the report
- [x] known-keys: no key of this series is known (not on DECODE); the siblings are the key source
- [x] print: none found; the duplicate folder searched HMC Polwarth I-V, Coxe's Kings of Spain and Walpole and the TNA and BL catalogues, 11 Nov 2026
- [x] key-rebuild: alphabetical bracketing of every gap (`pairs_zinf.tsv`; `../newcastle1729/slots.py`); proposals count as holes
- [x] retry: decode and reading re-run 19 Dec 2026 (126 of 141 groups, 88 of 106 words); retry only if new Port Sainte-Marie material appears (e.g. the forwarded originals in SP 94 or the Newcastle papers, not searched here)

## Duplicate folder

`../newcastle1729/` (johonn's folder with Andrew Beling's checks, PR #448) covers the same document and key; it stays
`Status: in progress` and has no page. Its sibling checks are recorded there.

## Correction of 12 Nov 2026

Found while verifying PR #448: (1) the status "read, 134 of 141 (95%)" counted 18 tokens filled from the sense and the
alphabetical order; by the read bar those are holes: 116 of 141 = 0.823, read in part. (2) 1118 "trouver" conflicts with the
mssBLA 194 gloss "tain" (above). `decode.py`, `texts/p5_*`, `texts/key.md`, the profile, the page and the ledgers were changed
to the strict count; the credit is unchanged.

## Prior solution

None: catalogue says undeciphered; the leaf has no gloss (checked 28 Oct 2026).

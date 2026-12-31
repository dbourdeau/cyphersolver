# Höpken and Carlson, Constantinople, 1740-1741: the second code, a despatch of 15/26 January 1740, the French pages of 1741 and a Latin letter signed Ibrahim Effendi (catalogue 1771 split, 2247, 2248, 2242, 2244)

Read in part, 12 Nov 2026: the despatch of 1740 and Lit. A of 1741 are read from the contemporary glosses; the two bare French
documents of 1741 are read in part with the key built from them. Written up on the site as hopken1740.html at the integration
of PRs #458 and #459. Opened 10 Nov 2026 as a split from `hopken1739` (catalogue 1771). The 1741 work (WAINUT, PRs #458 and
#459, 11-12 Nov 2026, catalogue 2245-2248) was filed as `hopken1741a` and `hopken1741b` and folded back here at the integration,
because both apply this folder's `key.tsv` byte for byte (one key, one entry; see "Integration check" at the end).

30 December 2026: image R0003628_00054 set to read by the rule of issue #4889 (words given by a clear copy of the same message count).

**What this target holds.** (1) The despatch of 15/26 Jan 1740, volume I/9/21, images 321-331 (Dan Bourdeau's work of 10 Nov
2026): transcribed from the Swedish decipherment of the time, 3,411 of 3,450 groups (98.9%) in confident words. (2) Lit. A,
volume I/9/26 image 147 (a French memorandum of 1741 with a French gloss): the held-out test of this key in another volume,
year and language, then read from its gloss. (3) A letter of the comte de Castellane and the start of Höpken and Carlson's reply,
volume I/9/27 images 49 and 50 left (bare, no gloss), read in part with the key extended by 24 values and 2 corrections from
Lit. A's gloss (`key_1741.tsv`). (4) Lit. B, volume I/9/29 images 81 right and 82 left (catalogue 2242, WAINUT, added
12-13 Nov 2026): a bare cipher copy of a Latin letter signed "Ibrahim Effendi", read in part with `key_1741.tsv` unchanged
(section "Lit. B of volume I/9/29" below). (5) The Khan of Crimea's letter to the King of Sweden, volume I/9/28 images 227-229
(catalogue 2244, WAINUT, PR #503, filed first as `hopken1742` and folded in here at the integration of 13 Nov 2026: it applies
`key_1741.tsv` byte for byte): a glossed French extract, read from its contemporary gloss and tested against the frozen key
(section "The Khan of Crimea's letter" below); like Lit. A it is a glossed document and is not counted in the headline. (6) The bare dispatch of 1/12 Sep 1741, volume I/9/27
images 90L-95L (Viktor Kvant, issue #1589, PR #1636; rounds 29, 32 and 37). **Headline share: the four bare documents only, 1,750 of 2,014 words (86.9%)**
(10 Dec 2026, round 37; before it 1,092 of 1,260, 86.7%):
79 of 94 (84.0%) for the Castellane letter, 900 of 997 (90.3%) for the reply with its continuation, 113 of 169 (66.9%) for Lit. B and 658 of 754 (87.3%)
for the 1741 dispatch; the glossed pages are where the key comes from and are not counted in it.

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/21 (R0003582). Two copies of the same despatch, both marked
duplicate, in the same encipherment: images 321-331 (the chancery decipherer struck the groups through and wrote the
Swedish plaintext above; signed "Pera i Constantinopel d. 15/26 Jan: 1740", C. F. v. Höpken, E. Carlson) and images
332-342 (332-333 glossed, 334-342 bare; note on 332 "ankom med en express d. 5 Maji 1740"). It reports the conclusion
and exchange of the Swedish-Ottoman defensive alliance treaty.

## Why a separate target

This is a different code from the French-glossed enclosures of `hopken1739` (images 255-261): groups run to about 1999
(1774, 1800, 1825, 1868, 1869 are plain on image 326) against at most 1749 there, and values clash (1532 = Suède there, a
syllable inside Swedish words here; "Credit" is enciphered differently). One key, one entry.

## Transcription and pairing

- Pass 1 (two AI agents, gloss in view) on 322-327: pairs_322_324.tsv, pairs_325_327.tsv; rough, superseded, kept for the record.
- Pass 2: word-level pairs from full-size crops, five AI agents (wordpairs_*.tsv, images 321-331): each gloss word with
  the groups under it and a segmentation, one piece per group. K = digits and reading confident, X = doubtful, C = clear text.
- Pass 3: the X lines of 322-327 rechecked on high-zoom crops with the key (94 lines, 63 settled).
- **Second copy as a blind control.** The bare copy on 332 and 334-342 was transcribed digits-only by three agents told
  to open no other file (bare_332_336.txt, bare_337_339.txt, bare_340_342.txt; 3,082 groups). 2,987 (97%) are identical
  in sequence to the glossed copy. At each one-for-one difference where the bare group was not doubtful, the bare digit
  was taken (scripts/apply_bare.py; 25 + 91 groups, each noted in the pairs' note column): the differences are almost
  all 5/6, 2/8 and gutter-cut digits under the strike-through of the glossed copy, and the bare digit is the one that
  agrees with the key. Image 333 (a second glossed copy of the text of 322) is not transcribed; it was consulted for
  three lines of 322.
- Pass 4: the 63 lines still X rechecked against both copies; 51 settled, 1 reclassed as clear text, 11 remain.
- Judgement calls, all noted in the pairs: in five lines the groups spell a different word from the gloss (dertil/derwid,
  öfwer/om, af/om, är den/är det, en orsak/orsaken) and at 327 r06 the gloss "hwarpå" stands over groups that spell
  "wärde"; three words have no gloss and are restored from confirmed values ([derom], [til], [ej]); [tre] (327 r05, gloss
  blotted) and [söka] (328 r16, no gloss) are restored from key values; "22 Decembre" (324 r04) rests on a doubled
  group 1865 and the gloss "d. 2".

## Key and tests

scripts/make_key.py takes the most frequent piece per group from the K lines (a/å/ä and o/ö folded: the code does not
distinguish them; i/j and u/v are one letter each). Final key.tsv: 235 confirmed, 15 mixed, 78 single. A syllabary with
word codes (1516 Ott: Porten, 1413 Kongl. Majt, 1171 Ambassadeur, 1450 alliance, 1526 negociation, 1360 tractat, 1256
Ryssland, 1123 Franckrike, 1265 Swerige, 1902 Tessin, 1915 Reis Effendi, 1287 Stor Viziren, 1560 Sultan, 1179 Venedig,
1669 subsidier). Groups above 1749 are ordinary syllables. No nulls. Homophones for common letters and syllables.

Held-out test (scripts/heldout_test.py): a key built from 322-325 only was frozen before the 326-327 pairs came back
(key_frozen_322_325.tsv, FROZEN.sha256). On the K lines of 326-327 as first paired: 598 groups, 522 in the key, **457
(76% of all, 88% of those known) give exactly the piece the pairing assigns**; shuffled-key control mean 3.5, maximum
33 of 500. Caveat: the agent pairing 326-327 had seeds.tsv and worked where wordpairs_324_325.tsv already lay, so the
test is not strictly blind. The same frozen key on 330-331 gives 517 of 591 (87%), but that agent had key.tsv in view;
it is a consistency figure, not a held-out one.

## Outcome

3,450 groups on images 321-331; 3,411 (98.9%) lie in words whose digits and reading are both confident, 39 in 11
doubtful words (scripts/make_texts.py prints the count). reading_sv.txt is the Swedish text in order, translation_en.txt
the English, decryption.txt the key applied group by group, transcription.txt the groups. This is the contemporary
decipherment transcribed and checked against a rebuilt code list and a second copy; it is not a break of bare cipher.

## The 1741 volumes (PRs #458 and #459, WAINUT)

Work of 11-12 Nov 2026 by AI language-model agents (no human palaeographer), contributed by WAINUT (PRs #458 and #459). Four
Riksarkivet volumes of Diplomatica Turcica were paged from the images the catalogue names (2245-2248), and two documents of
1741 were worked in full:

| Volume | Images | Document | Groups | State |
|---|---|---|---|---|
| I/9/26 (R0003635), catalogue 2247 | 147 | "Lit. A", French memorandum on the last Russo-Ottoman treaty, enclosure to the despatch of 24 Feb / 4 Mar 1741; glossed | 282 | read (contemporary gloss, checked against the frozen key) |
| I/9/27 (R0003636), catalogue 2248 | 49, 50 (left page) | Cipher copy of a letter of the comte de Castellane, French ambassador, and the start of Höpken and Carlson's reply; received 2 Oct 1741; bare, no gloss | 205 + 269 | letter and reply: read in part |
| I/9/27 (R0003636), catalogue 2248 | 50 (right page), 51-54 | Continuation of the reply to Castellane to its closing ("ce 15 de Juillet"); bare, no gloss; transcribed and read by Tommy Marshment-Howell (lccompany), integrated 16 Nov 2026 | 1,961 | read in part (not scored by check_marks.py) |

Both are in the code of the despatch above (four-digit groups 1006-1915). These are the first French texts read in that code and
the first bare passages read with it outside volume I/9/21.

## Collision check (11 Nov 2026, again 12 Nov before finishing)

Dan's repo, origin/main 54c4ecc65: targets `hopken1739` and `hopken1740` (both on volume I/9/21, R0003582) are the only
Höpken targets; no target, note or sweep row beyond the catalogue entries names R0003590, R0003628, R0003635 or
R0003636. Open PRs (#391-#434): none on Höpken, Carlson or Diplomatica Turcica. Issues and PRs searched for "Höpken"
and "Hopken Carlson Constantinople": only our merged #236 and Dan's merged #379. No collision. Rechecked on 12 Nov
2026 when packaging (origin/main 4a71baf89; main at 8e98a2e43 checked through the GitHub API, site rebuilds only):
targets/ still has only hopken1739 and hopken1740; open PRs #391-#451 and PR searches for Höpken, Hopken, Castellane,
Carlson Constantinople, Diplomatica Turcica, R0003635 and R0003636 show nothing new. No collision.

## Prior art (checked 11-12 Nov 2026)

Two web searches (Höpken, Carlson, Constantinople 1739-40, despatches, cipher; Castellane, Constantinople 1741,
Romanzof, congrès, Grand Vizir, lettre chiffrée). Found: background on the embassy (Höpken envoy 1738-42, Carlson to
1745; the defensive alliance of Dec 1739) and that Castellane's own correspondence for 1740-47 is in the French
diplomatic archives (Nantes, Constantinople embassy series). No edition or decipherment of these letters. The
catalogue entries record known.py, DECODE (Nordic dump) and a web search on 4 Nov with nothing found. **Castellane's
original letter, and the reply as received, may survive in clear in the Nantes series: a possible crib, not checked.**

## Survey of the four volumes (images named by the catalogue, viewed at 1200 px)

- **I/9/24 (R0003590, 1735-39, catalogue 2245).** Image 40 (Pera 20/31 Oct 1735): about 90 groups glossed in
  Swedish, all below 1750, in the **first code** of `hopken1739` (1684 alliance, 1584 traité and 1532 Suède/Swerige
  sit under the gloss as in hopken1739's French pages). Image 106: a few glossed Swedish runs, same range. Image 139
  (July 1738): a bare paragraph of about 200 groups below 1750 inside a clear letter. Image 205: no cipher (a clear
  Swedish letter of 1739 and an English recommendation). Not worked: this is the hopken1739 code, which has only 85
  confirmed values; image 40 is a held-out page for it, and 139 is bare text for it.
- **I/9/25 (R0003628, 1740, catalogue 2246).** Image 8: Swedish gloss over groups up to 1898 (second code). Image 53:
  two pages of mostly bare four-digit groups (second code range). Image 99: a **three-digit** number code (groups
  about 100-900) in a Swedish letter, a different system again. It was first noted here as not matched; its glossed
  copy is images 93-95 (see "Glossed and bare pairs in I/9/25", below). Image 329: a letter received 7 Nov
  1740 with a short glossed run. Not worked.
- **I/9/26 (R0003635, Jan-Jun 1741, catalogue 2247).** Images 8, 54, 100, 240, 286: Swedish despatches with glossed
  runs (second code). Image 147: Lit. A, worked (Lit. A, below).
- **I/9/27 (R0003636, Jul-Dec 1741, catalogue 2248).** Image 8: glossed Swedish runs. Images 49-52: the bare French
  copy of the exchange with Castellane, about 2,000 groups over seven pages; 49 and the left page of 50 worked
  here, the right page of 50 and 51-54 contributed (the Castellane exchange, below). Image 93: bare pages. Image 135: partly glossed.
- Catalogue 2241 and 2244 (volumes I/9/23, I/9/28) were not opened in this survey; 2242 (I/9/29) was opened later
  for Lit. B (section "Lit. B of volume I/9/29" below).

## Method

1. Sign conventions (SIGN_CONVENTIONS.md) set in the pass-file headers before any decoding.
2. Two passes per page: pass 1 from bands at 0.6-0.75x of the full-size image, pass 2 from fresh crops at 0.9-1.0x
   (quadrants or halves), disagreements settled on 2x crops. Image 49: 3 disagreements (1638/1688, 1840/1340,
   1583/1505), settled 1688, 1840? and 1585. Image 50: 2 (1670/1678 and a blotted third digit), kept doubtful as 1678?
   and 1613?. Image 147: no digit disagreement; pass 2 added two strokes over 1500 (à); one group kept as 1678?, one
   as 1442?. Honest caveat: on image 147 the gloss is written between the rows and was in view; the digits were read
   before any decoding, and no digit was changed toward the gloss. Images 49-50 have no gloss. One agent did both
   passes (a second agent was not available in this run), so the passes are not fully independent.
3. Key: `key.tsv` of this folder, the hopken1740 key (328 groups; 235 confirmed), unchanged (sha256 c4e208fe...8ef1ac, recorded in FROZEN.sha256).
4. **Held-out test (scripts/heldout.py) on Lit. A**, a page from another volume and in another language than any page
   the key was built on: each run of groups is aligned to its gloss by dynamic programming. **222 of 282 groups (79%)
   give exactly the letters of the gloss at their place; 242 groups are in the key, so 92% of those known.** With the
   key's values shuffled among its groups: mean 33.4, maximum 51 over 200 shuffles. Word codes were compared through a
   fixed list of equivalents stated in the script (tractat=traité, ottporten=Porte, ...); letters normalised (j=i,
   u=v=w, accents dropped).
5. key_1741.tsv (working key) = key.tsv + 24 values read from the Lit. A gloss (status gloss_1741a: 1741 u, 1718 ir,
   1529 che, 1521 y, 1703 va, 1702 us, 1527 qu', 1789 tra, 1769 eur, 1566 plu, 1797 vre, 1283 lu, 1652 ix, 1043 cle,
   1175 qui, 1423 sui, 1712 ir, 1877 fro, 1027 oient, 1442 é, 1439 glé, 1183 ég, 1824 is, 1832 prince) + 2 frozen
   single values corrected on the same gloss (1504 r -> vo, three places; 1840 a -> au/av, two places).
6. The bare letter (the Castellane exchange, below) was decrypted mechanically with key_1741.tsv (scripts/decrypt.py) and read in French;
   every departure is marked, and scripts/check_marks.py rebuilds the decryption and fails on any unmarked departure
   (it passes for all three documents; a tampered reading fails, tested).
7. Consistency check on the bare letter, not a formal held-out test: while first decoding image 49 with the frozen
   key, values for eight groups unknown or odd in that key were proposed from the sense (1741 u, 1718 ir, 1504 vo,
   1529 che, 1521 y, 1703 va, 1840 au, 1702 us) before image 147 was decoded; all eight were then found in the Lit. A
   gloss with the same value. These proposals were noted in the working session, not frozen in a file. Three further
   context values were proposed on the Castellane letter and then recur, with the same value making sense, in the
   reply: 1478 eu (il y a eu, sieur / Dieu), 1452 jo (aujourd'hui / joie), 1605 où (où il / où se trouve).
8. Dan's reading checker (docs/_check_reading.py --file, run in a throwaway worktree of origin/main): clean-sentence
   share 0.909 for Lit. A (10 of 11 sentences), 0.444 for the Castellane letter (4 of 9), 0.615 for the reply (8 of
   13; 0.643, 9 of 14, before the review fix joined two sentences at "auxquels"). It counts each word written as `[?word]` (a context-guessed value) as a hole; the Castellane letter's
   sentences are long and carry 2-4 such words each.

## Word counts (scripts/check_marks.py)

| Document | Cipher words | Verbatim from key | Marked repair | Guessed (context) | Holes |
|---|---|---|---|---|---|
| Lit. A (against the frozen key) | 122 | 84 (68.9%) | 3 | 35 from the gloss (not guesses) | 0 |
| Castellane letter (key_1741.tsv) | 94 | 79 (84.0%) | 2 | 13 | 0 |
| Reply, to foot of 50 left (key_1741.tsv) | 123 | 109 (88.6%) | 3 | 10 | 1 |
| Reply, continued: 50 right to 54 right (key_1741.tsv, marked_reply_oct1741_cont.txt) | 874 | 791 (90.5%) | 19 | 60 | 4 |

Word codes rendered in French (grefwen = comte, storviziren = Grand Vizir, ottporten = Porte, hof = Cour, swerige =
Suède, ryssland = Russie, frankrike = France, fred = paix, tractat = traité) are counted as verbatim. Lit. A: all 122
words are covered by the contemporary gloss; the cipher differs from the gloss in four places (notes in
about_reading_lita_1741.txt).

## Independent review (12 Nov 2026)

An AI language-model agent that took no part in the solve reviewed the 1741 work blind (it was then two folders). It read 92 groups from its own
crops before opening the transcriptions (image 147 rows H05 and the end of H08; image 49 rows L04, L07, L12; image 50
left rows M08, M14): no disagreement, and the two doubtful groups it met (49 L07 1840?, 50 M14 1613?) are the ones
marked. It confirmed that the key applied frozen is byte-identical to origin/main targets/hopken1740/key.tsv, reran
decrypt.py, check_marks.py and heldout.py with the same results, and read each text as sentences against its
translation: Lit. A read, grade A; Castellane letter read in part, grade B; reply read in part, grade B (recorded as
`reading_review` in each profile.json). Fixes made on its findings:

- Reply M03-M04: the change `Au{x/ssi}` (1828 read as "ssi", "aussi") is dropped. 1828 = x is confirmed 5/5 in the
  frozen key, and the mechanical text reads "... au sujet des intérêts de notre Cour, auxquels personne n'est plus
  capable de contribuer dans ce pays [1515] qu'un ambassadeur de France". Reply counts: 109 verbatim (was 108),
  3 repaired (was 4).
- Castellane letter L12: the cipher la-ri-a-[1409]-le gives "lariaille" with 1409 = il, so "le sieur de Laria aille"
  uses one a twice. The second a is now marked `{+a}` in the marked file and the reading. Counts unchanged.
- Lit. A translation: notes that the cipher has "couvre" for "découvre".

The reviewer left `con{ha/grè}s` (1496) as it is: marked, plausible, and listed as open.

## What the bare letter says

Castellane writes that there was a general divan at the Porte that day, after which the Porte's dragoman invited him,
on behalf of the Grand Vizier, to a kind of congress next Sunday at which "Monsieur de Romanzof" (very probably
Aleksandr Rumyantsev, the Russian ambassador) would be present; he asks the Swedes for any reflections on their
interests before "le sieur de Laria" goes to the Porte's dragoman at eight next morning. The reply thanks him for his
generous conduct toward the interests of the Swedish court, announces a visit next evening to set out "nos pensées sur
les intérêts présents de la Suède relatives à la Russie", and begins: in the critical situation of Sweden with Russia
(Sweden had declared war in summer 1741), any accommodation between the Porte and Russia is ... (breaks off).

## Lit. B of volume I/9/29 (catalogue 2242, WAINUT, 12 Nov 2026)

Work of 12 Nov 2026 by AI language-model agents for WAINUT (no human palaeographer or Latinist). It uses this folder's
keys unchanged, so it is filed here (one key, one entry). File names carry the suffix `_litB`.

**Result: read in part.** A bare cipher copy of two pages (494 groups, 169 cipher words), decrypted with `key_1741.tsv`
and read as Latin from the salutation to the address: 113 words verbatim from the signs (66.9%), 13 with a marked change
(74.6% together), 40 resting on values guessed from sense, 3 holes. The other texts of this folder are Swedish and
French; this one is Latin.

### Document

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/29 (Beskickningshandlingar 1736-1746), image series R0003653.

- Image 81, right page: headed "Doupplette" and "Lit. B"; a heading row (B00) and 18 rows of four-digit groups (B01-B18),
  no gloss, no clear words. https://sok.riksarkivet.se/bildvisning/R0003653_00081
- Image 82, left page: the verso of 81 right (the heading at its top is show-through of 81, mirrored); 11 rows (C01-C11),
  ending with a flourish. https://sok.riksarkivet.se/bildvisning/R0003653_00082
- IIIF: `https://lbiiif.riksarkivet.se/v3/arkis!R0003653_00081/full/max/0/default.jpg` (and `_00082`); manifest
  `https://lbiiif.riksarkivet.se/arkis!R0003653/manifest`. Fetched one at a time, 1.6 s apart, User-Agent
  WAINUT-research; no 429, no bot check. Scans are not in git.

The cipher gives the signature "Ibrahim Effendi" (C08) and the address "Excellentissimo Domino Domino A[h]me[t] [1909],
Domino nobis observantissimo" (C09-C11; two letters of the name rest on guessed values and group 1909 is unread). The
pages carry no date; the volume runs 1736-1746, and the profile's year 1740 is an estimate from the subject (inferred). The catalogue entry (vetting of 6 Nov 2026) describes images 79-85 as French cipher; the text of
81-82 is Latin.

Content (translation_litB.md): the writer has explained again and again what the addressee told him about the boundaries
to be marked and about the law and custom for dividing the islands; the "legatus Germaniae" (probably the Imperial
envoy; inferred, the text gives only the title) was astonished and did not know what to answer; the writer expects him
to stop disputing about the islands and to accept everything today or tomorrow, "because it cannot be otherwise"; he
was given leave to call on the addressee but was summoned early and kept at the Porte until evening, and asks to be
excused. If the islands are those of the Danube and Sava, this is the frontier settlement after the Treaty of Belgrade
(1739); that is an inference and was not checked.

### Key

Both keys of this folder, unchanged: `key.tsv` (the frozen key: 328 entries, 329 lines with the header; sha256
c4e208fe...8ef1ac, as in FROZEN.sha256) and `key_1741.tsv` (the work key: 352 entries, 353 lines; key.tsv plus 24 values
and 2 corrections from the Lit. A gloss; sha256 865cbb5e...036d2d7e). No value was added to either file from Lit. B.

Values proposed from sense for groups that are in neither key are written `[?x]` in the reading. 31 distinct groups
are guessed, at 46 places; none of them is given two different values. Ten groups recur: 1773 qua (5 places: quae x2,
qualis, quasi, quamprimum), 1186 quo (3: quod x3), 1103 um (3: iterum, desiderium, vacuum), 1452 io (2: responsio,
responsionem), 1152 pt (2: acceptaverit, acceptare), 1462 spu (2: disputatio, disputabit), 1401 ip (2: ipsi, ipse),
1306 o (2: debeo, maneo), 1632 t (2: dederant, A[h]met), 1056 mu (2: communicabo, quamprimum). 21 occur once: 1866 ne,
1539 sue, 1547 stri, 1238 super, 1724 sci, 1261 de, 1530 ld, 178? tra (the last digit is in the torn edge; 1789 = tra in
key_1741.tsv), 1307 ul, 1038 aver, 1406 se, 1885 no, 1353? me, 1619 jus, 1682 t, 1567 venia, 1286 ig, 1336 sca, 1468 gnu,
1656 pri, 1640 h. One group that is in the key, 1067 (the word code ryska), is read as the syllable rna in "hesterna";
the sense is sure but the value is a guess, marked `{ryska/?rna}` and counted as a guess.

Marked changes of key values (13 words): 1461 fi read ni twice (Germaniae, omnia; fi is right in confiniis x2 and
fieri; 1451 = ni, a 5/6 slip is possible); 1471 ga read ia twice (jam, licentiam; key_1741.tsv already records ja once
for 1471); 1602 wa read ut; 1825 att read at (respondeat); 1128 ce read l (vel; 1128 = ce in every ex+ce+l+en+ti of this
letter, so probably a slip of the encipherer); 1802 up read op (opus); 1834 ba read pe (vesperas); 1561 ge read to (toto); and three
letters added with no group: {+di}xit, soe{+p}issime, {+i}d est. Two further changes sit in words counted under other
headings: 1013 ma read ac in acceptaverit (counted as guessed; 1031 = ac, a transposition?), and the B09 pair
`{sla/...} {ce/...}` (counted as a hole). The word code 1516 ottporten is
rendered Porta and counted as verbatim, as in the 1741 pages.

### Transcription

SIGN_CONVENTIONS_litB.md was written before any digit was read. Each page was transcribed twice on different crop grids
(pass 1: 4 bands x 2 halves at about 1x; pass 2: 3 bands x 3 columns at 1.25x), digits only, without the key.
Disagreements: 2 in 494 groups (B15 g6 1353/1383 -> 1353?; C02 g15 1135/1136 -> 1135?), settled as far as possible on
2.5x crops. B09 g18 is 178? (last digit in a tear). Caveats: one agent did both passes, so they are not fully
independent; image 82 was transcribed after the decryption of image 81 had been seen.

**Two groups corrected after the blind review** (both passes had the first reading; the reviewer read the image):

- C10 g4: 1624 -> 1024. At 4x the second digit is a 0 with a short tail, without the tall looped ascender this hand
  gives every 6 (1632 and 1764 in the same row). 1024 = mi, so "Domino" is now verbatim (it was the repair
  `Do{puissance/mi}no`).
- B15 g16: 1496 -> 1495?, kept doubtful. The last digit has the closed bowl and top flag of this hand's 5 (as in 1655'
  of the same row). 1495 = ho (as in B13 "hodie"), so the word is now verbatim (it was the repair `{ha/ho}die`).

Both corrections are noted in transcription_litB.txt and transcription_litB2.txt; the pass files are left as written.

### Held-out figure

There is no gloss on these pages, so no blind test is possible. What can be measured: the frozen key (`key.tsv`) was
built from another volume and another language (the Swedish despatch, vol. I/9/21) and never saw these pages. Applied
unchanged (`scripts/heldout_litB.py key.tsv transcription_litB_all.txt marked_litB.txt`), it knows 434 of the 494 groups,
and at **419 of them its value is the one the Latin reading uses (96.5% of the groups it knows, 84.8% of all groups)**;
with its values shuffled among its groups (500 shuffles) the same count has mean 2.0 and maximum 28. Per page: image 81,
269 of 322 groups (83.5%; 95.7% of the 281 it knows; shuffled mean 1.3, maximum 21); image 82, 150 of 172 (87.2%; 98.0%
of the 153 it knows; shuffled mean 0.7, maximum 8). This is a consistency figure, not a blind test: the reading was made
with the key in view. In addition, five values that `key_1741.tsv` took from the Lit. A gloss (1175 qui, 1702 us, 1703 va,
1283 lu, 1504 vo) occur 13 times here, and at 13 of the 13 places they give the value the Latin reading uses;
`scripts/check_marks_litB.py` run against `key.tsv` instead of `key_1741.tsv` fails at exactly these 13 places.

### Reading and word counts

decryption_litB.txt is the mechanical decryption with key_1741.tsv (`scripts/decrypt_litB.py`). marked_litB.txt is the
reading piece by piece; `scripts/check_marks_litB.py` rebuilds the decryption from transcription_litB_all.txt +
key_1741.tsv and passes ("OK: no unmarked departure"); an unmarked change fails it (tested). reading_litB.md gives the
Latin sentences with the marks, translation_litB.md the English with the same holes. The `_litB` scripts are copies of
this folder's decrypt.py and check_marks.py with three additions, so that the existing scripts are left unchanged: a
group with a lost digit (178?), `{x/...}` (key value gives no sense, counted as a hole) and `{x/?y}` (key value replaced
by a guess, counted as a guess).

| Page | Cipher words | Verbatim from key | Marked change | Guessed (context) | Holes |
|---|---|---|---|---|---|
| Image 81 right (B00-B18) | 112 | 69 (61.6%) | 11 | 30 | 2 |
| Image 82 left (C01-C11) | 58 | 45 (77.6%) | 2 | 10 | 1 |
| Lit. B, whole | 169 | 113 (66.9%) | 13 | 40 | 3 |

One word ("Excellentiam", B18-C01) runs across the two pages and is counted on both in the per-page rows. 4 words contain
a doubtful digit (1353?, 1135?, 178?, 1495?). The 3 holes are [1463] (B17), [1909] (C10) and one two-group word in B09.

Dan's reading checker (`docs/_check_reading.py --file`, origin/main 65cdcd9d5, in a throwaway worktree removed after):
reading_litB.md, language detected Latin, 23 sentences, 8 clean, **clean share 0.348**; translation_litB.md 25 sentences,
22 clean, 0.88. This is below the checker's 0.45 line. Two diagnostics, not the submitted reading:
`work/litB_reading_recurring_unmarked.txt` (the `[?]` mark dropped on the ten recurring guessed values, which hold at
every place, and kept on the 21 single ones, as CONTRIBUTING.md allows) scores 0.391 (9 of 23); `work/litB_reading_unmarked.txt`
(every mark dropped) scores 0.538. The submitted reading keeps all marks, because the recurring values are not confirmed
by a contemporary text. The checker's Latin word list lacks several ordinary words of this letter (among them
excellentiam, maneo, explicavi, respondebit, vesperas, obsequia), so it understates the reading; the state rests on the
reviewer reading the sentences (below). We propose "read in part" because the verbatim share (66.9%) is far below 95%
and 40 words rest on guessed values; the true holes are 3.

### Independent review (12 Nov 2026)

An AI language-model agent that took no part in the solve reviewed Lit. B blind. It copied seven rows from the image
before opening the transcription (B05, B08, B12 and B15 on image 81; C06, C09 and the first part of C10 on image 82;
about 115 groups): 2 disagreements, both corrected above (C10 g4, B15 g16); the other doubtful groups it met (B12 g18
1401, B15 g6 1353?) agree. It reran decrypt, check_marks and heldout with the solver's results, confirmed that both
keys are byte-identical to this folder's `key.tsv` and `key_1741.tsv`, and read reading_litB.md as Latin sentences
against translation_litB.md: "real Latin chancery prose" that follows through from the greeting to the address; grade
B, read in part. Of 10 units (greeting, 7 sentences, signature, address) it counts 9 clean if only true holes count,
1 if every `[?x]` counts as a hole, and about 4 if the consistently recurring guesses are taken as read. Fixes made on
its findings: the two digits above; `{ryska/rna}` reclassed as a guess (`{ryska/?rna}`); counts and the checker figure
updated. Its other doubts are listed in the gaps below.

### Prior art (checked 12 Nov 2026)

Catalogue entry: known.py, DECODE (Nordic dump), Tomokiyo and Lasry, 4-6 Nov 2026, nothing found. Two web searches on
12 Nov 2026 ("Ibrahim Efendi" Latin letter, Swedish envoy, Constantinople 1740, Danube islands, Belgrade treaty;
"Ibrahim Efendi", Höpken, Carlson, boundary commission): background only, on the delimitation of the frontier across the
Danube islands after the Treaty of Belgrade. No edition, printing or decipherment of this letter found.

### Collision check

12 Nov 2026 at the start and before finishing, and again on 13 Nov 2026 when packaging: origin/main and GitHub main
65cdcd9d5 (12 Nov 21:56 UTC). targets/ has hopken1739 and hopken1740 only for this legation; no target, note or PR names
catalogue 2242, Ibrahim Effendi or the Lit. B pages; R0003653 and I/9/29 occur only in the sweep and vetting files of
research/ (sweep D, vetting n05). Open PRs (#391, #494-#500): none on Höpken or Diplomatica Turcica. No collision.

### Files added for Lit. B

SIGN_CONVENTIONS_litB.md; transcription_litB.txt (image 81, with _pass1 and _pass2), transcription_litB2.txt (image 82,
with _pass1 and _pass2), transcription_litB_all.txt (both pages, the file the scripts use); decryption_litB.txt,
marked_litB.txt, reading_litB.md, translation_litB.md; scripts/decrypt_litB.py, check_marks_litB.py, heldout_litB.py,
pairs_litB.py; work/litB_reading_unmarked.txt and work/litB_reading_recurring_unmarked.txt (checker diagnostics).
Rebuild from this folder (standard library only):

    python scripts/decrypt_litB.py key_1741.tsv transcription_litB_all.txt decryption_litB.txt
    python scripts/check_marks_litB.py key_1741.tsv transcription_litB_all.txt marked_litB.txt
    python scripts/heldout_litB.py key.tsv transcription_litB_all.txt marked_litB.txt

## The Khan of Crimea's letter, volume I/9/28 (catalogue 2244, WAINUT, PR #503)

Work of 12 Nov 2026 by AI language-model agents for WAINUT (no human palaeographer). It was filed as `hopken1742` and folded
into this folder at the integration of 13 Nov 2026, because its frozen key is `key_1741.tsv` of this folder byte for byte
(sha256 865cbb5e...036d2d7e, recorded in FROZEN.sha256; one key, one entry). File names carry the suffix `_khan1742`; its
working key is `key_1742.tsv`.
In the moved files (decryption_khan1742.txt, marked_khan1742.txt, about_reading_khan1742.txt) the name `key_frozen.tsv` means
`key_1741.tsv`; they are the contributor's files and are left as written.

**Result: read from its contemporary gloss; not read from the key alone.** The document carries a French decipherment of the
time over its groups, like Lit. A of 1741, so it is the key's test and a glossed page, not a bare document, and is not in the
headline share. Against the frozen key alone: 256 cipher words, 205 verbatim (80.1%), 23 with a marked repair, 28 whose groups
the frozen key lacks and which read only from the gloss, 0 holes (verbatim plus repaired 228, 89.1%).

### Document

Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/28, "Brev till kanslipresidenten, 1742" (R0003637), images 227, 228
(an opened leaf, two pages on one image) and 229. Headed "Lit: A. Extrait de la Traduction de la Lettre du Chan de Crimée
à Sa Majesté le Roy de Suede", endorsed "Bil. till Carlsons desp. till Kanslipr. d. 10/21 Maj 1742". 614 code groups (161
distinct) in 60 cipher rows with clear French phrases between them; 602 groups stand under the gloss (row B07, 12 groups,
has none). A contemporary hand struck the groups through and wrote the French over them. The extract ends "au commencement
du mois de mai 1742". The Khan writes to the King of Sweden after his arrival at the Porte: the Swedish-Ottoman defensive
alliance has not been carried out only because the Porte has to fortify its frontier with Persia; aid promised to friends
depends on circumstances, so aid to Sweden is difficult; but the Empire values Sweden's friendship and will give "tout le
secours qui peut dépendre d'elle dans les circonstances présentes". The war with Russia of 1741-43 is the probable
background (inferred from the date; the letter names no war). Images:
https://sok.riksarkivet.se/bildvisning/R0003637_00227 (_00228, _00229); IIIF
`https://lbiiif.riksarkivet.se/v3/arkis!R0003637_00227/full/max/0/default.jpg`. No scans in git.

### Key

`key_1741.tsv` unchanged (352 entries); two groups above 1900 occur here, 1903 (Perse) and 1913 (Chan), word codes like 1902
Tessin and 1915 Reis Effendi. Of the 161 distinct groups 135 are in the key (584 of 614 occurrences). `key_1742.tsv` is the
working key (373 entries): the 352 plus 21 values from this gloss (1913 Chan, 1903 Perse, 1121 cri, 1428 mée, 1628 roy, 1126
quo, 1286 Sa, 1336 sçau, 1239 vra, 1029 gu, 1564 ance, 1638 ns, 1727 ap, 1605 où, 1816 vent, 1522 t, 1407 faire, 1762 pa, 1174
mo, 1261 de, 1281 de) and one correction (1324 pp to et, at four places). No value of `key_1741.tsv` changed.

### Transcription

SIGN_CONVENTIONS_khan1742.md first. Pass 1 on bands at 0.72-0.8x, pass 2 on half-width crops at 1.4-1.5x with 3x zooms, digits
only, one agent for both (not fully independent); the gloss was in view but read afterwards (gloss_khan1742.tsv), before any
decryption. `transcription_khan1742_blind.txt` is the key-blind reconciled text. **Pass 3 (after the first decryption, key-
assisted):** this hand writes 8 with an open z-like top and a looped foot, so it looks like a looped 2; 23 groups on images 227
and 229 whose value broke the sense were re-read as 8 (22 as 2 to 8, one 7 to 8; list in the header of
transcription_khan1742.txt); the rule was added to the conventions before image 228 was transcribed. 22 of the 256 cipher
words rest on one of these re-reads. 14 cipher words contain a doubtful digit.

### Test (scripts/heldout.py, on the key-blind transcription)

Each run is aligned to its gloss by dynamic programming. **487 of 602 glossed groups (81%) give exactly the letters of the
gloss; 554 of them are in the key, so 88% of those known.** Shuffled keys (300): mean 63.2, maximum 103 (the integration, 100
shuffles: mean 62.8, maximum 103). Images 227 and 229 only (before the 8 rule): 214 of 282 (76%), shuffled mean 29.0, maximum
50. On the pass-3 text 507 of 602 (84%), not held out. This is the second test of the frozen key outside volume I/9/21, after
Lit. A (222 of 282). Statistical check (docs/_validate.py on validation_khan1742.tsv, scripts/validation_pairs_khan1742.py;
the 30 groups not in the frozen key left out): 584 read tokens, 135 types, fr-1600-letters, reading -2.075 per letter,
random keys -3.633 (z 13.0), best key annealed onto shuffled text -2.453; verdict pass (reproduced at the integration).

### Reading and counts

decryption_khan1742.txt (scripts/decrypt.py), marked_khan1742.txt (scripts/check_marks.py with key_1741.tsv: no unmarked
departure), reading_khan1742.md (French), translation_khan1742.md, about_reading_khan1742.txt (where the cipher and the gloss
differ). Strict counts: 256 cipher words; 205 verbatim from the key (80.1%); 23 repaired; 28 gloss only; 0 holes. Clear words
between the groups are not counted. Dan's checker: reading_khan1742.md clean share 0.900 (27 of 30 sentences; the misses are
period spellings), translation 0.912. An AI reader graded the reading A (all five paragraphs hold) on the contemporary gloss.

Independent review (12 Nov 2026, AI agent): copied 96 groups of 8 rows (A05, A06, A09, A13, C13, D11, B06, B12) from its own
crops before opening the transcription: every group agrees; the ambiguity it met is the looped 8 against the looped 2, whose
pass-3 re-reads it judged plausible but key-assisted. It re-ran decrypt.py, check_marks.py, heldout.py and found no reference
to R0003637 or Crimea elsewhere in this folder.

### Open pieces of this document

- 14 repairs against confirmed key values are not settled (some probably misread digits: 1270 el for "fâ", 1233 i for "pe"
  and "pi", 1248 m for "té", 1732 gli for "f", 1759 ga for "nt", the five groups of "frontières"; others the encipherer's
  slips: 1526 negociation for "sion", 1156 re for "im", 1500 1500 1757 for "avons") - blocker: open-codes.
- Group 1226 (2 places) is read with two values ("V" of "V. M." from the gloss, "comm" in the last lines); 1224 is "is" in one
  place and "x" in another; neither is in the key - blocker: open-codes.
- 22 verbatim words rest on pass-3 re-reads of the looped 8 - blocker: illegible.
- One agent made both passes and every reader was an AI agent - blocker: needs-physical-access.

### Not part of this document

The rest of catalogue 2244 (the bare runs at images 198, 246, 342 and others in the catalogue's sample, glossed passages at
29, 86, 114, 397, 539) was not opened in this round. Image 482 (Carlson's despatch of 22 Sept 1742, three Swedish-glossed
blocks, and a "Lit. A" on Lanmary's letter to Castellane) is in another code: its groups run to 2959 and "Castellane" is 1531
1733 1442 1034 1182, which this key does not give. The Khan's original letter, in Turkish or Tatar, may survive among the
Turcica in Riksarkivet (a possible crib for the sense; not checked); a 2002 study of Crimean Tatar letters to Sweden (Pis'mennye
pamyatniki Vostoka 8) was noted and not opened.

### Prior art and collision (12-13 Nov 2026)

Catalogue entry of 4 Nov: known.py, DECODE (Nordic dump), Tomokiyo and web searches, nothing. One web search of 12 Nov (the
Khan's letter to the King of Sweden, 1742, Porte, secours, défensive): no edition or decipherment. targets/ had only
hopken1739 and hopken1740 for Höpken (13 Nov, origin/main 65cdcd9d5); no PR or issue on Höpken, Crimea, Khan, Carlson,
R0003637 or 2244 except the merged #236, #300, #458, #459 and Dan's #379.

### Files added for the Khan's letter

SIGN_CONVENTIONS_khan1742.md; transcription_khan1742.txt (pass 3), _pass1, _pass2, _blind; gloss_khan1742.tsv;
decryption_khan1742.txt; marked_khan1742.txt; reading_khan1742.md; translation_khan1742.md; about_reading_khan1742.txt;
key_1742.tsv; validation_khan1742.tsv; scripts/validation_pairs_khan1742.py (the decrypt, check_marks and heldout scripts
were identical to this folder's). Rebuild from this folder (standard library only):

    python scripts/decrypt.py key_1741.tsv transcription_khan1742.txt decryption_khan1742.txt
    python scripts/check_marks.py key_1741.tsv transcription_khan1742.txt marked_khan1742.txt
    python scripts/heldout.py key_1741.tsv transcription_khan1742_blind.txt gloss_khan1742.tsv 300

## Decrypt audit, 16 Nov 2026

The decrypt audit (`research/decrypt_audit/`) applied the key files to each transcription and compared the letters
with the published text (case, accents, u/v and i/j/y folded). Its figures, words departing of words compared: the
despatch of 1740 621 of 1,795; Lit. A 17 of 128; the Castellane letter 9 of 83; the reply 19 of 109; Lit. B 16 of
161; the Khan's letter 88 of 279; together 770 of 2,555. No key, transcription or reading file was changed, so the
figures are the same after. The causes were checked file by file with read-only snippets (no script of this
folder was run).

**The despatch of 1740.** `reading_sv.txt` is not the key applied to the groups: it is the chancery decipherer's
Swedish, the gloss column of the word pairs, and `key.tsv` holds one value per group, the most frequent piece
(section "Key and tests"). Rebuilding `transcription.txt`, `decryption.txt` and `reading_sv.txt` from the
`wordpairs_*.tsv` files and `key.tsv` gives the three files byte for byte (first line apart), so nothing in the
reading was altered after the pairing. Of the 1,387 confident cipher words (K lines), 1,092 are letter for letter
what `key.tsv` gives and 295 are not:

- 172 where the pieces of the pairing are the key values and the clerk's spelling differs: 58 by a doubled letter
  only (1372 1125 ti-l, gloss "till"), 11 by a/e only (1173 1251 go-de, gloss "goda"), 103 otherwise (1450 alliance,
  gloss "alliancen"; 1251 1578 1633 1066 de-fe-ns-iv, gloss "defensive"). The code does not write doubled
  consonants or separate a/ä/å/e, as the headers of the pairs say.
- 116 where the piece paired at that place is not the key's majority value (176 group occurrences; the commonest:
  1825 paired "at" 37 times, key "att"; 1441 "m", key "mm"; 1159 "gen", key "gon"). The `other` column of `key.tsv`
  carries these variants; the audit reads the value column only.
- 7 where both differ (326 r01 1415 1253 si-ste, gloss "sidsta").

The rest of the audit's figure comes from the 224 clear-text units and the 11 bracketed doubtful words that
`reading_sv.txt` interleaves with the cipher words, which its alignment cannot always set apart. Five group
occurrences are not in the key, as already recorded. No letter was changed without a mark; the reading is the
contemporary decipherment, as its first line says.

**The five documents of 1741-1742.** Each has a `marked_*.txt` that gives every piece group by group. Compared here
with the transcription and `key_1741.tsv` (`key.tsv` for Lit. A): every piece written plain is the key value of its
group, every other piece is marked `{x/y}`, `[?y]`, `{+y}` or `[1234]`. The audit's departures are of these kinds:

- Word codes rendered in the language of the text (`{ottporten/Porte}`, `{tractat/traité}`, `{grefwen/comte}`,
  `{swerige/Suède}`): stated in "Word counts" above, marked in the `marked_*.txt` files, printed without a mark in
  the `reading_*.md` files.
- Values guessed from the sense (`[?eu]`, `[?qua]`), kept out of the key files on purpose and marked in the readings
  of the three bare documents.
- Clear passages («...») and the stroke `'` after a group, which the audit's tokeniser does not know (it reports the
  key as covering 78-81% of the tokens; of the groups, `key_1741.tsv` lacks 0 of 282 in Lit. A, 14 of 205, 11 of 269
  and 47 of 493 in the bare documents, and `key_1742.tsv` lacks 7 of 614 in the Khan's letter).
- Spelling normalised in `reading_*.md` against the marked file, with no mark, about 28 words: a doubled consonant
  (ex-ce-l-en-ti printed "Excellentia" six times in Lit. B; in-su-po-r-ta-ble-s "insupportables"; ca-ste-la-ne
  "Castellane"; ac-co-mo-de "accommodement"; di-f-er-e-ns "différens"), a dropped one (att-ten-da-nt "attendant"),
  in-te-re-st-s printed "intérêts" twice, che-s "chez", dro-gue-ma-n "drogman", pre-skrif-re "prescrire".
  `about_reading_khan1742.txt` says "spelling as in the cipher, accents added", which these few words contradict
  (vo-lo-nt'-s "volontés", pre-sse-s "pressées").
- In `reading_khan1742.md` the repairs are not marked in the text: 18 words carry 21 changed values (`{el/fâ}`cheuse,
  `{ur/fr}{n/on}`ti`{ig/è}{es/res}` "frontières", do`{ga/nt}`, no`{ra/tre}`, `{cke/mai}`) that only
  `marked_khan1742.txt` shows; seven are in the notes of `about_reading_khan1742.txt`. At A11 the marked file has
  `{re/im}`puter and the reading prints "réputer", the cipher's value. `reading_lita_1741.md` likewise prints the
  35 gloss-valued words without a mark; those values are in `key_1741.tsv`.

Changed: nothing but this section and one step in `profile.json`. Not checked: the digits against the images, the
gloss column of the pairs against the images, and the word counts of `scripts/check_marks.py` (not run).
**Marked on 16 Nov 2026.** `reading_khan1742.md`: 28 marks in 23 words, each checked against the transcription,
`key_1742.tsv` and `marked_khan1742.txt`: 21 changed values in 16 words written `{x/y}` (the earlier count of 18 words
took "frontières" twice and included "réputer", which the reading prints as the cipher has it) and 7 values of groups
that are not in `key_1742.tsv` written `[?y]`, one word each (1122 ce, 1822 and 1224 x in "aux", 1826 com, 1226 V and
comm, 1224 is). No letter changed (the file with the marks stripped equals the file before). A header paragraph was
added to `reading_khan1742.md`, `reading_lita_1741.md`, `reading_castellane_oct1741.md` and `reading_reply_oct1741.md`
and a sentence to the Marks line of `reading_litB.md`: each states the marks, the word codes rendered in French or
Latin, the editorial accents and punctuation, and names the respelt words, which stay unmarked (6, 3, 6, 7 and 6
words, 28 in all, each verified against the marked file). The first line of `reading_sv.txt` now says that it is the
chancery decipherer's text and not the output of `key.tsv`, and names `decryption.txt`; nothing is marked inside it.
`about_reading_khan1742.txt`: "spelling as in the cipher, accents added" now names the six exceptions. The five places
where 1324 is read "et" are not marked: `key_1742.tsv` holds that value as a correction. `scripts/make_texts.py`
rewrites the first line of `reading_sv.txt` if it is run again. Hole rate of `reading_khan1742.md`
(`research/reading_audit/v2_score.py`, fr): 0.003 before, 0.029 after (the new header paragraph is scored with the
text). On the page, "3 have a marked repair" and "23 carry a marked repair" now name the marked files.

## Bare dispatch of 1/12 September 1741: the gloss test, the running text of 90L-92R, the texts and the page (round 37, 10 Dec 2026)

Maintainer session, from the issue #1589 close-out list (items N7, N8). Files in `kvant_1741sep/r37_2026-12-10/`.

- **Context-only values tested (N7).** `test_context_values.py` (output `test_context_values.tsv`) takes the 33 values of his
  provenance file marked context-only (1075 re among them) and the two groups with no value (1473, 1303) and looks each up in
  every gloss this folder holds: his transcription of the glossed leaves R0003636 8 and 134-136 (`glossed_part1/2.tsv`),
  `key_1741.tsv`, `key_1742.tsv` (the Khan's gloss), the Lit. A pairings and 1083 *fle* from the glossed continuation of Lit. A
  (R0003635 image 149 right, reply continuation section). **18 confirmed** (1034 un, 1083 fle, 1135 ad, 1158 it,
  1314 ru, 1329 ck, 1525 u, 1571 dre, 1608 bu, 1678 ve, 1792 slu, 1884 is; with a different cut 1021 nd/inder, 1079 ed/d,
  1738 f/ff, 1863 dro/dr; 1903 *Persien* = the Khan's French gloss *Perse*; 1055 = *gua* in key_1741, which gives
  *guarantie*, the period spelling of his *garantie*); **2 refuted**, each against a key value seen once (1398 sam, key
  *yr*; 1496 gon, key *ha*, and *gre* in *malgre* of the reply continuation); **13 unseen** (1047, 1064, 1075,
  1136, 1280, 1476, 1478, 1539, 1772, 1773, 1775, 1805, 1830) and 1473, 1303 unseen too. None of the 15 unseen groups is on
  his glossed lines, so his leaves 8 and 134-136 cannot settle them: the round 29 and 32 hope that they would is not borne
  out. The words read by the round 32 rule already used the key_1741 confirmations; the test adds three: *Persien* (94R),
  *guarantie* (90L) and *flere* (93R). **Recount: 658 read of 754 words (0.873)**, was 655.
- **Glossed leaves checked.** His transcription of 8L L01-L02 and 135L L01-L02 compared with the images (IIIF 1,100 px): the
  groups agree, except 135L L01 g10, 1318 in his file, which looks like 1013 at that size (not settled). No independent
  transcription of the four glossed images was made here: his 2,019 glossed groups stand as his.
- **Running text and translation (N8).** `make_running_90L-92R.py` writes `reading_00090L-00092R.txt` (his marked words with
  the clear words of his transcription put back in place, one line per cipher line; 507 words, 439 read); the English
  `translation_00090L-00092R.txt` was made here from that Swedish text. 90L-93R is one dispatch; 94R-95L the Grand Vizier's
  answer on a Swedish minister to Persia.
- **Profile and page.** The dispatch (90L-95L, 1,825 groups) is a document and a text in `profile.json`; the headline share
  of the bare documents is now 1,750 of 2,014 words (86.9%). `docs/hopken1740.html`: glance box, readings, counts, open
  items and sources updated, the page title says four bare documents (manifest title changed with it).

## Glossed and bare pairs in I/9/25 (issue #2048, shimakaze-maker, 12-13 Dec 2026)

Two dispatches of volume I/9/25 (R0003628) exist twice, once bare and once with the chancery's interlinear Swedish gloss.
The pairing is the contributor's (with Codex); both pairs were checked against the scans on 13 Dec 2026 (images fetched
from lbiiif.riksarkivet.se at 1600 px and viewed).

- **29 Jan / 9 Feb 1740, four-digit code (the second code):** image 50 (glossed, groups 1156 ... 1869 struck through with
  the Swedish above: rebellion, Wischnakow, Petersbourg) and image 53 (bare) carry the same run of groups line for line
  (1404 1759 1633 1155 1154 1329 1384 1825 ...). Image 53 could serve as a held-out page for this folder's `key.tsv`; not done.
- **9 April 1740, three-digit code:** image 95 (glossed, "Pera i Constantinople 9 April 1740", signed Höpken and Carlson)
  and image 99 (bare; the dispatch runs over 97-99, glossed 93-95): the same run of groups with the same line breaks and the
  same clear Swedish around it. "Grefven Bonneval" stands over `117 500 611 202 877 734` on image 95; image 99 reads
  `117 500 511 202 877 754` at that line (611 against 511 and 734 against 754 are read as handwriting differences, not
  checked at higher magnification). The contributor reports 54 of 55 sampled groups agreeing; about 25 groups across the
  April pair were compared here (all agree except those two), the 54 of 55 was not recounted. The Petersbourg digit is left
  open by the contributor, correctly.

Effect on earlier statements: the survey above, and catalogue 2246's vetting of 6 Nov 2026 (no gloss and no key on 97-98),
were wrong that the three-digit code has no gloss in the volume. Method for any later work on it: read from the existing
decipherment (the chancery's gloss), not a recovered key, unless a key is rebuilt from the gloss and tested on a held-out page.

Open avenues (workable): rebuild the three-digit code of April 1740 from images 93-95; read images 97-99 and the continuation of
the letter with it; test the rebuilt key on another bare page of the volume (image 53 for the four-digit pair, for the
second code). Nothing of this is transcribed or counted in the figures above.

## Remaining gaps

- I/9/25 image 53, 24 unmatched base groups and unresolved names - blocker: open-codes.
- I/9/25 image 53, R06 doubled stroke and function of supralinear 1825 - blocker: illegible.

- 7 words with a value conflict (322 r15 i, 324 l01 Ryska gränsen, 325 l14 bewijs, 326 l01 slutande, 328 r08 försäkra, 328 l09 aldrahögstes, 328 l18 allernådigst) - blocker: open-codes; both copies agree on the digits, the word reads from the gloss, probably slips of the encipherer or a homophone not separated
- 3 words where the split between groups is unknown (327 r06 "1500", 330 l08 willkor, 331 l14 pröfwas) - blocker: open-codes; 1640, 1689, 1771 not fixed
- 1 gloss unread (323 l08, a name over 1313, looks like "v: Haren") - blocker: open-codes; single occurrence, clear in both copies
- A few clear (unenciphered) words are doubtful in the hand (330 l02-03, r02, r03; 321 inserted word) - blocker: illegible
- Context values in the Castellane exchange not confirmed by a gloss - blocker: open-codes; 1026 Monsieur (2), 1286 V[otre] (3),
  1520 cha (2), 1478 eu (3), 1452 jo (2), 1605 où (2), 1339 zo, 1438 f (in Romanzof), 1083 flé, 1056 mu, 1409 il,
  1508 ai, 1581 eux, 1326 ux, 1733 ns, 1747 cri; changed value {ha/grè} (1496, congrès).
- 1515 (reply, M05) unread - blocker: open-codes; one place only.
- "Laria" (49 L12) - blocker: open-codes; la-ri-a-[1409]-le gives one a for two words (marked `{+a}`), or the name is
  "Lari". The reviewer recalls a dragoman family of this name at the French embassy; not checked.
- The 13 guessed words of the Castellane letter - blocker: open-codes; Dan's checker gives 0.444, just under its 0.45
  line, because each `[?word]` counts as a hole. The reviewer reads all four sentences as holding and grades the letter
  read in part (B); if the line is held strictly, "decoded, not read" is the fallback the reviewer names but does not
  recommend.
- Doubtful digits - blocker: illegible; 49 L07 1840? (3 or 8), L10 1227?; 50 M01 1678? (0 or 8), M14 1613? (blot,
  1613 or 1633); 147 H11 1678?, H16 1442? (a figure written below). Kept doubtful on 2x crops.
- Castellane's side of the exchange in the French archives (Nantes, Constantinople embassy series: his correspondence of 1740-47 is listed in the inventory) - blocker: needs-physical-access; the clear originals, if they survive, would be a crib; not searched beyond the inventory entry.
- A human second reader of the digits and the French - blocker: needs-physical-access; both passes of the 1741 transcription were by one agent and every reader so far was an AI agent; the blind review spot-checked 92 groups on images 147, 49 and 50 and the integration about 300, with no disagreement.
- Lit. B, B09: two groups, 1673 (sla, a single value in the key) and 1128 (ce), give no sense ("..., [...] de confiniis"); perhaps "nec", not adopted - blocker: open-codes
- Lit. B, [1463] (B17, "licentiam [1463] hesterna die") and [1909] (C10, after the addressee's name, perhaps a title or a name code) unread - blocker: open-codes; one place each
- Lit. B, the 40 words resting on guessed values - blocker: open-codes; 31 groups guessed from sense at 46 places (10 groups recur and hold at every place, 21 occur once); single guesses carry content ([?super], [?de], [?me] [?jus]sit, [?venia]m, [?aver]); `{ryska/?rna}` in "hesterna" (sense sure, value guessed); they should be checked against a glossed page of this code before they enter a key. Dan's checker gives 0.348, under its 0.45 line, because each `[?x]` counts as a hole; the reviewer reads the letter as Latin sentences and grades it read in part (B)
- Lit. B, `ve{ce/l}` (B13) goes against a firm key value (1128 = ce in every ex+ce+l+en+ti of the letter) - blocker: open-codes; probably a slip of the encipherer, marked
- Lit. B, the addressee "A[h]me[t] [1909]" - blocker: open-codes; two letters rest on guessed values (1640 h; 1632 t, which also gives "dederant") and 1909 is unread. Who the writer and the addressee are is not established, and no identification is proposed
- Lit. B, doubtful digits - blocker: illegible; B15 g6 1353? (3 or 8), B15 g16 1495? (5 or 6, corrected from 1496 after the review), C02 g15 1135? (5 or 6), B09 g18 178? (last digit in a tear)
- Khan's letter (I/9/28 images 227-229): 14 repairs against confirmed key values are not settled (probably misread digits: 1270, 1233, 1248, 1732, 1759 and the five groups of "frontières"; or the encipherer's slips: 1526, 1156, 1500 1500 1757) - blocker: open-codes
- Khan's letter: group 1226 is read with two values ("V" of "V. M." from the gloss, "comm" in the last lines) and 1224 as "is" and "x"; neither is in the key - blocker: open-codes
- Khan's letter: 22 verbatim words rest on pass-3 re-reads of the looped 8 (key-assisted), which a reader could not always tell from a looped 2 - blocker: illegible
- Khan's letter: one agent made both passes, every reader so far was an AI agent - blocker: needs-physical-access
- Group 1286 (gloss Sa in the Khan's letter, one place) disagrees with the sense guess V[otre] at three places of the reply (M02, M08, M15, each before a point and 1465) and with the Lit. B guess [?ig] (C04): the guesses stay guesses and the 1286 of the reply is not confirmed - blocker: open-codes
- Reply continuation (50 right to 54 right, contributed 16 Nov 2026): 63 groups with no key value, most read as marked context guesses, three groups unread (1194, 1096 twice, 1428 in "d[1428]s"), about 20 new guessed values (1000, 1047, 1168, 1223, 1383, 1456, 1519, 1586, 1634, 1746, 1791 and others) - blocker: open-codes; from the sense only; 1083 = fle and 1605 = ou are read from the glossed continuation of Lit. A (R0003635 image 149 right), 1083 and 1678 = ve at two places each, but key_1741.tsv still marks 1678 as mixed (ve 1, we 1)
- Reply continuation: places that do not give the expected word (tecon and insiconer: 1778 con where tenue and insinuer need 1774 nu, digits clear, twice; la l'accommodement), two doubtful digits read by sense (51L-04 g1, 52L-03 g11), 16 doubtful groups (51R-07 g3 1500? over 1300) - blocker: open-codes; misread digits or slips of the encipherer; "mal ha" now reads malgre with 1496 = gre
- Reply continuation: the human check is self-reported and covers eight rows of 157 (50R-05, 51L-03, 51R-07, 52L-03, 52R-13, 53L-11, 54L-17, 54R-04); no second reader of the rest, and not run through _check_reading.py (checker share 0.56 earlier, shape reading) - blocker: needs-physical-access

- Bare dispatch of 1/12 Sep 1741, I/9/27 images 90L-95L (issue #1589, rounds 29, 32, 37): 13 context-only values that no gloss in this folder holds (1539 sw, 1772 scha, 1280 bri, 1773 qua, 1136 sy, 1047, 1064, 1075, 1476, 1478, 1775, 1805, 1830; `kvant_1741sep/r37_2026-12-10/test_context_values.tsv`), 2 refuted against single-witness key values (1398 sam / yr in [?samma], 1496 gon / ha in [?någon]), the groups 1886 1384 1415 and 1496 1282 1809 that give no word in 94R, and 1473, 1303 (no value) - blocker: open-codes; 658 read of 754 words (round 37); none of the unseen groups is on the contributor's glossed leaves 8 and 134-136; the other glossed runs of I/9/25-27 (images 54, 100, 240, 286, 329) would test them and were not opened
- 1741 dispatch: his digits compared with the images only on 90L L01-L02 (round 32) and his glossed transcription on 8L L01-L02 and 135L L01-L02 (round 37; 135L L01 g10 1318 or 1013, not settled at 1,100 px) - blocker: needs-physical-access (a second reader of the digits, as for the other 1741 pages: every reader so far is an AI agent; a full collation on the IIIF images is still to do)

## Not part of this target (not worked)

The following were surveyed or left aside and are not unread pieces of the documents above: (the rest of the Castellane exchange, image 50 right page and images 51-54, is no longer listed here: contributed and integrated on 16 Nov 2026, see the continuation below); the first-code pages of I/9/24 (images 40, 106 glossed, 139 bare; image 40 would be a held-out page for the hopken1739 key) and the glossed second-code runs of I/9/25-27 (images 8, 54, 100, 240, 286, 329, 135), which are the material that would confirm the context values above; the three-digit number code of I/9/25 image 99 (a different system); the continuation of Lit. A beyond image 147; catalogue 2241 (volume I/9/23, not opened) and the rest of 2244 (volume I/9/28 beyond images 227-229: bare runs at 198, 246, 342 and others, glossed passages at 29, 86, 114, 397, 539, not opened; image 482 is in another code); in I/9/29 (catalogue 2242), the pages around Lit. B: images 78-80 (French cipher with clear words; image 79 right headed "2. Lit. [?]"), 82 right (headed "Doublette") and 83-85 (further bare pages), none transcribed, and image 56 (a small-number cipher with a Swedish gloss, another system), not worked. The original (non-duplicate) copy of Lit. B, and any Lit. A beside it, was not looked for beyond images 78-86 of I/9/29; a second copy would be a separate witness that could settle the doubtful digits of Lit. B.

## Escalation

- [x] siblings: images 78-86 of I/9/29 paged at 1600 px around Lit. B (listed under "Not part of this target"); the leaves before and after the despatch opened, its second copy (332-342) used as a control; the four volumes named by catalogue 2245-2248 paged at 1200 px, and the glossed Lit. A page of I/9/26 used as held-out test and key extension for the bare pages of I/9/27
- [x] clear-pages: the gloss is the decipherment on the despatch, on Lit. A and on the Khan's letter (images 227-229 of I/9/28); images 49-50 checked for a gloss or a clear copy (none)
- [x] known-keys: Lit. B read with this folder's key_1741.tsv unchanged, frozen key.tsv held out (419 of 494 groups); not the hopken1739 code (values clash; recognised on I/9/24 but not applied); the stade1710 key does not fit; this folder's key applied frozen to the 1741 pages
- [x] print: two web searches of 12 Nov 2026 for Lit. B (Ibrahim Efendi, the islands, the Belgrade frontier): no edition; web searches of 10-12 Nov 2026, repeated at the integration (Castellane, Höpken, Carlson, the congress): no edition or decipherment; the Nantes inventory lists Castellane's correspondence of 1740-47, which was not opened
- [x] key-rebuild: the despatch's key frozen and tested (235 confirmed values) and extended by 26 values from Lit. A's gloss; for the 1741 bare pages the remaining context values rest on the sense (listed in the gaps, open-codes); the glossed runs that could confirm them are outside this target (above)
- [x] retry: the despatch's doubtful lines rechecked twice (11 remain); 1515 and the doubtful digits of the 1741 pages retried on 2x crops (kept doubtful), and about 300 groups of images 49 and 147 compared again at the integration; 13 Nov 2026: the 21 values of the Khan's letter gloss (key_1742.tsv) tried on the guessed groups of the 1741 pages and Lit. B: 1605 où (two places: the Castellane letter and the reply) and 1261 de (Lit. B B08) agree with the guesses, 1336 sçau does not fix Lit. B's guess sca, 1286 Sa disagrees with the guesses V and ig (see the gaps); none of this was counted, the figures keep the frozen key_1741.tsv


## Image sources

https://lbiiif.riksarkivet.se/arkis!R0003582_00NNN/full/max/0/default.jpg, NNN = 319-342, fetched one at a time; scans/
is git-ignored.

## Image links (1741 volumes)

IIIF manifests: https://lbiiif.riksarkivet.se/arkis!R0003590/manifest , ...!R0003628/manifest ,
...!R0003635/manifest , ...!R0003636/manifest. Images: https://lbiiif.riksarkivet.se/v3/arkis!R0003636_00049/full/max/0/default.jpg
(and _00050; R0003635_00147). Viewer: https://sok.riksarkivet.se/bildvisning/R0003636_00049 , _00050 ,
https://sok.riksarkivet.se/bildvisning/R0003635_00147 . Fetched one at a time, 1.6 s apart, User-Agent
WAINUT-research (scripts/fetch.py); no 429, no bot check. Scans are in scans/, not for git.

## Files added by the 1741 work

SIGN_CONVENTIONS.md (for the 1741 pages); transcription_lita_1741.txt (with _pass1 and _pass2), gloss_lita_1741.tsv,
pairs_lita_1741.tsv, decryption_lita_1741.txt (frozen key), marked_lita_1741.txt, reading_lita_1741.md,
translation_lita_1741.md, about_reading_lita_1741.txt, work/lita_keytsv.txt; for the Castellane letter and the reply
transcription_*_oct1741.txt (with passes), decryption_*, marked_*, reading_*, translation_*, about_reading_*;
key_1741.tsv (the working key: key.tsv plus the 26 gloss values), scripts/gloss_values.tsv. Rebuild from this folder (standard
library only):

    python scripts/make_key_1741.py
    python scripts/heldout.py key.tsv transcription_lita_1741.txt gloss_lita_1741.tsv 200
    python scripts/decrypt.py key.tsv transcription_lita_1741.txt
    python scripts/check_marks.py key.tsv transcription_lita_1741.txt marked_lita_1741.txt
    python scripts/check_marks.py key_1741.tsv transcription_castellane_oct1741.txt marked_castellane_oct1741.txt
    python scripts/check_marks.py key_1741.tsv transcription_reply_oct1741.txt marked_reply_oct1741.txt

scripts/fetch.py downloads the images; crop.py and sheet.py need Pillow and the scans, which are not included.

## Integration check (12 Nov 2026)

Done by the integrating session, not by the contributor.

- **One key, one entry.** `key_frozen.tsv` of both PR folders (hopken1741a, hopken1741b) is byte-identical to this folder's
  `key.tsv` (sha256 c4e208fe3c39689f1dba15fc8635c8d4fc42efd7391280ef6d09d82ae28c8f47, recomputed for all three files), and
  the code is the one of the despatch above. They were folded in here: the files moved with `git mv` (names kept; the working
  key `key.tsv` of the PRs is `key_1741.tsv`; their scripts are in `scripts/`, `make_key.py` renamed `make_key_1741.py`), the two
  near-identical NOTES and the three profiles merged into this NOTES and this profile. The earlier folders are gone.
- **Reproduced.** heldout.py on Lit. A: 222 of 282 groups (79%), 242 in the key (92%), shuffled-key control mean 33.4, maximum 51
  over 200 shuffles; check_marks.py passes for Lit. A, the letter and the reply; make_key_1741.py rebuilds key_1741.tsv (the
  contributor's file has CRLF line endings, otherwise identical); an own decoder written from key_1741.tsv gives the same
  mechanical text of the Castellane letter, including the unknown groups 1478, 1452, 1520, 1026, 1339, 1438, 1083, 1056.
- **Images** (lbiiif.riksarkivet.se, served without a check): R0003636_00049, all 16 rows of the letter and the three first rows of
  the reply, about 215 groups, and R0003635_00147 rows H04-H08, about 85 groups, compared with the transcriptions: no
  disagreement at that reading (the first group of the letter's second row is 1688, as transcribed).
- **What "frozen key" means for the bare pages.** The key applied to them is key_1741.tsv: the frozen key plus 24 values from
  Lit. A's gloss and two corrections (1504 r to vo, 1840 a to au). Of the letter's 205 groups 180 are in the frozen key and 191 in
  key_1741.tsv, with 7 values changed; of the reply's 269, 245 and 258, with 9 changed. The held-out test on Lit. A
  used the key frozen unchanged; the eight values "proposed from the sense before the gloss" (method, step 7) were not
  frozen in a file, so that check is by the contributor's record.
- **Strict share.** The contributor already counted strictly (verbatim words only; guesses, repairs and the hole excluded):
  letter 79 of 94 = 84.0%, reply 109 of 123 = 88.6%, together 188 of 217 = 86.6%; read in part. Lit. A: every word is covered by
  the contemporary gloss (84 of 122 words from the frozen key, 35 from the gloss values, 3 repaired): this is the contemporary
  decipherment checked, not a ciphertext break, and it is not counted in the headline. The despatch is likewise (98.9% of groups
  in confident words). The letter's sentence checker is 0.444 (just under 0.45), the reply's 0.615; the letter reads as French
  sentences to a reader (grade B), so read in part stands.
- **Class.** The target is read in part by its bare pages; method key recovered based on adjacent plaintext (the glosses of the
  Swedish despatch and of Lit. A, then applied to bare pages). Outcome.key is partial (16 context-only groups in the letter and reply).
- The two independent-review paragraphs above are the contributor's. The claims review of the page was done line by line by the
  integrating session; an independent reader is owed.

## Integration check (13 Nov 2026, PRs #503 and #506)

Done by the integrating session after an independent verification (report R7_north). Contributed by WAINUT.

- **Khan's letter folded in.** `hopken1742` (PR #503) used `key_1741.tsv` byte for byte (cmp, sha256 865cbb5e...): one key, one
  entry, so its files were moved here (suffix `_khan1742`, working key `key_1742.tsv`) and its folder removed. Reproduced:
  check_marks (256 cipher words, 205 verbatim, 23 repaired, 28 gloss only, 0 holes), the held-out count (487 of 602 groups,
  shuffled mean 62.8, maximum 103 over 100 shuffles), the statistical check (584 tokens, z 13.0, pass). An own decoder written
  from the key and the transcription gives the decryption of all 60 rows. About 40 groups of rows on image 227 compared with
  the image (Riksarkivet IIIF, no bot check): agree, with the looped 8 against the looped 2 ambiguity as noted (e.g. 1402 or
  1408 at the end of the first run of A04: the image alone does not settle it).
- **Lit. B (PR #506).** Reproduced: check_marks_litB (169 cipher words, 113 verbatim, 13 repaired, 40 guessed, 3 holes), the
  consistency figure (419 of 494, shuffled mean 2.0, maximum 28), own decoder identical on all 30 rows. 44 groups of rows B00,
  B01 and the start of B02 of image 81 compared with the image: 44 of 44 agree. Not compared: the rest of image 81 and image 82.
- **Counts.** Headline share (strict, the contributor's own): the three bare documents, 1,092 of 1,260 words (86.7%; 301 of 386, 78.0%, before the reply's continuation was counted): the Castellane
  letter 79 of 94 (84.0%), the reply 109 of 123 (88.6%), Lit. B 113 of 169 (66.9%). The pooled figure mixes French and Latin and
  three documents of different quality: the page gives the three figures. The Khan's letter and Lit. A are glossed pages and
  are not counted in it. Class read in part (all three below 95%).
- **Gaps.** Several gaps are `open-codes` (guessed values that a glossed page of this code could confirm), which keeps this
  target on the audit's list of workable partials; a retry with the 21 values of the Khan's gloss confirmed three guessed
  places and contradicted four (see Remaining gaps), not counted. The page existed before this round and stays; the
  blockers are the same kind as before, so `Status: in progress` was not set.
- **Stale sentences** of docs/hopken1740.html fixed: headline share and extent, "two bare documents", "four documents",
  "catalogue 2241, 2242 and 2244 were not opened", the glance box, the counts section and the sources.

## Reply continuation (contributed 16 Nov 2026)

Tommy Marshment-Howell (lccompany) sent by email a transcription and reading of R0003636 image 50 right page and images 51-54: 1,961 groups,
running on from "cette dernière puissance es|t très ..." (the foot of image 50 left) to a clear closing on 54 right ("Nous avons l'honneur &c",
"ce 15 de Juillet", "à 3 heures du matin"; no year or signature visible). The date fits the receipt note of 2 Oct 1741 on image 49
(a July letter copied for Stockholm), not checked against an edition. Files: transcription_reply_oct1741_cont.txt (digits; 16 doubtful groups with
alternatives in the header), decryption_reply_oct1741_cont.txt, reading_reply_oct1741_cont.md, translation_reply_oct1741_cont.md,
marked_reply_oct1741_cont.txt, about_reading_reply_oct1741_cont.txt, notes_reply_oct1741_cont.md (every value used beyond the key, two doubtful digits read by sense, the places that
do not fit). The contributor's three crops (gloss evidence for 1605, 1083 and 1762) are not committed (*.png is git-ignored here).

A second email the same day sent the marked file, a corrected reading (seven places where the French followed the reading, not the cipher's spelling), an answer on the
human check and on the gloss, and a recheck of the places that do not fit. At integration the two lines labelled 54R-04 were merged into one in the
transcription and the decryption (check_marks.py keys rows by label), and 51R-07 g3 was changed from 1300 to 1500? (see below).

Checked at integration: 157 rows, 1,961 groups, 1,894 in key_1741.tsv (unchanged), 67 outside it; with 1605 = ou and 1083 = fle, 63 without value.
`python scripts/check_marks.py key_1741.tsv transcription_reply_oct1741_cont.txt marked_reply_oct1741_cont.txt`: 874 cipher words, 791 verbatim (90.5%), 19 repaired,
60 guessed, 4 holes, 15 words with a doubtful digit; verbatim plus repaired 92.7%; no unmarked departure. Together with the first part of the reply the reply is 900 of 997 (90.3%).
The text reads as French sentences and the splice with reading_reply_oct1741.md is exact. What it says: Sweden and the Porte should act together against Russia now;
Russia stalls on its treaty with the Porte; France's guarantee can only work through Sweden; the envoys ask Castellane to press the Porte's ministers and offer
the grand vizier a memorandum.

**The gloss.** 1605 = ou and 1083 = fle are read from R0003635 image 149 right. The contributor says image 149 is the glossed continuation of Lit. A (the gloss on image 147 ends
"mais pour pouvoir", image 148 left begins "tromper la Porte", the treaty discussion runs on through 149 with no new heading); the page looked at here (images 148-149 fetched
16 Nov 2026) is the same French gloss on the same treaty, so the wording is "the glossed continuation of Lit. A, R0003635 images 148-149"; the earlier note that Lit. A is image 147 only
stands for the pages worked here. 1083 = fle stands at two glossed places on image 149 right (under "jusqu'au fleuve Miuss": 1083 1741 1678, and under "fleuve Don": 1083 1741 1678), so 1678 = ve holds there twice; the contributor
adds 1778 1678 1749 = con+ve+n ("convention") on I/9/27 image 93 (a bare Swedish page, not sent, not seen here) and 1083 in "[1083]re andre" there. 1083 and 1678 are candidates for the next key rebuild (key_1741.tsv left unchanged).

**Places that do not fit, rechecked by the contributor on 2x-3x crops.** 51L-03 "tecon" (1242 1778 1500) and 53L-11 "insiconer" (1254 1415 1778 1282): the digits are clear, and tenue and insinuer each need 1774 (nu) where 1778
(con) stands, the same swap twice, perhaps a habit of the encipherer. 52R-13 "mal ha": 1013 1125 1496 with 1496 = gre (the value already changed for "congres") reads "malgre", a second place where 1496 = gre fits. 51R-07 g3: a 5 written over a 3;
read here on the full-size image (R0003636 image 51, row 7: 1248 1227 1500 1408 ...) as 1500 (a), so "le tems a la Russie"; transcribed as 1500? with 1300 (so) kept as the alternative.

**Human check.** The contributor reports having checked eight rows digit by digit against the images, all matching: 50R-05, 51L-03, 51R-07, 52L-03, 52R-13, 53L-11, 54L-17 and 54R-04 (self-reported; recorded as outcome.human_check).

Caveats: about 20 values are new guesses; 1428 is [?ee], [?e] or [?e'] by context, so its value is not fixed by this text; the check_marks.py count is the contributor's marking run here, not an independent one.

## Bare dispatches of 1/12 September 1741, vol. I/9/27 images 93L-95L (issue #1589, Viktor Kvant, round 29)

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1589, 9 Dec 2026**, with a Zenodo deposit
10.5281/zenodo.25009416 (CC BY 4.0; downloaded 9 Dec 2026, SHA256SUMS checked for the files copied; PDF report not
copied). Files in `kvant_1741sep/` (his files in `kvant_1741sep/contributor_kvant/`). His gist could not be reached from
here. Same volume as the Castellane exchange (I/9/27 = R0003636, catalogue 2248), Höpken and Carlson to the chancery
president, dated "1/12 Sept. 1741".

- **Which key.** He rebuilt a 280-group table from the glossed leaves of R0003636 (images 8, 134-136; 2,019 glossed
  groups), without opening this folder. Compared here: it shares 238 groups with `key_1741.tsv` and agrees on 159; most
  of the rest differ only by v/w, å/a, ö/o or by where his EM cut a value (skri/skrif, medbrag/bra). Applied unedited to his
  transcription of images 93L-95L, `key_1741.tsv` gives a value to 579 of the 597 groups and the same Swedish text
  (`kvant_1741sep/decryption_key_1741.txt`, ours and his line by line). **This folder's second code; the dispatches belong
  here.** His glossed leaves 8 and 134-136 are among the glossed runs of I/9/25-27 that "Not part of this target" names as
  the material that would confirm the context values: his table is new key material from them (not filed here: his glossed
  transcription is not in the deposit).
- **Two texts.** 94R-95L (233 groups): the Grand Vizier's answer on a Swedish minister to Persia; Castellane gives leave to
  use "the said person". 93L-93R (364 groups): the Porte's haste to have Azov demolished, Russia dropping the restitution
  of slaves for the imperial title ("en munfull wäder"); the convention means nothing, "hwardera parten hafwa i sinnet at
  bedraga den andra". 93L begins mid-sentence: his later comment (9 Dec 2026, issue #1589) says 90L-92R (6 more bare pages,
  1,228 groups) precede it as one dispatch; those files (gist and a Zenodo v2 "staged") are not in hand.
- **Recount** by the read bar, with values he inferred from the bare text's own context counted as holes unless a gloss
  (his EM table, or `key_1741.tsv` and this folder's notes) gives them: 94R-95L 87 of 98 words (0.888), 93L-93R 140 of 148
  (0.946); together 227 of 246 (0.923). His counts were 93 of 101 and 150 of 154 sure. Context-only values counted as
  holes: 1539 sw (Swensk, twice), 1903 persien, 1772 scha, 1280 bri, 1893 sam (ny in key_1741, confirmed), 1773 qua, 1136
  sy (twice). From key_1741: 1713 grefwen (his hole: "grefwen Castelane"), 1667 dr (ändr[i]ng), 1127 ft (haft, where he
  reads hafwa from context). Readings `kvant_1741sep/reading_*.txt`, translations beside them.
- **His validation** (his figures, not re-run): frozen EM on the held-out glossed leaf 136R, coverage 95.0%, SM 0.771;
  sv18 permutation tests on the bare pages z +7.88 and +9.99. The independent check here is stronger: a key built
  elsewhere, before his work, gives the same text.
- **Not done in round 29:** the transcription was not compared with the images; these two texts are not yet in
  `profile.json` texts or in the headline share (the three bare documents of 1741 above), because the full dispatch
  (90L-93R) is expected; when it arrives, add both as texts, recount the headline and update the page.

Gaps added: the context-only values above (open-codes; the glossed runs of I/9/25-27 would settle them); 1886 1384 1415
and 1496 1282 1809 (two places in 94R that give no word), 1075, 1473, 1303 (no value) - blocker: open-codes.

## Bare dispatch of 1/12 September 1741, all ten pages 90L-95L (PR #1636, round 32)

Files: `kvant_1741sep/r31_2026-12-09/` (`bare_10pages_D.tsv` 1,825 groups; `glossed_part1.tsv`, `glossed_part2.tsv`, his
transcription of the glossed leaves 8 and 134-136; `key_hopken_1741_provenance.tsv`; `reading_10pages_marked.tsv`, 754
words; README, SHA256SUMS).

- **Transcription.** The six new pages 90L-92R (1,228 groups) precede 93L as he said: one dispatch over 90L-93R, then
  94R-95L. Lines 1 and 2 of 90L compared with the image here (IIIF, R0003636_00090): the 24 groups agree with his file.
  Nothing else compared.
- **Replay.** The reading's groups are the transcription's, dispatch by dispatch (the two files order 93L-93R and
  94R-95L differently).
- **Count** (`kvant_1741sep/count_r31.py`, output `.out`). His file: 640 sure, 54 context-only, 16 probable, 19
  supplied, 25 holes. A context-only word is read here when every context-only group in it has a value confirmed in
  `key_1741.tsv` (built from the 1740 glosses before his work) and the key gives the word: 15 such words (*tilrustningar*,
  *underrättelse*, *ordres*, *slut*, *sluta* twice, *sluten*, *uti*, *tyckte*, *upskiuta*, *huru* twice, *andre*,
  *contribuera*, *feck*). **655 read of 754 cipher words (0.869)**; by page 0.83 to 0.90; 93L-93R 133 of 148, 94R-95L 84 of
  99 (round 29 had 140 of 148 and 87 of 98 from his earlier files, where some words were not yet marked). Under the bar:
  read in part.
- **His glossed leaves 8 and 134-136** are the glossed runs this folder's notes named as the material that would confirm
  the context values. Not yet used here to extend `key_1741.tsv`.
- **Not done this round:** the dispatch is not yet in `profile.json` texts or on the page; the readings of 90L-92R need a
  running text and a translation, and the headline share a recount with the whole dispatch. The page is unchanged and
  still describes 93L-95L as in round 29.

## Catalogue 2246, I/9/25, R0003628 image 53 (12 Dec 2026)

Addendum by Andrew Beling (ajbeling), with AI agents. The known second
code gives a partial Swedish reading of this previously surveyed opening.
The two frozen image transcriptions agree on 404 of 405 groups. The
image-backed correction **1034 → 1834** at L03 group 7 yields *uppenbar
rebelion* with the existing table. The 405 baseline groups include 345
confirmed, 36 other mapped and 24 unmatched occurrences. The reading
reports a fear of open rebellion and complaints to the Porte over runaway
slaves. Both edges continue, and the exact dispatch date is open. The
published extensions are compared separately, with repairs marked in the
Swedish and English. See the [image 53 addendum](addendum_image53/README.md)
for transcriptions, figures, limitations, prior credits and replay.

### Transcription doubts on image 53

The image-backed 1834 at L03 group 7 replaces the first witness's 1034.
The raised 1825 at L01 is legible. Its insertion remains tentative.
The R06 doubled stroke is nonnumeric and its meaning is open. See the
[adjudication](addendum_image53/adjudication.tsv) and [mark ledger](addendum_image53/marks_B.tsv).

Checked on 13 Dec 2026 against the glossed copy of the same dispatch on image 50 (issue #2048): 346 of 405 groups agree letter for letter, 375 of the 381 read groups give the same word, and the gloss supplies 23 of the 24 unread groups; R06 group 1 of image 53 reads 1603 on the image. Four conflicts with the base key (1240 twice, 1882, 1659) are recorded, not corrected. See `addendum_image53/gloss50/README.md`.

## Added pages of vol. I/9/26, R0003635 (catalogue 2247, W. Williams, 21 Dec 2026)

Three pages of 1741 that carry no gloss, read with `key_1742.tsv` of this folder. The key is the work of D. Bourdeau and lccompany and is not changed. Each page has its own sub-folder `addendum_2026-12-21_R0003635_<image>/`.

| image | date | groups | words read | state | what it says |
|---|---|---|---|---|---|
| 00109 | early 1741 | 246 | 94 of 98 (95.9 %) | read | The Swedish dragoman is taken to a high Ottoman officer, read as the kiaya, who says the Porte will never ask for the remaining muskets and may soon do Sweden a far greater favour; it is time to settle the thank-you presents. |
| 00157 | early 1741 | 223 | 80 of 86 (93.0 %) | read in part | The Russian ambassador moved up from Silivri without leave; the Porte's dragoman told him to make his entry on Saturday, so that he had no time to bargain over the ceremonial. The dragoman also explains how the negotiation with Count Ulfeld was closed, and passes on Bonneval's word on the French ambassador's pretended illness. |
| 00193 | 6/17 March 1741 | 158 | 57 of 60 (95.0 %) | read | The Russian ambassador still camps outside the city while the Russian councillors press for the ceremonial Count Ulfeld had; the French ambassador is kept back by headwinds and his predecessor is calling in money lent at interest before going home. |

Words with a bracketed part count as holes. Two blind AI readers and a tie-breaker transcribed each page (`transcription_blind_frozen.txt`); every group was then compared with the scan again, and each sub-folder's NOTES.md lists what that changed. The page's own replay reproduces: `python3 docs/_replay.py hopken1740/addendum_2026-12-21_R0003635_<image> --check`. outcome.fraction_read of this target is left as it was; it counts the earlier documents.

The values in each `key_additions.tsv` are marked "glossed" (a contemporary gloss gives them; used by the page's replay.py) or "recovered from context" (bracketed in the reading, not used).

New from this work: **1887 = if**. At the foot of image 00193 the writers cancelled a line of code (1887 1364 1749 ... 1451 1227 1277 1702) and wrote its words above it in clear, "ifrån ... Cagnonis huus". Read from context: 1476 1508 = ki-ai, "Kiaihan", the kiaya, the Grand Vizier's deputy; both values stood already, from context, in other parts of this folder.

### Transcription doubts on the added pages

- 00109: 1507 (R02 g9) - read: 1507; checked: image, decode, transcription; the tie-breaker had 1502 with 1507 as the alternative.
- 00109: 1502 (R01 g2) - read: 1502; checked: image, decode, transcription; the last digit could be an 8; 1508 stands after 1476 on the left page, and 1476 1508 han would be the same title; left as read.
- 00109: 1330 (L01 g5) - read: 1330; checked: image, decode, transcription; gives "wij" where Swedish wants "som" (1300); a clerk's slip as far as the scan shows.
- 00109: 1476, 1508 (L01) - read: 1476, 1508; checked: image, decode, transcription; both readers agree; not in the key.
- 00157: 1662 (L11 g13) - read: 1662; checked: image, decode, transcription; overwritten, 1762 possible (pa in the key, which does not fit); left as read.
- 00157: 1222 (L02 g14) - read: 1222; checked: image, decode, transcription; the tie-breaker noted 1282.
- 00157: 1183 (L06 g11) - read: 1183; checked: image, decode, transcription; gives ég in "égit".
- 00157: 1611 (L01 g2) - read: 1611; checked: image, decode, transcription; both readers agree; not in the key.
- 00193: 1618 (L12 g8) - read: 1618; checked: image, decode, transcription; an ink blot touches the last digit.
- 00193: 1800 (L10 g8) - read: 1800; checked: image, decode, transcription; both blind readers had 1500.
- 00193: 1136 (L11 g3) - read: 1136; checked: image, decode, transcription; both readers agree; not in the key.

### Remaining gaps on the added pages

- 00109: 1476 1508 in [Kiai]han (L01, R01) - blocker: open-codes; ki and ai come from context in two other parts of this folder, not from a gloss.
- 00109: 1694 in förnö[gd] (R02) - blocker: open-codes; value from context only.
- 00157: 1611 (L01, "n[..]tit up ifrån Selivre", a verb of moving) - blocker: open-codes; not in the key and not guessed.
- 00157: 1307, 1530 in [Ul]fe[ld] and 1045 [Bonneval] - blocker: open-codes; values from context only.
- 00157: 1662 in an[na]n, 1243 in repe[te]rade, 1209 in [we]ta - blocker: open-codes; values from context only.
- 00193: 1307, 1530 in [Ul]fe[ld] and 1045 [Bonneval] (L02, L08) - blocker: open-codes; values from context only.
- 00193: 1136 in [sy]sselsatt (L11) - blocker: open-codes; value from context only (also in V. Kvant's table, context only).

## Added 25 December 2026: 4 more bare images (agp1p7)

Transcribed, read and translated by agp1p7 with AI agents, with the key of this folder (images 45, 47 and 54 with a few more values from glossed pages; their key files stand in their addenda). Each PR came as a folder of its own; they are filed here because the code is the same. A word counts as read only if the key gives all of it and it is a word. The headline count of this folder does not include them.

| Image | Date (as given) | Cipher words read | State | Folder | PR |
|---|---|---|---|---|---|
| R0003636_00045 | 1741-07-31 | 153 of 167 (91.6%) | read in part | `addendum_2026-12-25_R0003636_00045-00047/` | #3746 |
| R0003636_00047 | 1741-07-31 | 58 of 63 (92.1%) | read in part | `addendum_2026-12-25_R0003636_00045-00047/` | #3746 |
| R0003635_00158 | early 1741 | 82 of 90 (91.1%) | read in part | `addendum_2026-12-25_R0003635_00158/` | #3809 |
| R0003628_00054 | 1740-02-09 | 99 of 101 (98.0%; 94 by the key alone) | read | `addendum_2026-12-25_R0003628_00054/` | #3812 |

The signs were not compared with the scans in the review: the Riksarkivet image server answered 503. Team CIARA (Claude Opus 5.5, no person; issue #4136, 26 Dec 2026) then copied all 78 groups of the right half of R0003635_00158 from the full-size scan before opening that folder: 76 agree. At 158R_01, group 6, our 1868 stands. At 158R_02, group 3, that copy has a sure 1585 where ours has 1525 (see that folder's NOTES). The transcription doubts are in the NOTES of each addendum.

### Remaining gaps on the images added on 25 December

- R0003636_00045: 14 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003636_00045-00047/NOTES.md`.
- R0003636_00047: 5 word(s) with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003636_00045-00047/NOTES.md`.
- R0003635_00158: 8 word(s) with an open code or not read as the key gives them - blocker: open-codes; The four words with an open code (com[..]nication, [..]s, al[..]sammans, [..]rån), sk[inn]waror, effend[i], ho[no]m, and befred (for befreda). Words split over two lines are counted once. See `addendum_2026-12-25_R0003635_00158/NOTES.md`.
- R0003628_00054: 7 word(s) with an open code or not read as the key gives them - blocker: open-codes; Counted on the key alone; a clerk's decipherment of the same text stands on the duplicate copy, image 51. See `addendum_2026-12-25_R0003628_00054/NOTES.md`.

## Added pages of vol. I/9/26, R0003635 (catalogue 2247, F.-Y. Wang / agp1p7, 25 Dec 2026)

Eight further bare spreads of 1741 (no contemporary gloss on the spreads or adjacent leaves), read with `key_1742.tsv` of this folder unchanged (built by D. Bourdeau and lccompany). Filed in two addendum sub-folders without copies of the key or standalone profiles: `addendum_2026-12-25_R0003635_00110-00159/` (4 spreads, 936 groups, 900 mapped, control z = +7.173, 0/5,000 ties) and `addendum_2026-12-25_R0003635_00192-00200/` (4 spreads, 1,500 groups, 1,448 mapped, control z = +7.695, 0/5,000 ties).

Each image has a continuous Swedish reading joined across line ends (`reading.md`) and a strictly aligned English translation (`translation.md`). A word counts as read only when `key_1742.tsv` gives all of it and it is a real Swedish word; every word containing an open code, bracketed letter, or non-Swedish form counts as a hole.

| image | date | groups (mapped) | words read | state | addendum folder |
|---|---|---|---|---|---|
| 00110 | 14/25 Feb 1741 | 172 (168) | 48 of 62 (77.4%) | read in part | `addendum_2026-12-25_R0003635_00110-00159/` |
| 00111 | 14/25 Feb 1741 | 458 (440) | 139 of 170 (81.8%) | read in part | `addendum_2026-12-25_R0003635_00110-00159/` |
| 00112 | 14/25 Feb 1741 | 252 (238) | 73 of 99 (73.7%) | read in part | `addendum_2026-12-25_R0003635_00110-00159/` |
| 00159 | 21 Feb / 4 Mar 1741 | 54 (54) | 17 of 19 (89.5%) | read in part | `addendum_2026-12-25_R0003635_00110-00159/` |
| 00192 | early Mar 1741 | 457 (433) | 134 of 177 (75.7%) | read in part | `addendum_2026-12-25_R0003635_00192-00200/` |
| 00198 | 3/14 Mar 1741 | 88 (87) | 29 of 35 (82.9%) | read in part | `addendum_2026-12-25_R0003635_00192-00200/` |
| 00199 | 3/14 Mar 1741 | 384 (372) | 130 of 152 (85.5%) | read in part | `addendum_2026-12-25_R0003635_00192-00200/` |
| 00200 | 3/14 Mar 1741 | 571 (556) | 193 of 221 (87.3%) | read in part | `addendum_2026-12-25_R0003635_00192-00200/` |

Both addenda reproduce with `0.0%` unmarked via `python3 docs/_replay.py hopken1740/addendum_2026-12-25_R0003635_00110-00159 --check` and `python3 docs/_replay.py hopken1740/addendum_2026-12-25_R0003635_00192-00200 --check`. `outcome.fraction_read` of this target is left unchanged. Full transcription notes and open-code lists are in each addendum's `NOTES.md`.

The signs were not compared with the scans in the review of #3910: the Riksarkivet image server answered 503.

### Remaining gaps on these eight images

- R0003635_00110, 00111, 00112, 00159: 14, 31, 26 and 2 words with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003635_00110-00159/NOTES.md`.
- R0003635_00192, 00198, 00199, 00200: 43, 6, 22 and 28 words with an open code or not read as the key gives them - blocker: open-codes; See `addendum_2026-12-25_R0003635_00192-00200/NOTES.md`.

## 30 Dec 2026: image R0003628_00054 counted with the gloss on its duplicate

The rule given in PR #4889 (29 Dec 2026): a cipher word counts as read when it is written over the cipher or stands in a clear copy of the same
message. Image 00054 (29 January / 9 February 1740) is bare, but its duplicate, image 00051, carries the chancery's Swedish words over the same dispatch
(`addendum_2026-12-25_R0003628_00054/NOTES.md`, agp1p7, PR #3812).

| count | words |
|---|---|
| by the key alone (maintainers, 25 Dec 2026) | 94 of 101 (93.1%) |
| + *myndigheten, befattar, swensk, commerce, säkra*, from the gloss on image 00051 | **99 of 101** (98.0%) |

- *dristig* (the key gives *drstig*) and *crim* (the key gives *cri*) stay holes: the notes do not quote a gloss for them word for word.
- `clear_words_2026-12-30.tsv` in the addendum lists the seven words with their groups and what the key gives there; `recount_2026-12-30.py` checks the list.
- We opened neither image, so the gloss is taken from agp1p7's notes. The key, the transcription and the reading are unchanged. `fraction_read` does not count this image.
- The other bare images of this folder that stand between 90 and 95 percent have no gloss and no glossed duplicate on record, so the rule does not change their counts.

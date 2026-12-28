# Anthony Morris to James Monroe, Cadiz/Madrid 1813-15: the State Department code with its blocks reversed

Status: read in part (26 Dec 2026: 5,095 of 5,179 cipher words, 98.4%, across the coded copies; 4,900 of 5,180, 94.6%, on the base copies alone); written up 12 Nov 2026 (docs/morris1813.html).

The fifteen Morris texts give **5,095 of 5,179 cipher words (98.4%)**, with 84 holes. The profile counts a letter once across its
coded copies, following No. 27. If only the base copy of each of the three winter letters counts, the figure is **4,900 of 5,180
(94.6%)**, with 280 holes. Each of those three copies falls short of 95% on its own, so the class stays *read in part* and the
three letters are recorded as read in part (maintainers' review of PR #2903, 20 Dec 2026). The table gives both counts.
One hole fewer since 26 December 2026: 981 = *are* (issue #4114; see "The number 981" below).

| Morris text | Base copy | Across the coded copies | Additional evidence |
|---|---:|---:|---|
| [17 December 1813](beling/letters/1813-12-17_Triplicate/reading.txt) | 507/575 (88.2%) | 554/575 (96.3%) | 47 words from M37 |
| [4 January 1814 and proposal](beling/letters/1814-01-04/reading.txt) | 1,821/1,991 (91.5%) | 1,950/1,990 (98.0%) | 120 from C, 3 from A, 7 combining B and C |
| [14 January 1814 and postscript](beling/letters/1814-01-14_Triplicate/reading.txt) | 328/353 (92.9%) | 347/353 (98.3%) | 16 from the Duplicate and 3 from the original |
| Twelve previous texts, unchanged | 2,244/2,261 | 2,244/2,261 | Their existing readings |
| **Total** | **4,900/5,180 (94.6%)** | **5,095/5,179 (98.4%)** | 196 fewer holes, including one punctuation group |

The winter letters come from the US National Archives (NARA), Record Group 59, M31 roll 14. WAINUT found the block reversal
and read part of frame 0039 (PR #114). Andrew Beling and AI agents contributed the period key sheet WE028 and earlier readings
(PRs #200 and #415). The 20 December revision covers the complete despatch and enclosure represented by 0039, adds both
neighbouring Triplicates, and corrects the old frame list. The earlier dates and counts below describe their own stages.
Brice Dudout independently verified the system (PR #570). No claim of previously unknown contents is made.

**For review.** The catalogue originally listed runs of code. By 3 November it had narrowed entry 650 to
Nos. 18, 28 and the despatch on 0220–0221 (Nos. 24 and 25), already covered. We include both Triplicates as further texts
of the same series. Should the December letter also be listed under 650? In these three letters the other coded copies were
consulted at the base copy's holes after decoding. The October review of 0039
applied only to that page; the expanded text and the additions were reviewed as sentences on 20-21 December 2026 (PR #2903, `reading_review` in the profile).

**Reproduction.** Run `python3 word_share.py` in this folder for every hole and `python3 beling/scripts/verify_winter.py`
for the three line-by-line decodes, word-source marks and both counts. Each winter folder has the counted `reading.txt`,
a marked version and a base-only reading. Copy B's isolated [352] is a stop (362) in C, accounting for the one-word
difference. The 130 marks for 4 January include one word, consent, that B already gives under the one-digit slip rule.
C supplies 393 (ent) directly where B has 293. The other 129 marks replace holes.
The two Triplicates mark 66 more words. Every code group comes from a transcription and the values come from
`beling/key/codebook_M97_13_transcription.csv`. Clear copies inform the sense and supply no counted words.

The transcription length counts one group per entry returned by `decode650_winter.load`, excluding clear text. The letters have
845, 3,372 and 536 groups in their base copies, including respectively two, one and zero cut groups. This is a custom
count because of the mixed text and doubt annotations. For these letters `beling/scripts/decode650_winter.py` recognizes numeric
groups with parentheses, a comma or the double stroke, and leaves cut groups explicitly unread. `decode650.py`, hashed in
`beling/SHA256SUMS.txt`, is unchanged. The six pages of copy B are printed in reading
order. Frame 0039 uses the numeric transcription with image verdicts. The earlier transcription with marks beneath the
figures is retained in `beling/frame39/`. The profile uses the complete letter once, keeping the identifier `f0039`.

## Previous readings

The site account dates from 12 November 2026. The sections below retain the history of the earlier readings.

Sections 1 to 6 are the record of the first contribution (27 Oct 2026), which used the table rebuilt in
[`../jqa`](../jqa/NOTES.md) and read frame 0039 at 0.678; the reading of frame 0039 was replaced on 31 Oct 2026
(PR #200, 0.965 of the words).

Since 14 Nov 2026 this folder also holds three letters of Governor William C. C. Claiborne to James Madison of 1805-06
(NARA T260 rolls 7-8), written in a copy of the same code with the same reversed blocks, in `claiborne/` (Brice Dudout,
PR #564 and PR #581; folded in under one key, one entry). The readings follow Jacob Wagner and another State Department clerk as described below. They are separate from the Morris figures. See "Claiborne's letters of 1805-06" at the end.

Catalogue 650. Contributed by WAINUT (https://github.com/WAINUTAI), a Dutch AI company. The work was done with AI
language-model agents. The transcription of frame 0039 was made from the NARA image; a second agent re-read a quarter
of the groups blind against the image and re-tested the block order with its own code.

## 1. The document

- **Source.** NARA RG 59, Despatches from US Ministers to Spain vol. 12 (28 May 1813 - 13 Apr 1816), microfilm M31
  roll 14 ([naId 188606645](https://catalog.archives.gov/id/188606645)). Anthony Morris was the US agent at Cadiz and
  Madrid in 1813-15. Per the catalogue, code runs on frames 0036-0039 (a triplicate, Cadiz), 0050, 0052-0057,
  0124-0125 and 0191-0192, about 3,000 groups in all. Corrected 18 Dec 2026 on the images: 0036, 0037 and the top of
  0038 are another letter, "(Triplicate) Cadiz Friday December 17th 1813" (clear text 0040-0045), included here as its own letter, and
  the lower half of 0038 begins copy B ("(Duplicate)") of the letter of 4 January 1814, which continues on 0039, 0052
  right, 0053 and 0054 left; 0050-0052 left (copy A) and 0054 right to 0057 left top (copy C) are other copies of it. The lower left and right of 0057 and the signature on 0058 belong to 14 January.
- **The page worked here.** [Frame 0039](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M31/M31-014/M31-014-0039.jpg),
  headed "4": 26 written lines, all code except a few phrases written in clear in lines 1-6 ("would induce them to",
  "an offer was made by them", "the intention of holding it", "take place"). It begins and ends in mid-sentence.
  It carries no date itself: the dateline, Cadiz 4 January 1814, is on frame 0038, and the page runs on from it. L1-8 are the end of that cover letter (in clear on M37 roll 2 frames 395-396) and L9-26 the start of the proposal it enclosed (in clear on frames 0059-0060); see `beling/`.
- **No contemporary decipherment** is on the frame, and the catalogue found none in the OCR of the neighbouring
  frames.

## 2. The code and the key

The groups run 1-1600 with marks under some of them, as in the JQA-type syllable codes. The catalogue found that the
signature groups do not match the JQA table (the = 1385) read directly; 285 and 76 are Morris's commonest groups.

**Morris's copy is the JQA table with its blocks of 100 in reverse order.** Each block keeps its inner order:

    Morris 100*i + r  (i = 0..15, r = 1..100)   =   JQA 100*(15 - i) + r

So Morris 1-100 = JQA 1501-1600 (76 of, 1 a, 92 on), 101-200 = 1401-1500 (126 in, 140 it), 201-300 = 1301-1400
(285 the, 284 that, 299 this), ... 1501-1600 = 1-100 (1590 should, 1549 United States, 1521 Minister).

This folder has no code table of its own. `profile.json` names `../jqa/code_table.tsv` as its key file, used unchanged,
together with `block_map.tsv`, the sixteen rows of Morris's block order. `decode.py` reads both. Nothing in `../jqa` is
changed.

**How it was found.**

1. 220 number-to-value tables in the repository (main and the open WAINUT pull requests) were applied directly.
   None fits (best function-word share 0.11). This was done with the solver's working script `score_all.py`, which
   parses every number-to-value mapping in the key, code and pairs files and scores coverage and function words; it
   is not included in this pull request, so this step cannot be rerun from the PR alone. `decode.py --controls`
   reproduces the result that matters: the JQA fit under `block_map.tsv` against random block orders.
2. Constant shifts against the US tables: the JQA table at +1100 stood out (function-word share 0.25 against 0.03
   for the next tables), because one block of 100 lines up.
3. Best offset per Morris block: the busy blocks (Morris 1-300) gave +1500, +1300, +1100, which suggests the full
   reversal.

**What supports each block (corrected by the verification).** The first round said that the per-block best offsets
follow the reversal on their own. That was overstated. On function words alone, the reversed block is the best one
for only **8 of 16** Morris blocks (1-300, 401-500, 601-700, 801-1100). The sparse blocks prefer other offsets. The
other eight rest on the pattern and on context. A context test supports them: for each Morris block, every JQA block
is tried with the other blocks kept as in `block_map.tsv`, and the decoded word pairs touching the block are counted
as word bigrams of Ford, *Writings of J. Q. Adams* vols 3-4 (in `../jqa`). The reversed block ranks first in **15 of
16** blocks (once tied). Morris 701-800 and 1201-1300 rest on only 2 bigrams each. Morris 1501-1600 ranks second (3
bigrams against 4), but reads in context: 1590 should ("should a change in the [Regency] take place"), 1549 United
States, 1521 Minister (ad-Minister-ation). The `basis` column of `block_map.tsv` records this per block.

## 3. Transcription and decryption

- **Transcription** (`morris1813_transcription.txt`): 554 groups in 26 lines, read by eye from the full frame and
  enlarged crops (lines 1-6 and 10-12 in a first pass, the rest in a second). Groups of one word are joined by dots,
  as Morris writes them.
- **Blind re-reading.** A second agent re-read 144 groups (lines 3, 7, 9, 13, 18, 24 in full, parts of 12 and 17)
  without looking at the first transcription: 140 agree (97.2%). The three clear disagreements are applied here:
  L9 **721** (first read 724), L9 **13** (first read 131), L24 **608** (first read 108). Each turns a broken syllable
  into the expected one: dem-o-cre-at-ic (democratic), ad-Minister-ation (administration), am-bass-ad-or
  (ambassador). The second agent read 721 before it looked up the value. This is a blind check on the key. L24 518 may
  be 548; it is left as 518[?]. About 74% of the groups were read once only.
- **Decryption** (`morris1813_decryption.txt`, output of `python decode.py`): each group as morris>jqa=value/grade,
  then the words with their syllables. **506 of 554 groups have a value** in the table. The 48 without one are 36
  distinct groups: open slots of `../jqa/code_table.tsv`, one group out of range (5127) and one cut by the frame edge.

## 4. The reading

`morris1813_reading.md` gives the page as sentences, with every hole marked. It is English, so no translation is
needed. A sample (L9-L10):

> The democratic government of the United States, under the administration of the Frenchified Señor Jefferson [908]
> Ma[d]ison, not only [385] the [?European] war, but also before that England ...

Lines 3-5 (with the clear phrases): "... to counteract any [1577] of the British in that quarter. An offer was made
by them last year to send [1579.401] there under the [1311.1246] of preserving the territory to Spa[in], but probably
with the intention of holding it ..."

**Read in part, and only just.** The page builds sentences in stretches, but there are holes in most sentences.
read_share is **0.678** (`research/reading_audit/v2_score.py`, hole rate 0.322, every open group, context reading and
supplied letter counted). Of the 32 sentence units of the `## Reading` section, 4 are clean (v2_score.py);
`docs/_check_reading.py` over the whole file, notes included, gives a clean share of 0.467 ("marginal"). The main
context readings, all marked `[?word]`: 670 = Floridas (5x, no value in the table; it fits each occurrence: "an integral part
of", "the provinces of both"), force (the table has france), Regency, colonies, Peninsula, overwhelm, importunities,
treason, revolutionary, effect, threatened.

**What the page says.** It deals with Spain's Floridas: a British offer "last year" to send [troops] there under
cover of preserving the territory to Spain, "but probably with the intention of holding it"; a change in the Regency
once the Cortes are organized; the "democratic government of the United States under the administration of the
Frenchified Señor Jefferson [and] Madison"; the separation of Spain's colonies from the mother country; the
insurrection of [West?] Florida and Baton Rouge; the claim that the territory belongs to Spain and was "an integral
part of" the Floridas; something "conceded" concerning "both Floridas" under certain conditions; the treason of a
governor; the ambassador of a revolutionary government. The tone ("Frenchified") suggests Morris is reporting
Spanish charges against the United States. Whose words they are cannot be told from this page alone.

## 5. Controls (`python decode.py --controls`)

On the 552 groups 1-1600 of the frame:

- `block_map.tsv`: coverage 0.917, function-word share 0.353. Identity (no block change): 0.630 and 0.058.
- 20,000 random orders of the 16 blocks: function-word share median 0.062, 99.9th percentile 0.250, max 0.297. The
  reversal beats them all. Most of this signal comes from the three busy blocks, Morris 1-300.
- Per block: function words alone 8 of 16; Ford bigrams 15 of 16 (section 2).
- Repeats: 76 285 (of the) 15 times as adjacent groups (285 occurs 46 times, 76 occurs 28 times); 329.937
  govern-ment 3x; 279.140.608.953 ter-it-or-ty and 126.1295.1018.133 in-sur-rect-ion 2x each as identical group
  strings. (The first round said 25x, and 3x each for territory and insurrection; the third instances need L19 479
  read as 279 and L17 132 as 133, which are plausible but not checked.)
- 364 = JQA 1264: in the Ellis 1839 alignment (open PR #107, `targets/ellis1839/ellis1839_pairs.tsv` there) 1264 is
  the full stop. Here 364 stands where a sentence ends in lines 12, 17, 21 and 24 (once, in line 8, inside an
  unread word). 364.370 occurs 3 times, so 370 (= JQA 1270) may be part of the stop sign.

## 6. Prior work

- The catalogue calls the code unidentified ("a code no table here matches"). The block reversal is not recorded in
  the repository, and we found no publication of it.
- **Not checked, so the content cannot yet be called new:** W. R. Manning, *Diplomatic Correspondence of the United
  States concerning the Independence of the Latin-American Nations* (1925), vol. 3, part XIII "Communications from
  Spain". This page is about the separation of Spain's colonies and an insurrection, Manning's subject; if the
  Department deciphered the despatch on receipt, Manning may print it in clear.
- **Woolfley prints two of the coded passages.** H. L. Dufour Woolfley, *A Quaker Goes to Spain* (2013), read in part
  (pp. 64-66, 74-80, 97-98, 180 and notes on pp. 187-198; Ebook Central page numbers, printed pages not checked), quotes
  4 April and 11 April 1814 on p. 78, citing Dispatches 12 and 13 (notes 30, 32-33). So neither is unpublished.
  Differences from the decode in `beling/`:
  - 4 April: Woolfley "paid in articles", decode "paid in the articles"; "$10,000", "ten thousand dollars";
    "great hope", "great hopes".
  - 11 April: Woolfley "in short time", decode "in a short time"; "Not having the satisfaction", "Not having had the
    satisfaction"; "my discretion", "a discretion"; "in the present circumstances", "under present circumstances".

  The decode's groups at the 11 April places read directly on the image (1 a, 344 had, 1180 under), so he may have
  worked from another text or edited. He also gives the = 285 and last = 157 (p. 65), which fit the reversed key.
  11 May 1814, the coded part of 27 January 1815 and 24 March 1815 were not found in what was read.
- **Dispatch 26.** Woolfley's note 50 (p. 191) calls Dispatch 26 of 27 January 1815 the one dispatch missing from State
  Department files. It is at M31 roll 14 frame 0075, headed "No 26 Triplicate", and its plain text fits his description.
- Three web searches found neither the passage nor a decipherment.

## Catalogue 650: five more letters (Beling, 11 Nov 2026)

Andrew Beling, with AI agents. Five more of Morris's letters to Monroe on M31 roll 14, from frames catalogue 650 left
open, read with the State Department code (WE028, the = 1385) under the block reversal. The key is
`beling/key/codebook_M97_13_transcription.csv`, unchanged since PR #200. Files are in `beling/letters/`, one folder per
letter; the method, scripts and tests are described in `beling/README.md`.

**What the frames are.**
- **No. 18, Seville, 20 September 1814**: 0112-0113 (Duplicate, the base text), 0117-0118 (Triplicate, with the date
  in clear under the coded heading), 0129 (a copy wrongly headed "No 19"; its continuation, 0130, is too dark to read).
- **No. 19, Madrid, 27 October 1814**: page 1 in clear on 0137 (filmed again on 0138; copies on 0146, 0148). The coded
  passage is on 0139, which the catalogue groups with No. 18, with copies on 0147 and 0149.
- **No. 24, Madrid, 30 December 1814**: top of 0220, wholly in code (number and date in the coded heading). Copies on
  0205 and 0196; 0196 has a clerk's decipherment between the lines.
- **No. 25, Madrid, 6 January 1815**: coded paragraph at the foot of 0220 and the top of 0221. Another copy on 0174 is
  deciphered in full by a clerk.
- **No. 28, Madrid, 12 May 1815**: 0209 (Duplicate) and 0210 (Triplicate).

**What they say.**
- **No. 18.** The Inquisition was restored by a decree of July, against the wishes of all the ministers, through the
  king's confessor and the papal nuncio. The Cortes' decrees on the tobacco and other monopolies were repealed. There
  were arrests and discontent, and disturbances at Cadiz. The treasury was being refilled by "benevolences" and forced
  loans. The king had "thrown himself entirely into the arms" of the nobility and clergy. Nothing had changed on Florida
  and Louisiana. A report had the Marquis de Casa Yrujo as the next secretary of state.
- **No. 19.** Page 1, in clear, says Morris came to Madrid on the 9th, after reports of British troops landing in
  Florida, and called on the Duke de San Carlos on the 13th. In code: the duke received him without cordiality and has
  not answered; the press is guarded against anything unfavourable to the government or to the British government,
  and the post office against the introduction of foreign papers.
- **No. 24.** Morris reports, from a source he trusts, that the Council of State is preparing a report to the king
  recommending a declaration of war on the United States over its proceedings on Louisiana and Florida (a report in
  preparation, as he was told; not a decision). 47,000 soldiers and 5,000 officers have
  come back from France as prisoners of war; Spain has at least 160,000 men under arms; two expeditions of ten thousand
  each are fitting out at Cadiz, under Field Marshal "Linan" for Mexico and General "Murillo" for Buenos Aires, to sail
  early in January. Manning vol. 3, p. 1604, names a Field Marshal Linan as commander-in-chief in Mexico at the time of
  Iturbide; "Murillo" is not identified here.
- **No. 25.** In clear, Morris forwards Erving's letter of that day with congratulations "on this happy occasion".
  Woolfley (Ebook Central p. 106) says it was the first report of the peace signed at Ghent to reach Madrid. In code: the
  news, received with great surprise, may change the "intended measures" of his last letter (No. 24); new powers are to
  be sent to Onis; on Erving's instructions Morris has had no communication with the Spanish authorities on it.
- **No. 28.** Things stand as in his letter of 24 March. There has been no communication with the government since
  Erving's letters, but "the glorious result of the expedition against N. Orleans" must have changed the court's views.
  In clear he encloses the government's only public document on the return of the "Ex-emperor".

**Read share.** `beling/scripts/read_share.py` counts coded groups (heading, body and signature), less those unread or
read only by inference: No. 18 0.981 (486 groups), No. 19 0.955 (156), No. 24 0.980 (205), No. 25 1.000 (98), No. 28
1.000 (90). This is a count over groups, set from hand lists of the unread and inferred places, not the
`research/reading_audit/v2_score.py` figure. `v2_score.py` on the text of each `reading.txt` (notes and headers left
out) gives hole rates of 0.029, 0.050, 0.046, 0.015 and 0.012. `docs/_check_reading.py --file` on the same text gives
clean shares of 0.842, 0.917, 0.818, 0.923 and 0.929. On the whole files, notes and headers included, it gives 0.689,
0.610, 0.652, 0.718 and 0.778, because those parts are full of frame numbers, groups and names.

**Tests against the clerks' decipherments.** Share of the clerk's letters matched in order by the decode with key values
only (no mark rules, no context), against 200 shuffled keys:

| Letter | Clerk's copy | Real key | Shuffled best | Shuffled median |
|---|---|---|---|---|
| No. 24 | frame 0196 | 0.904 | 0.342 | 0.215 |
| No. 25 | frame 0174 | 0.945 | 0.343 | 0.201 |

Neither test is fully blind. For No. 24, the 0196 decipherment was not read before transcribing, but the frame was seen
at low resolution while frames were being identified and a few words were glimpsed; the clerk's text, on very dark film,
was read after the decode was made, so that reading may lean toward the decode. For No. 25, the 0174 decipherment had
been viewed before the numerals on 0220-0221 were transcribed; the digits were read from 0220-0221 only, and none was
changed for sense.

**Single readings worth a look.**
- 145 with a stroke (key "June") stands for "relative" in Nos. 18 and 24; the 0196 clerk writes "relative" at the No. 24
  places. 131 (key "into") must be "re" in No. 18.
- 1569 is "December" in the No. 24 heading and "United States" in its body (the clerk: "U States"), the misfit already
  noted on 27 January 1815. Morris's usual United States is 1549.
- No. 18 has 1351 (code 251, "son") with the doubling hook for "soon". This is one more place where Morris 1351 reads
  as son. It bears on the code 251/257 question still open from PR #200 (Daniel Bourdeau's merge comment) and does not
  settle it. `../jqa/code_table.tsv` is not changed here.
- Unexplained: 1457 ("mou") and 1040 ("embass") in No. 18; 572.1101 and 575.1060 in No. 19 (the second left unread);
  1150 in No. 19. The opening 593.813 of No. 24 (shall, R) is unread, perhaps "Sir". [370], the sign after full
  stops, is still unidentified.
- No. 18 113.06: the Duplicate has 1303, the Triplicate 1363; 1363 gives "understanding" and is adopted, a choice between
  copies guided by sense.

**Prior print.**
- *Woolfley.* First searched through Google Books snippets, then on 11 Nov 2026 in the Ebook Central full text (UMD),
  whose page numbers are used here and in section 6. Google's page numbers are 16 lower (Ebook Central 99 = Google 83).
  - **No. 18, pp. 98-99.** Woolfley calls it a "heavily encoded" dispatch. He quotes three of the coded passages and
    paraphrases the Inquisition one (confessor, papal nuncio):
    - "Numerous arrests ... daily becoming more universal": his "more" confirms our "more" (the word was a [?more] until 11 Dec 2026, see "1457 read as more in No. 18").
    - "The king has indeed thrown himself entirely into the arms of those two classes ... previous to the Revolution in
      1808" (his note 71). Our decode has "these" (292) where he has "those".
    - "there does not, I think, subsist a sufficient understanding between the Spanish and the English cabinets to
      render a cordial union between them on this ... very probable" (note 72). Our decode has "sufficiently good" and
      "these or any other subjects". At 113.06 the copies differ (1303/1363), and our choice there was guided by sense.
  - **No. 19, p. 100.** He quotes the sentence on the duke's reception (note 74), word for word as decoded.
  - **No. 24, p. 106.** He quotes the Council of State sentence (note 93), word for word as decoded, apart from an
    ellipsis and "[in preparation]" for "preparing". It has "United States" and "relative", where our reading has
    [?United States] and [?relative]. He also summarizes the 160,000 men and the two expeditions.
  - **No. 25.** On p. 106 he gives the arrival of Erving's news on 6 January, but the coded sentences were not found. Full-text
    searches for "intended measures", "new powers" and "great surprise" found nothing.
  - **No. 28.** Not found ("glorious result": no hit).
  - Yrujo: no hit.

  Woolfley evidently worked from clear copies, probably the HSP Morris papers he cites, so his quotations are an
  independent check on the decode wherever they overlap: they agree, apart from the differences listed under
  No. 18. Parts of Nos. 18, 19 and 24 are therefore in
  print. The searches were by phrase, so a miss does not show that a passage is absent.
- *Manning* (1925) vol. 3: the five passages were not found. Two web searches found nothing more; a Google Books search
  for the No. 24 Council of State sentence found only Woolfley.
- Not checked: *American State Papers*, Foreign Relations; *Papers of James Monroe* vol. 7; the HSP Morris papers.
  None of these passages should be called unpublished or new.

**Limits.**
- One reader for all five letters; no second reading of the numerals or of the readings.
- No `reading_review` when the pull request came in; one was recorded at integration (12 Nov 2026), a model reading, not a person's.
- The two tests are not blind (above), and the other three letters have no contemporary decipherment to test against.
- The unread and inferred lists behind the read shares are a judgment.
- Left unread by the pull request: a wholly coded document on 0115-0116 (deciphered copy on 0169-0170; a further copy on 0201) and three coded lines on 0111. Both were read at integration (see "Integration check").

## Integration check (12 Nov 2026)

PR #415 was verified independently before integration, then integrated; this section records both.

**What reproduced.** The three scripts were read (standard library, no network, no writes) and run. The five
line-by-line decodes are byte-identical; the key hash and `beling/SHA256SUMS.txt` match. A decoder written from the key
CSV alone agrees on all 1,035 groups. The 1,600 rows of the reversal column agree with the block formula. The two
clerk tests reproduce: No. 24 against frame 0196 0.904 (shuffled best 0.342, median 0.215), No. 25 against frame 0174
0.945 (0.343, 0.201). Group counts 486, 156, 205, 98, 90. On the images: all 205 groups of No. 24 agree with frame 0220
at full resolution (the last is 1551 or 1557, as flagged); 13 of 13 on the first line of No. 25; about 110 groups of
No. 18 on frame 0112 and two lines of No. 19 on frame 0139 with no difference. Frames 0113, 0221, 0209, 0210 and the
other copies were not viewed. The statement that the numerals were frozen before decoding is by the contributor's
record: the pull request is a single commit.

**Corrections made.**
- *Unflagged inferences.* In No. 18, "liberal" and "liberality" are decoded li-er-al (780.400.35); in No. 19,
  "approbation" is decoded ap-pro-bat-ad (975.1319.209.13). They are now marked `[?...]` in the readings, like the
  supplied "delay[ed]" and "[going]" already were. `beling/SHA256SUMS.txt` carries the new hashes of the three reading
  files changed (Nos. 18, 19, 24).
- *One counting rule.* `word_share.py` (new, in this folder) counts the coded words of each letter reading and the
  holes among them: an unread group, a guessed `[?word]` or a word with supplied letters is a hole. Output in
  `word_share.txt`:

  | Text | Coded words | Holes | Share | State |
  |---|---|---|---|---|
  | No. 12, 4 April 1814 | 181 | 5 | 0.972 | read |
  | No. 13, 11 April 1814 | 74 | 4 | 0.946 | read in part |
  | No. 14, 11 May 1814 | 157 | 6 | 0.962 | read |
  | No. 17, 21 June 1814 (three lines) | 35 | 3 | 0.914 | read in part |
  | No. 18, 20 September 1814 | 312 | 13 | 0.958 | read |
  | No. 19, 27 October 1814 | 106 | 6 | 0.943 | read in part |
  | Cevallos to Morris, 20 November 1814 | 312 | 12 | 0.962 | read |
  | No. 24, 30 December 1814 | 131 | 4 | 0.969 | read |
  | No. 25, 6 January 1815 | 74 | 0 | 1.000 | read |
  | No. 26, 27 January 1815 | 46 | 2 | 0.957 | read |
  | 24 March 1815 | 779 | 18 | 0.977 | read |
  | No. 28, 12 May 1815 | 71 | 1 | 0.986 | read |

  Frame 0039 stays at 0.965 (Andrew Beling's count by the same rule, PR #200; a recount here gives 353 words, 13
  holes, 0.963). All thirteen texts: 2,631 coded words, 87 holes, 0.967. The contributor's figures for the five
  PR #415 letters, 0.981, 0.955, 0.980, 1.000 and 1.000, are shares of groups (`beling/scripts/read_share.py`), not of
  words. The verifier's word count before the three inferences were marked was 0.965, 0.953, 0.978, 1.000, 1.000.
  The target as a whole is read in part: three texts are under 0.95 and the open places are listed under Remaining gaps.
- *Which readings are new.* Nos. 24 and 25 have a clerk's decipherment on another copy, so there the reading confirms
  an existing decipherment. Nos. 18, 19 and 28 have none on the frames. Woolfley (2013) quotes parts of Nos. 18, 19
  and 24, so nothing is called unpublished.
- *No. 24.* The decode gives: "a report is pre-par-ing by the council of state to H . M . re-com-end-ing a
  dec-lar-ation of war against the [1569] four-nd upon the ground general-ly of our proceed-ing relat-[145] to
  [lo]-is-i-an-a and Florida". Group 1569 is "December" in the key and in this letter's own heading; "United States"
  rests on "our proceedings", on the clerk's words on frame 0196 ("against the U States", read by the verifier after a
  contrast stretch) and on Woolfley's quotation. Morris reports, from a source he trusts, that a report recommending
  war was being prepared: hearsay about a recommendation, not a decision.
- *No. 24, opening.* 593.813 (shall, R) is what frame 0220 has. The letter of 24 March 1815 opens 598.813 (si, R),
  "Sir", so 593 is probably a slip for 598. It stays `[?Sir]`.
- *Profile.* The five PR #200 letters were missing from `documents` and `outcome.texts` and are added; a
  `reading_review` is recorded on every letter text (a model reading at integration, not a person; frame 0039 keeps
  Andrew Beling's); `fraction_read` and `codes_open`, which still described frame 0039 alone, are recomputed.

**Two pieces added at integration** (one reader, the integrating agent; same key and decoder, unchanged):
- *Frames 0115-0116* (`beling/letters/1814-11-20_Cevallos/`, 621 groups) are a copy, headed "Copia", of a note in
  Spanish from Pedro de Cevallos to Morris, dated Palacio, 20 November 1814, spelled out with the syllables of the
  English code. It answers Morris's paper of the 17th: the king resents the conduct of the United States; the
  appointment of Erving does not repair the refusal to recognise the minister Spain sent in 1809; satisfaction must
  begin with that recognition; Morris may still deal with Cevallos on matters between the two states. A clerk wrote
  the Spanish between the lines of the copy on frames 0169-0170, and that copy was seen at reduced size before the
  numerals were transcribed, so the transcription is not blind and the reading confirms a contemporary decipherment.
  One group was corrected after decoding with 0169 in view (1301, particular, first read 1307). The clerk writes
  "elev son" and "ep for" where the sense wants "elevado" and "época": those are slips in the coding. The copy on
  0169 leaves out ten groups that 0115 has ("hecho ahora en ... con igual"). Word share 0.962, with a translation
  (`translation.txt`).
- *Frame 0111* (`beling/letters/1814-06-21_No17/`, 53 groups) is the end of No. 17, Seville, 21 June 1814, nine pages
  in clear: "In the [?present] most unexpected state of things, therefore, I have thought it most [?prudent] to remain
  quiet until I shall have the satisfaction of hearing from you." The coded heading on frame 0107 was read at reduced
  size.

**Print, 12 Nov 2026.** Two web searches found no printed text of the Cevallos note or of the No. 24 sentence. One
result summarises an annotation in the *Papers of James Madison* (Founders Online, Madison/03-08-02-0355): Erving's
letter to Monroe of 4 December 1814 enclosed a copy and translation of Cevallos's note of 20 November to Morris. The
page could not be opened here, so this is not checked.

**Related targets.** [`../jqa`](../jqa/NOTES.md) and `../ellis1839` use the same code in its usual numbering.
[`../poinsett1813`](../poinsett1813/NOTES.md) and [`../king1797`](../king1797/NOTES.md) are other State Department
codes; king1797 tested the WE028 sheet of this folder against its own code in both block orders: no value in common.

**Catalogue.** Entry 650 had been narrowed on 3 Nov 2026 to No. 18, No. 28 and the despatch on frames 0220-0221. All
three are read here, so the entry leaves the catalogue.

## Contributor's answer of 2 Nov 2026 (PR #200, after the merge)

[Contributor's report, not checked here, except where said.] Andrew Beling answered the merge comment on 2 Nov 2026
(https://github.com/dbourdeau/cyphersolver/pull/200, comment of 2 Nov 2026):

- **Clean share, 0.679 against 0.965.** They measure different things. 0.965 is a word count over the `## Reading`
  section of frame 0039 only (13 of 371 tokens carry a bracket). `_check_reading.py` counts sentences or 12-word chunks
  over the whole file, notes and intro included, and treats names and figures outside its lexicon as holes: with
  `--file` it gives 0.679 on the whole file (53 of 78) and, by his run, 0.811 on the Reading section alone (30 of 37).
  All follow non-blind rereads, so he does not claim the 95 % read bar. He notes `read_share` held his 0.965, not a
  `v2_score.py` figure (the old 0.678 was `v2_score.py` on the first reading and is not comparable). The counts of record
  are now the integration figures above (12, 14 and 22 Nov 2026); this note only explains the PR #200 figures.
- **JQA codes 251 and 257** (the question in the merge comment). M97 roll 13 frames 1056-1057 give 250 some, 251 son,
  252 sor, 253 sort, 254 sp, 255 spa, 256 Spain, 257 speci, 258 spi (1056 clear, 1057 faint at 255-258; the order is
  alphabetical). His proposals for `../jqa/code_table.tsv`: **251 = son** (the table's u rests on one group,
  "universally" at M35 roll 3 frame 0198, right page, line 5, which looks like 451, read with 451 in mind; frame 0173
  has 1076.251 sea-son, Ford "season"; Morris's Jeffer-son and Madi-son move to 1351 in the rereads); **257 = speci**
  (the key; frame 0190 line 20 speci-al, frame 0187 spec-ulations, Everett's e-speci-ally), with "soon" at frame 0103
  (Ford 4:115; 257 with a cross under the middle figure, which by the printed rule doubles the penultimate letter: son
  -> soon, so son written with a 7) and frame 0188 ("very soon", 257 unmarked) noted as an anomaly of unproven cause.
  Checked here (1 Dec 2026), files only: `beling/key/` gives the same values; `../jqa/code_table.tsv` has 251 "u
  (universally)", grade M, and 257 "soon", grade C. **Applied 1 Dec 2026** (decision by Daniel Bourdeau, 1 Dec 2026;
  section "JQA codes 251 and 257 applied" below).
- **The 27 Oct digits.** He sent `morris1813_transcription.txt` with all the rereads of `beling/frame39/frame0039_rereads.md`
  applied (none blind; L20 keeps 652.655.657.654, frame 55 has 652.658.657.654). Filed as
  `beling/frame39/frame0039_transcription_updated_2026-11-01.txt`, verbatim; the 27 Oct file is left as it is, since
  the page's mechanical decode of frame 0039 is the 27 Oct one and `decode.py` draws on the JQA table (he advised
  regenerating the decryption only after the 251/257 decision). Compared here with the 27 Oct file: 24 of the 26 lines
  differ (lines 3 and 9 identical).
- He also supplied draft text for the write-up; the page (12 Nov 2026) was written from the integration record instead.

## Proposed table changes (for `../jqa/code_table.tsv`, not applied)

None is proposed from this page alone. Candidates to test on more Morris text: 670 Florida(s) (JQA 970), 1566
colonies (JQA 66), 361 comma (JQA 1261, as in Ellis 1839), 652 the figure 1 (JQA 952). 721 (JQA 821) dem is grade I
in the table (a slot inference); it fits here (democratic).

### Claims review by a second reader (12 Nov 2026)

- "relative" in No. 24 (145 with a stroke; the key value is "June") is now marked [?relative] and counted as a hole,
  as the same group is in No. 18: No. 24 is 131 words, 4 holes, 0.969; all thirteen texts 2,631 words, 87 holes, 0.967.
- Frame 0039: the recount used in the total is 353 words, 13 holes, 0.963; 0.965 is the contributor's count.
- The mechanical decode of frame 0039 shown on the page is the first one, of 27 October, made with the rebuilt Adams
  table; the letter decodes use the code sheet file.
- The mark example on the page corrected: dispose with one stroke, then -it-ion (140 = it).

## JQA codes 251 and 257 applied (1 Dec 2026)

Decision by Daniel Bourdeau, 1 Dec 2026, on Andrew Beling's proposal above. `../jqa/code_table.tsv` now has **251 = son**
and **257 = speci**, both grade H from the M97 roll 13 code sheet (Beling's transcription, `beling/key/`), and the two
rows are also in `../jqa/overrides.tsv` so that `consolidate.py` keeps them. The table is not hash-frozen, so it was
edited in place; `consolidate.py` was not re-run, because on today's sources it does not reproduce the committed table
exactly (five unrelated rows change spelling). The NARA frames (M97 roll 13 1056-1057, M35 roll 3 0198) were **not
seen**: catalog.archives.gov was refused by this session's network proxy (403); the values rest on Beling's reading of
the sheet and on the fits listed above.

`morris1813_decryption.txt` was regenerated with `decode.py`, this time from
`beling/frame39/frame0039_transcription_updated_2026-11-01.txt`, the digits the reading rests on (Daniel Bourdeau asked
on #200 that the decryption match the reading); `morris1813_transcription.txt` (27 Oct) is kept unchanged, and
`decode.py` now writes its input file into the header. Groups with a table value: 506 of 554 (0.913, 27 Oct digits, old
table) -> 514 of 557 (0.923). With the 27 Oct digits the new table also gives 506 of 554. Morris 1351/1357 now decode
ie-fer-son (Jefferson), [904]-i-son (Madison) and "as son as" (soon, by the doubling hook) where the old file had soon.
Word counts are unchanged: `word_share.py` prints the same figures before and after (the letter readings use the key
sheet file, which already had 251 son and 257 speci), and frame 0039's reading was not changed (350 words, 10 holes):
all thirteen texts 2,609 words, 62 holes, 0.976. Class unchanged. Credit: Andrew Beling (key correction, PR #200).

## Independent verification by Brice Dudout (PR #570, 14 Nov 2026)

Brice Dudout (`VERIFY_dudout_20261114.md`, `verify_dudout_20261114.py`) decoded the letters from
`beling/key/codebook_M97_13_transcription.csv` and the transcriptions alone: 1,707 of 1,712 groups equal
`line_by_line_decode.txt` (the five others are marks kept inside a value and the three catchwords of 24 March 1815), and
No. 13 from copy A gives its reading word for word. His count reproduces the twelve `word_share.py` figures exactly.
Re-run here: the same. `research/reading_audit/v10_relabel.py` gives higher figures for Nos. 13, 17 and 19 (0.966 to
0.971) only because it counts the heading, summary and notes in clear; the `word_share.py` figures stand.

**370.** He points out that `word_share.py` counts each `[370]` as an unread word, while on the key sheet 370 closes
the run of punctuation signs 361 to 370 (`, ; : . ! ? — ( ) "`; the first reading of the numerical sheet has "[PARAGRAPH
SIGN?]") and in the letters it stands after a full stop. Checked here in the key file and the transcriptions: the run is
as he says, and of the 21 places his script finds 19 follow 364 directly; the other two stand at the head of a line
(Cevallos 115.12, where the line before ends with 364, and No. 12 L10, before the coded signature). So 370 behaves as a
sentence or paragraph mark, not as a word. Leaving it out of the count gives No. 13 0.972 (72 words, 2 holes), No. 19 0.962 (104, 4) and
No. 17 0.941 (34, 2): Nos. 13 and 19 would cross the 95% bar, No. 17 would not.

**Not applied.** The counting rule of 12 Nov 2026 (an unread group is a hole) is kept, and with it every `read_share`,
the three texts under the bar and the totals. Changing it moves two letters up a class on a sign nobody has identified
on the image (the cell on M97 roll 13 frame 1057 was not viewed by him or here), so it is left to the repository owner.
370 itself stays in the gaps below either way.

## The sign 370 on the image (14 Nov 2026)

The repository owner asked for the check that the section above left open: look at the cell on the image and, if the
evidence holds, adopt Brice Dudout's point in one pass. Done here by the project; the observation is his (PR #570).

**The sheet.** Both frames of the code sheet were fetched from the National Archives Catalog, the way the M31 frames
are fetched (direct download, no bot check):
`https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M97/M97-013/M97-013-1057.jpg` (numerical sheet, 4304 x
3744) and `...-1056.jpg` (alphabetical sheet, 4288 x 3728). Both are bitonal film scans.

- *Numerical sheet (1057).* In the column 1201-1300 the cells 1261 to 1270 (Morris 361 to 370) hold no word or
  syllable. They hold, in order: a comma, a semicolon, a colon, a full stop, an exclamation mark, a question mark, a
  dash, a pair of round brackets, a double quotation mark, and in 1270 a small upright sign: an S-like stroke with a
  loop in the middle and a hooked foot, like a section sign (§). The d of "down" in the cell below (1271) runs into
  its foot, which is probably why it was first described as "z-like". 1260 is "having" and 1271 "down": the ten cells
  are a closed run between two words.
- *Alphabetical sheet (1056).* The last column, after X, Y and Z, lists the figures 0 to 9 and then the same marks,
  printed, in the same order, each with its number written beside it in ink: , 1261 ; 1262 : 1263 . 1264 ! 1265
  ? 1266 - 1267 ( ) 1268 " 1269, and an eleventh printed sign of the same shape as on the other sheet (a curl like a 2
  over a second curl), with a faint number beside it that fits 1270. The printed instructions for the marks under the
  figures begin directly below it.

So on both halves 370 is the last entry of the sheet's list of punctuation marks. Beling's transcription has it right
("[z-like glyph; unidentified]", first reading "[PARAGRAPH SIGN?]"); nothing in the key file is changed. Which mark it
is cannot be said for certain on this film: the shape fits a section sign better than a pilcrow, and the use (below)
fits either. Weber's print of WE028 was not seen.

**Where it stands.** One count, from the transcription files, one line per place (a place that stands in two copies
is counted once). 22 places in the thirteen texts; every one comes directly after the full stop 364.

| Text | Line | Position | Before | After |
|---|---|---|---|---|
| Frame 0039 | L12 | mid-line | ... mother country . | In summer of the year 1810 |
| Frame 0039 | L21 | mid-line (364 and 370 both marked doubtful) | ... insurrection mentioned . | In the month of June 1811 |
| Frame 0039 | L24 | mid-line | ... the said Floridas . | The ambassadors |
| No. 12 | L06 (second copy D07) | mid-line | ... means of this description . | I have waited |
| No. 12 | L10 | line head; L09 ends with 364 | ... yet appeared . | the coded signature |
| No. 13 | copy A, L5 | line end | ... to proceed . | (end of the text; copy B stops at 364 and has no 370) |
| No. 13 | copy A, signature line | after a second 364 | . | the coded signature |
| No. 17 | 111.03 | line end | ... hearing from you . | (end of the coded lines) |
| No. 18 | 112.08 | mid-line | ... the pope's nuncio . | Numerous arrests |
| No. 18 | 112.11 | mid-line | ... suppressed . | The government is |
| No. 18 | 113.04 | mid-line | ... revolution in 1808 . | No facts have |
| No. 18 | 113.09 | line end | ... secretary of state . | (words in clear), I have |
| No. 19 | 139.04 | mid-line; the line begins 364.370 | ... complied with . | It is very difficult |
| No. 19 | 139.08 | line end | ... foreign papers . | (end of the coded text) |
| Cevallos | 115.06 | mid-line | ... su real nombre . | El desaire |
| Cevallos | 115.12 | line head; 115.11 ends S . M . | ... S. M. | Por otra parte |
| Cevallos | 115.16 | mid-line | ... de Erving . | S. M. tiene |
| Cevallos | 115.21 | mid-line | ... Estados Unidos . | No obstante |
| Cevallos | 116.04 | mid-line | ... para ello . | Aprovecho esta ocasion |
| Cevallos | 116.06 | mid-line | ... muchos años . | Palacio a 20 de |
| No. 24 | 220.04 | line end | ... Louisiana and Florida . | The number of |
| 24 March 1815 | 124.25 (copy B 192.03) | line end | ... impropriety in it . | I have |

Per text: frame 0039 3, No. 12 2, No. 13 2, No. 17 1, No. 18 4, No. 19 2, Cevallos note 6, No. 24 1, 24 March 1815 1;
none in Nos. 14, 25, 26 and 28. That is 19 in the twelve letters and 3 on frame 0039. The earlier figures: 21 was
Dudout's script, which reads the `transcription.txt` files only and so counts 24 March 1815 twice (both copies), frame
0039 not at all and Nos. 12 and 13 not at all; 20 "in the letters" was a miscount of the 19 in `word_share.txt`; 22
was right. "19 of 21 follow 364" understated it: the two line heads also follow a 364, across the line break. With the
second copies there are 24 written instances (No. 12 second copy and 24 March 1815 copy B repeat theirs); copy B of
No. 13 drops the final one, which a copyist could do with a paragraph mark and not with a word.

**Verdict: punctuation.** A mark of the sheet's punctuation list, used after a full stop where a new sentence or
paragraph begins, before the signature and at the end of a coded passage. It is not a word.

**Applied.** `word_share.py` now leaves `[370]` out of the words and of the holes (the readings themselves are not
changed, and the contributors' files keep their own wording, "unread group"). This amends the counting rule of 12 Nov
2026 in one point only: an unread group is still a hole, but 370 is not a group that stands for a word. Output in
`word_share.txt`:

| Text | Coded words | Holes | Share | State | Before (370 as a hole) |
|---|---|---|---|---|---|
| Frame 0039, 4 January 1814 (by hand) | 350 | 10 | 0.971 | read in part | 353, 13, 0.963 |
| No. 12, 4 April 1814 | 179 | 3 | 0.983 | read | 0.972 |
| No. 13, 11 April 1814 | 72 | 2 | 0.972 | **read** | 0.946, read in part |
| No. 14, 11 May 1814 | 157 | 6 | 0.962 | read | same |
| No. 17, 21 June 1814 (three lines) | 34 | 2 | 0.941 | read in part | 0.914 |
| No. 18, 20 September 1814 | 308 | 9 | 0.971 | read | 0.958 |
| No. 19, 27 October 1814 | 104 | 4 | 0.962 | **read** | 0.943, read in part |
| Cevallos to Morris, 20 November 1814 | 306 | 6 | 0.980 | read | 0.962 |
| No. 24, 30 December 1814 | 130 | 3 | 0.977 | read | 0.969 |
| No. 25, 6 January 1815 | 74 | 0 | 1.000 | read | same |
| No. 26, 27 January 1815 | 46 | 2 | 0.957 | read | same |
| 24 March 1815 | 778 | 17 | 0.978 | read | 0.977 |
| No. 28, 12 May 1815 | 71 | 1 | 0.986 | read | same |

All thirteen texts: 2,609 coded words, 65 holes, **0.975** (was 2,631, 87, 0.967). The 65 holes are 5 unread or
unsettled groups (575.1060 in No. 19; 1520, 572.1001, 1466 and 1407 in the letter of 24 March 1815) and 60 words
guessed or with letters supplied (26 in the PR #200 letters, 24 in the other seven, 10 on frame 0039); the page and
README had said 58 and 59. In the profile, frame 0039's `read_share` is now this recount (0.971), with Andrew Beling's
0.965 named once as his; its state is not changed (it is a fragment reread with the clear copies in view).
`codes_open` goes from 3 open groups and 16 tokens to 2 and 2 (575 and 1060).

**The class does not change.** Nos. 13 and 19 are now read. No. 17 has two inferred words in 34 (0.941) and stays
read in part; one sure word more would not be enough either (33 of 34 is 0.971, so it needs one of [?present] and
[?prudent] settled: the blotted group on frame 0111 or another occurrence of 1159). The target stays read in part.

**One-digit rule not applied; a step subsequently completed (claims review, 14 Nov 2026).** Three of the 65 holes are one
digit away from the sheet value the word wants: No. 13 `sour[?ce]` (510 cape for 516 ce) and `vis[?it]` (146 jur for
140 it), No. 24 `[?Sir]` (593 shall for 598 si before 813 R). The one-digit rule (README Conventions, 14 Nov 2026) asks
that the slip be seen on the image, so that it is the writer's slip and not a misreading here. The contributors'
transcriptions give 510 and 146 as written in both copies of No. 13
(`beling/letters/1814-04-11_No13/first_reader_line_by_line_both_short_letters.md`) and 593 on frame 0220, but the
project has not looked at the three places on the frames for this rule, so the rule is not applied and they are
counted as holes. Next step: look at the three places on the frames. If they are confirmed: No. 13 72 of 72, No. 24
128 of 130 (0.985), 62 holes in 2,609 words (0.976); the class does not change (No. 17 stays at 0.941).

**The three places looked at on the film (Andrew Beling, with AI agents, 22 Nov 2026; `beling/slips_2026-11-22/`).**
The page has the transcription's number in all three places, on every copy: No. 13 has 510 and 146 on frame 0084
(coded lines 1 and 2) and on the left leaf of frame 0088; No. 24 has 593 on frames 0220, 0205 and 0196. In 510 the last
figure is a small oval like the 0s of 1190 and 1060 on the same line, where this hand's 6 has a tall stem (76, 766,
1060); in 146 the last figure has that stem; in 593 the last figure is an open two-lobed 3 like the 3 of 813 next to it,
not a closed 8. Second reading blind: a helper agent given only the crops and the question "what number is written"
read 146 and 146, and 593 on all three copies; on the two tight crops of 510 it read 576 (0084) and 570 (0088), taking
the middle stroke for a 7, and a second blind helper given the line strips (H and J), which keep the
comparison figures, read 510 on both copies with high confidence. So 510 rests on one blind reading, of the line strips. On 0196 the clerk's decipherment begins "I am
inform[ed]" over 101 and has nothing over 593.813.367 (view K). So these are the writer's
slips, not misreadings here, and the one-digit rule applies: `sour{+ce}`, `vis{+it}`, `{+Si}r` in the readings.
Recounted with `word_share.py`: No. 13 72 of 72 (1.000), No. 24 128 of 130 (0.985); the thirteen texts 2,609 words,
62 holes, **0.976** (the twelve letters 2,259 words and 52 holes, frame 0039 by hand 350 and 10, unchanged). The class
does not change: No. 17 stays at 0.941 and the target stays read in part.

**Integration of PR #901 (maintainers, 24 Nov 2026; owner's decision of 23 Nov 2026).**

- *No. 17 is read under the short-text floor.* It has 34 cipher words and 2 holes ([?present], [?prudent]), 0.941.
  README Conventions (19 Nov 2026): a text of fewer than 40 cipher words is read when its holes are at most 5% or at
  most 2 words. Recorded in `profile.json` on its `outcome.texts` entry (`floor_used`, `cipher_words` 34, `holes` 2).
  The sentences above that say No. 17 "stays read in part" are the state before this decision. The two words stay
  marked in the reading and stay in the gaps.
- *The target stays read in part.* Open: which mark 370 is, and the group 575.1060 in No. 19 (both in Remaining gaps).
  Frame 0039 also stays read in part, as a fragment reread with the clear copies in view.
- *Figures in force:* 2,609 coded words, 62 holes, 0.976. The 62 are 5 unread or unsettled groups and 57 words guessed
  or with letters supplied (24 in the PR #200 letters, 23 in the other seven, 10 on frame 0039).
- *Our own look at the three places.* In round 4 of the review of PR #901 an AI agent for the maintainers (not a
  person) fetched NARA M31 roll 14 frames 0084, 0088, 0196 and 0220 and cropped them itself: 510 and 146 are on
  frames 0084 and 0088 as written, 593 is clear on 0220 and less clear on the dark frame 0196. Frame 0205 was not
  opened, and the rest of the texts was not re-read. This line is added to the `reading_review` notes of Nos. 13 and
  24, where the sentence of 22 Nov is now marked as the contributor's.
- *Page and ledgers.* `docs/morris1813.html` re-read against this file and the profile and corrected (No. 17, the
  hole counts of section 07, the credit for PR #901). The README row now reads 97.6%.

**Credit.** The observation is Brice Dudout's (PR #570). The image check, the count and the change are the
project's. Andrew Beling's transcription of the sheet and WAINUT's block reversal are as before.

## Remaining gaps

- The exact mark that 370 stands for (22 places in the November inventory, each directly after the full stop 364) - blocker: illegible; its
  meaning is settled: it is the last entry of the punctuation list on both halves of the code sheet (seen 14 Nov
  2026) and is not counted as a word. The mark itself, a small S-like sign with a second curl, like a section sign,
  cannot be named with certainty on the bitonal film; Weber's print of WE028 was not seen.
- No. 18: "liberal" and "liberality" (780.400.35 twice, 112.01 and 112.04) - blocker: needs-physical-access;
  checked 11 Dec 2026 (Escalation, retry and print): 780.400.35 occurs only in No. 18 (searched every transcription in
  this folder; no other letter has 780.400), the key sheet has no b-bearing value that is one digit away, and no print
  quotes the sentence, so only a clear copy (the Historical Society of Pennsylvania copybook below) can settle the groups.
  (1457 for "more", 112.10, is no longer a gap: read from Morris's usage, 11 Dec 2026, see "1457 read as more in No. 18".)
- Other words read from context where Morris's group does not give the word (counted as holes) - blocker: no-key-material;
  1569 for United States (the one remaining gap in No. 26; the December clerk glosses a parallel occurrence and
  [Morris’s clear letter to Erving the day before](beling/letters/1815-01-27_No26/january_checks.md#a-clear-parallel-one-day-earlier)
  identifies Onís as Spain’s minister to the United States), 209.13 and 572.1101 (No. 19), here (No. 12), he, true, citizens, who (No. 14), delay[ed] and [going] (No. 18). The key sheet is complete for these numbers: they are slips or private usages of the
  writer, and each needs another occurrence or a clear copy to settle, and the sheet has no other value to try; the one route left is a clear copy (the Historical Society of Pennsylvania copybook below). Reclassified from open-codes on 14 Dec 2026: nothing in the key remains to be worked.
- No. 27 (24 March 1815): 1466 after “arrangement of” (key *mut*, no gloss in copy C) and 1407[555]^ (C writes “cypher unintelligible”) - blocker: no-key-material; the groups are clear in all copies and no key value or one-digit neighbour gives sense. See the [manuscript comparison](beling/letters/1815-03-24/third_copy.md) (further tests: issue #1855).
- No. 27: the first word after “while”, provisionally “those”, overinked in C and not settled by A/B - blocker: illegible. A clearer image of the original is needed.
- No. 27: “lose [no] time” has no group in A, B or C (the word is confirmed by Erving's own copy but Morris coded nothing for it), and the coded number 1520 gives “seventeen” where C's clear heading gives No. 27 - blocker: no-key-material; both are slips of the encoder and stay holes.
- 4 January 1814, 40 holes - blocker: illegible (17 of them) and no-key-material (23, missing or faulty groups in the surviving copies), split below. The exact places and the attempts in each copy are in [checks.md](beling/letters/1814-01-04/checks.md).
  - Missing or faulty groups in the surviving copies (23) - blocker: no-key-material. Enclosed, unknown, presented, adoption, now,
    thing, sensibility, prudent, 1763, August, by, causes, not, his, collected, declare, named, [264], case, sheltered, efforts,
    anti and whose. A further correctly coded copy could settle them.
  - Blots and competing digits (4) - blocker: illegible. Is (0038 L2), those twice (0053R L11 and 0054L L17) and place (0054L L24).
    A better image of the paper is needed. Clear words over C cannot settle the cipher groups.
  - The seven locations checked on 20 December - blocker: illegible. Bonaparte, transformation, cultivation, obtained, acquired,
    renegados and [601.140.101.637]. See the two-reader table below for each disputed witness and what is needed.

  - Six more holes after the word-level check on 20 December - blocker: illegible. Anglo-American, injuries, purposely,
    philanthropy, Perdido and usurpation. See the disputed digits in `winter_recheck.tsv`. They need clearer images of
    M31 roll 14 frames 0039, 0050, 0052 and 0054–0056 or another correctly coded witness.
- Anthony Morris Family Papers, Historical Society of Pennsylvania, Collection 2018-A - blocker: needs-physical-access;
  HSP's catalogue lists a copybook of letters, 1813-1816, to Monroe and with Erving, and Woolfley cites the collection
  for nearly every dispatch. It may hold clear copies, which would test the readings of Nos. 18, 19 and 28 line by
  line. Not seen, and whether the letters are in clear is unknown.
- Claiborne's letter of 24 Oct 1805 (`claiborne/`): troops written 1077 603 three times - blocker: no-key-material; 1077 is
  tra on both halves of the code sheet, which has no tro: a substitution by Claiborne's clerk, which no key entry settles.
- Claiborne's letter of 24 Oct 1805: "arrival" (980 1?0 35) and "leather" (1?37), image 0224 - blocker: illegible; in
  both the digit is a blot under Wagner's gloss (179 riv and 1087 lea would fit).

### 17 December 1813, 21 holes
- [blocker: illegible] frequent (36.01): Triplicate 649.896.261 (649 is a transposition of 694, fre); M37 624/6?4 with blotted digits, not settled. Closing it
  needs a better image of M37 391R line 1 (or the paper at NARA); the clear copy has the word but is not a carrier.
- des[1353] (36.08) and [1357] (36.10) - blocker: no-key-material. Both coded copies agree and the sheet gives sort and speci. Another coded witness would have to differ.

- [blocker: illegible] had (36.12): Triplicate 344 with the last two digits overwritten; M37 344 or 1141, not settled. Needs a better image of both places.
- [blocker: illegible] and (36.14): Triplicate 958/968, M37 968/908, neither settled. Better images.
- [blocker: no-key-material] causes (36.15), correct (36.17), very (37.11, ever-Y), discus[s] (38.04): both copies write the same wrong or short groups (575<;
  546.831.566; 1384.953; 745.565[555]): writer's errors or spellings in both copies; a further correctly coded copy would be needed.
- [blocker: illegible] conversations (36.23), conversation (37.20): both copies 544.1163.572.133 (con-ver-satis-ion). Two strokes stand near 572 on M37 (reader 1)
  and between 572 and 133 on the Triplicate (reader 1); the blind reader saw none. If they belong to 572 (satis less two letters, sat) the
  word reads. Needs a check of the strokes' place by a person or on a better image.
- [blocker: no-key-material] [733.846] (36.25, "desire" in the clear copy): Triplicate 739/730[55].846, M37 730[55].546: no sense; a further correctly coded copy would be needed.
- [blocker: illegible] He (37.02): Triplicate 1269 (nt); M37 1469 overwritten, not settled. Better image of M37 391R line 20.
- [blocker: illegible] out (37.02): Triplicate 638/138, M37 638 (one reader in doubt). Better images.
- [blocker: illegible] assur[ances] (37.04): Triplicate 992.1295 with "56" in the margin; M37 [faint].1295.50<. A better image of the faint first group of M37 would
  close it if it is 992.
- distrust (37.10) - blocker: no-key-material. M37 reads 745.800. The Triplicate's proposed 860 is disputed. The sheet is blank at 900 (Morris 800). A clearer Triplicate or a coded witness with the final group is needed.

- [blocker: illegible] much (37.11): Triplicate 1402/1412; M37 1462 with an ink blot on the second digit (both readers in doubt). Better image.
- [blocker: illegible] in (37.15): Triplicate 120/126 and M37 126/120, neither settled. Better images.
- [blocker: illegible] them (37.18): Triplicate 257 (bri); M37 287 (them), but reader 1 could not exclude 285. A better image of M37 392L line 4.
- [blocker: illegible] he (37.25): Triplicate 1469/1409 overwritten; M37 140.. at the line end, not settled. Better images.
- [blocker: illegible] mature (38.02): both copies 923 and 1296 with one stroke whose place decides the word (mat+ure or ma+sure); the two readers place it
  differently on both copies. A person's check of the stroke.

### 14 January 1814, 6 holes
- is (57L.04) - blocker: no-key-material. All copies have 120 (igue), two digits from 136. Only a differently coded witness could close this.

- [blocker: illegible] holding (57R.01): Triplicate 1168 (Vienna), settled; Duplicate 1488 (hold) read alike, but the blind reader marked a doubt; original 1488
  or 1486, last digit in doubt for both readers. A better image of the Duplicate or the original at this group.
- [blocker: illegible] important (57R.05): all copies show 124 followed by a doubled 4 shape (124, im, or 1244, fir); not settled on any copy. A person's check, or
  better images.
- no[t] (57R.11) - blocker: no-key-material. All copies give 1252, no on the numerical sheet. Another coded witness must supply the t.

- [blocker: illegible] soon (57R.17): Triplicate 1350[c]; Duplicate and original 1357[c] or 1351[c] (son with a hook = soon): Morris's 1 written with a lead-in
  like a 7; not settled. A person's check or better images.
- instructions (57R.18) - blocker: illegible. The Triplicate gives 1524. The Duplicate is doubtful. The original has a blot with a small 1520 above it. The sheet's entry 24 is unresolved in the key. A clearer copy of the printed table and a better image of the postscript on 0069R are needed.

## Escalation

- [x] retry: both other witnesses at seven disputed places in the January proposal. The six outstanding code-sheet entries for the two Triplicates were checked on M97 roll 13. See Transcription doubts.

- [x] siblings: the code is the JQA table (`../jqa`), also used by Crawford 1813, Appleton 1823, Everett 1825 and
  Ellis 1839, with the blocks reversed in Morris's copy; the copies of each letter on the roll were collated where
  they exist
- [x] clear-pages: frame 0039 has clear copies (M37 roll 2 frames 395-396; M31 roll 14 frames 0059-0060), used in the
  reading; clerks' decipherments on other copies of Nos. 24 and 25 and of the Cevallos note were compared
- [x] known-keys: 220 repository tables tried directly (none fits); the JQA table fits under the block reversal; from
  PR #200 the surviving code sheet (M97 roll 13, WE028) is the key
- [x] print: Manning (1925) vol. 3 searched (nothing); Woolfley (2013) searched in full text on Ebook Central (parts
  of 4 and 11 April 1814 and of Nos. 18, 19 and 24 quoted); *Papers of James Monroe* vol. 7 by Google Books snippets
  (nothing); a further web search on 11 Dec 2026 for the Inquisition/estancos sentence of No. 18 ("age of toleration and
  liberality") found no printed text; two web searches on 12 Nov 2026 (one result reports an annotation in the *Papers of James Madison* that
  Erving's letter of 4 December 1814 enclosed a copy and translation of the Cevallos note; the page could not be
  opened). *American State Papers* not read
- [n/a] key-rebuild: the key is a complete surviving sheet of the code, not a rebuilt table; the open places are
  slips and private usages in the letters, which a rebuild from these texts cannot settle
- [x] retry: 12 Nov 2026: the two pieces left unread (frames 0115-0116 and 0111) transcribed and decoded; every
  doubtful word of Nos. 18 and 19 regraded against the key values (three more marked as inferred); 593.813 in No. 24
  compared with 598.813 = Sir in the letter of 24 March 1815; 11 Dec 2026: 1457 and 780.400.35 of No. 18 retried against every other transcription in this
  folder: 1457 is Morris's usage for "more" (also No. 27, two copies; Woolfley's print agrees) and was regraded as read
  the same day (maintainers' decision, Daniel Bourdeau); 780.400 occurs nowhere else and stays a hole

## Checks not made

These are not gaps in the reading (12 Nov 2026):

- JQA table codes 251 and 257 (Andrew Beling's proposal of 2 Nov 2026: 251 = son, 257 = speci, "soon" at JQA frames
  0103 and 0188 an anomaly): applied to `../jqa/code_table.tsv` on 1 Dec 2026 by decision of Daniel Bourdeau, and
  `morris1813_decryption.txt` regenerated from the 1 Nov digits; the project did not then see the M97 entries or M35
  roll 3 frame 0198 (catalog.archives.gov refused by the session's
  proxy, 1 Dec 2026). The M97 entries for son and speci are visible on the film inspected on 20 December.

- Copy B of 4 January and frame 0051 of A have full transcriptions. Elsewhere in A and C the comparisons focus on B's holes
  and a 100-group sample. Other coded frames with clerk's words (0028, 0033, 0077–0079, 0206–0207, 0293 and 0316) are outside
  this series of readings. The 14 January original on 0066 and 0069R was checked at 17 places.

- The digit rereads on frame 0039 were made with the clear text in view (`beling/frame39/frame0039_rereads.md`). A
  full blind reread was made on 18 Dec 2026 (479 of 556 groups as the target has them,
  `beling/letters/1814-01-04/frame0039_blind_reread_diff.tsv`); its 62 differences were re-read on the image by two blind
  readers on 19 Dec 2026: 16 settled, 46 not (`image_verdicts.tsv`).
- One reader only for Nos. 18, 19, 24, 25 and 28, for the letter of 24 March 1815, and for the two pieces added at
  integration. Frames 0113, 0221, 0209 and 0210 and the second copies were not viewed by the verifier.
- The order of the contributor's work on PR #415 (numerals frozen before decoding) is by the contributor's record:
  the pull request is a single commit.
- Print: Woolfley's page references (Ebook Central) were not checked at integration. *American State Papers*,
  Foreign Relations, was not searched beyond two web searches. *Papers of James Monroe* vol. 7 was searched by Google
  Books snippets only (catalogue vetting, 3 Nov 2026). So no passage here is called unpublished.
- Claiborne's letters (14 Nov 2026; updated 18 Dec 2026), none of them a gap in a reading here:
  - The letters of 18 and 19 Nov 1806, which the Madison editors list under the same code, are in the Library of
    Congress (Burr Conspiracy Collection; T260 roll 8 image 0408 is the slip that says so). loc.gov answers a script
    with a Cloudflare challenge (HTTP 403, the contributor's attempt), so whether they are online is not known: to be
    looked at in a browser. No image seen, nothing decoded. Their clear texts are in print by the contributor's record
    (PJM-SS 13; Rowland, *Official Letter Books* 4:36-37). 18 Dec 2026: Founders Online (PJM-SS 13:63-65, Madison/02-13-02-0066
    and -0069) says each letter survives as two recipient's copies in the Burr Conspiracy Collection (DLC), the first
    marked "(Duplicate)" and postmarked Charleston 13 Dec, the second postmarked New Orleans 20 Nov, with Wagner's
    interlinear decoding; about 110 and 40 coded words. A loc.gov search in Chrome stalled on loading after its security
    check; whether the collection is online is still not known. These two letters are not documents of this target.
    What is wanted from the Library of Congress (a visit or a duplication order): images of all four recipient's copies,
    Claiborne to Madison, 18 Nov 1806 and 19 Nov 1806, Manuscript Division, Burr Conspiracy Collection.
  - Done 18 Dec 2026 (Claude Opus 5.5, Chrome): the editors' notes and printed texts read in full on Founders Online:
    24 Oct 1805 (PJM-SS 10, Madison/02-10-02-0432: "copytext is Wagner's interlinear decoding"; extracts went to Congress
    and the National Intelligencer, 9 Dec 1805), 13 Jan 1806 (PJM-SS 11:182, an abstract quoting the coded passage in
    full; "the interlinear decoding by a State Department clerk", not named), 25 Nov 1806 (PJM-SS 13,
    Madison/02-13-02-0088: Wagner's). The edition omits the unglossed group 489 (wise). Text: `beling/claiborne_reading_period.txt`.
  - Done 18 Dec 2026: entry 577 (Morris and Claiborne 1077) reads "tra" on the numerical half of the code sheet
    (M97 roll 13 frame 1057, held image), between 576 town and 578 trac; the alphabetical half was not re-viewed.
  - The rest of T260 rolls 7-8 was not paged image by image. Instead (18 Dec 2026) the Madison editors' census was
    searched: among Claiborne's letters to Madison through 31 Mar 1807 the edition marks five as coded (24 Oct 1805,
    13 Jan, 18, 19 and 25 Nov 1806), the three on T260 here and the two at the Library of Congress. Later Claiborne
    letters (from April 1807) are not yet in the edition, and letters to others than Madison were not searched.

## Files

- The two Triplicates in `beling/letters/1813-12-17_Triplicate/` and `beling/letters/1814-01-14_Triplicate/` include `reading_this_copy.txt`, `reading_marked.txt`, `reading.txt`, `collation.tsv` and the evidence for each decision.

- `morris1813_transcription.txt`: frame 0039, 26 lines, with the three corrections of the blind re-reading
- `block_map.tsv`: Morris's block order against the JQA table, with the basis for each block
- `decode.py`: decodes with `../jqa/code_table.tsv` under `block_map.tsv`; `--controls` runs the tests of section 5
  (Python standard library)
- `morris1813_decryption.txt`: output of `python decode.py`
- `morris1813_controls.txt`: output of `python decode.py --controls`
- `morris1813_reading.md`: the page as sentences, with notes on single readings
- `beling/letters/<date>_No<n>/` (catalogue 650 letters Nos. 18, 19, 24, 25, 28): `transcription.txt`,
  `line_by_line_decode.txt` (output of `beling/scripts/decode650.py`), `reading.txt`; for Nos. 24 and 25 the clerk's
  decipherment and the test against it
- `beling/scripts/`: `decode650.py`, `score_interlinear.py`, `read_share.py`; for the three winter letters `decode650_winter.py`
  and `verify_winter.py` (Python standard library)
- `beling/letters/1814-11-20_Cevallos/` and `beling/letters/1814-06-21_No17/` (added at integration, 12 Nov 2026):
  `transcription.txt`, `line_by_line_decode.txt`, `reading.txt`; the first also `translation.txt`
- `word_share.py`, `word_share.txt`: the share of coded words read in each letter reading, by one rule
- `beling/slips_2026-11-22/` (22 Nov 2026): the image check of the three one-digit places, `README.md`,
  `readings.tsv` with the frame links and pixel boxes the two blind readings were cut from (the crops are not committed)
- `beling/letters/1814-01-04/` (18-19 Dec 2026): the letter of 4 January 1814: `transcription.txt` (copy B, version 3, all six pages, open doubts marked), `line_by_line_decode.txt` (decode650_winter.py on it), `reading.txt` (three coded copies, counted), `reading_copyB_alone.txt`, `reading_three_copy_marked.txt`, `carriers.tsv`, `checks.md`, `image_verdicts.tsv`, `collation_three_copies.tsv`, `copy_agreement.txt`, the builder's two readers' files and settlement tables, `collation_B_C.tsv`, `frame0039_blind_reread_diff.tsv`
- `beling/claiborne_reading_period.txt` (18 Dec 2026): the three Claiborne letters as read at the time, from the Madison edition
- `claiborne/` (folded in on 14 Nov 2026 from `targets/claiborne1806`, PR #564 and PR #581, Brice Dudout): `transcription.txt`
  (the groups of the three letters lined up with the period readings), `transcription_corrections.tsv` (three corrections seen on
  the images), `we028_check.py` (the code sheet under the block reversal, unchanged, against the period readings), `key.tsv` (the
  contributor's own partial key, 261 values, built from the period readings before the match), `decryption.txt`, `reading.md`,
  `validation.txt`, `frozen/`, and the former folder's `NOTES_PR564.md` and `profile_PR564.json`

## Follow-up commit of the contributor (12 Nov 2026, c84e484c of PR 415)

After the integration above Andrew Beling pushed one more commit: reading reviews (grade A, with two independent
AI-agent readings) of Nos. 18, 19, 24, 25 and 28, recorded in `profile.json` next to the integration reader's review
(the profile holds one review per text, so his is added to the note of ours), and three changes in the readings:

- **No. 28, "actu[al]".** 10.1151.1255 is act + UV + non; nothing gives "-al", so the contributor marks it supplied.
  Under the strict rule it is a hole: No. 28 has 1 hole in 71 coded words, **0.986** (was 1.000; `word_share.py`, output
  in `word_share.txt`). All thirteen texts: 2,631 coded words, **87 holes**, 0.967 (the share does not move to three
  places). The profile figure of 85 holes and the 96.8% in README, SOLVED_CATALOGUE and the site blurb did not agree with
  the 86 holes counted here before this commit (frame 0039 at its recount of 13 holes); all now say 87 holes, 96.7%.
  His own group figure for No. 28 stays 1.000 (90 groups) and is his, not ours. The same word in No. 19 was already
  marked `[?actual]` here.
- **No. 24, 593.813.** He now writes the opening groups as numbers, `[593.813]`, where our reading has `[?Sir]`
  (the letter of 24 March 1815 opens 598.813, si-R, so 593 is probably a slip for 598). Both count as one hole; the
  integration's `[?Sir]` is kept because it says what the sense wants; his version of that line is not taken.
- **No. 19, "post office".** A note: 458 post, 367 dash, 76 of, 1231 "ficent" with strokes, "office" read by the stroke
  rule used in the other letters; no clerk's check. The word is not marked; it counts as read by the mark rule, and the
  stroke rule is itself inferred from use, not from an instruction.

His reviews: No. 18 and No. 19 as above in the profile notes; the clerk's decipherment on frames 0196 and 0174 was read
before the figures were transcribed (No. 25) or after the decode (No. 24), so the agreement with it supports the
reading and is not an independent test. `beling/SHA256SUMS.txt` carries the new hashes (No. 19 reading changed by his
note and the integration's mark, No. 28).

## Claiborne's letters of 1805-06 (folded in 14 Nov 2026; PR #564 and PR #581, Brice Dudout)

**Status of this part: read from the decipherment of the time (18 Dec 2026; in progress until then).** Three letters of William C. C. Claiborne, governor of the Orleans Territory, to
James Madison: New Orleans, 24 Oct 1805 (NARA RG 59, Territorial Papers, Orleans, microfilm T260 roll 7 images
0224-0226), 13 Jan 1806 (roll 8 image 0045) and 25 Nov 1806 (roll 8 image 0409). The *Papers of James Madison* attribute the
interlinear decipherments of October 1805 and November 1806 to Jacob Wagner. For January 1806 they identify
a State Department clerk without giving a name. This attribution, checked against the edition on 18 December,
supersedes the earlier blanket attribution to Wagner in the November records.
Brice Dudout, with an AI agent, transcribed the groups, lined
them up with the period readings (328 words) and rebuilt 261 values and the block structure from them (27 Oct 2026, PR #564).
At the integration of PR #564 the project found that his values are the State Department code with its blocks of 100 in
reverse order, the numbering of Morris's copy. The owner decided on 14 Nov 2026 that the folder `targets/claiborne1806`
joins this target (one key, one entry), provided the same-map claim held when checked again. It does.

### The same map (checked again, 14 Nov 2026)

Own script, written for this check, on `claiborne/key.tsv` (the contributor's values, which were built from the interlinear
readings) against `beling/key/codebook_M97_13_transcription.csv`:

- Every one of the 1,600 rows of the sheet's column `morris_number_after_reversal` is 100*(15-i) + r: the column is the
  pure reversal and nothing else.
- Under that reversal the sheet gives the contributor's value for 223 of his 261 numbers (I/J and U/V merged); of his 89
  sure values 86 by this script (85 at the earlier check; the difference is how "I.J." is normalised). Read directly,
  the sheet gives 0 of 261.
- 2,000 random orders of the sixteen blocks give at most 102 agreements.
- Block by block: for each of Claiborne's sixteen blocks the best-matching block of the sheet is the reversed one, with
  3 to 21 agreements, and no other block of the sheet scores a single agreement for any of them.

So Claiborne's copy (sent by Wagner on 8 July 1805, by the contributor's record of Rowland 3:165) and Morris's copy of
1813-15 number the code the same way. The map is one; what differs is the clerk's usage (below).

### PR #581 (second pass by the contributor), verified

| claim | contributor | ours | how |
|---|---|---|---|
| image 0226 (end of 24 Oct 1805) | 57 live groups agree with `transcription.txt` except the second Lakes, 153 1482L -> 153 148L | image fetched from the NARA catalogue; 57 groups counted and compared: the same, with 148 followed by the final hook | NARA medialz, T260-07-0226 |
| "the collecting" | the clerk wrote 362 285, struck 153 148L 1 12, then 76; "collecting" has no group | seen: four groups struck through after 285, "collecting" written by Wagner over them, 76 at the end of the line | image |
| Philip ends 401 | yes | the group reads 401 with the clerk's open 4 (it can be taken for 1101 at low size) | image crop |
| `we028_check.py` | 295 of 328 words mechanically (was 294) | 295/328: 228/250, 40/51, 27/27 | script re-run, before and after the move |
| by hand | 319 of 328 (was 317) | the list recounted: 13 of the 22 mechanical misfits of 24 Oct 1805 and all 11 of 13 Jan 1806 fit by hand; 9 do not | from the script's misfit list |
| 1077 = tra | both halves of the sheet read tra; the run is tol ... town, tra, trac, tract, traction; no tro entry | sheet rows 570-580 read as stated; the only "tro" on the sheet is trouble (19 = Morris 1519) | grep of the sheet transcription |
| the LoC letters | not seen, no figure | nothing to verify; kept as a check not made | - |

### Figures, per letter

The comparison measures how much of the interlinear decipherment the code sheet reproduces under the reversal. Strict count = the mechanical rule of `claiborne/we028_check.py` (the values of a
word's groups, joined, spell the clerk's word; overlaps of one or two letters and I/J, U/V allowed; nothing else):

| letter | coded words | reproduced mechanically (strict) | with the hand classification |
|---|---|---|---|
| 24 Oct 1805 (T260 r7 0224-0226) | 250 | 228 = 91.2% | 241 = 96.4% |
| 13 Jan 1806 (r8 0045) | 51 | 40 = 78.4% | 51 = 100% |
| 25 Nov 1806 (r8 0409) | 27 | 27 = 100% | 27 = 100% |
| all three | 328 | 295 = 89.9% | 319 = 97.3% |

The hand classification is the contributor's and the earlier integration's, given once: it accepts the clerk's spellings
(mo-bil-e, missisipi, sp-e-dy, ben), his near syllables (at-tact-k, cant-non), the numerals of 13 Jan 1806 written as
digits (653 659 651 = 2 8 0), 364 as a full stop, and a different split of "General Wilkinson" and "General binding".
The nine words that no rule gives: four slips of the encoder (611 order in "information", 235 bil for "the", "John"
written 101 51, "collecting" with no group), troops three times (1077 tra), and "arrival" and "leather", unreadable on
the image. The letter of 13 Jan 1806 is low on the strict count only because of its numerals and the two re-splits.

The contributor's own key, sure values only, covers 326 of the 550 groups (59.3%); it is kept as `claiborne/key.tsv`
and is not the key of this target.

### What is and is not claimed

- Outcome for these three letters: read from the interlinear decipherments, and matched with a key from
  external sources (the code sheet under the reversal). The editors' "key not found" is explained. No new text.
- Credit: Brice Dudout for the transcription, the alignment and the rebuild of 261 values and of the block structure
  from the period readings, made before the match by the contributor's record (one commit); and for the second pass (image
  0226, the 1077 argument, the search for the letters at the Library of Congress). The identification of his table with
  the reversed code sheet was made at the integration of PR #564. The code sheet is Beling's transcription; the
  reversal was found by WAINUT for Morris.
- The held-out test in `claiborne/validation.txt` (22 of 23 new groups of 25 Nov 1806 at their alphabetical place)
  tests the structure of the contributor's rebuild; the letter was held out by the contributor's record. It is superseded
  by the external key.
- Two corrections to the printed text that the code confirms: 489 before "measures" is "wise" (Wagner does not gloss it),
  and "information" and "the" on 24 Oct 1805 carry encoder slips (611, 235).
- The Morris figures cover the fifteen texts in the opening table. The Claiborne letters
  have their own figures above and are not pooled with them.
- `../graham1806` (Graham, 1806) is a different code: it does not fit the reversed table.

### Open for this part

Blocked from outside: 1077 for tro- (no-key-material), "arrival" and "leather" (illegible); both are under Remaining gaps.
18 Dec 2026: the editors' notes were read in full, the sheet entry 577 was seen, and the edition's census of coded
letters replaced paging the film (Checks not made). The readings use the decipherment of the time. The key supplies 489 (wise) and 936 (men) where separate glosses are absent or unclear. Their work is visible on images 0045, 0409 and 0226, and the code sheet under the reversal reproduces 295 of the 328 words mechanically and 319 by hand. That is
the record now (`profile.json`: state read, method of this part "read from existing decipherment"); it is not a new
reading and not counted with Morris's. Whether this part should instead go back to its own target (claiborne1806) is
the maintainers' decision. The Library of Congress letters of 18 and 19 November are outside this target. Their images require a visit or a reproduction order.

## The letter of 4 January 1814: three coded copies (18-19 December 2026)

Claude Opus 5.5 (AI agents of Andrew Beling's project: the builder on 18 Dec, an independent cold check, and a second round on
19 Dec with one blind helper agent, Claude Opus 5.5; a third round on 19 Dec that transcribed copy A's frame 0051 with one more
blind helper, Claude Opus 5.5). The work through 19 December was checked only by AI agents. See the 20 December sample below. Full account: `beling/letters/1814-01-04/checks.md`.

- **What the frames are.** Copy B, "(Duplicate)": 0038 lower, 0039 (page 4), 0052R, 0053L, 0053R, 0054L. Copy C, "(Triplicate)":
  0054R-0057L (cover with Morris's clear words written above some lines, and the proposal). Copy A: 0050, 0051, 0052L (the proposal
  only; frame 0051 transcribed in round 3). 0036-0038 top are the letter of 17 December 1813. The target
  lists the letter once, under the old id `f0039`.
- **Transcription.** The builder's two readings were settled on 18 Dec, 144 differences before decoding and 32 doubts after it.
  The cold check found the 32 leaned toward the sense against the image. On 19 Dec all 32 were undone and every doubtful place
  (272: the 32, every [?] group, every difference settled on the other copies, the interlined 354 above 0038 line 8, the 62
  differences on 0039, and the cold check's own differences) was re-read on enlarged crops by two readers blind to the decode, the
  clear text and each other, under a rule written and hashed first. 88 places settled, 184 not; the open ones keep [?] with both
  readings in `transcription.txt` (version 3). Of the 32: 1 stood on the image, 10 reverted to the digit first written, 21 open.
  Group 354 ("has") is restored. Verdicts: `beling/letters/1814-01-04/image_verdicts.tsv` and "Transcription doubts" below.
- **Copies C and A.** Read on their own images at every hole of copy B and of 0039 (155 places), by the blind helper against the
  31 Oct 2026 transcription, with a third reading where they differed (`collation_three_copies.tsv`). On 100 random undoubted groups
  of B, copy C has the same group at 90 of 98 places located and A at 31 of 31 (`copy_agreement.txt`).
- **Copy A's frame 0051 (round 3, 19 Dec 2026).**
  - *Transcription.* Both pages (56 lines, about 1,336 groups) were transcribed in full by two readers working blind from the
    image. Before they began, the nine holes in the range were set aside and hashed. Reader 1 had seen the nine hole words and
    round 2's digit sheets; reader 2 had not.
  - *Settling.* The readers differed or doubted at 144 sites. Both re-read every site on crops under round 2's settling rule. In
    all, 1,170 group places are settled and 166 keep [?] (`copyA_frame0051_transcription.txt`, `copyA_frame0051_verdicts.tsv`).
  - *Agreement.* A's settled groups equal B's at 1,067 of 1,124 aligned places (0.949). They equal the 31 Oct 2026 transcription
    of C at 1,077 of 1,147 places (0.939). All three agree at 1,020 of 1,101 places with unflagged groups in each
    copy. The independent check excluded 13 places flagged in C. The pairwise counts and word readings are unchanged.
  - *The nine holes.* Copy A closes one: ancient, where A writes 49 528 393 (an-ci-ent) and B and C write 449 (point). A has the
    same groups as B or C at not (1206), his (1284), collected, declare, named and [264]. A's group is not settled at are (both
    readers 981, as in B and C, no value in the key) and at those (105? or 1057; the key's group is 1051).
  - *Words taken from C.* Of the 32 words round 2 took from copy C in this range, A agrees at 24, is not settled at 7 and differs
    at 1. That one is legitimacy, where A writes 1080, one digit from 1086, a slip of A's own. No word changes.
- **Superseded counts of 19 December** (`word_share.py`; upstream `v10_relabel.measure_text` in brackets):
  copy B alone (`reading_copyB_alone.txt`) 1,991 words, 159 holes, 0.920 (0.929);
  the three coded copies (`reading.txt`: B as base, 124 words carried by C or A, listed in `carriers.tsv`) 1,990 words, 35 holes,
  0.982 (0.983; round 2: 36 holes, 0.982).
  The thirteen texts: 4,251 words, 52 holes, 0.988 with the three-copy reading; 4,252, 176, 0.959 with copy B alone (unchanged).
- **Key on these pages.** The builder's frozen measure (FreeTSA-stamped manifests) stands as reported: the blind helper's
  transcription missed its pass mark, the settled one met it on the proposal pages; it is not a held-out test in the README's sense.
- **Who read it before.** No contemporary decipherment of any coded copy is known; the text is known from Morris's clear copies
  (0046-0047, M37 roll 2 395-396, 0059-0064). Every counted word comes from the code sheet applied to a coded copy's groups.
- The seven remaining comparisons in A and C are now done. See the table under Transcription doubts. Where a 1 and 7 differ
  we retain the image verdict and apply the one-digit rule only within words as described in `checks.md`. The clear interlinear
  words on C do not enter the count.

## The number 981: *are* and *arc* (26 December 2026, issue #4114)

Pointed out by Joshua Farrow (warrofua) with Claude, CC BY 4.0. Row 681 of the code sheet (Morris 981) has no value in
`beling/key/codebook_M97_13_transcription.csv`, because the numerical half has *are* and the alphabetical half *arc*. Writers used it for both:

- *are*: a clerk's word over 981 in Claiborne's letter ("three hundred men are ordered", `claiborne/transcription.txt`), and a clerk's word over
  681 twice in the papers of J. Q. Adams (`../jqa/code_table.tsv`, the same code in its usual numbering).
- *are*: Morris to Monroe, Sanlucar, 8 November 1813, "and the americans without the walls are of the sa[me] opinion", against a clear copy
  of the time (M31 roll 14 frames 0032 and 0020; both frames opened in the review: 285 1197.152 981 76 285 stands over against "the walls are of the").
- *arc*: Morris, 24 March 1815, 573.981.1034.953 "scarcely".

So "as there are times" in the letter of 4 January 1814 (0053 left, line 10; 981 in B and C, and 981 as read, not settled, in A) is read from the sheet, and is no
longer a hole. The csv file is left as it was, because `beling/SHA256SUMS.txt` fixes it; the two values are recorded here.

Two more coded letters of Morris are not in this folder. Both have a clear copy of the time: Sanlucar, 8 November 1813 (M37 roll 2 frames 0389-0390,
0393-0394 and M31 roll 14 frame 0032; clear copy M31 roll 14 frames 0020-0023), and Puerto de Santa Maria, 26 November 1813 (M37 roll 2 frames 0391 left and
0394; clear copy M31 roll 14 frames 0023-0025). Joshua Farrow copied both line by line on 27 December 2026 (issue #4114): `letters_nov1813/`.
All 752 and 299 groups have a value on the sheet; it does not give 4 of 517 and 5 of 202 cipher words (slips of the encoder or copyist, and one short form).
The clear copies were known, so the two letters are a test of the sheet and are not in the counts above. There is a third coded copy of 26 November on
M31 roll 14 frames 0033 (bottom) and 0034, and the 8 November copy runs on to the top of frame 0033.

## Two more letters of the series: 17 December 1813 and 14 January 1814 (Triplicates), 19 December 2026 (round 2)

Andrew Beling with AI readers (Claude Opus 5.5). The two readers revisited every disputed group after an independent check.
The tables include the candidates and their image verdicts.

### Whose reading this is

- **17 December 1813.** The text was never unknown: Morris sent a contemporary clear copy (M31 roll 14 frames 0040-0045), and the second
  coded copy (NARA M37 roll 2 frames 391R-392L) was decoded by us with the surviving code sheet on 30 Oct 2026 as the blind control of
  pull request 200 (bundled in `beling/tests/`). This round adds the first transcription and decode of the third witness, the M31
  Triplicate, collated with the M37 copy. It is a check of the code sheet and of the copies, not a new reading of the letter.
- **14 January 1814.** **First deciphered in 1814 by a clerk of the State Department**, whose decipherment is written over the groups
  of Morris's original (frame 0066; postscript on 0069 right, again on 0070 right). Our decode of the Triplicate with the surviving
  code sheet, collated with the Duplicate (0067R-0068) and the original's groups, is a check of the clerk's reading, not a first
  reading. It agrees with him throughout and corrects two figures of our own October working copy of his words (4th, 29th).

### The counts (target `word_share.py`, cipher words only)

| Letter | Copy read | This copy alone | With the other coded copies | Words carried by another copy |
|---|---|---|---|---|
| Cadiz, Friday 17 Dec 1813, "(Triplicate)" | 0036, 0037, 0038 top | 575 words, 68 holes, **0.882** (read in part) | 575 words, 21 holes, **0.963** (over the bar if collated) | 47 from M37 |
| Cadiz, 14 Jan 1814, "(Triplicate)", P.S. 19 Jan | 0057 left (lower) and right, 0058 | 353 words, 25 holes, **0.929** (read in part) | 353 words, 6 holes, **0.983** (over the bar if collated) | 16 from the Duplicate, 3 from the original (clerk's words in view) |

By the README read bar each letter is *read in part* on its own copy and would be *read* on the collated reading. It is recorded as read in part (see the top of this file). The precedent in this target is No. 27 ("Text follows Copy A, using Copy B where A is at
fault"). In both letters the other copies were read **after** this copy had been decoded, at this copy's holes (unlike No. 18, where
the copies were collated before decoding); the agreement of the copies over every place is reported below so that the collation can be
judged.

### How the doubts were settled

Rule written and hashed before any crop was viewed (work folder `SETTLING_RULE.md`, two amendments, hashes in `SETTLING_RULE.sha256`;
conventions shared with the round on the letter of 4 January 1814: `CONVENTIONS.md`). Every group of the Triplicates that carried a
doubt mark (111), that had been changed after decoding (28), or that the independent check read differently (8, with 474/479 and
1107/1117): 133 groups, re-read on enlarged greyscale crops by two readers, with a sheet of Morris's own digits from clear places on the
same pages. Reader 1 is the main agent (it had seen the first package and the sense; it had also seen the first package's settled
digit at each site, which leans its answers toward the first-written digit); reader 2 a blind helper (images, anchors and the digit sheet
only). A group is settled when both give the same digits and neither marks a digit "cannot tell". The decode was applied afterwards.

- **133 groups: 37 settled, 96 not settled.** Of the 111 doubt marks, 32 were settled (31 as first written, one changed: 968 to 908 at
  36.18) and 79 keep their mark.
- **The 28 changes made after decoding in the first package: 3 settled on the image, all to the digit first written** (36.01 1546, not
  1545; 36.01 896; 57R.05 1244, not 124); **25 not settled.** Of these, both readers read the first-written digit (one with a doubt) in 5
  (1460, 317, 319, 1358, 1045), the adopted one in 1 (476); in the rest the readers disagree, the blind reader usually giving the digit
  adopted after decoding and reader 1 the first-written one. The 38.02 stroke (923[5].1296 or 923.1296[5]) is not agreed.
- **474/479 (57L.04)**: both readers read 479 (who), one could not exclude 4; not settled on the Triplicate; the Duplicate's 479 is clear
  and settled, so "who" is carried by the Duplicate. **1107/1117**: reader 1 1117, reader 2 117 (two or three strokes at the gutter); not
  settled; the Duplicate's 202.959.1117 is settled, so "Bayonne" is carried by the Duplicate.
- A word on a group not settled is a hole in that copy, except where the README sentence "read either way" applies, and only when it is
  the only doubt in the word (`CONVENTIONS.md`).

### Agreement of the copies over every place

- **17 Dec 1813, Triplicate and M37**: every group aligned with our October one-reader transcription of M37 (24 Oct 2026, with the
  30 Oct image corrections): 547 of 808 paired groups identical (0.677; that transcription was made by one agent with the clear copy
  in view and is noisy). On the M37 image, a random control sample of 40 groups where the Triplicate has no doubt (seed 17121813), read
  by the blind reader: 35 identical. At the 68 hole words, M37 was read by both readers: 47 words carried, 21 not.
- **14 Jan 1814, Triplicate and Duplicate**: the whole Duplicate transcribed by the blind reader and aligned with the Triplicate: 509 of
  533 paired groups identical (0.955; 0.988 where neither side is doubtful). Reader 1 re-read every place where they differ or either
  is doubtful (50 places): 30 settled, 15 of them to the Triplicate's reading and 15 to another (mostly this copy's doubtful groups).
  The Duplicate has interlinear words of its own only over its first coded line; no word taken from it lies under them.
- **Original (0066, 0069R)**: read at 17 places (the six holes the Duplicate does not carry, and the eleven places the first package
  took from it), by both readers, with the clerk's words in view: 12 settled. Three words are taken from it: Emperor (1516), some (1350),
  communications (1541.1065<). It differs from the other two copies at least at 162/102 (57R.09, "retains") and has no group where the
  Triplicate has 606 and the Duplicate 1069 ("please to address").

### Frozen measures of the code sheet (as they fell; not rerun)

Frozen before decoding (first package, MANIFEST_v1 and v2 with FreeTSA receipts of 19 Dec 2026); not held-out tests, the sheet being
applied unchanged. 17 Dec 1813: recall 0.776 against the mark 0.85, precision 0.907 against 0.90: **missed** on recall. 14 Jan 1814:
recall 0.710 against 0.80, precision 0.874 against 0.85: **missed** on recall. The figure 0.805 for the January letter is a **diagnostic
made after the fact** (the frozen clear file's note lines removed from the scored span); it is not the measure and changes nothing.

## No. 27 compared with the third copy, 10 December 2026

Andrew Beling's reading of 24 March 1815 used copies A and B. The third copy identified by the catalogue has a contemporary decipherment between the lines. Its heading reads “No. 27.” In Erving's instructions the annotator writes “under your care until my arrival.” The two other copies both have 572.1001 at “care.” The third copy also supplies “no” in “lose no time” and has 1515 and 1519 where the other copies appeared to have 1575 and 1579. These readings support “ordinary” and “troops” with the existing key. The date of Brent's departure reads 13th in A and 12th in B and C.

Erving enclosed a copy of his 20 February letter with his dispatch of 28 February. It independently confirms “care,” the otherwise missing “no,” and “suitable instructions.” [James Monroe Papers, reel 5, image 1099](https://www.loc.gov/resource/mss33217.005/?sp=1099), [image 1100](https://www.loc.gov/resource/mss33217.005/?sp=1100).

The revised reading has 775 of 778 counted words supported (previously 761); 773 of 778 after the round 34 review (below). Two groups and one conjectural word remain. Across all thirteen Morris texts the existing count is now 2,561 of 2,609. The manuscript references, variants and limits are in the [third-copy comparison](beling/letters/1815-03-24/third_copy.md).

## Cevallos and the Spanish enclosures, 10 December 2026

Erving’s dispatch No. 4 preserves copies of the 20 November 1814 note in Spanish and in English. The National Archives copy is on M31 roll 15, frames 0099–0100. A duplicate in the James Monroe Papers, series 1, reel 5, images 916–917, supplies a second comparison. Both Spanish copies confirm *elevado*, *Mr*, *época*, *tiene*, *el* and *vida*. They also agree on *efectivo* after *reconocimiento* and *confidencialmente* after *conmigo*. Morris’s encoded text goes directly across both positions. The two copies vary elsewhere, including in the opening words of the third paragraph. [Comparison with the coded lines and both translations](beling/letters/1814-11-20_Cevallos/enclosures.md).

The coded reading now has 306 of 306 words supported, previously 300. Across the thirteen Morris texts the combined count after both December comparisons is 2,567 of 2,609 (98.4%). The surviving key still gives literal misfits at several of these positions.

## Relative and the commanders in No. 24, 10 December 2026

The December clerk supplies “U States” in the proposed declaration of war and “relative” before “to Louisiana and Florida.” In 842.145[3], the stroke can remove the n of June. Under I/J and U/V the remaining Jue gives ive, completing relat-ive. The same pair now reads at two sites in No. 18. The court newspaper of 3 December names both of the expedition commanders, Pascual Liñan and Pablo Morillo. The literal Murillo in Morris’s dispatch is retained. [Sources and line comparison](beling/letters/1814-12-30_No24/december_checks.md).

No. 18 has 301 of 308 counted words supported (previously 299). No. 24 has 131 of 131 (previously 128 of 130). Expanding the single bracketed guess for “United States” adds one counted word under word_share.py. Across all thirteen texts 2,572 of 2,610 are supported (38 holes).

## The post office and actual in Nos. 19 and 28, 10 December 2026

No. 19 says the post office “cautiously guards against the introduction of foreign papers.” Group 515 gives *cause* on both halves of the key. The two withdrawal marks remove s and e, leaving *cau* before the intact *ti-ous-ly*. For *actual*, October’s 1150 and May’s 1151 and 1153 all differ by one digit from 1154. Its value *val* gives *ual* under the key’s U/V convention. The reading marks the three corrected syllables. No. 19 moves from 100 to 102 of 104 coded words, and No. 28 from 70 to 71 of 71. The total is 2,575 of 2,610 with 35 gaps. [Manuscripts, key rows and candidate test](beling/letters/1814-10-27_No19/october_may_checks.md).

## Transcription doubts

### Independent check and final counts, 20 December

A separate AI reviewer (GPT-6) twice reproduced the three decodes and both totals. The reviewer also checked the marked
words against the tables and the 328 Claiborne entries against the reading. Before seeing the texts or key, the reviewer
read parts of twelve manuscript lines. The [sample](beling/winter_sample.tsv) agrees on 176 of 215 numeric groups, or
161 of 179 where neither transcription marks a doubt. The sample includes faint writing and was not random. This is a
check on transcription difficulty, not a measure of word accuracy. We kept the earlier paired image verdicts where this
reader differed and made no change from the decoded sense.

The check exposed
overlapping annotations in B. We restored the doubtful base groups from the original transcription at F52R.L03 group 21
(380), F52R.L24 group 21 (1101), F53L.L01 group 30 (115) and F53L.L09 group 17 (1206). At F39.L25 groups 4–5
both readers wrote 5127. The division into 512 and 7 stays doubtful in B, and C supplies Caracas. The remaining two
out-of-range B groups, 1832 and 1856, are agreed image readings. Both words are holes in B. In A, 7356 (T062) and 7713
(T133) are explicitly doubtful. At S197 the first reader's middle digit in 5?2 is retained as a question mark.
For the December letter we aligned the word numbers from M057 onwards with the final reading.

A word with two disputed digits or a disputed digit and a correction now stays open on that copy. This stricter
rule removes twelve words from the earlier count for B. Two AI readers (GPT-6) independently transcribed the
extra positions on enlarged strips before comparison with the key. The readers had seen other parts of this
work. No answer or plaintext accompanied the strips. Three initially misplaced strips were replaced, and X01
overlaps the edge of one earlier strip. One further reading uses the paired image verdicts on A's frame 0051
of 19 December. The following results supersede the earlier per-group classifications. The two readings are in
[`winter_recheck.tsv`](beling/letters/1814-01-04/winter_recheck.tsv).

- **Anglo-American** (S062, N01, N08). A 1101 doubtful and C 1565 doubtful. Remains a hole.
- **injuries** (S067, N02, N06). C 146 or 1416. A unclear. Remains a hole.
- **purposely** (S101). Andrew Beling favored 196 in both strips and noted the preceding group.
  X01 is copy A, frame 0050 line 19, groups 24–28. X02 is the Triplicate C, frame 0055 left
  line 15, groups 1–5. The labels identify the two image strips. The little triangle after 683
  marks the past participle. See [the comparison](beling/letters/1814-01-04/checks.md#five-groups-in-the-enclosure)
  for the independent readings and why the word stays open.
- **philanthropy** (S102 and S103, M01, M08). A and C agree on 427 121 49 1057. The last group is uncertain on both. Remains a hole.
- **Emissaries** (S106 and S107, M02, M06). C F55L.L16 1043 568 649< = emi sa ry with plural. Counted from C.
- **Perdido** (S123 and S124, M05, M07). A 423 734 then 51 or 57. C 422? 734 then 61 or 51. Remains a hole.
- **American** (S136 and S137, A 0051). A F51L.L11 1565 1101 = America N, both settled. Counted from A.
- **aggrandizement** (S146, N05). C F55R.L15 21[c] 829 733 966[55] 937, with 829 to 820 for ran under the one-digit rule. Counted from C.
- **faculties** (S183, N07). C F56L.L12 1204 1177 115[5] = fac ult iest less t. Counted from C.
- **value** (S209, M03, M04). C F56L.L27 and A F52L.L04 1154 1158 = val ve, U/V interchangeable. Counted from C.
- **usurpation** (S226, N03, N04). The letters represented by group 414 remain uncertain in both witnesses. Remains a hole.
- **guaranteed** (S241, N09, N10). C F56R.L17 supplies 338 for gu, then B 980 973 1020[c]. Counted from B+C.

The six supported words leave 41 holes in the collated letter. The Claiborne check also located the clear word
*are* between 129 and 1409 on T260 roll 8 image 0409, and group 936 (men) after eighty on 0045. No separate
gloss of 936 is clear on the film. See the key at 636. Neither change affects the Morris figures.

### Seven positions in the proposal, rechecked 20 December

Two independent AI readers (GPT-6) transcribed fourteen shuffled, unlabelled greyscale strips of the two other
witnesses before consulting the key. Neither saw the current reading. The preparer had seen two number strings
while locating the relevant lines. The preparer's reading therefore did not adjudicate either blind reader.
The enlarged images carried ticks in the margins only. The two readings and agreements are in
[`seven_sites.tsv`](beling/letters/1814-01-04/seven_sites.tsv). A difference or a question mark by either reader
keeps a group open. This corrects the earlier generalisation that the copies all agree. No word changed.

| Gap | Places in A and C | Result on the image and under WE028 |
|---|---|---|
| cultivation | K12, K01 | 561 792 with a stroke 101 in A, last digit uncertain in C. The groups give cu, lot with a deletion and I/J. The ending is also faulty in B. |
| obtained | K02, K07 | C has 67 (obtain). The following shape could be the participle mark or an angular digit. A is faint. |
| Bonaparte | K04, K09 | A has 1102 410 (na part). C's 1102 is doubtful. No complete name. |
| acquired | K05, K06 | C appears to have 7 1563 with an angle. Division is uncertain, and ac quire with an angle lacks the past mark. A is indistinct. |
| [601.140.101.637] | K08, K11 | C confirms the four groups, giving oot it I/J ous. In A only 140 is secure between the two readings. |
| transformation | K13, K03 | Both copies have 852 and 764 around a disputed 1560 or 1566. No secure intervening syllable. |
| renegados | K10, K14 | 844 1026 followed by 1351 or 1357 with an angle in both. Neither last group supplies the required ending. |

The film leaves at least one disputed witness at each position. A sharper view of M31 roll 14 frames 0052 left and
0056, or an additional correctly coded copy, is needed. A clear copy cannot settle the ink.

### Six key entries on M97 roll 13

On 20 December the preparer inspected the numerical sheet (1057) and the corresponding alphabetical entries (1056).
Entries 253 and 257 are sort and speci, respectively. 352 gives no on 1057, while the other half numbers no as 452.
900 has no word on 1057. Entry 1420 gives igue. At 24 the handwritten entry on 1057 looks like Struct, but the print
after stru on 1056 is faint. A second AI reader independently reached the same limit on 24. We keep the uncertainty in
the key file and the hole in the reading. No key value was changed.

### 4 January, base copy and frame 0051


- 143 (F38.L02 group 11, letter of 4 Jan 1814, copy B; S001) - read: 143; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 143; word "relative": OK.
- 130 (F38.L02 group 23, letter of 4 Jan 1814, copy B; S002) - read: 130 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 130 (SSU), reader 2 1361 (LSLS); not settled (partial: edge, blot or not found); word "is": HOLE.
- 1104 (F38.L03 group 3, letter of 4 Jan 1814, copy B; S003) - read: 1104; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1104; word "very": HOLE.
- 968 (F38.L03 group 12, letter of 4 Jan 1814, copy B; S004) - read: 968; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 968; word "and": OK.
- 400 (F38.L03 group 15, letter of 4 Jan 1814, copy B; S005) - read: 400; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 400; word "supporters": OK.
- 1504 (F38.L03 group 19, letter of 4 Jan 1814, copy B; S006) - read: 1504 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1504 (SSLS), reader 2 1564 (SSLS); not settled (readers differ); word "unknown": ALREADY.
- 126 (F38.L04 group 1, letter of 4 Jan 1814, copy B; S007) - read: 126; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 126; word "in": OK.
- 524 (F38.L04 group 5, letter of 4 Jan 1814, copy B; S008) - read: 521; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 521; word "certain": OK.
- 204 (F38.L04 group 6, letter of 4 Jan 1814, copy B; S009) - read: 204 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 264 (SUS), reader 2 14 (LL); not settled (readers differ); word "certain": HOLE.
- 1067 (F38.L04 group 13, letter of 4 Jan 1814, copy B; S010) - read: 1067; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1067; word "Native": OK.
- 1356 (F38.L04 group 18, letter of 4 Jan 1814, copy B; S011) - read: 1356 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1350 (SSSU), reader 2 1356 (SSSL); not settled (readers differ); word "Spanish": CLAUSE.
- 1067 (F38.L07 group 10, letter of 4 Jan 1814, copy B; S012) - read: 1067 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1067 (SSUS), reader 2 1067 (SSLL); not settled (same digits, a digit marked U); word "relative": CLAUSE.
- 953 (F38.L07 group 16, letter of 4 Jan 1814, copy B; S013) - read: 953 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 953 (USS), reader 2 653 (LSS); not settled (readers differ); word "territories": HOLE.
- - (F38.L08 group 0, letter of 4 Jan 1814, copy B; S014) - read: 354; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 354; word "has": OK.
- 1304 (F38.L08 group 2, letter of 4 Jan 1814, copy B; S015) - read: 1304; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1304; word "State": HOLE.
- 1069 (F38.L08 group 6, letter of 4 Jan 1814, copy B; S016) - read: 1069 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1069 (SSUS), reader 2 1069 (SSLS); not settled (same digits, a digit marked U); word "to": HOLE.
- 280 (F38.L08 group 9, letter of 4 Jan 1814, copy B; S017) - read: 280; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 280; word "Cortes": OK.
- 1203 (F38.L08 group 12, letter of 4 Jan 1814, copy B; S018) - read: 1203 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1203 (SUSS), reader 2 1103 (SUSS); not settled (readers differ); word "change": ALREADY.
- 1260 (F38.L08 group 14, letter of 4 Jan 1814, copy B; S019) - read: 1260; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1260; word "now": HOLE.
- 393 (F38.L08 group 18, letter of 4 Jan 1814, copy B; S020) - read: 393 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 393 (UUS), reader 2 343 (SLS); not settled (readers differ); word "adopted": ALREADY.
- 1590 (F38.L09 group 12, letter of 4 Jan 1814, copy B; S021) - read: 1590 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1590 (SSSU), reader 2 1590 (SSLL); not settled (same digits, a digit marked U); word "should": HOLE.
- 10 (F38.L10 group 8, letter of 4 Jan 1814, copy B; S022) - read: 10 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 16 (SU), reader 2 10 (SL); not settled (readers differ); word "afforded": CLAUSE.
- 472 593 (F38.L11 group 1, letter of 4 Jan 1814, copy B; S023) - read: 472 593 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 472 593 (LSS SLS), reader 2 472 503 (LSS SLS); not settled (readers differ); word "shall / what": HOLE, OK.
- 949 (F38.L11 group 7, letter of 4 Jan 1814, copy B; S024) - read: 949; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 949; word "determination": OK.
- 1067 (F38.L11 group 13, letter of 4 Jan 1814, copy B; S025) - read: 1067 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1069 (SSLU), reader 2 1069 (SSLL); not settled (same digits, a digit marked U); word "relative": SLIP.
- 80 (F38.L11 group 17, letter of 4 Jan 1814, copy B; S026) - read: 80 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 80 (US), reader 2 80 (UL); not settled (same digits, a digit marked U); word "recognition": CLAUSE.
- 1356 (F38.L12 group 1, letter of 4 Jan 1814, copy B; S027) - read: 1356 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1350 (SSSU), reader 2 1356 (SSSL); not settled (readers differ); word "Spanish": CLAUSE.
- 799 (F38.L12 group 12, letter of 4 Jan 1814, copy B; S028) - read: 799 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 709 (SUL), reader 2 739 (SUL); not settled (readers differ); word "pride": CLAUSE.
- 136 (F38.L12 group 21, letter of 4 Jan 1814, copy B; S029) - read: 136; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 136; word "is": OK.
- 1382 (F38.L13 group 1, letter of 4 Jan 1814, copy B; S030) - read: 1382 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1382 (SSLU), reader 2 1382 (SSSL); not settled (same digits, a digit marked U); word "excited": SLIP.
- 900 (F38.L13 group 4, letter of 4 Jan 1814, copy B; S031) - read: 900 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 900 (SUU), reader 2 900 (SUS); not settled (same digits, a digit marked U); word "Madrid": HOLE.
- 361 (F38.L13 group 5, letter of 4 Jan 1814, copy B; S032) - read: 361 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 301 (SUS), reader 2 361 (SLS); not settled (readers differ); word ",": NA.
- 451 (F39.L01 group 11, letter of 4 Jan 1814, copy B; S033) - read: 457; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 457; word "policy": SLIP.
- 359 (F39.L02 group 1, letter of 4 Jan 1814, copy B; S034) - read: 359 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 350 (SSL), reader 2 350 (SSU); not settled (same digits, a digit marked U); word "have": HOLE.
- 567 (F39.L02 group 4, letter of 4 Jan 1814, copy B; S035) - read: 567 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 507 (SUS), reader 2 507 (SUS); not settled (same digits, a digit marked U); word "always": CLAUSE.
- 682 (F39.L02 group 8, letter of 4 Jan 1814, copy B; S036) - read: 682; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 682; word "force": OK.
- 401 (F39.L04 group 4, letter of 4 Jan 1814, copy B; S037) - read: 401 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 401 (SLL), reader 2 461 (SLS); not settled (readers differ); word "troops": ALREADY.
- 750 (F39.L05 group 6, letter of 4 Jan 1814, copy B; S038) - read: 750 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 750 (SSL), reader 2 752 (SLL); not settled (readers differ); word "disposition": HOLE.
- 1546 486 (F39.L05 group 11, letter of 4 Jan 1814, copy B; S039) - read: 1546 486 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1546 486 (SSSU SSL), reader 2 1548 480 (SSLL SSS); not settled (readers differ); word "circumstances / will": HOLE.
- 839 (F39.L06 group 10, letter of 4 Jan 1814, copy B; S040) - read: 839 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 830 (SSU), reader 2 830 (SSL); not settled (same digits, a digit marked U); word "Regency": SLIP.
- 1169 (F39.L06 group 13, letter of 4 Jan 1814, copy B; S041) - read: 1169 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1109 (SSUS), reader 2 1169 (SSLS); not settled (readers differ); word "views": HOLE.
- 1204 (F39.L06 group 16, letter of 4 Jan 1814, copy B; S042) - read: 1204 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1204 (SSSU), reader 2 1204 (SSSL); not settled (same digits, a digit marked U); word "facilitated": ALREADY.
- 1093 (F39.L07 group 6, letter of 4 Jan 1814, copy B; S043) - read: 1093 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1093 (SSUS), reader 2 1093 (SSLS); not settled (same digits, a digit marked U); word "left": HOLE.
- 1351 (F39.L07 group 15, letter of 4 Jan 1814, copy B; S044) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1357; word "soon": HOLE.
- 280 (F39.L07 group 19, letter of 4 Jan 1814, copy B; S045) - read: 280 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 28 (SS), reader 2 285 (SSU); not settled (partial: edge, blot or not found); word "Cortes": HOLE.
- 966 (F39.L08 group 6, letter of 4 Jan 1814, copy B; S046) - read: 966 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 966 (SSU), reader 2 365 (LLS); not settled (readers differ); word "organized": HOLE.
- 136 (F39.L08 group 22, letter of 4 Jan 1814, copy B; S047) - read: 136 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 13 (SS), reader 2 135 (SSU); not settled (partial: edge, blot or not found); word "Morris": HOLE.
- 721 (F39.L09 group 2, letter of 4 Jan 1814, copy B; S048) - read: 721; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 721; word "democratic": OK.
- 1351 (F39.L10 group 5, letter of 4 Jan 1814, copy B; S049) - read: 1351 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1357 (SSSL), reader 2 1351 (SSSL); not settled (readers differ); word "Jefferson": CLAUSE.
- 101 1351 (F39.L10 group 8, letter of 4 Jan 1814, copy B; S050) - read: 101 1351 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 101 1357 (SLS SSSL), reader 2 101 1351 (LSL SSSL); not settled (readers differ); word "Madison": CLAUSE, OK.
- 396 51 (F39.L11 group 1, letter of 4 Jan 1814, copy B; S051) - read: 396 51 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 390 57 (SSU SL), reader 2 390 57 (SLS SS); not settled (same digits, a digit marked U); word "epocha": HOLE (both groups of epocha slipped: no read group left).
- 51 (F39.L11 group 9, letter of 4 Jan 1814, copy B; S052) - read: 57; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 57; word "strong": SLIP.
- 1013 1319 1201 (F39.L11 group 13, letter of 4 Jan 1814, copy B; S053) - read: 1013 1319 1201 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1013 1319 1201 (SSSS SSSL SSSU), reader 2 1073 1310 1207 (SLLS SSSS SSLL); not settled (readers differ); word "proofs / repeated": CLAUSE, HOLE.
- 12 (F39.L11 group 22, letter of 4 Jan 1814, copy B; S054) - read: 12 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 12 (SS), reader 2 129 (SSL); not settled (partial: edge, blot or not found); word "intentions": ALREADY.
- 1018 1151 (F39.L12 group 3, letter of 4 Jan 1814, copy B; S055) - read: 1018 1151 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1078 1157 (SSUS SSSL), reader 2 1078 157 (SUSS SSS); not settled (readers differ); word "effectuate": HOLE, SLIP.
- 133 (F39.L12 group 10, letter of 4 Jan 1814, copy B; S056) - read: 133 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 133 (SLS), reader 2 133 (SUL); not settled (same digits, a digit marked U); word "separation": CLAUSE.
- 138 (F39.L12 group 14, letter of 4 Jan 1814, copy B; S057) - read: 138 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 138 (SSU), reader 2 138 (SSL); not settled (same digits, a digit marked U); word "Spanish": CLAUSE.
- 126 (F39.L12 group 23, letter of 4 Jan 1814, copy B; S058) - read: 126 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 120 (SSU), reader 2 126 (SSL); not settled (partial: edge, blot or not found); word "in": HOLE.
- 659 (F39.L13 group 7, letter of 4 Jan 1814, copy B; S059) - read: 659 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 659 (SSL), reader 2 1069 (SLLS); not settled (readers differ); word "1810": HOLE.
- 470 (F39.L13 group 19, letter of 4 Jan 1814, copy B; S060) - read: 470; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 470; word "West": OK.
- 892 (F39.L13 group 25, letter of 4 Jan 1814, copy B; S061) - read: 892 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 8 (S), reader 2 8 (S); not settled (partial: edge, blot or not found); word "by": HOLE.
- 787 1565 1101 (F39.L14 group 3, letter of 4 Jan 1814, copy B; S062) - read: 787 1565 1101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 787 1565 1101 (SSS SSUS SSSU), reader 2 787 1505 1101 (LLL SSLS SSLS); not settled (readers differ); word "American / Anglo": CLAUSE, OK.
- 431 3 (F39.L14 group 14, letter of 4 Jan 1814, copy B; S063) - read: 431 3 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 431 3 (LSL S), reader 2 43 13 (LS LL); not settled (readers differ); word "despicable": CLAUSE, HOLE.
- 1463 (F39.L14 group 20, letter of 4 Jan 1814, copy B; S064) - read: 1463 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1453 (SSUS), reader 2 1453 (SLLS); not settled (same digits, a digit marked U); word "stimulated": SLIP.
- 1069 (F39.L14 group 23, letter of 4 Jan 1814, copy B; S065) - read: 1069 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1069 (SSUU), reader 2 102 (SLL); not settled (partial: edge, blot or not found); word "to": HOLE.
- 1323 (F39.L15 group 1, letter of 4 Jan 1814, copy B; S066) - read: 1323; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1323; word "profit": OK.
- 126 146 (F39.L15 group 5, letter of 4 Jan 1814, copy B; S067) - read: 126 146 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 120 140 (SSU SSU), reader 2 126 140 (SSL LSL); not settled (readers differ); word "injuries": CLAUSE.
- 1290 (F39.L15 group 23, letter of 4 Jan 1814, copy B; S068) - read: 1290 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 129 (SSS), reader 2 1290 (SSLU); not settled (partial: edge, blot or not found); word "Peninsula": ALREADY.
- 1069 (F39.L16 group 2, letter of 4 Jan 1814, copy B; S069) - read: 1069 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1039 (SUUS), reader 2 1039 (SLLS); not settled (same digits, a digit marked U); word "to": HOLE.
- 192 (F39.L16 group 14, letter of 4 Jan 1814, copy B; S070) - read: 192; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 192; word "Rouge": OK.
- 285 (F39.L16 group 23, letter of 4 Jan 1814, copy B; S071) - read: 285 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 28 (SS), reader 2 285 (SSU); not settled (partial: edge, blot or not found); word "the": HOLE.
- 1578 (F39.L17 group 23, letter of 4 Jan 1814, copy B; S072) - read: 1578 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 157 (SSS), reader 2 157 (SSL); not settled (partial: edge, blot or not found); word "President": HOLE.
- 101 1351 1200 (F39.L18 group 2, letter of 4 Jan 1814, copy B; S073) - read: 101 1351 1200 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 101 1357 1200 (SLS SSSL SSSS), reader 2 106 1351 1200 (SSL SSSL SSLL); not settled (readers differ); word "Madison / was": CLAUSE, HOLE.
- 1556 (F39.L18 group 22, letter of 4 Jan 1814, copy B; S074) - read: 1556 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1656 (SSSU), reader 2 1656 (SLSL); not settled (partial: edge, blot or not found); word "notwithstanding": HOLE.
- 956 (F39.L19 group 19, letter of 4 Jan 1814, copy B; S075) - read: 956 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 956 (SUS), reader 2 956 (LSL); not settled (same digits, a digit marked U); word "year": ALREADY ([?and] of the builder).
- 1285 (F39.L19 group 23, letter of 4 Jan 1814, copy B; S076) - read: 1285; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1285; word "successively": OK.
- 49 (F39.L20 group 6, letter of 4 Jan 1814, copy B; S077) - read: 49; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 49; word "an": OK.
- 655 (F39.L20 group 17, letter of 4 Jan 1814, copy B; S078) - read: 655 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 659 (SSU), reader 2 659 (SSU); not settled (same digits, a digit marked U); word "1763": HOLE (1763: with S079).
- 654 (F39.L20 group 19, letter of 4 Jan 1814, copy B; S079) - read: 654 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 654 (SSU), reader 2 652 (SLL); not settled (readers differ); word "1763": HOLE.
- 7 (F39.L20 group 24, letter of 4 Jan 1814, copy B; S080) - read: 7 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 765 (SUL), reader 2 705 (SLL); not settled (readers differ); word "August": ALREADY.
- 654 (F39.L21 group 4, letter of 4 Jan 1814, copy B; S081) - read: 654 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 654 (SSL), reader 2 1524 (SLLL); not settled (readers differ); word "1813": HOLE.
- 133 938 (F39.L21 group 12, letter of 4 Jan 1814, copy B; S082) - read: 133 938; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 133 938; word "insurrection / mentioned": OK.
- 126 (F39.L21 group 16, letter of 4 Jan 1814, copy B; S083) - read: 126; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 126; word "in": OK.
- 1351 (F39.L22 group 19, letter of 4 Jan 1814, copy B; S084) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1357; word "Madison": SLIP.
- 1185 (F39.L23 group 16, letter of 4 Jan 1814, copy B; S085) - read: 1186; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1186; word "involving": SLIP.
- 1065 968 (F39.L23 group 21, letter of 4 Jan 1814, copy B; S086) - read: 1065 968 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1066 9 (SSSU S), reader 2 1066 9 (SSLL S); not settled (partial: edge, blot or not found); word "and / corruption": HOLE.
- 855 1351 (F39.L24 group 1, letter of 4 Jan 1814, copy B; S087) - read: 855 1351 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 855 1357 (SSS SSSL), reader 2 865 1351 (SLS SSSL); not settled (readers differ); word "treason": CLAUSE, HOLE.
- 568 (F39.L24 group 9, letter of 4 Jan 1814, copy B; S088) - read: 568 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 518 (SLS), reader 2 568 (SUS); not settled (readers differ); word "said": HOLE.
- 512 7 (F39.L25 group 4, letter of 4 Jan 1814, copy B; S089) - read: 512 7 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 5127 (SSSS), reader 2 5127 (SSSL); not settled (uncertain division); word "Caracas": HOLE.
- 1351 (F39.L25 group 13, letter of 4 Jan 1814, copy B; S090) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1357; word "Madison": SLIP.
- 1001 (F39.L25 group 24, letter of 4 Jan 1814, copy B; S091) - read: 1001 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1000 (SSSU), reader 2 1000 (SSSL); not settled (partial: edge, blot or not found); word "expressive": HOLE.
- 725 (F39.L26 group 3, letter of 4 Jan 1814, copy B; S092) - read: 726; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 726; word "deep": HOLE (deep is the whole-word group 725).
- 1371 (F39.L26 group 9, letter of 4 Jan 1814, copy B; S093) - read: 1371 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 137 (SSS), reader 2 1371 (SSSU); not settled (readers differ); word "success": HOLE.
-  (F39.L26 group 25, letter of 4 Jan 1814, copy B; S094) - read:  kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 4 (U), reader 2 4 (U); not settled (partial: edge, blot or not found); word "similar": ALREADY.
- 568 (F52R.L01 group 19, letter of 4 Jan 1814, copy B; S095) - read: 568 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 568 (SLL), reader 2 565 (SUS); not settled (readers differ); word "said": HOLE.
- 286 (F52R.L02 group 20, letter of 4 Jan 1814, copy B; S096) - read: 286; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 286; word "their": OK.
- 1060 (F52R.L02 group 22, letter of 4 Jan 1814, copy B; S097) - read: 1060; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1060; word "political": OK.
- 1065 (F52R.L02 group 25, letter of 4 Jan 1814, copy B; S098) - read: 1065 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1005 (SSUS), reader 2 1005 (SSLS); not settled (same digits, a digit marked U); word "constitutions": CLAUSE.
- 575 380 (F52R.L03 group 20, letter of 4 Jan 1814, copy B; S099) - read: 575 380 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 67 330 (SU SUS), reader 2 67 320 (SL LUS); not settled (readers differ); word "seduction": CLAUSE, HOLE.
- 380 (F52R.L03 group 21, letter of 4 Jan 1814, copy B; S100) - read: 380 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 330 (SUS), reader 2 320 (LUS); not settled (readers differ); word "seduction": CLAUSE.
- 136 (F52R.L04 group 8, letter of 4 Jan 1814, copy B; S101) - read: 136 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 196 (SUS), reader 2 196 (SLL); not settled (same digits, a digit marked U); word "purposely": CLAUSE.
- 1057 1332 (F52R.L05 group 9, letter of 4 Jan 1814, copy B; S102) - read: 1057 1332 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1067 1832 (SSUS SLSS), reader 2 1057 1832 (SSLS SLSS); not settled (readers differ); word "philanthropy": CLAUSE, SLIP.
- 1332 (F52R.L05 group 10, letter of 4 Jan 1814, copy B; S103) - read: 1832; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1832; word "philanthropy": SLIP.
- 1357 (F52R.L05 group 16, letter of 4 Jan 1814, copy B; S104) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1357; word "sons": HOLE.
- 1565 365 (F52R.L05 group 20, letter of 4 Jan 1814, copy B; S105) - read: 1565 365 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1505 365 (SSUS SSS), reader 2 1505 365 (SSLS SLS); not settled (same digits, a digit marked U); word "! / America": HOLE, NA.
- 1043 (F52R.L05 group 24, letter of 4 Jan 1814, copy B; S106) - read: 1043 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1043 (SSLU), reader 2 1043 (SLUU); not settled (same digits, a digit marked U); word "Emissaries": CLAUSE.
- 649 (F52R.L05 group 26, letter of 4 Jan 1814, copy B; S107) - read: 649 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 649 (SUS), reader 2 649 (LLS); not settled (same digits, a digit marked U); word "Emissaries": CLAUSE.
- 966 (F52R.L07 group 5, letter of 4 Jan 1814, copy B; S108) - read: 966 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 966 (SLU), reader 2 960 (SLL); not settled (readers differ); word "organize": CLAUSE.
- 274 (F52R.L07 group 22, letter of 4 Jan 1814, copy B; S109) - read: 274 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 279 (SSU), reader 2 270 (SSL); not settled (readers differ); word "temporary": SLIP.
- 1200 (F52R.L08 group 4, letter of 4 Jan 1814, copy B; S110) - read: 1200; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1200; word "was": OK.
- 163 (F52R.L08 group 23, letter of 4 Jan 1814, copy B; S111) - read: 163 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 163 (LSS), reader 2 1138 (SSLS); not settled (readers differ); word "revolutionists": HOLE.
- 278 (F52R.L09 group 7, letter of 4 Jan 1814, copy B; S112) - read: 278; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 278; word "intention": OK.
- 286 (F52R.L09 group 12, letter of 4 Jan 1814, copy B; S113) - read: 286; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 286; word "their": OK.
- 500 (F52R.L10 group 13, letter of 4 Jan 1814, copy B; S114) - read: 500 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 500 (SSU), reader 2 500 (SLL); not settled (same digits, a digit marked U); word "can": HOLE.
- 1308 (F52R.L10 group 19, letter of 4 Jan 1814, copy B; S115) - read: 1308 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1308 (SUUS), reader 2 1300 (SSUL); not settled (readers differ); word "precision": HOLE.
- 1104 (F52R.L10 group 23, letter of 4 Jan 1814, copy B; S116) - read: 1104 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1104 (SSSL), reader 2 1109 (SSSU); not settled (readers differ); word "names": HOLE.
- 649 (F52R.L11 group 15, letter of 4 Jan 1814, copy B; S117) - read: 649; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 649; word "Lowry": OK.
- 1004 (F52R.L11 group 21, letter of 4 Jan 1814, copy B; S118) - read: 1004 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1004 (SSUS), reader 2 1004 (SSLS); not settled (same digits, a digit marked U); word "destined": CLAUSE.
- 951 (F52R.L12 group 2, letter of 4 Jan 1814, copy B; S119) - read: 957; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 957; word "Mexico": SLIP.
- 512 (F52R.L12 group 8, letter of 4 Jan 1814, copy B; S120) - read: 572; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 572; word "Caracas": SLIP.
- 568 (F52R.L12 group 25, letter of 4 Jan 1814, copy B; S121) - read: 568 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 508 (SUS), reader 2 508 (SUS); not settled (same digits, a digit marked U); word "said": CLAUSE.
- 1364 (F52R.L12 group 27, letter of 4 Jan 1814, copy B; S122) - read: 1304; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1304; word "States": HOLE.
- 734 (F52R.L14 group 23, letter of 4 Jan 1814, copy B; S123) - read: 734 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 734 (SSU), reader 2 734 (SSL); not settled (same digits, a digit marked U); word "Perdido": CLAUSE.
- 51 (F52R.L14 group 24, letter of 4 Jan 1814, copy B; S124) - read: 57; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 57; word "Perdido": SLIP.
- 370 (F52R.L14 group 26, letter of 4 Jan 1814, copy B; S125) - read: 370 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 570 (USS), reader 2 570 (SSL); not settled (partial: edge, blot or not found); word "[370]": NA.
- 218 (F52R.L15 group 1, letter of 4 Jan 1814, copy B; S126) - read: 218 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 216 (SSU), reader 2 210 (SSL); not settled (readers differ); word "Before": HOLE.
- 380 (F52R.L15 group 6, letter of 4 Jan 1814, copy B; S127) - read: 380 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 380 (SSU), reader 2 380 (SSU); not settled (same digits, a digit marked U); word "during": HOLE.
- 1351 (F52R.L15 group 15, letter of 4 Jan 1814, copy B; S128) - read: 1351; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1351; word "Jefferson": OK.
- 571 (F52R.L16 group 24, letter of 4 Jan 1814, copy B; S129) - read: 571 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 571 (USS), reader 2 571 (USS); not settled (same digits, a digit marked U); word "same": HOLE.
- 951 (F52R.L20 group 19, letter of 4 Jan 1814, copy B; S130) - read: 957; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 957; word "Mexico": SLIP.
- 101 (F52R.L21 group 8, letter of 4 Jan 1814, copy B; S131) - read: 101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 107 (SSL), reader 2 101 (SLL); not settled (readers differ); word "insidious": CLAUSE.
- 649 136 1197 (F52R.L21 group 18, letter of 4 Jan 1814, copy B; S132) - read: 649 136 1197; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 649 136 1197; word "Emissary / is / wanting": OK.
- 540 (F52R.L22 group 24, letter of 4 Jan 1814, copy B; S133) - read: 540 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 546 (SSL), reader 2 540 (SSL); not settled (readers differ); word "Cortes": CLAUSE.
- 1564 (F52R.L23 group 21, letter of 4 Jan 1814, copy B; S134) - read: 1564 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1564 (SSLL), reader 2 1564 (SSUS); not settled (same digits, a digit marked U); word "known": ALREADY.
- 302 (F52R.L24 group 12, letter of 4 Jan 1814, copy B; S135) - read: 302; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 302; word "instigated": OK.
- 1565 1101 (F52R.L24 group 20, letter of 4 Jan 1814, copy B; S136) - read: 1565 1101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1505 1107 (SSUS SSSU), reader 2 1505 1101 (SSLS SSLS); not settled (readers differ); word "American": CLAUSE.
- 1101 (F52R.L24 group 21, letter of 4 Jan 1814, copy B; S137) - read: 1101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1107 (SSSU), reader 2 1101 (SSLL); not settled (readers differ); word "American": CLAUSE.
- 164 (F52R.L25 group 17, letter of 4 Jan 1814, copy B; S138) - read: 164 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1164 (USSS), reader 2 1114 (SULS); not settled (readers differ); word "Rio": HOLE.
- 96 (F53L.L01 group 19, letter of 4 Jan 1814, copy B; S139) - read: 96; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 96; word "of": ALREADY.
- 1565 1101 (F53L.L01 group 21, letter of 4 Jan 1814, copy B; S140) - read: 1565 1101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1505 1101 (SSUS SLSS), reader 2 1505 1101 (SSLS SSLL); not settled (same digits, a digit marked U); word "American": CLAUSE, OK.
- 1389 115 (F53L.L01 group 29, letter of 4 Jan 1814, copy B; S141) - read: 1389 115 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1389 1 (SUSS S), reader 2 1384 15 (SLLS SU); not settled (partial: edge, blot or not found); word "exist": HOLE.
- 115 (F53L.L01 group 30, letter of 4 Jan 1814, copy B; S142) - read: 115 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1 (S), reader 2 15 (SU); not settled (partial: edge, blot or not found); word "exist": HOLE.
- 972 (F53L.L03 group 1, letter of 4 Jan 1814, copy B; S143) - read: 972; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 972; word "annihilate": OK.
- 1000 (F53L.L03 group 3, letter of 4 Jan 1814, copy B; S144) - read: 1000 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 10 (SS), reader 2 1069 (SSUL); not settled (partial: edge, blot or not found); word "annihilate": HOLE.
- 623 (F53L.L03 group 25, letter of 4 Jan 1814, copy B; S145) - read: 623 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 623 (LUL), reader 2 623 (LUL); not settled (same digits, a digit marked U); word "promote": CLAUSE.
- 966 (F53L.L04 group 6, letter of 4 Jan 1814, copy B; S146) - read: 966 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 966 (SUU), reader 2 960 (SLU); not settled (readers differ); word "aggrandizement": CLAUSE.
- 637 (F53L.L04 group 14, letter of 4 Jan 1814, copy B; S147) - read: 637 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1137 (UUSS), reader 2 1137 (SSLS); not settled (same digits, a digit marked U); word "iniquitous": HOLE.
- 563 (F53L.L05 group 20, letter of 4 Jan 1814, copy B; S148) - read: 563 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 568 (SSU), reader 2 568 (SLL); not settled (same digits, a digit marked U); word "securely": CLAUSE.
- 1136 (F53L.L07 group 3, letter of 4 Jan 1814, copy B; S149) - read: 1136; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1136; word "New": OK.
- 400 (F53L.L08 group 4, letter of 4 Jan 1814, copy B; S150) - read: 400 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 406 (SSU), reader 2 406 (SLL); not settled (same digits, a digit marked U); word "companion": CLAUSE.
- 506 1206 (F53L.L09 group 16, letter of 4 Jan 1814, copy B; S151) - read: 506 1206 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 506 1206 (SUL SSUL), reader 2 500 1200 (SLU SSLU); not settled (readers differ); word "can / not": HOLE.
- 1206 (F53L.L09 group 17, letter of 4 Jan 1814, copy B; S152) - read: 1206 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1206 (SSUL), reader 2 1200 (SSLU); not settled (readers differ); word "not": HOLE.
- 733 (F53L.L10 group 5, letter of 4 Jan 1814, copy B; S153) - read: 733 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 785 (SUU), reader 2 703 (SLU); not settled (readers differ); word "divine": HOLE.
- 1001 (F53L.L10 group 7, letter of 4 Jan 1814, copy B; S154) - read: 1001 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1061 (SSUS), reader 2 1061 (SSLS); not settled (same digits, a digit marked U); word "divine": SLIP.
- 46 (F53L.L11 group 22, letter of 4 Jan 1814, copy B; S155) - read: 46 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 46 (SU), reader 2 16 (LL); not settled (readers differ); word "calamities": HOLE.
- 876 (F53L.L11 group 23, letter of 4 Jan 1814, copy B; S156) - read: 876 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 876 (SSL), reader 2 870 (SSL); not settled (readers differ); word "calamities": HOLE.
- 1054 (F53L.L12 group 2, letter of 4 Jan 1814, copy B; S157) - read: 1054 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1054 (SSSU), reader 2 1054 (SSSU); not settled (same digits, a digit marked U); word "threaten": CLAUSE.
- 700 (F53L.L12 group 20, letter of 4 Jan 1814, copy B; S158) - read: 700 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 700 (SSU), reader 2 700 (SLU); not settled (same digits, a digit marked U); word "dangerous": CLAUSE.
- 1356 (F53L.L15 group 7, letter of 4 Jan 1814, copy B; S159) - read: 1856; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1856; word "Spain": HOLE.
- 1151 (F53L.L16 group 10, letter of 4 Jan 1814, copy B; S160) - read: 1151 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1151 (SSLS), reader 2 1161 (SSLS); not settled (readers differ); word "preservation": HOLE.
- 1013 (F53L.L16 group 20, letter of 4 Jan 1814, copy B; S161) - read: 1013 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1012 (SSSU), reader 2 1013 (SSLS); not settled (readers differ); word "threatened": CLAUSE.
- 364 (F53L.L16 group 22, letter of 4 Jan 1814, copy B; S162) - read: 304; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 304; word ".": NA.
- 1020 (F53L.L17 group 28, letter of 4 Jan 1814, copy B; S163) - read: 1020 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1020 (UUSS), reader 2 20 (SL); not settled (partial: edge, blot or not found); word "retroceded": HOLE.
- 1375 (F53L.L18 group 15, letter of 4 Jan 1814, copy B; S164) - read: 1375; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1375; word "Etruria": OK.
- 284 (F53L.L19 group 4, letter of 4 Jan 1814, copy B; S165) - read: 284 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 280 (SSU), reader 2 280 (SLL); not settled (same digits, a digit marked U); word "that": HOLE.
- 364 (F53L.L19 group 22, letter of 4 Jan 1814, copy B; S166) - read: 304; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 304; word ".": NA.
- 507 (F53L.L20 group 12, letter of 4 Jan 1814, copy B; S167) - read: 507 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 507 (SUS), reader 2 507 (SLS); not settled (same digits, a digit marked U); word "always": CLAUSE.
- 1484 (F53L.L21 group 1, letter of 4 Jan 1814, copy B; S168) - read: 1484 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1484 (SUUS), reader 2 1484 (SLUL); not settled (same digits, a digit marked U); word "his": HOLE.
- 1453 (F53L.L21 group 2, letter of 4 Jan 1814, copy B; S169) - read: 1453; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1453; word "most": OK.
- 651 654 (F53L.L21 group 22, letter of 4 Jan 1814, copy B; S170) - read: 651 654 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 652 654 (SSU SSL), reader 2 652 651 (SSU LSL); not settled (readers differ); word "year1803": HOLE in B (1803; word_share cannot mark a digit slip).
- 1093 (F53L.L23 group 1, letter of 4 Jan 1814, copy B; S171) - read: 1093 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1093 (UUSS), reader 2 1093 (SUSS); not settled (same digits, a digit marked U); word "according": ALREADY.
- 1350 (F53L.L24 group 20, letter of 4 Jan 1814, copy B; S172) - read: 1350; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1350; word "Jefferson": OK.
- 1469 (F53L.L25 group 1, letter of 4 Jan 1814, copy B; S173) - read: 1469; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1469; word "he": OK.
- 1388 (F53L.L25 group 5, letter of 4 Jan 1814, copy B; S174) - read: 1388 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1588 (SUSS), reader 2 1588 (SLSS); not settled (same digits, a digit marked U); word "knew": CLAUSE.
- 456 (F53R.L01 group 12, letter of 4 Jan 1814, copy B; S175) - read: 456 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 450 (SSU), reader 2 450 (SSL); not settled (same digits, a digit marked U); word "possession": CLAUSE.
- 136 (F53R.L01 group 16, letter of 4 Jan 1814, copy B; S176) - read: 136 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 130 (SSL), reader 2 136 (SSL); not settled (readers differ); word "Louisiana": CLAUSE.
- 1086 (F53R.L01 group 24, letter of 4 Jan 1814, copy B; S177) - read: 1086 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1086 (SSUL), reader 2 1006 (SSLL); not settled (readers differ); word "legitimacy": HOLE.
- 1567 (F53R.L03 group 1, letter of 4 Jan 1814, copy B; S178) - read: 1567 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1607 (SUSS), reader 2 1607 (SLLS); not settled (same digits, a digit marked U); word "Monarchy": HOLE.
- 585 (F53R.L03 group 13, letter of 4 Jan 1814, copy B; S179) - read: 585; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 585; word "assert": OK.
- 286 (F53R.L03 group 17, letter of 4 Jan 1814, copy B; S180) - read: 286; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 286; word "their": OK.
- 1549 (F53R.L03 group 23, letter of 4 Jan 1814, copy B; S181) - read: 1549 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1529 (SSUS), reader 2 1529 (SSUS); not settled (same digits, a digit marked U); word "United States": HOLE.
- 757 (F53R.L04 group 2, letter of 4 Jan 1814, copy B; S182) - read: 757; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 757; word "distinguished": SLIP.
- 1204 (F53R.L05 group 23, letter of 4 Jan 1814, copy B; S183) - read: 1204 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1209 (SSSU), reader 2 1209 (SSUS); not settled (same digits, a digit marked U); word "faculty": SLIP.
- 1453 (F53R.L06 group 23, letter of 4 Jan 1814, copy B; S184) - read: 1453; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1453; word "most": OK.
- 1546 (F53R.L07 group 6, letter of 4 Jan 1814, copy B; S185) - read: 1546 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1540 (SSSU), reader 2 1540 (LSSL); not settled (same digits, a digit marked U); word "circumstances": HOLE.
- 546 452 (F53R.L08 group 2, letter of 4 Jan 1814, copy B; S186) - read: 546 452 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 546 452 (SSU SSS), reader 2 540 1452 (SSL SLSS); not settled (readers differ); word "incorporation": CLAUSE, HOLE.
- 101 (F53R.L08 group 13, letter of 4 Jan 1814, copy B; S187) - read: 101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 101 (UUU), reader 2 101 (UUU); not settled (same digits, a digit marked U); word "I": HOLE.
- 966 (F53R.L08 group 18, letter of 4 Jan 1814, copy B; S188) - read: 966 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 966 (SLU), reader 2 966 (SLL); not settled (same digits, a digit marked U); word "authorized": CLAUSE.
- 1018 (F53R.L08 group 25, letter of 4 Jan 1814, copy B; S189) - read: 1018 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1018 (SSUU), reader 2 1002 (SLUL); not settled (partial: edge, blot or not found); word "collected": HOLE.
- 968 (F53R.L09 group 1, letter of 4 Jan 1814, copy B; S190) - read: 968 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 958 (SUS), reader 2 958 (SSS); not settled (same digits, a digit marked U); word "and": HOLE.
- 805 (F53R.L09 group 5, letter of 4 Jan 1814, copy B; S191) - read: 805 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 805 (SSU), reader 2 804 (SSL); not settled (readers differ); word "subsequent": CLAUSE.
- 1057 (F53R.L11 group 22, letter of 4 Jan 1814, copy B; S192) - read: 1057; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1057; word "those": HOLE.
- 470 (F53R.L12 group 4, letter of 4 Jan 1814, copy B; S193) - read: 470 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 470 (SSU), reader 2 476 (SSL); not settled (readers differ); word "which": HOLE.
- 1157 (F53R.L13 group 9, letter of 4 Jan 1814, copy B; S194) - read: 1157; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1157; word "vulgarities": SLIP.
- 35 (F53R.L14 group 5, letter of 4 Jan 1814, copy B; S195) - read: 35 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 85 (US), reader 2 85 (SS); not settled (same digits, a digit marked U); word "scandalous": SLIP.
- 764 (F53R.L14 group 9, letter of 4 Jan 1814, copy B; S196) - read: 704; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 704; word "degradation": SLIP.
- 532 (F53R.L14 group 26, letter of 4 Jan 1814, copy B; S197) - read: 532 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 5?2 (SUS), reader 2 532 (SUS); not settled (readers differ); word "catholic": CLAUSE.
- 104 (F53R.L15 group 4, letter of 4 Jan 1814, copy B; S198) - read: 1004; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1004; word "apostolic": HOLE.
- 1284 (F53R.L15 group 13, letter of 4 Jan 1814, copy B; S199) - read: 1284 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 128 (SSS), reader 2 1284 (SSSU); not settled (partial: edge, blot or not found); word "subject": HOLE.
- 164 (F53R.L15 group 19, letter of 4 Jan 1814, copy B; S200) - read: 164 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 164 (SLU), reader 2 164 (SLU); not settled (same digits, a digit marked U); word "authority": CLAUSE.
- 881 (F53R.L15 group 26, letter of 4 Jan 1814, copy B; S201) - read: 881 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 381 (LSS), reader 2 381 (SSL); not settled (partial: edge, blot or not found); word "tribunals": HOLE.
- 507 (F53R.L16 group 5, letter of 4 Jan 1814, copy B; S202) - read: 507 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 507 (SUS), reader 2 567 (SLS); not settled (readers differ); word "always": CLAUSE.
- 1165 (F53R.L16 group 17, letter of 4 Jan 1814, copy B; S203) - read: 1165 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1105 (SSUS), reader 2 1105 (SSLS); not settled (same digits, a digit marked U); word "inveterate": CLAUSE.
- 1196 (F53R.L16 group 21, letter of 4 Jan 1814, copy B; S204) - read: 1196 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1196 (SSLU), reader 2 1196 (SSLL); not settled (same digits, a digit marked U); word "Jews": CLAUSE.
- 766 (F53R.L17 group 15, letter of 4 Jan 1814, copy B; S205) - read: 766 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 700 (SUU), reader 2 700 (SLU); not settled (same digits, a digit marked U); word "slaves": HOLE.
- 792 (F53R.L17 group 20, letter of 4 Jan 1814, copy B; S206) - read: 792; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 792; word "cultivation": ALREADY.
- 968 (F53R.L18 group 5, letter of 4 Jan 1814, copy B; S207) - read: 968 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 966 (SLU), reader 2 966 (SLL); not settled (same digits, a digit marked U); word "and": HOLE.
- 364 (F53R.L19 group 7, letter of 4 Jan 1814, copy B; S208) - read: 364 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 364 (ULS), reader 2 364 (SLS); not settled (same digits, a digit marked U); word ".": NA.
- 1154 1158 (F53R.L20 group 1, letter of 4 Jan 1814, copy B; S209) - read: 1154 1158 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1154 1168 (LSSS SSUU), reader 2 1154 1168 (SSSL SSLU); not settled (same digits, a digit marked U); word "value": CLAUSE, SLIP.
- 1089 (F53R.L20 group 24, letter of 4 Jan 1814, copy B; S210) - read: 1089 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1089 (SSUL), reader 2 1084 (SSSU); not settled (readers differ); word "least": HOLE.
- 453 (F53R.L20 group 26, letter of 4 Jan 1814, copy B; S211) - read: 453 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 453 (SSL), reader 2 453 (LLL); not settled (partial: edge, blot or not found); word "exportation": CLAUSE.
- 1529 (F53R.L21 group 3, letter of 4 Jan 1814, copy B; S212) - read: 1529 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1539 (SSUS), reader 2 1539 (SSLS); not settled (same digits, a digit marked U); word "consequence": HOLE.
- 365 (F53R.L21 group 21, letter of 4 Jan 1814, copy B; S213) - read: 365 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 36 (SS), reader 2 364 (SLU); not settled (partial: edge, blot or not found); word "!": NA.
- 515 (F53R.L22 group 2, letter of 4 Jan 1814, copy B; S214) - read: 575; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 575; word "causes": HOLE.
- 469 (F53R.L24 group 21, letter of 4 Jan 1814, copy B; S215) - read: 469; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 469; word "were": OK.
- 763 (F53R.L24 group 26, letter of 4 Jan 1814, copy B; S216) - read: 763 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 703 (SUS), reader 2 763 (SLS); not settled (readers differ); word "violated": CLAUSE.
- 126 (F53R.L25 group 9, letter of 4 Jan 1814, copy B; S217) - read: 126 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 126 (SSU), reader 2 126 (SSL); not settled (same digits, a digit marked U); word "intrigues": CLAUSE.
- 1357 (F53R.L25 group 19, letter of 4 Jan 1814, copy B; S218) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1357; word "Jefferson": SLIP.
- 456 (F53R.L26 group 7, letter of 4 Jan 1814, copy B; S219) - read: 456 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 456 (SSU), reader 2 450 (SSL); not settled (readers differ); word "possession": CLAUSE.
- 1086 (F53R.L26 group 23, letter of 4 Jan 1814, copy B; S220) - read: 1086 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1086 (SSUL), reader 2 1006 (SSLL); not settled (readers differ); word "legitimacy": HOLE.
- 1170 (F54L.L01 group 11, letter of 4 Jan 1814, copy B; S221) - read: 1170; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1170; word "fraudulently": OK.
- 393 (F54L.L01 group 12, letter of 4 Jan 1814, copy B; S222) - read: 393 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 373 (SUS), reader 2 373 (SUS); not settled (same digits, a digit marked U); word "fraudulently": SLIP.
- 1569 (F54L.L01 group 15, letter of 4 Jan 1814, copy B; S223) - read: 1569; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1569; word "deceitfully": OK.
- 844 (F54L.L02 group 2, letter of 4 Jan 1814, copy B; S224) - read: 844 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 844 (SSU), reader 2 840 (SSU); not settled (readers differ); word "renegade": HOLE.
- 1206 (F54L.L02 group 3, letter of 4 Jan 1814, copy B; S225) - read: 1206 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1206 (SSLU), reader 2 1206 (SSLL); not settled (same digits, a digit marked U); word "renegade": HOLE.
- 414 (F54L.L02 group 16, letter of 4 Jan 1814, copy B; S226) - read: 414 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 414 (SUS), reader 2 414 (SLU); not settled (same digits, a digit marked U); word "usurpation": CLAUSE.
- 1116 (F54L.L04 group 2, letter of 4 Jan 1814, copy B; S227) - read: 1116; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1116; word "sound": OK.
- 457 (F54L.L04 group 5, letter of 4 Jan 1814, copy B; S228) - read: 457; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 457; word "policy": SLIP.
- 329 (F54L.L04 group 14, letter of 4 Jan 1814, copy B; S229) - read: 329 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 329 (USS), reader 2 329 (LSS); not settled (partial: edge, blot or not found); word "Government": CLAUSE.
- 1426 (F54L.L04 group 25, letter of 4 Jan 1814, copy B; S230) - read: 1426 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1426 (SSSU), reader 2 1426 (SLLL); not settled (same digits, a digit marked U); word "converting": ALREADY ([?converting]).
- 1403 (F54L.L05 group 12, letter of 4 Jan 1814, copy B; S231) - read: 1403 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1403 (SSUS), reader 2 1403 (SLSS); not settled (same digits, a digit marked U); word "prejudicial": ALREADY.
- 733 (F54L.L05 group 13, letter of 4 Jan 1814, copy B; S232) - read: 733 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 799 (SLL), reader 2 793 (SUS); not settled (readers differ); word "prejudicial": ALREADY.
- 146 101 (F54L.L05 group 18, letter of 4 Jan 1814, copy B; S233) - read: 146 101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 146 101 (SLS SSU), reader 2 106 101 (SSL SLL); not settled (readers differ); word "injurious": CLAUSE, HOLE.
- 3 (F54L.L05 group 30, letter of 4 Jan 1814, copy B; S234) - read: 3 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 - (), reader 2 - (); not settled (partial: edge, blot or not found); word "impregnable": HOLE.
- 953 (F54L.L06 group 23, letter of 4 Jan 1814, copy B; S235) - read: 953; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 953; word "Monarchy": OK.
- 101 (F54L.L07 group 8, letter of 4 Jan 1814, copy B; S236) - read: 107; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 107; word "inimical": SLIP.
- 224 (F54L.L08 group 8, letter of 4 Jan 1814, copy B; S237) - read: 224; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 224; word "beneficial": OK.
- 598 (F54L.L08 group 22, letter of 4 Jan 1814, copy B; S238) - read: 598; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 598; word "feasible": OK.
- 937 (F54L.L09 group 9, letter of 4 Jan 1814, copy B; S239) - read: 937 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 987 (SUS), reader 2 987 (SLS); not settled (same digits, a digit marked U); word "establishment": CLAUSE.
- 131 (F54L.L09 group 16, letter of 4 Jan 1814, copy B; S240) - read: 181; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 181; word "into": HOLE.
- 338 (F54L.L10 group 1, letter of 4 Jan 1814, copy B; S241) - read: 338 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 338 (SUU), reader 2 330 (LUL); not settled (readers differ); word "guaranteed": CLAUSE.
- 968 (F54L.L10 group 15, letter of 4 Jan 1814, copy B; S242) - read: 958; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 958; word "and": HOLE.
- 249 (F54L.L10 group 22, letter of 4 Jan 1814, copy B; S243) - read: 249 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 249 (SUU), reader 2 244 (SLL); not settled (readers differ); word "this": HOLE.
- 1 (F54L.L10 group 24, letter of 4 Jan 1814, copy B; S244) - read: 1 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1 (S), reader 2 1 (L); not settled (partial: edge, blot or not found); word "project": ALREADY.
- 1338 (F54L.L11 group 5, letter of 4 Jan 1814, copy B; S245) - read: 1338; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1338; word "requisite": OK.
- 436 (F54L.L11 group 15, letter of 4 Jan 1814, copy B; S246) - read: 436 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 436 (SUS), reader 2 485 (SSL); not settled (readers differ); word "placing": HOLE.
- 683 (F54L.L12 group 3, letter of 4 Jan 1814, copy B; S247) - read: 683; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 683; word "form": OK.
- 400 (F54L.L12 group 9, letter of 4 Jan 1814, copy B; S248) - read: 400 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1100 (UUSS), reader 2 1180 (SSUL); not settled (readers differ); word "counterpoise": HOLE.
- 1260 (F54L.L13 group 1, letter of 4 Jan 1814, copy B; S249) - read: 1260; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1260; word "not": OK.
- 133 (F54L.L13 group 16, letter of 4 Jan 1814, copy B; S250) - read: 183; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 183; word "dominions": SLIP.
- 692 (F54L.L13 group 26, letter of 4 Jan 1814, copy B; S251) - read: 692 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 69 (SS), reader 2 69 (SU); not settled (partial: edge, blot or not found); word "France": HOLE.
- 164 (F54L.L14 group 17, letter of 4 Jan 1814, copy B; S252) - read: 164 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1064 (SLUS), reader 2 1044 (SSLL); not settled (readers differ); word "Rio": HOLE.
- 76 (F54L.L14 group 28, letter of 4 Jan 1814, copy B; S253) - read: 76 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 7 (S), reader 2 7 (U); not settled (partial: edge, blot or not found); word "of": HOLE.
- 499 (F54L.L15 group 7, letter of 4 Jan 1814, copy B; S254) - read: 499 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1499 (USSS), reader 2 499 (LSS); not settled (readers differ); word "would": HOLE.
- 49 (F54L.L15 group 26, letter of 4 Jan 1814, copy B; S255) - read: 49 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 49 (SL), reader 2 49 (SU); not settled (partial: edge, blot or not found); word "with": ALREADY.
- 938 (F54L.L16 group 23, letter of 4 Jan 1814, copy B; S256) - read: 938 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 938 (SSS), reader 2 988 (SLS); not settled (readers differ); word "mentioned": HOLE.
- 1051 (F54L.L17 group 23, letter of 4 Jan 1814, copy B; S257) - read: 1051 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1051 (SLSL), reader 2 1051 (SSUS); not settled (same digits, a digit marked U); word "those": HOLE.
- 299 (F54L.L17 group 24, letter of 4 Jan 1814, copy B; S258) - read: 299; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 299; word "territories": SLIP.
- 9 (F54L.L17 group 28, letter of 4 Jan 1814, copy B; S259) - read: 9 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 9 (S), reader 2 9 (U); not settled (partial: edge, blot or not found); word "and": ALREADY.
- 1316 (F54L.L18 group 7, letter of 4 Jan 1814, copy B; S260) - read: 1316; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1316; word "principle": OK.
- 593 (F54L.L18 group 13, letter of 4 Jan 1814, copy B; S261) - read: 593 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 593 (UUS), reader 2 3 (L); not settled (readers differ); word "sheltered": ALREADY.
- 946 (F54L.L19 group 3, letter of 4 Jan 1814, copy B; S262) - read: 946 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 946 (SUL), reader 2 946 (SLL); not settled (same digits, a digit marked U); word "might": HOLE.
- 869 (F54L.L20 group 24, letter of 4 Jan 1814, copy B; S263) - read: 869 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 869 (SUS), reader 2 869 (SLS); not settled (same digits, a digit marked U); word "future": CLAUSE.
- 1310 (F54L.L22 group 8, letter of 4 Jan 1814, copy B; S264) - read: 1310; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 1310; word "present": OK.
- 563 (F54L.L23 group 20, letter of 4 Jan 1814, copy B; S265) - read: 563; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 563; word "secured": OK.
- 101 (F54L.L24 group 3, letter of 4 Jan 1814, copy B; S266) - read: 101; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 101; word "efficient": OK.
- 1430 (F54L.L24 group 10, letter of 4 Jan 1814, copy B; S267) - read: 1430 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 1436 (SSSU), reader 2 1436 (SSLU); not settled (same digits, a digit marked U); word "place": ALREADY.
- 12 (F54L.L24 group 24, letter of 4 Jan 1814, copy B; S268) - read: 12 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 12 (SS), reader 2 12 (SS); not settled (partial: edge, blot or not found); word "ceasing": ALREADY.
- 953 (F54L.L25 group 23, letter of 4 Jan 1814, copy B; S269) - read: 953; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 953; word "Monarchy": OK.
- 3 (F54L.L26 group 18, letter of 4 Jan 1814, copy B; S270) - read: 3 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 3 (U), reader 2 3 (L); not settled (same digits, a digit marked U); word "irreparable": CLAUSE.
- 791 (F54L.L26 group 19, letter of 4 Jan 1814, copy B; S271) - read: 791; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); both readers 791; word "loss": OK.
- 364 (F54L.L26 group 28, letter of 4 Jan 1814, copy B; S272) - read: 364 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies C and A where B gives no word); reader 1 364 (SLL), reader 2 364 (SLU); not settled (same digits, a digit marked U); word ".": NA.
- 126 / 124 (F52R.L01 group 3, letter of 4 Jan 1814, copy B) - read: 124; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; last digit an open 4 like the 4s of 1484 below; no twin found.
- 285 / 286 (F52R.L02 group 20, letter of 4 Jan 1814, copy B) - read: 286?; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; last digit closed like a 6; C has 285.
- 476 / 276 (F52R.L04 group 1, letter of 4 Jan 1814, copy B) - read: 476; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; 4 written over 2.
- 131 / 121 (F52R.L06 group 14, letter of 4 Jan 1814, copy B) - read: 131; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 80 / 86? (F52R.L09 group 20, letter of 4 Jan 1814, copy B) - read: 80; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 421 / 1121 (F52R.L16 group 1, letter of 4 Jan 1814, copy B) - read: 421; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 486 / 1486? (F52R.L22 group 1, letter of 4 Jan 1814, copy B) - read: 486; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; lead-in stroke, not a digit.
- 924 / 934 (F52R.L22 group 7, letter of 4 Jan 1814, copy B) - read: 934; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 430 / 1130? (F52R.L22 group 17, letter of 4 Jan 1814, copy B) - read: 430; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; lead-in stroke.
- 408 / 406 (F52R.L26 group 13, letter of 4 Jan 1814, copy B) - read: 408; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 185? / 1205 (F53L.L01 group 1, letter of 4 Jan 1814, copy B) - read: 1205; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 682 / 1182 (F53L.L03 group 22, letter of 4 Jan 1814, copy B) - read: 682; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; lead-in stroke.
- 930 / 920 (F53L.L05 group 9, letter of 4 Jan 1814, copy B) - read: 930; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; lead-in stroke.
- 1069 / 1060? (F53L.L05 group 22, letter of 4 Jan 1814, copy B) - read: 1069; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 700 / 706? (F53L.L12 group 20, letter of 4 Jan 1814, copy B) - read: 700; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 1565 / 1505 (F53L.L13 group 4, letter of 4 Jan 1814, copy B) - read: 1565; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; the 6 closed here.
- 721 / 724 (F53L.L14 group 5, letter of 4 Jan 1814, copy B) - read: 721; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 285 / 286? (F53L.L17 group 7, letter of 4 Jan 1814, copy B) - read: 285; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 249 / 2 49 (F53R.L18 group 20, letter of 4 Jan 1814, copy B) - read: 2 49; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; a dot after 2 (2.49); C 2 49, A 249.
- 1563 / 1513? (F54L.L01 group 20, letter of 4 Jan 1814, copy B) - read: 1563; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- 1081 / 1051 (F54L.L17 group 23, letter of 4 Jan 1814, copy B) - read: 1051?; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; second digit 0 on the image; C 1057.
- 104 / 10? (F54L.L20 group 26, letter of 4 Jan 1814, copy B) - read: 104; checked: image (the builder's third reading on 18 Dec 2026, before decoding: two of three readers agree); not re-read in round 2; .
- Copy A, frame 0051 (round 3, 19 Dec 2026): every place where the two blind first passes differed or a digit was marked "cannot tell" (sites T001-T144), with the two re-readings; settled = same digits, no "cannot tell" (SETTLING_RULE.md of round 2). At T002 reader 1's re-reading included the following anchor group 1375 by mistake; the place is the one group 421 or 1121.
- 49 (F51R.L26 group 5, letter of 4 Jan 1814, copy A frame 0051) - read: 49; checked: image (two blind readers, 19 Dec 2026, first pass, no doubt digit), transcription (copies B and C at the place: 449, 449); word "ancient": carried by copy A (49 528 393 = an ci ent).
- 157[4/1][5] 566 (F51L.L01 group 8, letter of 4 Jan 1814, copy A frame 0051; T001) - read: 1574|1577 566|566 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1578 566; 1578 566); reader 1 1574 566 (S S S U | U S S), reader 2 1577 566 (S S S U | U S S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 421 (F51L.L02 group 1, letter of 4 Jan 1814, copy A frame 0051; T002) - read: 421 1375 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 421; 421); reader 1 421 1375 (L S S | S S S S), reader 2 1121 (S S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 13[6/0] 951 (F51L.L03 group 3, letter of 4 Jan 1814, copy A frame 0051; T003) - read: 130 951|991 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 991; 991); reader 1 130 951 (S S L | S U S), reader 2 130 991 (S S L | L U S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 540[c] (F51L.L03 group 5, letter of 4 Jan 1814, copy A frame 0051; T004) - read: 540 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 540; 540); reader 1 540 (S S U), reader 2 549 (S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 130 (F51L.L03 group 11, letter of 4 Jan 1814, copy A frame 0051; T005) - read: 130 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 136; 136); reader 1 130 (S U S), reader 2 150 (S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1050 (F51L.L03 group 24, letter of 4 Jan 1814, copy A frame 0051; T006) - read: 1050 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1086; 1086); reader 1 1050 (S S S U), reader 2 1050 (S S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 611 (F51L.L04 group ?, letter of 4 Jan 1814, copy A frame 0051; T007) - read: 611; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 611 (S S S), reader 2 611 (S L L); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1217 140 (F51L.L04 group 5, letter of 4 Jan 1814, copy A frame 0051; T008) - read: 121 7 490 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 121 140; 121 140); reader 1 121 7 490 (S S S | U | L L S), reader 2 121 490 (S S S | S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 279[c] (F51L.L04 group ?, letter of 4 Jan 1814, copy A frame 0051; T009) - read: 279; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 279 (S S S), reader 2 279 (S S L); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 33[x] 111[3/2] 1001 (F51L.L05 group 3, letter of 4 Jan 1814, copy A frame 0051; T010) - read: 338|331 1113|1116 1001|1051 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 331 1116 1001; 331 1116 1001); reader 1 338 1113 1001 (S S U | S S S U | S L L S), reader 2 331 1116 1051 (S S U | S S S L | S S L S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 124 (F51L.L05 group 7, letter of 4 Jan 1814, copy A frame 0051; T011) - read: 124 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 126; 126); reader 1 124 (S S L), reader 2 126 (S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 393 1589[5555] (F51L.L05 group 21, letter of 4 Jan 1814, copy A frame 0051; T012) - read: 393 1589 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 393 1589; 393 1589); reader 1 393 1589 (S S L | S S S S), reader 2 39 3 1589 (S S | L | S S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 410 (F51L.L06 group 2, letter of 4 Jan 1814, copy A frame 0051; T013) - read: 410 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 410; 410); reader 1 410 (L S L), reader 2 400 (S U L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 305 (F51L.L07 group 1, letter of 4 Jan 1814, copy A frame 0051; T014) - read: 305 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 305 (S U S), reader 2 361 (S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 48[6/0] (F51L.L08 group 5, letter of 4 Jan 1814, copy A frame 0051; T015) - read: 480 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 486; 486); reader 1 480 (L S U), reader 2 486 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1106 (F51L.L08 group 8, letter of 4 Jan 1814, copy A frame 0051; T016) - read: 1106 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1116; 1116); reader 1 1106 (S S U U), reader 2 1116 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 113[0/6] (F51L.L09 group 5, letter of 4 Jan 1814, copy A frame 0051; T017) - read: 1130 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1136; 1136); reader 1 1130 (S S S U), reader 2 1136 (S S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 12[6/0] (F51L.L09 group ?, letter of 4 Jan 1814, copy A frame 0051; T018) - read: 126; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 126 (S S L), reader 2 126 (S S S); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 3[0/6]5 (F51L.L10 group 4, letter of 4 Jan 1814, copy A frame 0051; T019) - read: 305 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 305; 305); reader 1 305 (S U S), reader 2 365 (S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1110< (F51L.L10 group 9, letter of 4 Jan 1814, copy A frame 0051; T020) - read: 1110 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1116; 1116); reader 1 1110 (S S S L), reader 2 1116 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1456 (F51L.L11 group 7, letter of 4 Jan 1814, copy A frame 0051; T021) - read: 1456 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 456; 456); reader 1 1456 (U S S S), reader 2 456 (S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1[0/6]4 (F51L.L11 group 23, letter of 4 Jan 1814, copy A frame 0051; T022) - read: 164 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 164[?]; 164); reader 1 164 (S U S), reader 2 164 (S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 111[0/2] 101 (F51L.L11 group 26, letter of 4 Jan 1814, copy A frame 0051; T023) - read: 1112|1116 101|1001 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1116 1001; 1116 1001); reader 1 1112 101 (S S S U | S S S), reader 2 1116 1001 (S S S U | S S U S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 490 (F51L.L12 group 24, letter of 4 Jan 1814, copy A frame 0051; T024) - read: 490 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 490; 490); reader 1 490 (S S U), reader 2 490 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 892 (F51L.L13 group 9, letter of 4 Jan 1814, copy A frame 0051; T025) - read: 802 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 892; 892); reader 1 802 (S U S), reader 2 802 (S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 12[6/0]5< (F51L.L13 group 11, letter of 4 Jan 1814, copy A frame 0051; T026) - read: 1265 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1205; 1205); reader 1 1265 (S S U S), reader 2 1265 (S S L L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 797 (F51L.L13 group 24, letter of 4 Jan 1814, copy A frame 0051; T027) - read: 797 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 797; 797); reader 1 797 (S U S), reader 2 707 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 11[0/5]7 (F51L.L14 group 6, letter of 4 Jan 1814, copy A frame 0051; T028) - read: 1167 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1101; 1101); reader 1 1167 (S S U S), reader 2 1101 (S S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 89[0/9] (F51L.L14 group 17, letter of 4 Jan 1814, copy A frame 0051; T029) - read: 899 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 899; 899); reader 1 899 (S L U), reader 2 899 (S L L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 937 (F51L.L15 group 23, letter of 4 Jan 1814, copy A frame 0051; T030) - read: 937 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 937; 937); reader 1 937 (S U S), reader 2 937 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1535 (F51L.L16 group 1, letter of 4 Jan 1814, copy A frame 0051; T031) - read: 1535 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1565; 1565); reader 1 1535 (S S U S), reader 2 1585 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 690 (F51L.L16 group 8, letter of 4 Jan 1814, copy A frame 0051; T032) - read: 690 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 690; 690); reader 1 690 (S L L), reader 2 690 (S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 966[55] (F51L.L16 group 22, letter of 4 Jan 1814, copy A frame 0051; T033) - read: 966 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 966[?]; 966); reader 1 966 (S S L), reader 2 966 (S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 107 (F51L.L17 group 4, letter of 4 Jan 1814, copy A frame 0051; T034) - read: 107 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 101; 101); reader 1 107 (S L S), reader 2 101 (S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1367[?] 1[1/9]5 (F51L.L17 group 25, letter of 4 Jan 1814, copy A frame 0051; T035) - read: 1367|1567 95|95 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1567 953; 1567 953); reader 1 1367 95 (S U S S | U S), reader 2 1567 95 (S L L S | U S); part settled; next to the hole [264] (0053L L5): A writes 264 as B and C do.
- 133< (F51L.L18 group 2, letter of 4 Jan 1814, copy A frame 0051; T036) - read: 133 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 930; 930); reader 1 133 (S S L), reader 2 130 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 797 (F51L.L18 group 14, letter of 4 Jan 1814, copy A frame 0051; T037) - read: 797 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 797; 797); reader 1 797 (S U S), reader 2 707 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 990[c] (F51L.L18 group 16, letter of 4 Jan 1814, copy A frame 0051; T038) - read: 990 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 999; 999); reader 1 990 (S L U), reader 2 999 (S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 999[c] 186 (F51L.L19 group 2, letter of 4 Jan 1814, copy A frame 0051; T039) - read: 999|992 186|186 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 999 186; 999 186); reader 1 999 186 (S S S | S S U), reader 2 992 186 (S S S | S S U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 775 (F51L.L19 group 12, letter of 4 Jan 1814, copy A frame 0051; T040) - read: 775 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 775; 775); reader 1 775 (S U S), reader 2 725 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 143[6/0] (F51L.L19 group 19, letter of 4 Jan 1814, copy A frame 0051; T041) - read: 1436 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1136; 1136); reader 1 1436 (U U S L), reader 2 136 (U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 401 (F51L.L20 group 23, letter of 4 Jan 1814, copy A frame 0051; T042) - read: 401 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 400[?]; 400); reader 1 401 (S U S), reader 2 401 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1409 (F51L.L20 group 26, letter of 4 Jan 1814, copy A frame 0051; T043) - read: 1409 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1469; 1469); reader 1 1409 (S S U S), reader 2 1469 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 300 (F51L.L21 group 1, letter of 4 Jan 1814, copy A frame 0051; T044) - read: 300 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 360; 360); reader 1 300 (S U S), reader 2 360 (S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 7[3/8]8 (F51L.L22 group 12, letter of 4 Jan 1814, copy A frame 0051; T045) - read: 788 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 788; 788); reader 1 788 (L U S), reader 2 788 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 981 10[6/5]3< (F51L.L22 group 19, letter of 4 Jan 1814, copy A frame 0051; T046) - read: 981|981 1063|1013 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 981 1063; 981 1063); reader 1 981 1063 (S U S | S S U S), reader 2 981 1013 (S U S | S S U S); part settled; word "are" (0053L L10): not carried by A (981 has no value; are = 984).
- 1312 (F51L.L23 group 1, letter of 4 Jan 1814, copy A frame 0051; T047) - read: 1312 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1319; 1319); reader 1 1312 (S U S), reader 2 1517 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 516 (F51L.L23 group 4, letter of 4 Jan 1814, copy A frame 0051; T048) - read: 516 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 516; 516); reader 1 516 (S U S), reader 2 556 (U U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 120[x] (F51L.L23 group 26, letter of 4 Jan 1814, copy A frame 0051; T049) - read: 1203 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 393; 293); reader 1 1203 (S S U L), reader 2 126 139 (S S U | S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1143 (F51L.L24 group ?, letter of 4 Jan 1814, copy A frame 0051; T050) - read: 1443; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 1443 (S L S S), reader 2 1443 (S S S S); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1069 164 817 1107 (F51L.L24 group 6, letter of 4 Jan 1814, copy A frame 0051; T051) - read: 1069 164 817 1107 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1069 161 817 1101; 1069 161 817 1101); reader 1 1069 164 817 1107 (L S U S | S S U | S S S | S S S L), reader 2 1069 164817 1100 (S S L U | S L S S S S | S S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 45 (F51L.L24 group 13, letter of 4 Jan 1814, copy A frame 0051; T052) - read: 45 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 46[?]; 46); reader 1 45 (S U), reader 2 46 (S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1340 (F51L.L25 group 1, letter of 4 Jan 1814, copy A frame 0051; T053) - read: 1340 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1349; 1349); reader 1 1340 (S S S U), reader 2 1349 (S S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 700 (F51L.L25 group 10, letter of 4 Jan 1814, copy A frame 0051; T054) - read: 700 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 700[?]; 76); reader 1 700 (S S U), reader 2 706 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 704 (F51L.L25 group 15, letter of 4 Jan 1814, copy A frame 0051; T055) - read: 704 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 764; 764); reader 1 704 (S U S), reader 2 704 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 10[6/0]9 (F51L.L25 group 22, letter of 4 Jan 1814, copy A frame 0051; T056) - read: 1069 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1069; 1069); reader 1 1069 (S S U S), reader 2 1069 (S S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 78 (F51L.L26 group 2, letter of 4 Jan 1814, copy A frame 0051; T057) - read: 78 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 718; 718); reader 1 78 (S U), reader 2 718 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1351 (F51L.L26 group ?, letter of 4 Jan 1814, copy A frame 0051; T058) - read: 1357; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 1357 (S S S L), reader 2 1357 (S S S S); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 8[7/4]1 120 (F51L.L26 group 18, letter of 4 Jan 1814, copy A frame 0051; T059) - read: 871|871 120|120 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 871 126; 871 126); reader 1 871 120 (S U S | S S U), reader 2 871 120 (S L S | S S U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1409 (F51L.L27 group 7, letter of 4 Jan 1814, copy A frame 0051; T060) - read: 1409 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1469; 1469); reader 1 1409 (S S U S), reader 2 1469 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1030 (F51L.L27 group 19, letter of 4 Jan 1814, copy A frame 0051; T061) - read: 1030 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1039; 1039); reader 1 1030 (S S S U), reader 2 1039 (S S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- [7/1]356 (F51L.L28 group 1, letter of 4 Jan 1814, copy A frame 0051; T062) - read: 7356 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1856; 1356); reader 1 7356 (U S S S), reader 2 7356 (U S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1[x]4[0?] (F51L.L28 group 23, letter of 4 Jan 1814, copy A frame 0051; T063) - read: 140 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1046; 1046); reader 1 140 (U L L), reader 2 1140 (U U L L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 450 (F51R.L01 group 3, letter of 4 Jan 1814, copy A frame 0051; T064) - read: 450 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 400; 400); reader 1 450 (S L S), reader 2 450 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 450 (F51R.L01 group 8, letter of 4 Jan 1814, copy A frame 0051; T065) - read: 450 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 456; 456); reader 1 450 (S S L), reader 2 456 (S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1402 (F51R.L01 group 12, letter of 4 Jan 1814, copy A frame 0051; T066) - read: 1402 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1462; 1462); reader 1 1402 (S S U S), reader 2 1462 (S S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 855[?] (F51R.L02 group 1, letter of 4 Jan 1814, copy A frame 0051; T067) - read: 855 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 855; 855); reader 1 855 (U S S), reader 2 855 (U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 65[9/0] (F51R.L02 group ?, letter of 4 Jan 1814, copy A frame 0051; T068) - read: 659; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: -; -); reader 1 659 (S S L), reader 2 659 (S S L); settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 651 1200 162 (F51R.L02 group 16, letter of 4 Jan 1814, copy A frame 0051; T069) - read: 651|657 1200|1200 162|162 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 651 1200 162; 651 1200 162); reader 1 651 1200 162 (S S L | S S S S | S S S), reader 2 657 1200 162 (S U S | S S L U | S U S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1020 892 (F51R.L02 group 21, letter of 4 Jan 1814, copy A frame 0051; T070) - read: 1020|1024 892|802 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1020[?] 892; 1020 892); reader 1 1020 892 (S S S L | S U S), reader 2 1024 802 (S S S U | S U S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 11[8/3]0 (F51R.L03 group 2, letter of 4 Jan 1814, copy A frame 0051; T071) - read: 1180 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1180; 1080); reader 1 1180 (S S U S), reader 2 180 (S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 8[0/1]6 7[5/6] (F51R.L03 group 10, letter of 4 Jan 1814, copy A frame 0051; T072) - read: 806|806 75|76 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 806 76; 806 76); reader 1 806 75 (S U S | S U), reader 2 806 76 (S U U | S S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 190 (F51R.L03 group 13, letter of 4 Jan 1814, copy A frame 0051; T073) - read: 190 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 199; 199); reader 1 190 (S S U), reader 2 199 (S L L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 999 (F51R.L03 group 20, letter of 4 Jan 1814, copy A frame 0051; T074) - read: 999 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 999; 999); reader 1 999 (S L S), reader 2 799 (U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 56[x] (F51R.L04 group 5, letter of 4 Jan 1814, copy A frame 0051; T075) - read: 568 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 568; 568); reader 1 568 (S S U), reader 2 560 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 96[8/3] (F51R.L05 group 20, letter of 4 Jan 1814, copy A frame 0051; T076) - read: 963 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 968; 968); reader 1 963 (S S U), reader 2 968 1069 (S S U | S U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1024 (F51R.L06 group 3, letter of 4 Jan 1814, copy A frame 0051; T077) - read: 1024 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1044; 1044); reader 1 1024 (S S U S), reader 2 1044 (S S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1086 14[4/2]0 (F51R.L06 group 8, letter of 4 Jan 1814, copy A frame 0051; T078) - read: 1086|1080 1440|1440 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1086 1440; 1086 1[?]); reader 1 1086 1440 (S S S U | S S U S), reader 2 1080 1440 (S S S U | S L U U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- [6/0]54 (F51R.L07 group 7, letter of 4 Jan 1814, copy A frame 0051; T079) - read: 654 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 654[?]; 654); reader 1 654 (U S S), reader 2 654 (S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1323 (F51R.L07 group 16, letter of 4 Jan 1814, copy A frame 0051; T080) - read: 1323 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1393; 1393); reader 1 1323 (S S U S), reader 2 1393 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 937 (F51R.L08 group 4, letter of 4 Jan 1814, copy A frame 0051; T081) - read: 937 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 937; 937); reader 1 937 (L S S), reader 2 937 (U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 470 (F51R.L08 group 6, letter of 4 Jan 1814, copy A frame 0051; T082) - read: 470 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 476; 476); reader 1 470 (S S U), reader 2 476 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1484 (F51R.L08 group 8, letter of 4 Jan 1814, copy A frame 0051; T083) - read: 1454 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1484; 1484); reader 1 1454 (S S U S), reader 2 1454 (S S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 132[0/4] 150 (F51R.L09 group 2, letter of 4 Jan 1814, copy A frame 0051; T084) - read: 1320|1329 150|159 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1329 159; 1329 159); reader 1 1320 150 (S S S U | S S S), reader 2 1329 159 (S S U U | S S U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 8[5/6]5 9[5/6]3[?] (F51R.L09 group 6, letter of 4 Jan 1814, copy A frame 0051; T085) - read: 855|855 953|953 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 855 953; 865 953); reader 1 855 953 (S U S | U S S), reader 2 855 953 (S U S | S L L); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1102 (F51R.L09 group 13, letter of 4 Jan 1814, copy A frame 0051; T086) - read: 1102 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1102; 102); reader 1 1102 (S S L S), reader 2 1132 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 892 (F51R.L09 group 17, letter of 4 Jan 1814, copy A frame 0051; T087) - read: 892 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 892; 89[?]); reader 1 892 (S U S), reader 2 892 (S U L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 570 (F51R.L09 group 19, letter of 4 Jan 1814, copy A frame 0051; T088) - read: 570 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 570; 570); reader 1 570 (S S U), reader 2 576 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 901 (F51R.L10 group 1, letter of 4 Jan 1814, copy A frame 0051; T089) - read: 901 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 901; 901); reader 1 901 (U U S), reader 2 921 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 45[7?][c] (F51R.L10 group 7, letter of 4 Jan 1814, copy A frame 0051; T090) - read: 457 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 467; 467); reader 1 457 (S L U), reader 2 457 (S U L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1409 (F51R.L10 group 11, letter of 4 Jan 1814, copy A frame 0051; T091) - read: 1409 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1469; 1469); reader 1 1409 (S S U S), reader 2 1169 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 9[x]3 (F51R.L10 group 20, letter of 4 Jan 1814, copy A frame 0051; T092) - read: 993 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 993; 993); reader 1 993 (S U S), reader 2 993 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 135[0/6] (F51R.L11 group 16, letter of 4 Jan 1814, copy A frame 0051; T093) - read: 1350 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1356; 1356); reader 1 1350 (S S S U), reader 2 1356 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 15[0/6]4[?] (F51R.L12 group 12, letter of 4 Jan 1814, copy A frame 0051; T094) - read: 1504 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1594; 1594); reader 1 1504 (S U U S), reader 2 1564 (S L U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 450 (F51R.L12 group 17, letter of 4 Jan 1814, copy A frame 0051; T095) - read: 450 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 456[?]; 456); reader 1 450 (S S L), reader 2 456 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 135[5/3/6][5] (F51R.L14 group 3, letter of 4 Jan 1814, copy A frame 0051; T096) - read: 1355 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1356; 1356); reader 1 1355 (S S S U), reader 2 1355 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 9[8/1]3 (F51R.L14 group 6, letter of 4 Jan 1814, copy A frame 0051; T097) - read: 913 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 953; 953); reader 1 913 (S U S), reader 2 913 (S L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 357 (F51R.L14 group 9, letter of 4 Jan 1814, copy A frame 0051; T098) - read: 357 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 359; 359); reader 1 357 (S S L), reader 2 357 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 128[2/0] (F51R.L14 group 14, letter of 4 Jan 1814, copy A frame 0051; T099) - read: 1282 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1280; 1280); reader 1 1282 (S S S U), reader 2 1280 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 280[c] [6/8]06[5]< (F51R.L14 group 21, letter of 4 Jan 1814, copy A frame 0051; T100) - read: 280|280 606|600 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 286 606; 286 606); reader 1 280 606 (S S S | U S S), reader 2 280 600 (S S U | U U U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 7[5/3]1 (F51R.L15 group 6, letter of 4 Jan 1814, copy A frame 0051; T101) - read: 751 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 757; 751); reader 1 751 (S U S), reader 2 751 (S S L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 338[?] (F51R.L15 group 8, letter of 4 Jan 1814, copy A frame 0051; T102) - read: 338 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 338; 338); reader 1 338 (S S U), reader 2 338 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- [1?]75 (F51R.L15 group 11, letter of 4 Jan 1814, copy A frame 0051; T103) - read: 175 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1175; 1175); reader 1 175 (U S S), reader 2 175 (S L U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 26[0/6] (F51R.L15 group 13, letter of 4 Jan 1814, copy A frame 0051; T104) - read: 266 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 266; 266); reader 1 266 (S S U), reader 2 266 (S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 699 (F51R.L15 group 17, letter of 4 Jan 1814, copy A frame 0051; T105) - read: 699 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 699; 699); reader 1 699 (U S S), reader 2 1099 (L S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 28[3/5] (F51R.L16 group 1, letter of 4 Jan 1814, copy A frame 0051; T106) - read: 283 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 283; 283); reader 1 283 (S S U), reader 2 283 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 11[0/6]1[?] (F51R.L16 group 17, letter of 4 Jan 1814, copy A frame 0051; T107) - read: 1101 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1101; 1101); reader 1 1101 (S S U U), reader 2 1101 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1306[5] (F51R.L16 group 23, letter of 4 Jan 1814, copy A frame 0051; T108) - read: 1306 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1365; 1365); reader 1 1306 (S S U U), reader 2 1365 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 117[7/1] (F51R.L17 group 4, letter of 4 Jan 1814, copy A frame 0051; T109) - read: 1177 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1177; 1177); reader 1 1177 (S S L L), reader 2 1177 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 731 540[c] (F51R.L17 group 6, letter of 4 Jan 1814, copy A frame 0051; T110) - read: 731|791 540|549 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 76 1; - -); reader 1 731 540 (S U S | S S L), reader 2 791 549 (S U S | S S L); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 160[?] (F51R.L17 group 11, letter of 4 Jan 1814, copy A frame 0051; T111) - read: 160 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 160; 1); reader 1 160 (S S U), reader 2 162 (S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 9[4/1]7 [2?]40 [4/9]87[5] (F51R.L17 group 14, letter of 4 Jan 1814, copy A frame 0051; T112) - read: 947|947 240|210 987|987 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 947 140 987; 947 140 987); reader 1 947 240 987 (S U S | U S S | U S S), reader 2 947 210 987 (S U L | U S S | S S S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1453[?] (F51R.L18 group 2, letter of 4 Jan 1814, copy A frame 0051; T113) - read: 1453 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1453; 1453); reader 1 1453 (S U S U), reader 2 1052 (S U S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 154[6/0]< (F51R.L18 group 10, letter of 4 Jan 1814, copy A frame 0051; T114) - read: 1546 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1546[?]; 1546); reader 1 1546 (S S S U), reader 2 1546 (S S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- [6/0][8/1]3 (F51R.L18 group 21, letter of 4 Jan 1814, copy A frame 0051; T115) - read: 613 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 343; 343); reader 1 613 (U U S), reader 2 683 (U L S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 97[3?]< (F51R.L18 group 23, letter of 4 Jan 1814, copy A frame 0051; T116) - read: 973 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 973; 973); reader 1 973 (S S U), reader 2 97 (S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 849[?] (F51R.L19 group 1, letter of 4 Jan 1814, copy A frame 0051; T117) - read: 849 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 849; 849); reader 1 849 (S U U), reader 2 849 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 28[0/6] (F51R.L19 group 3, letter of 4 Jan 1814, copy A frame 0051; T118) - read: 280 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 286; 286); reader 1 280 (S S U), reader 2 280 (U S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 540 462 (F51R.L19 group 5, letter of 4 Jan 1814, copy A frame 0051; T119) - read: 540|546 452|452 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 546[?] 452[?]; 546 452); reader 1 540 452 (S S U | S U S), reader 2 546 452 (S U U | S S S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 8[0/6]1 (F51R.L19 group 15, letter of 4 Jan 1814, copy A frame 0051; T120) - read: 801 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 861; 861); reader 1 801 (S U S), reader 2 861 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 7[6/0]6 (F51R.L19 group 18, letter of 4 Jan 1814, copy A frame 0051; T121) - read: 706 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 766; 766); reader 1 706 (S U S), reader 2 766 (S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1467 (F51R.L20 group 1, letter of 4 Jan 1814, copy A frame 0051; T122) - read: 1407 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1467; 1467); reader 1 1407 (S S U S), reader 2 1407 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1467 (F51R.L20 group 8, letter of 4 Jan 1814, copy A frame 0051; T123) - read: 1407 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1467; 1467); reader 1 1407 (S S U S), reader 2 1407 (S S U L); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 136 (F51R.L21 group 18, letter of 4 Jan 1814, copy A frame 0051; T124) - read: 130 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 136; 136); reader 1 130 (S S U), reader 2 130 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 453 (F51R.L22 group 5, letter of 4 Jan 1814, copy A frame 0051; T125) - read: 453 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 453; 453); reader 1 453 (U S S), reader 2 153 (S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 111 (F51R.L22 group 8, letter of 4 Jan 1814, copy A frame 0051; T126) - read: 111 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 111; 111); reader 1 111 (S S L), reader 2 11 (S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 103 (F51R.L22 group 11, letter of 4 Jan 1814, copy A frame 0051; T127) - read: 103 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 103; 103); reader 1 103 (S U S), reader 2 1103 (S S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 4[9/4] (F51R.L22 group 17, letter of 4 Jan 1814, copy A frame 0051; T128) - read: 49 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 49; 49); reader 1 49 (S L), reader 2 49 (U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 105[5/1] (F51R.L23 group 11, letter of 4 Jan 1814, copy A frame 0051; T129) - read: 105 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1057; 1051); reader 1 105 (S U S), reader 2 1057 (S S U U); not settled; word "those" (0053R L11): not carried by A; open in all three copies.
- 1450< (F51R.L23 group 16, letter of 4 Jan 1814, copy A frame 0051; T130) - read: 1450 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1456; 1456); reader 1 1450 (S S S U), reader 2 1456 (S S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 140 (F51R.L25 group 6, letter of 4 Jan 1814, copy A frame 0051; T131) - read: 140 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 140; 140); reader 1 140 (S S U), reader 2 440 (U S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 7[x] (F51R.L25 group 25, letter of 4 Jan 1814, copy A frame 0051; T132) - read: 7x kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 717; 717); reader 1 7x (S U), reader 2 77 (S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 7713[55] (F51R.L26 group 1, letter of 4 Jan 1814, copy A frame 0051; T133) - read: 7713 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 13; 13); reader 1 7713 (S S S S), reader 2 7 7 13 (L | L | S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 8[2/4]1 (F51R.L26 group 8, letter of 4 Jan 1814, copy A frame 0051; T134) - read: 821 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 841; 841); reader 1 821 (S U S), reader 2 841 (S U S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 300 78[0?] (F51R.L26 group 17, letter of 4 Jan 1814, copy A frame 0051; T135) - read: 300|306 780|78 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 300 780; 300 780); reader 1 300 780 (S S U | S S U), reader 2 306 78 (S S U | S S); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1021 (F51R.L26 group 21, letter of 4 Jan 1814, copy A frame 0051; T136) - read: 1021 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 621; 621); reader 1 1021 (L S S S), reader 2 1024 87 (S S S U | S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 180 4[0?] (F51R.L26 group 25, letter of 4 Jan 1814, copy A frame 0051; T137) - read: 180|1809 40|49 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 189 49; 189 49); reader 1 180 40 (S S U | S U), reader 2 1809 49 (S S U U | S U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 111 (F51R.L27 group 7, letter of 4 Jan 1814, copy A frame 0051; T138) - read: 111 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 111; 111); reader 1 111 (S S L), reader 2 11 (S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 766 (F51R.L27 group 10, letter of 4 Jan 1814, copy A frame 0051; T139) - read: 706 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 766; 766); reader 1 706 (S U S), reader 2 706 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 870 (F51R.L27 group 13, letter of 4 Jan 1814, copy A frame 0051; T140) - read: 870 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 876; 876); reader 1 870 (S S U), reader 2 876 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 470 (F51R.L27 group 21, letter of 4 Jan 1814, copy A frame 0051; T141) - read: 470 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 476; 476); reader 1 470 (S S U), reader 2 470 (S S U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1165[5] (F51R.L28 group 15, letter of 4 Jan 1814, copy A frame 0051; T142) - read: 1165 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1165[?]; 1165); reader 1 1165 (S S U S), reader 2 1105 (S S S S); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 11[3/0] 119[3?]< (F51R.L28 group 18, letter of 4 Jan 1814, copy A frame 0051; T143) - read: 113|110 1193|1196 (groups with | not settled); checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 110 1196[?]; 110 1196); reader 1 113 1193 (S U U | S S S U), reader 2 110 1196 (S S U | S S U U); part settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 1066 (F51R.L28 group 22, letter of 4 Jan 1814, copy A frame 0051; T144) - read: 1066 kept with [?]; checked: image (two blind readers, 19 Dec 2026), transcription (copies B and C at the place: 1060; 1060); reader 1 1066 (S S U S), reader 2 1066 (S S U U); not settled; witness only (copy B carries the word, or C where round 2 took it from C).
- 515 or 575 (No. 19, frame 0149, corresponding to 139.08) - read: 575 (515 possible on 0149), *cau* in *cautiously*; checked: image, decode. Its middle digit resembles 1 on 0149; the duplicate on 0147 favours 7; the earlier transcription has 575 in all copies. Both routes give *cautiously* under the one-digit rule.

### Transcription doubts: 17 December 1813 (Triplicate)

Every group of this copy that carried a doubt mark, or was changed after decoding in the first package, or was read differently by the independent check, re-read on the image alone by two readers (reader 1: Claude Opus 5.5, main agent, not blind to the sense; reader 2: one blind Claude Opus 5.5 helper, images and a sheet of the writer's own digits only), digit by digit (S sure, L likely, U cannot tell). Settled = same digits, no U for either. The decode was applied only after the verdicts; it is shown here for the reader of this list and changed no verdict. Site numbers refer to `image_verdicts.tsv` in the relevant letter folder.

- 896[5] (T-A line 36.01, group 5; S001; changed after decoding in the first package, undone here: 896[5]>806[5]) - read: 896 (don); checked: image (two readers); other copy; reader 1 896[5] [SLL], reader 2 896[5] [SSL]; M37 copy at the word (M001): reader 1 6?4.806[5].2?1, reader 2 624.806[5].201., not settled
- 1546 (T-A line 36.01, group 10; S002; changed after decoding in the first package, undone here: 1546>1545) - read: 1546 (circumstance); checked: image (two readers); other copy; reader 1 1546 [SSSL], reader 2 1546 [SSSL]; M37 copy at the word (M002): reader 1 1545, reader 2 1545., settled
- 766[?] (T-A line 36.04, group 3; S003; doubt mark) - not settled, kept doubtful: 766 (au); checked: image (two readers); reader 1 766 [SSU], reader 2 766 [SLL]
- 357[?] (T-A line 36.06, group 3; S004; doubt mark) - not settled, kept doubtful: 354 (has) / 357 (hath); checked: image (two readers); other copy; reader 1 357 [SSL], reader 2 354 [SSL]; M37 copy at the word (M004): reader 1 354, reader 2 354, settled
- 687[5] (T-A line 36.07, group 2; S005; changed after decoding in the first package, undone here: 687[5]>987[5]) - not settled, kept doubtful: 687 (four) / 987 (army); checked: image (two readers); reader 1 687[5] [USS], reader 2 987[5] [LSS]
- 1304[?] (T-A line 36.07, group 4; S006; doubt mark;changed after decoding in the first package, undone here: 1304>1364) - not settled, kept doubtful: 1304 (Portugal) / 1564 (know); checked: image (two readers); other copy; reader 1 1304 [SSUS], reader 2 1564 [SUSS]; M37 copy at the word (M005): reader 1 1364, reader 2 1364, settled
- 1164[?] (T-A line 36.08, group 1; S007; doubt mark) - not settled, kept doubtful: 1104 (name) / 1164 (very); checked: image (two readers); other copy; reader 1 1104 [SSLS], reader 2 1164 [SSLS]; M37 copy at the word (M006): reader 1 1164, reader 2 1164, settled
- 1440[?] (T-A line 36.09, group 9; S008; doubt mark) - not settled, kept doubtful: 1440 (mn); checked: image (two readers); other copy; reader 1 1440 [SSLU], reader 2 1440 [SLLL]; M37 copy at the word (M008): reader 1 975.449.937, reader 2 975. 449.937. 750[5]., not settled
- 750[5][?] (T-A line 36.09, group 11; S009; doubt mark) - not settled, kept doubtful: 750 (dispose) / 756 (doct); checked: image (two readers); reader 1 750[5] [SSU], reader 2 756[5] [SSL]
- 130[?] (T-A line 36.09, group 14; S010; doubt mark;changed after decoding in the first package, undone here: 130>136) - not settled, kept doubtful: 130 (inter) / 136 (is); checked: image (two readers); other copy; reader 1 130 [SSU], reader 2 136 [SSL]; M37 copy at the word (M009): reader 1 136, reader 2 136, settled
- 763[?] (T-A line 36.09, group 19; S011; doubt mark) - read: 763 (ated); checked: image (two readers); reader 1 763 [SLS], reader 2 763 [SLS]
- 480 (T-A line 36.10, group 5; S012; changed after decoding in the first package, undone here: 480>486) - not settled, kept doubtful: 480 (whole) / 486 (will); checked: image (two readers); other copy; reader 1 480 [SSL], reader 2 486 [SSL]; M37 copy at the word (M011): reader 1 486.129.1130, reader 2 486.129.1130., settled
- 1028[?] (T-A line 36.10, group 16; S013; doubt mark) - not settled, kept doubtful: 1028 (ei) / 928 (me); checked: image (two readers); other copy; reader 1 1028 [UUSS], reader 2 928 [LSS]; M37 copy at the word (M012): reader 1 928, reader 2 928, settled
- 102[?] (T-A line 36.11, group 1; S014; doubt mark) - not settled, kept doubtful: 102 (ia); checked: image (two readers); other copy; reader 1 102 [UUU], reader 2 102 [SLU]; M37 copy at the word (M013): reader 1 101, reader 2 101, settled
- 344[?] (T-A line 36.12, group 8; S015; doubt mark) - not settled, kept doubtful: 344 (had); checked: image (two readers); other copy; reader 1 344 [SUU], reader 2 344 [SLL]; M37 copy at the word (M014): reader 1 344, reader 2 1141[?], not settled
- 1164[?] (T-A line 36.12, group 12; S016; doubt mark) - read: 1164 (very); checked: image (two readers); reader 1 1164 [SSLS], reader 2 1164 [SSLS]
- 958 (T-A line 36.14, group 4; S017; changed after decoding in the first package, undone here: 958>968) - not settled, kept doubtful: 958 (yeild) / 968 (and); checked: image (two readers); other copy; reader 1 958 [SLS], reader 2 968 [SLS]; M37 copy at the word (M015): reader 1 968, reader 2 908., not settled
- 130[?] (T-A line 36.14, group 8; S018; doubt mark) - not settled, kept doubtful: 130 (inter); checked: image (two readers); reader 1 130 [SSU], reader 2 130 [SLL]
- 1167[?] (T-A line 36.15, group 3; S019; doubt mark) - read: 1167 (ui); checked: image (two readers); reader 1 1167 [SSLS], reader 2 1167 [SSLS]
- 560[?] (T-A line 36.15, group 4; S020; doubt mark) - not settled, kept doubtful: 560 (ct); checked: image (two readers); reader 1 560 [SLU], reader 2 560 [SLL]
- 1206[?] (T-A line 36.15, group 13; S021; doubt mark) - read: 1206 (faction); checked: image (two readers); reader 1 1206 [SSLS], reader 2 1206 [SSLS]
- 1350[?] (T-A line 36.15, group 17; S022; doubt mark;changed after decoding in the first package, undone here: 1350>1356) - not settled, kept doubtful: 1350 (some) / 1356 (Spain); checked: image (two readers); other copy; reader 1 1350 [SSSU], reader 2 1356 [SSSL]; M37 copy at the word (M018): reader 1 1356, reader 2 1356., settled
- 436[?] (T-A line 36.17, group 1; S023; doubt mark) - not settled, kept doubtful: 436 (place); checked: image (two readers); other copy; reader 1 436^ [SSU], reader 2 436^ [SUL]; M37 copy at the word (M019): reader 1 436^, reader 2 436^, settled
- 546[?] (T-A line 36.17, group 4; S024; doubt mark) - read: 546 (cor); checked: image (two readers); other copy; reader 1 546 [SSL], reader 2 546 [SSL]; M37 copy at the word (M020): reader 1 546.831.566, reader 2 546.831.560., not settled
- 566[?] (T-A line 36.17, group 6; S025; doubt mark) - not settled, kept doubtful: 560 (ct) / 566 (cy); checked: image (two readers); other copy; reader 1 566 [SLU], reader 2 560 [SLL]; M37 copy at the word (M020): reader 1 546.831.566, reader 2 546.831.560., not settled
- 668[?] (T-A line 36.17, group 10; S026; doubt mark;changed after decoding in the first package, undone here: 668[?]>968) - not settled, kept doubtful: 668 (fliction) / 968 (and); checked: image (two readers); other copy; reader 1 668 [USS], reader 2 968 [SLS]; M37 copy at the word (M021): reader 1 968, reader 2 968., settled
- 540[?] (T-A line 36.18, group 1; S027; doubt mark;changed after decoding in the first package, undone here: 540[?]>540) - read: 540 (col); checked: image (two readers); reader 1 540 [SSL], reader 2 540 [SSL]
- 968[?] (T-A line 36.18, group 7; S028; doubt mark) - read: 908 (mai); the earlier transcription had 968[?]; checked: image (two readers); other copy; reader 1 908 [SLS], reader 2 908 [SLS]; M37 copy at the word (M022): reader 1 968, reader 2 968., settled
- 473 (T-A line 36.19, group 1; S029; changed after decoding in the first package, undone here: 473[?]>476) - not settled, kept doubtful: 476 (which); checked: image (two readers); other copy; reader 1 476 [SSU], reader 2 476 [LLL]; M37 copy at the word (M023): reader 1 476, reader 2 476., settled
- 1169[?]< (T-A line 36.20, group 2; S030; doubt mark) - read: 1169 (view); checked: image (two readers); reader 1 1169< [SSLL], reader 2 1169< [SLLS]
- 557<[?] (T-A line 36.21, group 7; S031; doubt mark;changed after decoding in the first package, undone here: 557<[?]>550<) - not settled, kept doubtful: 550 (country) / 557 (crisis); checked: image (two readers); other copy; reader 1 557< [SSL], reader 2 550< [SSL]; M37 copy at the word (M024): reader 1 550<, reader 2 550<, settled
- 1304[?] (T-A line 36.21, group 9; S032; doubt mark;changed after decoding in the first package, undone here: 1304[?]>1364) - not settled, kept doubtful: 1304 (Portugal) / 1364 (state); checked: image (two readers); other copy; reader 1 1304^ [SSUS], reader 2 1364^ [SSLS]; M37 copy at the word (M025): reader 1 1364^, reader 2 1364^, settled
- 133[55]<[?] (T-A line 36.23, group 11; S033; doubt mark) - read: 133 (ion); checked: image (two readers); other copy; reader 1 133< [SSS], reader 2 133 [SLS]; M37 copy at the word (M027): reader 1 544.1163.572[55].133<, reader 2 544.1163.572.133<, settled
- 492[?] (T-A line 36.24, group 1; S034; doubt mark) - not settled, kept doubtful: 477 (while) / 492 (without); checked: image (two readers); other copy; reader 1 492 [SSU], reader 2 477 [SLL]; M37 copy at the word (M028): reader 1 499, reader 2 499., settled
- 840[?] (T-A line 36.24, group 18; S035; doubt mark;changed after decoding in the first package, undone here: 840[?]>846) - not settled, kept doubtful: 840 (reign) / 846 (rep); checked: image (two readers); reader 1 840 [SSU], reader 2 846 [SSL]
- 739[55][?] (T-A line 36.25, group 3; S036; doubt mark) - not settled, kept doubtful: 730 (design) / 739 (dig); checked: image (two readers); other copy; reader 1 739[55] [SSU], reader 2 730[55] [SLU]; M37 copy at the word (M031): reader 1 730[55].546, reader 2 730[55].546., settled
- 846[?] (T-A line 36.25, group 4; S037; doubt mark) - read: 846 (rep); checked: image (two readers); other copy; reader 1 846 [SSL], reader 2 846 [SSL]; M37 copy at the word (M031): reader 1 730[55].546, reader 2 730[55].546., settled
- 1424[?] (T-A line 36.25, group 7; S038; doubt mark) - not settled, kept doubtful: 1424 (contra) / 14?4 (July); checked: image (two readers); other copy; reader 1 1424 [SSUS], reader 2 14?4 [SUUL]; M37 copy at the word (M032): reader 1 1484, reader 2 1484., settled
- 436[?] (T-A line 36.25, group 10; S039; doubt mark) - not settled, kept doubtful: 436 (place); checked: image (two readers); other copy; reader 1 436 [SSU], reader 2 436 [SLL]; M37 copy at the word (M033): reader 1 436, reader 2 436., settled
- 1086[?] (T-A line 37.01, group 10; S040; doubt mark) - not settled, kept doubtful: 1086 (le); checked: image (two readers); other copy; reader 1 1086 [SSSU], reader 2 1086 [SLLL]; M37 copy at the word (M034): reader 1 457.1086, reader 2 407.1086., not settled
- 638 (T-A line 37.02, group 12; S041; cold check read 138) - not settled, kept doubtful: 138 (ish) / 638 (out); checked: image (two readers); other copy; reader 1 638 [USS], reader 2 138 [SSS]; M37 copy at the word (M036): reader 1 638, reader 2 638., not settled
- 1045<[?] (T-A line 37.02, group 16; S042; doubt mark;changed after decoding in the first package, undone here: 1045<[?]>1046<) - not settled, kept doubtful: 1045 (en); checked: image (two readers); reader 1 1045< [SSSU], reader 2 1045< [SSSU]
- 126[?] (T-A line 37.02, group 18; S043; doubt mark) - not settled, kept doubtful: 125 (imate) / 126 (in); checked: image (two readers); reader 1 125 [SSU], reader 2 126 [SSS]
- 606[?] (T-A line 37.04, group 1; S044; doubt mark) - read: 606 (opinion); checked: image (two readers); reader 1 606 [SLS], reader 2 606 [SLS]
- 1460 (T-A line 37.04, group 6; S045; changed after decoding in the first package, undone here: 1460>1469) - not settled, kept doubtful: 1460 (mp); checked: image (two readers); other copy; reader 1 1460 [SSLL], reader 2 1460 [SSUL]; M37 copy at the word (M038): reader 1 1469, reader 2 1469., settled
- 708[?] (T-A line 37.04, group 13; S046; doubt mark) - read: 708 (day); checked: image (two readers); reader 1 708 [SLS], reader 2 708 [LSS]
- 846[?] (T-A line 37.04, group 16; S047; doubt mark) - not settled, kept doubtful: 846 (rep); checked: image (two readers); reader 1 846 [SLL], reader 2 846 [SLU]
- 317[5][?] (T-A line 37.05, group 2; S048; doubt mark;changed after decoding in the first package, undone here: 317[5][?]>319[5]) - not settled, kept doubtful: 317 (gion); checked: image (two readers); reader 1 317[5] [SSL], reader 2 317[5] [SSU]
- 909[c][?] (T-A line 37.06, group 2; S049; doubt mark;changed after decoding in the first package, undone here: 909[c][?]>999[c]) - not settled, kept doubtful: 999 (at) / 9?9 (ood); checked: image (two readers); reader 1 9?9[c] [SUS], reader 2 999[c] [SUS]
- 111[?] (T-A line 37.06, group 8; S050; doubt mark) - read: 111 (iect); checked: image (two readers); reader 1 111 [SSS], reader 2 111 [SSS]
- 417< (T-A line 37.07, group 3; S051; cold check read 411) - not settled, kept doubtful: 416 (pe) / 417 (pea); checked: image (two readers); other copy; reader 1 417< [SSL], reader 2 416< [SSL]; M37 copy at the word (M041): reader 1 410<, reader 2 410<, settled
- 130[?] (T-A line 37.08, group 12; S052; doubt mark) - not settled, kept doubtful: 130 (inter); checked: image (two readers); reader 1 130 [SSU], reader 2 130 [SSL]
- 566[?] (T-A line 37.08, group 16; S053; doubt mark) - not settled, kept doubtful: 566 (cy); checked: image (two readers); reader 1 566 [SLU], reader 2 566 [SLL]
- 800[?] (T-A line 37.10, group 5; S054; doubt mark) - not settled, kept doubtful: 800 ([BLANK]) / 860 (trust); checked: image (two readers); other copy; reader 1 800 [SSU], reader 2 860 [SLL]; M37 copy at the word (M043): reader 1 745.800, reader 2 745.800., settled
- 1504[?] (T-A line 37.10, group 17; S055; doubt mark) - not settled, kept doubtful: 1504 (however); checked: image (two readers); other copy; reader 1 1504 [SSUS], reader 2 1504 [SSLS]; M37 copy at the word (M044): reader 1 1504, reader 2 1504, settled
- 1402[?] (T-A line 37.11, group 3; S056; doubt mark;changed after decoding in the first package, undone here: 1402[?]>1462) - not settled, kept doubtful: 1402 (Canada) / 1412 (condition); checked: image (two readers); other copy; reader 1 1402 [SSUS], reader 2 1412 [SSLS]; M37 copy at the word (M046): reader 1 1462, reader 2 1462, not settled
- 968[?] (T-A line 37.11, group 4; S057; doubt mark) - read: 968 (and); checked: image (two readers); reader 1 968 [SLS], reader 2 968 [SLS]
- 1069[?] (T-A line 37.11, group 5; S058; doubt mark) - not settled, kept doubtful: 1069 (to); checked: image (two readers); other copy; reader 1 1069 [UULL], reader 2 1069[c] [SSLS]; M37 copy at the word (M047): reader 1 1069, reader 2 1069., settled
- 766[?] (T-A line 37.11, group 15; S059; doubt mark) - not settled, kept doubtful: 760 (dog) / 766 (au); checked: image (two readers); reader 1 766 [SLU], reader 2 760 [SUU]
- 476[?] (T-A line 37.11, group 19; S060; doubt mark) - not settled, kept doubtful: 476 (which); checked: image (two readers); other copy; reader 1 476 [SSU], reader 2 476 [SSL]; M37 copy at the word (M048): reader 1 476, reader 2 476, settled
- 126[?] (T-A line 37.12, group 5; S061; doubt mark) - not settled, kept doubtful: 126 (in); checked: image (two readers); other copy; reader 1 126 [SSU], reader 2 126 [SSL]; M37 copy at the word (M049): reader 1 126, reader 2 126., settled
- 968[?] (T-A line 37.13, group 12; S062; doubt mark) - not settled, kept doubtful: 968 (and); checked: image (two readers); other copy; reader 1 968 [SUS], reader 2 968 [SLS]; M37 copy at the word (M050): reader 1 968, reader 2 968., settled
- 126[?] (T-A line 37.15, group 6; S063; doubt mark) - not settled, kept doubtful: 120 (igue) / 126 (in); checked: image (two readers); other copy; reader 1 120 [SSL], reader 2 126 [SSU]; M37 copy at the word (M051): reader 1 126, reader 2 120., not settled
- 1505[?] (T-A line 37.15, group 7; S064; doubt mark) - not settled, kept doubtful: 1505 (London); checked: image (two readers); other copy; reader 1 1505 [SSUS], reader 2 1505 [SSLS]; M37 copy at the word (M052): reader 1 1505, reader 2 1505., settled
- 1589[5555][?] (T-A line 37.16, group 14; S065; doubt mark) - read: 1589 (Ireland); checked: image (two readers); reader 1 1589[5555] [SSLS], reader 2 1589[5555] [SSSS]
- 1196[?] (T-A line 37.17, group 16; S066; doubt mark) - not settled, kept doubtful: 1196 (W); checked: image (two readers); reader 1 1196 [SSSU], reader 2 1196 [SSSL]
- 1437[?] (T-A line 37.20, group 2; S067; doubt mark) - not settled, kept doubtful: 1137 (next) / 1437 (mit); checked: image (two readers); reader 1 1137^ [SUSS], reader 2 1437^ [SLSS]
- 119?[?] (T-A line 37.20, group 15; S068; doubt mark) - not settled, kept doubtful: 119 (ight) / 119? (ight); checked: image (two readers); other copy; reader 1 119? [SLUU], reader 2 119 [SLL]; M37 copy at the word (M055): reader 1 442.1190.1001.968, reader 2 442.1190.1001., not settled
- 100?[?] (T-A line 37.20, group 16; S069; doubt mark) - not settled, kept doubtful: 1007 (ean) / 100? (oon); checked: image (two readers); other copy; reader 1 100? [SUUU], reader 2 1007 [LLLU]; M37 copy at the word (M055): reader 1 442.1190.1001.968, reader 2 442.1190.1001., not settled
- 285[?] (T-A line 37.21, group 7; S070; doubt mark) - not settled, kept doubtful: 255 (bra) / 285 (the); checked: image (two readers); other copy; reader 1 255 [SLS], reader 2 285 [SSS]; M37 copy at the word (M056): reader 1 285, reader 2 285., settled
- 380[?] (T-A line 37.21, group 17; S071; doubt mark) - not settled, kept doubtful: 380 (duct) / 386 (during); checked: image (two readers); other copy; reader 1 380^ [SSL], reader 2 386^ [SSU]; M37 copy at the word (M059): reader 1 544.380^, reader 2 544.380^, settled
- 406 (T-A line 37.22, group 8; S072; changed after decoding in the first package, undone here: 406.249[?]>400.949) - not settled, kept doubtful: 405 (pal) / 406 (pan); checked: image (two readers); other copy; reader 1 406 [SSL], reader 2 405 [SSL]; M37 copy at the word (M060): reader 1 731.400.949.764, reader 2 731.400. 949.764., settled
- 249[?] (T-A line 37.22, group 9; S073; doubt mark;changed after decoding in the first package, undone here: 406.249[?]>400.949) - not settled, kept doubtful: 249 (both) / 949 (min); checked: image (two readers); other copy; reader 1 249 [USS], reader 2 949 [SLS]; M37 copy at the word (M060): reader 1 731.400.949.764, reader 2 731.400. 949.764., settled
- 1244 (T-A line 37.23, group 14; S074; changed after decoding in the first package, undone here: 1244>1241) - not settled, kept doubtful: 1241 (fin) / 1244 (fir); checked: image (two readers); reader 1 1244 [SSSL], reader 2 1241 [SSSL]
- 1284[?] (T-A line 37.24, group 5; S075; doubt mark) - read: 1284 (sub); checked: image (two readers); reader 1 1284 [SSSL], reader 2 1284 [SSSL]
- 23[?] (T-A line 37.24, group 11; S076; doubt mark) - not settled, kept doubtful: 23 (against) / 27 (ai); checked: image (two readers); other copy; reader 1 23 [SS], reader 2 27 [LU]; M37 copy at the word (M061): reader 1 23, reader 2 23., settled
- 1307[?] (T-A line 37.25, group 4; S077; doubt mark;changed after decoding in the first package, undone here: 1307[?]>1301) - not settled, kept doubtful: 1301 (particular) / 1307 (pract); checked: image (two readers); other copy; reader 1 1307 [SSUU], reader 2 1301 [SSLL]; M37 copy at the word (M062): reader 1 1301.797, reader 2 1301.797., settled
- 1469[?] (T-A line 37.25, group 7; S078; doubt mark) - not settled, kept doubtful: 1409 (concern) / 1469 (he); checked: image (two readers); other copy; reader 1 1469 [SUUS], reader 2 1409 [SSUS]; M37 copy at the word (M063): reader 1 14??, reader 2 140, not settled
- 1000[c][?] (T-A line 38.01, group 15; S079; doubt mark) - read: 1000 (ate); checked: image (two readers); reader 1 1000[c] [SSLL], reader 2 1000[c] [SSLL]
- 550<[?] (T-A line 38.02, group 4; S080; doubt mark) - not settled, kept doubtful: 550 (country); checked: image (two readers); other copy; reader 1 550< [SSU], reader 2 550< [SSL]; M37 copy at the word (M064): reader 1 550<, reader 2 550<, settled
- 923[5] (T-A line 38.02, group 9; S081; changed after decoding in the first package, undone here: 923[5].1296>923.1296[5]) - read: 923 (mat); checked: image (two readers); other copy; reader 1 923[5] [SSS], reader 2 923 [SSS]; M37 copy at the word (M065): reader 1 923[5].1296, reader 2 923.1296[5], settled
- 1296 (T-A line 38.02, group 10; S082; changed after decoding in the first package, undone here: 923[5].1296>923.1296[5]) - read: 1296 (sure); checked: image (two readers); other copy; reader 1 1296 [SSSS], reader 2 1296[5] [SSSL]; M37 copy at the word (M065): reader 1 923[5].1296, reader 2 923.1296[5], settled
- 1176[?] (T-A line 38.08, group 10; S083; doubt mark) - read: 1176 (vis); checked: image (two readers); reader 1 1176 [SSSL], reader 2 1176 [SSSL]
- 820[?] (T-A line 38.09, group 1; S084; doubt mark) - not settled, kept doubtful: 820 (ran) / 826 (rate); checked: image (two readers); other copy; reader 1 820 [SSU], reader 2 826 [LLL]; M37 copy at the word (M067): reader 1 892, reader 2 892, settled
- 906[?] (T-A line 38.09, group 5; S085; doubt mark) - read: 906 (Madrid); checked: image (two readers); reader 1 906 [SLS], reader 2 906 [SLL]
- 750[5] (T-A line 38.10, group 2; S086; cold check read 756) - not settled, kept doubtful: 750 (dispose) / 756 (doct); checked: image (two readers); other copy; reader 1 750[5] [SSU], reader 2 756[5] [SSU]; M37 copy at the word (M068): reader 1 750[5].140.133, reader 2 750[5].140.133., settled
- 140 (T-A line 38.10, group 3; S087; cold check read 1410) - not settled, kept doubtful: 140 (it); checked: image (two readers); other copy; reader 1 140 [SLS], reader 2 140 [SSU]; M37 copy at the word (M068): reader 1 750[5].140.133, reader 2 750[5].140.133., settled
- 136[?] (T-A line 38.10, group 10; S088; doubt mark) - read: 136 (is); checked: image (two readers); reader 1 136 [SSL], reader 2 136 [SSL]

### Transcription doubts: 14 January 1814 (Triplicate)

Every group of this copy that carried a doubt mark, or was changed after decoding in the first package, or was read differently by the independent check, re-read on the image alone by two readers (reader 1: Claude Opus 5.5, main agent, not blind to the sense; reader 2: one blind Claude Opus 5.5 helper, images and a sheet of the writer's own digits only), digit by digit (S sure, L likely, U cannot tell). Settled = same digits, no U for either. The decode was applied only after the verdicts; it is shown here for the reader of this list and changed no verdict. Site numbers refer to `image_verdicts.tsv` in the relevant letter folder.

- 474 (T-B line 57L.04, group 1; S089; cold check read 479) - not settled, kept doubtful: 479 (who); checked: image (two readers); other copy; reader 1 479 [SSU], reader 2 479 [SSL]; Duplicate at the place (D001): reader 1 479, reader 2 479, settled
- 120[?] (T-B line 57L.04, group 2; S090; doubt mark) - not settled, kept doubtful: 120 (igue); checked: image (two readers); other copy; reader 1 120 [SSU], reader 2 120 [SLU]; Duplicate at the place (D002): reader 1 120, reader 2 120, settled
- 1357[?] (T-B line 57L.04, group 7; S091; doubt mark;changed after decoding in the first package, undone here: 1357[?]>1351) - not settled, kept doubtful: 1351 (son) / 1357 (speci); checked: image (two readers); other copy; reader 1 1357 [SSSL], reader 2 1351 [SSSU]; Duplicate at the place (D028): reader 1 1357, reader 2 1357, settled
- 1107 (T-B line 57L.04, group 23; S092; cold check read 1117) - not settled, kept doubtful: 1117 (ne) / 117 (ific); checked: image (two readers); other copy; reader 1 1117 [SSLS], reader 2 117 [SLS]; Duplicate at the place (D003): reader 1 202 959 1117, reader 2 202 959 1117, settled
- 906[?] (T-B line 57L.05, group 4; S093; doubt mark) - read: 906 (Madrid); checked: image (two readers); reader 1 906 [SLS], reader 2 906 [SSS]
- 1576 (T-B line 57L.05, group 13; S094; changed after decoding in the first package, undone here: 1576>1516) - not settled, kept doubtful: 1516 (emperor) / 1576 (February); checked: image (two readers); other copy; reader 1 1576 [SSLS], reader 2 1516 [SSUS]; Duplicate at the place (D004): reader 1 1516, reader 2 1516 (doubt marked), not settled
- 136[?] (T-B line 57L.05, group 22; S095; doubt mark) - not settled, kept doubtful: 136 (is); checked: image (two readers); other copy; reader 1 136 [SSU], reader 2 136 [SSL]; Duplicate at the place (D005): reader 1 136, reader 2 136, settled
- 1151[?] (T-B line 57L.08, group 14; S096; doubt mark) - not settled, kept doubtful: 1151 (UV); checked: image (two readers); other copy; reader 1 1151 [SSSL], reader 2 1151 [SSSU]; Duplicate at the place (D031): reader 1 1157, reader 2 1151 (doubt marked), not settled
- 766[?] (T-B line 57L.09, group 7; S097; doubt mark) - not settled, kept doubtful: 766 (au); checked: image (two readers); other copy; reader 1 766 [SLU], reader 2 766 [SSS]; Duplicate at the place (D032): reader 1 766, reader 2 766, settled
- 1403[?] (T-B line 57L.10, group 2; S098; doubt mark) - read: 1403 (change); checked: image (two readers); reader 1 1403 [SSLS], reader 2 1403 [SLSS]
- 319[c] (T-B line 57R.01, group 5; S099; changed after decoding in the first package, undone here: 319[c]>314[c]) - not settled, kept doubtful: 319 (give); checked: image (two readers); other copy; reader 1 319[c] [SSU], reader 2 319[c] [SSL]; Duplicate at the place (D033): reader 1 314, reader 2 314, settled
- 906[?] (T-B line 57R.01, group 8; S100; doubt mark) - read: 906 (Madrid); checked: image (two readers); reader 1 906 [SLS], reader 2 906 [SSL]
- 1168[?] (T-B line 57R.01, group 17; S101; doubt mark) - read: 1168 (Vienna); checked: image (two readers); other copy; reader 1 1168 [SSLS], reader 2 1168 [SSLS]; Duplicate at the place (D007): reader 1 1488 129, reader 2 1488 129 (doubt marked), not settled
- 1049[?] (T-B line 57R.01, group 20; S102; doubt mark) - not settled, kept doubtful: 1049 (endous); checked: image (two readers); other copy; reader 1 1049 [SSSU], reader 2 1049 [SSLL]; Duplicate at the place (D008): reader 1 1044 787 953, reader 2 1044 787 953, settled
- 987 (T-B line 57R.02, group 1; S103; cold check read 797) - not settled, kept doubtful: 787 (lo) / 987 (army); checked: image (two readers); other copy; reader 1 987 [SSS], reader 2 787 [LSS]; Duplicate at the place (D008): reader 1 1044 787 953, reader 2 1044 787 953, settled
- 486[?] (T-B line 57R.02, group 9; S104; doubt mark) - not settled, kept doubtful: 486 (will); checked: image (two readers); other copy; reader 1 486 [SUS], reader 2 486 [SLS]; Duplicate at the place (D009): reader 1 486, reader 2 486, settled
- 448[?] (T-B line 57R.02, group 11; S105; doubt mark) - not settled, kept doubtful: 448 (po); checked: image (two readers); other copy; reader 1 448 [SUS], reader 2 448 [SLS]; Duplicate at the place (D034): reader 1 448, reader 2 448, settled
- 1350[?] (T-B line 57R.02, group 14; S106; doubt mark) - not settled, kept doubtful: 1350 (some); checked: image (two readers); other copy; reader 1 1350 [USSL], reader 2 1350 [USSS]; Duplicate at the place (D010): reader 1 1350, reader 2 1350, not settled
- 744 (T-B line 57R.02, group 17; S107; cold check read 794) - not settled, kept doubtful: 744 (dir); checked: image (two readers); other copy; reader 1 744 [SUS], reader 2 744 [SLS]; Duplicate at the place (D035): reader 1 744, reader 2 744, settled
- 1524[?] (T-B line 57R.02, group 19; S108; doubt mark) - not settled, kept doubtful: 1524 (stru[c/t?]) / 15?? (adv); checked: image (two readers); other copy; reader 1 1524 [SSUU], reader 2 15?? [SSUU]; Duplicate at the place (D011): reader 1 1541 1065, reader 2 1544 1065 (doubt marked), not settled
- 1424[?] (T-B line 57R.03, group 7; S109; doubt mark) - not settled, kept doubtful: 1424 (contra); checked: image (two readers); other copy; reader 1 1424 [SUSS], reader 2 1424 [SLSS]; Duplicate at the place (D012): reader 1 1421 126 1158, reader 2 1421 126 1158, settled
- 210[?] (T-B line 57R.03, group 21; S110; doubt mark) - not settled, kept doubtful: 210 (be); checked: image (two readers); other copy; reader 1 210 [SUS], reader 2 210 [SLS]; Duplicate at the place (D013): reader 1 210, reader 2 210, settled
- 566[?] (T-B line 57R.04, group 6; S111; doubt mark) - read: 566 (cy); checked: image (two readers); reader 1 566 [SSL], reader 2 566 [SSL]
- 1244 (T-B line 57R.05, group 19; S112; changed after decoding in the first package, undone here: 1244>124) - read: 1244 (fir); checked: image (two readers); other copy; reader 1 1244 [SSSL], reader 2 1244 [SSSL]; Duplicate at the place (D014): reader 1 1244 453 973, reader 2 124 453 973, not settled
- 455[?]^ (T-B line 57R.06, group 2; S113; doubt mark) - read: 455 (pose); checked: image (two readers); reader 1 455^ [SSL], reader 2 455^ [SSL]
- 698[?] (T-B line 57R.06, group 3; S114; doubt mark) - not settled, kept doubtful: 698 (fro); checked: image (two readers); other copy; reader 1 698 [SUS], reader 2 698 [SLL]; Duplicate at the place (D037): reader 1 698, reader 2 698, settled
- 1336[?] (T-B line 57R.06, group 20; S115; doubt mark) - read: 1336 (sion); checked: image (two readers); reader 1 1336 [SSSL], reader 2 1336 [SLSL]
- 1358[?] (T-B line 57R.07, group 9; S116; doubt mark;changed after decoding in the first package, undone here: 1358[?]>1158) - not settled, kept doubtful: 1358 (spi); checked: image (two readers); other copy; reader 1 1358 [SUSS], reader 2 1358 [SSSL]; Duplicate at the place (D039): reader 1 1158, reader 2 1158, settled
- 1000[?] (T-B line 57R.08, group 2; S117; doubt mark) - read: 1000 (ate); checked: image (two readers); reader 1 1000 [SSLL], reader 2 1000 [SSSS]
- 343[?] (T-B line 57R.08, group 6; S118; doubt mark) - not settled, kept doubtful: 343 (ha); checked: image (two readers); other copy; reader 1 343 [SUS], reader 2 343 [SLS]; Duplicate at the place (D015): reader 1 343 532 1086 953, reader 2 343 532 1086 953, settled
- 953[?] (T-B line 57R.08, group 9; S119; doubt mark) - not settled, kept doubtful: 952 (xy) / 953 (Y); checked: image (two readers); other copy; reader 1 953 [SSL], reader 2 952 [SSU]; Duplicate at the place (D015): reader 1 343 532 1086 953, reader 2 343 532 1086 953, settled
- 761[?] (T-B line 57R.09, group 8; S120; doubt mark;changed after decoding in the first package, undone here: 761[?]>76) - not settled, kept doubtful: 76 (of) / 761 (write); checked: image (two readers); other copy; reader 1 761 [SSU], reader 2 76 [SL]; Duplicate at the place (D017): reader 1 76, reader 2 76, settled
- 560[?] (T-B line 57R.09, group 11; S121; doubt mark) - not settled, kept doubtful: 560 (ct); checked: image (two readers); other copy; reader 1 560 [SLU], reader 2 560 [SLL]; Duplicate at the place (D041): reader 1 560, reader 2 560, settled
- 163[?] (T-B line 57R.09, group 15; S122; doubt mark) - not settled, kept doubtful: 163 (rev); checked: image (two readers); other copy; reader 1 163 [SUS], reader 2 163 [SUS]; Duplicate at the place (D018): reader 1 163 68 764, reader 2 163 68 764, settled
- 1449[?] (T-B line 57R.09, group 21; S123; doubt mark) - not settled, kept doubtful: 1449 (month) / 449 (point); checked: image (two readers); other copy; reader 1 1449 [SSUS], reader 2 449 [SLS]; Duplicate at the place (D019): reader 1 975 449 937, reader 2 975 449 937, settled
- 1020[?] (T-B line 57R.10, group 15; S124; doubt mark) - not settled, kept doubtful: 1020 (ed); checked: image (two readers); other copy; reader 1 1020 [SSSU], reader 2 1020 [SSSL]; Duplicate at the place (D043): reader 1 1020, reader 2 1020, settled
- 1029[?] (T-B line 57R.12, group 8; S125; doubt mark) - not settled, kept doubtful: 1029 (eight); checked: image (two readers); other copy; reader 1 1029 [SSUS], reader 2 1029 [SLUS]; Duplicate at the place (D047): reader 1 1019, reader 2 1019, settled
- 606[?] (T-B line 57R.12, group 13; S126; doubt mark) - not settled, kept doubtful: 106 (iction) / 606 (opinion); checked: image (two readers); other copy; reader 1 606 [LLS], reader 2 106 [SSS]; Duplicate at the place (D022): reader 1 1069, reader 2 1069, settled
- 575[?] (T-B line 57R.13, group 4; S127; doubt mark) - read: 575 (se); checked: image (two readers); reader 1 575 [SLS], reader 2 575 [SSS]
- 1505[?] (T-B line 57R.14, group 7; S128; doubt mark) - not settled, kept doubtful: 1505 (London) / 1605 (blank); checked: image (two readers); other copy; reader 1 1505 [SSLS], reader 2 1605 [SLSS]; Duplicate at the place (D023): reader 1 1505, reader 2 1505, settled
- 1436[?] (T-B line 57R.17, group 5; S129; doubt mark) - read: 1436 (mission); checked: image (two readers); reader 1 1436 [SSSL], reader 2 1436 [SSSL]
- 1350[c][?] (T-B line 57R.17, group 10; S130; doubt mark) - not settled, kept doubtful: 1350 (some); checked: image (two readers); other copy; reader 1 1350[c] [SSSU], reader 2 1350[c] [SSSL]; Duplicate at the place (D024): reader 1 1357, reader 2 1357 (doubt marked), not settled
- 836[?] (T-B line 57R.18, group 2; S131; doubt mark) - read: 836 (receive); checked: image (two readers); reader 1 836 [SSL], reader 2 836 [SSS]
- 953[?] (T-B line 57R.20, group 6; S132; doubt mark) - read: 953 (Y); checked: image (two readers); reader 1 953 [SSS], reader 2 953 [SLL]
- 60[?] (T-B line 57R.21, group 13; S133; doubt mark) - not settled, kept doubtful: 60 (oat); checked: image (two readers); other copy; reader 1 60 [UL], reader 2 60 [LL]; Duplicate at the place (D050): reader 1 50, reader 2 50, settled

## The interlinear copy of No. 17, 10 December 2026

The triplicate of the 21 June 1814 dispatch, filed immediately before the duplicate used for the first reading, gives 1310 clearly with *present* above it. At 1306.1159.393 the annotator writes *prudent*. The mark under 1159 removes e from *ved*. Its surviving letters give *ud* in the U/V column. The marked group also supplies *ud* in March’s *loudly*, confirmed by the interlinear on frame 0207. No. 17 now has 34/34 supported cipher words and meets the usual read bar. The thirteen texts have 2,577 of 2,610 supported, with 33 gaps. [Manuscripts, aligned passages and transcription](beling/letters/1814-06-21_No17/june_checks.md).

## Two one-digit slips in No. 14 (10 December 2026)

In the 11 May dispatch the key gives *thr-eat-en* after a one-digit correction of 1058. Two later dispatches repeat the marked sequence for *Louisianna* with 1527 where May has 1327. Noah’s published agreement identifies the agent for the captives at Algiers. The May count is 153/157 and the thirteen-text count is 2,579/2,610. [Manuscript lines, key test, agreement and remaining conjectures](beling/letters/1814-05-11_No14/may_checks.md).

## Two cipher slips in No. 12 (10 December 2026)

The two copies of the 4 April dispatch repeat 767 in *expectation* and 729 in *rendering*. The postscript supplies the intended 764. In March 1815 the clerk glossed the complete sequence with 728 as *rendering*. The whole-word reading *here* remains conjectural. The April reading is 178/179 and the thirteen texts total 2,581/2,610. The Spanish parliamentary minutes identify the 13 March tobacco vote described just before the cipher. [Figures, parallel passages and minutes](beling/letters/1814-04-04_No12/april_checks.md).

## Maintainers' review (round 34, 10 Dec 2026)

PR #1740 (minimumnz with OpenAI Codex) was integrated with its eight commits. Checked: `word_share.py` reproduces the
per-letter counts; the six Cevallos words, *relative*, *United States* (No. 24), *present*/*prudent* (No. 17) and
eleven of the No. 27 words now count as read on a clear copy or a contemporary decipherment, as the open-codes gap above has
asked since 12 Nov ("each needs another occurrence or a clear copy to settle"); the one-digit corrections (*threaten*,
*Louisianna*, *cautiously*, *actual* x2, *expectation*, *rendering*, *care*) meet the three conditions of the README rule
(surviving period key, one digit, other groups of the word read) and are marked `{+...}`.

Two changes at review, both in No. 27:

- “lose no time”: no coded copy has a group for the negative. Erving's own copy shows the word was in his letter, but a
  word supplied where the cipher has nothing is a hole under the read bar; it is now `[no]`.
- The despatch number: copy A's coded group 1520 is “seventeen”; 27 comes from C's clear heading, not from a group. It
  stays a hole, now marked with both figures.
- Also marked *care* as `{+car}e` (572 for 512, the one-digit rule) and restored the `[?word]` convention line that the
  markdown had stripped of its brackets.

No. 27 is 773 of 778 (0.994). The thirteen texts are **2,579 of 2,610 coded words (0.988), 31 holes**. Class and method
unchanged: read in part (frame 0039 and the open places of section "Remaining gaps"), read after matching with key from
external sources.

## The closing words of No. 26 (10 December 2026)

The January triplicate closes with 418 490 1554 364, “peace with Great Britain.” The shapes of 3 and 5 in the line above distinguish the two earlier transcriptions. Both halves of the codebook give this country for 1554. No. 26 now has 46/47 coded words supported. The thirteen-text total moves from the reviewed 2,579/2,610 to 2,581/2,611, with 30 gaps. [Manuscript, earlier readings and key](beling/letters/1815-01-27_No26/january_checks.md).

## The annexation clause in the 4 January 1814 enclosure (10 December 2026)

Frames 0050 and 0055 retain thirteen groups missing at the join between lines 22 and 23 of frame 0039. They include 1416 (*Congress*), the four syllables of *authority*, and 1549 (*United States*). On 0059 and 0060 the writer abbreviates the name *U States*. The plain copy uses singular *province* where the cipher gives plural *provinces*. Other numerical copies also preserve *facilitated*, *intentions*, *Peninsula* and the end of *similar*. The ten marked places and word count on 0039 remain specific to that frame. [Collation, competing digit readings and decoder input](beling/frame39/copies_0039.md).

## Maintainers' review (round 35, 10 Dec 2026)

PR #1763 (minimumnz with OpenAI Codex; it closes the "Working on" notices #1762 and #1768) was integrated with its three
commits. Checked:

- **No. 26.** The codebook transcription (`beling/key/codebook_M97_13_transcription.csv`) gives sheet entry 54 = Morris
  1554 = *Great Britain*, both halves agreeing, and entry 254 = Morris 1354 = *sp*; 1569 is *December* and 1549 *United
  States*. `word_share.py` reproduces `word_share.txt`: No. 26 is 47 coded words, 1 hole (0.979); the twelve letters
  2,261 words, 20 holes; with frame 0039 (350, 10) the thirteen texts are **2,581 of 2,611 (0.9885, given as 0.989), 30
  holes**. The denominator grows by one because *Great Britain*, no longer bracketed, counts as two words, as *United
  States* did at the round 34 review. The digit 5 in 1554 rests on the contributor's comparison with 1356 on the same
  line and a model reader working without the key; the project did not see frame 0075 (catalog.archives.gov refused
  by this session's proxy).
- **Frame 0039, lines 22-23.** The thirteen groups 1416 285 766 300 164 876 1069 49 1389 1069 285 1549 285 on 0050 and
  0055 left decode with `beling/scripts/decode650.py` to *Congress the au-tho-ri-ty to an[n]-ex to the United States the*,
  as claimed; 0050 has doubtful digits in 49 and 1389. These groups are not on frame 0039, so they are outside its
  count (340 of 350, unchanged), and the omission on 0039 is not a hole in that witness. The same holds for the other
  copies' support of *facilitated*, *intentions*, *Peninsula*, *M and* (L19), *vicinity* and *troops* (0054 right has
  1167 for 0039's 1187, and 1519 for 1579): they support the context readings of 0039, but the 0039 groups still do not
  give the words, so those holes stay.
- **The agents list.** 0055 left spells *king-st-on* and *low-ry*; 0050 has 703 (*dai*) for 793. The clear-text working
  reading now has commas between the six surnames and follows the manuscript spellings *Pointsett* and *cheli*. The
  identifications of Stephen Kingston (Bayard papers) and Robert Kelly Lowry (AFSA list) were not checked by the
  project (govinfo.gov and afsa.org were not fetched here).
- **Checksums.** `beling/SHA256SUMS.txt` (a working inventory, not one of the frozen manifests read by
  `tools/frozen_attributes.py`) was updated for the two edited files; the two older mismatches it shows (the readings
  of 11 April 1814 and 24 March 1815) predate this PR. `tools/frozen_attributes.py --verify`: 0 new mismatches.

Corrections after the claims review of the page (10 Dec 2026):

- **Line 5 of No. 26 is not the end of the letter.** The contributor's section above ("The January triplicate closes
  with ...") and `beling/letters/1815-01-27_No26/january_checks.md` ("The last four groups ...") call 418 490 1554 364
  the closing groups; they are the four groups of line 5, before the coded signature. The contributor's file is left
  as written; this note corrects it.
- **Dates.** The contributor's commits carried 11 Dec 2026 (New Zealand time); here and in profile.json, WORKLOG.md
  and the dated letter files they are given as 10 Dec 2026, the date in UTC. `beling/SHA256SUMS.txt` was updated for
  `letters/1815-03-24/third_copy.md`, the one listed file this touched.
- **Spelling.** Quotations of the clear manuscript keep its *intire*; the project's English reading of frame 0039
  writes *entire*. The note on [370] in `morris1813_reading.md` now gives it as the last punctuation mark of the code
  sheet (since 14 Nov 2026), not an unknown value.

Class and method unchanged: read in part (frame 0039 at 0.971 and the open places of section "Remaining gaps"), read
after matching with key from external sources.

## Two one-digit emendations in No. 18 (11 December 2026)

The two repairs inside words are 131 → 831 (*re* before *present-ation* with plural marking) and 1040 → 1048 (*end* before *eav-or-ing*). The visible groups are retained in the transcription and literal decode. No. 18 moves from 301 of 308 words to 303 of 308. The whole-word repair “more” remains conjectural. [Manuscript comparisons and codebook controls](beling/letters/1814-09-20_No18/reading.txt).

## 1457 read as more in No. 18 (11 December 2026)

The word at 112.10 ("daily becoming more universal"), written with the group 1457, is no longer bracketed in
[the reading](beling/letters/1814-09-20_No18/reading.txt). Grade: the writer's usage. In the key 1457 is *mou*, but Morris writes the same
group for "more" immediately before *cer-tain* (521.264) in both copies of No. 27 (125.00 and 192.04), a word the project counts
as read there, and Woolfley's print has "more universal" for this very passage (p. 98, Ebook Central). The one-digit alternative
1451 would also give "more" but is not needed: the group as written, with the usage, is enough. The transcription and the literal
decode keep 1457 = *mou*. Approved by Daniel Bourdeau (relayed by the coordinator) on the No. 27 precedent. Counts, recomputed with `word_share.py`: No. 18 304 of
308 coded words (0.987; before 303 of 308, 0.984; holes 5 -> 4: [?liberal], [?liberality], delay[ed], [going]); the twelve letters
2,261 words and 17 holes (before 18); with frame 0039 (350 words, 10 holes) 2,611 words and 27 holes, 2,584 read, 0.990 (before 28
holes, 2,583, 0.989). `word_share.txt` and the hash of the No. 18 reading in `beling/SHA256SUMS.txt` are updated.

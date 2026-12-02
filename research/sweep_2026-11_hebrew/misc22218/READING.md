# Locating the seven signs on Cambridge T-S Misc.22.218

On Cambridge image 1, follow the pencilled shelfmark up one line. Reading the ink from right to left gives **ת ר ה ו נ ת ר**, the seven letters reported by Gideon Bohak. Positions 1 and 6 have the same low bent stroke. Positions 2 and 7 have the same curved tail. Between them are the rounded he, the loop and stem of waw, and the tall bent nun. The reading direction accounts for all five shapes and both repetitions. No word divider establishes how to split them. [Cambridge image 1](https://cudl.lib.cam.ac.uk/view/MS-TS-MISC-00022-00218/1) · [Bohak, p. 15](https://albert.ias.edu/bitstreams/b463280e-28c4-4605-b811-75bfa57ddc38/download)

![Seven signs with labels beneath the ink](located-signs.png)

The uppermost cipher heading on this face concerns a ruler. Farther down, a new instruction begins להגלות כתוב, “to banish, write …”. The seven signs sit below this instruction and wording that includes עד עולם, “forever”. The strip thus supplies a banishment context worth pursuing. The missing width prevents us from establishing exactly how the practitioner was to use these signs or whether the original line continued. The escape plea is on the opposite face.

## Checks on the identification

The [photographic key](five-signs.png) compares two examples for each of the five letters. A [separate crop](control.png) from the published K24.19 passage contains אתון. Its final three positions give tav, waw and nun in the expected order. This checks three values on a crop held out of the key. It is a check against a known reading by the same investigator.

The [orientation screen](screening.png) searched each face at four rotations for the complete pattern using [this script](find_signs.py). The highest-scoring window falls on the line illustrated above. The scores rank windows for inspection and have no calibrated statistical meaning. The visual check includes the middle signs because two repeated pairs alone would also admit unrelated readings.

## Physical join candidates

The [six photographs side by side](both-faces.jpg) show both faces of each strip. Each thumbnail retains its own ruler. The thumbnails have different reproduction scales. I compared the long edges, the direction changes and the surviving line endings, considering both assignments of candidate face to target face.

| Candidate | Image 1 | Image 2 | Result |
|---|---|---|---|
| T-S K1.47 | Horizontal recipe lines fill most of the height. Its opening concerns forgetfulness. | A horizontal block ends above a mostly empty lower area with a narrow group of signs at the edge. | The lower section gives no sustained continuation of the target's broad transverse block. Swapping faces yields no paired continuation of wording. |
| T-S Misc.11.91 | Horizontal lines extend almost to the foot. | The text changes direction near the foot. On Misc.22.218 image 2 the change comes nearer the middle. | The change of direction makes this the more interesting comparison. The transitions do not line up when the tops are aligned, and no corresponding continuation of words was identified on both faces. |

Neither comparison establishes direct physical adjacency. Different writing layouts can occur on genuinely adjacent pieces. The result leaves booklet membership and matches involving a smaller overlap open. [K1.47](https://cudl.lib.cam.ac.uk/view/MS-TS-K-00001-00047/1) · [Misc.11.91](https://cudl.lib.cam.ac.uk/view/MS-TS-MISC-00011-00091/1)

## The escape formula on image 2

Line numbers start at the first ink line below the pencilled shelfmark. In K1.123 they start at the top of the left column on image 2. The table records selected legible words. An ellipsis marks omitted or lost writing. [Misc.22.218](https://cudl.lib.cam.ac.uk/view/MS-TS-MISC-00022-00218/2) · [K1.123](https://cudl.lib.cam.ac.uk/view/MS-TS-K-00001-00123/2)

| Strip line | Surviving wording or sense | Correspondence in K1.123 |
|---|---|---|
| 1 | ז זמנין, seven times | Line 2 also directs seven recitations. Its preceding line 1 supplies the danger from robbers. |
| 2 | … ביניכון וביניכון, a repeated “between you” expression | No secure verbal match. |
| 3 | … סבורים שאני …, “think that I …” | No secure verbal match. |
| 4 | … רע ולא יעשו עמי רע, “… evil, and may they do me no harm” | Line 2 mentions an evil ruler. The shared word for evil is insufficient to align the clauses. |
| 5 | תתהפך על נפשם, “may it turn back upon themselves” | No secure verbal match. |
| 6 | … ואמלט אני מהם, “and I shall escape from them” | Lines 3–4 promise deliverance and give an escape plea. The strip already uses the verb here before the names. |
| 7 | …דון אספנאר, the end of one name and a second name | Line 3 has variants of the pair. K21.95f also preserves the pair and supports the conjecture **[הושמג]דון אספנאר**. Only the unbracketed portion survives here. |
| 8 | … אסתירוני ואמלט …, “hide me so I can escape” | Line 4 has the corresponding appeal and escape verb. The additional name אליצפן in the parallel cannot securely be supplied on the strip. |
| 9 | שאני בה אמן אמן …, “… that I am in. Amen, amen …” | No secure verbal match for the ending. |

The strongest correspondence combines the count of recitations with the order of two names and the ensuing plea. This identifies a shared protective formula while preserving the strip's longer intervening clauses. The table of names provides a second spelling witness. [K21.95f, image 2](https://cudl.lib.cam.ac.uk/view/MS-TS-K-00021-00095-F/2)

## Follow-up rounds

**Round 1.** I tested whether a second copy of the seven signs survived in the formulae of K24.23, the cipher-bearing Misc.11.91, the marginal material of Misc.10.60, or either of the two ENA 3211 leaves. For each leaf the search ranked windows on both faces at four rotations and five sign sizes. The uncropped run sometimes selected photographic labels. I repeated it with tighter crops and inspected the winning window on each face. The control recovered the known target line (score 0.573). The ten comparison windows scored 0.479–0.534 and none reproduced all seven signs. The test examines the highest-ranked window per face and has only one positive control. A partial, unusually spaced, or poorly ranked copy could escape detection. [Comparison windows](witness-screen.jpg) · [Search program](witness_screen.py) · [Bohak's inventory](https://www.academia.edu/37186516/)

**Round 2.** I searched 948,549 MiDRASH 0.8 image records for ordered pairs of anchors within 140 intervening Hebrew letters. Removing spaces allows the test to survive inconsistent word separation but also admits accidental matches within words. I reviewed every matching excerpt. [Search program with exact variants](context_search.py) · [MiDRASH release](https://zenodo.org/records/17734473)

| Paired clue | Matching records | Assessment |
|---|---:|---|
| Banishment followed by reeds | 1 | The second match is embedded in זקנים, “elders”. |
| Reeds followed by town | 12 | Includes biblical, legal, and medical passages and accidental matches across word divisions. None supplies the banishment formula. |
| Doing me harm followed by “themselves” | 0 | No candidate for the strip's intervening clause. |
| Escape followed by concealment | 1 | A chain of biblical quotations includes Jeremiah 39:18 and Psalm 64:3. It lacks the strip's distinctive names and wording. |
| Escape followed by the damaged second name | 0 | Includes short and expanded spelling and an OCR-derived variant. |

The catalogue description of T-S AS 147.198 supplies an instructive comparison for the first face. It describes an expulsion involving writing, but specifies gazelle parchment and a tube. The published description supplies no parallel sign string. The target itself did not match the paired-anchor queries, which limits the weight of the negative corpus result. The two rounds produced no additional deciphered letter, defensible translation, or new textual parallel. [Princeton Geniza Project record](https://geniza.princeton.edu/en/documents/21657/)

## The Babel quotation and the angelic petition

On image 1 the horizontal line immediately **above the seven signs** reads approximately **על כן קרא ש[מה בבל]**, “therefore its name was called [Babel].” The bracketed letters are supplied from Genesis 11:9. The initial shin of שמה is visible. The transverse column on the same face gives כי שם בלל, the next part of that verse. This places two pieces of one quotation in different orientations and puts the cipher immediately below its opening. The cut prevents a reconstruction of the original page layout or of the practitioner’s exact instruction. [Photographic details](babel-petition.jpg) · [Genesis 11:9](https://www.sefaria.org/Genesis.11.9)

On image 2, turn the photograph 90° clockwise. In the lines beneath the angel names and the Throne of Glory, the petitioner addresses multiple beings directly. The photograph supports **שתסייעוני** (normalized spelling), “that you help me,” and **בבקשתי**, “in my request,” on successive lines. An intervening damaged form may mean “and answer me.” The two secure words need not be syntactically adjacent. The transcription search independently retrieved this same photograph for כסא הכבוד followed by שתסיעוני. It gives no second witness. Massekhet Hekhalot 6 and the Bedtime Shema have the same four angel names, with Michael and Gabriel first. Neither supplies this petition verbatim. [Cambridge image 2](https://cudl.lib.cam.ac.uk/view/MS-TS-MISC-00022-00218/2) · [Massekhet Hekhalot 6](https://hekhal.org/texts/massekhet-hekhalot-6-targum) · [Bedtime Shema](https://www.sefaria.org/Siddur_Sefard%2C_Bedtime_Shema)

### Tests of the new readings

- The seven sign centres have approximate successive spacings of 41, 56, 40, 44, 60, and 39 pixels in the 886-pixel-wide image. Centre distances depend on glyph width. Neither these distances nor a punctuation mark supports a break after the fourth sign. The last resh survives next to the cut. The rule bounding the adjacent verses passes to the right of the seven signs. On the other face only the first two amens at the end of the horizontal passage can be read with confidence.
- A regular-interval test of the complete consonantal wording in both directions covered 486 seven-letter selections in Genesis 11:9, 468 in Deuteronomy 29:27, and 560 in Exodus 15:16. None yielded the seven signs. This tests the edition's text. [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb) · [Reproduction script](verse_checks.py)
- Of the six possible two-word divisions, only תרהו | נתר has both components as standalone biblical word forms in this scan. They occur separately in Isaiah 44:8 (part of a prohibition against fear) and Proverbs 25:20 (a substance, natron). Neither immediate context appears beside the signs. Searches for the two citations together, natron in a matching banishment recipe, or an Isaiah quotation with the escape plea supplied no corroborating text. The Aramaic dictionary search likewise established no reading of the full phrase. [Isaiah 44:8](https://www.sefaria.org/Isaiah.44.8) · [Proverbs 25:20](https://www.sefaria.org/Proverbs.25.20)
- Reversal, Atbash, and Albam each gave zero whole-word matches and zero complete two-word divisions in the same vocabulary. Alternating positions produced תהנר and רות. Only the latter is attested. Interleaving initials or finals of successive words in the two biblical quotations, varying both starting positions and which verse comes first, produced no match.
- Five tests for another copy of the angelic appeal combined help/request, throne/help, Gabriel/help, four camps/request, and Michael/answer. Only throne/help returned a record out of 948,549, and it was the target. These bounds allow intervening text and selected spelling variants. [Search script](petition_checks.py)
- Following the identification of the penultimate line, five tests checked for a literal seven-letter excerpt of the Babel verse, a second substitution preserving its repeated-letter pattern, a permutation of seven consecutive letters, alternating word initials and finals, or the second letter of each successive word. None produced a Hebrew candidate. In one consonantal wording of Onkelos the string לאפיכלא fits the abstract repetition pattern, running from the end of על through אפי כל into ארעא. Assigning the known signs those values requires a different key and leaves two broken words. The Aramaic version supplies no credible reading. [Onkelos on Genesis 11:9](https://www.sefaria.org/Onkelos_Genesis.11.9) · [Exact inputs and tests](verse_checks.py)
- The final five searches asked whether a Babel quotation occurred within 240 Hebrew letters of banishment, reeds, expulsion from a town, the petition for help, or the escape name. In either word order, the sole hit in 948,549 records was image 1 of Misc.22.218 itself (Babel/banishment). This positive control verifies that the search could recover the known recipe in this orientation. The verse-derivation and parallel-witness rounds yielded no additional decipherment, meeting the stopping condition.

# Three cipher and memory recipes in Fontana’s *Secretum*

Giovanni Fontana’s *Secretum* preserves a worked numerical example and a seven-entry list of metal cues for weekdays. Neither yields a reading of Beinecke MS 408 under the tested assumptions. A third claim, that Fontana describes specific letter shifts, remains unresolved at the manuscript level.

The source is Bibliothèque nationale de France, NAL 635. Folio numbers below refer to the leaves, while the linked viewer images use scan numbers. The readings are from the surviving copy and carry the uncertainties described below. [BnF manuscript](https://gallica.bnf.fr/ark:/12148/btv1b100331057) · [Omont’s cipher alphabet](https://www.persee.fr/renderIllustration/bec_0373-6237_1897_num_58_1_T1_0254_0000_000.png) · [Kranz’s introduction and specimen alphabet](https://media.dav-medien.de/sample/9783515115865_p.pdf)

## 1. Alphabet positions as decimal digits

On **f. 114r**, the framed numbers appear to run **4, 7, 47, 475, 47511**. The adjoining prose is consistent with adding **g**, **e**, and **l** successively after **d**, giving alphabet positions **4, 7, 5, 11**. The later frames enclose each whole number. No internal divider is visible in the last example. With positions 1–23 and no padding, `47511` can be parsed as `4|7|5|11` or `4|7|5|1|1`. The worked example is consistent with remembering a number through letters. The continuation is too faint to settle whether the procedure ever requires unique readback. [BnF, f. 114r detail](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100331057/f123/1140,211,670,878/670,/0/default.jpg)

We tested the stronger hypothesis that each decimal digit appears as one fixed Voynich sign and that written word boundaries remain intact. An exact search allowed any ten signs and maximized the number of complete words composed exclusively of them. This gives an upper bound because the search ignores digit order and permits choosing the inventory after observing the sample. On 18 comparison bifolios, all 80 eligible ZL faces and all 79 IT faces exceeded ten signs under both literal EVA and a grouping that joins common bench forms.

| Transcription | Literal EVA | Grouped signs |
|---|---:|---:|
| ZL3b-n | 5,903 / 13,866 | 6,132 / 13,866 |
| IT2a-n | 5,746 / 13,691 | 5,941 / 13,691 |

The 1–23 model also implies that zero can occur only after 1 or 2 inside a word. We fitted the possible zero sign and its two preceding signs on training bifolios, using the lower of two encoded Latin controls’ zero frequencies as the prevalence floor, then applied the choices to held-out sheets. The best frequent signs failed at **13.36%** of their held occurrences in literal ZL and **17.28%** in grouped ZL. Both encoded Latin controls passed without a violation. Composite digit signs, mixed numerical and alphabetic writing, and sparse numerical labels remain outside the tested model. The worked source example contains no zero, so the zero rule depends on the 1–23 extension. [Coverage by face and cohort](secretum-recipes/coverage.csv) · [Decoding counts](secretum-recipes/number.json) · [Zero checks](secretum-recipes/zero.json)

## 2. Metals as weekday cues

On **f. 138r**, the heading and the repeated Latin *pro* indicate a list of cues for the seven days. The working readings, from Sunday to Saturday, are **gold, silver, iron, quicksilver, tin, copper, and lead**. The internal spelling of the tin term, the copper term, and the end of the lead term need collation. A March-first list for the months precedes this passage. [BnF, f. 138r detail](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100331057/f147/1110,275,690,743/690,/0/default.jpg)

We checked 28 diagram-label groups on Voynich ff. 67–73 in each of three transcriptions. The search allowed the seven expanded Latin metal terms in any positions and required the same one-to-one letter key across them. Each group accommodated **at most one** cue under either segmentation, even with the long quicksilver phrase removed. All 199 within-word shuffles of the cue list equalled or exceeded the observed score in ZL. The result addresses expanded spellings. A picture, abbreviation, or arbitrary codeword would require independent evidence tying a particular label to a day. [Group scores](secretum-recipes/labels.csv) · [Control draws](secretum-recipes/planets.json)

## 3. Letter shifts and vowel replacements

The writing chapter near **ff. 98r–100r** appears to mention vowels. Worked examples on **ff. 100r–v** show repeated *sit* next to assigned signs and drawings. Friedman relates Fontana’s chapters to medieval letter shifts, without specifying an offset or direction from these leaves. The *Rotulus* hypothesis in which the alphabet advances after each letter is a separate modern reconstruction. [BnF, ff. 98v–99r](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100331057/f108/full/1500,/0/default.jpg) · [BnF, ff. 100v–101r](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100331057/f110/full/1500,/0/default.jpg) · [Friedman, pp. 224–228](https://www.persee.fr/doc/scrip_0036-9772_1982_num_36_2_1268)

A fixed one-to-one shift preserves all equalities between positions in a word. Replacing vowels with adjacent consonants can add equalities. We tested all 32 choices of predecessor or successor across the five vowels with *De imitatione Christi* and a Latin Bible as controls. Among four-unit words, units two and four were equal in **1.58%** of grouped ZL and **1.59%** of grouped IT on the comparison sheets, versus **18.52%** and **10.02%** in the controls. None of the tested replacement tables can lower those control rates. The result applies to these source texts, with their spelling and boundaries. It leaves position-dependent encoding and other plaintexts open. [Six position comparisons, controls, and input hashes](secretum-recipes/shift.json)

## Scope of the evidence

The prose tests use the project’s existing physical-bifolio partition, excluding H1 from the primary comparison. The sheets had prior project exposure. The chart study examines previously studied labels, and the transcriptions are alternative readings of the same manuscript. The published scores retain the assumptions and denominators for each test. These results narrow specific mechanisms. Attribution of a composer, script designer, or scribe still requires independent manuscript or documentary evidence. [Voynich transcriptions](https://voynich.nu/transcr.html) · [Bifolio metadata](https://simoneresearch.com/research/voynich/explorer/data/)

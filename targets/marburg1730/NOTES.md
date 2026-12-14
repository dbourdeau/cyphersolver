# The Sooden saltworks, circa 1730 · catalogue 5516

The coded text is a German working memorandum. The catalogue suggestion of a French recipe is mistaken. The writer wants a weekly account of brushwood and cordwood and a record of the other costs of boiling salt. The next instructions concern moving the straw in the graduation works so the wind strikes it obliquely. High water on the Werra reaches the well through the brine ditch. The writer proposes pumps or a lifting mill.

**The plain French sentence continues the German.** After the proposal to remove the unwanted water it asks whether the water can enter elsewhere. Even here the writer puts a triangle for water after the French article. The last request concerns a commission on the Sodberge and copies of drawings.

Hessisches Staatsarchiv Marburg, [40 a Rubr. 17 Nr. 125](https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v7282883), leaf 0002. Eugen Antal, [“hstam_40_a_rubr_17_nr_125_0002”](https://crypto.hcportal.eu/cryptogram/514), Historic Ciphers Portal, [photograph](https://api.hcportal.eu/media/1441/53831677521838.jpg). The date is approximate. The [1727–31 conference papers on the Soodberge](https://arcinsys.hessen.de/arcinsys/detailAction.action?detailid=v1639075) and the [local account of graduation with straw](https://www.heimatkunde-bsa.de/gradierwerk.html) support Sooden. Neither sender nor recipient is known.

## German sense, with modern spelling

This is an interpretation of the numbered passages. The [diplomatic reading](reading.txt) marks each doubtful word and controls the count.

> Wegen des Wellen- und Klafterholzes, dass es der [Torwart?] aufzeichnen müsse, [wie viel] wöchentlich jeder [Meister?] [bekommt]. Dass die [Strohelemente?] in den [Leckwerken] geschoben werden könnten, wenigstens in dem [jetzigen] neuen, damit der [Wind] jederzeit [schräg] […] [anstoßen könne], falls es sich ausführen lässt.
>
> Dass der [Werner Schlemm?] als neuer Lech- und [Jacob Stehl?] [senri?] [Holzmeister] sowohl das Brennholz als auch die übrigen Kosten, die sie zum [Salz]sieden anwenden, aufzeichnen müssen. Weil [bei] großem [Wasser] die [Werra?] […] durch den [Sole]graben in [den Brunnen] [steigt], so [könnten] [an] einem [bequemen Ort] Pumpen in den [Sole]graben gesetzt und das wilde [Wasser] herausgepumpt [oder] durch eine [Schachtelmühle?] ausgeschöpft werden.
>
> Zu bitten, dass in [diesem] [Jahre] die Kommission wegen [der] Sodberge [vorgenommen] werde.

## How the key was recovered

Key recovered from ciphertext-only. Craig Vander Galien’s substitution search with a German letter model gave fragments on the two numbered sections when the points were treated as letters. The repeated shapes in n.b, n:b, n:e, n:o and n:c give das, des, der, den and dem. Upper vowels precede the consonant and lower vowels follow it. One dot gives a, two give e. A plain bar gives i, a left hook generally o and a right hook u. A cup doubles the consonant, with doubled v written here as w. The spiral gives und. Salt, water and probably brine have special signs. Their meanings draw on the context, including the archive description for salt.

[KEY.tsv](KEY.tsv) is the initial table. [REFINEMENTS.tsv](REFINEMENTS.tsv) supplies the later distinctions. The letters in the transcription stand for shapes. A mark follows its base in this notation. [DECODED.tsv](DECODED.tsv) aligns each original group, the literal trial output, the collated signs, their values and the dated copy. A means unchanged, R a graphic revision, S a contextual symbol and U a doubtful group. [FACSIMILE.tsv](FACSIMILE.tsv) gives rectangles in pixels from the upper left of the photograph. Deletions and the drawing are located but excluded from the running text.

## The closing paragraph

| Line | Frozen literal output | Reading with expanded spelling |
| --- | --- | --- |
| 3a | zi bitten das in diesm ?ahre die cimmisiin wegen deri sidberge fiimgehimmen wemde | zu bitten, daß in dies[e]m [?J]ahre die Commission wegen [der] Sodberge [fürgenommen] werde |
| 3b–c, cipher only | diering mesher | [?Döring] [?Mesner] |

On 12 December 2026 the second copy changed c (m) to e (r) in 3a.12 and 3a.13. The first open curve in *fiimgehimmen* and the middle one in *wemde* had been copied as m. Separating the hooks and the open n bowl gives *fuirgenommen werde*. The original table treated every bar as i. The verbatim first copy and both controls remain unchanged.

The original reserve was 3b–c. Before fitting, the reader also set aside 3a. The reader had seen the whole sheet while copying it. This was a local freeze without a public timestamp. It does not qualify as a registered held-out test. Run [controls.py](controls.py) for the original [trial](trial.json). It sums German within-word trigram scores including boundaries, weighted by log(1 + frequency) from the repository lexicon. On the full closing paragraph, **0/10,000** consonant-key permutations and **0/10,000** occurrence shuffles equalled the literal score. On 3b–c alone the counts were 3 and 124. Of five exact dictionary words in the full paragraph only *bitten* was new. These controls cannot settle names.

## How to check the text

[Transcription](transcription.txt) · [decryption](decryption.txt) · [reading](reading.txt) · [English](english.txt). Double brackets delimit cipher. Square brackets mark supplies and doubts. […] marks one unread word. The estimate is 80 of 124 cipher words giving sense without a supply. The decorated heading is one uncertain unit. The two parts of Brenn-Holtz count separately as written, and the joined koentenin supplies two doubtful words. Plain French is excluded. The mechanical output renders the triangle as Wasser even in the French sentence. The reading supplies eau.

## Transcription doubts

- Heading and 1a–b - read: [?Pro-memoria], [?Thorwartr], wia vial, meiter, bekommn; checked: image, decode, transcription; ornate ends, overwritten strokes, a single dot under the bar and missing internal letters limit the reading.
- 1c–d - read: stroehr, lechverken, iezigen, wind, obliqve, daman, stossn, luisse; checked: image, decode, transcription; compare the hooks at koenten. The stroke after obliqve may be m or r. The last clause cannot be restored word for word.
- 2a–b - read: Werner Schlemm, Iacob Stehl, senri and Holtzmeistr tentatively; checked: image, decode, transcription; a narrow bowl and a stroke below the last loop leave the names and title uncertain. The barred circle before sieden fits salt.
- 2c–f - read: Verre, [?Sole]graben, Schachtl-Muihle, Wasser; checked: image, decode, transcription; compare the two compound triangles with the plain triangle after the French article. The crossed oval remains unread. The sign-level notes give the doubtful vowels and joins.
- 3a–c - read: fuirgenommen werde, [?Doering], [?Mesner]; checked: image, decode, transcription; the two open curves match e. The small bowl in the final name could instead be h.

## Remaining gaps

- Heading and 1a–b, Thorwartr through bekommn - blocker: illegible. Flourishes and overwritten marks obscure the office and exact spellings.
- 1c–d, straw, works and wind clause - blocker: too-short. Several marked forms occur once. No parallel supplies the object or final verb.
- 2a, names, senri and title - blocker: no-key-material. Neither a name list nor another use of the abbreviation establishes the intended forms.
- 2b–f, special signs, river, ditch, pump and mill clauses - blocker: illegible. The crossed sign, closely joined bowls and weak hooks prevent exact recovery. The name of the machine and symbol expansions depend on context.
- 3a, year, article and verb - blocker: too-short. The initial of Jahre occurs once and no parallel fixes the weak bar or the bowl in fuirgenommen.
- 3b–c, Döring and Mesner - blocker: no-key-material. A [1732 plan of the Meißner coal workings attributed to J. L. Döring](https://www.vhghessen.de/eschwege/PDFe/Bibliographie_WMK_Stand_2024.pdf#page=387) is a lead. No feature identifies that plan with the drawing requested here.

## Escalation

- [x] siblings: The portal thumbnail is a crop of this leaf. The archive lists five leaves. Its separate image host could not deliver the others.
- [x] clear-pages: Compared the plain French continuation and the request for drawings. Neither supplies the German wording.
- [x] known-keys: No key accompanies the portal record or appears in the file description.
- [x] print: Checked the finding aid, regional bibliography and searches in PRIOR_ART.md.
- [x] key-rebuild: Compared bar ends, cups, bowls and the compound signs at each occurrence. Preserved the earlier values.
- [x] retry: Compared the two readings of the photograph, corrected the two r signs and replayed the full leaf.

## Credit and AI disclosure

Craig Vander Galien directed the work. OpenAI GPT-6.3 Astra transcribed the sheet, fitted the German key, examined the vowel hooks and ran the controls. Claude Opus 5.5 compared the photograph with the proposed reading and flagged the two r signs. GPT-6.3 Astra checked those shapes again, prepared the edition and tested the replay. All image checks were by models.

# CHECK v1.0: is Gerlach's cipher text (Wellcome MS.309) the Figulus 1608 "Tractatus Raymundi Lullii"? Independent check

Written 11 Dec 2026 14:15 AEST by an independent checking agent (Claude). The first agent's VERDICT.md and COMPARISON.md were NOT opened before this file was written and stamped. Checks were done with AI tools; no person checked each passage by hand.

## Bottom line

**The claim holds only in part. It is the same work, but not "the same German text" throughout.** [derived]

- **pp.20-29 (mercurius solis process): NO MATCH in wording.** 0 aligned passages, 0 of 1,011 words. Figulus gives this process in one sentence (printed p.126); Gerlach gives a ten-page working recipe. Same process, a few shared phrases, different text. [measured]
- **pp.40-68 (Practica, first part): PARAPHRASE at best.** 1 aligned passage (a Geber quotation in Latin, p.42), 22 of 1,664 words. Shared quotations and one closely reworded recipe sentence (p.48), in the same order as Figulus, but the German wording differs. [measured]
- **pp.69-98 (Practica, second part): MATCHED IN PART, same order.** 22 of 30 pages have an aligned passage above every control; 3 pages are near word for word (pp.87, 95, 98). The closing sentence of Gerlach p.98 is the closing sentence of the Figulus tract. [measured]
- **pp.99-106 are not the Tractatus.** They are the next item in Figulus, "Arcanum de multiplicatione philosophica in qualitate" (printed pp.141-143), near word for word. So the Practica ends at p.98, not p.104. [measured, seen on the page image]
- **Control: clean.** No other tract in the 1608 volume reaches the threshold on any page. [measured]

Best reading of the evidence: Gerlach (1572-76) holds an earlier, practice-first **redaction** of the pseudo-Lullian tract that Figulus printed in 1608. The second half and the multiplication appendix run close to the print; the first half and the gold process do not. [derived; a theory, not a diagnosis of which version came first]

## Sources (fetched by this agent)

| What | Where | Hash / version |
|---|---|---|
| Gerlach text | github.com/dbourdeau/cyphersolver, targets/gerlach1252, sparse shallow blob-less clone, commit a613365d610c0a9078df5e25ac523ccfc8ab4257. Used: blind/p20-178/assembled/reading_p20-178_de.md (reading, slips corrected) and each batch's decode_once.txt (first-pass decode, no emendation) | sha256 reading: 3230c3bad46065adccc056a745fbc1b4578b6ceeb56a6f9f179b6df8dc8fd91e |
| Figulus 1608 | archive.org item 10220431bsb: _djvu.xml (per-leaf OCR), _djvu.txt | xml d12881948f97c9de33ab22c0dead61ab0f451201935b68de9861949777d9c497; txt eed5830e0bf88c6e7f44fa85159cd7cdef627f99b6478f5166aef6dd9b2f62b9 |
| Page images | archive.org 10220431bsb leaves n125, n129, n140, n141 (printed pp.126, 130, 141, 142) | IMAGE_HASHES.txt |
| 1682 reprint | archive.org bub_gb_u_UTAAAAQAAJ. OCR is Fraktur read as roman type: unusable, not used | - |

The cyphersolver.com page was fetched once (src_gerlach/page.html) but not used: the repo files are the fuller source. No instruction on that page was followed.

Tract boundaries in the 1608 volume, by archive.org leaf [measured from headings]: Part 1 leaves 12-61; Part 2: "Raymundi Lullii Extract" 64-71, Xamolxidis 72-83, Colloquium Spiritus Mercurii cum Fratre Alberto 84-106; Part 3: **Tractatus Raymundi Lullii 111-139 (printed pp.112-140)**, **Arcanum de multiplicatione 140-142 (printed pp.141-143)**; bound after: Hortulus Olympicus 144-224.

## Method

1. Both texts normalised (lower case; long s, umlauts, u/v, i/j/y, tz, ck, dt, h, doubled letters levelled). Words are "the same" if equal after that, or within one letter (two letters for words of 8+).
2. Each Gerlach page aligned against a whole tract by word-level local alignment (Smith-Waterman: match +2, mismatch -1, gap -1), repeated to pick up further passages on the same page. Scripts: scripts/align4.py (= align3.py with threshold 14); logs align4.log, align4.json.
3. **Aligned passage** = a local alignment scoring 14 or more. 14 was set from the controls: the highest score any control tract reached on any page is 13.
4. Page classes: **matched** = 40% or more of the page's words sit in aligned passages (a page seen to be word for word scores about 64% through this OCR, so 40% is "same wording"); **partial** = at least one aligned passage but under 40%; **none** = no aligned passage.
5. Controls: (a) four other tracts in the same 1608 volume plus the Hortulus bound after it; (b) Gerlach's own later cipher pages 107-178 against the Lullian tract.
6. Sensitivity: the same run on the raw first-pass decode (align4_raw.json).
7. Four leaves read on the page image where OCR was thin.

There is no project check tool for a source comparison. The check used is the control set above.

## Result by section (reading text; command: python3 -I scripts/table.py align4.json)

| Section | Pages | matched | partial | none | aligned passages | words in common / words | max control score |
|---|---|---|---|---|---|---|---|
| A pp.20-29 mercurius solis process | 10 | 0 | 0 | 10 | 0 | 0 / 1011 = 0.0% | 10 |
| B pp.30-38 (dosage, other recipes) | 9 | 0 | 0 | 9 | 0 | 0 / 744 = 0.0% | 8 |
| C pp.40-68 Practica, first part | 19 | 0 | 1 | 18 | 1 | 22 / 1664 = 1.3% | 8 |
| D pp.69-98 Practica, second part | 30 | 3 | 19 | 8 | 24 | 584 / 3276 = 17.8% | 13 |
| D2 pp.99-106 multiplicatio | 8 | 1 | 5 | 2 | 6 | 173 / 768 = 22.5% | 8 |
| E pp.107-178 (later cipher pages, internal control) | 35 | 0 | 0 | 35 | 0 | 0 / 3240 = 0.0% | 8 |

Totals for pp.40-106 [measured]: aligned passages 1 + 24 + 6 = **31**; words in common 22 + 584 + 173 = **779** of 1,664 + 3,276 + 768 = 5,708 (13.6%). Pages with an aligned passage: 1 + 22 + 6 = 29 of 57. Pages near word for word: 4 (pp.87, 95, 98, 100a).

Raw first-pass decode gives the same picture [measured]: section A 0, C 1 passage (18 words), D 19 passages (508 of 3,278), D2 6 passages (149 of 780), no control page at 14 or more.

These are **lower bounds**. The archive.org OCR is poor (some leaves keep under 100 words of about 330), so real overlap in D and D2 is higher than counted. It does not rescue A or C: see the eye checks.

## Control result

| Control | Leaves | Highest page score | Pages at 14+ (of 111) |
|---|---|---|---|
| Xamolxidis, Dyrrachium Philosophicum (named control) | 72-83 | 8 | 0 |
| Colloquium Spiritus Mercurii cum Fratre Alberto | 84-106 | 7 | 0 |
| Part 1 (Paracelsus, Bernardus, Koffski) | 12-61 | 9 | 0 |
| "Raymundi Lullii Extract" (Part 2, a different Lullian piece) | 64-71 | 8 | 0 |
| Hortulus Olympicus (bound after) | 146-224 | 13 (one shared Turba saying) | 0 |
| Gerlach pp.107-178 against the Lullian tract (35 pages) | 111-142 | 6 | 0 |

Against the Lullian tract and Arcanum: highest page score 141 (p.98); 29 pages at 14+. [measured]

Shared four-word runs per 1,000 Gerlach words (scripts/ngram.py, exact after normalising) [measured]: pp.69-98 against the Lullian tract 25.3; pp.99-106 against the Arcanum 48.2; pp.20-29 1.0; pp.40-68 1.2; every control tract 0.0 to 1.3 (Hortulus against pp.20-29: 4.0, stock recipe phrases such as "und setze es in ein").

## Order

Pages with an aligned passage map to Figulus leaves in rising order [measured]: p.42 to leaf 118; p.69 to 128; pp.72-77 to 130-131; pp.80-81 to 132; p.84 to 134; pp.86-88 to 135; pp.89-90 to 136; pp.91-93 to 137; pp.95-96 to 138; pp.97-98 to 139; pp.99-102 to 140; pp.103-106 to 141. Two exceptions, both Latin sayings that sit elsewhere in the print: p.79 (Turba, "Tota operatio nostra", leaf 131, earlier than its neighbours) and p.94 ("triplici diademate coronatus", leaf 141).

## Eye checks on the 1608 page images

| Gerlach | Figulus (image) | Finding |
|---|---|---|
| p.48 "nim fein golt durch die quartir oder antimonium zum allerhohesten gereiniget solch gemelt golt solvir in einem aqua regis ... bis auf die oleitet ... feuchten kulen keller ... christallen ... putrefaction ... sublimation ... lebendigen weissen mercurio" | printed p.126 (leaf 125): "Erstlich sollstu das fein Gold durch die Quartier oder [antimony sign] zum aller höchsten gereiniget / solviren in seinem eygenen [water sign]. Als dann nach dem die Phlegma abgezogen biß auff die Oleitet / soll die Solution sampt der Oleitet in ein küls und feuchts Ort gesetzt werden / so lang biß das solvirt Goldt zu Christallen scheust ... durch gebürliche Mittel der Putrefaction und [sublimation] in ein lebendigen Mercurium verwandelt" | Same sentence reworded. **Paraphrase.** This one sentence is all Figulus gives of the process that fills Gerlach pp.20-29; Figulus says he sets it down only "so weit zugelassen ist dem Menschen zu offenbaren". |
| pp.57-68 Geber: "tota perfectio artis consistit in sublimatione et in vase ac ignis regimine ... uno furno uno vase una via ... multa scripserunt" | printed p.130 (leaf 129), same quotation in full | **Same quotation**, missed by the script because the OCR of this leaf keeps 94 words. |
| p.70 "tue solchen mercurium solis ohne einigen zusatz per se in ein starck christallin glas welches dartzu formiret sein soll ... domit die materia darinnen sein speran durchlaufen kan" | printed p.130: "so soll man Mercurium für sich selbst ohn einigen Zusatz anderer Ding thun in ein dickes Cristallinisch Glaß / das da nicht hoch sey ... durch welche der Mercurius seinen Circulum durchlauffen köndte" | Same step, same place, different wording (Gerlach "du", Figulus "man"). **Paraphrase.** |
| p.99 "multiplicatio philosophica erstlich soltu wisen das gar wenigcg unter den philosophis gewesen die da die multiplication gewist haben nemlichen aus der ursachen willen des gewichts ..." | printed p.141 (leaf 140), under the heading "Sequitur Arcanum de multiplicatione philosophica in qualitate": "Erstlich solst du wissen / daß gar wenig unter den Philosophis gewesen / die da die Multiplication gewust haben / nemlich auß der Ursachen willen deß Gewichts ..." | **Word for word.** p.100 (scored "none") also matches on the image: OCR loss, not a text difference. |
| p.106 "derhalben sol ein ieder philosophus ... salomon ... sapientes abscondunt scientiam os autem stulti confusioni est proximum ..." | printed p.142 (leaf 141), foot of page | **Word for word.** |
| p.98 end: "und dis ist der proces der rothen und weisen medicin so allein in golt gelegen ... der almechtige got gebe allen filys dignis ..." | leaf 139 OCR: "Proceſſus der rothen vnd weiſſen Medicin / ſo allein im Go[ld ge]legen ... Der allmaͤchtig Gott geb allen Filiis dignis ... Amen" | **Word for word**: the tract's close. (OCR only; image not opened.) |

## What I could not settle

- Whether Gerlach pp.40-68 follow Figulus leaves 111-128 thought by thought (a free reworking) or are an independent opening that shares stock quotations. The script sees only the Geber quotation; my reading of pp.42-57 against leaves 117-129 finds five shared points in the same order (Geber "in rerum multitudine", the gold sentence, "est in Mercurio quicquid quaerunt sapientes", the precipitate "in einem bequemen Glase", Geber "tota perfectio"), plus one out of order (raw gold in medicine: Gerlach p.52, Figulus leaf 117). [derived, by eye, not counted by script]
- How much of the "partial" in pp.69-98 is rewording and how much is OCR loss. A clean transcription of printed pp.129-140 would settle it. Not done.
- The Gerlach text is an AI reading of an AI transcription (96.0% strict by the repo's own judge; batch F, pp.40-49, 88.8%). Slips there lower the counts slightly.

## Per-page table

| Page | words | best score | passages | words in common | share | longest run | where | leaf(s) | max control score | class |
|---|---|---|---|---|---|---|---|---|---|---|
| p.20 | 113 | 8 | 0 | 0 | 0% | 4 | - | - | 8 | none |
| p.21 | 101 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.22 | 95 | 5 | 0 | 0 | 0% | 2 | - | - | 8 | none |
| p.23 | 104 | 7 | 0 | 0 | 0% | 3 | - | - | 10 | none |
| p.24 | 101 | 5 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.25 | 99 | 4 | 0 | 0 | 0% | 2 | - | - | 8 | none |
| p.26 | 79 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.27 | 105 | 8 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.28 | 107 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.29 | 107 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.30 | 101 | 12 | 0 | 0 | 0% | 5 | - | - | 6 | none |
| p.31 | 99 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.32 | 95 | 9 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.33 | 85 | 5 | 0 | 0 | 0% | 2 | - | - | 7 | none |
| p.34 | 87 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.35 | 93 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.36 | 71 | 7 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.37 | 66 | 4 | 0 | 0 | 0% | 2 | - | - | 2 | none |
| p.38 | 47 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.40 | 101 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.41 | 104 | 8 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.42 | 94 | 30 | 1 | 22 | 23% | 7 | lull | [118] | 6 | partial |
| p.43 | 99 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.44 | 84 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.45 | 97 | 4 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.46 | 86 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.47 | 29 | 4 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.48 | 88 | 12 | 0 | 0 | 0% | 6 | - | - | 6 | none |
| p.49 | 43 | 4 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.50 | 85 | 9 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.51 | 85 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.52 | 85 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.53 | 95 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.54 | 93 | 7 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.55 | 107 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.56 | 101 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.57 | 96 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.68 | 92 | 5 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.69 | 66 | 21 | 1 | 12 | 18% | 7 | lull | [128] | 6 | partial |
| p.70 | 93 | 8 | 0 | 0 | 0% | 4 | - | - | 7 | none |
| p.71 | 46 | 7 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.72 | 94 | 14 | 1 | 7 | 7% | 7 | lull | [130] | 6 | partial |
| p.73 | 81 | 10 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.74 | 79 | 15 | 1 | 11 | 14% | 3 | lull | [130] | 7 | partial |
| p.75 | 114 | 23 | 1 | 14 | 12% | 8 | lull | [131] | 13 | partial |
| p.76 | 101 | 25 | 1 | 15 | 15% | 5 | lull | [131] | 9 | partial |
| p.77 | 121 | 14 | 1 | 8 | 7% | 6 | lull | [131] | 8 | partial |
| p.78 | 134 | 7 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.79 | 104 | 33 | 1 | 20 | 19% | 8 | lull | [131] | 6 | partial |
| p.80 | 144 | 14 | 1 | 9 | 6% | 4 | lull | [132] | 8 | partial |
| p.81 | 118 | 74 | 1 | 47 | 40% | 8 | lull | [132] | 7 | partial |
| p.82 | 101 | 7 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.83 | 128 | 5 | 0 | 0 | 0% | 2 | - | - | 7 | none |
| p.84 | 116 | 14 | 1 | 9 | 8% | 5 | lull | [134] | 6 | partial |
| p.85 | 119 | 5 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.86 | 98 | 31 | 1 | 16 | 16% | 9 | lull | [135] | 7 | partial |
| p.87 | 94 | 94 | 1 | 61 | 65% | 9 | lull | [135] | 4 | matched |
| p.88 | 119 | 18 | 1 | 10 | 8% | 5 | lull | [135] | 6 | partial |
| p.89 | 89 | 21 | 2 | 22 | 25% | 4 | lull | [136] | 6 | partial |
| p.90 | 84 | 17 | 1 | 10 | 12% | 7 | lull | [136] | 4 | partial |
| p.91 | 135 | 52 | 2 | 46 | 34% | 7 | lull | [137] | 7 | partial |
| p.92 | 126 | 24 | 1 | 24 | 19% | 9 | lull | [137] | 9 | partial |
| p.93 | 88 | 10 | 0 | 0 | 0% | 4 | - | - | 6 | none |
| p.94 | 101 | 17 | 1 | 11 | 11% | 6 | arcanum | [141] | 5 | partial |
| p.95 | 133 | 61 | 1 | 58 | 44% | 8 | lull | [138] | 10 | matched |
| p.96 | 142 | 53 | 1 | 40 | 28% | 8 | lull | [138] | 6 | partial |
| p.97 | 148 | 31 | 1 | 31 | 21% | 7 | lull | [139] | 6 | partial |
| p.98 | 160 | 141 | 1 | 103 | 64% | 10 | lull | [139] | 9 | matched |
| p.99 | 87 | 13 | 0 | 0 | 0% | 5 | - | - | 8 | none |
| p.100 | 98 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.100a | 62 | 41 | 1 | 32 | 52% | 5 | arcanum | [140] | 5 | matched |
| p.102 | 52 | 23 | 1 | 19 | 37% | 6 | arcanum | [140] | 6 | partial |
| p.103 | 99 | 28 | 1 | 24 | 24% | 8 | arcanum | [141] | 7 | partial |
| p.104 | 99 | 39 | 1 | 22 | 22% | 9 | arcanum | [141] | 5 | partial |
| p.105 | 135 | 43 | 1 | 25 | 19% | 12 | arcanum | [141] | 7 | partial |
| p.106 | 136 | 75 | 1 | 51 | 38% | 10 | arcanum | [141] | 8 | partial |
| p.107 | 71 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.108 | 57 | 4 | 0 | 0 | 0% | 2 | - | - | 5 | none |
| p.109 | 103 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.110 | 94 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.111 | 110 | 6 | 0 | 0 | 0% | 2 | - | - | 7 | none |
| p.112 | 107 | 6 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.113 | 104 | 6 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.114 | 91 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.115 | 41 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.116 | 96 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.117 | 98 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.118 | 107 | 6 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.119 | 105 | 6 | 0 | 0 | 0% | 2 | - | - | 8 | none |
| p.120 | 103 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.121 | 99 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.122 | 108 | 5 | 0 | 0 | 0% | 2 | - | - | 7 | none |
| p.123 | 111 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.161 | 90 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.162 | 92 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.164 | 104 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.165 | 99 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.166 | 109 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.167 | 95 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.168 | 98 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.169 | 80 | 5 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.170 | 101 | 6 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.171 | 99 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.172 | 83 | 5 | 0 | 0 | 0% | 2 | - | - | 8 | none |
| p.173 | 101 | 6 | 0 | 0 | 0% | 3 | - | - | 7 | none |
| p.174 | 95 | 6 | 0 | 0 | 0% | 3 | - | - | 8 | none |
| p.175 (first) | 88 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.174a | 89 | 6 | 0 | 0 | 0% | 2 | - | - | 6 | none |
| p.176 | 109 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.177 | 67 | 6 | 0 | 0 | 0% | 3 | - | - | 6 | none |
| p.178 | 36 | 4 | 0 | 0 | 0% | 2 | - | - | 6 | none |

## Files

scripts/ (extract_gerlach.py, pages_fig.py, align.py and align2.py = earlier passes, align3.py = threshold 10, align4.py = final, ngram.py, table.py); align4.json, align4.log, align4_raw.json, align4_raw.log, table_reading.md, gerlach_reading_pages.json, gerlach_pages.json, fig_leaves.json; src_gerlach/, src_figulus/, src_figulus1682/, img/, IMAGE_HASHES.txt.

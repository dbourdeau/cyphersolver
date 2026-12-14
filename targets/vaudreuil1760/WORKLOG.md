# WORKLOG vaudreuil1760 (catalogue 1391)

5 Nov 2026. One line per step, failures included.

- Read the catalogue entry (1391) and the vetting record: title only, not on DECODE, key lead = ANOM COL C11E 10 ff.285-290v (nouvelle-france.org 15213).
- Prior art: web search (FR/EN) on the letter, Vaudreuil/Berryer 13 Aug 1760, Giraudais/Machault/Danjac/Restigouche: no decipherment found; only the Battle of Restigouche (8 Jul 1760) and the capitulation. NY Colonial Documents vol. 10 does not print this letter (vetting, 3 Nov).
- Images: LAC `central.bac-lac.gc.ca/.item?id=e000875753..58&op=img&app=nf` fetched with `curl -L` (the image server answers 307 -> 200; it was a 503 on 28 Oct). 6 images, 1125 px wide, fixed resolution (no larger variant).
- Fetched the 10 images of the key volume leaf C11E 10 (e001295267-76). Contents: two printed-style hand-ruled tables of Vaudreuil, 1757 ("Nouveau chiffre" with the Marshal ... / "Chiffre avec M. de Vaudreuil") and the 1758 Montcalm one; each as an alphabetical table plus a numerical table of 700 entries.
- Hypothesis 1: numerical table on sheet e001295272 (top of volume order). Looked up 235/661/642/653/674/471/309/51/107/163: nonsense ("question", "usage", "celle"). Rejected.
- Hypothesis 2: numerical table on sheet e001295274. Same lookup: 642 = de, 163 = a, 144 = pour, 430 = les, 673 = la, 594 = ce, 547 = que. Function words in the right places. Accepted.
- Transcribed all 700 entries of sheet 274 from 16 enlarged cell montages (`tools/cellblock.py`) into `key/t274_part1-9.txt`; merged to `key/key274.json` (700/700 present). Uncertain readings carry `?`.
- Transcribed the letter, 5 spreads + f.147r, from enlarged half-spread crops into `transcription.txt` (2398 groups seen, 35 clear words; the last group of every left-hand line is cut by the binding).
- First decode with the key as read: reads as French at once (names: Amherst, Murray, Bigot, Lévis, Ristigouche). The code is a syllabary-nomenclator: whole words, syllables and single letters; names and titles in clear.
- Context corrections of key cells (documented with the reason in `key/overrides.json`): 309 se (il seroit, passe), 674 re, 653 ra, 535 di, 147 nos, 194 roit, 661 i, 107 te, 548 ci, 568 fe, 469 fo, 533 con, 192 rend, 467 ti, 146 cu, 635 h, 323 ju, 53 cour, 335 go, 260 g, 622 situation, 14 ordon, 644 so, 240 hi, 417 ha, 603 rang, 614 fa, 161 i, 243 it, 139 diver, 428 don. Typical errors in my reading of the table: long s read as f/d, l/t, c/e, b/h.
- Re-checked one group on the image (f.151r line 4: 383, not 389): kept as written; the phrase still reads ("nous ne so-bi-me-s" for "nous ne sommes").
- Integrated the small groups written above the lines (518, 594 322, 246, 672 and the interlinear line on f.150v) as tokens: they complete "articles", "douceur", "leur font", "indigence".
- Wrote the reading (`reading.md`), listed the legible groups I cannot read (`gaps.json`), measured with `tools/stats.py`: 92.4% of all groups read, 96.7% of the groups complete on the image; 3.2% legible but unread, 4.5% lost in the gutter.
- Not done yet: control (enciphering a French text of the same length with this table and decoding it adds nothing here because the key is known and not recovered; not run); clear copy (ANOM F3 16, LAC C11A transcript reels) not consulted; second sheet pair of C11E 10 (the 1758 Montcalm table) not compared with this letter.
- Second pass (5 Nov): re-read the doubtful passages on enlarged image crops. Resolved: "devons" (f.147r-v), "lorsque", "se sera [dé]cidé", cell 526 = poste (not perte), "coûteroit" (lost 'co'), "lac Ontario", "le moindre doute" (255 mo, misread as 235), "quarante mille", "qu'elle ne veut point", dittography "le se le", "m'assurer". Cells corrected: 526, 255 on f.151v line 6.
- Opened the neighbouring records of C11A 105 on nouvelle-france.org (ids 27658-27670): clear letters of 7 Aug (ff.139-146) and 13 Aug (ff.153-154). They confirm the cast (Machault, Bienfaisant, Marquis de Malauze; d'Angeac; La Giraudais; Villemont; l'Extravagante) but do not repeat this letter.
- Restored 25 gutter-cut groups from their visible first digit(s) and the sense (restored.json); 36 groups with three visible digits counted read. Measured: 95.3% as written, 96.3% with the restored ones; 42 legible groups unread in 16 places; 47 lost in the gutter.
- Wrote reading_en.md (working translation). No outside reader review of the reading yet.
- Siblings (5 Nov): fetched the four cipher letters (cat. 1388 12 images, 1389 5, 1390 2, 1392 3; the LAC server drops about half the requests, retry with the id list stripped of CR). Transcribed 1390 whole (354 groups) and decoded it with the 1757 table plus overrides: reads as French in full (freight of the ships, convoy). Same table therefore serves April 1759.
- 1389: transcribed f.68v-69v only (about 100 groups): "j'ai l'honneur de vous envoyer ci-joint copie de la lettre que M. le marquis de Montcalm m'écrivit le [?] février dernier ..." reads. 1388: one page checked, same groups.
- 1392 (Trémais): decoded line did not read (440 241 219 227 108 ...), numbers are in another code with clear French between them. Table ruled out for it.
- New cell: 452 = fret. 323, 613 stay doubtful. No new reading found for the 16 unread places of 1391 from the siblings.
- Finished the siblings (5 Nov): transcribed cat. 1389 whole (1225 groups, f.68r-72r) and cat. 1388 whole (3637 groups, f.54r-66r; 13 images, the 13th is not in the record's list: e000874967). All decode with the 1757 table plus overrides as French; no group falls outside the 700-entry table. Doubtful cells hit most: 301 (13), 133 (6), 613 (5), 656 (4, table cell illegible), settled with context: 301 trou, 133 oit, 367 crai, 195 vrai, 613 cas; 656 stays open.
- Decodes saved in sibs/1388_decode.txt, 1389_decode.txt, 1390_decode.txt. They are mechanical decodes with the syllabic spelling left as is; not reader-reviewed.
- 1391 coverage unchanged (95.3% / 96.3%): the 16 unread places of 1391 did not become readable from the siblings; 613 now reads "cas" at f.147v.9.
- Third pass (5 Nov, Claude Sonnet 5.5): f.150v line 11 re-looked at on the crop. The small interlinear line (12 groups) has a caret between 642 and 51; it is inserted after "de": "ces derniers [se] lassent de notre extrême indigence; il ne faut rien moins que mes soins". The transcription had a second 51 there that the image does not show: removed. 7 groups read.
- f.148v.17-19: "qui~ | z e diver s" = "qui[n]ze diverses" (the lost last group of the line is n); "de je~ | i s bou r g on" = "[Lou]isbourg, on": 8 groups read. f.147v.22: "ai | ne" = "aie [don]né à cette occasion": 1 group read.
- Alphabetical sheet e001295269 (rotated 90 degrees, enlarged 5x): confirms moyen 473, ton 152, bateau 671, la 673, le 341, mo 255, te 107. Cell 2 on the numerical sheet reads "campagne" (not compagnie; compagnie = 102): override added. No gap closes from it: 148r.13-14 reads "fin i ra bateau campagne" (still no sentence), 149v.17-18 "ceux un ton", 150v.24 "de moyen" stay open.
- Measured with tools/stats.py: 2328 of 2424 (96.0%) as written, 97.1% with the 25 restored groups; 24 legible unread in 9 places; 47 gutter-lost. Read bar met.
- Reader pass: read reading.md as French sentences against reading_en.md (Claude Sonnet 5.5, 5 Nov): every paragraph builds sentences; holes are scattered (about one in 4-5 lines), none leaves a sentence unreadable.
- 5 Nov (cat. 1388 reader review): cells settled from the sibling: 656 = q, 505 = am, 9 = possession, 289 = os (added to key/overrides.json, copied to 1388-1390). The hand's 5 is taken for 3 in the transcriptions (301 trou is 501 ois where the sense is -ois; 21 groups corrected in 1388, 4 in 1389, 1 in 1390): not yet checked line by line on this letter.

- 10 Dec 2026 (minimumnz, OpenAI Codex): Rechecked Dudout’s *autre* on both manuscript tables, replayed all ten uses of 139 and joined *con | nu e* across 68v–69r. Matched the two-column enclosure in the Lévis fonds. Kept 478 in *répo[n]ses* supplied and recounted the marked April reading. Independent image-only checks on the codebook and manuscript.
- 10 Dec 2026, Canadian transcripts: C-2401 images 1394–1397 and C-2402 images 618–626 checked at the expected positions. Both runs pass over the target cipher dispatches. The interlined 8 May dispatch verifies the Bigot opening and records 50 beside *augmentera*, where the table would require 504. All three target uses of 50 fit *flotte*. Added credit for the earlier Casgrain link. No target groups restored.

- 10 Dec 2026 — Checked Dudout’s readings at ff.60v, 63v and 66r against the manuscript and both key tables. Adopted 509 and 586 in the transcription and restored 161 = obstacle in the shared key. The August occurrence in séduisantes remains conjectural. Regenerated the April 8 numeric export from the accepted transcription.

- 11 Dec 2026 — Compared all four instances of 65 235 431, checked both faces of ff.147v–148r and revisited Dudout’s proposals. Restored pressans, finira and campagne, and identified the dispatches referred to by les premières. Kept the determiner and the disputed gutter readings bracketed. Eight previously excluded complete groups now give sense.

- 11 Dec 2026 — Rechecked ff.149v–150v in the August manuscript. Proposed [tour]ner and [pre]noient at the two clipped river-detachment groups. The indentation before la plus petite des armées changes which army Vaudreuil compares with his own. The surviving ba-t-ta-n-s supports [com]battans. Marked two more visible groups of uncertain sense and credited the earlier partial readings in NOTES.

- 11 Dec 2026 — Compared ff.148r–v with the Lévis campaign account, printed pp. 249–251. It corroborates Dumas and the Louisbourg reinforcements, gives a different ship count and places the proposed obstruction at Lake Saint-Pierre. Kept St François as written, marked the referent of alliées and the p of Cap-Rouge uncertain, and confirmed all three digits of 159 at f.148v.20. The first cargo remains open. Reconciled five earlier accepted digit corrections with the August numeric export.

- 11 Dec 2026 — Confirmed Dudout’s August appeal against the April cipher and the interlined May copy. Recovered the two words omitted in the April French and confirmed 19 against the alphabetical D column. Identified the two June circulars. The August group count gains three, with 18 complete groups still open.

- 11 Dec 2026 — Two separate readings of 498 at f.151v.21, including a blind eight-group plate, identify the colony as the subject of the closing conditional. The April 8 verb and the April 10 phrase confirm the proposed restorations [su] and [la]. Only the initial 5 survives before moy at the next folio break. August now has 1,364 read words and 96 holes.

- 11 Dec 2026 — The April cipher confirms the idiom n’en ont point du tout and the spelling of triste. The August figures preserve 284 where tout would require 224. Fusil and the full powder figure remain uncertain. Marked the supplied letters in intérieur, ferai and suggérer.

- 11 Dec 2026 — Reconciled the Champlain and Ontario passage with the two separate letters of 7 August, Pouchot’s report of the Iroquoise grounding and Amherst’s dispatch. Corrected the summary of the fleets and supplies, kept the comparison after à beaucoup près open, and marked three missing word parts or groups in the French.

## 12 December 2026 · minimumnz with OpenAI Codex, issue #1991
- Checked f.148r.13 against nearby 673 and 171 on the right of e000875754. Retain 671.
- Enumerated one-digit alternatives and the four-letter concordance with tools/campagne.py. No other complete 671.
- Checked Vaudreuil to Lévis, letters CX and XXIV. The May parallel supports la, while sa remains possible. No reading or count change.
- 12 December 2026, minimumnz with OpenAI Codex. Compared f.147v.4 and 14 with f.75v.18–19 on the LAC scans. Verified the written 661 and the two 561 sequences.
- 12 December 2026. Listed all six navires contexts with tools/campagne.py --navires. Added conjectural ces in the reading and these in the translation. The gap remains counted.
- 12 December 2026. Compared August f.147v.9 with the April photographs for restera-t-il, à l'épreuve and pourra tenir.
- 12 December 2026. Enumerated spellings after 51 with tools/pourra.py. Proposed an inverted question, retaining all gap markers in gaps.json.
- 12 December 2026. Checked the modal construction in the printed May 5 letter to Lévis, p. 171.
- 12 December 2026. Compared 665 and 565 in the photographs. Checked the two-group spellings and listed the contexts with tools/iles.py.
- 12 December 2026. Compared Vaudreuil to Lévis, 17 August, p. 207 and Relations et journaux, p. 250. Proposed [?îles], retaining the manuscript lake name.
- 12 December 2026. Separated totals with and without restorations in tools/stats.py and reran the word measure.
- 12 December 2026. Checked 141 and 441 across four letters, corrected the April folio reference and compared Vaudreuil to Lévis, CXV, p. 186.
- 12 December 2026. Compared all seven complete 642 … 55 sequences and checked both occurrences followed by elle on f.150v. Kept [?la].
- 13 December 2026, minimumnz with OpenAI Codex. Verified Dudout’s April Québec reading on ff.60v–61r and incorporated seven of his key values across four letters. Updated the three April decodes, French and English for Québec and the word measure.
- 13 December 2026. Compared son zèle at f.70r with f.147v and enumerated the exact spellings using tools/zele.py. Retained the August gaps.
- 13 December 2026. Tested two-sided group matches across letters with tools/cross_letters.py. Four existing supplements have five matching neighbors. Fourteen intact controls give a wrong unique answer at that width. Kept the readings and counts unchanged.

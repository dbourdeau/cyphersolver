# Gloss (RA Allm. Fredskongresser vol 31, pp.69-76) vs Cyphersolver #453 reading (bonde1676 memorial 6/16 Oct 1676): judged disagreements, v1.0, 10 Dec 2026
Inputs: frozen gloss transcription GLOSS_TX_v1_0.txt md5 7c131340c2879f3bd0856724c5aa0757 (frozen 12:50:20Z, Sectigo 12:50:20 GMT); #453 reading readings/memorial_1676-10-06.md md5 255ae6e411e2384238922f4da33221df; KEY v3 key.tsv (bundle). Machine alignment: COMPARE_GLOBAL_v1_0.tsv (scripts/compare_gloss_global.py). Judgements below are one reader's (AI), made after the freeze, using the figures and key tiers; crops z*.jpg (250 dpi) for the doubtful gloss words.

## Headline [measured]
- Gloss words aligned: 926 against 930 #453 cipher-reading words.
- agree 856 + spelling-only 21 = 877 of 926 = 94.71% (877/926 = 0.94708). differ 45, gloss-only 4, #453-only 5.
- Upstream cipher words with no gloss word aligned: 5 of 930 (one 'en', one 'sans', one 's', two 'd'').
- After sorting the 45+4+5 machine differences (below): **no substantive disagreement in sense**. The residue is (A) word division/apostrophes, (B) my own gloss misreadings, (C) 9 one-word variants where the gloss and #453 differ; in 7 of these the figures (with key letters of gloss tier A) support #453; 2 undecided.
- The gloss gives the meaning of three word codes left unread in #453: **463 = reputation**, **267 = alliance**, **324 = discours**; confirms **314 = Danemarc**; and writes nothing for 173, 175, 176, 178, 240, 245 (consistent with nulls).

## Per vol 31 page (gloss words; agree / spelling / differ / gloss-only / #453-only)
69: 49/0/3/0/0 | 70L: 106/4/4/1/0 | 70R: 109/3/2/2/2 | 71: 96/0/6/0/0 | 72: 99/5/3/0/1 | 73L: 80/3/7/0/1 | 73R: 58/0/1/0/0 | 74: 70/0/9/0/0 | 75: 87/2/8/0/1 | 76L: 73/3/2/1/0 | 76R: 29/1/0/0/0 [measured; from COMPARE_GLOBAL tally]

## (A) Not disagreements: word division, apostrophe, hyphenation over a line end
d'/de (70L/C6, C17); long temps/longtemps; mainte-nent/maintenan[t]; tres humblement; se-courir; n'y/ny; conside-rable; qu'elle/que[l]e; en suivroit/ensuivroit; de trompes faisse/detrompés f[a]sse; qu'il [e]pust (struck) / qui le pust.

## (B) My gloss misreadings (gloss in fact agrees with #453; first pass kept as frozen, listed here)
- 69/C9 'dans ces couples' = 'd'un coup les' (figures decode 'duncouples').
- 70R/C18 'craister' = 'traitter'.  73L/C12 'seurent' = 'seur est' (crop z73_seur).  74/C17 'de ses places besoin' = 'des places. Le soin'.
- 74/C20 'de ses neroité' = 'de [sa] generosité'.  76L/C12 'suffigra' = 'suffire a'.  71/C12 'pourquoy' = 'pour quy' (crop z71_pourq; #453 'pour qui').
- 75/C8-9 'ay esprou-vé' = 'aye procu-ré' (figures 148.129.79 119.121.58.49.69.150? = a ? e p r o c u r e; 'esprouvé' does not fit the figure count).
- 76L/C4 'Mais comme ny leur bien, ny le revenu' is the gloss over 138.47.64..., not clear text (#453 has it in cipher: agrees).

## (C) One-word variants, gloss vs #453 (which side is likelier right)
| vol31 line | gloss | #453 | figures (vol31 = upstream) and key v3 tier | likelier |
|---|---|---|---|---|
| 70L/C11 | le destruction | la de[st]ruction | 90 27 = l(F) a(A) | #453 |
| 70L/C12 | les Estats | de ses e[stats] | 142 107 | 73 23 122 = d e | s(A) e(A) s(F) | #453 (gloss slip or my misreading 'ses') |
| 70L/C17 | affermer | [af]fermir | ending figures give -ir in the v3 decode ('fermir') | #453 |
| 71/C15 | ces armes | ses armes | 73 79 164 = s(A) e(A) s(F) | #453 |
| 71/C24 | a discretion a grandeur | à la grandeur | upstream 137 107 47 30 27 = ...n e a l a; vol31 shows '330' where upstream has '30' (my reading of the line start; doubtful) | #453 by figures; the gloss wording is unexplained |
| 73L/C7 | des precautions | ses precautions | 101 23 122 = s(F) e(A) s(F) | undecided (101 is a context value) |
| 73L/C16 | se (written over another letter) preparer | le preparer | 144 = l (tier P, post-hoc) | undecided; worth a look: the gloss is corrected at this word |
| 73R/C1 | les plenipotentiaires | ses plenipotentiaires | 122 107 101 = s(F) e(P) s(F) | #453 by key; gloss 'les' would mean 122 = l, which the gloss contradicts elsewhere ('armes' ...51.122) |
| 76L/C1 | malheureux | m[a]lheureuse | ending figures decode -euse | #453 (gloss writer used the masculine) |
Gloss-only words: 'reputation' (= code 463), 'alliance' (= 267), 'discours' (= 324), 'subside' (76L/C10, struck through in the gloss).

## Caveats
- One reader; gloss transcribed from 150 dpi renders with anchors only (first and last figures) from 70R on; full figures were not compared line by line, so a copy difference in the figures (vol 31 vs R0003797) is only spotted where the gloss and #453 disagree (71/C24 is the one candidate).
- The gloss and #453 are not independent of the key in the same way: #453 used KEY v3 built from the 1675 gloss of R0003797 102R plus context; the vol 31 gloss is a contemporary decipherment with the original key. Agreement is strong evidence that #453's reading is right; it is also evidence that a contemporary decipherment of this memorial exists, so #453's priority wording must change.

# Book of Fermoy, p. 55: four lines of mixed vowel ciphers, 1457

Status: read in part (13 of 17 words; every gap is under a stain)

Dublin, Royal Irish Academy, MS 23 E 29 (the Book of Fermoy), p. 55, column 2, last four lines. They follow directly on the
plain colophon of the Life of St George, dated 22 November 1457, a prayer from Uilliam Ó hÍceadha for David son of Muiris son
of Seán de Róitsi (Roche). The last third of each line is under a dark stain. Work of 30 December 2026. Whether the
colophon and the four lines are in one hand was not established. A small tick over the last d of *dunad* and a dot between m and c in
line 4 are left out of `cipher.txt`; neither changes the reading.

## Result

The four lines are the old quatrain on the girdle of St Mobí, with the name of its traditional speaker, Colum Cille.

```
Cris Mabi nirbo [simne]          Mobí's girdle was not [rushes]
for lo niro oslaiged fri sa[ith]  round lo(?); it was not opened for [satiety];
nir dunad im g[..]                it was not closed round [a lie].
Colum Cille f[..]                 Colum Cille [...]
```

[ ] = not read from the manuscript but supplied from print; [..] = lost. Read 13 of 17 words (76.5%): the count takes one
word for each line end where something is lost, which is the least it can be.

## The key

Consonants stand for themselves. Only the vowels are disguised, in four ways used side by side:

| Way | Signs here | Source |
|---|---|---|
| consonant ogham | bh = a | printed: Vallancey, *Grammar of the Iberno-Celtic, or Irish Language* (2nd edition, Dublin, 1782; the first edition of 1773 was not opened), chapter on the ogham, table "Ogham-consoine": a bh, e sc, i ng, o dl, u st or ft (the OCR is unclear in e and u; neither is used here) |
| coll ogham (counted c's) | cccc = e, ccccc = i | printed: same chapter, "Ogham-coll": a c, o cc, u ccc, e cccc, i ccccc |
| next letter of the alphabet | k = i, p = o | a common medieval device; taken as a hypothesis, confirmed by the words |
| figures | 2 = o, 3 = u | inferred here from the coll order a, o, u, e, i (second and third); confirmed by *Colum* and *dunad* |

Two small letters above the line are ordinary scribal abbreviations: d above g (*oslaig-ed*) and i above f (*fri*).
f, b and c also stand for themselves (*for, fri; Mabi, nirbo; Colum, Cille*). Files: `cipher.txt`, `key.tsv`, `decode.py`,
`decryption.txt` (unedited output), `reading.md`, `translation.md`.

## Confidence by word

| Word | Signs | Grade | Remark |
|---|---|---|---|
| Cris | C r k s | C | |
| Mabi | m bh b ccccc | C | print *Mobi, Mobhi*; the manuscript has the sign for a |
| nirbo | n k r b 2 | C | print *nipdar*; the 2 is at the edge of the stain |
| [simne] | lost | I | supplied from the Book of Lismore; a trace after the 2 cannot be read |
| for lo | f p r / l p | C | print *imm lo, im lua* |
| niro | n k r with 2 above | C | the raised 2 taken as o; the Liber Hymnorum has *ni ro oslaicced* |
| oslaiged | p s l bh k g with d above | C | the raised d is seen in the stain's edge |
| fri | f with i above | C | print *re, ria* |
| sa[ith] | s bh, then a dark round stroke | M | *ith* supplied |
| nir dunad | n k r / d 3 n bh d | C | the Liber Hymnorum has *ni ro dunad*; the later copies *nir hiadhadh* |
| im | ccccc m | C | |
| g[..] | g, then a tall letter like l | M | print *go, gho, gua* "a lie"; the l does not fit any of them unless it belongs to dl = o, which cannot be decided |
| Colum | c 2 l 3 m | C | |
| Cille | c, ccccc, l l, cccc | C | one plain c, a small gap, five c's |
| f[..] | f, then a trace | M | *fecit*? *fri*? Not decided |

## The printed quatrain

- Liber Hymnorum, Trinity College copy, preface to *Noli Pater* (Bernard and Atkinson, 1898, vol. I): *Cris Mobí / ni ro iadad im lua / sech
  ni ro oslaicced ria sáith / ni ro dunad im gua.*
- Book of Lismore (Stokes, *Lives of Saints from the Book of Lismore*, 1890, p. 26, lines 887-890): *Cris Mobhi / nipdar simne imm lo / nír' hosgl[-]
  um shaith / nír' hiadhadh im ghó.* Introduced by "Is ann adubhuirt Colum".
- O'Donnell, *Betha Colaim Chille* (1532; O'Kelleher and Schoepperle, 1918, p. 66): *Cris Mobi, / nibdar sibne am lo, / nir hosluigedh re saith, / nir
  hiadadh im go.*
- *Martyrology of Donegal* (Todd and Reeves, 1864), 12 October, with a translation. Todd, who described these four lines in 1868 without reading
  them, had thus co-edited the quatrain four years before.

All four were read in the archive.org text files, whose OCR is imperfect; quote from the printed page before publishing.
Stokes translates the Lismore lines "Mobi's girdle, / Rushes were not round hair, / It never was opened round a surfeit, / It never was closed round falsehood." *Lo* / *lua* is
uncertain: the Liber Hymnorum editors leave it untranslated.

The Fermoy text agrees fully with none: *nirbo* stands near Lismore, *niro oslaiged* and *dunad* near the Liber Hymnorum.

## Prior art

- Todd, *Descriptive Catalogue ... Book of Fermoy* (1868), p. 21, read in full: no reading, only the difficulty stated.
- ISOS catalogue: quotes Todd, no reading.
- DECODE: no row for Fermoy or ogham (search made by the session that found the lead, not repeated).
- Web searches of 30 December 2026 for the passage, its cipher and the girdle quatrain in this manuscript: no decipherment found.
- Not reachable from here and so not checked: Chantal Kobel's work on cryptography in Irish manuscripts, Hayden and Stifter on the
  Minchin Manuscript (2024-25), Celtica, Ériu. **A published reading may exist there.**
- Contamination: no reading of this passage was used or known. The quatrain itself is in print and was recalled by the model from
  memory once *Cris Mabi nir b..*, *nir oslaig..* and *im g..* had been deciphered; print was opened only after that.

## Control

`python decode.py --control`: the seven vowel signs were given every possible assignment of a, e, i, o, u (78,125) and the visible words
compared with the same words in print. This key differs by 7 letters; no other assignment does as well (next best 8, median 20). Signs seen in one or two
words only (cccc, 2) are each held by one or two letters, so for them the test is weak. It is not a held-out test: the
values of k, p, 2 and 3 were settled with the words in view.

## Transcription doubts

- line 4, number of m's - read: one m, c 2 l 3 m then c + five c's; checked: image, decode; the lead's first copy had a second m and suggested *maille*; at magnification there is one m, a wide gap, a single c, a small gap, five c's, ll, four c's, so *Colum Cille*
- raised 2 over nir (line 2) - read: 2 = o; checked: image, decode, transcription; same shape as the 2 of line 4; the Liber Hymnorum has *ni ro oslaicced*
- raised sign over g (line 2) - read: d, for -ed; checked: image, decode, transcription; the word is *oslaicced, hosluigedh* in print
- 3 with points beside it (lines 3, 4) - read: figure 3 = u; checked: image, decode, transcription; gives *dunad* and *Colum*
- tall letter after g (line 3) - read: l, doubtful; checked: image, decode, transcription; no printed witness has an l here, word left open
- sign after s bh (line 2) - read: not read; checked: image, decode, transcription; print has i there (saith); dark round stroke at the stain's edge, could be c, i or t

## Remaining gaps

- line 1, end, after nirbo - blocker: illegible; stain; print has simne or sibne
- line 2, end of sa[ith] - blocker: illegible; stain
- line 3, end, after g - blocker: illegible; stain; print has go or gua
- line 4, word beginning f and whatever follows - blocker: illegible; stain; no printed witness has this line

## Escalation

- [x] siblings: ISOS lists a stained line of ogham in the lower margin of p. 10 and faded ogham alphabets on p. 237; neither is this cipher, neither opened
- [x] clear-pages: the plain colophon above the lines gives date and names, not their text
- [x] known-keys: consonant ogham and coll ogham tables in Vallancey applied; next-letter vowels and figures added
- [x] print: four printed versions of the quatrain compared
- [x] key-rebuild: all 78,125 vowel assignments compared
- [x] retry: the stained third tried again in red, green, blue and luminance with local contrast, and in principal components of the colour; nothing further legible. Multispectral or ultraviolet photographs would be the next step (Royal Irish Academy)

## Images

ISOS, https://www.isos.dias.ie/RIA/RIA_MS_23_E_29.html, canvas 059, region 2350,4980,1750,750. No photograph is kept in the repository: the images are
marked © Royal Irish Academy, and the ISOS terms allow private study only without the holder's permission. The page shows a drawing made from
`cipher.txt` by `draw.py` (`docs/bookoffermoy1457_drawing.jpg`).

# fol. 6v (the slip labelled "f.7"; Nr. 530 frame 11 left), second page of "1647 ad Diarium No. 32": second-pass reading (SP2, 4 Dec 2026)

By Claude (full-read agent, session of 4 Dec 2026), for Malcolm McBratney. An AI reading, not checked by a person who reads
seventeenth-century German. **Second pass, not the figure of record**: the 14 Nov reading (`readings/f7_R3_reading.md`, 70/82)
stays the figure of record unless the maintainer accepts this one.

Inputs:
- A **blind second transcription R6** of frame 11 (`transcriptions/f7_frame11_R6_blind.txt`): made before any earlier
  transcription, decode or reading of this page was opened; frozen (md5 ea0ca1fc..., 2026-12-03T14:25:34Z) and stamped
  (Sectigo and FreeTSA RFC 3161, 14:25:39 GMT; OpenTimestamps submitted). Not blind to the key, nor to the draft words quoted in
  NOTES.md (obstination, schuldt an ihme nicht, praesertim in pari ... constituti, humeur).
- Alignment R6 against R3 (`agreement_R6_R3.txt`): 43 of R6's 80 cipher words identical in the aligned run; the differences are
  the known look-alikes (c/e, g/q, t/l, final f/n, u/h) and a different word division at three line ends. R6 also has its own
  word-seeking letters (e.g. `zttzdrl`, a letter changed toward allzeit). **No figure below rests on R6
  letters alone**: every word gained is given by the draft.
- The envoys' clear draft, Nr. 529 frame 882 left (fol. 807v), **read again by this pass up to the gutter and including the margin
  note**, which the 14 Nov pair file did not use.
- The Catalogus booklet (Nr. 530 frames 3-6) for the name signs (`gloss/name_signs_SP2.tsv`).

Measure: 82 cipher words (R3 division). 70 read on 14 Nov; this pass adds 8 words the draft gives (`units/f7_ledger_SP2.tsv`):
dazu, können, exemplo, Portugiesischen, gehen, Longue-, -ville, gleich (probable: its first glyph read as the insertion mark).
4 still open: `apdefl` ([?zweene]; the draft shows only "...ne" before the gutter), `cerltd` ([?dritte]; the draft has the
numeral "3"), the second `qgfdn` ([?cönen]; the draft has "könte"), `ugf` (a name after Gustaf, cut at the gutter in the draft).
Read: 70 + 8 = 78/82 = 0.9512. Bar: ceil(0.95 x 82) = ceil(77.9) = 78. **Passes by one word**; without the probable "gleich",
77/82 = 0.9390, below. With the 10 name signs as units, all valued: 88/92 = 0.9565 (bar 88).

## Reading

[continues the recto] Obstination nie dazu gelangen können, undt also die Schuldt nicht an ihme {gewesen. Darumb, er hette} sowol
exemplo der Portugesischen undt <sign: Frankreich> <sign: legati>schaft als ihm eignem {befunden, das es} nicht allzeit gut sey,
wan [?zweene], praesertim in pari autoritate constituti, <sign: legati> {waren: Dahero er wunschen mochte, das} ihrer entweder
nur einer, oder noch der [?dritte] darbey sein mochte, der die wiedrigen Humeurs [mark] gleich <sign: Longueville> (Longe uille)
zwischen <sign: Conte d'Avaux> <sign: Servien> temperiren [?cönen]. {Wie dann, ob schon derjenige, was dieser tagen, als wann}
<sign: Oxenstierna> nach <sign: Schweden> gehen undt an dessen Stat Gustaf [hon] heraus komen wurde, {mir} <sign: Salvius>
{privat discoursweise: hette er doch} nicht allein dessen Verstandt undt Qualitaten, sondern auch moderationem animi geruhmet,
{undt darfur gehalten, das} derselbe sich zu <sign: Salvius> nicht ubel schicken {wurde}.

Note. The slip glosses its own Longueville sign with the name in cipher, in the envoys' brackets "(longe uille)"; the draft puts
the whole clause in the margin: "gleichsamb wie der Duc de Longueville zwischen dem Conte d'Avaux undt Mons. Servien".

## Emendations (each listed)

| cipher (R3) | change | evidence |
|---|---|---|
| `zrzh` | read `ezah` = dazu (the stroke read as r is a joining stroke; the first glyph is the c/e form) | R6 second pass on frame 11 at 4x; draft "da\|zu gelangen" |
| `qgfdn` (1st) | f for the final n: conen = können | draft "gelangen können", underlined |
| `dmdxwtg` | none: m = x is in the envoys' table (frame 168) | draft "exem\|plo" |
| `wgtlhodbrqudf` | i for t, one letter supplied: Portugiesischen | draft "Por\|tugiesischen Gesandtschafft" |
| `oduef` | d for e: gehen | draft "nach Schweden gehe[n]" |
| `tgfod` | none (longe) | margin "Duc de Longueville" |
| `hrtld` | t for l: uille | margin "Duc de Longueville" |
| `fotdrqu` | first glyph read as the insertion mark (dot + long stroke, as before `hnel` on f.5), `otdrqu` = gleich | draft margin insertion "f: gleichsamb wie ..." |

**Content not first** (Nr. 529 has it in clear). f.6 recto trained KEY_v2, so this page is no independent test of the key.

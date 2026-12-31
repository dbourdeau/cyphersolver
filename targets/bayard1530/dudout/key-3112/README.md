# The key of Bayard's Malines letter, rebuilt from its glosses (31 December 2026)

BnF, Français 2976, f. 7r-v, 27 December 1530. The reading is the one written between the lines at the time.
What is added here is the key: we found none in this repository, nor in the sources `NOTES.md` lists.

This starts from work already in the folder: the find, `legend.md`, transcriptions A and B, and `gloss_alignment_C.md`
(28 December 2026). Most sign labels are theirs. Images: Source gallica.bnf.fr / BnF, ark `btv1b9059844d`, views 13-14,
seen as native 1500-pixel crops of the whole text. No image is stored here.

## Result

- **One sign stands for one letter**, with several signs for the common letters (a: 5, S, 6; e: f, -, gb, 7; u/v: N, SL, 7P, OSL).
- **Doubled letters have signs of their own**, some written like words: pao = ll, FRA = ff, SED = rr, FGR = nn, {quare} = mm,
  and, from one place each, FAC = ss and {Idcirco} = cc.
- **{Bellum} = l'empereur**, as `NOTES.md` already said. We read {gnare} and {quare} of transcriptions A and B as one word, {quare}.
- **The oblique stroke is a letter, u/v**, and not a word divider: `K SL z` = qui, `x SL` = ou.
- The glosses are running text. On f. 7r line 11 `ME x N DEL / TRI / ME 5 h 7P - p TRI h` is "pour y parvenir".

`data/key.tsv` is the key built on f. 7r alone, with its counts. `data/key-full.tsv` adds the values that only f. 7v or the
context gives, and says so for each.

| Status (`key-full.tsv`) | Signs | Meaning |
|---|---|---|
| sure | 42 | at least 3 glossed places, 80 % or more agree |
| probable | 9 | 2 places that agree, or 3 or more with 60-79 % |
| once | 7 | one glossed place |
| open | 3 | places disagree, or no gloss (q, SQD, rf) |

Six more shapes have no value: r, ZL and Kx, which stand together at the start and the end of the cipher, and Cx, CN and
DOT in the last line.

## The test on f. 7v

The rule (`PREREG.md`) was written and hashed before any count. The signs and glosses of f. 7v were copied and hashed before
the key was built on f. 7r. The key was then measured once on f. 7v.

| Signs of f. 7v copied by | Agreement with the gloss | Best of 200 shuffled keys |
|---|---|---|
| us (the test) | **0.932** (18 edits in 264 letters) | 0.302 |
| transcription A (checked afterwards) | 0.789 | 0.302 |
| transcription B (checked afterwards) | 0.762 | 0.302 |

The rule asked for 0.85 and 0.30 above the best control. The last two rows were not in the rule. They matter because A and B were made
without a key, from less sharp images. They are 82 % and 78 % the same as our signs on f. 7v, after folding labels.

**Limits.**
- The test is not blind. One reader copied signs and glosses in one sitting, and saw letter values while copying f. 7v.
  Some f. 7v gloss words were easier to read because of that.
- Gloss passages we could not read without the key are `#` in `data/gloss_7v.txt` and are not counted. 264 letters are counted, of 368 that f. 7v decodes to.
- The glossed words of f. 7r were cut and matched to their signs by the same reader.
- No second person has copied the signs or the glosses from the sharp images.

f. 7r lines 1-8 have no gloss. The key gives French there too, for example line 4 "ascoustumé d'eslire le Roy de la feve" and line 8
"vie de l'empereur ny plus grant auctorité" (`data/decode.txt`, a machine decode, not an edited text).

## Signs to look at again

- `q`: i in "cequi" (f. 7r line 15), b in "bayonne" (f. 7v line 3) and in unglossed "subiects" (f. 7r line 7). Left open.
- `8`: i in "dixmes" and "navigacion", but under the a of "a dire" (f. 7r line 24).
- Shapes seen only one time: `P2` (f. 7r line 20, end of "payer"), `INF` (line 13, "dient"), `SQD` (line 2) and the last sign of line 4 (`rf`).
- f. 7v line 2: the tenth sign, copied t (= b), may be PHI (= t, "estoient"). The fourth sign from the end of the line, copied q,
  has a crossed tail and should be q̶ (= i, "vieil"). The frozen file was not changed.
- f. 7v line 9: `B8`, elsewhere p, stands where the gloss has "bon". f. 7r line 2: "d v i o v t" is not understood.
- `g` (s) and `gb` (e) differ by a bar at the top right. Transcriptions A and B do not separate them.

## The Toledo lines of 1526

Applied to the 56 signs of f. 4r as `NOTES.md` lists them, this key gives no French. Several of those signs (ξ, ϖ, γ, η) do not occur here.
We did not copy those lines again from the image.

## Run

From this folder: `python key.py key` (builds the key), `python key.py measure` (the test), `python full.py`,
`python compare_ab.py ../..`.

SHA-256 before the measure: PREREG.md `ad04789a…`, signs_7v.txt `d5306437…`, gloss_7v.txt `62f3a17b…`,
signs_gloss_7r.txt `4358bec9…`, key.py `b2a96200…`, key.tsv `e98ff648…`.

Prepared with Claude agents, for Brice Dudout.

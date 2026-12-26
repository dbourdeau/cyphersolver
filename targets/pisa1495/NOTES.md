# pisa1495: letters of the Pisan envoys in Rome to the Anziani of Pisa, 1495, in key A2

Status: read in part · two glossed letters, 179 of 250 cipher words (71.6%): the Rome letter of ff. 81-83, 150 of 217
(69.1%), and Borgundio Leoli's letter of August 1495 (f. 250), 29 of 33 (87.9%), with the decipherment the recipient's
clerk wrote over the cipher. A third letter (f. 80, no decipherment of the time) is **decoded, not read**: key A2 gives
a value to every sign in 21 of its 76 cipher groups. Counted by `count.py`; recounted by agents that did not build the
key (see "Checks").

**Who read it before us.** The Anziani's clerk at Pisa deciphered the letters of ff. 81-83 and f. 250 on arrival: his
decipherment is written letter by letter over the cipher. The readings of those cipher words are his. What is new here:
the transcription of the cipher and of his glosses; key A2, rebuilt from his glosses and tested on a letter held out;
a check of every glossed word against the key (`words.tsv`); f. 80, which the clerk did not gloss, decoded with the
key as far as it goes; and the English. No edition was found. Not an independent solution.

Sibling folders from the same DECODE record, in other keys: `targets/leoli1495` (16 Aug 1495, read from the cipher
alone), `targets/pisa1496` (keys B1 and B2, 1 March 1496) and `targets/pisa1495lucca` (key B3, 28 Aug 1495).

## The letters

Archivio di Stato di Pisa, Comune di Pisa, letters to the Anziani; DECODE record R1924
(<https://de-crypt.org/decrypt-web/RecordsView/1924>). DECODE's photographs (4368 x 2912 pixels) are not included;
publishing them needs the archive's permission.

| document | folio, photograph | what it is | cipher words |
|---|---|---|---|
| rome1495 | ff. 81 (P2, right page), 82v and 82 (P3, both pages), 83 (P4, left page) | the Pisan envoys in Rome to the Anziani, dated at the foot of f. 83 "Ex urbe, die .. novembris xxij(?) 1495" (the day is not sure; the year is clear) | 217 |
| leoli1495aug | f. 250 (P9) | Borgundio Leoli, Rome, to the Anziani, dated "augusti 1495", signed "Servus Borgundius" | 33 |
| griffo1495 (not counted) | f. 80 (P1) | Leoli and Simone Griffo, Rome, "die xxx..." 1495 (month not read): about 7 lines of cipher between clear lines; upstream lead 11323 | 76 groups |

## How the cipher works

A substitution of single signs for letters, with homophones for a few letters, signs for doubled letters, and code
words written in ordinary letters for persons and powers. Words are separated by points or spaces.

Key A2 (`key.tsv`): 9, 9' and 2o = a, n = b, 7 = c, 6 = d, 2 = e, B = f, 5 = g, p = i, 4 = l, √ and ~ = m, 8 = n,
o = o, 3 = p, π = r, ʃ and b' = s, δ = t, y = u/v; Ꝃ = ll, X and X- = ss. The code word "Sat" is glossed Vinegia
(Venice); "zuo dixal", "regl." and "9 gel." carry glosses we cannot read.

A worked line, f. 81 L03:

    4 9 | p 3 3 o X  p n p 4 p δ 9 | ~ 9 8 δ 2 8 2 π y p | 8 2 7 2 X  p δ 9 | 6 p
    l a | i p p o ss i b i l i t a | m a n t e n e r u i | n e c e ss i t a | d i    "la ippossibilita ... mantenervi ... necessita di"

The clerk wrote "la", "ipossibilita", "mantenerui", "necessita", "di" over these groups.

**How the key was rebuilt and tested.** Every sign of the glossed groups of ff. 81-83 and f. 250 was aligned with the
clerk's letters by dynamic programming; a sign gets the value it carries in most of its alignments, if it has at least
two. Before the build, an agent that did not open f. 80 settled on the image 85 glossed groups (the 24 that an earlier parser had dropped, one missed line, and the groups
with the signs ʒ, 3, 5 and ʃ); where key and gloss disagreed it found 13 sign misreads, 9 gloss misreads, 6 places where the clerk's gloss does not fit the signs, 2 real
second values. The plan and the held-out result are in `heldout/`. The test was written and hashed before the build: a key from ff. 81-83 alone (A2-train) read the glossed
signs of f. 250, held out, at 0.913 (150 units) against a pass mark of 0.85; 200 keys made by shuffling its values
scored 0.052 on average and 0.307 at best. Passed. The final key adds f. 250 and was frozen (sha256) before f. 80 was
decoded.

## What was happening

Pisa threw off Florentine rule on 9 November 1494, when Charles VIII came through on his way to Naples, and kept its
freedom until 1509 (Guicciardini, *Storia d'Italia*, book I). In 1495 the Pisan envoys at the papal court worked to keep
the city free while Charles returned north, Florence recovered ground round Pisa, and the League of Venice fought the
French. Leoli's letter of August 1495 speaks of a crossing by sea "a tempo" and "aiuto di Napoli" (help for Naples,
where Ferrante II was retaking his kingdom from the French). The Rome letter of November 1495 turns on "la ippossibilita"
of holding out, the "necessita" of choosing a course, the citadel ("la citadella in deposito"), Venice (code word Sat)
and the League, and its right page sets out, partly in Latin, terms on the Anziani, the contado, the podestà, civil and
criminal jurisdiction, gabelles and the customs house: by the date, terms for Pisa's government under discussion in
the months after the Treaty of Turin (August 1495), which promised Pisa back to Florence. That reading of the terms is
our inference; the clear text around them was transcribed only roughly. Letter f. 80 reports on persons named only by
code words (OL, rof, bian, hier, Ser, bram, hue, gel, vt, ful, Aron and others); "OL" also stands in Leoli's letter of
16 Aug 1495 (`targets/leoli1495`), where it is linked to France only by inference.

## How it was read and counted

`count.py` writes `words.tsv` (every cipher word: signs, key output, the clerk's gloss, status, read or not, why) and
`decryption.txt` (the key applied, unedited), and prints the counts. A cipher word is read when the clerk's gloss over
it is legible, or, where his gloss is faint or missing, when the key gives every sign a value and the result is the word
(each decision with its reason in `judgements.tsv`; rejected outputs are holes).

| | rome1495 | leoli1495aug |
|---|---|---|
| key and a legible gloss agree | 80 | 22 |
| legible gloss; the key gives no value to a sign in it | 13 | 2 |
| legible gloss; the key output differs | 30 | 3 |
| no legible gloss; key output accepted (`judgements.tsv`) | 27 | 2 |
| holes | 67 | 4 |
| **read** | **150 of 217 (69.1%)** | **29 of 33 (87.9%)** |

Most differences between a legible gloss and the key are the clerk's spelling (salute/saluti, napuli/napoli, lega/liga,
condictione/condittioni: the cipher writes -e where he writes -i) or his letter forms (his c looks like r: alruno for
alcuno). The holes in rome1495 are mostly on f. 82 (P3), where the glosses are faint: there the gloss cannot be read and
the key does not give a word.

**f. 80 (P1).** Decoded with the frozen key A2: 253 of 334 units have a value (253 of its 316 letter signs; none of
its 18 code-word units), and 21 of 76 groups have every sign valued (`decryption_P1.txt`). Five frequent signs (x, #, oo, R,
Φ) occur in no glossed group, or in only one, so the key gives them no value. Values that P1's own context suggests
(x = i, # = o, oo = u, Φ = h, R = q) would give 304 of 334 units and 47 of 76 groups; they come from context, are not
counted, and are not in `key.tsv`. The letter uses signs absent from the glossed letters of 1495 and may be in a related
key. Its code words are glossed nowhere in R1924.

## Transcription doubts

- the ʒ / 3 / 5 / ʃ family (all pages) - read: short 3 (and short ʒ) = p, tall ʃ = s, 5 = g, settled by height on 85 glossed groups before the key was rebuilt; checked: image, decode, transcription; 5 = z once (P2 L13 speranza) and the s-sign = z once are real second values, not used.
- P2 L05 group 1 ("p 8 7 7 9 ? ~?") - read: as transcribed; checked: image (independent check), decode; the checker sees a 5 in 5th place and perhaps 7 9 for 7 7; the word is a hole either way.
- P3R L11 group 2, first sign - read: R; checked: image (independent check, blind helper), decode; it looks like the B of this hand (open lower lobe); the word is a hole either way.
- P9 L25 group 4 - read: five signs (the working file had a sixth, "?", which is not there); checked: image (independent check, blind helper), decode, transcription; corrected in this copy; still a hole.
- ç (P3R L15 "forte··e") - read: a new sign, small c-body with a separate hooked tail; checked: image, decode; no value, hole.
- P3R L22 "palasso" 4th sign - read: 9; checked: image (independent check), decode; the checker saw a 2; the clerk's gloss "palasso" is legible, so the count does not change.
- P9 L06 "cose" first sign - read: 7 in this copy (an earlier copy had "?"); checked: image (independent check), decode; key and gloss agree.
- P3L L29 3rd sign - read: ʃ?, marked doubtful in this copy; checked: image (two independent checks), decode; one checker sees the short form (ʒ/3 = p), the other cannot settle it; the gloss "discretione?" is partly read, so the word is a hole.
- P9 L17 "~ o" - read: two signs (the working file had "2? ~ o"); checked: image (independent check), decode, transcription; corrected in this copy; key and gloss "mo" agree.
- P1 L01 group 9, 4th sign - read: short 3 (= p), corrected from 2 in this copy; checked: image (two independent checks), decode; gives "c.npagni.e"; the decode coverage does not change.
- P1 L04 group 7, small circle above y - read: present on the image, not transcribed; checked: image (two independent checks), decode; whether it is a separate sign or part of y is open; the group has holes either way.

## Remaining gaps

- rome1495, code words zuo dixal (2), regl. (2), 9 gel. and Sat (2, glossed "Vinegi?", the last letters unread) - blocker: no-key-material; their glosses are faint or partly read and no other letter glosses them; the original sheet or the Pisan key book would settle them.
- rome1495, 60 words where the clerk's gloss is faint or partly read and the key does not give a word (mostly f. 82, P3) - blocker: illegible; DECODE's photograph is the only image; the original would settle the glosses.
- leoli1495aug, 4 words (L23 pratica with the sign б, L25 two, L26 one) - blocker: illegible; faint gloss and doubtful signs on the only image.
- f. 80 (P1), code words OL, rof, bian, hier, Ser, bram, gni. nami, hue, gel, vt, mb, ful, ef, Aron, moest?, ram - blocker: no-key-material; glossed nowhere in R1924; needs a glossed letter of the same embassy or the key book (Archivio di Stato di Pisa).
- f. 80 (P1), signs x, #, oo, Φ, R and others without a gloss - blocker: no-key-material; they occur in no glossed group (R and Φ in one each), so values from P1's context cannot be tested; a glossed letter that uses them would settle them.

## Escalation

- [x] siblings: all eleven photographs of DECODE R1924 opened; four other keys found (P8 key, B1, B2, B3) and worked in their own folders; none glosses these code words or the P1 signs.
- [x] clear-pages: the clear text frames every cipher run; the clerk's interlinear decipherment is the period reading of ff. 81-83 and 250.
- [x] known-keys: the P8 key and keys B1-B3 compared with A2: P = i and 6 = d are shared with the P8 key; other shared shapes have other values.
- [x] print: online searches (25 Dec 2026) for Leoli, Griffo, the Anziani letters of 1494-96 and the Bollettino Storico Pisano found no edition; a 1940 Bollettino Storico Pisano article said to concern these letters was not found and **has not been checked** (upstream lead 11323 records the same).
- [x] key-rebuild: A2 rebuilt from every glossed group after the image settlement, with a held-out test.
- [x] retry: P1 and every unglossed group decoded with the frozen A2; context values for P1 reported apart and not counted.

## Checks

- `python3 targets/pisa1495/count.py` (writes words.tsv, decryption.txt, decryption_P1.txt, counts.json).
- An agent that did not build key A2 recounted P1 with its own script (253 of 334 units, 21 of 76 groups) and checked 10
  units on the image (9 agree, 1 doubtful). An agent that did not build the transcriptions sampled the glossed pages on
  the image. This folder's word count was rerun from the files by another agent before submission.

## Who

Andrew Beling (ajbeling) directed the work. AI agents transcribed the cipher and the glosses, settled the doubtful signs,
rebuilt and tested the key, counted, translated and wrote this folder; other AI agents, which had not built them,
checked the transcription and the counts. The decipherments of 1495 are the work of the Anziani's clerk. The files here
are CC BY 4.0.

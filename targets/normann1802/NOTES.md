# normann1802: Normann to the Duke of Württemberg, Paris, 2 February 1802: part of a third table of the envoy, from the decipherment written on the sheet

Status: **already deciphered at the time**, between the lines of the letter itself. No solution is claimed. What is new here is the part of the key that this decipherment gives: 46 code words, and 12 letter values inferred from one name.

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 24 Dec 2026. No human palaeographer checked the copies.

## Document

Hauptstaatsarchiv Stuttgart, A 16 a Bü 716, "Geheime Berichte des württ. Gesandten Philipp Christian von Normann in Paris", January-April 1802, 25 views, Public Domain Mark 1.0. Record number in the archive's viewer: 13119636. Finding aid: https://www2.landesarchiv-bw.de/ofs21/olf/struktur.php?bestand=52116

Report Nr. 3, Paris, 2 Feb 1802, views 1-3 (left). View 1 is in clear. Views 2 and 3 have 116 cipher groups in 19 lines, 107 different: 48 code words of two or three letters (49 occurrences) and 59 numbers from 1 to 292 (67 occurrences). All 25 views were looked at on screen; no other cipher was seen in the bundle.

## The key

`key.tsv`: code, kind, value, grade, occurrences, note.

| grade | codes | meaning |
|---|---|---|
| A | 34 | a gloss word of the time stands above the code; code and word agreed by two copies |
| B | 12 | probable: a sign, a word or its place is in doubt; the reason is in the note |
| C | 12 | number = letter, inferred: twelve numbers stand under *Winzingerode*, twelve letters |
| open | 49 | 47 numbers, and the codes `zez` and `fy` |

**Order.** All 46 words are in German alphabetical order in two runs: two-letter codes for A to E (ba *Abschluß* ... wu *eines*), three-letter codes for F to W (ach *Form*, acm *Frankreich*, acr *französisch* ... cqe *wenigstens*). The 34 words of grade A alone are in order too. For the words of grade B this is a support, not a proof: we knew of the order when we settled them. `verification/compare.py` checks it.

**The numbers.** The glosses give whole words, so most numbers cannot be cut. The count of *Winzingerode* gives w 118, i 93 150, n 101 160, z 79, g 147, e 86 2, r 170, o 36, d 14. Two small checks: 160 is also the last number of *beständigen*, and 101 is among the ten numbers of the passage glossed *Feinheit*. The rest are letters, endings or nulls, and we cannot say which.

## arz: Landschaft, not Leidenschaft (probable)

The first copy read the gloss as *Leidenschaften*. We keep *Landschaft*, the Estates of Württemberg:

- `arz` stands before `asc` *lange*, as Land- does before lang- and Leid- does not. This rests on `asc`, which the second copy first read `arc`; the middle sign is closed like the s of `bxs`, not open like the r of `arz`.
- the gloss seems to end in *-liche* at the foot of the page, and a small *n* stands above the first number of the next: *der landschaftlichen Grundsätze*, the principles of the Estates;
- the sense: the man "knows only the prince and is no supporter" of them.

## Not one of the known Württemberg tables

Three keys were applied unchanged to the first copy, by a rule written beforehand (`verification/other_tables_protocol.md`), against 1000 shuffled keys each. None passes (`verification/other_tables_result.txt`): the table of January 1801 (`normann1801`), that of Ligny, October 1801 (`normann1801ligny`, proposed in #3583, not merged on 24 Dec 2026) and Abel's (`abel1797`). For Abel's too few groups have a value for the test to say much. The author expected this result.

## Two copies

A second agent of the same model copied cipher and gloss from the images without opening the first copy, and froze its file before comparing. It had been told of one doubt, *Leidenschaft / Landschaft*. The gloss was in sight in both, and both used the same screen captures.

112 of 116 groups agree. The four others were looked at again, enlarged:

| first | second | kept | why |
|---|---|---|---|
| asc | arc | asc | middle sign closed, as the s of `bxs` |
| cqz | cgz | cgz | tail curved as in `agr`, straight in `bqc` |
| air | aiv | air | last letter as in `acr` |
| cdt | cid | cid | no t; the stroke after d belongs to the gloss |

Gloss: *Winzingerode*, *Verhältnisse*, *Umstände* agree. *in* (first copy) was kept against *im*; the second copy had put *nothwendig* on `bbk` instead of `bba`, and the first copy's cut was kept.

## Open

- `fy`, the last group: the gloss word is not read (*nothwendig?* in the first copy, but that is `bba`; *ungewiß* was thought of).
- The gloss word above 15 126 ... 136 (*liefern*, *liessen*?).
- 267 28 146 292 at the head of view 3 have no gloss.
- `agr`: *Gesandtschaft* by the look of the gloss, *Gesandter* by the grammar.
- The captures are of the archive's viewer (about 1570 px wide for a double page). A larger image could settle several of these.
- The clear German was read by one agent only.

## Prior art

Checked on 24 Dec 2026: this repository (targets, catalogue, leads) and its pull requests and issues for Bü 716 and Normann: nothing on this letter. DECODE, printed editions and the web were not searched for it. The finding aid lists E 70 a Bü 469, "Chiffre der Gesandtschaft, ihre Ablösung und Verbesserung", 1801-1811, not online; it may hold the table, which is a guess.

## Files

- `transcription.tsv`: agreed cipher text; `contemporary_gloss.txt`: the decipherment of the time
- `key.tsv`; `decode.py` writes `decryption.txt` (partial key alone)
- `reading.md`, `translation.md`
- `verification/`: both copies as first written, `compare.py` and its output, the test of the other tables

No image is reproduced.

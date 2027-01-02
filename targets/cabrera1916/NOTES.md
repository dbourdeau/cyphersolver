# Cabrera–Amador reciprocal key, 1916: three telegrams between Luis Cabrera and Juan N. Amador, 7–8 May 1916

Status: read in part. Three telegrams in the reciprocal key that akmathes (Allen Matheson) recovered in PR #1893 from
cribs on 5765 f. 79: 339 of 433 cipher words read exactly (78.3%), every hole with an outside blocker (Remaining
gaps). 5782 (telegram no. 623, eight leaves): 168 of 229, transcribed and read by Craig Vander Galien (#1959) with
akmathes's key. 5754 and 5765: transcribed, decoded, read and translated by akmathes (PR #1893, head 93691b94c),
added here on 17 December 2026 when #1893 was split by key (section 5754 and 5765, from PR #1893). Method: key
recovered based on adjacent plaintext (5765, 5754); 5782 read with the known key (profile outcome.parts).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5782](reading.md) | 8 May 1916 | Cabrera (Mexico City) → Amador (Ciudad Juárez) | 229 | 61 | 73.4% | [English](translation.md) |
| [5754](telegrams/5754/reading.md) | 7 May 1916 | Amador (Ciudad Juárez) → Cabrera (Mexico City) | 38 | 5 | 86.8% | [English](telegrams/5754/translation.md) |
| [5765](telegrams/5765/reading.md) | 8 May 1916 | Cabrera (Mexico City) → Amador (Ciudad Juárez) | 166 | 28 | 83.1% | [English](telegrams/5765/translation.md) |

## Where this folder belongs (depends on PR #1893)

Done on 17 December 2026: the integration of #1893 split it by key and put 5754 and 5765 here (next section). The
paragraphs below are the plan as it stood before.

The Cabrera–Amador key is shared by three telegrams: 5754 (Amador to Cabrera, 7 May), 5765 (Cabrera to Amador, 8 May,
typed; the key was recovered from it) and 5782. All three are in akmathes's open PR #1893, in
`targets/fapecft1916_more/`, a folder holding seven tables. In his review of #1893 (11 December 2026, 22:46 UTC)
Daniel Bourdeau asked for one folder per key, with a Cabrera–Amador folder for 5754, 5765 and 5782 (point 1), and wrote
that this eight-leaf reading would make 5782 "read in part", with akmathes credited for the key and Craig Vander
Galien for the reading, if akmathes agreed (point 5). akmathes had agreed at 22:17 UTC and asked for the reading as a
separate pull request that cites #1893 for the key, so that his own stays simple to review.

This folder is meant to be that Cabrera–Amador folder, not a second one. Its name follows the repository's
sender-and-year pattern (castro1916, calles1916, pesqueira1916). It holds 5782 now; 5754 and 5765 stay with akmathes
in #1893 until it is split. When the split is made: if the Cabrera–Amador folder is named `cabrera1916`, 5754 and 5765
join this folder (their `documents` and `outcome.texts` entries go into profile.json; key.tsv already holds the key);
if it gets another name, these 5782 files move into it in place of #1893's 5782 fragment files. We will make either
change, or the maintainers can in their integration branch. Until then catalogue 5782 is in both #1893 and this pull
request, and only one of the two should be merged. Nothing of #1893 is copied except the 24 key letters, which
key.tsv repeats with their source on every line so that the replay runs on main without #1893.

## 5754 and 5765, from PR #1893 (added 17 December 2026)

Credit: transcriptions, decodings, readings and translations by akmathes (Allen Matheson) with AI tools, PR #1893
(head 93691b94c) and issue #1885; integrated and reviewed by an AI agent for the maintainers. The scans were not
reopened in the integration.

- **5754** (7 May 1916, Amador at Ciudad Juárez to Cabrera; FAPECFT inv. 78 f. 23, [UNM item 504, PDF p. 23](https://econtent.unm.edu/digital/api/collection/fapecft/id/504/download#page=23)).
  Amador went with Obregón to the day's conference with Scott and asks Cabrera to grasp *lo delicado de la situación
  aquí* and the need to give Obregón powers to settle it *con libertad de criterio*; acting *con demasiado rigor* would
  only push towards *un rompimiento inminente*. 33 of 38 cipher words exact (after internal single-sign scan check of *necesidad* on f. 23); the five holes are one- or two-letter repairs.
- **5765** (8 May 1916, Cabrera at Mexico City to Amador; FAPECFT inv. 79 ff. 79–81, [UNM item 505, PDF pp. 79–81](https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download#page=79)).
  Typed, the cipher between clear words. Cabrera puts the prevention of further incidents before the withdrawal from
  Chihuahua: Boquillas was the work of bands organized in the United States, so the American government must watch its
  side of the border too; Carranza has told Obregón to seek a military arrangement on the placing of Mexican and
  American forces, the reciprocal-crossing agreement could go on meanwhile, and Washington and Scott should keep
  American soldiers from crossing. 138 of 166 cipher words exact (after internal scan audit and single-sign check of ff. 79–81); eight overprinted signs on f. 79 are not counted.

Files: `telegrams/<id>/` holds `transcription.txt` (akmathes's five-letter groups, `?` a doubtful sign),
`decryption.txt` (the key's letter for every sign, written by `replay.py --write`), `reading.md`, `translation.md` and
`witnesses.md` (his other passes). His key file, decodings and the controls of PR #1893 for these telegrams are in
`akmathes/`. Counting: the words of the reading's cipher spans; a word touched by a bracket is a hole; `[...]` is not
counted.

Changes against PR #1893: replayed under key.tsv, which adds j/k, the literal differs from his at three signs where his
table had none (`conke`, and `jefe` twice); 5765's two *[J]efe* were therefore exact at integration (127/166
against his 125/166, now 138/166 after the 24 Dec 2026 scan audit). His 5765 denominator was marked as estimated
(the eight overprinted signs); the 166 here are the words of the reading's cipher spans, without the overprint.
5754 was 32/38 at integration (now 33/38 after checking *necesidad* on f. 23).

Key recovery (akmathes, PR #1893): eight contextual cribs on 5765 f. 79 (*segundo lugar*, *que compliquen cada vez
más*, *frontera*, *organizadas en Estados Unidos*, *de parte Gobierno americano* ...) gave the twelve pairs; held-out,
5765 ff. 80 and 81, 5754 and the leaves of 5782 each scored above all 1,000 shuffles (`akmathes/controls.json`). He
classes this as a key recovered from adjacent plaintext, the cribs being chosen from the clear words around the
cipher; this folder follows his classification. The controls were not re-run here.

## The document

Catalogue 5782. Telegram no. 623, Mexico City, 8 May 1916 (office marks "Off 262/off D 5.40 P"), from Luis Cabrera to
Lic. Juan N. Amador, Under-Secretary of Foreign Relations ("Sub Srio. Relaciones"), received at Ciudad Juárez. The
received copy, in pencil, on eight Telégrafos Federales forms (Modelo C-3). FAPECFT, Archivo Fernando Torreblanca,
Fondo Álvaro Obregón, inventory 79, fols. 82–89; University of New Mexico facsimile, fapecft item 505, PDF pp. 82–89
([scan](https://econtent.unm.edu/digital/api/collection/fapecft/id/505/download#page=82)). 229 cipher words in 18
cipher runs between clear words, 1,114 cipher letters in five-letter groups.

## What the telegram says

Cabrera acknowledges Amador's telegram of the day before (Amador's of 7 May is catalogue 5754) and writes about the
negotiations then going on at Ciudad Juárez over the American Punitive Expedition. The new incident must be kept apart
from the earlier negotiations, above all because "we are convinced" the new incursion comes from bandits organized in
the United States. The memorandum should be cut down to the points of the agreement that are really concrete, leaving
out the recitals (*considerandos*), so that each side can state them in its own declarations. All responsibility
should be concentrated in the First Chief (Carranza), so that the Americans gain nothing by pressing General Obregón.
The First Chief is not refusing Obregón [further?] powers and has never doubted him: he wants to shield him from the
pressure he imagines on him. The real reason the First Chief did not accept the memorandum is the clause that the
Americans would not complete the withdrawal if any other incident arose, which "what happened at Boquillas" had made a
live question. The First Chief is trying to stay calm [in view of] the situation. Amador is to give Obregón a few
words of encouragement from Cabrera: the First Chief, General Aguilar and Cabrera know how delicate the situation is
and are with him.

The clear words carry the frame and several anchors that the cipher continues grammatically (*anteriores sobre todo
porque* / *estamos convencidos*; *memorándum* / *a los puntos*; *Considero* / *que en estos momentos*; *Dígale unas
palabras* / *de aliento*). Persons named in cipher: the Primer Jefe (6 times as *jefe*), General Obregón (3), "el Gral.
Aguilar" (presumably Cándido Aguilar, Carranza's Secretary of Foreign Relations; the identification is ours and not
checked against a source here). Place named in cipher: Boquillas (on the Texas side of the Rio Grande, raided on the
night of 5–6 May 1916; general history, not checked against a specific source here).

## The key

Reciprocal letter substitution in thirteen pairs, a/v, b/r, c/q, d/p, e/y, f/x, g/o, h/m, i/s, l/u, n/z, t/w and j/k
([key.tsv](key.tsv)). The first twelve pairs (24 letters) are akmathes's, published in PR #1893
(`targets/fapecft1916_more/keys/cabrera_amador.json` at 5d54f583), recovered there from the typed telegram 5765 f. 79,
where his key notes leave J and K open. **The pair j/k is an extension added here.** It is the one pair the 24
published letters leave, so reciprocal closure forces it, and it gives *jefe* (cipher `kyxy`, 6 times) and *mensaje*
(once). Seven of the 168 exact words rest on it; with the 24 published letters alone, 161 words would be exact.

Method: read with known key. Evidence that the key reads this telegram, which played no part in recovering it
([controls.py](controls.py), results in [controls.json](controls.json)), scored with a Spanish letter 4-gram model built
from the 1918 *Libro Rojo* (Internet Archive text, [sources.tsv](sources.tsv)):

| Test | Result |
|---|---|
| Unedited image-only witnesses under the key | witness A −5.148, witness B −5.191 (log10 per 4-gram) |
| Random reciprocal keys, 2,000 per witness | mean −7.71; best −6.79 and −6.70; none as high; z 18.7 and 18.1 |
| Ciphertext shuffled under the key, 2,000 per witness | mean −6.79 and −6.74; none as high; z 28.6 and 25.6 |
| Planted | *Libro Rojo* passages of the same length enciphered with the key and corrupted at the witnesses' difference from the reread transcription (11.2% and 15.2%): medians −4.85 and −5.17 (5th–95th percentile −5.04 to −4.65 and −5.35 to −5.00): witness B falls inside its range, witness A (−5.148) a little below it |
| Repository test | `docs/_validate.py` on every legible sign of the reread transcription with the unedited key (1,070 tokens, 24 types): −2.218 per letter against −7.696 for random keys (z 7.1) and a best of −4.475 for a key annealed onto shuffled ciphertext (z 30.6); verdict *pass* |

Limits. The witness scores test the key, not the 61 repairs. The reread transcription was settled with the decoded
Spanish in view (Transcription), so its own scores (−4.24 for the sheet letters, −3.83 with the repairs, against −3.91
to −3.64 for *Libro Rojo* passages of the same length) show only that the reread is Spanish. The planted error rate is a
rough figure (one minus a `difflib` match ratio).

## The repairs

Of the 1,114 cipher signs on the sheets, 1,039 are read as written, 30 are read as slips (the sheet gives another
letter), 44 are not legible on the scan, and 1 is left out (the c of m-c-a-s, read *más*); 4 letters missing from the
sheet are supplied. [slips.tsv](slips.tsv) lists all 79 positions with the sheet sign, the key's letter and the letter
the reading takes. Eight of the 30 slips put one stemmed letter for another (b, d, p, q, t), in words whose reading is
not in doubt (*para* twice, *parte*, *general* twice, *Obregón*, *comprendo*, *por*). They look like copying errors made
from a handwritten cipher draft before or during transmission; the sheet is a received copy.

## Doubtful readings

| Leaf.line | Sheet | Reading | Doubt |
|---|---|---|---|
| 82.6–82.7 | `zpydy zpybs` + `[>z][?>q]spy` | *independer i[+n][c]idente* | The verb is spelled as on the sheet (for *independizar*). The next group has four visible letters where five are needed, the first faint. PR #1893 has *independ[encia]* here. |
| 86.3 | `yogzv` + clear `uno` | *Obregón a* + clear *uno* | The cipher letter (a) and the clear word *uno* are plain on the sheet; the sense is not. Possibly a garbled *alguno* or a numbering word. Left as written, not repaired. |
| 86.4 | `hqvix` | *[más] f-* | The sheet gives m-c-a-s. Read *más* with a stray letter; *m[u]c[h]as* is the alternative. The English keeps "[further?]". |
| 89.1 | `vpy[?>z][h>a]` | *e[n] [v]ista de* | The group is under the watermark; v, p, y and a final h are fairly clear, the fourth sign is not. The h is read as a slip for a (= v). Image-only witness A reads `vhyza siwvh`, which decodes to *envista* across the group break; PR #1893's witnesses give `ihyza` and `vp?za`. An earlier draft of this reading had *[y] [a]mistad {d}e*; it was withdrawn after review (Review record). |

*Delicado situación* (82.4) is as the sheet gives it, for *delicada*; it is not marked.

## What is new against PR #1893

PR #1893 prints eight separate fragments of this telegram, about forty words, and grades it "decoded, not read". The
connected text here adds: the instruction to keep the new incident apart from the earlier negotiations; the proposal
to cut the memorandum down to its concrete points; the passage on pressure on Obregón and on the First Chief's
confidence in him; the reason the memorandum was rejected (the clause making the end of the withdrawal depend on no
further incident); and the closing message for Obregón. The fragments in #1893 agree with this reading in substance.
Four of their bracketed completions differ from what the sheet gives here: *independ[encia]* (here *independer
i[+n][c]idente*), *[bandas] organizadas* (here *band[i]dos organizados*: *bandas* does not fit the letters p-g-i-g),
*concretado [el] acuerdo* (here *concreto[s] del acuerdo*) and *[se] den cuenta* (here *nos dam[o][s] [c]uenta*).

## How to read the texts

[transcription.txt](transcription.txt) is the whole cipher body, one line per written line, clear words in angle
brackets, with every slipped, illegible or missing sign marked (`[x>y]`, `[?>y]`, `[>y]`; header of the file).
[decryption.txt](decryption.txt) gives each line with the key's letter for every cipher letter as read on the sheet,
unedited (`?` for an illegible sign, nothing where the sheet has nothing). [decryption.tsv](decryption.tsv) is a word
audit: for each cipher word, the sheet letters, the key output and the reading word. [reading.md](reading.md) is the
Spanish: white square brackets enclose what was sent in cipher, `[x]` replaces what the sheet gives, `[+x]` supplies a
letter where the sheet has nothing, `[más]` is the one word read with a letter left out; word division, accents,
capitals and punctuation are editorial. [translation.md](translation.md) is the English, with brackets only at the
four doubtful places.

Counting: each word inside the cipher spans is one cipher word, and each word with a bracket is a hole; the clear words
are not counted. `python3 targets/cabrera1916/replay.py` checks every letter of the reading against the transcription
and the key and recomputes the counts. `docs/_replay.py` counts *[más]* as exact (in run-on mode a left-out sign is not
attached to a word) and so reports 169 exact and 60 marked; `replay.py` counts it as a hole, and the profile uses 61.

## Remaining gaps

- 44 signs not legible on the scan (slips.tsv, kind illegible) - blocker: illegible; under the diagonal FAPECFT watermark, blotted or faint pencil at the 1,275-pixel width UNM serves; a scan without the watermark, or the leaves themselves, would decide them.
- 30 slipped signs (slips.tsv, kind slip), among them the h read as a in *e[n] [v]ista de* (89.1) - blocker: needs-physical-access; slip with no parallel: the received copy gives another letter, no second copy of telegram 623 is known, and the sender's draft would be in Mexico City (Secretaría de Relaciones Exteriores or Cabrera's papers), not online.
- *esfu[+erz]o* (88.8/89.1) and *i[+n]cidente* (82.7): 4 letters missing from the sheet - blocker: needs-physical-access; clipped or lost by the receiving clerk, three of them at the turn from f. 88 to f. 89; only another copy could supply them.
- *[más]* (86.4, sheet m-c-a-s) - blocker: needs-physical-access; slip with no parallel: *más* with a stray letter or *muchas* with two letters missing; another copy of the telegram would decide.

- 5754: g[e]neral, fa[c]u[l]tades, libe[r]tad, crit[e]rio, d[e]ntro - blocker: needs-physical-access; slip with no parallel, or a doubtful typed letter on the only copy; the sender's draft or another copy would decide.
- 5765: 28 words with repaired letters or supplied words (e.g. *[general]*, *[internacional]*, *[Chihuahua]* on f. 80, *[concentrara]*, *[fronteras]*) - blocker: needs-physical-access; slip with no parallel or a stretch the key does not give as sense; no second copy of the telegram is among the scans.
- 5765: eight overprinted signs on f. 79 after *trae como consecuencia* (`[...]`, extent unknown, not counted) - blocker: illegible; two impressions overlap on the only copy; a clean impression or another copy would decide.

The clear *a uno* (86.3) is not a hole (the letters are plain) but its sense is open; it has the same blocker.

## Escalation

- [x] siblings - 5754 and 5765 are siblings of 5782 under the one key and are now in this folder. UNM item 505 pp. 76–78 and 90–96 were looked at for a second copy or a clear copy of no. 623: they are unrelated clear telegrams to Obregón (forage allowance, garrison reports, a Pesqueira relay); pp. 79–81 are the typed 5765, a different telegram of the same day in the same key (in PR #1893). Amador's telegram of 7 May, which this one answers, is 5754 (UNM 504 f. 23, in PR #1893); neither restates the cipher passages of no. 623.
- [x] clear-pages - the clear header, the clear passages between the runs and the closing were read; no decipherment of the time was recorded on the eight forms by either witness or by the reread.
- [x] known-keys - 5754 and 5765: read with the key recovered from 5765 itself; no other table is needed. 5782: the published key reads the whole text; the one pair it leaves, j/k, is closed here by reciprocity. No other table is needed.
- [x] print - the 1918 *Libro Rojo* (none of seventeen distinctive phrases of the reading occurs in its OCR text), Google Books full text, Zenodo, GitHub, DECODE, Cryptiana and Lasry's list (PRIOR_ART.md); Fabela's *Documentos históricos de la Revolución Mexicana* XII and Narváez (2019) are not available to us in full.
- [x] key-rebuild - not needed: all 26 letters have a value, and the key is tested on this telegram with random-key, shuffle and planted controls (The key).
- [x] retry - every slipped, illegible and missing sign was rechecked on enlarged crops (1.6× to 4×); after the cross-provider review the f. 89 group was reread and the reading changed from *[y] [a]mistad {d}e* to *e[n] [v]ista de*.

## Transcription

The UNM PDF carries the leaves at 1,275 px width; nothing larger is offered. The diagonal FAPECFT watermark crosses two
or three cipher groups on every leaf. The transcription is a context-aware reread: it started from two image-only
machine transcriptions made before any key was applied ([witnesses/](witnesses/), Google Gemini 4 Neon and OpenAI GPT
6.2 Sol; mutual agreement 0.745) and was settled leaf by leaf on enlarged crops with the decoded Spanish in view. No
person has audited the image-to-text step.

The letter pairs g/q, s/o/v and e/c/y are not reliably separable in this hand at this resolution. Where the witnesses
gave one member of a pair and the sense needs the other, the letter is entered as the sense needs it, without a mark.
Those words count as exact, so the exact count depends in part on this editorial judgment. The cross-provider review
(Review record) compared the earlier alignment (167 exact words) with the witnesses: 79 exact words match both witnesses
letter for letter, 46 match one and 42 match neither (a strict comparison in which a broken group costs support), and in
19 exact words both witnesses agree on a letter different from the one entered here, for example `zyogg svgsg` for
`zyogq svqsg` (*negociaciones*, 83.6).

## Transcription doubts

- 5754, the glyph in `y?yis`, the isolated `?` and the cancelled span after the cipher (f. 23) - read: akmathes's first pass kept; checked: image, decode, second transcription (akmathes, PR #1893); a reread made with the key in view suggests g in the first case and groups the isolated sign differently.
- 5765, eight overlapping glyphs on f. 79 after *trae como consecuencia* and a stain on f. 80 - read: unknown, `?`; checked: image, decode, second transcription (akmathes, PR #1893); his two passes agree at 795 of about 930 aligned positions, with 52 conflicts (witnesses.md).
- t in `yz[t>p]gp` (82.4) - read: slip for p; checked: image, decode; a small raised letter between z and g, shaped like t; *comprendo* needs p.
- `[>z][?>q]spy` (82.7) - read: n supplied, faint first sign as q; checked: image, decode, transcription; four visible letters where five are needed; *i[+n][c]idente*.
- z in `[z>s]vqsg` (82.7) - read: slip for s; checked: image, decode; *negoc[i]aciones*.
- second group of 83.2 - read: `g[?>i][?>q]gz`; checked: image, decode; under the watermark; the enlarged image shows g…gz; *convencidos*.
- first letter of `[?>s]pgig` (83.4) - read: s; checked: image, decode; under the watermark; *bandidos*; *bandas* does not fit p-g-i-g.
- `zyogq svqsg` (83.6) - read: q twice; checked: image, decode, transcription; both witnesses read g (`zyogg svgsg`); g/q not separable here; *negociaciones* needs q (= c).
- last letter of `rymv[?>q]` (83.7) - read: q; checked: image, decode; overwritten, with a descender; *hacerse*.
- `[q>u]shsw` (84.1) - read: slip for u; checked: image, decode; the first letter has a descender; *limitar*.
- `[h>v]ug[?>i]d` (84.2) - read: slip for v, illegible i; checked: image, decode; the first letter has an ascender; *a los puntos*.
- blots in `ixlyb` (84.4) and `dbyi[g>y]` (84.5) - read: as transcribed; checked: image, decode, transcription; witness A read `ixlyb` through the blot.
- b in `ugiy[b>f]` (84.5) - read: slip for f; checked: image, decode; the sheet has b where f (= x) is needed; *exprese*.
- `lsy[k>b]v`, `[y>v]pghy` (84.7) - read: slips for b and v; checked: image, decode; *quiera*, *enterado*.
- last letter of `zgqm[t>y]` (85.2) - read: slip for y; checked: image, decode; crossed like t; *anoche*.
- 85.4, blot over the end of group 2, `gq[h>l]bv`, `b[e>c]lyw` - read: as transcribed; checked: image, decode; *procurar que*.
- `dv[d>b]vq` (85.6) - read: slip for b; checked: image, decode; a clear d; *para*.
- `yogzv` + clear `uno` (86.3) - read: as written; checked: image, decode; both plain; the sense is open (Doubtful readings).
- `hqvix` (86.4) - read: as written, c left out in the reading; checked: image, decode; a clear h-q-v-i-x (Doubtful readings).
- `[q>b]vugr` (86.5) - read: slip for b; checked: image, decode; a clear q; *general*.
- `v[q>b]v[?>p]y` (87.1) - read: slip for b, illegible p; checked: image, decode; the second letter has a descender, the fourth an ascender; *para de-*.
- groups 1–3 of 87.2 - read: `[?>x]yzpy b[?>u][?>y]py [?>u]v[?>w]by`; checked: image, decode; faint; the enlarged image gives -yzpy, b--py, -v-by; *defenderle de la tremenda*.
- `[a>o]szvd` (87.3) - read: slip for o; checked: image, decode, transcription; both witnesses a; *imagina*.
- `vby[q>u]h` (87.6) - read: slip for u; checked: image, decode, transcription; both witnesses a letter with a descender; *aceptar el memorándum*.
- `[d>b]wyyz` (87.7) - read: slip for b; checked: image, decode; a clear d; *parte*.
- 88.1, group 3 under the watermark; `ybsq[b>v]` - read: as transcribed; checked: image, decode; a clear ascender; *los americanos*.
- `z[h>g]izg` and `ls[o>b]vz` (88.2) - read: slips for g and b; checked: image, decode; a clear h; the second group under the watermark; *americanos no concluirán*.
- groups 3–4 of 88.5 - read: `yb[?>v]vq [?>w]lv[?>u]s`; checked: image, decode; faint; *verdadera actualidad*, fixed by `pvp` = *dad* on the next line.
- `pgi[y>i]y` (88.8) - read: slip for i; checked: image, decode; a small sign inserted above; *todos sentidos*.
- the turn from f. 88 to f. 89 - read: f. 88 ends `xl` (*fu*), f. 89 begins `G` (*o*); three letters (*erz*) supplied; checked: image, decode, transcription; the review notes a small extra stroke after `xl`, and the witnesses give `xli` and `xl?`.
- `vpy[?>z][h>a]` (89.1) - read: one illegible sign as z (= n), h as a slip for a (= v); checked: image, decode, transcription; doubtful (Doubtful readings).
- group 2 of 89.2 - read: `[?>w]lvq[?>s]`; checked: image, decode; under the watermark; *situación*.
- `[p>b]vugr [p>b]yogz` (89.4) - read: slips for b; checked: image, decode; both groups begin with the same sign as `pyhsd`; *general Obregón*.
- `vbe[t>d]g` (89.6) - read: slip for d; checked: image, decode; crossed like t; *y por supuesto yo*.
- blots in `h[?>g][?>i][?>q]l` (89.7) and `yiwv[?>h]g` (89.8) - read: as transcribed; checked: image, decode; *damos cuenta*, *estamos*.

## Prior-art search

Cyphersolver pull requests and issues in all states, DECODE, Cryptiana, Lasry's list, Zenodo, GitHub, Google Books and
the *Libro Rojo* were searched. Only PR #1893 (and its issue #1885) has this telegram: the key and a decoding graded
"decoded, not read". Fabela's *Documentos históricos* XII and Narváez's *Criptografía diplomática, política y militar
en México, 1813–1926* (2019) have not been checked; a printed plaintext of telegram 623 there would make this a
confirmation, so `prior_solution.exists` stays "unknown". [Searches and results](PRIOR_ART.md).

## Sources and rights

The original is in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca
(FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the
digital surrogates under CC BY-NC-ND 4.0. The scan is linked, not copied; no reproduction was ordered and no other
conditions were agreed.

## Reproduce

```sh
python3 targets/cabrera1916/replay.py            # every letter of the reading against the transcription and key; counts; SHA256SUMS
python3 targets/cabrera1916/replay.py --measure  # the counts as JSON, including the words that use j/k
python3 docs/_replay.py cabrera1916 --check
python3 docs/_validate.py cabrera1916
python3 targets/cabrera1916/controls.py          # the key test and controls (fetches the Libro Rojo text; a few seconds)
```

[SHA256SUMS](SHA256SUMS) lists the hashes of the transcription, key, decryption, word audit, reading and translation, and of the four files of each telegram in `telegrams/`;
`replay.py` checks them with carriage returns removed, so a Windows checkout still verifies.

## Review record

A cross-provider review (OpenAI Codex, GPT-6.3 Astra, 11 December 2026) recorded a blind reading of two lines of f. 83
before seeing the transcription, extracted the key from the PR #1893 diff, replayed all 229 words and graded the
reading a candidate for a substantially fuller reading of #1893. It found that the first draft's English introduced a
claim of friendship on f. 89 (*serenidad y amistad*) that the handwriting does not support; f. 89 was reread as *e[n]
[v]ista de la situación* and the counts moved from 167 exact and 62 repaired to 168 and 61. It asked that the English
keep the doubt on *[further?] powers* and not say that Carranza withheld powers. It noted that the pair j/k extends the
24 published letters, and that the exact count depends on editorial judgment in the transcription (Transcription). All
three points are taken up here. The review is not a `reading_review`: it was made inside this workflow, and the maintainers' review is
pending.

## Credit and AI disclosure

5754 and 5765: transcription, decoding, reading and translation by akmathes (Allen Matheson), made with AI tools
(Anthropic Claude and OpenAI ChatGPT/Codex, as he records in PR #1893); the readings come from PR #1893 head
93691b94c. Integration and the reading review (grade B for both) by an AI agent for the maintainers; no person has
compared them with the scans.

Key and first decoding of 5782: akmathes (Allen Matheson), PR #1893 and issue #1885, 11 December 2026. Transcription of
the eight leaves, the pair j/k, the connected reading and the translation: Craig Vander Galien, made with AI tools under
his direction. Anthropic's Claude (Fable 5.2 and Opus 5.5) reread the scans, decoded, ran the controls, made the reading
and translation and prepared this folder; Google Gemini (gemini-4-neon) and OpenAI GPT (gpt-6.2-sol) made the two
image-only witness transcriptions; OpenAI Codex (GPT-6.3 Astra) reviewed the reading against the scans and the key. No
person has checked the reading against the images. Responsibility for the reading rests with Craig Vander Galien.
Facsimile: FAPECFT via the University of New Mexico.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Luis Cabrera, Mexico City, to Juan N. Amador, Ciudad Juárez, 8 May 1916](https://www.ww1ciphers.com/m/4530). 90% of the words of his text stand without brackets. Our own key on our own transcription gives 84% letter for letter. State kept: no higher state by our count.

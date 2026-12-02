# Courtin to Charles X Gustav, Paris, 29 June 1657 (Riksarkivet R0003500, images 068-070)

Status: **read, key not validated.** The only cipher letter of Antoine de Courtin's dispatches to Charles X Gustav for
1657-1660: 551 cipher units (216 words, about 916 letters) inserted in a French letter, no gloss. The key was rebuilt by
hand from cribs in the surrounding clear text; 213 of 216 words are read by sense (98.6 %; 207/216 = 95.8 % sure words
only). **The single pre-registered test of the key on a held-out portion failed** (S1 = 0.814 against 0.85; the test
was underpowered, and the key already failed it narrowly on its own training text). A blind sign plate by Brice Dudout
(controls 3/3) confirmed 17 doubtful signs and corrected 2, with no change to the count.

The content: Courtin recommends Abraham Duquesne, then a French "chef d'escadre", who had served the Swedes under
Marshal Wrangel against Denmark, and passes on his secret plan to arm warships and fireships in France, surprise the
Danish fleet in the Elbe or in the Sound and burn it, with ships lent by the French Court or hired from private owners.

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.

Status: in progress (write-up held: DECODE R4201 still to be checked before the write-up, decision by Daniel Bourdeau,
2 Dec 2026; see "Maintainer review" below).

## Source and images
Riksarkivet, **SE/RA/2105/I/A/11/14** (R0003500), Diplomatica Gallica, letters of Antoine de Courtin, Swedish resident in
Paris, to Charles X Gustav, 1657-1660 (347 images). Letter dated "A Paris le 29 Juin 1657", signed De Courtin (docket
"29 Junij 1657"), ff. 66-68: cipher from **image 068 (right page, 4 lines at the bottom) to image 070 (left page, upper
half)**, about 47 cipher lines among the clear. IIIF:
`https://lbiiif.riksarkivet.se/arkis!R0003500_00068/full/max/0/default.jpg` (and `_00069`, `_00070`).
**No image or derivative is in this repository.**

The volume was swept: all 347 images at 400 px (contact sheets), images 064-076 and 243-257 at full resolution. No other
cipher was seen. The passages underlined and marked "c" in the margin on images 238-256 (letters of 1658) are clear text,
not cipher: there are no cipher/clear pairs in the volume.

## The system
French nomenclator of numbers of one or two figures, with or without a mark above (bar, diaeresis, circumflex, once a
double stroke); each number + mark is a distinct unit. Units stand for letters (8 = e, 8̄ = r, 4̄ = n, 4̈ = t, 9̄ = s,
3 = i), syllables (69̈ = si, 68̈ = se, 58̈ = ra, 60̈ = ri, 77̄ = me, 59̈ = re, 54 = des) and words (59 = du, 56 = de,
52 = dans, 84 = France, 95 = guerre, 27̈ = pour, 63 = dit, 45̈ = qui). 89 distinct units in the letter. No word division.
Key: `dudout/measure/KEY-A-1657.json` (78 valued units, built on images 068-069 only).

## Measure and reading
Everything is in `dudout/` (see `dudout/README.md`): two blind transcription passes, the frozen transcription, the key,
the pre-registration (SHA-256 `8b35e501...5758`, RFC 3161 stamp of freetsa.org, 2026-12-02 00:06:39 GMT, before any unit
of the held-out portion was decoded), the scripts, the corpus, the result, the reading and the sign plate.

| | value |
|---|---|
| held-out portion | image 070, 102 units (key built on images 068-069, 449 units) |
| metric | S1 graded lexical cover; S2 cover by words of 5+ letters (no gloss exists) |
| S1 | 0.8138 (threshold 0.85) |
| S2 | 0.4069 |
| 200 permuted controls (S2) | max 0.3745, mean 0.1031 |
| rule | S1 >= 0.85 and S2 >= max + 0.30 |
| verdict | **FAIL** |
| calibration on the training portion | S1 0.906, S2 margin +0.280: the right key fails narrowly |

The test does not refute the key, and it does not confirm it.

Reading (`dudout/reading_29jun1657.md`, cipher in bold), opening of the plan:

> Ce projet est **d'armer secretement en France quelques vaisseaux de {guerre} et quelques brulots pour aller surprendre
> la flotte du Danois, ou dans l'Elbe ou dans le Sund, et la brusler, {personne} ne se doutant de rien de ce costé-cy**.

"The plan is to arm secretly in France some warships and fireships, to go and surprise the Danish fleet, either in the
Elbe or in the Sound, and burn it, nobody suspecting anything from this side."

216 cipher words: 3 unresolved (one word twice, "des ‹19›s"; one noun, "sur le pied de la ‹...› de France"), 5 probable,
1 letter supplied. Read by sense 213/216 (98.6 %), about 916 letters, above the 300-character floor.

## Sign check
Blind plate courtin-0312, answered by Brice Dudout on 2 Dec 2026. Rule `dudout/plate-0312/REGLE-SELECTION.md` (v2,
SHA-256 `5e306fde13a4e077d4097283adb11cc4f4ad8efec529c1a071b4314160def851`, hashed 07:39:41 CET before any answer; v1
hashed 07:38:34 CET, before any thumbnail). 19 target signs (figures 1/7, marks above, line-end strokes) and 3 hidden
controls taken from sure words ("Duquesne", "d'armer"). Thumbnails, sheet, scoring and the reading of the free remarks
were done by Claude Opus 5.5; the answers are Brice Dudout's.

- Controls 3/3.
- 17 as transcribed. 2 corrected: v069d.L8 `86` -> `86:` (diaeresis; the noun after "sur le pied de la" stays
  unresolved, 78̄ occurs once) and v070g.L9 `7:` -> `7"` (two oblique strokes: a distinct unit, "a[d]resse" keeps its
  supplied d). Corrected transcription: `dudout/transcription/T-C1657-v2.txt`; the frozen T-C1657.txt and key are kept.
- Line-end strokes E1-E4: answered as the line-filling stroke, with the remark that they are the same shape as the bar at
  the page fold; by rule v2 they stay bars, with no effect.
- Count before and after: 213/216, unchanged. The plate checks sign shapes, not the key.

## Transcription doubts
- 19 (v069g.L16, v069d.L7) - read: 19; checked: image, decode, transcription, plate rule; the figures are clear on both
  occurrences, the doubt is its value (one word, "des ‹19›s", twice); "voyages", "armemens", "ports" tried without proof.
- 78̄ (v069d.L8) - read: 78̄; checked: image, decode, transcription; clear, but a single occurrence: the word
  "‹78̄ 58̈ 5̈ 86̈›" stays unresolved.
- 86: (v069d.L8) - read: 86: (te); checked: image, decode, transcription, plate (M2, corrected from 86).
- 7" (v070g.L9) - read: 7"; checked: image, decode, transcription, plate (S5, corrected from 7:); no value established.
- 74 (v070g.L2) - read: 74 bare ({Roys}); checked: image, decode, transcription, plate (S2: "nothing above 74").
- 97 (v069g.L12) - read: 97 ({gardes}); checked: image, decode, transcription; value proposed after the key was frozen.

## Remaining gaps
- "des ‹19›s" (twice) and the noun "la ‹78̄ 58̈ 5̈ 86̈› de France" are not read - blocker: too-short; each unit occurs only in these words and no pair or second copy exists in the volume.
- The key is not validated: the pre-registered test failed and the held-out portion is spent - blocker: no-key-material; a fresh test needs another document in the same cipher, e.g. the intercepted Schlippenbach and Courtin papers of 1655-56 (AGAD, 10/300/0/22/300) or the Swedish key "Chifferklaver låda II 82" (Riksarkivet, 1657, DECODE record 4201, not checked).

## Escalation
- [x] siblings: all 347 images of R0003500 swept; the neighbouring volume 2105/I/A/11/15 (R0003501) swept whole, no cipher; no other volume of the series is online.
- [x] clear-pages: no decipherment of these passages in the volume; the "c" marks of 1658 are clear text.
- [ ] known-keys: the Riksarkivet key "Chifferklaver låda II 82" (1657) was not checked (DECODE images need a login). Tried by the maintainers' agent on 2 Dec 2026: de-crypt.org is not reachable from its session (network policy) and the Riksarkivet search answers with a bot check; still open, see "Maintainer review".
- [x] print: nothing found in this repository, DECODE basic search, Rosson, Cryptiana or a web search; Jal, *Abraham Du Quesne et la marine de son temps* (1873), not checked for the plan itself. WAINUT not checked.
- [x] key-rebuild: key rebuilt by hand from cribs in the clear text; the solver attempt is in `dudout/tools/`.
- [n/a] retry: the held-out portion is spent; a new test needs a fresh portion in the same cipher.

## Prior work checked (2 Dec 2026)
This repository (main c2af19c5, rechecked on main 22295113 before this pull request): "R0003500", "2105/I/A/11/14",
"Courtin", "Duquesne", "Wrangel": nothing in `unsolved.htm`, `catalogue.json`, `research/leads.json` or
`targets/*/NOTES.md`; present only in the November 2026 sweep lists (`research/sweep_2026-11_D_east_north/rik_vols.json`;
`sweep_2026-11_riksarkivet_volumes/README.md` has the volume as "Sheeted, no cipher seen", 1-in-12 sample). Other
"Courtin" hits are another man (Honoré Courtin, breant1673) or other papers. "Duquesne" hits: `targets/duquesne1681`
(Abraham Duquesne to Seignelay, 1681, BnF NAF 22736, George Lasry's reading: the same man 24 years later, another
correspondence and cipher), and unrelated Duquesnel / Fort Duquesne rows. The chrome-pass README lists "intercepted
Schlippenbach and Courtin papers 1655-56, chancery cipher" at AGAD (10/300/0/22/300, 31/9h): probably the same cipher.
Open pull requests: no hit. DECODE basic search: 0 records for Courtin, R0003500, Wrangel, 2105/I/A (weak evidence only).

## Maintainer review (2 Dec 2026, PR #1164)
Integrated from PR #1164 (Brice Dudout) with these fixups, each a decision by Daniel Bourdeau, 2 Dec 2026:

- **Class "read" stands** at 207/216 sure words (95.8 %) while the known-keys step is open: the open words are
  scattered and the read bar is met. Two more holes would make it read in part. Key state stays "recovered, not
  validated" unless R4201 matches.
- **Second key file.** The values the reading uses that are not in the frozen `dudout/measure/KEY-A-1657.json` are now in
  `key_post_freeze.json`, listed beside it in `outcome.key_file`: three probable ones (97 = ga in {gardes}, 56̈ =
  rupture, 74 = Roy in {Roys}) and five the reading counts as sure by sense (10̂ = vi, 35̈ = pe, 3̄ = m, 63̄ = luy,
  45̈ = qui), all proposed after the freeze and none tested. {guerre} (95) and {personne} (47 34̂) are in the frozen
  key. The contributor's files are unchanged.
- **Reading review: grade A**, by Claude (AI agent) for Daniel Bourdeau, after reading `dudout/reading_29jun1657.md` as
  sentences. The author's own grade B (Claude Opus 5.5 for Brice Dudout, not independent) is kept as an author note
  in the profile's review note.
- **DECODE R4201** (Riksarkivet "Chifferklaver låda II 82", 1657), the best remaining route to validating the key, to be
  checked by us before the write-up. Attempted 2 Dec 2026: not reachable from this session. `de-crypt.org` (record page
  and API) is refused by the session's network policy, and `sok.riksarkivet.se` answers a bot check (HTTP 403); no copy
  of the record is in this repository (searched for "låda II 82", "R4201" and "Chifferklaver" in `research/` and
  `catalogue.json`: only the mentions in `targets/ralamb1657` and `research/sweep_2026-11_riksarkivet_turcica`). The
  write-up waits for that check: it needs a session with `de-crypt.org` allowed and a DECODE login (free), or the
  user's Chrome. Jal, *Abraham Du Quesne et la marine de son temps* (1873), also not checked yet (contamination question).

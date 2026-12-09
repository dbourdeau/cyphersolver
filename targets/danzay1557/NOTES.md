# Charles de Danzay to the Cardinal of Lorraine, Copenhagen, 27 January 1557 (BnF fr. 20140 ff. 35r-36r; catalogue 2746)

Status: read - deciphered with Satoshi Tomokiyo's published 1557 key, extended from the contemporary marginal
decipherments of the sister letters: 125 of 129 cipher words (96.9%), four scattered holes. A fuller reading of a
letter Ryan Turner had read in part with the same key; not a first decipherment. Filed from issue #1475 by CraigVG
(Craig Vander Galien), 8 Dec 2026.

Work date: 2026-12-08 (filed and checked in the maintainer review). Catalogue item 2746 (class B).

## The document

Bibliothèque nationale de France, Manuscrits, français 20140 (Recueil de pièces relatives à la Suède et au Danemark,
1557-1706), ff. 35r-36r, address f. 36v; Gallica btv1b52521512h views 69-72
(https://gallica.bnf.fr/ark:/12148/btv1b52521512h/f69.item). Charles de Danzay, French envoy in Copenhagen, to
Charles, Cardinal of Lorraine, dated "De Coppenhagen, ce vingt septiesme de janvier 1557" (as written) and signed
"Dantzay". Clear French with cipher runs: on 35r (8 cipher-bearing lines, mostly the lower half), 35v (23) and 36r
(4). No decipherment on or with it (one interlinear word on 35v). The volume holds three other cipher letters of
Danzay of January 1557 in the same cipher, all deciphered at the time: 10 Jan to Henry II (ff. 18r-19v, decipherment on
ff. 21r-22v), 10 Jan to the Cardinal (ff. 24v-27v, in the margin), 27 Jan to Henry II (ff. 30v-34r, in the margin)
(catalogue 2746 vetting, 3 Dec 2026).

## Prior work

- **Satoshi Tomokiyo**, Cryptiana, "Danzay's Ciphers" (posted 22 Feb 2026), section on the earlier cipher of 1557:
  the key reconstructed from the three deciphered letters; f. 35 "not deciphered".
- **Ryan Turner** (github NoAutopilot/cipher-lab, `ciphers/fr20140-danzay-1557`, AUDIT.md of 24 Sept 2026, commit
  91967a3): transcription of ff. 35-36r and a partial decipherment with Tomokiyo's key (by his count about 23 of 37
  lines of f. 35 continuous French, 509 of 638 tokens of f. 35 and 37 of 67 of f. 36r at his grade H, 70 signs
  unkeyed).
- Catalogue 2746 was narrowed to this letter on 3 Dec 2026 (PR #1178, Malcolm McBratney; leaf survey in the vetting).
- No complete reading on record in the catalogue, the issues and PRs, or Cryptiana (contributor's search, 7 Dec 2026).
  Printed editions and Danish archives have not all been checked (Delavaud 1911 and Cuisiat 1998 seen by Turner only
  as snippets).

## 8 Dec 2026: the fuller reading (issue #1475, Craig Vander Galien)

Craig Vander Galien (CraigVG), with AI agents (Gemini: transcription passes and key extension; Codex: audit of the
sign values and the count, clear-prose collation, edition; Claude: coordination), issue #1475 of 8 Dec 2026, with an
edition at https://github.com/CraigVG/danzay-1557-cipher (v1.0.0, doi:10.5281/zenodo.24965251; CC BY 4.0 text, MIT
code). The edition files are copied unchanged into `contributor_vandergalien/` (commit in `SOURCE_COMMIT.txt`;
the code folder is not copied):

- `transcription.txt`: the cipher sign by sign, labelled with Tomokiyo's table codes (A1, E2 ...) and shape codes for
  signs outside it (U_D, W_ARGENT ...), clear words in braces; `decryption.txt`: the literal key output, line for line.
- `key.json` (104 signs: 74 from Tomokiyo's table, 8 read off the f. 31r decipherment, 22 extensions with their evidence),
  `KEY_EVIDENCE.tsv` (the marginal witnesses), `TRANSCRIPTION_DOUBTS.md` (graphic comparisons).
- `words.tsv` (one row per cipher word, with its signs), `reading_fr.md`, `translation_en.md`.

What it adds to Turner's partial reading: values for the signs Tomokiyo's table lacks, each set against a
contemporary marginal decipherment of a sister letter: capital D = *est* (32v "le Roy de Dannemarch est fort
debile", 26v), dotted oval = *argent* (33r, 26r "quelque argent pardeca", 31r), three crossed uprights = *Roy*
(25r, 26r "si le Roy avoit"; distinct from the two-by-two hash filler on 25r), detached S = *qu'il* (33r), looped L =
*Roy de Dannemarch* (32v, 33r), and others (doubled f, uv, x, the e-like hook, and several fillers: the ringed T, the
crossed P, the rj flourish, clear-hand *fust*, *de*, *par* inside cipher runs). The hooked mark U_JDOT is kept as a
probable filler only. These give, among others, *la Royne n'empesche qu'il ne preste argent au Roy* and *quelque
argent [à] Augsbourg par les marchans de Lion*.

## Maintainer review, 8 Dec 2026

One AI reader (Claude), for Daniel Bourdeau.

- **Replay.** `key.json` applied to `transcription.txt` by an independent script (not the contributor's
  `reproduce.py`, which was not run): all 79 lines of `decryption.txt` reproduced exactly; 736 cipher signs of 81
  kinds, no code without a key entry; 537 letters, 12 doubled letters, 13 word signs, 174 fillers; by source, 633 sign
  occurrences carry Tomokiyo's values, 19 a value read off f. 31r, 78 an extension graded attested and 6 one graded
  plausible (U_JDOT). `replay.py` + `python docs/_replay.py danzay1557`: 126 of 128 words of the reading exact, one
  marked (aiseem[e]nt), one unread ([?Il]), one word added by the reading ([à]); every difference marked
  ("reproduces").
- **Count.** `words.tsv` recounted: 129 cipher words, 125 sure, 3 conjectural ([?Il], [à], aiseem[e]nt), 1 unread
  ([e]): **125 of 129, 96.9%**, over the 95% read bar. Each word sign is counted by the words it stands for (the looped
  L = *Roy de Dannemarch* is three words). Clear words and the five clear-hand *Et* are outside the count, as are
  fillers. Counting [à], which no sign carries, out of the denominator would give 125 of 128.
- **Key fitted to the text?** The extensions come from the sister letters' marginal decipherments, outside this
  letter, and each is cited to a folio; only U_JDOT rests on fit at the target positions (graded plausible; removing
  it changes no word). The 174 fillers are many (24% of the signs), but most are Tomokiyo's nulls; the rest are cited
  to donor pages. The reading builds French sentences that hold across the clear text around them, and the cipher
  content (the Danish king's health, the Queen and a loan, the chancellors, money at Augsburg for an embarkation)
  continues the clear text's subject (the Danish fleet, money and Danzay's errand).
- **Images.** Gallica view 69 (f. 35r) at 2000 px: the sign sequence of lines 35r.1-35r.5 agrees with the
  transcription (λ ε 2 after "asseurer que"; "grand", the looped L, the crossed 8, D, the ringed T, f-o-r-t; "Par",
  the large S; "fust", the dotted oval, the three crossed uprights). Gallica view 64 (f. 32v): the margin reads "le Roy
  de dannemarch est fort debile et s'est trouvé fort mal depuis peu de jours" and the cipher has the D, then ||| and
  "fort": the witness for D = *est* holds. The other lines were not re-checked against the images.
- **Prior art.** No complete reading found earlier; Turner's partial reading and Tomokiyo's key are credited.
  Method: **read with known key** (Tomokiyo's table was published for this correspondence and applied to this letter
  by Turner; the contributor extended it from adjacent decipherments of the time). Extent complete under the read bar.
- **Clear prose** (35r opening, 36r closing, 36v address) is the contributor's provisional collation from the images;
  it does not touch the count. The name [?Embden] stays marked.

## Remaining gaps

- [?Il] (35v.5): the sign is le, which it reads elsewhere (35v.22, 36r.2); "Il" is a conjecture from the sense - blocker: no-key-material; a writer's slip or an unusual use, and no second copy of the letter
- [à] before Augsbourg (35v.20): no sign for it; supplied - blocker: no-key-material; the writer left it out
- aiseem[e]nt (35v.23): the vowel between m and n is not written; supplied - blocker: no-key-material; the writer left it out
- [e] before "ung ambarquement" (36r.3): one e sign that fits no word - blocker: too-short; a single sign, extent unknown, counted as one word

## Escalation

- [x] siblings: the three deciphered sister letters of January 1557 in the volume (ff. 18r-22v, 24v-27v, 30v-34r) used as key material for every extension; f. 31r gives one value
- [x] clear-pages: no decipherment on or with ff. 35-36 (leaf survey of the whole volume, 3 Dec 2026); the decipherments of the sister letters are the clear material
- [x] known-keys: Tomokiyo's 1557 table applied; the 1574 Danzay cipher (Ryabov 2025) is a different system
- [x] print: Cryptiana (Tomokiyo), Turner's search of Danzay editions, state-paper series and Danish regesta; nothing printed for this letter; Danish archival editions not all checked
- [x] key-rebuild: 22 signs valued or set as fillers from the marginal decipherments (KEY_EVIDENCE.tsv)
- [x] retry: every word re-read with the extended key; four holes remain, each a single place

## Transcription doubts

- none open beyond the contributor's list: `contributor_vandergalien/TRANSCRIPTION_DOUBTS.md` gives 26 signs, each read, checked against the image, the decode and an independent transcription (Gemini's and Turner's), with its evidence; the maintainer spot check of 35r.1-35r.5 agreed with it.
- [?Embden] (35r clear text, l. 15) - read: Embden; checked: image (contributor), decode (not applicable: clear text, no cipher sign), transcription; provisional, clear text only, not counted.
- U_JDOT (35r.5 and elsewhere) - read: filler; checked: image, decode, transcription (contributor); graded plausible, not every hook is shown to be the same sign; dropping it changes no word.

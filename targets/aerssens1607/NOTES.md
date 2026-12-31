# François d'Aerssen to Villeroy, The Hague, 9 and 13 March 1607 (BnF fr. 15952)

Status: read in part, open avenues (both letters deciphered in 1607 by an interlinear gloss; our key, rebuilt from that gloss and validated on a page kept out of it, re-reads the cipher: 1 131 of 1 285 cipher words sure, 140 probable; Brice Dudout, 7 Dec 2026. Rare codes settled from the gloss and the order of the nomenclator on 20 Dec 2026, and every m the key does not give in the secretary's hand marked as a hole by maintainer decision the same day: 1 154 of 1 285 sure (0.898), 9 March 723 of 812 (0.890), 13 March 431 of 473 (0.911); the settled codes are not covered by the held-out test. Later the same day one unresolved run of 112 r31 was read on the scan as codes 46 par and 28 le prince Maurice: 1 155 of 1 285 sure (0.899), 9 March 724 of 812 (0.892), 13 March unchanged. Then each `{m}` sign was checked on the scan, blind with controls, by a Claude agent (not a person): 52 of the 57 `{m}` words are crossed q throughout and read: **1 207 of 1 285 sure (0.939), 9 March 776 of 812 (0.956)**, 13 March 431 of 473 (0.911) unchanged. On 30 Dec 2026 the 13 March letter was reread on the full-resolution scans by two Claude agents: **463 of 474 words (0.977) with the words written over the cipher in 1607, 437 of 474 (0.922) with the key alone; both letters 1 239 of 1 286 (0.963)**).

## Sources

- BnF, Département des manuscrits, **Français 15952**, Gallica ark:/12148/btv1b90609143
  (https://gallica.bnf.fr/ark:/12148/btv1b90609143), Source gallica.bnf.fr / BnF. Images linked, not reproduced.
- **9 March 1607**, views 112-114: François d'Aerssen (Aerssens), the States' agent in France, to Villeroy, from
  The Hague. Body entirely in cipher, written by his secretary, no word separators. Closing and postscript in
  clear: "j'ay couppé ces deux lignes, parce que mon homme les a mises en chiffre mal à propos".
- **13 March 1607**, views 116-118: same writer and addressee, written and enciphered by Aerssen himself ("La faute
  qu'a commise mon serviteur en la precedente m'a obligé d'escrire ceste my mesmes"), words separated by strokes,
  cipher and clear passages alternating.
- A clerk of 1607 wrote the plaintext above every cipher line (the "gloss"). So the letters were read in their
  time; what is new here is the **key** and an independent re-reading of the cipher with it.
- Views 96-99 (11 Oct 1606) and 124 of the same volume are Buzanval, not Aerssen.

## Context

Spring 1607: the Archdukes, through the Franciscan commissary general Jan Neyen, offer the States General a
cease-fire and an act treating them "as free and sovereign States"; this leads to the eight-month truce of April
1607 and later to the Twelve Years' Truce (1609). Aerssen, back from Paris, tells Villeroy (Henri IV's secretary of
state) how far the negotiation has gone, that Prince Maurice opposes it, and that only French money can stop it.
His father Cornelis van Aerssen was griffier of the States General.

## System

- Homophonic substitution of letters, about 45 signs: Latin letters, digits used as letters and symbols. e has
  three forms (sixloop, b, hash), u three (9, arrow, theta), r three (y, boxq, t), s three (eta, phi, amp), n three
  (a, zz, :8), t three (2, 5, wp), o three (7, x, caret); m is a crossed q (qbar); the sign h stands for q.
- Nomenclator of two-digit numbers in **two series told apart by an overline** (first seen in the model run, see
  below): overlined numbers are syllables and short words in alphabetical order
  (~16 ilz, ~21 le, ~22 la, ~23 les, ~33 ment, ~37 nous, ~45 pour, ~46 par, ~53 paix, ~58 re, ~67 traitter,
  ~68 treue); bare numbers are names (13 Sa Majesté, 18 le Roy d'Espagne, 21 l'Archiduc, 28 le prince Maurice,
  36 Buzanval, 37 Barnevelt) then words in alphabetical order (54 que, 65 autre, 66 avec, 73 ce, 74 ceste, 83 de,
  90 et, 92 -ent, 94 en). Aerssen draws the overline; his secretary almost never does, so in the 9 March letter the
  same number can stand for either series and the context decides.
- Key file: `key.tsv` (117 entries on 7 Dec 2026, 137 after the rare-code settlement of 20 Dec 2026; class sure / probable / unresolved / conflict, with attestation counts and the
  other values the alignment saw). Licence CC BY 4.0.

## How the key was obtained

1. The cipher (sign by sign, with positions) and the gloss were transcribed by **separate** Claude agents; the
   cipher agent did not use the gloss to choose signs (`dudout/transcription/`, `dudout/gloss/`).
2. EM alignment of cipher and gloss with a position constraint, on views 112, 113, 114, 116 and 118 only
   (`dudout/scripts/`, `dudout/decode_table_v3.tsv`).
3. **Pre-registered measurement** on view 117 (13 March, 486 cipher signs), which played no part in the table.
   The note was hashed (SHA-256 `e71767b7fdabec32184aaf586a53af09a1527c4f5b4cc2501753e1adeda3ef61`) and
   timestamped by **DigiCert** (RFC 3161, 7 Dec 2026 09:44:48 GMT; `dudout/test/PREREG-A2-a117-digicert.tsr`,
   `.tsq`) before the run; freetsa refused the request three times ("Error during serial number generation").
   Frozen inputs: `test/TABLE-A2-mesure.tsv` (64 codes, SHA-256 031d9187…), `transcription/a117.tsv` (3d40cd9d…),
   `gloss/a117.tsv` (3a9d886e…), `test/mesure_a2.py` (4b3388f5…); all four still match.
   Rule fixed before: pass if score >= 0.85 and score − best of 200 permuted tables >= 0.30, on >= 300 decoded
   characters; one run.

   | score | best of 200 controls | gap | decoded characters |
   |---|---|---|---|
   | **0.887** | 0.554 | **+0.333** | 531 |

   Stated in the note before the run: an earlier table built on all six views had scored view 117 at 0.913
   in-sample, so the page was chosen knowing that value; two unglossed rows of 117 had been seen decoded. The
   pre-registration note itself is a French working note; it can be sent on request and checked against the hash
   and the token.
   Reproduce (from `dudout/test`):
   `python3 -I mesure_a2.py TABLE-A2-mesure.tsv ../transcription/a117.tsv ../gloss/a117.tsv`
   → `score=0.8870 max_controles=0.5538 ecart=0.3332`, `VERDICT: VALIDE`.
4. Decryption: `python3 -I scripts/decode_all.py decode_table_v3.tsv . a112 a113 a114 a116 a117 a118` (from
   `dudout/`) gives `decryption_v4.txt` byte for byte.

## Shape review (7 Dec 2026)

Rule, fixed when the sheet was built (7 Dec 2026, before the answers): every sign of views 112-114 that the cipher
transcription left as a two-way doubt between y/eta, 9/q, b/8 or koppa/9; one boxed sign per question, options
cut from the same pages, no gloss or value shown; three known-answer controls mixed in. Brice Dudout answered on
7 Dec 2026: controls 3/3; 16 targets: y/eta → eta ×5, 9/q → q ×3 and → 9 ×1, b/8 → b ×4, koppa/9 → koppa ×2, and
one "none: crossed q" (view 113 row 25 x1780). On the enlarged image the two q of "p x q q 9 a d" share one stroke
across their tails: both are the known sign qbar (m), giving "communi(queray)" under the gloss "communiqueray". Not
a new nomenclator sign. These corrections were made **after** the measurement, which was not repeated; they change
the reading in nine places (inclinations, signast, general, Mais, sans, pas, lesquels, supplie, communi-).

## Transcription doubts

- crossed q (113 r25 x1762, x1780) - read: qbar (m); checked: image (enlarged), decode; one stroke across both tails, "communi-" under the gloss "communiqueray".
- q in the secretary's hand (views 112-114, many places) - read: q, value a, but m where the sense wants it (aaec = avec, aent = ment); checked: image, decode (image: contact sheets of 20 Dec 2026 cut from the openapi.bnf.fr scans at the transcription's x/y centres, the 45 q that match the gloss as m and 25 of the 139 that match as a, show a stroke across the tail on nearly all of the 45 and a plain tail on most of the 25); the crossed q was transcribed as plain q under the rule "a stroke through a tail is the decipherer's mark". Decode-based inventory 20 Dec 2026 (`dudout/crossed_q_inventory_2026-12-20.tsv`): of 255 q, 45 match the gloss as m, 139 as a, 71 undecided.
- the 69 signs under the 68 `{m}` marks of the 9 March reading (views 112-114) - read: crossed q (qbar, m) at 64, cannot tell at 5; checked: image, decode (image check of 20 Dec 2026, section below; `dudout/crossed_q_check_2026-12-20.tsv`). By a Claude agent, not checked by a person. 52 words read; consentement (112 r17), secretement (113 r07), immediatement (113 r21, third m), mesmes (113 r27, first m) and ma (114 r01) keep `{m}`: at each the tail runs into the gloss line below and the stroke across it may be a gloss letter's.
- 9 transcribed at 112 r04 x1727, r18 x856, r19 x1208, r26 x848, r30 x1300, r33 x1052, [9/q] at 114 r03 x976, koppa at 113 r30 x683 - read: crossed q (m); checked: image (enlarged, blind, 20 Dec 2026), decode (humeurs, longuement, importer, ample, comme, commissaire, m'en, comment). The transcription file is left as it was.
- q missing from `a112.tsv` at the start of 112 r22 (before the 2 at x729) - read: plain q (a), so "ceste" + crossed q (112 r21 x1853) + q + "tiere" = matiere; checked: image (enlarged, after the blind pass), decode, gloss ("matiere"). The transcription file is left as it was.
- two crossed q at 112 r36 x1076 and x1103 in "conformement" - read: m m, a doubled m of the encipherer ("conformmement"), normalised; checked: image (both crossed, blind), decode.
- y/eta, 9/q, b/8, koppa/9 (16 places on 112-114) - read: as the shape review answered; checked: image (shape review, Brice Dudout), decode.
- 82 (113 r20), 27 (112 r32), 28 (113 r35) - read: letters (b+t "obtenir", t+o "aussitost", t+e "sorte"), not codes; checked: image (20 Dec 2026: each pair written with the spacing of the letters around it, under the gloss obtenir, aussi tost, -rte que), decode; proposed by the model run.
- "fa lle" (112 r28), "eaages" (118 r16) - read: unresolved; checked: image, decode (image of 20 Dec 2026: signs as transcribed, m q , f f hash and 3 = :3 Hbox o hash phi, the gloss above the second transcribed "chargera", probably charges, which the key does not give). On 30 Dec 2026 both readers read charges in the gloss at 118 r16, over 3 = :3 box oo hash phi: counted as read from the gloss (`dudout/reread-3012/`).
- "oedetb" (112 r31) - read: "oe" + codes 46 par and 28 le prince Maurice; checked: image (20 Dec 2026: the signs read as d e t b are the digit group 4 6 2 8, spaced like the codes 37 and 31 that follow), decode, gloss ("ou par M. le prince Maurice M. de Barneveld"); "oe" against the gloss's "ou" stays probable.

## Reading

`dudout/reading_1607-03-09.md`, `dudout/reading_1607-03-13.md` (French), with English translations
`dudout/translation_*_en.md`. Marks: plain = given by the key; `{…}` probable; `[…]` restored from the gloss;
`‹…›` unresolved; *italic* = clear in the letter.

### Reading count (cipher words only)

| letter | cipher words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|---|
| 9 March | 812 | 744 | 63 | 2 | 3 | 0.916 |
| 13 March | 473 | 387 | 77 | 7 | 2 | 0.818 |
| both | 1 285 | 1 131 | 140 | 9 | 5 | 0.880 |

With probable words, 0.994 and 0.981. Under the read bar counted on sure words, both letters are "read in part".

After the rare-code settlement of 20 Dec 2026 (below):

| letter | cipher words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|---|
| 9 March | 812 | 780 | 27 | 2 | 3 | 0.961 |
| 13 March | 473 | 431 | 35 | 5 | 2 | 0.911 |
| both | 1 285 | 1 211 | 62 | 7 | 5 | 0.942 |

Strict count after the maintainer decision of 20 Dec 2026 (below): the 57 words of the 9 March reading whose m the key
does not give are holes (`{m}` in the reading): 9 March 723 of 812 (0.890), 13 March 431 of 473 (0.911), both 1 154
of 1 285 (0.898). **The 9 March letter is under 95% on this count.** It comes back to 0.961 only if the image shows
those signs as crossed q (qbar, which the key gives as m).

Image check of 20 Dec 2026 (below, Transcription doubts): the unresolved run "oedetb" of 112 r31 is "x hash" + the digit
group 4 6 2 8, i.e. codes 46 par and 28 le prince Maurice under the gloss "par M. le prince Maurice": one unresolved word
read. **Strict count now: 9 March 724 of 812 (0.892; unresolved 2), 13 March 431 of 473 (0.911), both 1 155 of 1 285
(0.899; unresolved 4).** With every {m} word read the 9 March letter would be at 781 of 812 (0.962).

Image check of the `{m}` signs (20 Dec 2026, section below): 52 of the 57 words read. **Strict count now: 9 March 776 of
812 (0.956; 36 holes: 27 probable, 2 restored, 2 unresolved, 5 `{m}`), 13 March 431 of 473 (0.911), both 1 207 of 1 285
(0.939).** The 9 March letter is over 95%; the target as a whole is not, because of the 13 March letter.

Rereading of 30 Dec 2026 (section below), 13 March letter: **463 of 474 (0.977; 11 holes) with the key or the word written
over the cipher in 1607; 437 of 474 (0.922) with the key alone, which is under 95%.** 9 March unchanged at 776 of 812
(0.956). Both 1 239 of 1 286 (0.963).

Counted by subtraction from the table above: every word changed is a row of `dudout/holes_ledger_2026-12-20.tsv`
(36 in the 9 March letter; 42 probable and 2 restored in the 13 March letter). Cross-check with a mark counter over the
Reading sections, clear italics removed and apostrophes splitting words: 9 March 70 -> 34 holes of 858 words (0.918 ->
0.960), 13 March 88 -> 43 of 486 (0.819 -> 0.912). Those figures left the m of the secretary's hand unmarked; on the strict count of
the maintainer decision below the 9 March letter is at 0.890. The 13 March letter is under 95%: most of its 42 holes are words spelled with rare letter signs or garbled
letter runs, which need the image.

### What the cipher adds to the gloss as we transcribed it

The key reads the cipher independently of the gloss, so where they disagree the image of the gloss was re-read
against the cipher:
- "commissaire general des **Cordeliers**" (112 r33) and "le **Cordelier** sera de retour" (113 r36) where we had
  read "viures" and "vridelier": the envoy is the Franciscan Jan Neyen.
- "surtout desirant **l'Escluse**" (Sluis, 113 r6), not "l'eglise".
- "plus affidez **ministres** de cest Estat" (113 r19), not "ennemys".
- "**Ce Cordelier partit vendredi au matin**" (116 r25), not "ne conclure partit Baudrich au matin".
- "j'en ay faict les **interpretations**" (112 r18), "ceste **corde**" (113 r22), "**sans frequentation** de part
  avec part" (113 r12).
- Slips of 1607 (model run): the clerk normalised "que le [13]" to "le Roy" (112 r7); in 116 r19 he struck "tout"
  and wrote "part", correcting the encipherer's 64 for 46; "prince" omitted in his gloss of 112 r14.

## Rare-code settlement (20 Dec 2026)

Rule, written here before it was applied (20 Dec 2026, from `dudout/code_occurrences.tsv`, every code of the six views
with the gloss words above it):

- R1: a word whose codes and signs all have a value in `key.tsv` (not unresolved) that gives it, as transcribed, is read.
- R2: a code with few attestations gets a value when (a) the 1607 gloss above it gives that word at one place at least,
  (b) its initial letter fits the order of its series between its settled neighbours (both series are ordered by
  initial letter only: overlined D ~05-~07, I ~16-~19, L ~21-~27, M ~30-~33, N ~35-~39, O ~40-~42, P ~45-~53, Q ~54-~55,
  R ~58, S ~60-~63, T ~64-~68, V ~71; bare names 13-41, then A 59-66, B 69-70, C 73-78, D 83-87, E 90-96, F 98), and
  (c) every attestation gives sense with it. A gloss that disagrees at one attestation, or an attestation without sense,
  refuses the value.
- R3: in the secretary's hand (views 112-114) a bare number stands for either series; the word is read where one of the
  two values is the gloss's word at that place and the other gives no sense there.

Settled: 31 mon, 25 luy, 55/~55 qui, 71/~71 vous (the EM value "-ray" came from the following "diray"), ~39 non, ~17 ie,
~19 iour, ~30 mois, ~32 moy, ~42/42 on, ~49 plus, ~50 passage, 62/~62 sans, ~63 somme, ~27 leuee, 27 les Estats,
23 Archiducs, 40 Espagne, 36 Buzanval, 59 armes, 66 avec (not "Espagnol", which came from the following word), 69 bon,
76 car, 78 ceux, 85 des, 87 du, 95 ennemys, 98 fortresse; by R3, 21 le / l'Archiduc, 37 nous / Barnevelt and 46 par in the
secretary's hand. Refused: 38 (nostre/nos, but glossed "une" at 112 r12), 61 (agens, gloss "aydes" at 117 r01), bare 77
(118 r09 gives no sense), ~48 (118 r17), 96 (the gloss above it is "affirmant"), 24 at 113 r21 and 31 at 113 r27 (gloss
as transcribed disagrees), 47, 11. Values in `key.tsv` (class sure, with the places). **These values were set after the
held-out test of view 117 and are not covered by it**; every page has now been used, so no passage is left for a new
frozen test with `tools/holdout/`. What supports them is the period decipherer's own word above each code plus the
order of the nomenclator, not a measurement. Most of these values had been proposed by the model run of 7 Dec 2026
(`dudout/nomenclator_model_proposals.tsv`); what is new is the rule, the check of every attestation, and the refusals.

## Crossed-q image check (20 Dec 2026)

Rule, written before any crop was looked at: every sign under a `{m}` mark of the 9 March reading is located by aligning
the reading with the key's output sign by sign (`decryption_v4.txt` order, transcription x/y), cut from the full-resolution
openapi.bnf.fr scan (3969 px wide, tiles stitched; the transcription's coordinates are at half scale) as an enlarged crop
with no box or colour on the ink (a red tick in the white margin above and below marks the centre column), and judged
crossed / plain / cannot tell; a stroke that may belong to a gloss letter is "cannot tell". Controls mixed in under random
ids, judged before the key file was opened: q signs the key reads as a, chosen at random from the inventory rows that match
the gloss as a (match_a >= 6, match_m <= 1), and m signs that are not targets (qbar transcribed at 112 r22 x1839 and
113 r25 x1762, x1780; the q of "Mais" at 113 r06 x1626; qbar of Aerssen's own hand on views 116-118). Pass: no control
judged the wrong way. A word is read only if every one of its `{m}` signs is crossed.

- Round 1: 93 crops (69 targets, 14 a-controls, 10 m-controls). Round 2, after round 1 was unblinded: 20 crops, the four
  targets whose crop was centred one sign to the left of the q (the transcription's x runs short there: 112 r10, r17,
  r28, r30) re-cut one sign to the right, the five "cannot tell" re-cut larger, and 7 new a-controls and 5 new m-controls.
- Controls: a 19 plain, 0 crossed, 2 cannot tell (of 21); m 14 crossed, 0 plain, 1 cannot tell (of 15). No control wrong:
  passed. No target was judged plain.
- Targets: 64 signs crossed, 5 cannot tell (all five overlapped by the gloss line below). 52 words read, 5 stay holes.
- Crops in `img/crossed_q_check_2026-12-20/` (git-ignored); verdicts with positions in `dudout/crossed_q_check_2026-12-20.tsv`.
- An AI check of the image by a Claude agent, not a person's; the verdicts have not been seen by anyone else.

## Rereading of the 13 March letter (30 Dec 2026)

Files, rules and limits: `dudout/reread-3012/README.md`. One Claude agent reread views 116-118 row by row on the
full-resolution scans, knowing the filed reading; a second one, without key, transcription or reading, read the gloss and
the signs on strips (30 controls: 27 the same, 1 one letter off, 2 in part). No person has checked it.

| 13 March | read | words | share |
|---|---|---|---|
| filed on 20 Dec | 431 | 473 | 0.911 |
| key alone | 437 | 474 | 0.922 |
| key, or word written over the cipher in 1607 (#4889) | 463 | 474 | 0.977 |

- The key alone closes 25 of the 42 filed holes; 20 words filed as sure turn out not to be given in full by the key.
- A word resting on the gloss alone counts only where both readers read it there: 26 words (marked ° in the reading). Eight
  others stay holes, with the code 41, *le* at 118 r07 and the group i + 77 at 118 r09.
- Our earlier reading had errors: *cest Estat* is *cest esté*, *Ceste-ci* is *Ceste treve*, *souverainement* is
  *seurement*, *voulons* is *aurons à*, *ne prefereront rien* is *ne preparons rien*; full list in the README there.
- The refusal of 61 (20 Dec) rested on "aydes" at 117 r01, a misreading of the gloss: the image has *agentz*. The code
  still has one word only (agens), so it is not proof for itself.
- Rare signs: proposed values in `dudout/reread-3012/values.tsv`. `key.tsv` is unchanged.

## Access (20 Dec 2026)

Later the same day, from a local session: `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90609143/f112/full/200,/0/default.jpg`
answers 200 by curl (gallica.bnf.fr's own IIIF answers 403). The images can be cropped by script for the crossed-q check
from the x/y centres in `dudout/transcription/`; contact sheets were made that day (Transcription doubts), and later the sign-by-sign check (section above). `full/max` and `full/3969,` are capped (1984 and 1500 px wide); regions of up to 1500 px requested at their own size come at full resolution and were stitched. archive.org full texts (`_djvu.txt`) also open by curl.

This session ran in a cloud container with no browser: Gallica (gallica.bnf.fr IIIF, openapi.bnf.fr), archive.org's
data nodes, Delpher, DBNL and de-crypt.org were refused by its network proxy. No image was opened; the next session that
works on the images needs Gallica in a browser (Claude in Chrome) or a network that allows gallica.bnf.fr. None of these
sources is unavailable for good.

## Model run (independent reading by a Claude API run)

One run of a Claude model by API on the decryption, the gloss and the images (7 Dec 2026, after the session agents
stopped on the rare codes). **Independent reading by a Claude API run, not read by a person.** Its proposals are in
`dudout/nomenclator_model_proposals.tsv`: the two-series structure (alphabetical order 1.000 in each series,
p < 5·10⁻⁵ against 20 000 shuffles; merged series 0.55), 18 rare codes sure, 15 probable, 4 hypotheses. None of
them entered the measured table; in the reading every value that rests on them is marked `{…}`.

## Image check (issue 2371, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) checked the first eight cipher rows of the letter of 9 March (Gallica view 112) against Brice Dudout's `dudout/transcription/a112.tsv` and `decode_table_v3.tsv`. Reproduced here: his eight literal rows equal the rows `a112 r01`-`r08` of `dudout/decryption_v4.txt` (spaces ignored; r05 carries the dash and the `[?]`). His other points (`[b/h]` kept at r03, the open sign before the 2 of *differe[?]tes* at r05, h at the end of `venus 9 8 f dcurl h` at r06, the divider before `21` at r08) are shape readings of the scan; the scan was not opened here and his count of 304 entries was not reproduced. No key or reading change.

His "human review" is his own check with AI tools, not a second independent reader.

## Maintainer decisions, 20 Dec 2026

Delegated by Daniel Bourdeau to the coordinating session; no one was contacted.

1. The secretary's bare 21 and 37 (and 46 par, by the same rule) count as read where the 1607 gloss gives *le* or *nous* (or l'Archiduc, Barnevelt):
   the gloss is the period decipherment this target is read from (rule R3 above).
2. No m is given unmarked where the key gives another letter (README Conventions, 16 Nov 2026: every letter the reading
   gives that the key does not is marked). Every such m of the 9 March reading is marked `{m}` until the sign is checked
   on the image: 57 words, counted as whitespace-separated tokens of the Reading section that carry `{m}` (each listed at the end of `dudout/holes_ledger_2026-12-20.tsv`; m'a, m'en and ma are counted as words) (the q taken as m and the undecided q of `dudout/crossed_q_inventory_2026-12-20.tsv` where the
   reading gives m, and a few m read from other signs). Strict count: 9 March 723 of 812 (0.890), both letters 1 154 of
   1 285 (0.898). The 13 March letter (Aerssen's hand) is unchanged.

3. `outcome.class` is "read in part", not "already solved": the class is the state of the text (`profile.schema.json`),
   and "already solved" showed the extent as complete at 0.898. The 1607 interlinear decipherment stays recorded in
   `conditions.prior_solution` and in the method (key from adjacent plaintext).
4. The target is in the "read in part, open avenues" tier (README Conventions, 9 Dec 2026): 1 155 of 1 285 cipher words
   (89.9%; 9 March 89.2%, 13 March 91.1%, neither under 60%), key evidence from outside the text (the held-out view 117),
   siblings, clear pages, known keys and print done. The workable gaps (crossed q, rare letter signs) stay open.
5. Retry of the 131 holes (130 after decision 6) against the gloss, the nomenclator order and the siblings (`aerssen1601`, `jeannin1607`,
   `berny1607`): no word added. The remaining holes are codes already refused by the settlement rule, or letter runs with
   rare or garbled signs that the gloss names but the key does not give; counting them read would take the gloss's word
   for the cipher's, so they stay holes.
6. The run of 112 r31 transcribed as the letters "4 6 2 8" (decoded "detb") is read as codes 46 par and 28 le prince
   Maurice: the scan shows a digit group spaced like the codes around it, both codes are sure in `key.tsv` (46 bare in the
   secretary's hand by rule R3), and the gloss gives "par M. le prince Maurice" at that place. Counted as one unresolved
   word read (9 March 724 of 812). The transcription file `a112.tsv` and `decryption_v4.txt` are left as they were.
7. The crossed-q contact sheets are a check of the sign class, not of each word: no {m} word is unmarked on them.
8. Later the same day the sign-by-sign image check (section "Crossed-q image check") was run blind with 36 controls, none
   judged the wrong way: a `{m}` word is read where every one of its signs is a crossed q on the scan (52 words), and keeps
   `{m}` where any sign cannot be told (5 words). 9 March 724 -> 776 of 812 (0.956), both 1 155 -> 1 207 of 1 285 (0.939).
   This is an AI check of the image, not a person's; it is said so on the page and in the credits.
9. Signs the transcription has as 9, [9/q] or koppa that are crossed q on the scan (8 places), the q missing at the start of
   112 r22 (the a of matiere) and the doubled crossed q of 112 r36 (conformement) are read as seen; `a112.tsv`-`a114.tsv`
   and `decryption_v4.txt` are left as they were (as in decision 6), and the corrections are listed under Transcription doubts.
10. The target stays "read in part, open avenues": 0.939 overall, under 95% because the 13 March letter is at 0.911.
    The 9 March letter (0.956) keeps the state "read in part" too: its 36 holes include 27 probable words (codes refused by
    the settlement rule, garbled letter runs) that are not blocked from outside, so the read bar's "no gap untried / only
    externally blocked pieces open" condition is not met.
11. 30 Dec 2026, by the contributor, not a maintainer decision: decisions 5 and 10 were written before #4889, under which a
    word written over the cipher by the period decipherer counts as read. On that count the 13 March letter is at 0.977 and
    the two letters at 0.963; with the key alone the 13 March letter is at 0.922. The state is left to the maintainer.

## Remaining gaps

- Codes refused by the settlement rule or still without a value: 38/~38 (nostre/nos, glossed "une" once), 61 (agens / agentz, one word only), ~24 (leur) and ~7 (guerre), one word only each, bare 77 at 118 r09, 96, 47 (112 r15), bare 41 (117 r06, restored [Archiducs]), 11 (two minims), and single misfits (24 at 113 r21, 31 at 113 r27, 37 at 113 r03, 28 at 113 r35): about 12 cipher words - blocker: open-codes; one or two attestations each, and the gloss as transcribed disagrees or is silent.
- Five `{m}` words of the 9 March letter (consentement 112 r17, secretement 113 r07, immediatement 113 r21, mesmes 113 r27, ma 114 r01): one sign of each cannot be told crossed or plain on the scan - blocker: illegible; the tail of the q runs into the gloss line below and the stroke across it may be a gloss letter's, at full scan resolution (image check of 20 Dec 2026, `dudout/crossed_q_check_2026-12-20.tsv`); the other 52 `{m}` words were read on the scan.
- 13 March letter, 11 holes after the rereading of 30 Dec 2026: nostre and leur (116 r05), leur (116 r18), despescheront, huict (116 r23), voudront, code 41 (117 r06), plus (117 r09), guerre (117 r11), le (118 r07), i + 77 (118 r09) - blocker: workable; five of them were missed by the second reader because the strip was cut at the wrong place or the gloss stands higher up.
- Values of the rare letter signs (`dudout/reread-3012/values.tsv`) - blocker: workable; proposed, not tested on the 9 March letter.
- No other letter in this key is known; view 117 was the only page kept out of it, so the test is one page, and the codes settled on 20 Dec 2026 are not covered by it - blocker: no-key-material.

## Escalation

- [x] siblings: neighbouring records in BnF fr. 15952 (Buzanval, views 96-99 and 124) and `aerssen1601`, `jeannin1607`, `berny1607` checked: other systems.
- [x] clear-pages: the clerk's interlinear gloss of 1607 is the decipherment and is what the key was rebuilt from.
- [x] known-keys: `aerssen1601` (numbers 1-52), `jeannin1607` and `berny1607` do not match this key.
- [x] print: Vreede 1846 ends in November 1606 (checked empty, issue #1516); Van Deventer's *Gedenkstukken van Johan van Oldenbarnevelt* (archive.org gedenkstukkenva00devegoog and gedenkstukkenva00unkngoog, OCR text) searched 20 Dec 2026 for Villeroy, Aerssen, Cordelier, "huict mois" and March 1607: it prints Aerssen's letters to Oldenbarnevelt and the Neyen papers of the 1607 truce (nos. CXC-CXCVI), no letter of Aerssen to Villeroy; these two letters are not in it as far as the OCR shows.
- [x] key-rebuild: key rebuilt by EM alignment on five views, one page kept out for the pre-registered test; rare codes settled on 20 Dec 2026 from the gloss, the initial-letter order of both series and the sense (section above).
- [x] retry: unread groups retried with the key after the shape review (nine words changed); on 20 Dec 2026 every probable word retried against the settled codes (80 words now plain, `dudout/holes_ledger_2026-12-20.tsv`).
- [x] image: on 20 Dec 2026 every `{m}` sign of the 9 March letter checked on the full-resolution scan, blind, with 36 controls (52 words read, 5 illegible; section "Crossed-q image check"). The rare letter signs of the 13 March letter were looked at on 30 Dec 2026 (`dudout/reread-3012/`).

## Prior art

- catalogue.json, research/leads.json, targets, open pull requests (searched for Aerssen, Villeroy, 1607, 15952;
  origin/main 6544bd8076, 7 Dec 2026): nothing on fr. 15952.
- `targets/aerssen1601` (Aerssen to Oldenbarnevelt, 1601, Feyseel Nur) is another system (numbers 1-52).
- `targets/jeannin1607` and `targets/berny1607` (fr. 3516, George Lasry) are other keys (Jeannin's 53 la / 54 le).
- DECODE not checked for this shelfmark.

## Credits

Document found, cipher and gloss transcribed, key rebuilt and validated, letters read and translated by Claude agents
(Anthropic; one API run for proposals) run by Brice Dudout (`dudout`). Shape review of 16
signs: planche de formes, Brice Dudout. Images: Source gallica.bnf.fr / BnF.

20 Dec 2026: code-occurrence table, rare-code settlement, hole ledger and crossed-q inventory by a Claude agent in a
maintainer session, from the files above (no image opened); not checked by a person. Later the same day, contact sheets of the crossed q and the reading of 112 r31 on the `openapi.bnf.fr` scans, by a Claude agent, not checked by a person. Then the sign-by-sign crossed-q image check (blind, with controls) that read 52 `{m}` words: an AI check of the image by a Claude agent, not a person's.

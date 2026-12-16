# François d'Aerssen to Villeroy, The Hague, 9 and 13 March 1607 (BnF fr. 15952)

Status: read in part (both letters deciphered in 1607 by an interlinear gloss; our key, rebuilt from that gloss and validated on a page kept out of it, re-reads the cipher: 1 131 of 1 285 cipher words sure, 140 probable; Brice Dudout, 7 Dec 2026).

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
- Key file: `key.tsv` (117 entries, class sure / probable / unresolved / conflict, with attestation counts and the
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
- q in the secretary's hand (views 112-114, many places) - read: q, value a, but m where the sense wants it (aaec = avec, aent = ment); checked: decode; the crossed q was transcribed as plain q under the rule "a stroke through a tail is the decipherer's mark". Not re-checked sign by sign; the reading normalises it.
- y/eta, 9/q, b/8, koppa/9 (16 places on 112-114) - read: as the shape review answered; checked: image (shape review, Brice Dudout), decode.
- 82 (113 r20), 27 (112 r32), 28 (113 r35) - read: letters (b+t "obtenir", t+o "aussitost", t+e "sorte"), not codes; checked: decode; proposed by the model run.
- "fa lle" (112 r28), "oedetb" (112 r31), "eaages" (118 r16) - read: unresolved; checked: decode.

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

## Model run (independent reading by a Claude API run)

One run of a Claude model by API on the decryption, the gloss and the images (7 Dec 2026, after the session agents
stopped on the rare codes). **Independent reading by a Claude API run, not read by a person.** Its proposals are in
`dudout/nomenclator_model_proposals.tsv`: the two-series structure (alphabetical order 1.000 in each series,
p < 5·10⁻⁵ against 20 000 shuffles; merged series 0.55), 18 rare codes sure, 15 probable, 4 hypotheses. None of
them entered the measured table; in the reading every value that rests on them is marked `{…}`.

## Image check (issue 2371, 15 Dec 2026)

Craig Vander Galien (with Gemini and OpenAI Codex as tools, all internal) checked the first eight cipher rows of the letter of 9 March (Gallica view 112) against Brice Dudout's `dudout/transcription/a112.tsv` and `decode_table_v3.tsv`. Reproduced here: his eight literal rows equal the rows `a112 r01`-`r08` of `dudout/decryption_v4.txt` (spaces ignored; r05 carries the dash and the `[?]`). His other points (`[b/h]` kept at r03, the open sign before the 2 of *differe[?]tes* at r05, h at the end of `venus 9 8 f dcurl h` at r06, the divider before `21` at r08) are shape readings of the scan; the scan was not opened here and his count of 304 entries was not reproduced. No key or reading change.

His "human review" is his own check with AI tools, not a second independent reader.

## Remaining gaps

- Rare nomenclator codes (one to three attestations: 25, 27, 31, 38, 41, 47, 55, 59, 61, 62, 66, 69, 70, 71, 76-78, 85, 87, 95, 96, 98 and several overlined) are valued by context, the gloss and the alphabetical-order argument, not by the measurement - blocker: open-codes; workable with a further page or a second letter in this key.
- Crossed q (m) in the secretary's hand on views 112-114 was transcribed as plain q in many places and the reading normalises it - blocker: not-attempted; a sign-by-sign recoding on the images, not done. It does not change the counts (the key gives m where the sense wants it).
- No other letter in this key is known; view 117 was the only page kept out of it, so the test is one page - blocker: no-key-material.

## Escalation

- [x] siblings: neighbouring records in BnF fr. 15952 (Buzanval, views 96-99 and 124) and `aerssen1601`, `jeannin1607`, `berny1607` checked: other systems.
- [x] clear-pages: the clerk's interlinear gloss of 1607 is the decipherment and is what the key was rebuilt from.
- [x] known-keys: `aerssen1601` (numbers 1-52), `jeannin1607` and `berny1607` do not match this key.
- [n/a] print: printed editions of Aerssen's letters were not searched (the gloss already deciphers both letters); untried, not a blocker for the key.
- [x] key-rebuild: key rebuilt by EM alignment on five views, one page kept out for the pre-registered test.
- [x] retry: unread groups retried with the key after the shape review (nine words changed); five words stay unresolved.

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

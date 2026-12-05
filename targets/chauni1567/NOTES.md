# Informer's report "advertissement donné par Chauni", September 1567: a slow-poisoning plot overheard at an inn (Château de Pau, P.65.27.1)

Status: read in part (Brice Dudout, 2 Dec 2026; about 82 % of about 277 cipher words sure (228), about 91 % with the 21 probable words and counted by hand, under the 95 % rule; the letter's own pre-registered key test failed; values from the family key validated on fourquevaux1568, read-only).

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Images: **Musée national et domaine du château de Pau; photographs B. Lécussan.** The photographs were sent for private
study. **No image or derivative of them is in this repository**; publishing them needs the written consent of the
château's director.

## The document
Musée national et domaine du château de Pau, **P.65.27.1** (CCFr ark:/16871/004b1564485; gift of the Société des amis
du château, 1965, bought from Charavay). One leaf, recto and verso, paper mounted on silk. Heading "Du Dimanche xxvj
sept.bre 1567"; the museum's inventory also says 26 September. 26 September 1567 (Julian) was a Friday; the Sunday
was the 28th. The contradiction is in the original and is left as it is. Endorsement in another hand: "advertissement
donné par Chauni".

A Catholic informer, lodged for six months at an inn, overhears through a thin wooden partition two young gentlemen
from the Spanish Netherlands. They speak the language of Artois or Hainault, and one also speaks Spanish. They pray in
clear for their "enterprise" against one "who abuses the royal authority", and that God may "call His Majesty to
you". The cipher passages give the plan: a **slow poison** taken in food or drink; loss of appetite after five or six
days, three or four months of languor, no medicine able to help, and an autopsy that would find only a natural death.
They have 4,000 florins. Asked by the informer, their servants say the elder is a gentleman from near Brussels and the younger comes from between Mons and Valenciennes. The cipher of line 1 reads
"arrived in this town of Chauny" (Picardy); the inn is on the road to Saint-Quentin. The catalogue links the piece to
the Protestant plot of Rozay-en-Brie (Surprise de Meaux, 26-28 September 1567); that link comes from the catalogue,
not from the text read here.

## Prior work
- **Bulletin de la Société des amis du château de Pau, no. 30 (1966), p. 22** (sent by the museum): a short
  acquisition notice. It summarises the letter and quotes only **clear** passages (the prayer, the closing lines),
  notes the endorsement "advertissement donné par Chauni", and says the cipher "does not seem very difficult". It
  gives **no transcription or reading of the cipher**: no poison, no florins, no Netherlands.
- So Chauni is the informer's name as given by the endorsement. The cipher's "ville de Chauny" is compatible (a man
  named after his town, or a namesake).
- No edition and no reading of the cipher found elsewhere (CCFr notice; Internet Archive OCR; search not exhaustive).
  This repository (catalogue.json, research/leads.json, targets/, open pull requests, main of 2 Dec 2026): nothing on
  Pau, Chauni, Chauny, Rozay or P.65.27.

## The cipher and the key
Homophonic symbol substitution, the same family as Charles IX's cipher with Fourquevaux in 1568 (`fourquevaux1568`):
mostly one sign per letter (e = aʒ, ω, ʒ; a = ϖ, u; o = ꝏ; i = o, ſ; n = 4; s = ∴; l = ×, φ; c = 8; h = c; y = ꝥ ...),
a few codes (que, qu, si, comm, par, faict) and a few unresolved signs. 1,463 cipher signs (recto 1,137, verso 326).

1. Blind transcription by an agent with no values and no earlier notes (`dudout/transcription/RELEVE.txt`, 62 labels),
   frozen (`SHA256-RELEVE.txt`).
2. KEY-v1 (44 entries, `dudout/KEY-v1.json`) built on the recto only, from the Fourquevaux family and the clear
   context.
3. Pre-registration (`dudout/PREREG-chauni-v1.md`) and manifest stamped RFC 3161 by freetsa.org at **2026-12-02
   12:50:40 GMT**. One measure on the verso. There is no clear for this letter, so the metric was lexical cover
   (share of decoded letters covered by a 6,084-form word list from Douais 1897 and the recto's clear), with 200
   permuted keys.

| | value |
|---|---|
| verso cipher groups / signs / decoded letters | 20 / 326 / 330 |
| lexical cover | **0.873** |
| 200 permuted keys (seed 1567) | max 0.787, mean 0.579 |
| rule | ≥ 0.85 and ≥ max + 0.30 |
| verdict | **FAIL** (bar reached, margin not) |

The metric was poorly chosen: a word list full of 2-3 letter words also covers 58-79 % of random decodes, so the
+0.30 margin could not be reached. Declared, not retried. Deviations declared in the pre-registration: a first agent,
stopped by a full disk, had seen the recto before the blind transcription; and a decode of the verso with a starter
key (24 values) was displayed by mistake before the pre-registration.

4. Blind re-reading of the doubtful lines on better photographs (`transcription/RELEVE-BIS-v1.txt`, stamped 16:38:49
   GMT, before the old transcription was reopened), compared position by position in `ADDENDUM-BIS-v1.md` (stamped
   16:40:37 GMT). Declared: the re-reader was not blind to the key. KEY-v1 and RELEVE.txt are unchanged.
5. The Fourquevaux 1568 key v2 then **passed** its own pre-registered held-out test (0.874 vs 0.309). The Chauni labels
   were matched by shape to that key (`family-mapping.md`): 31 signs have the same value, three values of the
   re-reading are confirmed (ꝥ = y, ∞ = b, ♯ = z), and two are new (‥ = par, q = faict). Read-only, no new measure.

There is no unused portion of this letter left, so the letter cannot test a key again. The reading rests on the
family key validated on fourquevaux1568.

## Reading (`reading.md`)
About 277 cipher words, about 24 unresolved. The contributor's hand count is **about 91 % read by sense** (about 253/277), which includes the probable words (the Fable proposals among them). **Sure words only** (rule of 19 Nov; round 12 review, 5 Dec 2026): a script run on the "French, as read" section of `reading.md` (clear « » passages and remarks removed) finds 228 words outside { } and ‹ ›, 21 in { } (probable) and 12 ‹› groups, so 228/277 = **about 82 %** sure (the 228 still hold a few [restored] words, about five); under the 95 % rule, so **read in part**. The probable words are holes in the sense of the 19 Nov rule. The block R33-R43 (about 700 letters) reads at about 97 %, but it was not fixed in
advance and is not used for the status.

## Transcription doubts
- R01, sign 1 - read: crossing-out, not a letter; checked: second set of photographs, blind re-reading
  (ADDENDUM-BIS-v1.md); the word starts at the next sign: Chauny.
- `t` (R30, R32, R33, R38, R39, R41, R42, V06) - read: y (ꝥ, bent cross); checked: photographs, decode, family key;
  KEY-v1 had n.
- `e3?` R36, R37 - read: C (p) "perdre", "petite"; checked: second photographs, decode.
- `4 m` R39 - read: 4i n "quatre"; checked: second photographs, decode.
- `ow` / `inf` R35, R37 - read: inf (b) "boyre", "belle"; checked: second photographs, family key.
- `q` R12, R18 - read: faict; checked: decode, family key (KEY-v1 had a).
- `tt` R18, R40 - read: unresolved in R18, "ne" in R40; checked: decode; not the Fourquevaux "Sa Majesté" sign.
- R31 n°28, R34 n°5 - read: inf (b): "{brusler} {vif}", "pourra il {bi}[en]"; checked: blind sign plate chauni-0212
  (3/3 hidden controls; Brice Dudout's notes "variants" pair inf and ow, both b in the family key).
- R28 n°1 ({Lors}), V02 n°1 (‹?›) - read: unchanged; checked: blind sign plate chauni-0212, answer "none / other
  form": not confirmed by the plate; no second plate on these positions.
- V04, V06, V07-V09 - read (corrected 3 Dec 2026): V04 "allons", not "n'allons" (the `4 a3` insertion of the second
  pass was a crop overlap, already rejected in ADDENDUM-BIS); V06 "allerent disner à {Noyon}" (clear "disner", not
  "disoit"); V07-V09 the servants answer ("Je demanda a leurs seruiteurs … dont estoient leurs maistres": "ce‹…›luy du
  vieil me dist qu'il estoit gentilhomme…"), so the restored "[le maistre]" is dropped; checked: our own hostile
  re-reading (Opus), then one blind Fable 5.2 pass on cut-outs of V04-V09 (read first without our proposals; it gives
  the same three readings). Count unchanged then (about 255/280).
- V04, V06-V07 - read (3 Dec 2026, integrated as probable on Brice Dudout's instruction, **Fable proposals (API), not
  re-read by a person**): V04 "au {presche}" (`wb m / C lam w 3pt / 8 c w`: only the word division changes, the
  restored z is dropped; V05-V06 "a la presc|he" agrees); "le {ministre}" (`n o 4 o 3pt z w` plus an interlinear `lam`
  seen by Fable, one sign more than the transcription, none changed); V04 end `Hz?` / `dl hz` (doubtful in both passes,
  read "{du}") is a clear "{Ilz}" before the clear plural "fermerent"; V06 clear "{Icelle faicte, monterent a cheual}"
  (transcribed "Jacle? faicte monteure arsenal"); V07 clear "{ainsy que ilz bridoient leurs cheuaulx}" (transcribed
  "Ami? / z? Q? hz / bradouin leurs …": the doubtful group is abbreviated clear, ꝙ = que). Checked against the frozen
  transcription, KEY-v1 and the family values: no sure sign is contradicted; none rejected. No new measure. Count: about
  253/277 (91.3 %), about 24 unresolved.
- R28-R29, V01-V07, V12 - read: unresolved stretches as marked in reading.md; checked: two blind passes; no single
  sign decides a word there (see `dudout/planche-0212/REGLE-SELECTION.md`).

## Remaining gaps
- R28-R29 (‹uc›, ‹en oe›, ‹ou d ron ira›) - blocker: illegible; no single sign decides a word (R31 and R34 were
  settled by the blind sign plate chauni-0212).
- Verso V01-V07 and V12 (short broken stretches) - blocker: illegible; same.
- Signs with no sure match in the family key (ZZ, LAM, pd, d, e3, 6, X*, ss, tt, Q, sq, rho, II, oob, 8b, k, ff, Hz,
  B, 4b, i) - blocker: open-codes; values kept as probable.
- No held-out text left to test a key on this letter - blocker: too-short; only another piece of the same cipher with a
  clear would allow it.

- Conditions of use of the images: the museum sent the photographs "for private study"; whether that covers reading them with an AI assistant, including the verso cut-outs sent to the Fable pass, was asked of the contributor on 3 Dec and not answered by 5 Dec (CONTRIBUTING, conditions of use). No image is in the repository.
- The five probable Fable readings of V04-V07 were not re-read by a person on the photographs: owed by the contributor.

## Escalation
- [x] siblings: fourquevaux1568 (same cipher family) validated and used.
- [x] clear-pages: the clear passages of the letter frame every cipher passage and were used for context.
- [x] known-keys: the Fourquevaux 1568 key v2 (validated) applied read-only.
- [x] print: Bulletin no. 30 (1966), p. 22: clear quoted, cipher not read.
- [x] key-rebuild: KEY-v1 built on the recto, tested once on the verso (failed, poorly discriminating metric, declared).
- [n/a] retry: the verso is spent; no fresh portion in this letter.

## Files added at the round-12 review (5 Dec 2026), not the contributor's
Asked on 3 Dec and not supplied by the contributor, so derived mechanically from frozen files: `dudout/KEY-FAMILY-v2.json` (KEY-v1, unchanged, plus the five family values of `family-mapping.md`: t = y, inf = b, # = z, 2pt = par, q = faict), `dudout/tools/decode_family.py` and `dudout/DECODE-FAMILY-v2.txt`, the unedited decode of the frozen `RELEVE.txt` with that key, sign by sign, clear passages skipped, unknown signs `#`. It is the raw decode before the re-reading (`RELEVE-BIS`, sign plate, hand corrections), so it differs from `reading.md` where those were applied. It is a read-only reconstruction, not a new measure.

## Credits
Musée national et domaine du château de Pau; photographs B. Lécussan (the museum also sent its 1966 bulletin and
checked the inventory date). Brice Dudout chose the target and set the rules; the transcription, key, measure, reading
and write-up were done by Claude Opus 5.5 agents.

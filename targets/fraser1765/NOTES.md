# Fraser to Gage, Illinois, 1765: the cipher postscript

Status: in progress — deciphered in part; not finished and not independently reviewed as a reading.

Andrew Beling, with AI agents. William L. Clements Library, Thomas Gage Papers, American Series vol. 137 folder 4: https://quod.lib.umich.edu/g/gage/gage.2137.041, images 29–30. The report is dated 27 April 1765; the postscript describes later events (about late April to mid-May), and the docket says received 25 September. English; a letter-for-letter substitution with word breaks.

## Audit correction: the frozen rule and the saved count differ

The earlier six-reader tables contain **92 of 140** accepted cipher word slots (65.7%), 10 sure-but-not-word and 38 doubtful; 519 of 563 aligned units are sure. This recount reproduces the saved summary exactly. But it does not implement the frozen plan literally. The plan requires at least four equal first choices and at most one doubtful mark among those four or more readers. The script instead requires at least three unmarked readers, allowing two or three marks when five or six agree. These are not equivalent.

Applying the literal frozen rule, with the same alignment, accept lists and key, gives **75 of 140 (53.6%)**, 7 sure-but-not-word and 58 doubtful; 476 of 563 units are sure. Forty-three units change from sure to doubtful. This is the headline count; 92/140 is retained only as the earlier, looser implementation. Neither recount is a fresh test of the key. The six-reader first-choice count, ignoring marks, remains 107/140. The earlier four-reader rule gave 77/140 (99 by first choices). Different rules are not a monotone series of improved results.

The initial solver's 137/139 was based on key-assisted corrections, not blind transcription, and is withdrawn. Its correction count was 46, not 47. No adjustment here was chosen to improve English. `decode.py` reproduces the literal-rule tables; `records/round3/` preserves the original script and results unchanged.

## Transcription and system

Six blind AI readers (SA, SB, VA, VB, E, F) saw no key or decode. Their files are in `readers/`; the aligned readings retain all 563 positions, including missing-reader positions as holes. The two latest readers used a value-free alphabet sheet chosen by agreement among the first four. Alignment joins or splits uncertain gaps by position, as recorded in the frozen alignment script; it is not a new independent seventh reading. E/F agree on first choice in 543/563 positions (96.4%), with 120/140 identical word slots before the separate consistency script's segmentation.

The reciprocal pairs are AQ BW CG DX EV FY HO IN KS LU MT PR. The method is **key recovered from ciphertext-only**. The later clear letters confirmed context; they did not supply the key. `key.tsv` gives both directions. In accepted literal-rule words, A→Q and D→X are unattested: reciprocity in these directions is an assumption. J and Z are unrepresented.

Directional attestations under the literal rule:

```
KEY ATTESTATIONS in READ words (cipher letter -> plain letter: count)
  AQ: cipher a->q   0   cipher q->a  20
  BW: cipher b->w   4   cipher w->b   2
  CG: cipher c->g   6   cipher g->c   2
  DX: cipher d->x   0   cipher x->d   8
  EV: cipher e->v   1   cipher v->e  23
  FY: cipher f->y   3   cipher y->f   6
  HO: cipher h->o  24   cipher o->h  20
  IN: cipher i->n  12   cipher n->i  19
  KS: cipher k->s  11   cipher s->k   0
  LU: cipher l->u   7   cipher u->l   1
  MT: cipher m->t  40   cipher t->m   9
  PR: cipher p->r  11   cipher r->p   5
```

## The three pre-set tests, including every miss

1. Plan 1, frozen 11:45:19 EST: **void**; fitting score 0.662 failed the 0.70 gate. SHA256 958b3b7179445934ae21b37a96d47711d052734b4a0b75ce28888cd10e55c7f3.
2. Plan 2, frozen 11:47:49 after plan 1, key fitted by hand on fitting lines: **miss**, 40/59 held-out words = 0.678 against 0.80. The 1,000 shuffled keys reached at most 0.254. SHA256 01506f7713f9ee983b786c5ea84b6df9f778525717dab30bd585552d9b48a55a.
3. Independent blind transcription test, frozen 11:57:13: **miss**, 99/122 = 0.811 against 0.85. The 1,000 random paired keys: mean 0.040, 99th percentile 0.148, maximum 0.197. SHA256 93e05f22c156acfc2c3ca9b304e4cce3fdc33231fd89e13c6e7ecd37b7f24169. Two word-list false positives (alb, sous) make even 99/122 optimistic; 97/122 excludes them.

Frozen plans, hashes and outputs are in `records/solver/` and `records/verifier/`. The round-three plan SHA256 is 92d87b71051c05329b6df5d678b7faadb258cf053bf47db32df32552f358d752. Its E/F consistency check is **not a test**: 94/118 = 0.797; strict 70/81 = 0.864; 1,000 random paired keys maximum 0.195. No mark was set. No test was rerun for this package.

## Reading

`transcription.txt` is the consensus; `mechanical.txt` applies the key without corrections; `diplomatic.txt` and `data/six_words.tsv` mark every departure. Plain words count as accepted. Square brackets propose a word despite sure letters that do not decode to it; braces propose sense where letters are doubtful. Every marked word is excluded. Accepted historical forms and split parts include ed, sa + tisfy, oau, vous, st, mr, iust and igo. The heading and struck-through word are excluded from the 140 cipher slots. This is a slot-based count: joining modern word divisions would change the denominator.

DIPLOMATIC READING (plain = READ; [w] = all letters sure, decode is not the word; {w} = readers disagree)
P1L01: {after} {writing} {this} {letter} i {dispatched}
P1L02: {an} indian {off} {with} [it] but was {soon} {inform-}
P1L03: ed that {there} {were} others {waiting} {to} {take}
P1L04: {it} {from} {him} i {luckily} had iust {time}
P1L05: to {recover} it {before} {it} {fell} in to {their}
P1L06: {hands}
P1L07: {the (conjecture)} {Sautous (Sauteurs)} [Pous (conjecture: Potawatomi)] of st {Joseph}
P1L08: and {part} of {several} other {nations}
P1L09: came {here} and after {getting} {drunk}
P1L10: {took} {all} {my} men [prisoners] i escaped {myself}
P1L11: but hearing that {they} {were} going to put
P1L12: them to [death] i {gave} {myself} up to them {to}
P1L13: {share} the [fate] [of] my poor men or {endeavour}
P1L14: to sa tisfy them {by} this step i {luckily}
P1L15: {preserved} their {lives} and {brought} {them} to
P1L16: a {disposition} for {peace} they wait to
P2L01: hear of mr {Crogan (Croghan)} {arrival} at the oau
P2L02: [-bache] and go {afterwards} to the {rende-}
P2L03: vous with the rest igo along with
P2L04: them


### Modernised contextual reconstruction — not a measured reading

The following fluent presentation supplies all marked words from sense; those supplies remain conjectural and must be checked against the diplomatic text. `modernised.txt` retains uncertainty marks for safer reuse.

"After writing this letter I dispatched an Indian off with it, but was soon informed that there were others waiting
to take it from him. I luckily had just time to recover it before it fell into their hands. The Sauteurs, Pous
[Potawatomi] of St. Joseph and part of several other nations came here, and after getting drunk took all my men
prisoners. I escaped myself, but hearing that they were going to put them to death, I gave myself up to them, to share
the fate of my poor men or endeavour to satisfy them. By this step I luckily preserved their lives and brought them to
a disposition for peace. They wait to hear of Mr. Croghan's arrival at the Ouabache [Wabash] and go afterwards to the
rendezvous with the rest. I go along with them."

### Sure signs that do not give the sense

The seven literal-rule sure-but-not-word slots are listed below. The older ten-slot list additionally included all, myself (P1L10), and disposition; these become doubtful under the literal rule.

- P1L02.5: nn → ii; proposed [it].
- P1L07.3: khlk → sous; proposed [Pous (conjecture: Potawatomi)].
- P1L10.5: rpikhivpk → prnsoners; proposed [prisoners].
- P1L12.3: avqmo → qeath; proposed [death].
- P1L13.3: yamv → fqte; proposed [fate].
- P1L13.4: oy → hf; proposed [of].
- P2L02.1: wqqcv → baage; proposed [-bache].

Earlier image examinations suggest: nn has two minims where nm is needed; prisoners has a dotted plain i left unenciphered; fate has plain a and of plain o; death and endeavour may use an x drawn like ae. These are proposals, not corrections to the transcript. The K-form capital gives s where Pous would need p. **Pous**, linked contextually to French Poux and Fraser's clear Pottowottamies, and **the** at P1L07 are conjectures: the latter has a sure final b, decoding w rather than e. Oau-bache has q and c where sense would need g and o; a human examination may distinguish a slip from a letter-form error. Reader doubts and sure disagreements are preserved in the per-word table.

## Transcription doubts

Every word slot that the literal six-reader rule did not accept (58 doubtful, 7 sure-but-not-word) was checked again on
the Clements scans (images 29-30, full size) on 13-14 December 2026 by a further AI agent of ours, working on enlarged,
contrast-adjusted crops and same-scale comparisons of letter forms; no person has checked it. That agent had seen the
earlier consensus before reading, so this is a careful image check, not a seventh blind reading. Its readings were frozen
(`records/image_check/image_reading.tsv`, SHA-256 in `image_reading.sha256`) before they were compared with the six
readers (`records/image_check/compare.tsv`). Capitals in the cipher word mark the units that had been in doubt.

Two findings about the hand decide many lines below. First, the final "e-sign" read o by SA and SB and v by VA, VB, E and F is the writer's v: side by side at the same scale, the
  disputed final signs (there, were twice, take, time, before, here) have the open top and the curled right stroke of
  the sure v of "the" and "came", not the closed oval of the sure o of "with". Second, the writer's g and q have the same form (a closed bowl with a straight descender) in words where every reader agreed
  (g of escaped and luckily, q of escaped, and, was, after); only a looped descender marks a g. A g/q doubt is therefore
  not settled by the image, and agreed g/q letters elsewhere rest on the readers' agreement, not on a visible difference.

Result: of the 65 slots, 32 are settled and decode to the word, 4 more are settled but do not give the word
(the at P1L07, myself at P1L12 with a plain s, disposition with x for r, afterwards with o for e; added to the seven
earlier ones), and 22 stay open. With the 75 accepted words this makes 107 of 140 (24 of the 32 judged firm, 8
moderate). The headline count in this package stays the literal-rule 75/140, because the image check is one AI agent's
judgement and not a person's reading.

- Qymvp (P1L01.1, {after}) - read: Qymvp; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: l y m ?v ?p | l y m ?v ?p | ?q y m ?v p | ?q y m ?v p | ?l y m v p | ?x y m v p); open: the image does not settle it: capital is the 2-shaped form (oval head, diagonal, flat foot) usual for Q but close to this period's L; v (open cup, curled right stroke) and p (stem above and below line, bowl) are clear
- bpNmnic (P1L01.2, {writing}) - read: bpNmnic; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: b ?p ?n m n i c | b p n m n i c | b p n m n i c | b p ?n m n i c | b p n m n i c | b p n m n i c); settled on the image, decodes to the word: third letter two minims with an arch: n, no r shoulder
- monK (P1L01.3, {this}) - read: monK; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m o n ?k | m o n ?k | m o n ?k | m o n ?k | ?m o n k | ?m o n k); settled on the image, decodes to the word: last letter stem with small loop and leg kicking right: k, not the arch of h, no bowl of p
- UVmmVp (P1L01.4, {letter}) - read: UVmmVp; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?tt v m m v p | ?u v m m v ?p | u ?v m m ?v p | u ?v m m ?v p | ?u v m m v p | ?u ?v m m v p); settled on the image, decodes to the word: first sign an enlarged u (two tall strokes joined at foot, blotted top, no crossbar, two strokes only so not w); second and fifth signs open cups with curled right stroke: v
- xnkrGmgoVx (P1L01.6, {dispatched}) - read: xnkrGmgoVx; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: x n ?k ?r ?g m g o ?ov x | x n k r g m g o o x | x n k r ?g m g o ?v x | x n k r ?q m g o v x | x n k r q m g o ?v x | x n k r g m ?g o v x); open: the image does not settle it: fifth letter closed bowl with straight descender: the writer's g and q have this same form (montage_g_q.png); ninth unit: o then v both present (v settled)
- Qi (P1L02.1, {an}) - read: Qi; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: q ?i | q ?i | ?q i | ?q i | q i | q i); open: the image does not settle it: first letter the shared g/q form; second a short undotted minim at x-height (i, not an apostrophe)
- Hyy (P1L02.3, {off}) - read: Hyy; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?h y ?y | ?h y y | h ?y y | h y y | h y y | h y y); settled on the image, decodes to the word: looped ascender with arch to baseline: h; no loop and leg of k
- bNmo (P1L02.4, {with}) - read: bNmo; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: b ?n m o | b ?n m o | b ?n m o | b n m o | b n m o | b n m o); settled on the image, decodes to the word: second letter n
- nn (P1L02.5, [it]) - read: nn; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: n n | ?n ?n | n n | n n | n n | n n); settled on the image, does not decode to the word (writer's slip or plain letter): two n's, four minims in all; nm (it) would need five
- kHhV (P1L02.8, {soon}) - read: kHhV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?k h h ?s | k k h ?o | k k h ?w | k ?k h ?v | k ?k h ?v | k k h ?v); open: the image does not settle it: second letter arched: h (settled); last sign heavily blotted round sign with a dot above; neither the readers' o/v/w/s/d nor an i is clear
- niGhpt (P1L02.9, {inform-}) - read: niGhpt; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: n i ?g ?h ?p t | n i g h p t | n i ?y h p t | n i ?g ?h ?p t | n i g h p t | n i ?g ?h p t); open: the image does not settle it: third letter c-shaped left part joined to a long straight descender: closer to the writer's g/q form than to his y (u-shaped left part); h and p settled
- moVpV (P1L03.3, {there}) - read: moVpV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m o v p o | m o v p o | m o ?v p ?o | m o v p v | m o v p ?v | m o ?v p ?v); settled on the image, decodes to the word: medial and final signs both open cups with the right stroke rising and curling (montage_final_signs.png); the o of the same word is a closed filled oval
- bvpV (P1L03.4, {were}) - read: bvpV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: b v p o | b v p o | b ?v p ?v | b v p v | b v p ?v | b v p ?v); settled on the image, decodes to the word: final sign the v form, not the closed o
- bqnmniV? (P1L03.6, {waiting}) - read: bqnmniV?; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: b q n m n i ?o | b q n m n i o | b q n m n i ?e | b q n m n i ?e | b q n m n i ?o | b q n m n i ?e); open: the image does not settle it: final sign blotted loop with a long rising exit stroke; looks like the writer's v or a flourished o; not his c
- mH (P1L03.7, {to}) - read: mH; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m h | m ?h | m h | m ?h | m h | m h); settled on the image, decodes to the word (moderate): small arch, no loop: h
- mqSV (P1L03.8, {take}) - read: mqSV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m ?g ?s o | m g s o | m q s ?v | m q s v | m q ?s ?v | m q ?s ?v); settled on the image, decodes to the word: third letter the writer's short s (diagonal with loop at foot, same as last letter of xplis); final sign v form
- Nm (P1L04.1, {it}) - read: Nm; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?n m | ?n m | ?n m | ?n m | n ?m | n m); settled on the image, decodes to the word (moderate): blotted, but five minims in all with entry hook: n + m; no w form visible
- yPhT (P1L04.2, {from}) - read: yPhT; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: y p ?hl t | y p h ?t | y p ?h t | y ?p h t | y p h t | y ?p h ?t); settled on the image, decodes to the word: second letter descender with bowl: p, not k; last letter short stem with crossbar: t
- oHt (P1L04.3, {him}) - read: oHt; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: o ?n t | o ?n t | o ?h t | o ?h t | o ?h t | o ?h t); open: the image does not settle it: middle letter under a blot with a faint stroke rising from it: h or n cannot be told
- ulgSnuF (P1L04.5, {luckily}) - read: ulgSnuF; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: u l ?g ?s n u f | u l g s n u ?f | u l g s n u f | u l g s n u ?f | u l g ?s n u f | u l g ?s n u f); settled on the image, decodes to the word: fourth letter the short s form, not a closed o; last letter long looped f, no bowl
- mnTV (P1L04.8, {time}) - read: mnTV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m n ?t o | m n t o | m n ?l o | m n ?l ?v | m n ?l ?o | m n ?l ?v); settled on the image, decodes to the word: t has a crossbar on both sides of the stem; final sign v form (z031_time.png)
- PvghCvp (P1L05.2, {recover}) - read: PvghCvp; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?p v g h ?c v p | h o g h e v p | ?p ?v g h e v p | ?h v g h e v p | h v g h ?e v p | p v g h ?e v p); open: the image does not settle it: first letter stem above and below line with bowl: p (settled); fifth letter looks like c (no eye), with interlinear v above and a mark below; the writer's e normally shows an eye
- wvyhpV (P1L05.4, {before}) - read: wvyhpV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: w v y ?h p o | w v y h p o | w ?v y h p ?o | w v y h p ?v | w v y h p ?v | w v y h p v); settled on the image, decodes to the word: final sign v form
- Am (P1L05.5, {it}) - read: Am; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?a m | a m | ?a m | ?a m | ?a m | ?a m); open: the image does not settle it: first letter a closed blotted bowl like the writer's a; an n is not visible but the blot could hide it
- yVuu (P1L05.6, {fell}) - read: yVuu; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: y o ?u ?u | y o u u | y v u u | y ?v u u | y v u u | y ?v u u); settled on the image, decodes to the word: second sign open cup: v
- moVNp (P1L05.9, {their}) - read: moVNp; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m o ?u n p | m o v ?n p | m o ?v n p | m o ?v ?n p | m o ?v n p | ?m o ?u n p); settled on the image, decodes to the word (moderate): faint, at the page edge: cup with rising right stroke (v), then two minims (n)
- oqixH (P1L06.1, {hands}) - read: oqixH; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: o q i x ?k | o q i x k | o q i x h | o q i x h | o q i x ?k | o q i x k); open: the image does not settle it: last letter stem with a separate upright right stroke, h-like; the k loop is not visible but the junction is faint
- Mob (P1L07.1, {the (conjecture)}) - read: Mob; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?h o b | ?h o b | m o b | m o b | ?m o b | n o b); settled on the image, does not decode to the word (writer's slip or plain letter): capital M with entry hook, closed o, b with looped ascender and bowl: decodes thw, not the
- kGlXNhlk (P1L07.2, {Sautous (Sauteurs)}) - read: kGlXNhlk; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: k ?g l ?an h l k | k g l ?an h l k | k g l ?an h l k | k q l ?m h l k | k q l ?m h l k | k q l ?an h l k); open: the image does not settle it: second letter shared g/q form; fourth unit is a looped sign touching a diagonal (a or x form) followed by two minims (n) with a dash above, not a plain m
- Khlk (P1L07.3, [Pous (conjecture: Potawatomi)]) - read: Khlk; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?k h l k | k h l k | k h l k | k h l k | k h l k | k h l k); settled on the image, does not decode to the word (writer's slip or plain letter): agree with earlier: the shared K/R capital
- NhkVXo (P1L07.6, {Joseph}) - read: NhkVXo; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: n h k o ?x o | n h k o ?v o | n h k ?v x ?o | n h k ?v ?x o | n h k ?v ?x ?o | n h - ?v x ?o); open: the image does not settle it: fourth sign v (open cup), sixth a closed dark o (both settled); fifth sign a looped crossing sign like the writer's x, not clearly his r
- Rqpm (P1L08.2, {part}) - read: Rqpm; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?r q p ?u m | ?r g p u m | r q p - m | ?r q p - m | ?r q p ?a m | r q p - m); settled on the image, decodes to the word (moderate): first letter the writer's r with long flag; between p and m only a faint joining stroke, no separate letter
- kvEvpqu (P1L08.4, {several}) - read: kvEvpqu; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: k v ?e v p q u | k v ?e v p q u | k v ?e v p q u | h v ?e v p q u | k v e v p q u | ?h v ?e v p q u); settled on the image, decodes to the word (moderate): third letter has a small eye at the top: e
- iGmnhik (P1L08.6, {nations}) - read: iGmnhik; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: i ?q m n h i k | i q m n h i k | i q m n h i k | i ?q m n h i k | i q m n h i k | i q m n h i k); open: the image does not settle it: second letter shared g/q form
- ovpV (P1L09.2, {here}) - read: ovpV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: o v p o | o v p o | o v p v | o v p v | o v p ?v | o v p ?v); settled on the image, decodes to the word: final sign v form
- cUmmnic (P1L09.6, {getting}) - read: cUmmnic; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: c ?u m m n i c | c v m m n i c | c ?v m m n i c | c ?v m m n i c | c ?u m m n i c | c ?u m m n i c); open: the image does not settle it: second letter two pointed minims without the curled right stroke: looks like u (would decode glttting); left open rather than called a slip
- xpliS (P1L09.7, {drunk}) - read: xpliS; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: x p l i ?s | x p l i s | x p l i s | x p l i s | x p l i ?s | x p l i ?s); settled on the image, decodes to the word: last letter the short s form, comma after
- mhhS (P1L10.1, {took}) - read: mhhS; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m ?k h ?s | m h h s | m h h ?s | m h h ?s | m h h ?r | m h h ?r); settled on the image, decodes to the word: last letter the short s form (diagonal rising from a heavy foot), not the flagged r
- quU (P1L10.2, {all}) - read: quU; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: q u ?u | q u w | q u ?w | q u w | q u w | q u ?w); settled on the image, decodes to the word: after q four minims in all = u u; no third minim for w
- Tf (P1L10.3, {my}) - read: Tf; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: f f | ?f f | ?t f | ?t f | ?t f | ?f f); settled on the image, decodes to the word: first sign a short stem with a crossbar and no descender: t, then a long looped f
- rpikhivpk (P1L10.5, [prisoners]) - read: rpikhivpk; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: r p i ?k h i v p ?k | r p i k ?kh i v p k | r p i k h i v p k | r p i k h i v p k | r p i k h i v p k | r p i k h i v p k); settled on the image, does not decode to the word (writer's slip or plain letter): agree with earlier: third letter a dotted i
- TFkVuy (P1L10.8, {myself}) - read: TFkVuy; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: f f ?k v u y | ?f f k v u y | ?t f k ?v u y | ?t f k v u y | f ?f k v u y | f ?f k ?v u y); settled on the image, decodes to the word: first sign t (crossbar, no descender; the readers' sure f), second long looped f, fourth v
- movF (P1L11.4, {they}) - read: movF; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m o v f | m o v ?f | m o ?v f | m o v ?f | m o v ?f | m o v f); settled on the image, decodes to the word: long letter with crossbar, descending below the line: f
- bvpV (P1L11.5, {were}) - read: bvpV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: b v p v | b v p v | b ?o p ?v | b v p v | b v p ?v | b ?o p v); settled on the image, decodes to the word: final sign v form
- avqmo (P1L12.3, [death]) - read: avqmo; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: a v ?q m o | a v g m o | a v q m o | a v q m o | ?x v q m o | ?x v q m o); settled on the image, does not decode to the word (writer's slip or plain letter): agree with earlier: first letter a closed a-like bowl
- cqEv (P1L12.5, {gave}) - read: cqEv; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: c q ?e v | c q e ?v | c q e v | c q e v | c q ?e v | c q ?e v); settled on the image, decodes to the word (moderate): third letter shows a small eye: e
- tfSvuy (P1L12.6, {myself}) - read: tfSvuy; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: t ?f o v ?u y | ?f f ?v v u y | t ?b - v u y | ?t ?s - v u y | t f ?o v u y | t f ?o v u y); settled on the image, does not decode to the word (writer's slip or plain letter): third sign blotted foot with rising hairline: the writer's short s form (plain s left unenciphered); decodes mykelf
- ?h (P1L12.10, {to}) - read: ?h; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m h | ?m h | ?m h | ?in h | ?m h | im h); open: the image does not settle it: dot above the first minim may belong to an ink smear above; m or in cannot be told
- Hoqp? (P1L13.1, {share}) - read: Hoqp?; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?k o q p o | ?h o q p o | ?k o q p ?w | ?h o q p w | ?k o q p ?w | ?k o q p ?w); open: the image does not settle it: first letter arched (h-like) with a small o above and a small r-like mark below (a correction?); final sign a small minim plus cup, w-like or v with entry stroke
- yamv (P1L13.3, [fate]) - read: yamv; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: y a m v | y a m v | y a m v | y a m v | y a m v | y a m v); settled on the image, does not decode to the word (writer's slip or plain letter): agree with earlier: plain a
- oy (P1L13.4, [of]) - read: oy; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: o y | o y | o y | o y | o y | o y); settled on the image, does not decode to the word (writer's slip or plain letter): agree with earlier: plain o
- viavGEhlp (P1L13.9, {endeavour}) - read: viavGEhlp; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: v i a v ?g ?e h l p | v ?i a v g e h l p | v i a v g ?e h l p | v i a v ?g e h l p | v i a v ?g e h l p | v i ?a v ?g e h l p); open: the image does not settle it: fifth letter shared g/q form; sixth letter e with eye (settled); third letter a as before
- WF (P1L14.5, {by}) - read: WF; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?w f | h f | w ?f | w ?f | ?w f | ?u f); settled on the image, decodes to the word (moderate): capital W (two heavy downstrokes with hairline between), long looped f without bowl
- ulgSnuf (P1L14.9, {luckily}) - read: ulgSnuf; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: u l ?g ?s n u f | u l g s n u f | u l g s n u f | u l g s n u ?f | u l g ?s n u f | u l g ?s n u f); settled on the image, decodes to the word: fourth letter blotted short s form
- rpvkvpevX (P1L15.1, {preserved}) - read: rpvkvpevX; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: r p v ?k v p ?e v x | r p v k v p e v x | r p v k v p e v x | r p v k v p e v ?x | r p v k v p e v ?x | r p v k v p e v ?x); settled on the image, decodes to the word: last letter two crossing strokes: x (z104_pres.png)
- unCvK (P1L15.3, {lives}) - read: unCvK; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: u n e v k | u n e v k | u n e v k | u n e v ?k | u n ?e v k | u n ?e v ?k); open: the image does not settle it: third letter c-like, no eye visible; last letter probably k
- Wphlcom (P1L15.5, {brought}) - read: Wphlcom; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?w p h l ?c o m | ?n p h l c o m | w p h l c o m | w p h l c o m | ?m p h l c o m | ?w p h l c o m); settled on the image, decodes to the word (moderate): same capital W as P1L14.5
- moVt (P1L15.6, {them}) - read: moVt; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: m o ?v t | m o v ?t | m o ?v t | m o ?v t | m o v t | m o v t); settled on the image, decodes to the word: third sign a v cup; the tall stroke over it is a descender from the line above
- xnkXhkNMNhi (P1L16.2, {disposition}) - read: xnkXhkNMNhi; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: x n k x h k ?nmn h i | x n k ?r h k nmn h i | x n k ?x h k nmn h i | x n k x h k ?nmn h i | x n k ?x h k nmn h i | x n k x h k nmn h i); settled on the image, does not decode to the word (writer's slip or plain letter): fourth sign two crossing strokes like the first letter x (decodes disdosition); n m n clear
- KvQGV (P1L16.4, {peace}) - read: KvQGV; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: k v q ?q u | k v q q v | k v q ?g ?v | k v ?q ?g ?v | k v q ?q v | k v ?q ?g v); open: the image does not settle it: fourth letter has a looped descender (g, settled); third letter straight-descender g/q form; fifth v; capital the shared K/R form
- ?phcqi (P2L01.4, {Crogan (Croghan)}) - read: ?phcqi; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?g p h ?c q i | ?l p h c q i | g p h c q i | g p h c q i | ?g p h c q i | ?l p h c q i); open: the image does not settle it: capital with looped head and stem through the baseline, crossed by a hairline: G, L or S form cannot be decided
- Qppnequ (P2L01.5, {arrival}) - read: Qppnequ; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?q p p n ?e q u | q p p n e q u | q p p n e q u | q p p n e q ?u | ?q p p n e ?q u | q p p n e q u); open: the image does not settle it: first letter shared g/q form (e has eye)
- wqqcv (P2L02.1, [-bache]) - read: wqqcv; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: w q q c v | w q q c v | w q q c v | w q ?q c v | w q q ?c v | w q q c v); settled on the image, does not decode to the word (writer's slip or plain letter): agree: fourth letter an open c, not o; third letter straight-descender g/q form
- qymOpbqpXk (P2L02.4, {afterwards}) - read: qymOpbqpXk; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: q y m v p b q p x k | q y m v p b q p x k | q y m o p b q p x k | q y m v p b q p ?x k | q y m ?o p b q p ?x k | q y m o p b q p ?x k); settled on the image, does not decode to the word (writer's slip or plain letter) (moderate): fourth sign a small closed filled oval, unlike the v cup: o (decodes afthrwards); ninth x
- ?vixv (P2L02.7, {rende-}) - read: ?vixv; checked: image (enlarged, contrast-adjusted crop), decode, transcription (six blind AI readers SA|SB|VA|VB|E|F: ?o v i x v | o v i x v | p v i x v | p v i x ?v | ?q v i x v | ?p v i x v); open: the image does not settle it: large looped capital with inner stem: P, D or O form cannot be decided

## Outside confirmation and prior work

Fraser to Farmar, 14 May 1765, enclosed in Farmar to Gage, 1 June: https://quod.lib.umich.edu/g/gage/gage.2037.095, images 4–5 (another copy: gage.2037.082), describes capture of his men and his surrender to save them, with near-verbatim phrases. Fraser to Gage, 15 May, Illinois Historical Collections vol. 10 p. 491, printed from CO 5/83 f. 735, confirms the events. These are clear parallels, not decipherments of this postscript.

The full source-by-source search is preserved in `records/prior_work_log.md`. No earlier decipherment was found in the checked sources. Limits matter:

- Clements: all 30 images checked for added decipherment; 1–26 only contact sheets, so faint pencil is not ruled out. Whole-collection phrase searches found the Farmar parallel. First 150 of 265 Fraser hits examined; 12 Fraser letters in 1765–67 screened for additional cipher, with no match. Short embedded passages could escape the screen.
- Illinois Historical Collections 10–11: Fraser extracts of May and June and relevant Gage despatches; no postscript reading. CO 5/83 itself was not seen; no matching Internet Archive reel identified.
- Carter, Correspondence of General Thomas Gage, vol. 1: Fraser and cipher searches gave no reading. **Vol. 2 unchecked.**
- Peckham, Pontiac and the Indian Uprising (1947): knew Gage supplied Fraser a cipher, but the passages checked tell the clear letters' story. Dowd, War under Heaven (2002), cites the report for councils; no decipherment found. Middleton, Edmunds and Dixon not checked in full.
- Cryptiana index and the public repository: no Fraser/Gage decipherment found in the earlier search. This package has not expanded that search.
- Still unchecked: items 151–265 of the Fraser list; Gage's letterbooks elsewhere; Reed's papers outside the Gage collection, Johnson's October 1765 papers and Haldimand's papers. Gage to Reed, 20 May 1765 (gage.2036.121, image 3), refers to a cipher and key copy, not located.

## Remaining gaps
- 22 cipher word slots that the image does not settle (P1L01.1, P1L01.6, P1L02.1, P1L02.8, P1L02.9, P1L03.6, P1L04.3, P1L05.2, P1L05.5, P1L06.1, P1L07.2, P1L07.6, P1L08.6, P1L09.6, P1L12.10, P1L13.1, P1L13.9, P1L15.3, P1L16.4, P2L01.4, P2L01.5, P2L02.7) - blocker: illegible; blotted signs, letter forms the writer made alike (g and q, the K/R capital, c and e without an eye) and capitals whose letter cannot be fixed; listed one by one under Transcription doubts. A better image would not separate the g/q pairs.
- 11 slots where the signs are clear but are not the word (P1L02.5, P1L07.1, P1L07.3, P1L10.5, P1L12.3, P1L12.6, P1L13.3, P1L13.4, P1L16.2, P2L02.1, P2L02.4) - blocker: illegible; the writer's slips or plain letters left unenciphered; the words are given in brackets as proposals, not read.
- Prior-work sources not seen: Carter, Correspondence of General Thomas Gage, vol. 2, and Colonial Office 5/83 itself - blocker: needs-physical-access; neither is online in a readable form. No person has reviewed the reading against the image.

## Escalation
- [x] siblings: twelve Fraser letters screened; no second cipher found, with short-passage limitation.
- [x] clear-pages: all pages of the item checked for a decipherment; no clear copy found; Farmar parallel located later.
- [x] known-keys: recovered reciprocal table only; Reed's key copy not located.
- [x] print: sources and unexamined material listed above; no blanket novelty claim.
- [x] key-rebuild: pair table reconstructed before later external parallels; all three tests retained as void or misses.
- [x] retry: six blind readers and literal-rule audit; key-assisted fixes do not count. A further AI image check (13-14 Dec 2026) settled the final v/o sign and 32 of the 65 marked slots; 22 stay open (see Transcription doubts).

## Pointers

The Gage Papers are digitised in full. Their machine transcription sometimes writes Cupher for cypher: search `cuph*`. Gage to Carleton, 16 March and 15 June 1775, refers to Dartmouth's “Cypher K”; these are pointers, not a newly read lead here.

## Rights and files

The Clements item page says the materials are “believed to be in the public domain in the US” and gives “No Copyright - United States.” No image is included in this package. Follow the holding library's item link above. Frozen records remain unchanged, including their historical wording; new prose uses AI agents. Package records are evidence of attempts, not successful-test certificates. SHA256SUMS covers every supplied file except itself.

AI agents did this work; no person has checked it.

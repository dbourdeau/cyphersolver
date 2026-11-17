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
- All 65 excluded cipher slots, individually marked in data/six_words.tsv — blocker: illegible; doubtful forms or sure signs that fail to give sense, requiring human image review. This does not assert that the images are intrinsically unreadable.
- Independent reading review and outstanding prior-work searches remain undone. The package is in progress, not a completed site publication.

## Escalation
- [x] siblings: twelve Fraser letters screened; no second cipher found, with short-passage limitation.
- [x] clear-pages: all pages of the item checked for a decipherment; no clear copy found; Farmar parallel located later.
- [x] known-keys: recovered reciprocal table only; Reed's key copy not located.
- [x] print: sources and unexamined material listed above; no blanket novelty claim.
- [x] key-rebuild: pair table reconstructed before later external parallels; all three tests retained as void or misses.
- [x] retry: six blind readers and literal-rule audit; key-assisted fixes do not count. Next step is a person's reading of the doubtful signs, particularly final v/o, the K/R capital and x/a.

## Pointers

The Gage Papers are digitised in full. Their machine transcription sometimes writes Cupher for cypher: search `cuph*`. Gage to Carleton, 16 March and 15 June 1775, refers to Dartmouth's “Cypher K”; these are pointers, not a newly read lead here.

## Rights and files

The Clements item page says the materials are “believed to be in the public domain in the US” and gives “No Copyright - United States.” No image is included in this package. Follow the holding library's item link above. Frozen records remain unchanged, including their historical wording; new prose uses AI agents. Package records are evidence of attempts, not successful-test certificates. SHA256SUMS covers every supplied file except itself.

AI agents did this work; no person has checked it.

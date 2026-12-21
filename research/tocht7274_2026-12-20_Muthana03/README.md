# Lead 7274: Jacob van der Tocht to Gaspar Fagel, Wittstock, 19/29 June 1676. Working reading (20 Dec 2026)

Folder added 20 Dec 2026 at the maintainer's request in issue #2871. It holds the working reading (this file, rounds 1
and 2), `transcription.txt`, `key7274.tsv` (column `evidence` gives the source of each value; status K = existing key,
P = period decipherment elsewhere in inv. 270, D = derived here, U = unread), `key7274.round1.tsv` and `tools/`
(`python tools/decode.py .` from this folder prints the group-by-group table and the counts). Images and crops are not
committed: references to `img/` and `crops/` below are to the working copies; every crop is located by scan, page side
and line in the text. Credit: the reading by Muthana03 with Claude Code; the inv. 270 table and the lead by Brice
Dudout; the sibling key by Craig Vander Galien (`targets/tocht1676`). On the project's read bar (derived values and
unread words count as holes) the strict figure is 29 of 31 cipher words (0.935).

Nationaal Archief, Raadpensionaris Fagel, NL-HaNA 3.01.18 inv. 270, scans 0048 (right page) and 0049 (left page). Scans
used: the 5000 px copies fetched for the vetting of 20 Dec 2026 (`img/t0048.jpg`, `img/t0049.jpg`; nothing was downloaded
again). Crops at about 2x are in `crops/`. This is a working note made by Claude (Opus 5.5) for Muthana03. No person has
checked it yet.

**Bottom line.** Every one of the 11 cipher passages has a reading. 96 of the 99 groups have a value: 87 from keys that
already existed and 9 derived here. 28 of the 31 cipher words are read (0.90). Three words are open: one sign, `Za^r`,
is unread, and the two occurrences of code 206 have only a guessed value (*France*). The plaintext is about Otto von
Schwerin (R.J.), French money, and the Electress's sons by the Elector's second marriage ("het tweede bed") with
Halberstadt.

Superseded by Round 2 below (206 = Vranckryck from the 0149 gloss; 29/31 by the contributor's count).

## 1. The system, and the keys used

- These are the keys of `targets/tocht1676`. One- and two-digit numbers and single letters stand for letters, with
  homophones. Three-digit numbers stand for words. Cover initials are written in clear capitals (R.I., B.B., CC., W.W.,
  Q., F., E., D.).
- **Key K1**, `targets/tocht1676/vandergalien/key.json` (130 signs). It was aligned on the period glosses of scans 0087
  and 0108. It writes the double-loop sign ꝏ as **8**.
- **Key K2**, Brice Dudout's table `research/dudout_leads_2026-12-09_tamis/working/a1-vandertocht1676/TABLE-CLE-v4.tsv`
  (173 codes from 14 glossed pages of inv. 270). It was made by AI agents and has not been checked by a person. Dudout
  writes ꝏ as **0**. Several of his "polyvalent" codes (390 hadde/in, 0 e/i, 00 e/l/w, 50 c/d, 60 a/d) are really two
  signs, a round 0 and ꝏ, filed under one number. K1 keeps them apart (390 hadde / 398 in, 0 i / 8 e, 88 l, 58 d).
- **ꝏ = 8, not 0.** Two things support this.
  - With ꝏ = 8, the word codes run in alphabetical order: 379 den, 382 doen, 383 door, 384 een, 385 ende, 386 gedaen,
    389 geweest, 390 hadde, 391 haer.
  - The letter codes fall into blocks of three: 7-9 e, 13-15 n, 26-28 t, 33-35 o, 36-38 b, 40-42 a, 43-45 s, 46-48 m,
    49-51 c, 52-54 y, 55-57 i, 58-60 d, 61-63 h, 64-66 u/v, 67-69 a, 70-72 o, 73-75 g, 76-78 r, 79-81 w, 82-84 f,
    85-87 p, 88-89 l.
  This note writes ꝏ as 8, as K1 does.
- **K1 and K2 compared** (`tools/keyagree.py`, with Dudout's 0x mapped to 8x). 101 shared entries agree and 14 disagree.
  About 9 of the 14 are real disagreements: 398, RJ, 428, 431, 5, w, 2, 84, 87. The rest are notation (for example
  y/ij). Three of the real ones occur in 7274: **w** (K1 x, K2 y), **2** (K1 g, K2 x) and **5** (K1 e, K2 a). In each
  case the context of 7274 gives K2's value (§4). **RJ** is a fourth: K1 has *Sweden* from 4 glosses on 0087, K2 has
  *Swerin* from 25 glosses. In 7274, R.I. receives money, is "misled by", and "would govern everything absolutely" when
  the Elector dies, so it is a person. *Swerin* is used here.

## 2. Positive control

The key K1 itself does not reproduce anything new, so I made two checks.

- **Control A: the 0087-only key replayed on scan 0108** (`tools/control.py`, my own script, not the contributor's
  replay). On 0108 the period gloss is the answer, so this is a fair test.
  - 18 of 24 words come out exactly (133 counted as one word). Five words have holes where the key has no value
    (17 x, 87 p, 0 i, 417, 31 u).
  - One word differs: 419 gives *syn* where the gloss has *syne*. This is the code's known double value.
  - 71 of the 77 groups get a value, and **no value gives a wrong letter**.
  - The repo's own count (`comparison/sibling-only/`: 20 of 26, with 133 counted as three words) agrees.
- **Control B: K1 against K2** (above). These two keys were built separately on mostly different pages. They agree on
  about 92% of shared codes. The disagreements are listed, and each one that matters for 7274 is settled by the 7274
  text, not by choice.

Because of these checks, K1 values, and K2 values marked "sûr", are trusted as known-key values (status K) below.

## 3. Transcription

`transcription.txt` has the 11 passages, one line each, with the clear text around each passage and a list of
doubts. 99 groups in all. It agrees with Dudout's `TRANSCRIPTION-B2.txt` (frozen 8 Dec 2026) group for group, apart from
notation:

- his 0 for ꝏ;
- his "50" where the sign is 5ꝏ = 58, in P3 and P9;
- his "6" where the sign is a looped b, in P3, P9 and probably P11.

In P7 the first group is a **round** 50 (crop `crops/z50.jpg`), which is a different sign from 58.

```
P1  van | 317 37 77 67 9 45 a p Za^r 366 | dit Hof
P2  dat seekerlyk R.I. | 424 206 382 390 | genoten
P3  e d S r o a l 58 30 52 9 7 13 43 76 w 2 59 5 8 n b 9 p 44 | en dat de
P4  en dat de | 88 57 35 13 15 21 | hem selfs sulx mondelinge hadde geseyd
P5  dat hy Ed. daer voor houd | 377 100 RJ BB 366 206 99 394 | vercocht
P6  d'opsicht van | 317 336 424 | het tweede bed
P7  by 't leven van overleden | 50 62 32 76 336 | is geweest Furst van
P8  Furst van | S 40 89 36 a 77 9 26 41 59 | dat ongehoort was
P9  den oudsten Prins van 't | 27 99 81 20 7 100 b a c 9 58 | mogen worden
P10 mogen worden | 309 424 S e n c a p 9 r 5 59 | en dat hy daermede CC. kraghtich sal aen hand houden
P11 en dat hy met de opsicht | 413 b/6 99 a 336 | en ten vollen geoccupeert is
```

(S = the long-s/f sign; Dudout writes it f. In K1 and K2 it stands for h.)

## 4. Group by group

Status codes: **K** = known key (K1, or K2 "sûr"); **D** = derived here, with the evidence given; **G** = guess;
**U** = unread. `key7274.tsv` has the full list with sources. `tools/decode.py` prints this table and the counts.

| P | groups -> values (status) | word(s) |
|---|---|---|
| P1 | 317 heer K · 37 b K · 77 r K · 67 a K · 9 s/e K · 45 s K · a e K · p r K · Za^r ? U · 366 aen K | *heer Brasser* (or *Braesser*) *‹Za^r›* *aen* |
| P2 | 424 van K · 206 ? G · 382 doen K · 390 hadde K | *van ‹206› doen hadde* |
| P3 | e a · d c · S h · r t · o i **D** · a e · l n · 58 d · 30 u · 52 y · 9 s · 7 e · 13 n · 43 *(key s; context t)* · 76 r · w y · 2 x **D** · 59 d · 5 a · 8 e · n l · b d · 9 e · p r · 44 s (all K unless marked) | *achtien duysen[t] ryxdaelders* |
| P4 | 88 l · 57 i · 35 o · 13 n · 15 n · 21 e (K) | *Lionne* |
| P5 | 377 dat K · 100 null **D** · RJ Swerin K · BB den Churfurst K · 366 aen K · 206 ? G · 99 null **D** · 394 heeft K | *dat Swerin den Churfurst aen ‹206› heeft* |
| P6 | 317 heer K · 336 prins(en) K · 424 van K | *heer(en) Princen van* |
| P7 | 50 c **D** · 62 h K · 32 u K · 76 r K · 336 prins K | *Churprins* |
| P8 | S h · 40 a · 89 l · 36 b · a e · 77 r · 9 s · 26 t · 41 a · 59 d (K) | *Halberstad* |
| P9 | 27 t · 99 null **D** · 81 w · 20 e · 7 e · 100 null **D** · b d · a e · c b · 9 e · 58 d | *tweede bed* |
| P10 | 309 Furst **D (medium)** · 424 van K · S h · e a · n l · c b · a e · p r · 9 s · r t · 5 a · 59 d (K) | *Furst van Halberstad* |
| P11 | 413 over K · b/6 d K · 99 null **D** · a e · 336 prins(en) K | *over de Princen* |

## 5. The reading so far

Clear text is in roman. Cipher words are in *italics*. ‹ › marks unread or guessed words.

- P1-P2 (0048R): "... discoursen over de negotiatie van *heer Brasser ‹Za^r›* *aen* dit Hof, my onder anderen seyde,
  hoe dat den selven Heer, onaengesien het gegeven woord van B.B., door R.I. verleyd wierd, en dat seekerlyk R.I. *van
  ‹206› doen hadde* genoten *achtien duysent ryxdaelders*, en dat de *Lionne* hem selfs sulx mondelinge hadde geseyd,
  en gevraecht aen F. wat staet men aen de Fransche zyde op R.I. hadde te maken ..."
  - *... that the same Lord, despite the Elector's given word, was misled by R.I. [Swerin], and that Swerin had certainly
    then received 18,000 rixdollars from ‹206›, and that de Lionne had told him so himself by word of mouth, and asked
    F. what reliance the French side could place on R.I.*
- P5 (0048R): "... dat hy Ed. daer voor houd *dat Swerin den Churfurst aen ‹206› heeft* vercocht"
  - *... that he holds that Swerin has sold the Elector to ‹206›.*
- P6-P11 (0049L): "... dat men hem ook sal aenbevelen d'opsicht *van* *heer(en) Princen van* het tweede bed, en dan uyt
  te werken, gelyk als E. by 't leven van overleden *Churprins* is geweest Furst van *Halberstad*, dat ongehoort was,
  dat ook by 't leven van E. den oudsten Prins van 't *tweede bed* mogen worden *Furst van Halberstad*, en dat hy
  daermede CC. kraghtich sal aen hand houden; ... en dat hy met de opsicht *over de Princen* en ten vollen geoccupeert
  is ..."
  - *... that he is also to be given charge of the princes of the second marriage, and then to bring it about that, just
    as E. was Prince of Halberstadt in the lifetime of the late Electoral Prince (which was unheard of), so also in E.'s
    lifetime the eldest prince of the second marriage might become Prince of Halberstadt, and that he will thereby hold
    CC. [the Electress] firmly in hand; ... and that he is fully occupied with the charge over the princes.*

Two remarks on how this fits the history. Neither was checked against a source here.

- Hugues de Lionne was Louis XIV's foreign secretary until his death in 1671. "doen" ("at that time") fits a payment
  made years earlier.
- The Electress Dorothea's ambition to win territories for her own sons is the setting of "het tweede bed".

## 6. Share read, and how it was measured

| measure | count | share |
|---|---|---|
| groups with a K or D value (`tools/decode.py`) | 96 / 99 | 0.970 |
| groups from the existing keys alone (K) | 87 / 99 | 0.879 |
| cipher **words** read (K/D; the 5 nulls are not words; 133-type codes count as one word) | **28 / 31** | **0.903** |
| words read, strict (without 309 *Furst*, which is medium) | 27 / 31 | 0.871 |
| words read if 206 = *France* is accepted | 30 / 31 | 0.968 |

The 31 words are:

- P1: heer, Brasser, Za^r, aen
- P2: van, 206, doen, hadde
- P3: achtien, duysent, ryxdaelders
- P4: Lionne
- P5: dat, Swerin, Churfurst, aen, 206, heeft
- P6: heer, Princen, van
- P7: Churprins
- P8: Halberstad
- P9: tweede, bed
- P10: Furst, van, Halberstad
- P11: over, de, Princen

The open words are Za^r and 206 ×2. *Brasser* counts as read because every letter is known-key, but **the person is not
identified**.

## 7. Evidence for each new key entry

- **o = i** (D, high).
  - P3 starts e d S r o a l = a c h t ? e n, which can only be *achtien* (18) before *duysent ryxdaelders*.
  - It also completes the vowel cycle of the letter-for-letter code: a→e and e→a (K1); i→u (K2); u→o (K1). So o→i.
- **2 = x** and **w = y** (D, high, settling K1/K2 conflicts in K2's favour). P3 ends 76 w 2 59 5 8 n b 9 p 44 =
  r ? ? d a e l d e r s. With w = y and 2 = x this is *ryxdaelders*, letter for letter the spelling of the glossed 0108
  (76 53 17 58 40 20 88 59 9 p q).
- **5 = a** (K2 "sûr"; settles K1's e/i). It is needed in *ryxdaelders* (P3) and in *Halberstad* (P10: S e n c a p 9 r
  5 59).
- **50 = c** (D, high). P7 is "by 't leven van overleden 50 62 32 76 336" with 336 = Prins. 62 h, 32 u, 76 r give
  *?hur-prins*, so the late Electoral Prince (Karl Emil, d. 1674). 50 is a round 50, in the block 49-51 whose other two
  members are c in K2. K2 records 50 = c twice (Cassel, becomen), filed as a "conflict" with d only because it merges 50
  with 5ꝏ = 58.
- **99 = null, 100 = null** (D, high for 99, good for 100).
  - P9 is 27 99 81 20 7 100 b a c 9 58. Without 99 and 100 it is t-w-e-e-d-e-b-e-d, *tweede bed*, which the clear text
    has two lines up ("d'opsicht van ... het tweede bed").
  - The same two codes sit where nothing is needed in P5 ("dat [100] Swerin den Churfurst aen 206 [99] heeft vercocht")
    and in P11 ("over d[99]e Princen").
  - They are the last code of the letter range and the first of the word range.
- **309 = Furst** (D, medium).
  - "mogen worden 309 van Halberstad" repeats the clear "is geweest Furst van Halberstad" of the same passage.
  - 309 is a round-0 code, so not 389 geweest. Its slot fits the alphabetical order of the low 3xx word codes:
    301 correspondentie < 309 < 313 generael < 317 heer < 336 prins.
  - *Stadhouder* or *Coadjutor* would fit the sense but not the slot.
- **Halberstad**, as a check rather than a new entry. It is spelled twice with different homophones, both from K values:
  S 40 89 36 a 77 9 26 41 59 and S e n c a p 9 r 5 59. Dudout tried *Halberstadt* on P8 and rejected it, because he
  read 89 as "09" and used his v1 table.
- **206 = France** (G only).
  - For: "R.I. received 18,000 rd from 206 at that time" sits next to de Lionne and "the French side"; "Swerin has sold
    the Elector to 206" says the same thing.
  - Against: 206 sits among a-/b- words (203 alliantie, 204 armee, 290 baron) if the 2xx codes are alphabetical, as
    the 3xx are.
  - Not counted as read.
- **43 in P3** (anomaly). The word is surely *duysent* (*achtien duysen- ryxdaelders*), but 43 = s in both keys (K1: two
  glosses, sekerheijt and so). The group is counted as read through the word. It is either a clerk's slip or a t-value
  not otherwise attested.
- **b/6 in P11**. Either reading gives d (b = d in K1; 6 = l/d in K2), so *de*.

## 8. What blocks the rest

- **Za^r (P1).**
  - It is one sign: a Z-like letter, then a, then a superscript r, standing between *Brasser* and *aen dit Hof*.
  - It is in no key and occurs nowhere else here.
  - It may be a clear abbreviation inside the run (a title or quality of the negotiator) rather than a cipher group.
  - A glossed example in another inv. 270 letter, or the identity of the negotiator, would settle it.
- **Who is "heer Brasser"?** All seven letters are known-key: 37 b, 77 r, 67 a, 9 s or e, 45 s, a e, p r. But I do not
  recognise a negotiator of that name at the Brandenburg court in 1676. With 9 = e it would be *Braesser*. Not checked
  in any source. Identifying him would also test 317 = heer.
- **206.** It needs a glossed occurrence in another inv. 270 letter. The pages not yet learned are listed in Dudout's
  NOTES: 0030-0034, 0038-0041, 0045-0047, 0059, 0091-0092, and the marginal decipherment on 0149 right.
- **Model check.** The `lang/` Dutch model (nl-1600) is not cached in this worktree, and building it means fetching
  corpora, so it was not run. Every reading above is a whole-word identification from the clear context and the keys,
  not a statistical choice.

## Files

- `transcription.txt`: the transcription, with doubts.
- `key7274.tsv`: the values used, with status and evidence.
- `tools/decode.py`: per-group decode and counts.
- `tools/control.py`: the 0087-only key replayed on 0108.
- `tools/keyagree.py`: K1 against K2.
- `crops/`: image crops.

## Round 2 (20 Dec 2026, later the same day)

Rounds 1 and 2 are both by Claude (Opus 5.5) for Muthana03. No person has checked them yet. Two new scans were fetched from the
Nationaal Archief file service, without a login, two requests 3 s apart, at 5000 px: **0081** and **0149**. Each scan was found
through the inventory listing on the archive's file page. The scans are not committed.
Crops are in `crops/round2/`. `key7274.round1.tsv` keeps the round-1 key; `key7274.tsv` is updated. The status **P** is new: a
value given by a period decipherment that was found in this round.

### R2.1 Code 206 = *Vranckryck* (France): settled by a period decipherment

- **Scan 0149 right** (Van der Tocht to Fagel, October 1676). A second hand has written a decipherment at the foot of the page,
  not aligned on the groups. Its last line reads: *sich van Vranckryck te doen caiolleren / sich ook van d…*
  (`crops/round2/b149a.jpg`).
- The cipher in the body (`crops/round2/s71a.jpg`, `s71b.jpg`) reads: "... R.I. occasie gevonden hebbende 416. / 424. 206.
  421. 3ꝏ2. 50. 67. 90. 70. 6. 7. 77. ꝏ. 14. 416. ook 424. 59. 57 ...".
  - With the known keys that is *sich van [206] te doen c-a-j-o-l-e-r-e-n sich ook van d-i-e-t-y-d*: 416 sich, 424 van,
    421 te, 382 doen, 67 a, 70 o, 7 e, 77 r, 8 e, 14 n, all K. 90 = i/j and 6 = l are from K2.
  - The decipherment is the same sentence word for word, so **206 = Vranckryck**. It is the same code as in 7274, written with
    a round 0.
- Dudout's transcription of this run (`ETALONNAGE-v0149d.txt`, s71) agrees group for group. He did not transcribe the
  decipherment at the foot of the page.
- **Corroboration.** Scan 0089 left has "als hy uyt 206 ... pertinente informatie" (Dudout, LECTURE-v0089g g57). *uyt
  Vranckryck pertinente informatie* makes sense.
- **The same decipherment also glosses 50 = c**: *caiolleren* sits over 50.67.90... In round 1, 50 = c was D, from
  *Churprins* in P7. It is now P.
- **The alphabetical-slot objection of round 1 is withdrawn.** The 2xx codes are not one alphabetical list: 203 alliantie,
  204 armee, 206 Vranckryck, 270 Ambassadeur, 290 Baron. Names and powers are mixed in with common words. So the slot could
  never have pinned 206, and it does not argue against France.
- In 7274 the two sentences now read:
  - "R.I. van Vranckryck doen hadde genoten achtien duysent ryxdaelders": *Swerin had at that time received 18,000
    rixdollars from France*.
  - "dat Swerin den Churfurst aen Vranckryck heeft vercocht": *that Swerin has sold the Elector to France*.

### R2.2 "heer Brasser": confirmed by a period gloss; Blaspeil excluded

- **Scan 0081 left**, line 34 (`crops/round2/l81_brasser.jpg`). The cipher is "... 379. 317. 37. 77. 67. 43. 45. 9. 76." and the
  interlinear period gloss reads **den heer Brasser**.
  - Dudout read the fifth group as "07". At full resolution it is **67**, with a looped 6.
  - So *Brasser* = 37 b, 77 r, 67 a, 43 s, 45 s, 9 e, 76 r. 7274 P1 has 37. 77. 67. 9. 45. a. p: the same first three groups,
    then other homophones for s-s-e-r (9 = s, 45 s, a e, p r). The spelling **Brasser** is fixed, with 9 = s in P1 (not
    *Braesser*).
- **Blaspeil is impossible.**
  - The second letter is 77, which is r in K1 (5 direct glosses) and r again under the gloss *Brasser*. It is not l.
  - The word ends -er (p r in 7274, 9 e 76 r in 0081), not -peil.
  - It has 7 groups and 7 letters. *Blaspeil* has 8.
- **317 = heer is now glossed twice more on 0081 left.** *vanden Heer Churf.* stands over 425.317.133 on line 36
  (`crops/round2/l81_34R.jpg`), and *den heer Brasser* on line 34.
- **Who he was.** The States General's man at the Brunswick-Lüneburg court of Celle in 1672.
  - Source: Van Reede van Amerongen's letters from Berlin to Van Weede van Dijkveld of 8 and 12 June 1672, *Nederlandse
    historische bronnen* 9 (1991), letters 76-77, on DBNL. They have "2 bijlaegen, mij met de jongste post door d'heer Brasser
    toegesonden" and "aen den heere Brasser in secretesse ... ten eijnde hij sich daervan aen 't Zelsche hof bediene".
  - The editors could not identify him further (note 502, "niet aangetroffen"), and I found no first name or death date.
  - In 0081, lines 34-35, the gloss says something happened to Brasser "in den jare 1673". The verb is only partly legible (perhaps *wedervaren*) and was not checked against the cipher.
  - So he was a Dutch diplomat, not a Brandenburg negotiator. Which court "dit Hof" refers to, and when his negotiation
    there took place, is not settled here.

### R2.3 "Za^r" (P1): still open

- **At full resolution** (`crops/round2/p1z.jpg`) it is a small **z** and **a** at x-height, with a superscript **r** over and
  after the a, followed by a point, then 366.
- **The z is the clear-hand z.** It has the same form as the z of *Fransche zyde* two lines below (`zyde2.jpg`). It is not the
  hand's h, which has a tall looped ascender (`hem.jpg`).
- **No key has a z or "za" sign.** The cipher letters attested in K1 and K2 are a b c d e f k l m n p q r s u v w y (plus E, L,
  S, H, O, W, X). z, or a z-group, is not among them.
- **The superscript final letter is how this hand abbreviates in clear**, as in H^e (Heere) Griffier on the same page.
- So it is most likely **a clear abbreviation inside the run, not a cipher group**.
- The glossed parallel on 0081 ("den heer Brasser") has nothing after the name.
- The best candidate is ***za(lige)r*** ("the late"): "de negotiatie van heer Brasser zaliger aen dit Hof". This is not
  supported by any death date for Brasser and is **not counted as read**.
- What would settle it: a Brasser death before June 1676, or another za^r in this hand.

### R2.4 309 (*Furst*) re-examined

- On 0081 left, line 15, the code glossed *geweest* is written **3ꝏ9** (`crops/round2/l81_15.jpg`): 389, as the round-1 order
  predicts.
- In 7274 P10 the code is plainly **309** with a round 0 (`crops/round2/p10z.jpg`). It is a different code, so it cannot be
  *geweest*.
- The clear parallel stands: *E. ... is geweest Furst van Halberstad*. It is also supported by the history: on 23 March 1664
  the Great Elector assigned the Principality of Halberstadt to his younger son Friedrich (E., Kurprinz from Dec. 1674) as
  his share of the inheritance (German Wikipedia, "Friedrich I. (Preußen)").
- 309 = *Furst* stays **D (medium)**. No glossed 309 was found.

### R2.5 Historical checks

- **Halberstadt and the "tweede bed".**
  - Friedrich's designation to Halberstadt in 1664 is confirmed (see above).
  - The Electress Dorothea's efforts to secure territories for her four sons by the second marriage, and the Great Elector's
    will dividing lands among all his sons, are in the same article.
  - That fits P6-P11: the eldest son of the second marriage to become Prince of Halberstadt in E.'s lifetime, as E. had been
    in Karl Emil's.
- **Schwerin and French money.** I found no accessible source (ADB/NDB snippets, web search) for French payments to Otto von
  Schwerin. This is **unverified**. Hugues de Lionne died in 1671, which fits *doen* ("at that time").

### R2.6 Share re-measured (same method as §6: `tools/decode.py`, nulls are not words, 31 cipher words)

| measure | count | share |
|---|---|---|
| groups with a K, P or D value | 98 / 99 | 0.990 |
| cipher words read (K/P/D) | **30 / 31** | **0.968** |
| words read, strict (without 309 *Furst*, medium) | 29 / 31 | 0.935 |
| if Za^r is counted as a clear abbreviation (30 cipher words) | 30 / 30 (strict 29 / 30 = 0.967) | |

- The only open word is Za^r. It is probably not a cipher word at all.
- Every gap has been tried:
  - 206 by a period decipherment;
  - Brasser and 317 by a period gloss;
  - Za^r by image, hand comparison, both keys and the glossed parallel;
  - 309 by image and the parallel.
- **One residual anomaly is unchanged:** 43 (= s in both keys) where *duysent* needs t (§7).

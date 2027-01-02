# Nicolas de Neufville de Villeroy to Jacques Bongars, Fontainebleau, 2 November 1604

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

> **Correction of 2 January 2027.** The plain French around the cipher, as first published here (PR #5349), had wrong words in it, and the mistake was ours. Two words of the cipher were also counted as exact that are not. See "Correction of 2 January 2027" below.

**Shelfmark:** Bibliothèque nationale de France, Département des Manuscrits, Français 7129, ff. 268r–268v (Gallica `ark:/12148/btv1b8555834s`, canvases 541–542).
**Key witnesses:** Original contemporary key sheet in the same volume, BnF Français 7129, f. 275r (canvas 555; Cryptiana "Bongars collection" no. 3), supported by the contemporary clerk's symbol-similarity deciphering aid on BnF Français 7131, f. 228r (Gallica `ark:/12148/btv1b10509420g`, canvas 469).
**Dateline and signature (f. 268v):** *"De fonbleau ce ij^e novembre 1604 / V^re tresaff^né ami et serv^r, de Neufville"* (*Fonbleau* = Fontainebleau) (**Nicolas de Neufville, seigneur de Villeroy**, Secretary of State to Henry IV, writing to **Jacques Bongars**, French resident in Germany).
**Result:** **Read** — strict count **105 of 116 cipher words exact (90.5%, 11 holes)**, with **347/361 units exact (96.1%)**. The holes are **10 marked words** that differ from the key output (`[s'il]`, `deuo[t]`, `Ang[leter]re`, `con[tant]ement`, `c[ont]re`, `se[s]`, `[s]oubjecte[s]`, `[toutesfois]`, `il[s]`, `proc[e]der`), **1 unresolved garbled word** (`[...]`, 6 tokens on `268r-05` decoding mechanically to `auanire`), **0 open codes**, and **0 unmarked differences**. `docs/_replay.py` prints 107 of 116 and 349 of 361, because it passes over a sign that the reading leaves out next to a bracket: the extra *l* of `=17 cm` = *sil* + *l* in `[s'il]`, and the *e* of `25` = *et* in `deuo[t]`. Neither word has the key's output, so both are counted here as holes. In sense, 115 of 116 words are understood (99.1%).

## How the cipher works

The original contemporary key sheet on BnF Français 7129, f. 275r (Cryptiana no. 3) combines four active mechanisms, all of which are exercised on ff. 268r–268v:

1. **Homophonic 22-letter alphabet (`A`–`Z`):** Three to seven graphic and numeric homophones per letter (for example, `a` = `y, 3, c_cur, x`; `e` = `r, q, p, o, ut`; `i` = `s, p_x, n_loop, m3`; `s` = `d_sl, a, Z, o_dot`; `t` = `6, 3_tail, t_hook`; `u` = `b, m2, oo, ba`).
2. **Nomenclator (four layers):**
   - Dotted letters: `d..` = *au*, `e..` = *aussy*, `g..` = *aultres*.
   - Graphic entity symbols: `omega` = *le Roy*, `invT` = *les Estats des provinces unyes*, `alpha` = *paix*.
   - Plain two-digit numbers (`15`–`99`): common French words and syllables (`15` = *de*, `16` = *du*, `17` = *dautant*, `18` = *dit*, `22` = *espaignolz*, `25` = *et*, `26` = *en*, `28` = *est*, `29` = *entre*, `30` = *eulx*, `31` = *faire*, `48` = *je*, `49` = *il*, `55` = *le*, `57` = *leur*, `61` = *la*, `68` = *mais*, `72` = *ment*, `81` = *outre*, `82` = *ont*, `96` = *pro*, `99` = *que*).
   - Overlined numbers (`=1`–`=35`): `=1` = *qui*, `=2` = *quoy*, `=7` = *re*, `=9` = *roy*, `=17` = *sil*, `=18` = *si*, `=23` = *tout*, `=25` = *tous*, `=26` = *tant*, `=35` = *vous*.
3. **Nulls (`Nulles`):** `7` (`268r-01`, `268r-05`, `268v-05`) and `null_8` (`268r-04`, `268v-04`).
4. **Active control signs (doublers and cancellers):**
   - **Doublers (`@DBL`):** `DBL1` doubles the preceding letter in `assubjectir` (`268r-06`) and `laisser` (`268v-03`); `DBL3` doubles `s` in `passe` (`268r-01`).
   - **Cancellers (`Ceulx cy l'adnulleront`, `@CANCEL`):** `7_cross` cancels the preceding sign on `268r-05`, `268v-02` (`4 7_cross 31` -> *faire*), and `268v-04` (`f 7_cross tt =7` -> *dre* in *perdre*); `F_cross` cancels `h_bar` before `6` in *uelt* (`268v-02`); `phi` cancels `ut` before `Z` in *tres* (`268v-04`).

### Worked example (f. 268v, line 2)

```
Cipher:  49  v  82  m3  cc  m2  q  y  4  7_cross  31     tt  m3  =7  y  omega   =1   cm  oo  p  m_tail  h_bar  F_cross  6  e  =7  4  o  =7
Key:     il  c  ont i   n   u   e  a  f  <CANC>   faire  d   i   re  a  le roy  qui  l   u   e  l       r      <CANC>   t  p  re  f  e  re
Reading: il continue a faire dire a le Roy qu'il uelt prefere[r]
```

## What was happening

Writing from Fontainebleau on **2 November 1604** (ten weeks after England and Spain signed the **Treaty of London** on 28 August 1604 N.S. ending the Anglo-Spanish War), Secretary of State **Villeroy** writes to **Jacques Bongars**:

- **Death of Monsieur de La Trémoille (plain French, f. 268r):** Villeroy announces the sudden death eight days earlier (25 October 1604) of **Monsieur de La Trémoille, duc de Thouars** (a leading Huguenot peer), noting Henry IV's regret and generous support for his widow **Charlotte-Brabantine of Nassau** (daughter of William the Silent, sister of Maurice of Nassau), to whom the King sent the Sieur de La Chesnaye granting wardship of her children and feudal relief dues.
- **The Margrave of Ansbach and James I's religious and diplomatic posture (bare cipher block, ff. 268r–268v):** After noting that **the Margrave of Ansbach** (*le Marquis d'Anspach*, Joachim Ernst of Brandenburg-Ansbach) has arrived in Holland and been well received there, Villeroy agrees with Bongars that he undertook the journey more for the purpose Bongars mentioned and to satisfy his curiosity and *exercer sa vertu* (show his valour) than for a public cause, and warns in cipher that if the Margrave crosses into England he will be disappointed because of the religious question: **King James I** is deeply displeased with the Puritans (*"tres mal edifyé des puretains"*, following the 1604 Hampton Court Conference and enforcement of the Canons of 1604) and insists on subjecting all his subjects to the confession and ceremonies of the Church of England (*"l'eglise anglicane"*). Meanwhile, the Spaniards boast that James I is wholly devoted to them, yet James continues to assure Henry IV that he prefers France's friendship above all others and will not let the **States of the United Provinces** (*les Estats des provinces unyes*) be lost — though the Dutch themselves remain deeply dissatisfied with England's separate peace with Spain and with James's conduct in every respect.
- **Hanseatic embassy and closing (plain French, f. 268v):** Villeroy adds that the deputies of the Hanseatic towns greeted Henry IV the previous week and were warmly received, and defers Bongars's recommendation of the young La Fontaine (*le Jeune la Fonteine*) until they meet in person.

## Prior art

- **Contemporary key witnesses:** BnF Français 7129, f. 275r preserves the original key table in contemporary ink; BnF Français 7131, f. 228r preserves a contemporary clerk's symbol-similarity aid for the same key.
- **Satoshi Tomokiyo (*Cryptiana*, `bongars.htm`):** Catalogued f. 275r as Bongars cipher no. 3 and explicitly listed **BnF fr. 7129, f. 268** (dated 2 November 1604, signed by Villeroy) under ***"Unsolved Ciphertext"***, noting it could be deciphered with Bongars cipher no. 3 (`f. 275`) but publishing no transcription or reading.
- **No earlier full reading was found; we welcome corrections if an earlier reading is known.**

## Verification and blind second-reader check

- **Blind second reader (`work/readers.tsv`):** A second agent transcribed all 13 enciphered lines (361 tokens) blind on four 1-bit PNG strips (`<= 12 KB` each) with no access to `f. 275r`, `f. 228r`, `key.tsv`, or any plaintext. It achieved **361/361 (100.0%) exact token-boundary segmentation agreement**, **235/361 (65.1%) exact single-label blind match**, **287/361 (79.5%) agreement within its explicit multi-shape candidate lists**, and **344/361 (95.3%) glyph-class agreement** once 57 systematic one-to-one blind label-convention swaps across recurring visually close glyphs (`55`/`ss`, `p`/`p_x`, `6`/`b`, `28`/`25`, `o_dot`/`o`, `r`/`L_x`) are accounted for. Crucially, the blind reader caught a genuine transcription improvement that was verified on the image and adopted into the settled text: `268v-03` positions 28–29 read `61 m3` (`la-i` in `laisser`), correcting Reader A's initial `L_x un` (`le` in `lesser`).
- **Mechanical replay (`docs/_replay.py villeroy1604 --check`):** the tool prints 107/116 words (92.2%) and 349/361 units (96.7%), 8 marked, 1 unread hole (`[...]`, 6 tokens on `268r-05`), 0 open codes, 0 unmarked differences, 0 added words. Our count takes two more words as holes, `[s'il]` (key: *sill*) and `deuo[t]` (key: *deuoet*): **105/116 (90.5%)** and **347/361 units (96.1%)**.
- **Statistical validation:**
  - `docs/_validate.py villeroy1604 --model fr-1600-letters` (343 read tokens, 91 types, 3.77 tokens/type, 502 letters, polyphony `0.0`): reading `-1.992` vs random keys `-3.472` (**z = +10.4**, p = 0.005, n = 200) and shuffled refit `-2.257` (**z = +9.2**, n = 6, annealer power `-2.206`) — **verdict: `pass`**.
  - `control.py` (`fr-1600-letters`, order 4, N = 2,000 length-preserving permutations with controls and nulls fixed): real `-1.9984` vs null mean `-3.4962` (sd `0.1355`, max `-3.1015`, **z = +11.05**, `0/2000` exceed).

## Transcription doubts

- **268r-05 (`3 oo y cc g_cur 7_cross n_loop =7` -> `auanire`):** After `des puretains` and before `eulx c[ont]re les catholicques`, the ink shows `3 oo y cc` (`a-u-a-n`; blind reader read `3_tail` for `3`), a cancelled sign (`g_cur`/`3_tail` followed by canceller `7_cross`), and `n_loop =7` (`i-re`, blind reader `y =7` = `a-re`). Neither `auanire` nor `auanare` yields an unambiguous French word without speculative multi-letter emendation; it is left honestly unread as `[...]` (`1` word hole) — read: `[...]`; checked: image, decode, transcription.
- **268r-01 (`=17 cm` -> `sill`):** The clerk appended homophone `cm` (`l`) directly after `=17` (`sil`), doubling the final *l* — read: `[s'il]`; checked: image, decode, transcription.
- **268r-01 (`3 cc 2 =7` -> `angre`):** Standard period abbreviation *Ang[leter]re* (matching the key sheet's own heading *Le Roy d'ang^re*) — read: `Ang[leter]re`; checked: image, decode, transcription.
- **268r-02 (`g_cur 82 =25 o 72` -> `conttousement`):** Adjacent-number lookup slip on `f. 275r`: the clerk wrote `=25` (*tous*) instead of `=26` (*tant*) in *contentement/contantement* — read: `con[tant]ement`; checked: image, decode, transcription.
- **268r-05 (`u 81 =7` -> `coutrere`):** Same adjacent-number lookup slip on `f. 275r`: the clerk wrote `81` (*outre*) instead of `82` (*ont*) in *contre* — read: `c[ont]re`; checked: image, decode, transcription.
- **268r-06–07 (`o_dot q d_sl g_bar oo p_cur 48 u 3_tail ut` -> `ses oubjecte`):** Haplography of initial *s* after *ses* and omitted plural *-s* — read: `se[s] [s]oubjecte[s]`; checked: image, decode, transcription.
- **268v-01 (`15 ba d_loop 25` -> `deuoet`):** The clerk closed *devot*/*devoué* with `25` (*et*) — read: `deuo[t]`; checked: image, decode, transcription.
- **268v-04 (`29` -> `entre`):** Missing overbar on `=29` (*toutesfois*) — read: `[toutesfois]`; checked: image, decode, transcription.
- **268v-04 (`49 null_8 o_dot 82` -> `il sont`) and 268v-05 (`e f_bar g_bar v 15 d` -> `procder`):** Omitted plural *-s* on `il` and omitted *-e-* before `15` (*de*) in *proceder* — read: `il[s]`, `proc[e]der`; checked: image, decode, transcription.
- **268v-05 (`7 55 d_sl 82` -> `le sont`):** Closing scribal echo repeating the verb after `il[s] sont tres mal edifyez de leur paix et de son proc[e]der en toutes choses`; preserved verbatim in `reading.md` and rendered naturally without repetition in `translation.md` — read: `le sont`; checked: image, decode, transcription.

- **Doubtful words of the clear French:** f. 268r line 20 *"pour l'[effect / edict]"* (written over); line 21, a blotted word before *"pour contanter"* (perhaps *Et*, perhaps struck out); f. 268v line 6 `[hansalicques / hansaticques]` (the letter looks like an l; the Hanseatic towns are meant).

## Correction of 2 January 2027

**What was wrong.** The plain French around the cipher, as published here on 31 December 2026 (PR #5349), had not been copied from the page with care: some words were written from the sense, without a mark. Our check at the time covered the cipher signs and parts of the clear text; it found three and a half missing lines and several wrong words, but two of those words were left uncorrected, the missing lines were added with new mistakes in them, and the rest was not compared with the page. The mistake was ours.

**How it was corrected.** A reader who had not seen our text copied both pages from enlarged images, and each difference was settled on the image. This is an independent AI check; no person has compared the readings with the scans.

**How much.** Of about 360 clear words, 28 places differ: 20 in spelling only, 8 with a wrong word, none with a whole phrase that is not on the page.

| Leaf | Published | On the page |
|---|---|---|
| 268r | lettres du 3e et 12e | iiii^e et xii^e (4th and 12th) |
| 268r | bien utile à son service | tres utile |
| 268r | plus de constance et d'esperance | plus de confiance et d'esperance |
| 268r | je croy avec vous | Et croy avec vous |
| 268r | pour l'effect ... et pour contanter | pour l'[effect / edict] ... [blotted word] pour contanter |
| 268r | veoir l'estat | exercer sa vertu |
| 268v | pour le Sieur de la Fontaine | pour le Jeune la Fonteine |
| 268v | avant vostre arrivee | devant vostre arrivée |

**What it touched.** No wrong clear word had been used to choose a cipher value or to divide cipher words. The cipher count falls from 107 to 105 of 116 for another reason: `[s'il]` and `deuo[t]` do not have the key's exact output. The class does not change (read, at least 75%).

## Remaining gaps

- **Single garbled cipher word on f. 268r, line 24 (`3 oo y cc [g_cur 7_cross] n_loop =7` = `auanire`, between `des puretains` and `eulx c[ont]re les catholicques`) and 10 marked words (`[s'il]`, `deuo[t]`, `Ang[leter]re`, `con[tant]ement`, `c[ont]re`, `se[s]`, `[s]oubjecte[s]`, `[toutesfois]`, `il[s]`, `proc[e]der`; 11 holes in all, 105/116 = 90.5%)** - blocker: needs-physical-access. On `268r-05`, both readers see the cancelled sign plus `7_cross` mid-word, pointing to a scribal false start and garbled restart right next to the adjacent-number slip `81` (*outre*) for `82` (*ont*) three tokens later. The 10 marked words correct slips or abbreviations of the clerk (115 of 116 words understood in sense, 105 of 116 exact). Locating Villeroy's retained minute or a contemporary clear copy of 2 November 1604 would settle the garbled word `auanire` and confirm the 10 marked words.

## Escalation

Written by the maintainers' review (AI agent, 30 December 2026) from these notes; items the notes do not record are left open.

- [ ] siblings: no search for other letters in this key is recorded here
- [ ] clear-pages: no clear copy is known; a search for Villeroy's minute of 2 November 1604 is not recorded
- [x] known-keys: read with the original key sheet, Français 7129 f. 275r, and the clerk's aid, Français 7131 f. 228r
- [x] print: Tomokiyo (*Cryptiana*, `bongars.htm`) lists the letter as unsolved; no earlier full reading was found
- [x] key-rebuild: 0 open codes; the key sheet gives every sign, and the holes are slips and one garbled word
- [x] retry: a blind second reader copied all 13 lines (`work/readers.tsv`)

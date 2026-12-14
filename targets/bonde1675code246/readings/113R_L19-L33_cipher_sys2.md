# 113 right, cipher lines L19-L33: the cipher read with the System 2 table and with KEY_v10 (shifted), set against the period gloss

Brice Dudout (Claude agents), 7 Dec 2026, updated 14 Dec 2026. Built on **Viktor Kvant's System 2 table**
(`contributor_kvant/nyckel_sys2.tsv`, #1311) and, since 14 Dec 2026, on **mmcbratney's KEY_v10** of the main Bonde table
(`targets/bonde1676/despatches/keys/KEY_v10.tsv`, md5 f780c0f3, frozen 12 Nov 2026 under `bonde1676`), read through a code
shift fixed on the training lines (`verification/v10_second_measure/`). System 2 is applied unchanged; KEY_v10 is
unchanged in its file and read through a remapping (+10/+9 shift, a 161-169 rule fitted on our training key, w written v).
The transcription is ours (`transcriptions/113R_L19-L33_final.tsv`, frozen 14 Nov 2026).

## How this was made
1. The 301 numbers were decoded **once**, with the System 2 table unchanged, after the freeze was pushed
   (`verification/`, held-out test v1): char score **0.748** against the period gloss, best of 200 shuffled controls 0.289,
   z 12.2, 0 of 200 controls at or above. **Not validated** at the 0.85 bar; clear signal over the controls.
   The prognosis written before the run was 0.55-0.80.
2. The decode (`decryptions/113R_L19-L33_sys2.txt`) was then cut into words and set against the clear of these lines,
   which is the middle of the period gloss (G10 word 4 to G19 word 3).
3. Where the decode and our gloss reading differed, the gloss was looked at again on the image (R0003797_00113, full size),
   lines G11-G18. No image is added to the repository.
4. On 14 Dec 2026 the same numbers were decoded a second time with KEY_v10, through the shift 9-32 +10, 33-160 +9,
   161-169 onto KEY_v10's vowel block 168-170 by a fitted rule (w written v), fixed on the training key before this decode
   (`decryptions/113R_L19-L33_v10shift.txt`). Char score **0.7233** (best of 1000 controls 0.280): **not validated**.
   The passage had been burnt on 7 Dec, so this is a second measurement on a known passage, not a held-out test
   (`verification/v10_second_measure/README.md`). Its order (plan before result) rests on our own record only.

The KEY_v10 values used here were frozen by Malcolm McBratney from the glossed despatch of 11/21 Nov 1675 (image 102R),
the 1676 memorial and Bonde's despatches of 1676-1678 (`targets/bonde1676/despatches/keys/LINEAGE.md`), not from this
letter. The shift rule, however, was set by us after we had read this passage on 7 Dec, and its 161-169 part maps nine
codes onto KEY_v10's three vowels (168 å, 169 ä, 170 ö) so as to reproduce our training key: KEY_v10's own values at
161-169 are those of System 2 (161 i, 164 s, 165 n, 167 e). **No word is counted from that part of the rule.** The key
remarks below are observations on a burnt passage, not a test.

## Marks
plain = sure: for every letter, the cipher read with one of the two tables (System 2, or KEY_v10 through the +10/+9
shift only), or with a second choice that the arbiter left in the frozen transcription, gives the letter of the period
gloss, and the gloss word is that word, spelling variants of the gloss allowed as on 7 Dec (w/v, ch/ck, är/ähr). `{x}` probable: one witness or one cell differs, reason given. `[x]` restored from the gloss where
neither table has a value. `‹x›` unresolved.

The two tables are combined cell by cell: KEY_v10 is used only to fill cells where System 2 has no value. That is more
lenient than the 7 Dec rule (System 2 alone), and the change is stated in every row it touches. Under the +10/+9 shift
the two tables differ in this passage only at 30 (s/st) and 37 (z/e), both in words left probable or unresolved.

## Reading, line by line (cipher lines; the gloss words they carry)

| line | reading | decode (System 2) | notes |
|---|---|---|---|
| L19 | (…behagad)e migh till {underhåld} här | e migh till uuderhsld här | `e` ends "behagade" of L18. underhåld: 33 (alt 38) should be n. 164 is å here, as in the draft key; System 2 and KEY_v10 itself have s |
| L20 | {å} orten tillsäiia {hvilcka} | gortentillsäiiahvilbk | å: the gloss has "å"; the group (67, arbiter: 67 against 19) gives g in both tables. hvilcka: 73 gives b |
| L21 | {fast} the {ei} ‹138› giöra till- | afakt?heei?giöratill | fast: 54 gives k (gloss "fast"). the: 142 = t in KEY_v10 (no value in System 2; the draft key also has t). ei: the cipher gives e i; our gloss reading had "ni", the image does not settle it. 138: KEY_v10 gives i; the word is still unresolved |
| L22 | -fyllest till {hvadh} {iag} [sk]all | f?llesttill?vadhivg?all | tillfyllest: 85 = y in KEY_v10 (gloss "tillfyll#st"), 216 ll in System 2. hvadh: 125 = h in KEY_v10, but only as a tier-Q value (proposed after decodes, not from a gloss), and the gloss has "hwad": left probable. 243 has no value in either table (gloss "sk"). iag: 34 gives v (see below) |
| L23 | {utläggia} dock ähr {iag} väl | utlättiadockährivgvä? | utläggia: 212 gives tt in System 2, the gloss "utlaggiä" wants gg; KEY_v10 has no 212. dock = gloss "doch". väl: 21 = l in KEY_v10 |
| L24 | ‹nöijder› och intet {vi[ll]} spa- | ?ögsrochintetvi?s?a | ‹90 163 45 113 65› against gloss "n#gder": unresolved; KEY_v10 reads 90 as st, which does not help. vill: 52 = l in KEY_v10, the gloss has ll. spara: 48 = p in KEY_v10 |
| L25 | -ra ‹at› mitt {egit} ‹asi?› {ut} {i} {h{a}[n]s} | raaamitte?itasixutihv?s | egit: 101 = g in KEY_v10; mitt egit = "my own", but our gloss reading had "mi# rvit", so it stays probable. ‹asi?›: gloss "att än till", cipher a s i x/u (30 is st in KEY_v10): unresolved; "ut i" from the cipher only |
| L26 | {maiestetz} {tienst} till sä- | maiestftztiensgtillsä | 43 gives f for e in both tables; 37 is z in System 2, e in KEY_v10. tienst with the arbiter's second choice 61 (t) |
| L27 | -ttia {så} {frampt} {iag} {icke} {måste} | ttiasifrvmptivgi?keme | så: 161 gives i in System 2 and in KEY_v10 itself; å only from our draft key and the fitted vowel rule, so probable. icke: 96 = c in KEY_v10, but our gloss reading has "inte". måste: 62 = st (head of L28) in KEY_v10, 167 å only through the fitted vowel rule; our gloss reading has "muste". Both left probable until the gloss is looked at again |
| L28 | ‹se(e)› migh {så} olyckelig | ?eseemighsiolyckelig | så: 161 as in L27. olyckelig: cipher and image agree; our gloss reading had "obilligt" |
| L29 | att utslutas af {then} {[K]ongeli-} | attutslutasafthensonge | utslutas: cipher and image ("uthslutas") agree; our gloss reading had "utheslutet". then: gloss "thes". 164 gives s in System 2 (KEY_v10 itself s too) where the gloss has K |
| L30 | -{g} {nåde} alle andra thes | li?nideallandrathes | 101 = g in KEY_v10 (Kongelig), but the K is still restored, so the word stays probable. nåde: 161 as in L27 (gloss "Nade") |
| L31 | undersåtare hafva att {glo-} | bndersitarehafvaattglo | **undersåtare**: cipher (arbiter's second choice 33 = u; 161 = å) and image agree; our gloss reading had "m#nistrar##" |
| L32 | -{riera} sig {af} thet ähr väl | riesasigafthetährväl | af thet ähr: cipher and image agree; our gloss reading had "att the# ör"; "af" is less clear on the image. gloriera (L31-L32): 113 or the second choice 112 (r); gloss "glorieera" |
| L33 | sant {iag} hafver {än} intet | santraghafvernnintet | sant: cipher, and the image has a long s; our gloss reading had "fant". iag: 65/59. än: 165 gives n in System 2 and in KEY_v10 itself; ä only from our draft key and the fitted vowel rule |

## Count (words of the clear of L19-L33, G10 word 4 to G19 word 3)

| words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|
| 71, 7 Dec 2026 (System 2 only) | 32 | 32 | 2 | 5 | 0.451 |
| 71, 14 Dec 2026 (System 2, gaps filled from KEY_v10) | **36** | 29 | 1 | 5 | **0.507** |

Words split over two lines (tillfyllest, spara, sättia, Kongelig, gloriera) count once; "(…behagad)e" belongs to the
word before the passage and is not counted. The restored words were the and skall on 7 Dec; skall (243) is now the only one. By letters, 171 of the 316 letters of
the reading are sure (0.541), and 296 are sure or probable (0.937). The 95% read bar is not reached: **read in part**.

Four words changed class on 14 Dec, each through one cell where System 2 has no value and KEY_v10 has one: tillfyllest
(85 y), väl (21 l), spara (48 p) and the (142 t); details and KEY_v10's tier for each cell in
`verification/v10_second_measure/README.md`. Two more words, icke and måste, would be sure if the gloss were reread as
the cipher gives them; they are left probable here.

## English (approximate; probable words included)
"... [His Majesty] was graciously pleased [to grant] me for my maintenance here in this place, which, though they do not
suffice for what I must lay out, yet I am well content and will not spare my own ... in His Majesty's service, provided I
need not see myself so unhappy as to be shut out of the royal grace that all His other subjects can boast of. It is
indeed true, I have not yet ..."

## What this changes in the reading on main
- Our reading of the gloss (`gloss/113R_G05-G20_after_blind_check.tsv`, `readings/113R_gloss_G01-G20.md`) has, in G16-G18,
  "så obilligt att utheslutet", "andra thes m#nistrar##" and "att the# ör wäl fant". The cipher and a new look at the
  image give **"så olyckelig att uthslutas"**, **"andra thes undersåtare"** and **"af thet ähr wäl sant"**. The summary of
  the first text entry ("the royal grace the other ministers enjoy") should then read "all his other subjects". We have
  not edited those files: the change is for you to rule.
- Probable, from the cipher alone: G11 "ni" -> "ei"; G14 "mi# rvit" -> "mitt egit". With KEY_v10 the cipher also gives
  "icke" and "måste" where our gloss reading has "inte" and "muste"; not checked again on the image.

## Remarks on the two tables (observations on a burnt passage, not a test)
- **161 = å**, not i, in four words: så (L27), så (L28), nåde (L30), undersåtare (L31). Our draft key has å. System 2
  and KEY_v10 itself both have i at 161 (and s at 164, n at 165, e at 167); the å of the shifted key comes from a rule we
  fitted, so it is not a second source.
- **164**: underhåld (L19) wants å, as in the draft key. Its second use (L29) is unclear.
- **34** gives a in iag, frampt and hans, and v in hvilcka and hafva. All three tables have v; left open.
- **212** in "utläggia" (L23) wants gg, not tt (one context only). KEY_v10 has no value for the doubled letters;
  System 2's ll and tt hold here (till, alle, skall; mitt, sättia, att).
- The cells where the two tables differ, or where only one has a value, are listed in
  `verification/v10_second_measure/README.md`.

## Credits
System 2 table and the +10/+9 relation between the two systems: Viktor Kvant (Precatio, #1311). KEY_v10 of the main Bonde
table: Malcolm McBratney (`mmcbratney`; `bonde1676`, issue #453; PR #1779, closed; `targets/bonde1676/despatches/keys/LINEAGE.md`). Transcription, both decodes, the shift rule
for KEY_v10 and this reading: Brice Dudout with Claude agents.

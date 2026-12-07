# 113 right, cipher lines L19-L33: the cipher read with the System 2 table, set against the period gloss

Brice Dudout (Claude agents), 7 Dec 2026. Built on **Viktor Kvant's System 2 table** (`contributor_kvant/nyckel_sys2.tsv`,
#1311), applied unchanged; the transcription is ours (`transcriptions/113R_L19-L33_final.tsv`, frozen 14 Nov 2026).

## How this was made
1. The 301 numbers were decoded **once**, with the table unchanged, after the freeze was pushed
   (`verification/`, held-out test v1): char score **0.748** against the period gloss, best of 200 shuffled controls 0.289,
   z 12.2, 0 of 200 controls at or above. **Not validated** at the 0.85 bar; clear signal over the controls.
   The prognosis written before the run was 0.55-0.80.
2. The decode (`decryptions/113R_L19-L33_sys2.txt`) was then cut into words and set against the clear of these lines,
   which is the middle of the period gloss (G10 word 4 to G19 word 3).
3. Where the decode and our gloss reading differed, the gloss was looked at again on the image (R0003797_00113, full size),
   lines G11-G18. No image is added to the repository.

The passage is now burnt for any test. The key remarks below are observations on it, not a second test.

## Marks
plain = sure: the cipher (System 2 value, or a second choice that the arbiter left in the frozen transcription) and the
period gloss give the same word; `{x}` probable: one witness or one cell differs, reason given; `[x]` restored from the
gloss where the code has no value; `‹x›` unresolved.

## Reading, line by line (cipher lines; the gloss words they carry)

| line | reading | decode (System 2) | notes |
|---|---|---|---|
| L19 | (…behagad)e migh till {underhåld} här | e migh till uuderhsld här | `e` ends "behagade" of L18. underhåld: 33 (alt 38) should be n, 164 (table s) is å here |
| L20 | {å} orten tillsäiia {hvilcka} | gortentillsäiiahvilbk | å: the gloss has "å"; the group (67, arbiter: 67 against 19) gives g. hvilcka: 73 gives b |
| L21 | {fast} [t]he {ei} ‹138› giöra till- | afakt?heei?giöratill | fast: 54 gives k (gloss "fast"). the: 142 has no value. ei: the cipher gives e i; our gloss reading had "ni", the image does not settle it. 138: no value |
| L22 | -{f[y]llest} till [h]vadh {iag} [sk]all | f?llesttill?vadhivg?all | 85 and 125 no value; 243 no value (gloss "sk"). iag: 34 gives v (see below) |
| L23 | {utläggia} dock ähr {iag} {vä[l]} | utlättiadockährivgvä? | utläggia: 212 gives tt, the gloss "utlaggiä" wants gg. dock = gloss "doch" |
| L24 | ‹nöijder› och intet {vi[ll]} {s[p]ara} | ?ögsrochintetvi?s?a | ‹90 163 45 113 65› against gloss "n#gder": unresolved. 52, 48 no value |
| L25 | (spa)ra ‹at› mitt {e[g]it} ‹asi?› {ut} {i} {h{a}[n]s} | raaamitte?itasixutihv?s | mitt egit = "my own"; our gloss reading had "mi# rvit". ‹asi?›: gloss "att än till", cipher a s i x/u: unresolved; "ut i" from the cipher only |
| L26 | {maiestetz} {tienst} till sä- | maiestftztiensgtillsä | 43 gives f for e; tienst with the arbiter's second choice 61 (t) |
| L27 | -ttia {så} {frampt} {iag} {i[c]ke} {må[st]e} | ttiasifrvmptivgi?keme | så: 161 gives i (here å). icke: 96 no value; gloss read "inte". måste: 167/161, 62 no value; gloss "muste" |
| L28 | ‹se(e)› migh {så} olyckelig | ?eseemighsiolyckelig | olyckelig: cipher and image agree; our gloss reading had "obilligt" |
| L29 | att utslutas af {then} [K]ongeli- | attutslutasafthensonge | utslutas: cipher and image ("uthslutas") agree; our gloss reading had "utheslutet". then: gloss "thes". 164 again unclear |
| L30 | -[g] {nåde} alle andra thes | li?nideallandrathes | 101 no value (g here and in L25 "egit"); nåde: 161 = å |
| L31 | undersåtare hafva att {glo-} | bndersitarehafvaattglo | **undersåtare**: cipher (arbiter's second choice 33 = u; 161 = å) and image agree; our gloss reading had "m#nistrar##" |
| L32 | -{riera} sig {af} thet ähr väl | riesasigafthetährväl | af thet ähr: cipher and image agree; our gloss reading had "att the# ör"; "af" is less clear on the image. gloriera (L31-L32): 113 or the second choice 112 (r); gloss "glorieera" |
| L33 | sant {iag} hafver {än} intet | santraghafvernnintet | sant: cipher, and the image has a long s; our gloss reading had "fant". iag: 65/59. än: 165 gives n |

## Count (words of the clear of L19-L33, G10 word 4 to G19 word 3)

| words | sure | probable | restored | unresolved | sure share |
|---|---|---|---|---|---|
| 71 | 32 | 32 | 2 | 5 | **0.451** |

Read in part. The probable words are probable mostly because the System 2 table has no value, or another value, for one
cell; they are listed with their reasons above.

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
- Probable, from the cipher alone: G11 "ni" -> "ei"; G14 "mi# rvit" -> "mitt egit".

## Remarks on the System 2 table (observations on a burnt passage, not a test)
- **161 = å**, not i, in four words: så (L27), så (L28), nåde (L30), undersåtare (L31). Our draft key (`key/key.tsv`) has å.
- **164**: underhåld (L19) wants å (draft key å; System 2 s). Its second use (L29) is unclear.
- **34** gives a in iag (L22, L23, L27), frampt (L27) and hans (L25), and v in hvilcka (L20) and hafva (L31). Both tables
  have v. One code with two values is odd; left open.
- **212** in "utläggia" (L23) wants gg, not tt (one context only).
- Codes with no value in System 2 that the context fills: 101 g (egit, Kongelig), 125 h (hvadh), 142 t (the),
  96 c (icke), 165 ä (än). 142 t and 96 c are also in the draft key.
- System 2's doubled consonants hold here: 216 ll (till, tillsäiia, alle, skall), 246 tt (mitt, sättia, att).

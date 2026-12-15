# Reading: Mazzini, letter of [Nov] 1859, Edizione Nazionale vol. 65 (Epistolario XXXVIII) p. 216, cipher postscript

State: decoded, not read (first pass under our 65% line). AI work (Claude). No person has checked the transcription, the key or this reading by hand.

Clear text before the cipher: "Indirizzi. se non li aveste." (Addresses, if you did not have them.)
Clear words inside the passage: "tutti" before the last group, "etc." at the end.

Marks: `[...]` one unread word; `[?xx]` letters supplied from context, not from the cipher; `{xx}` letters given only by
the emended key v1.1 (not by the first pass). Word division and capitals are ours; the decryption has none.
Per-letter status for every one of the 62 cipher letters: ledger_v65p216.tsv (S = first pass, E = emended key v1.1,
N = no reading).

## 1. Reading of record (first pass, key v1.0 = Gutenberg 1012 text of Inferno I 1-13 as is)

Decryption, group by group (decryption_v65p216.txt):
`marianasimoniaseaszappacaterinabro | iaearauareelchiccv | itdrri | (tutti) asie (etc.)`

Mariana Simoni [...] Zappa, Caterina Bro[...] [...] — [...] — tutti [...] etc.

- Read on the first pass: 33 of 62 letters (ledger status S) = 0.532. This is UNDER our own 65% line: on that measure the
  reading of record fails.
- Words: 10 cipher words in the reading below (Mariana, Simoni, Luigia, Zappa, Caterina, Broggi, Maria, Fraschina, the
  group "itdrri", Lugano). Whole words read on the first pass: 4 (Mariana, Simoni, Zappa, Caterina) = 4/10.

## 2. Secondary reading (key v1.1, NOT the figure of record)

Key v1.1 changes two verses (Inferno I.5 "esta" -> "questa", I.7 "Tant'" -> "Tanto"); both changes were inferred from the
held-out passage on p. 192 (emendations_v1_1.md), so this reading is not a test.
Decryption (decryption_v65p216_v1_1_secondary.txt):
`marianasimoniluigtzappacaterinabro | ggimariafraschiccv | itdrri | (tutti) luga (etc.)`

Mariana Simoni, {Luig}[?ia] Zappa, Caterina Bro{ggi}, {Maria} {Fras}chi[?na] — [...] — tutti {luga}[?no] etc.

- Letters: 33 S + 19 E = 52 of 62 = 0.839 (secondary). 10 letters have no reading (N).
- Whole words read with v1.1 and no supplied letters: 6/10 (Mariana, Simoni, Zappa, Caterina, Broggi, Maria).

## Holes and supplied letters, one by one
1. Letter 18 (V.5): v1.0 "s", v1.1 "t"; "Luigia" needs "i" then a sixth letter the cipher does not have. Hole; "ia" supplied from the clear-text name (p. 284).
2. Letters 50-52 (III.1, III.1, III.13): "c c v" under both keys, where "Fraschina" wants "na". The blind second reader flagged the printed "1. 1.13" as possibly mis-set (timestamps/blindread/NOTES.md). Hole; "na" supplied from the clear-text name.
3. Letters 53-58 (XIII.26.29.17, VIII.5.7.21): "itdrri" under both keys. Unread word (one dash-delimited group; extent one word, estimate).
4. Letters 59-62 (V.9.2.17.6): v1.1 "luga"; "no" supplied from context ("tutti ... etc.": all at Lugano). The four groups were glimpsed under key line 5 before the freeze (FREEZE_v1_0.md, disclosure).

## Check against clear text (made after the decode, so a check, not a blind test)
Vol. 65 p. 284 prints in clear "signora Marianna Simoni - signora Luigia Zappa - signora Caterina Broggi"; a "Sig. Maria
Fraschina Guerri" appears near p. 386; the place is Lugano. Note "Marianna" (nn) in clear against "mariana" in the cipher.
Matching letters (scripts/compare_names.py, compare_names_v1_0.txt): v1.0 36/48, v1.1 47/48, over the first 48 letters.

## 4. Reading with key v2 (Mazzini's own 1842 Dante; 15 Dec 2026, see NOTES.md)

Decryption (`decryption_v65p216_v2_mazzini1842.txt`):
`marianasimoniluigtzappacaterinabro | ggimariafraschiccv | gnerri | (tutti) luga (etc.)`

Mariana Simoni, Luig[?ia] Zappa, Caterina Broggi, Maria Fraschi[?na] — Gnerri — tutti Luga[?no] etc.

58 of 62 cipher letters as decoded. The misses are « t » (V.5) in Luig[?ia] and « ccv » (« 7. 1. 1.13. ») in
Fraschi[?na]. « no » of Lugano is not in the cipher.


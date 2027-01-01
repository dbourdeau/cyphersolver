# Michel de Seure to Henri II, Lisbon, early 1559 (BnF NAF 6638, nos. 4 and 5): seure1558 key family, read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Lead 7045 (our TAMIS report, issue #1519). Work of 9 Dec 2026 (Brice Dudout, with AI agents). Status: in progress; No. 5
read in part, 79.4 % (26 Dec 2026; see the last section, which corrects the older ones). The clear text of both cipher passages is in the volume
itself (images 41-46). The sections down to the last one are kept as written on 9 and 21-22 Dec 2026.

## The manuscript
- BnF NAF 6638, "Dépêches originales du chevalier de Seure et du S^r de Nicot, ambassadeur de France en Portugal"
  (1559-1561), Gallica ark:/12148/btv1b525105423. The Gallica record says it is a **copy** (19th century) of
  ms. 110 of the autograph collection of the Imperial Library, St Petersburg, which is very probably the former
  Dupuy 475 that Falgairolle (1897) borrowed and edited (same title, same years). Folio references of the original are written in the margin ("F. 10a",
  "F. 12a", "F. 14a").
- Images used: 41 (page 29) and 47-55 (pages 35-43); context 5-60. Source gallica.bnf.fr / BnF.
- **No. 4** (ends on image 46; start not checked), Seure to the King, early 1559 (Peru treasure, the new viceroy, Genoese asiento of
  600,000 escudos at 18 %, Laredo, the Medina fairs: the same news as fr. 3151 nos. 40-44 but later). On image 41 a
  cipher block of 262 signs (after "comme il feroit s'il avoit guerre") is **followed by its clear text**, copied
  from the original: "Par ou Vostre Majesté peult veoir que l'occasion dont il luy a pleu m'escripre est passée à
  cause de la venue de la flotte; et neantmoins puis que elle est en ceste bonne volunté d'entendre à telles et si
  necessaires besongnes, et que asseurement toutes l'esperance de vostre ennemy, si vous n'avez la paix est mise sur
  l'aller et retour de ceste ditte flotte qui va maintenant ...". This block is therefore already solved by the
  contemporary decipherment; we used it as a crib only.
- **No. 5** (images 47-55, "N° 5", "F. 12a" to "F. 14a"), Seure to the King: nine pages of cipher (4,269 signs:
  2,875 on images 47-52, 1,394 on 53-55), then two and a half pages of clear (images 56-59: his recall, payment of
  his estates "par ledit Plannoy", 110 French subjects of two ships of Dieppe and La Rochelle sent to the galleys by
  the Casa de Contratación, taken by the Peru fleet "au canal de la Floridda"; the prize of captain Mesmyn of La
  Rochelle), signed "Le Chevalier de Seure", address "Au Roy". No date in the copy (estimated early 1559: after the
  December 1558 letters of fr. 3151, before Nicot replaced Seure). No decipherment in the copy.
- No. 6 (image 60) is Catherine de Médicis to the King of Portugal, September 1559 (printed by Falgairolle).

## Prior work
- Not in catalogue.json, leads.json (except our lead 7045) or targets/ (checked on main 48b01a5, 9 Dec 2026).
  seure1558 covers fr. 3151 nos. 39-44 (December 1558): different letters; a 10-letter overlap test between our
  working decode of no. 5 and Robinson's five decryptions finds only "que don Alvaro".
- Falgairolle 1897 (archive.org OCR, jeannicotambassa00nico) prints Nicot's correspondence and the royal minutes
  (Pièces nos. 6-57 of the St Petersburg manuscript), **not** Seure's nos. 4 and 5: none of the clear phrases of
  nos. 4-5 (besongnes, Plannoy, Mesmyn, contractation, Floridda) occurs in the OCR.
- Cryptiana unsolved.htm: no Seure or Nicot. DECODE: not searched directly (no public search API); none known.
- Vila-Santa's chapter on Seure and Nicot's maritime espionage (Brill/De Gruyter) was not accessible (HTTP 405).

## The cipher
Same system as seure1558: the copyist redrew the signs (221 codes in the working value table, 173 distinct codes and variants in the transcription, for Robinson's 118:
several original signs are split by his hand, some merged). Nulls 7, 12, 13, 14, 30, 40, 100, M; D vostre, B vous,
R de, P que, N qui, beta si, mw au; letter-like groups "ma", "pa", "tas", "Res", "ser", "pour".

## What was done
- Transcription of images 41 (block) and 47-55 into codes: S001-S118 = Robinson's signs under neutral codes
  (`codes_S_to_robinson_labels.json`), C_* = copy classes (`copy_classes_inventory_fr.md`, French).
  47-52 by one agent; 53-55 by a second, blind agent with the frozen class inventory (held out, never decoded).
- Working value table (`key_table_working.tsv`): Robinson's values for S codes; copy classes fitted on the f041
  crib and, for classes absent from f041, by annealing with a 16th-century French character model on 47-52.
- `decode_f047-f052_working_unvalidated.txt`: letter stream of no. 5, images 47-52. It is noisy; isolated words and
  phrases can be seen ("tout l'argent qui ...", "la venue de la flotte", "la Nouvelle Espaigne", "de la Plata",
  "la riviere des [Amazones?]", "don Alvaro retourna", "ceulx qui en auront", "comme il n'a acoustumé",
  "secretement") but **no sentence is read** and none is claimed.

## Validation
See `validation.txt`: the held-out measurement was planned and the held-out pages frozen and timestamped, but it was
not run, because a power check on the training pages showed the bar cannot be met with the planned metric.

## Next steps
- A better value table (re-check of the copy classes against the f041 crib sign by sign, merging copyist variants).
- A clear copy: St Petersburg, National Library of Russia, ms. 110 (ex-Dupuy 475) may carry the secretary's
  decipherment of no. 5 as it did for no. 4; fr. 15871 (embassy register, Luís de Matos 1952) should be checked.
- Then one held-out measurement on images 53-55.

## Remaining gaps

- **No. 5, images 47-55 (4,269 signs), unread** — blocker: `workable`. The key family is known (seure1558), but the
  copyist's redrawn shapes are not yet mapped to Robinson's signs well enough to give sentences; the working table
  (`key_table_working.tsv`) is fitted, not validated. A clear copy (St Petersburg ms. 110, fr. 15871) would settle it
  (`needs-physical-access` if neither is online).
- **Images 53-55 held out** — kept unseen for one measurement with a better table or a clear copy.

## Escalation

- Siblings: seure1558 (fr. 3151 nos. 39-44, read by Angus Robinson) used as the key; overlap test with his
  decryptions finds only "que don Alvaro". No. 4 of this volume (image 41) used as the crib.
- Clear pages: image 41 (clear copied after the block, used); images 56-59 are the clear ending of no. 5, not a
  decipherment. No decipherment of no. 5 in the copy.
- Known keys: seure1558 (Robinson) applied; no other key of Seure's embassy known.
- Print: Falgairolle 1897 checked (prints Nicot and the royal minutes, not nos. 4-5); Luís de Matos 1952 and
  fr. 15871 not checked; Vila-Santa's chapter not accessible.
- [ ] Key rebuild: copy classes against the f041 crib sign by sign, merging copyist variants (open).
- [ ] Retry: decode 47-52 again with the rebuilt table, then the one held-out measurement on 53-55 (open).

---

## 21 Dec 2026 — Key recovery & frozen-key control test (KubaFracek; revised 22 Dec 2026)

Extends `targets/seure1559` by resolving the 19th-century copyist's redrawn signs against the original `seure1558`
manuscript scans (`BnF fr. 3151`, Gallica `ark:/12148/btv1b9059865k`, images `f072` and `f074`). No. 5 remains
**`not read`** / **`decoded, not read`**: clear French phrases, place names, and financial figures appear, but most
lines in `reading.md` still contain `[...]` gaps pending sign-by-sign re-transcription.

### Root cause of the 9 Dec 2026 stall
1. **Over-split classes + annealing collapse.** The initial working table split `seure1558` signs into ~97 invented
   `C_*` classes and annealed roughly 25 of them to `e` and 15 to `s`, inflating control scores and scrambling prose.
2. **Mismapped high-frequency signs.** Side-by-side visual comparison of `NAF 6638` (`f041`, `f047`–`f055`) against
   `fr. 3151` (`f072`) revealed clean 1-to-1 equivalences:
   - `S027` is `z_y = s` (not `y = dict`), confirmed across `f047.29`, `f048.05/13/14/18`, and `f049.30` (*resistance*).
   - `S001` (`brace`) is `par` (not `"parper"`).
   - `L_tas` is `nauires` — `seure1558`'s `tae = nauires` misread by the 19th-century copyist as cursive `tas` (9/9 hits:
     *bons nauires*, *armer nauires*, *nombre de nauires*, *cinq nauires qu'ilz ont faict*, *par des nauires*, etc.).
   - Key `S*`/`C_*` fixes include `S043=o`, `S054=o`, `S050=m`, `S055=que` (17 hits), `S068=b` (8 hits: *nombre*,
     *publier*, *brigantins*), `S089=faict` (8 hits), `S111=vous`, `C_p=c`, `C_pbarre=f`, `C_ff_boucle=a`, `C_zz=p`
     (*panama*, *septembre*, *temps*), `C_C3=g`, `C_eps=g` (*domingo*, *ung*), `C_eps_barre=e` (*venue*),
     `C_dieze_boucle=a`, `C_infini_barre=t` (*flote*, *eroient*), `C_d=h` (*prochain*, *hom[mes]*, *marchant*),
     `C_g8=et` (16 hits), `C_C=y` (*enemys*, *ay*, *portugays*), `C_G=y` (*celluy*), `C_s_point=o`, `C_m_tilde=au`,
     `C_6_tilde=s`, `C_ss_tilde=s`, `C_LL_barre=l`, `C_r=o`, `C_eta=e`, `C_L=e`, `C_A=e`, `C_Cr=e`, and `L_HARA=""`
     (end-of-cipher flourish following Seure's null-padding tail `40, 13, 14, 100, 30, 12, 7` on `f055.31`).
3. **Copyist eye-skip on `f041`.** On `f041.09`–`f041.11`, the 19th-century copyist duplicated the phrase
   *et si necessaires besongnes* (visually verified on the full-resolution scan).

### Frozen-key control test (`f053`–`f055`, 1,394 signs) & post-test edits
- **Frozen key** (`key_frozen_v1.tsv`, committed in this folder; 222 entries, built before post-test cleanup on `f053`–`f055`):
  - Committed LF SHA-256: `57636fc7296e3e5a40843b37c5f8d15ee921911ac1a1e3727a120c08fbfd9377`
  - Original CRLF SHA-256: `654a95fd800e824e3f5227a0cb0254162a562c230b72bb183f516ac7c7a00e7d`
  *(Correction: the initial 21 Dec commit dropped one `0` in `...cb0254162...` → `...cb254162...`, leaving a 63-character typo.)*
- **Held-out transcription** (`transcription_f053-f055_heldout.tsv`, DigiCert RFC 3161 `2026-12-09 07:45:30 GMT`):
  - LF SHA-256: `b3a33806b6e54f3e9bed7072df3cf50d486a52fbdc96dc1b5af9e606a68632bc` (unmodified).
- **Reproducible control script** (`control_test.py`, committed in this folder; 200 matched permuted-value controls, 1,595 decoded chars, 95 active non-null keys, seed `20261221`, all 43,505 lexicon words sorted):
  - 4-gram LM avg logP/char (`lang/lexicons/fr.json.gz` + `seure1558` plaintext, zero NAF 6638 text):
    **REAL = `-2.5913`** vs CTRL mean `-3.0587`, sd `0.1684`, max `-2.6767`, **`z = +2.78`**, beats **200/200**.
  - Word≥4 coverage (DP over `fr.json.gz`, `L <= 13`):
    **REAL = `0.5580`** vs CTRL mean `0.3770`, sd `0.0607`, max `0.5204`, **`z = +2.98`**, beats **200/200**.
  - Calibration on `seure1558` gold (11,224 chars): `avg_lp = -1.1998`, `cov4(first 2,000) = 0.7720`.
  *(The initial 21 Dec run printed LP `-2.5938` vs mean `-3.0536` / max `-2.6136`, `z=+2.81`, and cov4 max `0.5501`, `z=+2.81`, because the original local script sliced an unsorted `set` with `list(words)[:40000]`.)*
- `lang.lm.load("fr-1530-despatches")` was unavailable locally (`fr-1520s-diplomatic` missing), so the LM was trained
  solely on `lang/lexicons/fr.json.gz` + `seure1558` plaintext.
- **Post-test edits (`key_frozen_v1.tsv` → `key.tsv`)**: exactly 20 values changed/added after the frozen-key test
  (full table in `validation.txt`): `C_G` (`e`→`y`), `C_L` (`l`→`e`), `C_alpha` (`s`→`b`), `C_eta` (`n`→`e`),
  `L_tas` (`tas`→`nauires`), `S001` (`parper`→`par`), `S064` (`f`→null), `S107` (`escuzisconiecturaloneocurence`→`escuz`),
  added `L_HARA` (null), `L_do` (`do`), `L_po` (`po`), `L_pora` (`pour`), and listed 8 unassigned `N_*` marks (`?`).
  Codes like `C_6_tilde` (`s`) and `C_C` (`y`) already held those exact values in `key_frozen_v1.tsv`; later `f053`–`f055`
  lines in `key.tsv`'s `origin` column were added only as corroborating citations after decoding.
- **Scope note**: `key.tsv` itself is an in-sample refinement incorporating the 20 post-test edits above, and `f053`–`f055`
  have now been decoded and inspected, so they can **no longer** serve as an unseen held-out test.
- **Dictionary letter coverage vs. reading share**: the `0.6152` (`0.615`) figure for No. 5 (`0.6273` on `f047`–`f052`,
  `0.5874` on `f053`–`f055`) is DP dictionary **letter** coverage (words ≥ 4 letters over `fr.json.gz` on raw unedited
  `decryption.txt`), **not** a share of words read.

### Fragments visible in No. 5 (`f047`–`f055`, decoded, not read)
Clear French phrases, geography, and financial sums emerge from an early-1559 Spanish treasure-fleet and Mediterranean
report from Michel de Seure in Lisbon to Henri II, though most lines remain incomplete (`[...]`):
- **Caribbean / Indies (`f047`–`f051`)**: *Porto Rico*, *San Domingo*, *Panama*, *coste de Honduras*, *Vera Cruz*,
  *Neufue Espaigne*, *port de Plata*, *Nombre de Dios*, *riuiere de Chagre*, fleet movements until September,
  1,000–1,200 men crossing to Panama.
- **South America / informants (`f052`–`f053`)**: *Don Alvaro* (de Bazán), Portuguese/*marans* informants,
  *riuiere des Amazones*, equinoctial line, *fustes et brigantins*, *Castellans retournent*, five newly built ships.
- **Mediterranean & Genoese finance (`f053`–`f055`)**: *la Golette* (La Goulette, Tunis — twice on `f053.29/31`, once
  on `f054.05`), *Cartagena*, *Dragut* (Turgut Reis), *roi de Tounis*, *Barselone*, *Genuois*, 1.5 million license,
  *Laredo*, 600,000 *escuz* exchange to *Flandres* at 18% (*dix-huict*), sea expenses, 2.3 million *escuz*, 800,000
  and 200,000 *escuz* payments.

### Files added / updated
- `key_frozen_v1.tsv` — frozen 21 Dec 2026 table (222 entries) used in `control_test.py`.
- `control_test.py` — deterministic, repo-relative matched permuted-value control script (200 controls).
- `key.tsv` — canonical copy-code → value table (234 rows: 226 mapped, 8 unassigned `N_*` marks producing 10 `?` tokens on `f053`–`f055`; 1 additional `C_phi_petit` token on `f041.04` also emits `?`).
- `decode.py` — deterministic replay script reading the two original unmodified TSVs + `key.tsv` → `decryption.txt`.
- `decryption.txt` — unedited replay (294 lines, 4,531 tokens, 11 unassigned `?` = 0.24%: 1 on `f041.04` + 10 on `f053`–`f055`).
- `reading.md` — normalized Middle French reading for No. 4 (`f041`) and draft notes for No. 5 (`f047`–`f055`, `decoded, not read`), marking every doubtful word `[?]` and noisy span `[...]`.
- `translation_en.md` — English translation matching `reading.md`.
- `WORKLOG.md` — chronological log including failed/control steps and the 22 Dec review revision.
- `profile.json` — preserves Brice Dudout's 9 Dec 2026 title, method, parts, and credits verbatim alongside the 21 Dec work; No. 5 stays `not read` / `decoded, not read`, `fraction_read: 0`, `first_break: false`.

## Transcription doubts
- **`C_alpha` conflation**: merges some `b` (*bon*, *nombre*, *beau*) with some `s` (*si sont*) in the first-pass
  transcription.
- **Stroke swaps**: occasional `t`/`l` (`C_tt_gras` vs `ee`/`C_e`, e.g. *mille* → *milte* on `f055.07/10/17`), `n`/`z`,
  `i`/`r`, and `a`/`s` confusions inherited from the 19th-century copyist or first-pass TSV.
- **Unassigned marks**: 8 `N_*` marks in `key.tsv` (10 tokens on `f053`–`f055`) plus `C_phi_petit` on `f041.04` (11 total `?` = 0.24%) are left honestly unassigned.
- **`f041` copyist eye-skip**: *et si necessaires besongnes* duplicated on lines `f041.09`–`f041.11`.

## Remaining gaps
- **No. 5 full clean text (most lines contain `[...]` gaps)** — blocker: `workable`. Opening/transitional spans
  (`f047.01`–`17`, `f049.01`–`04`, `f050.01`–`08`, `f051.01`–`08`, `f053.01`–`08`, `f054.08`–`13`, `f055.12`–`16`)
  have scattered single-letter copy/transcription slips preventing continuous sentences. A fresh sign-by-sign
  re-transcription of all 4,269 signs against `fr. 3151` shapes (or locating a clear contemporary decipherment in
  St Petersburg NLR ms. 110 / BnF fr. 15871) is needed to move No. 5 beyond `decoded, not read`.
- **Singletons (`N_*`, 11 tokens)** — left unassigned pending visual check against `fr. 3151`.

## Escalation
- **Done**: Visual match to `fr. 3151` (`seure1558`), recovery of `L_tas = nauires`, `S027 = s`, `S001 = par`, and
  major `C_*`/`S*` mappings; frozen key `key_frozen_v1.tsv` and deterministic `control_test.py` committed (200/200
  matched controls on `f053`–`f055`); all 20 post-test edits to `key.tsv` documented.
- **Open**: Sign-by-sign re-transcription of `f047`–`f055` from the Gallica scans (to split `C_alpha` and eliminate
  `t`/`l`/`i`/`r` slips), and/or checking St Petersburg ms. 110 (ex-Dupuy 475) and BnF fr. 15871 for a contemporary
  decipherment. Note that `f053`–`f055` have now been decoded and cannot serve as an unseen held-out test again.

## Reproduction terms & source scans
- **BnF NAF 6638**: Gallica `ark:/12148/btv1b525105423`, IIIF endpoint
  `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525105423/f{p}/full/max/0/default.jpg`
  (images `41`, `47`–`56`).
- **BnF fr. 3151** (comparison scans): Gallica `ark:/12148/btv1b9059865k` (images `72`, `74`).
- **Reuse terms**: Source gallica.bnf.fr / Bibliothèque nationale de France — public domain (non-commercial reuse free
  with attribution; commercial reuse subject to BnF licence). No large Gallica image files are committed to this repo.

## AI disclosure
- 21 Dec 2026 work by `KubaFracek` using **Gemini Helium High** orchestrated by **Gemini Neon**.
- 9 Dec 2026 prior work by `dudout` (Brice Dudout) using **Claude Opus 5.5 (Anthropic)**.

---

## 26 Dec 2026: No. 5 read in part against its clear text in the same volume (Brice Dudout)

**Correction to the sections above.** They say that the copy has no decipherment of No. 5. It has one: the clear text that
starts after the cipher block of image 41 and runs to image 46 is the text of the cipher of images 47-55. On 9 Dec it was
taken for the end of No. 4. **aaymeloglu** pointed this out in issue #3388 (55 of 56 blocks of the older decode in the
order of the clear text). He also reports there that the two numbers are one letter, dated Lisbon, 12 February 1559; the
date was not checked here. The text was therefore known in its time and stands in clear in the volume.

**What was done.**
1. The clear text of images 41-46 was transcribed (`clear_no4_f041-f046.tsv`).
2. A key was learned automatically from the clear text and the signs of images 41 and 47-52, then applied once to images
   53-55, with the criteria fixed before the run (`PROTOCOL_clear_v1.md`, `MANIFEST_clear_v1.sha256`; the hashes were kept
   locally, not timestamped by a third party). Agreement with the clear text, letter by letter:

   | on images 53-55 (1,394 signs, 1,748 clear letters) | accuracy |
   |---|---|
   | key learned from the clear text | **0.7511** |
   | `key.tsv` (edited after seeing these pages) | 0.6968 |
   | `key_frozen_v1.tsv` | 0.6745 |
   | seure1558 values alone | 0.3335 |
   | 200 clear texts with the words shuffled: mean / best | 0.2454 / 0.2574 |
   | 200 keys with permuted values: mean / best | 0.1772 / 0.2185 |

   All three criteria are met (at least 0.60; best control + 0.30; `key_frozen_v1.tsv` + 0.02). These pages were held out
   from the fit, not from the reader: they had been decoded on 21-22 Dec and the clear text had been read.
3. Most of the remaining errors came from the transcription of 9 Dec, which put different signs in one class
   (`C_tt_gras` = t and *le*; also `S041`, `S042`, `S043`, `S070`, `C_g`, `C_eps`). The nine pages were transcribed again,
   sign by sign (`transcription2_f047-f055.tsv`), **with the clear text already known**: this is not an independent
   transcription, and every figure from it is a consistency check. A key from images 47-52 gives 0.8598 on 53-55.
4. `key_from_clear.tsv` is the key from all nine pages: 3,933 of 4,233 signs (92.9 %) stand on their value.
   `decryption2.txt` is its unedited output, `alignment2.tsv` the alignment sign by sign.

**Result.** Of the 1,197 words of the clear text that the copied cipher holds, the signs give 951 in full (79.4 %), and
66 more in another spelling (85.0 % together; that rule was added after the first count). This is under the 95 % bar, so
No. 5 is graded **read in part**. `reading_no5.md` marks each word; `translation_no5_en.md` is the translation.

**The grade is open to review.** `docs/_check_reading.py` counts 39 of the 95 sentences of the reading as clean (0.41, without
the file's English header), under the 0.60 or so expected for "read in part". The same text with the `[?]` marks taken off
scores 0.74, because the word list does not know many spellings and names. "Read in part" was kept because the full clear
text exists and 79.4 % of its words are given by the signs. No reading review is recorded.

**What the comparison shows about the copy.**
- f053.31 to f054.01: the copyist wrote "a la Goullette et en Secille par des" twice.
- f049.01 and f052.29: he skipped "[bu]tin à la ville ou il n'y a quasi [nulle]" and "[asseu]rée qu'il y a grandes et
  infinyes [richesses]". The clear text has both.
- Values new or made clear: A = *pour*, tt = *le*, rho = *il*, L2 = *moy*, Res = *perou*, V = *faict*, n = z (sign names of
  the second transcription; its header describes the shapes).

**Files.** Protocol run: `align_key.py`, `measure_clear.py`, `robinson_values.tsv`, `key_from_clear_v1.tsv`,
`measure_clear_v1.json`. Second transcription: `align_key2.py` (`split`, `final`), `start_values2.tsv`,
`measure2_split.json`, `measure2_final.json`, `words2.json`, `make_reading.py`, `reading_counts.json`. `key.tsv` and
`decryption.txt` of 21-22 Dec are unchanged.

**AI disclosure.** 26 Dec 2026 work by Brice Dudout using Claude Opus 5.6 (Anthropic).

## Transcription doubts (26 Dec 2026)
- Doubtful signs carry `?` in `transcription2_f047-f055.tsv`.
- Clear text: "debvoient", "maraus" (for *marrans*), "Valladolic" and "Secille" are written as they look.

## Remaining gaps (26 Dec 2026)
- **116 words of No. 5 that the signs do not give, and 64 one letter off** (blocker: `workable`): slips of the copyist,
  doubtful signs, or signs still merged. An independent transcription by someone who has not read the clear text would
  tell them apart; the original (St Petersburg, ms. 110) would settle the copyist's slips.
- **Date and numbering**: whether Nos. 4 and 5 are one letter of 12 February 1559 (issue #3388) is to be checked.

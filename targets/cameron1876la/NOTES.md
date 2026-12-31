# cameron1876la: Secretary of War J. D. Cameron to Brig. Gen. C. C. Augur, Washington, 7 December 1876 (NARA RG 107, M473 roll 94, frame 0764)

Status: read (18 of 18 cipher words, 100.0%, decoded mechanically after settling W06 pos 5 `{g, q}` -> `q` and reading the clerk's dark in-situ ink overwrite in W09 as `jrfsmf` from the blind reader's `{tn, m, tm}` + `{ff, f}` options; 16 of 18 words, 88.9%, and 87 of 90 letters, 96.7%, from the blind reader's first-choice shapes alone; 17 of 18 words, 94.4%, if the W09 overwrite is counted as a hole).

## The document

National Archives and Records Administration (US), Record Group 107, Microfilm Publication M473 (*Telegrams Collected by the Office of the Secretary of War (Bound), 1861-1882*), roll 94 (Volume 198, p. 165), NAID 294644848, frame 0764 (`2672x3200 px`). Public domain scan retrieved from `catalog.archives.gov`; linked with SHA-256 checksum and pixel dimensions in `sources.tsv` and not included here.

The telegram is mounted on the lower half of ledger page 165 (below a separate clear telegram of 5 December 1876 to Gov. D. H. Chamberlain) on a Western Union Telegraph Company blank dated `Dec 7 1876` (annotations `19W / 3-50` and `106 Paid Govt`), addressed `To Gen. C. C. Augur / New Orleans / Louisiana`, and signed in clear `J. D. Cameron / Secretary of War`. At the left margin of the first body line, the clerk wrote the clear-text prefix `A.G.O. cipher .` (Adjutant General's Office cipher), followed by 18 enciphered words (`90` cipher letters) in flowing 19th-century cursive. The clear prefix, header, and signature are excluded from all cipher counts. No period decipherment or interlinear gloss appears on the page or on the adjacent ledger pages. A subsequent archival search on 30 December 2026 located Cameron's contemporary clear outgoing draft in a separate collection: NARA Record Group 94, 1876 File No. 4788 (Sherman), `NAID 142988081`, frame `0437` (`objectId 142988518`, headed `A.G.O. cipher` and endorsed `Sent in cipher at 4 pm`; NARA `extractedText` SHA-256 recorded in `sources.tsv`).

## How the cipher works

The message uses a simple monoalphabetic substitution on the 26-letter English alphabet (`A.G.O. cipher`, distinct from the key in `cameron1876sc`), keeping word divisions, capitalization, and sentence punctuation (`key.tsv`). Twenty distinct cipher letters occur across the 90 cipher letters; six alphabet letters (`d, e, h, k, l, o`) do not appear in the message and are left unassigned in `key.tsv`. Several consecutive stretches show partial alphabetical structure (`g, h, i -> x, y, z`; `e, f -> f, g`; `s, t -> m, n`).

Worked first line (`Zg Xfafisr Yqiruqn bfmzifm nc`):
- `Z -> I`, `g -> f` gives `If`
- `X -> G`, `f -> e`, `a -> n`, `f -> e`, `i -> r`, `s -> a`, `r -> l` gives `General`
- `Y -> H`, `q -> u`, `i -> r`, `r -> l`, `u -> b`, `q -> u`, `n -> t` gives `Hurlbut`
- `b -> d`, `f -> e`, `m -> s`, `z -> i`, `i -> r`, `f -> e`, `m -> s` gives `desires`
- `n -> t`, `c -> o` gives `to`

The key was recovered from the ciphertext alone without any external key table or printed clear text. `python3 derive_key.py --check` recovers all 20 of 20 cipher letters blind under the repository's `en-modern` character 4-gram model (`spaces=True`), matching `key.tsv` exactly. `python3 decode.py --check` applies `key.tsv` mechanically to `transcription.txt` and reproduces `decryption.txt`. `python3 control.py` scores the key under `lang/lm.py` (`en-modern`, order 4, `spaces=True`): `-1.7793` nats/char, beating `25/25` Caesar shifts (max `-7.3701`) and `1,000/1,000` random monoalphabetic permutations (mean `-9.0745 ± 0.7432`, max `-5.8976`, `z = 9.82`). Cameron's contemporary clear outgoing draft located afterward in NARA RG 94 (`NAID 142988081`, frame `0437`, `objectId 142988518`) confirms this blind ciphertext-only break 100.0% word-for-word across all 18 enciphered words, including `W09` (`please`) over the dark in-situ ink overwrite.

## What was happening

On Thursday, 7 December 1876 — the day after the Presidential Electors cast their disputed votes in New Orleans (6 December 1876) — federal troops under Brig. Gen. Christopher C. Augur (commanding the Department of the Gulf, stationed in New Orleans) maintained order while competing Republican and Democratic factions contested Louisiana's electoral and gubernatorial returns.

Former Union Major General and U.S. Representative Stephen A. Hurlbut (R-Illinois), who had previously commanded the Department of the Gulf during the Civil War, was in New Orleans in December 1876 as a member of the U.S. House special investigating committee probing the Louisiana election returns and Returning Board proceedings. Secretary of War J. D. Cameron's `A.G.O. cipher` wire directs Gen. Augur to offer his own secure military telegraph cipher channel directly back to the Secretary of War if Hurlbut needs to communicate with Washington (`"If General Hurlbut desires to communicate with me please use your cipher for this purpose. Address me direct"`).

## Transcription doubts

Two separate visual transcriptions were made from overlapping native-resolution grayscale crops of frame 0764; the second reader worked blind, without knowledge of the key or context, and listed every letterform allowed by the ink (`work/readers.tsv`). Image-only count from blind first-choice shapes alone: 16 of 18 words (88.9%) and 87 of 90 letters (96.7%). Settling W06 pos 5 `{g, q}` and reading W09's dark in-situ ink overwrite from the blind reader's own visual alternatives gives 18 of 18 words (100.0%); counting W09's overwrite conservatively as a hole gives 17 of 18 words (94.4%).

- Line 2, W06 (`tcvvqaztsnf`, pos 5) - read: `q` (`communicate`); blind reader preferred `g` (`tcvvgaztsnf`) with `{g, q}` as visual alternatives, noting light ink with a faint hairline connector rising toward `a`; all other five `q` instances in this hand (`Yqiruqn` x2, `qmf`, `wcqi`, `jqijcmf`) have unlooped descenders and were preferred `q` by the blind reader; key established by the other 16 words gives `communicate` vs `commfnicate`; checked: image, decode, transcription
- Line 2, W09 (`jrfsmf`) - read: `jrfsmf` (`please`); heavily re-inked in the second half; blind reader listed `jrfstnff` as first choice with `{tn, m, tm}` for the middle cluster (explicitly noting `"m overwritten onto t (or vice versa)"`) and `{ff, f}` for the ending (explicitly noting `"a single heavily retraced/overwritten f"`); decoded here as the clerk's dark in-situ self-correction `jrfsmf` (`please`), subsequently confirmed word-for-word by Cameron's RG 94 clear outgoing draft (`NAID 142988081`, frame `0437`); checked: image, decode, transcription, RG 94 draft
- Line 3, W16 (`Sbbifmm`, pos 4) - read: `i` (`Address`); blind reader preferred `i` with `{i, r}` because the lower loop of `f` in W09 above passes over the `i`-dot area; preferred `i` matches the key; checked: image, decode, transcription

## Remaining gaps

- **Dark in-situ ink overwrite in W09 (`jrfsmf` / `jrfstnff` -> `please`)** (blocker: needs-physical-access). Cameron's contemporary clear outgoing draft in NARA RG 94 (`NAID 142988081`, frame `0437`, `objectId 142988518`) confirms the plaintext word is `please`. The clerk heavily overwrote the last two cipher letters on the original Western Union slip; although the blind reader's visual alternatives explicitly allow `m` and retraced `f` (`jrfsmf` = `please`), Gen. Augur's received copy at New Orleans (NARA RG 393, Department of the Gulf) would confirm the exact transmitted ciphertext string.
- **Six unattested alphabet letters (`d, e, h, k, l, o`)** (blocker: too-short). These six cipher letters do not appear in the 90-letter message; another telegram in the 1876 `A.G.O. cipher` (or a surviving Adjutant General's Office cipher sheet in NARA RG 94) would be needed to recover the remaining six pairs.

## Prior art

A contemporary clear outgoing draft survives in a separate archival collection: NARA Record Group 94, 1876 File No. 4788 (Sherman), `NAID 142988081`, frame `0437` (`objectId 142988518`, [NARA Catalog](https://catalog.archives.gov/id/142988081?objectPage=437)), dated `Dec 7 1876`, headed `A.G.O. cipher`, and endorsed `Sent in cipher at 4 pm`. Its clear text (per NARA Catalog `extractedText`, SHA-256 in `sources.tsv`) is: *"If Gen Hurlbut desires to communicate with me privately please use your cipher for this purpose address me direct / J D Cameron"*.

This archival draft was located on 30 December 2026 **after** our blind ciphertext-only key recovery and transcription of frame 0764 were completed on 29 December 2026, and was not used during the break (`conditions.prior_solution`: `exists: "in archive"`, `found: "after reading"`, `used: false`). Comparing the draft against our blind decryption confirms all 18 enciphered words 100.0% word-for-word, including `W09` (`please`) over the dark in-situ ink overwrite, with two minor clerical differences between the outgoing draft and the enciphered Western Union wire: the wire expands `Gen` to `General` (`Xfafisr`) and omits `privately` between `me` (`vf`) and `please` (`jrfsmf`).

No printed clear text or published decipherment was found in web searches for the cipher groups, `"Hurlbut desires to communicate with me"`, `"use your cipher for this purpose"`, `"Address me direct"`, and `"A.G.O. cipher"`, or in upstream targets (including `augur1874`, which uses an 1874 word-transposition route cipher rather than this monoalphabetic `A.G.O. cipher`). Not checked: House Executive Document No. 30, 44th Congress, 2nd Session (*Use of the Army in Certain of the Southern States*, 1877; borrow-only on Internet Archive as `useofarmyincerta0000unit`, HTTP 403 to scripts), and NARA RG 393 Department of the Gulf received telegrams.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 29 December 2026 (updated 30 December 2026 to record the NARA RG 94 clear outgoing draft located after the break), CC BY 4.0. No person has collated the transcription against the archival scan yet.

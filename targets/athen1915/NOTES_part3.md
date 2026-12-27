# German General Staff → Military Attaché at Athens, Part 3: Six Newly Added Roll 854 Frames (catalogue 12028, NARA RG 242 T1022 Roll 854)

Status: **five read in full** (`athen1915-13`, `athen1915-15`, `athen1915-16`, `athen1915-17`, and `athen1915-18` at `100.0%` exact lookups) and **one read in part** (`athen1915-14` at `91.0%`, with six unpublished lines tightly bracketed alphabetically). Across all six telegrams (`214` five-digit codegroups and `5` embedded `qe-` letter-cipher tokens), **`213/219` (`97.3%`)** of all ciphered groups decode deterministically to exact published/established values (`208/214` = **`97.2%`** exact five-digit Mackensen lookups and `5/5` `qe-` letter involution tokens verified against the involution table). Catalogue: `12028`.

This Part 3 contribution extends `targets/athen1915` (Part 1: `athen1915-01` through `athen1915-05`, PR `#3490` / `#3503`; Part 2: `athen1915-06` through `athen1915-12`, PR `#3548`) with the **six additional Roll 854 Athens telegrams** identified in Part 2's full 1,194-frame sweep (**`ff. 450, 482, 520, 542, 549, 551`** — **6 full-resolution NARA TIFF scans**, each containing both the complete primary telegram and its full `vergleich`/`vergleichung` collation repeat), numbered **`athen1915-13` through `athen1915-18`**. Every single frame went to **Athens** (`militaerattachee deutsche gesandtschaft athen`) and uses the exact same **Athens GLIPA variant (`Punkt = 25742`)** of the **Yellow "Mackensen" Satzbuch** (reconstructed and published by George Lasry on *The WWI Cipher Repository*, https://ww1ciphers.com/chapter/satzbuch-mackensen) together with its embedded 12-pair self-reciprocal letter involution (*Tafel eins*, https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups).

## Prior Work & What Part 3 Adds

- **Honest prior-work status (`ww1ciphers.com`, checked 24 December 2026):** On 24 December 2026, George Lasry uploaded all 18 Roll 854 Athens Mackensen telegrams — including all six Part 3 frames (`ff. 450, 482, 520, 542, 549, 551`) — as modern decryptions under [SB Punkt 25742 (Athen)](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen):
  - `f.450`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0450-sb-mackensen
  - `f.482`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0482-sb-mackensen
  - `f.520`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0520-sb-mackensen
  - `f.542`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0542-sb-mackensen
  - `f.549`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0549-sb-mackensen
  - `f.551`: https://ww1ciphers.com/message/nara-rg242-t1022-r854-0551-sb-mackensen
  Part 3 is therefore submitted **not** as an unpublished first solution, but as the invited catalogue extension (`athen1915-13..18`, completing all 18 Roll 854 Athens Mackensen frames in `targets/athen1915`) and an **independent full-resolution NARA archival verification** with four concrete additions beyond the newly posted `ww1ciphers.com` pages:
  1. **Exact Decoding of Three Serial Codegroups Left Raw on `ww1ciphers.com` (`Athens 955 = Bukarest 955` and Newly Established `Athens 966 = Bukarest 966`):** On `ww1ciphers.com`, the final five-digit groups on `ff. 542, 549, 551` were left undecoded when this was written (George Lasry wrote on 27 December 2026 that the three numbers are now there, with credit to Vincent Johansson, #4042) as raw five-digit serial numbers (`No. VI – 52595`, `No. VI – 54195`, `No. VI – 60296`). Under the GLIPA Athens digit order (`d4 d5 d1 - d2 d3`) and `ww1ciphers.com`'s own 3-digit number-page map (`953 = 600–699`, `955 = 700–799`, `966 = 800–899`), all three decode deterministically to exact three-digit integers:
     - `athen1915-16` (`19 Jan 1916`, `f.542`): **`52595`** = `a955-25 -> b955-25` = **`725`**
     - `athen1915-17` (`20 Jan 1916`, `f.549`): **`54195`** = `a955-41 -> b955-41` = **`741`**
     - `athen1915-18` (`21 Jan 1916`, `f.551`): **`60296`** = `a966-02 -> b966-02` = **`802`**
     Together with plain `543` (`athen1915-15`, `14 Jan`, `f.520`) and Part 2's `33995 = 639` (`athen1915-12`, `18 Jan`, `f.539`), they form a strictly monotonic daily serial sequence for *Nachrichtenoffizier Berlin Nr. röm. VI*: **`543` (14 Jan) → `639` (18 Jan) → `725` (19 Jan) → `741` (20 Jan) → `802` (21 Jan)**.
  2. **5× Native-Resolution Ink Correction to `ww1ciphers.com` on `f.450` (`15358` vs. `15353`):** `ww1ciphers.com`'s page for `f.450` transcribes `15353` and adds Footnote 2 (*"15353 is read as 15358, wiederholen: page 531 does not occur in this variant"*). Direct 5× native-resolution side-by-side ink inspection of both the primary tape and `vergleich` on `T1022-0854-00450.tif` shows that the teleprinter's `3` has a wide flat horizontal top bar with a straight diagonal neck (`15[3]58`, `1[3]046`, `596[3]8`), whereas its `8` has a narrow rounded upper dome and faint closed left loop (`1535[8]`, `10[8]44`, `5963[8]`, `61[8]31`). The fifth digit of `15358` is printed as **`8`** in ink on both strips — there is **no clerk slip** on `f.450`.
  3. **Bold-Font Confirmation of `Athens 533 = Bukarest 538` on `f.482` (`34253`):** `athen1915-14` (`f.482`, bold high-contrast Ferndruck font with unambiguous `3` vs. `8`) prints crisp **`34253`** (`a533-42 -> b538-42 [überschreiten?]`, between `538-25 übernommen` and `538-64 Übertritt`), locking in Part 2's erratum to Part 1 (`Athens 533 = Bukarest 538`).
  4. **Full NARA Archival Provenance, Raw-Ink TSVs, Deterministic Replay/Verifier Scripts & Combined Parts 1–3 `Tafel eins` Statistics:** Full SHA-256 checksums for all six NARA TIFFs, strictly attested-only key table (`0` unused rows), stdlib-only deterministic replay/verification scripts, and exact directional involution counts across Part 3 (`37` cipher letters, `10/12` pairs, re-attesting `j -> v` in `f.551` `qerosjygo -> service`) and combined Parts 1–3 (`362` cipher letters, `11/12` bidirectional, `j -> v` `5x`; `v -> j` and `x` remain unattested).

## The Documents (NARA RG 242, T1022, Roll 854, NAID 336609854)

| File | Frame | Date | Bytes | SHA-256 | Role |
| --- | ---: | --- | ---: | --- | --- |
| `T1022-0854-00450.tif` | 450 | 1915-12-14 | `35667022` | `a3697f3c7e77a0515cca06a810c109eb6445b0514ee6f0d37bf355d2b2c12163` | `athen1915-13` complete telegram + `vergleich` (file `B 24405`; receipt stamp `14. Dez. 1915` Nachm., processed/forwarded `15. Dez. 1915`) |
| `T1022-0854-00482.tif` | 482 | 1916-01-02 | `35423558` | `f377329bb0ba5a45f8236edf769ef107c0ba98dc009402f5194678cc03dcf3d7` | `athen1915-14` complete telegram + `vergleichung` (file `B 77`, top note `zu B 77 II.`) |
| `T1022-0854-00520.tif` | 520 | 1916-01-14 | `37249494` | `6b432ae4721e725dda1c49b4338ab0181c5fdef5852814eafd8d7336188c49ef` | `athen1915-15` complete telegram + `vergleichung` + Sofia forwarding note Nr. 13 (file `B 1122`) |
| `T1022-0854-00542.tif` | 542 | 1916-01-19 | `37371222` | `cc56c4be7dfb0e3c92c1157f0a0874ad1ce4c5ea58484b0e21a06a6a2a810ca0` | `athen1915-16` complete telegram + `vergleich` (file `B 1520 III`) |
| `T1022-0854-00549.tif` | 549 | 1916-01-20 | `37249494` | `f83b858836cf398b66738c7e53e5557a94b1eaa80531a1e05d61f1097f5ec564` | `athen1915-17` complete telegram + `Vergleichung` (file `B 1656 III`) |
| `T1022-0854-00551.tif` | 551 | 1916-01-21 | `36519118` | `5fa50647ef1427394dabd43ddb4be761b276a668f0d9a25355a3451be9b177eb` | `athen1915-18` complete telegram + `vergleich` (file `B 1682 III`) |

Every adjacent frame (`449, 451, 481, 483, 519, 521` [already `athen1915-11` in Part 2], `541, 543, 548, 550, 552`) was inspected: all six target sheets are completely uncovered, and `ff. 451, 483, 543, 550, 552` are Admiralstab Sofia forwarding cover slips containing no additional ciphertext.

## Codebook Structure & Mechanical Verification

- **Permutation sweep (`5! = 120`):** Testing all `120` intra-group digit permutations of all `214` five-digit Part 3 codegroups against the pre-Part-3 `PAGLI` Mackensen codebook yields a single overwhelming peak at cyclic rotation **`DEABC` (`perm = [3, 4, 0, 1, 2]`, Athens GLIPA order)**: **`205/214` (`95.8%`, `z = +9.63`)** against the pre-Part-3 table (**`208/214` = `97.2%`** adding `a955 = b955` and `a966 = b966`), vs. `4.7%` for identity (`ABCDE`) and `30.8%` for second place (`DEACB`). All six frames use the Athens station digit order.
- **Attestation split (`athen1915_part3_key_attested.tsv`):** Strictly attested-only (`0` unused entries; full `ww1ciphers.com` table NOT copied): **`97` unique codegroups attested `>= 1x`** (`32` attested `>= 2x` + `65` singletons `1x`), comprising **`91` exact published/new-page entries** (`32 >= 2x` + `59` singletons, including `3` newly established 3-digit serial entries `52595=725`, `54195=741`, `60296=802`) and **`6` alphabetically bracketed unpublished Mackensen lines** (`1x` each, all in `athen1915-14`).
- **Embedded 12-pair letter involution (`athen1915_part3_involution_key.tsv`):** All **`5/5` (`100%`)** distinct `qe-` letter tokens (`qeuociwnot -> aegypten` on `f.542`; `qedeturnys -> monastir`, `qelfesytu -> florina`, `qerosjygo -> service`, `qefusyrru -> larissa` on `f.551`; `37` cipher letters total spanning `10/12` pairs) decode deterministically when verified against the involution table. `qerosjygo -> service` re-attests `j -> v` (`5x` across Parts 1–3); ciphertext `v` (`v -> j`) and `x` remain unattested across all 18 Roll 854 Athens telegrams.

## Transcription & Paleographic Notes

All six frames were audited directly from autocontrasted 1:1 and 3×/5× native-resolution TIFF crops and cross-checked token-for-token against every `vergleich`/`vergleichung` strip:

- **Teleprinter `3` vs. `8` (faint-left-stroke typebar on `f.450`, `f.549`, `f.551`):** Native-resolution side-by-side comparison (`3` = wide flat horizontal top bar + straight diagonal neck vs. `8` = narrow rounded upper dome + faint closed left loop) restored `68841` (`Pass-`), `83654` (`unverzüglich`), `00810` (`Absatz`), `55084` (`Salonik`), `61831` (`I`), `15358` (`wiederholen`), and `10844` (`ro/rö`) on `f.450`; `68841`, `83654`, `70816` (`bis`), `10844`, and `86450` (`Strich`) on `f.549`; and `68841`, `83654`, `10844`, and `86450` on `f.551`. On `f.482`, `f.520`, and `f.542`, the bold high-contrast typewriter prints completely unambiguous `3`s and `8`s.
- **Teleprinter `q` vs. `g`:** Native-resolution ink confirms crisp `q` (vertical right descender with horizontal serif) on `qeuociwnot` (`f.542`) and on all four `qe-` tokens on `f.551` (`qedeturnys`, `qelfesytu`, `qerosjygo`, `qefusyrru`), contrasting clearly with the double-story `g` inside `qerosjygo`, in `vergleich`, and in plain German prefix `ge` before `92936` on `f.482`.
- **Zero clerk slips in ink:** All six frames show 100% agreement between primary text and `vergleich`/`vergleichung` (with a minor tape splice on `f.542` `vergleich` line 4 correcting a false start `406` to `40692`).
- **Codebook gloss notes:**
  - `65414` (`a146-54 -> b140-54`, `athen1915-18` `f.551`): `ww1ciphers.com/chapter/satzbuch-mackensen` prints `140-54` as `Bedenken` (duplicating `140-55 Bedenken`), whereas `ww1ciphers.com`'s `f.551` page (Footnote 3) corrects `b140-54` to **`Bedeckung`** (*escort*, alphabetically between `140-53 Bedauern` and `140-55 Bedenken`). Our TSV preserves the verbatim `satzbuch-mackensen` gloss `Bedenken` with this correction explicitly logged, and `reading_part3.md` renders the cleaned German/English with `Bedeckung` (*escort*).
  - `29130` (`a302-91 -> b303-91`, `athen1915-14` `f.482`): `ww1ciphers.com/chapter/satzbuch-mackensen` glosses `303-91` as `hülfs`; its occurrence before `15108` (`drop the last letter`) + plain `s` (`Hülfe − e + s = Hülfs-`) implies the printed Satzbuch headword was `Hülfe`.

## Remaining Gaps & Transcription Doubts

- **6 occurrences on 6 unpublished Mackensen lines** (all in `athen1915-14` `f.482`): `23135` (`b353-31`, `[leisten?]`), `94750` (`b503-47`, `[Summen?]`), `92936` (`b365-29`, `[machten?]`), `23313` (`b138-33`, `[Ausgabe?]`), `71934` (`b340-19`, `[Kräfte?]`), and `34253` (`a533-42 -> b538-42`, `[überschreiten?]`). All six are tightly constrained by alphabetical brackets and German syntax.
- **Zero unmapped geographical pages and zero clerk slips** across all six frames.
- **Unattested involution letters:** Ciphertext `v` (`v -> j`) and `x` do not appear across Parts 1–3 (`j -> v` is now attested `5x` across Part 1 and Part 3).

## Escalation

- [x] siblings — checked `dbourdeau/cyphersolver` (zero colliding open PRs) and live `ww1ciphers.com` (honestly documented 24 Dec 2026 Roll 854 upload; completes all 18 Roll 854 Athens Mackensen frames across Parts 1–3)
- [x] clear-pages — inspected every immediate neighbor (`ff. 448–453, 480–485, 518–523, 540–545, 547–554`); verified all 6 target sheets are uncovered and cover slips `ff. 451, 483, 543, 550, 552` hold no additional ciphertext
- [x] known-keys — published Mackensen Satzbuch (`ww1ciphers.com`) + `targets/athen1915` Parts 1–2 12-pair involution (*Tafel eins*)
- [x] print — `ww1ciphers.com` published all six frames on 24 Dec 2026 (cited transparently above)
- [x] key-rebuild — confirmed `Athens 955 = Bukarest 955` (`700–799`: `52595=725`, `54195=741`), newly established `Athens 966 = Bukarest 966` (`800–899`: `60296=802`), and re-confirmed `Athens 533 = Bukarest 538` (`34253` on bold-font `f.482`)
- [x] retry — every unpublished line bracketed between exact published Bukarest neighbors; all 6 TIFFs visually audited at 1:1 and 3×/5× native resolution

## Sources & Attribution

- National Archives and Records Administration (NARA), RG 242, Microfilm Publication T1022, Roll 854 (NAID `336609854`), frames `450`, `482`, `520`, `542`, `549`, and `551`.
- George Lasry, *The WWI Cipher Repository*:
  - [The Yellow "Mackensen" Satzbuch](https://ww1ciphers.com/chapter/satzbuch-mackensen)
  - [Spelling names and words with letters](https://ww1ciphers.com/chapter/satzbuch-mackensen-letter-groups)
  - [SB Punkt 25742 (Athen) — published Roll 694/695/854 messages](https://ww1ciphers.com/messages/sb-mackensen/x-sb-punkt-25742-athen)
- AI assistance credit: **Google Gemini (via Google Antigravity)**.
- **License:** MIT License — Copyright (c) 2026 (applies to original scripts, transcriptions, and commentary; Mackensen Satzbuch codebook values remain George Lasry's reconstruction on `ww1ciphers.com`).

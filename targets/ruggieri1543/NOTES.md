# ruggieri1543: Bonifacio Ruggieri and Alfonso Rossetto to Ercole II d'Este, Duke of Ferrara, Rome, 17 Feb 1543 (Uppsala University Library, Waller Ms it-01133; catalogue 2524)

Status: partial (`read in part` in `profile.json`, `153/184 = 0.832` cipher words verified against the independent Cinquecento corpus lexicon; `154/184 = 0.837` on the second pass). Contributed by `impossiblebearclaw` working with `Google Gemini`: the compositional Este chancery syllabary was recovered from cipher lines 1-7 alone (`321` symbols), frozen with a FreeTSA RFC 3161 timestamp prior to slicing or transcribing held-out lines 8-13 (`236` symbols), and validated in one shot via `tools/holdout/measure.py` (`score = 0.5211` vs best control `0.1580`, `z = 21.37`, `0 / 9,999` shuffled keys) and `docs/_validate.py` (`it-cinquecento` order 4: `-1.990` per letter, `z = 10.8` vs random keys, `z = 28.2` vs shuffled-ciphertext refits, `verdict: pass`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Provenance tags: `[measured]` = counted or hashed mechanically from files in this folder; `[derived]` = computed from them; `[sourced]` = taken from a named archival or printed source; `[unverified]` = contextual interpretation not checked by a human paleographer.

## Archival source and catalogue correction

Uppsala University Library (`Uppsala universitetsbibliotek`), `Waller Ms it-01133`, Alvin `alvin-record:192068` (Public Domain Mark 1.0 / CC0; master uncompressed TIFFs logged with dimensions, timestamps, and SHA-256 digests in `frames.tsv`; **zero images are included in this folder**) `[sourced]`. Dispatch from Rome dated `1543 / A di xvij Febraro` at the head of `f. 1r` and `Di Roma il dj p[redet]to M D xxxx iij` on `f. 1v`, addressed on `f. 2v` to `el S[igno]r Duca di Ferrara` (Ercole II d'Este) and co-signed on `f. 1v` by `Bonifacio rugg[ie]ri` and `Alfo[n]so Rossetto` `[sourced]`. Comparison with adjacent `Waller Ms it-01132` (`alvin-record:192066`, Bologna, 18 May 1542, Trotto and Rossetto to Ercole II, 100% clear Italian) shows that the body and cipher of `it-01133` are penned in Alfonso Rossetto's hand `[derived]`.

| folio | contents on master TIFF (`2714 x 3671` / `2714 x 3686` px) |
|---|---|
| `f. 1r` | chancery date header, salutation, 17 clear Italian lines, **9 full cipher lines** (`f1r_CL01..f1r_CL09`) |
| `f. 1v` | **3 full + 1 three-quarter cipher lines** (`f1v_CL01..f1v_CL04`, ending at `x = 2010` before clear `basiamo le`), clear closing, date, and autograph signatures |
| `f. 2r` | unphotographed inner blank page of the bifolium |
| `f. 2v` | outer address panel and red paper-covered ducal seal trace |

Catalogue correction `[measured]`: Catalogue 2524 estimated `~14 cipher lines (10 on f. 1r, 4 on f. 1v)` from `1000`-px previews; native `2714 x 3671` TIFF inspection shows **9 cipher lines on `f. 1r` and 4 on `f. 1v` = 13 cipher lines total**, containing `557` cipher symbols across `73` distinct composite types (`python docs/_check_profile.py --measure transcription_v1.txt --drop-first`) yielding `900` plaintext letters (`unedited_decode.txt`).

## Cipher system (`key.tsv` and `SIGN-MAP.tsv`)

The cipher is a **compositional Este chancery syllabary** (`73` observed composite symbols built from `20` letter-like base shapes plus superscript/stem vowel modifiers), belonging to the same Ferrarese architectural family as `ercole1547` (catalogue 2160) and `ariosto1559` (catalogue 2159) while employing its own distinct table `[derived]`:

- **Standalone bare vowel signs (never carry vowel marks):** `b = a` (`20x`), `f = e` (`20x`), `g = i` (`6x`), `p = o` (`16x`), and `z = u` (`4x` bare on `f. 1v`: `cauti`, `piu`, `giusta`, `giudi-`).
- **Five standard superscript vowel modifiers (bijective across consonant bases):**
  - `_bar` (horizontal overbar) = **`a`** (`da, ca, fa, ha, la, pa, qua, sa, ta, ua`)
  - `_gr` (grave-slanted stroke) = **`e`** (`be, de, ge, he, le, pe, que, se, te, ue`)
  - `_ac` (acute-slanted stroke) = **`i`** (`ci, di, fi, gi, li, pi, qui, si, ti, ui`)
  - `_up` (near-vertical upright tick) = **`o`** (`bo, do, fo, go, ho, lo, po, ro, so, to, uo`)
  - `_arch` (curved cup/arch above) = **`u`** (`cu, fu, nu, su, tu`)
- **Stem-cross and side-tick vowel allographs:** `_x` (cross through stem) = **`e`** on `d_x = ce`, `S_x = me`, `t_x = ne`, `q_x = re` (`27x`); `_tk` (upper-right side tick) = **`o`** on `l_tk = no` (`13x`) and `S_tk = mo` (`10x`); `_2up` (paired ticks) = **`o`** on `d_2up = co` (`12x`); `_dot` on `n_dot` (`1x` in `al mancho`) leaves `l` unchanged.
- **Consonant and `qu` bases (`16` shapes, including positional/graphic homophones for `d, n, r`):** `a = b`, `d = c`, `c = d` (and looped `e = d` in `edificati, secundo`), `r = f` (minim + detached right shoulder dot), `i = g`, `m = h` (`d + m_gr = che` `13x`), `n = l`, `S = m` (plus crossed `F = ma` `8x`, also used polyphonically twice for `mi` in `fulmanrci` and `camano`), `l = n` / word-initial `L = n` / cross `t = n`, `o = p`, `v = qu` (one-stroke `v`-curve), `q = r` / `j_up = ro`, `x = s`, `y = t`, and `z = u/v`.
- **Doubled consonants:** written as bare consonant base + vowel-marked same base (`n + n_gr = lle`, `y + y_up = tto`, `x + x_up = sso`, `l + l_tk = nno`, `i + i_ac = ggi`).
- **Monogrammatic title code (`2x`):** `g + z_bar` drawn under one continuous wide chancery overbar (`f1r_CL04` end and `f1v_CL01` mid) stands for **`Vostra Eccellentia`**, proven by feminine singular agreement in `che [g z_bar] ui fosse stata astretta`; under compositional `key.tsv` it outputs `iua` and is counted conservatively as `2` holes.

## Cryptanalytic method and pre-registered validation

1. **Strict pre-slicing quarantine (`2026-12-05T20:23:42Z`):** Before any cipher strip was cropped or transcribed, the 13 cipher lines were partitioned strictly by position into **Training** (`f1r_CL01..07`, `7` lines, `321` symbols) and **Quarantined Holdout** (`f1r_CL08..09` + `f1v_CL01..04`, `6` lines, `236` symbols = `42.4%` of the ciphertext).
2. **Synthetic control gates & Training-only break:** Every solver was gated first on matched-length (`N = 325`) Cinquecento synthetic controls (`97.20%`, `90.29%`, and `100.00%` cold-blind recovery). On Training (`f1r_CL01..07`), compositional annealing discovered the 5-vowel modifier bijection; an unconstrained `CV` experiment that overfit bare signs was rejected by audit, and enforcing the Este chancery constraint (`bare <= 1` letter + 5-vowel bijection) unlocked continuous prose across all 7 Training lines. Note on inputs: clear framing phrases (`quelle pallificate`, `Monsignor di Crescentio`, `Sua Santita`) appear on `f. 1r` above the cipher and recur inside the cipher, so `cleartext context` is declared alongside `images` in `profile.json`.
3. **Pre-Holdout FreeTSA RFC 3161 stamp (`PRE_HOLDOUT_SHA256SUMS.txt.tsr`):** Before slicing or viewing any Holdout line, the Training-derived key (including compositional predictions for unseen base+vowel combinations) and unmodified Stage-03 Cinquecento lexicon were hashed and timestamped by FreeTSA at **`2026-12-06T06:29:55Z`** (`SHA-256` imprint `49416c6e03c2d44655f18cde3aa2692c1393627012d49a0ded8141c650693c2f`) `[measured]`.
4. **Blind two-pass Holdout transcription & official `tools/holdout` run (`verification/`):** Two independent key-blind visual passes on 3x Holdout strips achieved `207 / 236 = 87.71%` raw agreement (`29` diffs arbitrated on 4x crops without consulting `key.tsv`). `MANIFEST_v1.sha256` (`139596c2c00058ae7a3ed474cf2309ee1d38a01e6782a27c24fc1efd31880af2`) was stamped by FreeTSA at **`2026-12-06T06:58:30Z`** (`MANIFEST_v1.sha256.tsr`), committed prior to measurement, and tested once by `tools/holdout/measure.py` (`9,999` shuffled-key controls, `RESULT_v1.json`) `[measured]`:
   - **Holdout `lex` score (`min_word=5, min_groups=3`):** **`0.5211`** vs `9,999` shuffled controls `best = 0.1580`, `mean = 0.0345`, `sd = 0.0228`, **`z = 21.37`**, **`0 / 9,999` controls at or above real (`p_empirical = 0.0001`)**, **`verdict = VALIDATED`** (`tools/holdout/check.py` -> `result: valid`).
   - All `6` Holdout-only composite signs predicted compositionally before Holdout slicing (`a=b`, `c_ac=di`, `i_gr=ge`, `i_up=go`, `z=u`, `z_ac=ui`) decoded directly into grammatical Italian words (`sarebbe`, `giudi-`, `astrengere`, `negotio`, `cauti/piu/giusta`, `uolerui/ui`).
5. **Official `docs/_validate.py` (`it-cinquecento`, order 4, `validation.tsv`) `[measured]`:**
   - `557` tokens (`0` unread), `73` types (`7.63` tokens/type), `900` letters, `polyphony = 0.0`: reading **`-1.990`** per letter; `200` random keys mean `-3.476` (`sd = 0.138`, `max = -3.205`, **`z = 10.8`**); `6` shuffled-ciphertext annealed refits mean `-2.520` (`sd = 0.019`, `max = -2.501`, **`z = 28.2`**); annealer power on real text `-2.421`; **`verdict: pass`** (negative control `--control` -> `underdetermined`, `z = -0.2`).

## Word-level extent (`word_audit.tsv` and second pass `v2`)

Audited mechanically by `verify_2524.py` across `100%` of the `557` tokens (`184` cipher words, cross-line wraps joined, zero 1-letter fragments outside genuine standalone `{a, e}`):
- **First pass of record (`transcription_v1.txt` + `key.tsv`):** **`153 / 184 = 0.832`** (`31` holes: `6` garbled/polyphonic stretches `fulmanrci, ceodano, camano, lma, giudicaessaemente, suererssaemente`, `2` `{Vostra Eccellentia}` monogrammatic codes, `11` one-letter concord or enciphering slips including lexicon-present `alcun, signore, pia, sa, secure` conservatively demoted to holes plus `suspitirne`, and `12` transparent Ferrarese chancery spellings `scotati, stemo, manchamo, serea, recheste, screuessimo, setisfano, screuessamo, astrengere, persuademo, reggione, tretando` kept in the hole column so `audit_lexicon_cinquecento.txt` contains zero hand-added words) `[measured]`. Counting those `12` regular Ferrarese forms gives `165 / 184 = 0.897` `[derived]`, still below `0.95`.
- **Second pass (`transcription_v2.txt`, `decode_v2.txt`, `v1_to_v2_diff.tsv`; not the figure of record):** Re-checking all `16` hole spans at `4x` resolution confirmed `15` as written on the parchment and identified `1` transcription error at `f1v_CL03` seq 22 (`q -> p`, matching independent blind Pass-2's reading `p`), turning `suspitirne` into `suspitione` (`154 / 184 = 0.837`) `[measured]`.

## Transcription doubts

- `f1v_CL03` seq 22 (`x = 1915`, `suspitirne` in `v1` vs `suspitione` in `v2`) - read: `q` (`r`) in first-pass `transcription_v1.txt`, corrected to `p` (`o`) in `transcription_v2.txt` after 4x native TIFF inspection confirmed the closed right lobe of `p` matching blind Pass-2; checked: image, decode, transcription (`v1_to_v2_diff.tsv`).
- `f1r_CL04` seq 47-48 and `f1v_CL01` seq 12-13 (`g + z_bar` under single wide overbar) - read: `g z_bar` (`[?iua]`, monogrammatic chancery code for *Vostra Eccellentia*); checked: image, decode, transcription.
- `f1r_CL03` seq 12-15 (`d_x p c_bar l_tk`) - read: `d_x p c_bar l_tk` (`[?ceodano]`, clear ink strokes on 4x TIFF, unresolved verb slip); checked: image, decode, transcription.
- `f1v_CL01` seq 33-34 (`n F`) and seq 39-40 (`o_ac b`) - read: `n F` (`[?lma]`) and `o_ac b` (`[?pia]`, scribal `b` for `z` at right gutter edge where sense wants *piu cauti*); checked: image, decode, transcription.
- `f1v_CL03` seq 31-33 to `f1v_CL04` seq 1-26 (`giudi|caessaemente ... suererssaemente`) - read: `i_ac z c_ac | d_bar f x x_bar f S_x l y_gr ... x_arch f q_x q x x_bar f S_x l y_gr` (clear signs on 4x TIFF separated from brown recto show-through, leaving two closing `-mente` formations garbled under the 1-to-1 key); checked: image, decode, transcription.
- `f1v_CL04` seq 2, 4, 5, 16, 18, 22, 23 (seven signs of the held-out line, 26 signs) - read: `f x_bar f x_bar f x_bar f`, as in `transcription_v1.txt` and `transcription_v2.txt` (decode `caessaementetretandolacosasuererssaemente`); checked: image, decode, transcription (the 4x TIFF check of v1 and v2). A third reader, an AI (minimumnz, Gemini 4 Neon, 2x on the native TIFFs, 15 Dec 2026, issue 2427), reads the curved hooked lower bowl `F` (`ma`) at seq 2, 5, 18, 23 and an acute stroke `x_ac` (`si`) at seq 4, 16, 22, which would decode the line as `camassimamentetretandolacosisumarerssimamente` (ca massimamente tretandola cosi sumarerssimamente); `F` = `ma` and `x_ac` = `si` are both anchored elsewhere in `key.tsv` (reproduced here by applying the seven swaps to `transcription_v2.txt` with `key.tsv`). Not adopted: one reader against two passes and a 4x adjudication, and the Alvin TIFF was not opened for this check; the frozen v1/v2 files, the hole count and the 153/184 share are unchanged. If a look at the master TIFF (f. 1v, 4th cipher line) confirms the seven signs, the correction goes in as a `v3` diff (rows V3_01-V3_07), not over v1 or v2, and the closing clause is recounted (at most two or three words).

## Remaining gaps

- Closing stretch on `f. 1v` lines 3-4 (`[?giudicaessaemente]`, `[?tretando]`, `[?suererssaemente]`) - blocker: no-key-material; signs are legible at 4x on the master TIFF (`H16`) and free of recto bleed, indicating rapid enciphering slips or unrecovered special values before the `-mente` endings.
- Short groups `[?ceodano]` (`L03`) and `[?lma]` (`L10`) - blocker: no-key-material; single occurrences verified on 4x crops (`H05`, `H13`), insufficient repetitions to separate scribal error from a rare abbreviation.
- Polyphonic crossed `F` (`ma` `6x` vs `mi` `2x` in `[?fulmanrci]` `L02` and `[?camano]` `L08`) - blocker: no-key-material; kept single-valued (`ma`) in deterministic `key.tsv`.
- Monogrammatic title code `g + z_bar` under wide overbar (`[?iua]`, `2x`: `L04`, `L10`, sense *Vostra Eccellentia*) - blocker: open-codes; two occurrences, counted conservatively as holes under compositional `key.tsv`.
- One-letter enciphering or grammatical-concord slips (`[?alcun]`, `[?entenere]`, `[?signore]`, `[?incoparci]`, `[?fanre]`, `[?reggionre]`, `[?dacano]`, `[?pia]`, `[?sa]`, `[?secure]`, plus `v1` `[?suspitirne]`) - blocker: no-key-material; verified on 4x crops (`H01-H15`) and left unemended.
- Ferrarese chancery spellings outside the Tuscan/Roman corpus lexicon (`[?scotati]`, `[?stemo]`, `[?manchamo]`, `[?serea]`, `[?recheste]`, `[?screuessimo]`, `[?screuessamo]`, `[?setisfano]`, `[?astrengere]`, `[?persuademo]`, `[?reggione]`) - blocker: no-key-material; transparent regional morphology kept in the hole count to preserve strict corpus-only lexicon independence.
- Archivio di Stato di Modena, Cancelleria ducale, Ambasciatori Roma and Cifrario buste (1543) - blocker: needs-physical-access; original legation key sheet or register decipherment not digitized online.

## Escalation

- [x] siblings: `Waller Ms it-01132` (`alvin-record:192066`, 18 May 1542, Rossetto and Trotto to Ercole II) downloaded and inspected in full (100% clear Italian, handwriting and orthographic witness, no cipher); all three master TIFFs of `it-01133` inspected
- [x] clear-pages: all 18 clear lines on `f. 1r`, closing/signatures on `f. 1v`, and address leaf `f. 2v` transcribed (`reading.md`); they frame the cipher dispatch rather than deciphering it
- [x] known-keys: compared Este chancery cipher targets `ercole1547`, `ariosto1559`, `ercole1559`, `alfonso1576`, `francescoeste1546`, `gonzaga1542`, and `rossi1537`, plus published papal/Este literature (Meister 1902/1906, Pasini 1889): none shares this table
- [x] print: searched Alvin OAI-PMH metadata, DECODE public records, Cyphersolver catalogue and GitHub Issues/PRs, and Cinquecento diplomatic collections; ASMo physical buste require on-site access
- [x] key-rebuild: all `73` observed composite symbols valued through the compositional `20`-base x `5`-vowel grid (`polyphony = 0.0` in `validation.tsv`), including `6` Holdout-only signs predicted prior to Holdout slicing
- [x] retry: all `16` residual hole spans re-inspected at `4x` native TIFF resolution (`v1_to_v2_diff.tsv`, `transcription_v2.txt`, `decode_v2.txt`), resolving `suspitirne -> suspitione` while keeping `v1` as the figure of record

## Independent check (issue 2427, 15 Dec 2026)

minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made blind transcriptions and decodes of f1r_CL01-03 and f1v_CL01-04 from the Alvin master TIFFs. The key is confirmed and the other lines agree after a re-check; the one catch of `suspitirne` against `suspitione` (f1v_CL03 seq 22) is already V2_01 in `v1_to_v2_diff.tsv`. The seven glyphs of f1v_CL04 are held as a third reader's alternative in "Transcription doubts" above, not applied. The same issue reported that `SHA256SUMS.txt` was stale: reproduced on main (`verify_2524.py` stopped on `profile.json`; `sha256sum -c` also failed on `reading.md`; both were edited on 6 Dec 2026 in commit b7653af59b5 without refreshing the sums). The lines for `profile.json`, `reading.md` and `NOTES.md` are regenerated in this change (NOTES.md because it is edited here), and `verify_2524.py` passes again. `PRE_HOLDOUT_SHA256SUMS.txt` and the `verification/` manifests are the time-stamped freezes and are not touched. No person checked the scans.

## Files

- `key.tsv`, `SIGN-MAP.tsv`: `73`-row observed symbol table and paleographic evidence (`1-for-1` match).
- `transcription_v1.txt`, `unedited_decode.txt`: frozen first-pass cipher transcription (`557` tokens across `13` lines) and verbatim decode (`900` letters).
- `v1_to_v2_diff.tsv`, `transcription_v2.txt`, `decode_v2.txt`: second-pass `4x` image check (`1` sign change on `f1v_CL03` seq 22).
- `word_audit.tsv`, `audit_lexicon_cinquecento.txt`: `184`-word mechanical audit (`100%` token coverage) and corpus-derived Cinquecento lexicon.
- `reading.md`, `reading_cipher_it.md`, `translation.md`: full diplomatic edition (clear framing + cipher reading + English translation + Feb 1543 historical notes).
- `validation.tsv`, `profile.json`: `docs/_validate.py` alignment (`pass`, `z = 28.2`) and `docs/_check_profile.py`-validated target profile.
- `PRE_HOLDOUT_SHA256SUMS.txt`, `PRE_HOLDOUT_SHA256SUMS.txt.tsr`: FreeTSA RFC 3161 pre-holdout key freeze (`2026-12-06T06:29:55Z`).
- `verification/`: official `tools/holdout` v1 protocol, manifest, FreeTSA `.tsr` (`06:58:30Z`), frozen inputs, and one-shot `RESULT_v1.json` (`VALIDATED`, `z = 21.37`).
- `frames.tsv`, `WORKLOG.md`, `verify_2524.py`, `SHA256SUMS.txt`: archival frame manifest, chronological lab log, zero-dependency Python 3 stdlib verifier, and SHA-256 checksums.

## Limits

- Contributed by `impossiblebearclaw` working with `Google Gemini`; all image cropping, blind two-pass transcription, simulated annealing, statistical testing, reading, and translation were performed by model sessions, and **no human re-checked the manuscript scans sign-by-sign**.
- No `reading_review` is signed in `profile.json` by the contributor; maintainers record `reading_review` at integration.
- The `4x` second-pass image check (`transcription_v2.txt`) was performed after viewing the first-pass decode, so `transcription_v1.txt` (`153/184 = 0.832`) remains the sole official figure of record.

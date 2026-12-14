# Catalogue #2565 (`pentz1630`): Christian von Pentz to King Christian IV (14/24 February, undated)

Status: in progress

## Archival Source, Prior Art & Cleartext Vetting

- **Repository:** Rigsarkivet (Copenhagen), Tyske Kancelli, Indenrigske Afdeling, A IV. Indkomne breve, 89: *Relationer fra guvernoer i Glueckstadt Christian Pentz 1629-37, 1639-45* (`SHLK A IV 89`), Arkivalieronline unit `274999`.
- **Frames acquired and vetted (`52788768`-`52788774`, logged in `frames.tsv`):** `52788768` (end card of unit `A IV 88`), `52788769` (title card of unit `274999`), `52788770` (image 2: cipher recto, 22 lines, right half of spread; bottom-left later archival provenance stamp `(D.K.K. Fasc. 89) / Ny kgl. Saml. Fol. 616c.`), `52788771` (image 3: cipher verso, 21 lines with inline clear German phrases, closing date `{14/24 Febru:}`, pseudonym `{Liander}`, and bottom-right later clerk docket `p2_D01: {Grev Pentz}`), `52788772` (image 4: folded address and seal leaf to Christian IV), `52788773`-`52788774` (separate plain-language German letter marked `(udat.)` at bottom-left of `52788773`).
- **Prior-art record (`used: false`):** Catalogue `#2565` records an earlier partial trial with Pentz's 1636 table (`36.8%` of word units) and a failed preregistered verso test in Issue `#540` (Brice Dudout, 13 Nov 2026), with no reading on record. Neither was used; the key here was recovered independently from ciphertext-only (`inputs: ["images"]`, `attack: "ciphertext-only"`, `prior_solution.used: false`).
- **Cleartext vetting verdict:** Zero contemporary Danish Royal Chancery clerk decipherment and zero filed key table exist in the margins, interlinear spaces, or adjacent frames `52788768`-`52788774` (`plaintext.location: ["none"]`).

## Cipher Mechanism & Key Structure

The key was recovered from ciphertext-only on the Training partition (`p1_L01`-`p1_L22` and `p2_L01`-`p2_L07`, 391 numeric tokens) prior to unmasking the quarantined Holdout partition (`p2_L08`-`p2_L21`, 151 numeric tokens):

- **Split-order 2-digit substitution (`14`-`37`, 23 entries):**
  - Descending block (`37` down to `29`): `37=a, 36=b, 35=c, 34=d, 33=e, 32=f, 31=g, 30=h, 29=i` (`i/j` merged).
  - Ascending block (`14` up to `26`): `14=k, 15=l, 16=m, 17=n, 18=o, 19=p, 20=q, 21=r, 22=s, 23=t, 24=u, 25=w, 26=z` (`u/v` merged; `x/y` omitted).
  - **Genuine homophone `28 = o`:** High-magnification inspection of every `v1=28` token on `52788770`/`52788771` confirms Pentz unmistakably writes a curved-base `2` in `28` directly adjacent to straight-tick `14` (`p1_L09 #4`) and curved `24`/`23` (`p2_L05 #12`, `p2_L06 #4`). Only 2 `v1=28` tokens were bleed-through misreads (`p1_L09 #2 -> 21`, `p1_L11 #9 -> 25`, logged in `post_holdout_revisions.tsv`); genuine `28 = o` is attested across both recto and verso (`andwort`, `bekomen`, `uon`, `holtz`, `prouiant`, `soldado`, `diuoto`).
- **Confirmed barred 3-digit salutation-padding nulls (`non-valeurs`, 9 distinct types, 10 tokens):** `182, 190, 232, 240, 260 (x2), 270, 280, 730, 767` occur exclusively in lines `p1_L02`, `p1_L04`, and `p1_L05` (most with horizontal bars). Omitting them restores a grammatically complete German opening clause (*Allergnaedigster Herr, ich hab vier Brief an Euer Maist. geschrieben, aber nun keine Antwort bekommen*); repeated `260` occupies two syntactically incompatible slots (`uier [260 280]s brief` and `gsriben [260 232 190 767]`), ruling out lexical nomenclator codes and confirming salutation-padding nulls (`-` in `key.tsv`).

## Historical Context & Dating Analysis

The repository target slug `pentz1630` follows the Rigsarkivet catalogue filing (`c. Feb 1630`), because the leaf carries only `14/24 Febru:` without a year and sits beside an explicitly `(udat.)` plain-language letter (`52788773`-`52788774`) at the head of packet `SHLK A IV 89` (`1629-37, 1639-45`). However, internal historical evidence in the deciphered text strongly points to **14/24 February 1644** during the Torstenson War (Swedish occupation of Holstein, December 1643 to 1644):

- Overland communications between Glueckstadt and Copenhagen were severed by Swedish forces, explaining why Pentz had written four letters to Christian IV with no reply (`hab uier brief an euer maist gsriben, aber nu keine andwort bekomen`).
- Pentz reports receiving 3,000 [thaler] via Hamburg (`uon hamburg ist mir drei dausent an her komen`) and urgently requests an Admiral and sea-borne supplies from Norway: timber (`holtz aus norwegen mher`), provisions (`prouiant`), artillery constables (`conestables`), and fireworkers (`feurwerker`) for the fortress (`der uestung`).
- He mentions *Generalkriegskommissar* Cai von Ahlefeldt (`kei uon alfeld[t]`) awaiting the General's order (`mus emt komen lasen`), longs for Your Majesty's autograph letter (`ich uorlange uon ... emt handtbrif, nac[h] dero intention mich ... gubrnirn`), reports a nearby position (`...berg`) strengthening itself (`sterket sich sehr`), refers to a *Generalmajor*, and signs with his pseudonym `Liander` (with later clerk docket `Grev Pentz`, reflecting his imperial count title).

## Marked-Word & Bracketed-Token Apparatus (`97 exact + 3 marked + 10 unread = 110 cipher words`)

In `profile.json`, `outcome.texts[0].cipher_words = 110` and `outcome.texts[0].holes = 13` (`10` unread `[..]` words + `3` marked words = `13`, matching `cipher_words - exact = 110 - 97 = 13` and `fraction_read = 97/110 = 0.8818`). Exactly four tokens in `reading.md` carry square-bracket editorial markup:

1. `⟦[z]ufur⟧` (`p1_L20 #7`, mechanical `29=i` -> `[z]`): 1 marked word / 1 marked unit.
2. `⟦alfeld[t]⟧` (`p2_L01 #13-14`, mechanical `15 23` = `lt` scribal dittography): `docs/_replay.py` matches final `23=t` as exact and classifies the omitted extra `15=l` immediately before `[t]` as a marked deletion unit (`delm`). Consequently `docs/_replay.py` counts `alfeld[t]` as an `exact` reading word with `1` marked unit, which is why the replay summary reports **`3` marked words** and **`4` marked units**.
3. `⟦nac[h]⟧` (`p2_L07 #8`, mechanical `33=e` -> `[h]`): 1 marked word / 1 marked unit (`p2_L07 #6` is confirmed `37=a`; `#8` remains `33` faithful to double-loop `3` in ink).
4. `⟦[c]riado⟧` (`p2_L20 #2`, mechanical `34=d` -> `[c]`): 1 marked word / 1 marked unit.

Note also on `p2_L14` (`52788771`): two faint marginal digits `15` sit outside the left text column before `{thun,}`; because `{zu}` at the end of `p2_L13` connects directly to `{thun,}`, `15` is treated as marginal rather than inline.

## Bleed-Through Subtraction, Positive Controls & Verification

- **Dual-side geometric bleed-through subtraction & 40 ink-verified revisions (`post_holdout_revisions.tsv`):** Piecewise 8x3 FFT registration of mirrored `52788771` onto `52788770` (and vice versa) raised bleed-through NCC from `0.0306` to `0.2715` (recto) and `0.0388` to `0.2664` (verso). All 40 post-holdout revisions (leaving `transcription_v1.txt` and `verification/` untouched) are documented line-by-line in bundled `post_holdout_revisions.tsv`.
- **Reproducible matched `de-1640s` positive controls (`reproduce_controls.py`):** Run from `targets/pentz1630/` via `python reproduce_controls.py --quick` (<15s) or `python reproduce_controls.py --full` (<90s; writes nothing to disk by default; `lang/lm.py` builds `de-1640s` automatically on first load, or prebuild from repo root with `python lang/lm.py de-1640s`). Fresh `--full` run with identical SA restarts and steps across controls and real Training:
  - `reproduce_controls.py (full, restarts=16, steps=3500, L=391): mono (10/10)=100.00%, homophonic+1 (10/10)=99.54%, overall (20/20)=99.77% | real Training (381 mapped tokens, 21 types)=85.30% vs key_v1 (o5.ns=-3.698) in 28.2s`
- **Frozen Layer-1 & Layer-2 DigiCert RFC 3161 blind Holdout (`verification/RESULT_v1.json`, untouched):** On quarantined `p2_L08`-`p2_L21` (151 groups, 9,999 shuffled controls, `seed=2565`, `metric=lex`), frozen `protocol/key_v1.tsv` scored `0.5099` vs controls best `0.3444`, mean `0.1004`, **`z = 7.51`, `p_empirical = 0.0001` (`0/9999` controls at or above), verdict `VALIDATED`**.
- **Canonical `replay.tsv` format note:** `docs/_replay.py --write` by design writes only non-exact words (`st != 'exact'`, here 13 rows covering 3 marked + 10 unread words out of 110 total) to `replay.tsv`.

### Verbatim Checker Outputs

`docs/_replay.py pentz1630 --check`:
```text
pentz1630: key replay (words of the reading in the cipher passages)
  words   110: exact 97 (88.2%); with i/y 88.2%; with declared polyphony 88.2%; marked 3; unmarked 0 (0.0%), of them dropped 0; unread 10; open codes 0; added by the reading 0
  units   542: exact 489 (90.2%); with i/y 90.2%; with declared polyphony 90.2%; marked 4; unmarked 0 (0.0%), of them dropped 0; unread 49; open codes 0; added by the reading 0
  signs read with more than one value: 3 (most on one sign: 2); counting only values read 3+ times: 0 signs, most 1
  result: reproduces (every difference marked)
```

`docs/_check_reading.py pentz1630`:
```text
marginal       0.733  11/15 sentences  holes 0.058  de unspaced  tr=y  decryption.txt  [read in part]
marginal       0.562  9/16 sentences  holes 0.25  de reading  tr=y  reading.md  [read in part]
target: clean share 0.733, worst rigsarkivet-shlk-a-iv-89-u274999-i2-i3 0.733, shapes {'unspaced': 1}, translated 1/1
```

`docs/_validate.py` (V1 isolated baseline from `transcription_v1.txt` + `protocol/key_v1.tsv`, V2 clean, and `--control`):
```text
_tmp_pentz1630_v1: 532 read tokens (10 unread), 21 types, 25.33 tokens/type, 520 letters, model de-1640s
  reading (key K)          -3.137   claimed per occurrence -3.137, polyphony 0.0
  random keys              -6.335   sd 0.475  max -5.063  z 6.7  p 0.005  (n=200)
  shuffled refit           -4.309   sd 0.054  max -4.262  z 21.7  p 0.1429  (n=6)
  annealer power           -3.137   (real text, random start)
  verdict: pass

pentz1630: 542 read tokens (0 unread), 31 types, 17.48 tokens/type, 529 letters, model de-1640s
  reading (key K)          -2.746   claimed per occurrence -2.746, polyphony 0.0
  random keys              -6.459   sd 0.532  max -5.248  z 7.0  p 0.005  (n=200)
  shuffled refit           -4.204   sd 0.054  max -4.132  z 26.9  p 0.1429  (n=6)
  annealer power           -2.744   (real text, random start)
  verdict: pass

pentz1630: 542 read tokens (0 unread), 31 types, 17.48 tokens/type, 529 letters, model de-1640s
  reading (key K)          -4.362   claimed per occurrence -4.362, polyphony 0.0
  random keys              -6.482   sd 0.481  max -5.335  z 4.4  p 0.005  (n=200)
  shuffled refit           -4.207   sd 0.083  max -4.083  z -1.9  p 1.0  (n=6)
  annealer power           -4.226   (real text, random start)
  verdict: underdetermined
```

`tools/holdout/check.py pentz1630`:
```text
ok targets/pentz1630/verification/RESULT_v1.json
      order shown by git: manifest f7cde79ec6 before result 4b64ffc064 (not recorded as pushed when measured)
1 result(s) checked.
result: valid
```

## Transcription doubts

- `32`/`37` (`p1_L01` #1) - read: `37` (`a`, `algndigster`); checked: image (`52788770`), decode; diagonal `7` confirmed.
- `15`/`17` and `31`/`14` (`p1_L05` #6, #8) - read: `17` (`n`) and `14` (`k`, `aber nu keine`); checked: image (`52788770`), decode; verso bleed loop removed.
- `37`/`34` and `32`/`37` (`p1_L08` #5, #6) - read: `34` (`d`) and `37` (`a`, `drei dausent`); checked: image (`52788770`), decode; crossed `4` and `7` confirmed.
- `28`/`21` (`p1_L09` #2) - read: `21` (`r`, `an her komen`); checked: image (`52788770`), decode; bleed dot removed.
- `25`/`15` (`p2_L05` #6) and `33`/`37` (`p2_L07` #6) - read: `15` (`l`, `uorlange`) and `37` (`a`, `nac[h]`); checked: image (`52788771`), decode; hooked `1` + open `5` and crossed `7` confirmed.
- `23`/`33`, `32`/`37`, `25`/`15` (`p2_L12` #7, #11, #12) - read: `33` (`e`), `37` (`a`), `15` (`l`, `generalmaior`); checked: image (`52788771`), decode.
- `14`/`17` (`p2_L20` #10) and `29`/`23` (`p2_L21` #4) - read: `17` (`n`) and `23` (`t`, `fin a la morte`); checked: image (`52788771`), decode.

## Remaining gaps

- Localized degraded or ambiguous spans on `p1_L02` #13 (`s`), `p1_L15` (`wocogst`), `p1_L16`-`p1_L17` (`ceztasumeoureiarhtion`, 21 letters = 4 holes), `p1_L20` (`ziur`), `p2_L05`-`p2_L06` (`hertoen`), `p2_L09` (`ou`), and `p2_L14` (`tospeea`): illegible or unconfirmed on black-and-white microfilm (color re-imaging at Rigsarkivet required).

## Escalation

- [x] `siblings`: Adjacent frames `52788768`-`52788774` in Rigsarkivet unit `274999` fetched and vetted at full resolution.
- [x] `clear-pages`: Margins, interlinear spaces, address leaf (`52788772`), and following `(udat.)` letter (`52788773`-`52788774`) checked for chancery decipherment (none present).
- [x] `known-keys`: Ciphertext-only key recovered independently (`14..37` split-order + `28=o` homophone + 9 barred 3-digit nulls) without external key contamination.
- [x] `print`: Catalogue `#2565` prior-art check confirmed no published decipherment (`used: false`).
- [x] `key-rebuild`: Constrained SA + single-symbol ablation + `28`-vs-`18` audit verified all 32 key entries.
- [x] `retry`: Dual-side geometric bleed-through subtraction and 40 ink-verified paleographic revisions (`post_holdout_revisions.tsv`) applied and re-validated (`docs/_validate.py` `-2.746`, `verdict: pass`; `docs/_replay.py` `97/110` = `88.2%` exact words, `489/542` = `90.2%` exact units).

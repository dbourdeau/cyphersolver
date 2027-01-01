# Comandante Miguel Sapién to Gen. José María de la Vega, Palomas & La Ascensión, July 1908 (catalogue 11494)

Status: read (T1 Palomas 16 July 1908: read, 46/47 groups mapped and exact; 9 of 11 cipher words, the two holes being *tenemos* and *por*, which share the merged group `125`; read under the short-text floor of at most 2 holes; T2 La Ascensión 18–20 July 1908: read, 18/18 groups mapped and exact, 5 of 5 cipher words, confirmed by faint 1908 interlinear pencil glosses; corroborated by the glossed 13 July 1908 telegram on PDF p. 100, 17/17 groups exact).

## 1. Source documents

All three telegrams are in AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/14710` (1908 Palomas PLM / Magonista uprising file, `14710.pdf`):

- **Key evidence (`p. 100`, f. 98; `texts/p100_key_evidence.txt`):** Telegram Núm. 1 from Comandante Miguel Sapién (La Ascensión, 13 July 1908, received Chihuahua 11:20 AM) to Sr. Gral Jefe de la Zona. Two cipher runs (`13 29 6 31 7 22 27 41` + clear `el`/`en` = *tarde salen*; `15 8 9 24 25 27 8 13 21` + clear `das` = *tres partidas*, 17 groups, 14 distinct codes) with contemporary 1908 pencil letters written above/below every single group (`t a r d e s a l` and `t r e s p a r t i`). Adds **`15 = t`** and **`24 = s`** and independently confirms 12 codes of our key (`6=r, 7=e, 8=r, 9=e, 13=t, 21=i, 22=s, 25=p, 27=a, 29=a, 31=d, 41=l`), including `6=r`, `8=r`, and `31=d` which otherwise appear only in unglossed `T1` (`p. 109`).
- **T1 (`p. 109`, f. 107):** Telegram Núm. 1 from Comandante Miguel Sapién (Palomas, 16 July 1908, received Chihuahua 9:00 AM) to Gen. José María de la Vega (Jefe de la 2ª Zona Militar). 5 cipher runs interspersed in clear Spanish, 47 numeric groups total, **no interlinear glosses or plaintext on the page**.
- **T2 (`p. 114`, f. 111):** Telegram Núm. 3 from Comandante Miguel Sapién (La Ascensión, 18–20 July 1908, received Chihuahua 6:40 PM, stamped `JUL 21 1908`) to Gen. Jefe de la Zona. 2 cipher runs interspersed in clear Spanish (`41 16 33 7 25 27 41 18 57 29 22` and `51 18 13 21 7 53 9`, 18 numeric groups total), carrying **faint contemporary 1908 pencil letters** directly above the cipher numbers (*lo de Palomas* and *no tiene*), seeding 15 code values directly.

Measured on `ciphertext.txt` (`T1 + T2`): 65 numeric groups (T1: 47, T2: 18), 31 distinct written tokens (30 attested codes in `1..61` plus merged telegraph token `125`; `p. 100` adds `15` and `24` for 32 attested codes in `key.tsv`).

## 2. Key structure (step-2 homophonic bands)

The key is distinct from the Ciudad Juárez–Chihuahua key (`targets/ballesteros1908`) used elsewhere in `exp. 14710`. Every multi-homophone letter in `key.tsv` (32 attested codes in `1..61`) follows a clean **step-of-2 arithmetic progression**:

- `q = 1, 3` (+2)
- `r = 6, 8, 10` (+2)
- `e = 7, 9, 11` (+2)
- `t = 13, 15` (+2; `15` from `p. 100`)
- `o = 16, 18, 20` (+2)
- `u = 17, 19` (+2)
- `i = 21`
- `s = 22, 24` (+2; `24` from `p. 100`)
- `p = 25`
- `a = 27, 29` (+2)
- `d = 31, 33` (+2)
- `l = 41`
- `c = 45, 47` (+2)
- `b = 48`
- `n = 51, 53, 55` (+2)
- `m = 57, 61` (odd band `{57, [59], 61}`)

Combined, the contemporary 1908 pencil glosses on `p. 100` and `p. 114` directly attest **20 of the 32 codes** (`6, 7, 8, 9, 13, 15, 16, 18, 21, 22, 24, 25, 27, 29, 31, 33, 41, 51, 53, 57`), pinning 31 of unglossed `T1`'s 47 positions directly and locking the remaining 12 codes into exact Spanish words and step-2 bands.

## 3. Telegraph quirks in T1 (`p. 109`)

- **T1 R1 (`45 6 11 20 55 16 29`):** Decodes `creonoa` (*creo no a*, the spelling *a* for *ha* in *ha pasado*; kept as written in the reading, nothing supplied).
- **T1 R5 (`13 9 51 11 57 20 125 20 6 27 1 19 21`):** Decodes `tenemo[125]oraqui` (*tenemo[s p]or aquí*):
  - With `57 = m` and `51 = n` established from the corrected `p. 114` transcription, *tenemos* (`13 9 51 11 57 20` = `t-e-n-e-m-o`) is **written completely correctly** — there is no slip on `57`.
  - `125` (`20-125.` at the right margin of line 6) is a merged/corrupted three-digit telegraph group standing where `s` + `p` (`22`/`24` + `25`) occur between *tenemo-* and *-or aquí*. It is kept verbatim as `125` in the transcription and left unmapped in `key.tsv`.

## Transcription doubts

Two independent blind AI vision passes transcribed `p. 109` and `p. 114`, and **both initial passes made the same three crossed-digit errors on `p. 114`** (reading crossed `27` as `24`, crossed `57` as `54`, and uncrossed `51` as `57`), which were caught in PR #3112 review and verified directly on 300 DPI renders of `p. 100` and `p. 114`. All visual checks here were performed by AI vision only (no independent human eye-check).

- `p. 114` (`27`, `57`, `51` in *Palomas* and *no*) - read: `27` (`a`), `57` (`m`), `51` (`n`); checked: image (300 DPI `p. 114`), decode, transcription; the telegraphist crosses every `7` (`7.`, `27.`, `57.`), clearly distinguishing crossed `27` and `57` from uncrossed `51` (which matches `41` and `21`) (a later AI reader reports that not every 7 is crossed, see the verification of 31 December 2026), eliminating spurious code `54` and proving `tenemos` on `p. 109` has no slip.
- `p. 100` (`el` after `41.` in `hoy [13 29 6 31 7 22 27 41] el [15 8 9 24 25 27 8 13 21] das`) - read: ink looks like `el` (likely cursive `en` for *tarde sal-en tres parti-das*); checked: image (300 DPI `p. 100`), decode; all 17 cipher groups and their pencil glosses (`t a r d e s a l` and `t r e s p a r t i`) are unambiguous.
- `125` (`p. 109`, line 6, right margin after `20-`) - read: 125 (unmapped merged telegraph group for `s`+`p` in *tenemos por*); checked: image, decode, transcription; ink clearly shows `20-125.` with no separator inside `125`, matching `25=p` of *por* merged with a corrupted/truncated `s` token.
- `18`/`20` (`p. 114`, header day `el __ de Julio`) - read: 18 or 20; checked: image, decode (not a cipher group: the day is part of the printed form, so the key says nothing), transcription; heavily inked over the printed form line (`JUL 21 1908` reception stamp at bottom).

## Remaining gaps

- Merged telegraph token `125` in T1 (`p. 109`, line 6) - blocker: no-key-material; represents corrupted/run-together `s`+`p` between *tenemo-* and *-or aquí*, unrecoverable as exact original code digits without the Palomas sending draft.
- Unattested letters of the 1908 Palomas–Chihuahua key (`f, g, h, j, k, ll, ñ, v, w, x, y, z`) - blocker: no-key-material; absent from `p. 100`, `T1`, and `T2`.

## Escalation

- [x] siblings: checked surrounding pages of `exp. XI/481.4/14710` (`pp. 100–118`), incorporating Sapién's glossed 13 July 1908 telegram on `p. 100` (f. 98) as key evidence and comparing against `targets/ballesteros1908` (distinct 1..65 key) and `#11488` (distinct key).
- [x] image-check: 300 DPI renders of `p. 100`, `p. 109`, and `p. 114` inspected, resolving the three crossed-digit errors on `p. 114` (`27, 57, 51`) and verifying all 17 glossed groups on `p. 100`.
- [x] key-rebuild: 20 codes directly attested by 1908 pencil glosses on `p. 100` and `p. 114`, extended to 32 codes across unglossed `p. 109`, with every multi-homophone letter obeying step-2 bands (`q, r, e, t, o, u, s, a, d, c, n, m`).
- [x] replay: verified deterministically via `python3 targets/sapien1908/decode.py`.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review `decode.py` gave the figures below; the scan was not opened.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) from 300 DPI renders of `SEDENA_AH_XI_481_4_14710.pdf` (53,836,283 bytes, 118 pages; MemoriaMexico) before opening any repository transcription, key, reading, or notes files:

- Target pages rendered at 300 DPI and inspected blind: PDF p. 109 (`f. 107`, T1: 2540 × 3348 px) and PDF p. 114 (`f. 111`, T2: 2540 × 3366 px). Frozen blind transcription recorded prior to comparison (`47` T1 + `18` T2 = `65` tokens). After freezing, PDF p. 100 (`f. 98`, 2540 × 3378 px) was also rendered at 300 DPI to independently check the key-evidence telegram.
- Blind-to-repo comparison: **64/65 tokens matched on the first blind pass** (`T1`: **47/47 exact**; `T2`: **17/18 exact**). On `T2` line 3 (*Palomas*), the blind pass independently read `33 7 25 27 41 18 57 29 22` — agreeing directly with the corrected `27` and `57` (not `24`/`54`).
- The single initial blind discrepancy — `T2` (`p. 114`) line 4 token 1 (`no` in *no tiene*), read blind as `57` vs repository `51` — was zoomed 3× side-by-side against all `5x` and `x7` digits on pp. 100, 109, and 114:
  - Visually in the ink, the top horizontal bar of `5` runs straight across without a break to touch the top of the uncrossed slanted `1`, giving a `57`-like outline (unlike the separated `51`s on `p. 109` L3 and L6, and unlike `p. 114` `57` and `53` where the `5` has a short top bar).
  - However, the right digit lacks the crossbar/zigzag seen in the clerk's `7`s on `p. 100` (`7`, `27`, crossed) and `p. 114` (`7` in *tiene* clearly crossed; `57` in *Palomas* with a double-zigzag stem), and the contemporary 1908 pencil gloss directly above the group reads **`n`**, confirming **`51` (`n`)** in the step-2 band `{51, 53, 55}`. (Note: the phrasing above that the telegraphist "crosses every `7`" holds strictly for `p. 100` `7`/`27` and `p. 114` *tiene* `7`, while `p. 114` *de* `7`, *Palomas* `27`, and *Palomas* `57` are distinguished primarily by their bent/zigzag stems rather than a separate horizontal crossbar.)
- Additional palaeographic confirmations on 300 DPI crops:
  - **`p. 109` (`T1`) L6 `20-125.`:** Hyphen between `20` and `125` clearly visible, no dots inside `125`, right margin clips close past `5`.
  - **`p. 114` (`T2`) 1908 pencil glosses:** `lo` (very faint below `41. 16.`), `de Palomas` (above `33. 7. 25. 27. 41. 18. 57. 29. 22`, with clear 3-hump `m` above `57`), and `no tiene` (clear above `51. 18. 13. 21. 7. 53. 9`).
  - **`p. 100` (`f. 98`, key evidence):** All 17 cipher numbers (`13 29 6 31 7 22 27 41` and `15 8 9 24 25 27 8 13 21`) and their 1908 pencil glosses (`t a r d e s a l` and `t r e s p a r t i`) match `texts/p100_key_evidence.txt` verbatim.
- Replay check: `python -B targets/sapien1908/decode.py` exited 0 (`CHECK OK: all 7 target runs (64/65 exact Spanish letters; only 125 merged s+p unmapped) + p. 100 key evidence (17/17) verified.`). Direct comparison confirms `key.tsv` has 32 codes / 16 plaintext letters and `ciphertext.txt` has 65 tokens / 31 distinct (`125` is the sole unmapped token).
- Outcome: **Verified** — all 65 target groups (64 mapped, `125` unmapped merged `s`+`p`), all 17 `p. 100` key-evidence groups, and all 32 `key.tsv` entries confirmed; no edits required to contributor transcription, key, reading, translation, or replay files.

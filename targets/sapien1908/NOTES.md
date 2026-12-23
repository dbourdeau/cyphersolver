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

- `p. 114` (`27`, `57`, `51` in *Palomas* and *no*) - read: `27` (`a`), `57` (`m`), `51` (`n`); checked: image (300 DPI `p. 114`), decode, transcription; the telegraphist crosses every `7` (`7.`, `27.`, `57.`), clearly distinguishing crossed `27` and `57` from uncrossed `51` (which matches `41` and `21`), eliminating spurious code `54` and proving `tenemos` on `p. 109` has no slip.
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

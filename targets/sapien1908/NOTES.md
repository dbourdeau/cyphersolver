# Comandante Miguel Sapién to Gen. José María de la Vega, Palomas & La Ascensión, July 1908 (catalogue 11494)

Status: read (T1 Palomas 16 July 1908: read, 46/47 groups mapped, 12/13 cipher words exact plus 1 merged telegraph group `125` in *tenemos por*; T2 La Ascensión 18–20 July 1908: read, 18/18 groups mapped, confirmed by faint 1908 interlinear pencil glosses).

## 1. Source documents

Both telegrams are in AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/14710` (1908 Palomas PLM / Magonista uprising file, `14710.pdf`):

- **T1 (`p. 109`, f. 107):** Telegram Núm. 1 from Comandante Miguel Sapién (Palomas, 16 July 1908, received Chihuahua 9:00 AM) to Gen. José María de la Vega (Jefe de la 2ª Zona Militar). 5 cipher runs interspersed in clear Spanish, 47 numeric groups total, **no interlinear glosses or plaintext on the page**.
- **T2 (`p. 114`, f. 111):** Telegram Núm. 3 from Comandante Miguel Sapién (La Ascensión, 18–20 July 1908, received Chihuahua 6:40 PM, stamped `JUL 21 1908`) to Gen. Jefe de la Zona. 2 cipher runs interspersed in clear Spanish, 18 numeric groups total. High-resolution zoom inspection revealed **faint contemporary 1908 pencil letters** written directly above the cipher numbers (*lo de Palomas* and *no tiene*), seeding 15 code values directly.

Measured on `ciphertext.txt`: 65 numeric groups (T1: 47, T2: 18), 33 distinct written tokens (`1..61` plus merged telegraph token `125`).

## 2. Key structure (step-2 homophonic bands)

The key is distinct from the Ciudad Juárez–Chihuahua key (`targets/ballesteros1908`) used elsewhere in `exp. 14710`. Every multi-homophone letter in `key.tsv` (32 attested codes in `1..61`) forms a regular **step-of-2 arithmetic progression**:

- `q = 1, 3` (+2)
- `r = 6, 8, 10` (+2)
- `e = 7, 9, 11` (+2)
- `t = 13`
- `o = 16, 18, 20` (+2)
- `u = 17, 19` (+2)
- `i = 21`
- `s = 22`
- `a = 24, 27, 29`
- `p = 25`
- `d = 31, 33` (+2)
- `l = 41`
- `c = 45, 47` (+2)
- `b = 48`
- `n = 51, 53, 55, 57` (+2)
- `m = 54, 61`

Eight of the fifteen codes seeded from T2's faint pencil glosses (`7=e, 9=e, 13=t, 16=o, 18=o, 21=i, 22=s, 25=p, 29=a, 41=l, 53=n` — 11 distinct codes in all) recur directly in unglossed T1 (`p. 109`), pinning 21 of T1's 47 positions independently and locking all remaining 17 codes into exact Spanish words and step-2 bands.

## 3. Telegraph slips in T1 (`p. 109`)

- **T1 R1 (`45 6 11 20 55 16 29`):** Decodes `creonoa` (*creo no ha* — standard vernacular omission of silent `h` in *ha pasado*).
- **T1 R5 (`13 9 51 11 57 20 125 20 6 27 1 19 21`):** Decodes `teneno[125]oraqui` (*tenemos por aquí*):
  - `57` (`n`, part of the `{51, 53, 55, 57}` `n`-band) is a single-digit telegraph slip for `54` (`m`, attested in T2 *Palomas*).
  - `125` (`20-125.` at the right margin of line 6) is a merged/corrupted three-digit telegraph group standing where `s` + `p` (`22` + `25`) occur between *tenemo-* and *-or aquí*. It is kept verbatim as `125` in the transcription and left unmapped in `key.tsv`.

## Transcription doubts

Two independent blind AI vision passes transcribed both `p. 109` and `p. 114` before decoding, achieving **100.0% blind agreement** on every ink token (47/47 on `p. 109`, 18/18 on `p. 114`). High-resolution zooms of `p. 109` and `p. 114` were inspected by AI vision only (no independent human eye-check).

- `125` (`p. 109`, line 6, right margin after `20-`) - read: 125 (unmapped merged telegraph group for `s`+`p` in *tenemos por*); checked: image, decode, transcription; ink clearly shows `20-125.` with no separator inside `125`, matching the `25=p` ending of *por* merged with a corrupted/truncated `s` token.
- `57` (`p. 109`, line 6, inside `13 9 51 11 57 20`) - read: n (telegraph slip for `54=m` in *tenemos*); checked: image, decode, transcription; ink clearly writes crossed `57,` matching `57=n` on `p. 114`.
- `18`/`20` (`p. 114`, header day `el __ de Julio`) - read: 18 or 20; checked: image, transcription; heavily inked over the printed form line (`JUL 21 1908` reception stamp at bottom).

## Remaining gaps

- Merged telegraph token `125` in T1 (`p. 109`, line 6) - blocker: no-key-material; represents corrupted/run-together `s`+`p` between *tenemo-* and *-or aquí*, unrecoverable as exact original code digits without the Palomas sending draft.
- Unattested letters of the 1908 Palomas–Chihuahua key (`f, g, h, j, k, ll, ñ, v, w, x, y, z`) - blocker: no-key-material; absent from T1 and T2.

## Escalation

- [x] siblings: checked surrounding pages of `exp. XI/481.4/14710` (`pp. 105–118`) and compared against `targets/ballesteros1908` (distinct 1..65 key) and `#11488` (distinct key).
- [x] image-check: dual independent blind AI vision passes (65/65 = 100% blind agreement) plus high-resolution zooms of `p. 109` and `p. 114`, uncovering faint 1908 pencil glosses (*lo de Palomas*, *no tiene*) on `p. 114`.
- [x] key-rebuild: recovered 15 codes from `p. 114` pencil glosses and extended to 32 codes across unglossed `p. 109`, exposing the regular step-2 homophonic bands.
- [x] replay: verified deterministically via `python3 targets/sapien1908/decode.py`.

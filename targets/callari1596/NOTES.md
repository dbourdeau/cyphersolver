# Unidentified Spanish Cipher Letter, 15 July 1596 (ASFi Governo Mediceo, cifre item 174)

Status: read. 295 of 307 cipher words (96.1%); 12 holes (damaged edges/blots, scribal omissions, one unresolved abbreviation `[?vo]`, and the tentative place name `[?De] [?Callari]`); 3 clear words excluded from the denominator.
Key state: recovered from the ciphertext.

Catalogue 469. Transcription, key, reading, translation, and independent adversarial audit by Kosuke Hatai (`@roiponn`) with Gemini (Google DeepMind, Antigravity), 1 January 2027.

Archivio di Stato di Firenze (ASFi), *Governo Mediceo – cifre de' secoli XVII–XVIII dal n. 1001 al n. 1214* (214 cc.), item 174 (`ASFi_SIIVol6_174`, [DECODE R7397](https://de-crypt.org/decrypt-web/RecordsView/7397)). Two attached scans (`IMG_R7397_I33666_P2.jpg`, 28 lines, left page; `IMG_R7397_I33666_P1.jpg`, 10 lines + blank lower half, right page; 3468×4624 px each; DECODE metadata notes 3 pages, opening leaf absent). 1,294 enciphered token positions (1,288 read, 6 damaged `[?]`), 33 distinct cipher token types, 3 interspersed clear words (`de`, `que`, `os`).

## What it says

Despite being bound in the Medici grand-ducal cipher-key volume in Florence, the text is an intimate private letter in **16th-century Castilian Spanish**, dated **15 July 1596** (*julio a cinze de mil i quinientos noventa i seis*), written by an unnamed woman nearing childbirth to an absent beloved (*mi consuelo*, *mi alma*, *lunvre de mis ojos*, *regalo mío*, signed *Vuestra hasta la muerte*).

She fears dying in childbirth and begs the recipient to remember her in his *sacrifizios*—a standard 16th-century Spanish formula for a priest's celebration of the Mass, raising the notable possibility (though not proven) that the recipient was a clergyman, which would explain the strict secrecy of a ciphered personal letter about pregnancy and a young daughter (*la niña*). She reports that *el canónigo* (the canon) is acting well, though she has not yet been able to speak with him alone to arrange what is needed for the little girl. She then describes intense pressure (*mucha batería*) from an unwanted suitor named **Guerra** (*Gerra*), backed by *el teatino* (in 16th-century Spanish usage, commonly a Jesuit; cf. Covarrubias 1611), a marchioness (*marquesa*), and a viscountess (*viscondesa*). Having refused a gold jewel sent by Guerra via the viscountess, she laments that he has moved in with *la [?vo]* and that she now sees him at the very window near her mother's house where she used to see her beloved. A household member or son named **Tomás** is home and misses him greatly. The tentative place name before the date reads *d[?] Callari* (**Cagliari**, capital of Spanish Sardinia, where the Jesuits had been established since 1564—historically consistent with 1596, whereas the Theatine order proper had not yet entered Sardinia).

## The key

A near-monoalphabetic symbol substitution cipher with minor plain-letter homophones and a diacritic tilde/overbar for `ñ` (`key.tsv`, 33 cipher token types mapping deterministically to 23 Spanish letters: `a, c, d, e, f, g, h, i, j, l, m, n, ñ, o, p, q, r, s, t, u, v, y, z` with `b` folded into `v` per 16th-century Spanish usage).

- **Primary sign set (20 signs)**: Arabic digits (`1=u, 2=o, 3=i, 4=e, 8=t`), graphic/astrological signs (`hash` (`#`)=`s`, Libra `L=n`, `69`-ligature `9=r`, crossed loop `q=d`, `qo`-ligature `Q=v`, upward arrow `P=l`, double-barred `X=f`), and distinctive cursive letterforms (`s=a, m=m, M=g, d=c, w=q, y=z, mj=p, uj=h, r=j, b=y`).
- **Critical visual separation (`mj=p` vs. `uj=h`)**: Initial blind transcription merged two visually close descender ligatures as one symbol. Direct inspection of all 39 occurrences on 1:1 native tiles (especially same-line pairs on P2 L09 *hasta*/*ponto*, P2 L13 *podido*/*havlar*, and P1 L02 *harto*/*por*) proved they are two distinct signs with zero polyphony: `mj` (closed two-arch top) = `p` (25/25) and `uj` (open U-cup top) = `h` (12/12), alongside 3 occurrences of plain cursive `p` (`P2 L10`, `P2 L19`, `P1 L05`).
- **Diacritic for `ñ`**: A horizontal overbar/tilde appears both on plain `n` (`n~`, P2 L11 *dueño*) and directly over the cipher Libra sign (`L~`, P2 L14 *niña*).
- **Orthographic `q`/`c` alternation**: `w` (`q`, 26 occurrences) is used both in `qu-` (*que, quanto, qual, quise, quinientos*) and before `o` for hard `/k/` (*qon, qorta, visqondesa, qonsidera*), alternating with `d` (`c`) in *con, viscondesa*.
- **Non-cryptographic marks**: `//` marks sentence/topic breaks; `|` and `/` mark clause pauses. Underlines and P2-only subscript dots (below `hash` (`#`), `8`, `9`, `Q`) do not alter letter values and appear to be later reading/tally marks.

Initial recovery used a 1-to-1 simulated annealing solver (`solve_sa.py`, seeded from an Italian 4-gram model) on an unfrozen blind split (P2 L01–L08 + P1 L01–L10, 586 tokens), which immediately recovered Castilian Spanish on restart 0; applying the recovered key unchanged to the remaining 20 lines (P2 L09–L28, 707 tokens, unfrozen post-hoc split) immediately yielded continuous Spanish. Full statistical verification against Null 1 (random keys), Null 2 (annealed refit on shuffled ciphertext), and Power is recorded in `validation.tsv` and `profile.json`.

## Count

`python3 decode.py --check` reproduces `decryption.txt` verbatim. Of 310 words in `reading.md`, 3 are clear (`⟨de⟩`, `⟨que⟩`, `⟨os⟩`) and **295 of 307 cipher words (96.09%)** read as sure, with 12 marked holes: `p[un]to` (P2 L01), `esforsarm[e]` (P2 L06), `[i]o` (P2 L08), `[i]` (P2 L16), `l[a]` (P2 L20), `esper[a]nza` (P2 L21), `[?vo]` (P2 L22), `r[e]galo` (P2 L25), `[?]` (P2 L27), `[D]ios` (P1 L07), `[?De]` and `[?Callari]` (P1 L08).

## Transcription doubts

- `mj` / `uj` / `p` (all 40 occurrences across P2 and P1) - read: `mj`=`p` (25), `uj`=`h` (12), plain `p`=`p` (3: P2 L10 *poseiendo*, P2 L19 *por*, P1 L05 *por*); checked: image, decode; two-arch top vs. open U-cup top confirmed side-by-side on P2 L09, P2 L13, P1 L02.
- `[?]` after `mj` (P2 L01, right gutter) - read: `[?]` (`p[un]to`); checked: image, decode; gutter shadow cuts off 1–2 signs before `8 2` (*to*) on L02.
- `[?]` after `m` (P2 L06, left edge) - read: `[?]` (`esforsarm[e]`); checked: image, decode; heavy ink blot completely covers the expected `4` (`e`).
- `q 3 2 hash` (P2 L07, start of line) - read: `q 3 2 hash` (*Dios*); checked: image, decode; closely spaced `q` + `3` initially resembled `Q` (`v`), but matches `q 3 2 hash` later on the same line.
- `s 2` after `w 1 4` (P2 L08, middle) - read: `s 2` (`[i]o`); checked: image, decode; visually cursive `s` (`a`), not digit `3` (`i`); retained as `s` and marked as a hole `[i]o`.
- `q s 4` (P2 L10, middle) - read: `q s 4` (*da e-*); checked: image, decode; `s` shows an overwriting correction before `4 #` (*es*).
- `n~` (P2 L11) and `L~` (P2 L14) - read: `ñ` (*dueño*, *niña*); checked: image, decode; clear horizontal tilde/overbar above both plain `n` and cipher Libra sign `L`.
- `[?]` before `P s` (P2 L16, right edge) - read: `[?]` (`marquesa [i] la`); checked: image, decode; narrow paper tear removes the expected `3` (`i`).
- `y 4` after `9 9 4` (P2 L20, middle) - read: `y 4` (*rrezevir*); checked: image, decode; clearly cursive `y` (`z`), correcting an earlier misreading as `d` (`c`).
- `Q 2` after `P s` (P2 L22, middle) - read: `Q 2` (`[?vo]`); checked: image, decode; visually unambiguous `Q` + `2`, unresolved abbreviation or slipped word.
- struck glyph between `P P s` and `Q 4 L 8 s L s` (P2 L24, left) - read: omitted (cancelled); checked: image, decode; single cursive letter crossed out by a horizontal stroke by the scribe.
- `[?]` after `9` (P2 L25, right edge) - read: `[?]` (`r[e]galo`); checked: image, decode; paper tear removes `4` (`e`) at line end.
- `q_plain` and blotted glyph around `w 1 4` (P2 L27, right) - read: `q_plain w 1 4 [?] 2 hash` (`ocasión [?] que os`); checked: image, decode; plain `q` appears to be a false start before cipher `w 1 4`, followed by a heavily blotted/cancelled sign before `2 #`.
- check marks above/below `q` signs in `q 3 q 2` (P2 L28, right) - read: `q` (`d`); checked: image, decode; small `r`/`v`-like marks appear to be later analysis marks, not cipher diacritics.
- erased stroke at left margin and blotted `d` in `d s hash s` (P1 L01) - read: `d s hash s` (*casa*); checked: image, decode; ink spot covers the left bowl of `cb`-ligature `d`; superscript `4` above `hash` (`#`) supplies the `e` of *esta*.
- blotted `a` at start of line (P1 L03) - read: `a P` (*al*); checked: image, decode; ink blot covers right half of plain `a` before upward arrow `P`.
- faint rubbed mark after `y 4 9` (P1 L04, middle) - read: omitted (`hazer e ordenar`); checked: image, decode; light vertical rub between `9` and `4` carries no clear cipher stroke.
- `{os}` (P1 L06, middle) - read: `{os}` (clear); checked: image, decode; clearly plain lowercase `o` + cursive `s`, not `hash` (`#`).
- `q 4 hash 4 o 3 2 hash` (P1 L07, middle) - read: `deseoios` (`deseo [D]ios`); checked: image, decode; no `q` (`d`) exists on the scan between `o` and `3`; scribal omission marked as a hole.
- `D [?] d s l_plain l_plain s 9 3` (P1 L08, middle) - read: `[?De] [?Callari]`; checked: image, decode; tall loop between plain `D` and `d` (`cb`) is ambiguous (`e`/`l`/second `d`), and `ll` consists of two plain slanted strokes without arrowheads, unlike `P` (`↑`) in *julio* and *mil* on the same line.
- `m` at start of final line (P1 L10) - read: `m` (*muerte*); checked: image, decode; cursive `m` splits visually into an `n v`-like double stroke without the usual high right curl, read as `m` from context and stroke count.

## Who read it before

No prior decipherment or edition found. DECODE R7397 has no plaintext, sender, recipient, or date; Cryptoole marks it `na`; cyphersolver PR #650 was closed without images or decipherment; web and repository checks (1 January 2027) returned no prior reading.

## Remaining gaps

- Opening leaf (1st of 3 pages noted in DECODE metadata; text starts mid-sentence on P2 L01) - blocker: `needs-physical-access` (only 2 images attached on DECODE R7397).
- `qon la [?vo]` (P2 L22) - blocker: `open-codes` (signs `Q 2` are legible; meaning of `vo`—abbreviation, nickname, or scribal slip—unresolved from internal context).
- `[?De] [?Callari]` (P1 L08) - blocker: `illegible` (ambiguous loop between `D` and `d`, and place identification *Callari* = Cagliari unconfirmed by external correspondence).
- Scattered damaged/omitted single letters (`p[un]to`, `esforsarm[e]`, `[i]o`, `[i]`, `l[a]`, `esper[a]nza`, `r[e]galo`, P2 L27 `[?]`, `[D]ios`) - blocker: `illegible` (physical tears, ink blots, or scribal omissions on the scan).

## Escalation

- [x] siblings: neighbouring DECODE records R7396 (item 173, pigpen-style key, no images on DECODE) and R7398 (item 175, two-digit numeric syllabary 11–98) checked and ruled out; unrelated to this symbol system
- [x] clear-pages: lower half of P1 is blank except faint bleed-through; no contemporary decipherment or gloss on either image
- [x] known-keys: checked against neighbouring Medici key records and `cyphersolver/targets/` keys; none matches (pure ciphertext-only recovery)
- [x] print: web searches for 1596 Cagliari/Mediceo/Guerra/viscondesa/teatino correspondence and ASFi *Governo Mediceo cifre 1001–1214* item 174 returned no published edition
- [x] key-rebuild: all 33 observed cipher token types resolved deterministically after separating `mj` (`p`) and `uj` (`h`)
- [n/a] retry: 96.1% of cipher words read as sure; remaining gaps are physical tears/blots, scribal omissions, and two isolated ambiguities

## Provenance and licence

Licence: Kosuke Hatai's (`@roiponn`) transcription, key table, reading, and translation are released under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). This licence does not cover the archival images from Archivio di Stato di Firenze / DECODE (`R7397`); no DECODE images or crops are included in this package, in compliance with DECODE access terms. The work was produced with Gemini (Google DeepMind, Antigravity), including an independent adversarial audit against 1:1 native-resolution views. No human palaeographer has checked the reading.

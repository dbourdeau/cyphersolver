# Geometric sign cipher in a 14th-century Dominican sermon preface (Munich, BSB, Clm 28642, f. Xr)

Status: 29 of 33 cipher words exact from the recovered key (87.9%; 28 of 33, 84.8%, from the image alone if the overwritten initial sign of *duplex* is also excluded); 4 strict holes remain. Key recovered from ciphertext alone; no earlier reading found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source and prior work

- **Manuscript:** Munich, Bayerische Staatsbibliothek, Clm 28642, f. Xr, lines 1–19 (BSB MDZ open IIIF scan `bsb00138536_00025`, `https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00138536/manifest`, native resolution 1315 × 1733 px).
- **Date and origin:** 14th century (possibly late 13th century per Bischoff's note), Northern Italy; parchment codex (294 ff.) containing sermons, *miracula*, and *exempla* of the Dominican preacher Aldobrandinus de Cavalcantibus (d. 1279), acquired by the BSB around 1945.
- **Prior publications:**
  - Bernhard Bischoff, *"Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters"*, *Mitteilungen des Instituts für Österreichische Geschichtsforschung* 62 (1954), p. 11, no. 61 (reprinted in *Mittelalterliche Studien*, vol. 3, Stuttgart 1981, p. 131), lists this alphabet as *"Italienisches Zeichenalphabet"* based only on incomplete notes by Ernst Schulz (*"Nach Aufzeichnungen von Ernst Schulz in einer Hs. saec. XIII von Predigten des Aldobrandinus O. P. verwendet. Soweit die sehr lückenhafte Reihe erkennen läßt, könnten jeweils mehrere aufeinanderfolgende Zeichen aus derselben Grundform gebildet sein"*). Neither Schulz nor Bischoff printed a transcription or reading of the passage.
  - Hermann Hauke, *Katalog der lateinischen Handschriften der Bayerischen Staatsbibliothek München: Clm 28615a–28786* (Wiesbaden, 1986), cites Bischoff no. 61 and prints only the opening and closing phrases of the *Prothema* (*"Verba sapientium quasi stimuli etc. Eccl. (12,11). Illud duplex comodum surgit ex auditu uerbi dei....... vnde uos humiliter rogo. quatenus etc."*) without transcribing or reading the body. Our image check shows the word after *Eccl.* begins `A 3` (*ul-*), pointing to *ultimo* ("last chapter", Eccl. 12) rather than *Illud*.
- **No earlier reading found:** No full transcription or decipherment of f. Xr appeared in web searches, Handschriftenportal, or this repository.

## How the cipher works

The scribe writes a 19-line Latin sermon preface (*Prothema*) mostly in ordinary Italian gothic minuscule, but disguises 33 key words (plus one expuncted false start on line 16) by substituting geometric signs for ten Latin letters — all five vowels (`a, e, i, o, u`) and five consonants (`b, d, l, p, s`) — while leaving the remaining consonants, plain *st* ligatures, and standard medieval Latin abbreviation marks (`p̄` = *pre-*, macrons for *m/n/er*, `q` with crossbar = *qui*, `t^o` = *tro*, `q;` = *que*) in clear. The scribe also mixes plain and enciphered forms freely within the same word (for instance `a` and `V`, `s` and `Λ`, `p` and `†`, `b` and `χ`, `i` and `Δ`).

Every one of the ten geometric signs is attested at least twice across distinct words (all 108 geometric sign occurrences in `transcription.txt` match the key below; the three slashed, doubtful, or unkeyed glyphs in W04, W15, and W27 are transcribed as `?`):

| Sign | Shape | Plain | Count | Clean examples |
|---|---|---|---|---|
| `V` | downward chevron | `a` | 18 | `u(er)bV` (*uerba*), `Δ s t V` (*ista*) |
| `χ` | curved X | `b` | 5 | `AT(r)χi` (*uerbi*), `hVχTre(m)` (*haberem*) |
| `⊤` | tau with top-left hook | `d` | 6 | `c+m+⊤A(m)` (*comodum*), `i(n)⊤igTt` (*indiget*) |
| `T` | plain tau | `e` | 17 | `dTΔ` (*dei*), `p+ΛΛT(m)` (*possem*) |
| `Δ` | closed triangle | `i` | 22 | `pΔgri` (*pigri*), `Δ s t V` (*ista*) |
| `3` | zigzag / 3-shape | `l` | 7 | `stΔmA3Δ` (*stimuli*), `c3VAAΛ` (*clauus*) |
| `+` | cross on baseline | `o` | 5 | `c+m+⊤A(m)` (*comodum*), `p+ΛΛT(m)` (*possem*) |
| `†` | cross with descender | `p` | 2 | `ΛV†ΔT(n)tu(m)` (*sapientum*), `ΛV†ΔT(n)tΔV(m)` (*sapientiam*) |
| `Λ` | inverted-V (open) | `s` | 12 | `ΛVpΔe(n)tTΛ` (*sapientes*), `sΔq(ui)Λ` (*siquis*) |
| `A` | inverted-V with crossbar | `u` | 14 | `AT(r)bA(m)` (*uerbum*), `At(ro)q(ue)` (*utroque*) |

This confirms Bischoff's conjecture from Ernst Schulz's incomplete notes: several adjacent letters in alphabetical order are formed from shared geometric bases — `d`/`e` (`⊤`/`T`), `o`/`p` (`+`/`†`), and `s`/`u` (`Λ`/`A`).

**Worked line (line 8):**

- Plain: `q(uas)i` | Cipher: `c 3 V A Δ` -> `c` + `3`(l) + `V`(a) + `A`(u) + `Δ`(i) = **CLAUI**
- Plain: `. 2c̄ . Quāto altior figit(ur)` | Cipher: `c 3 V A A Λ` -> `c` + `3`(l) + `V`(a) + `A`(u) + `A`(u) + `Λ`(s) = **CLAUUS**
- Plain: `tāto firmi(us) ē .`

## What was happening

Aldobrandinus de Cavalcantibus O.P. (c. 1217–1279), a Florentine Dominican friar who served as provincial prior of Rome, vicar of the pope in Rome, and Bishop of Orvieto, compiled widely copied collections of *Sermones dominicales* and *Sermones de sanctis*. In medieval mendicant preaching, a *prothema* served as a brief introductory prayer-exhortation before the main sermon, establishing the preacher's humility and invoking divine aid.

Here, on the opening flyleaf after the thematic index (`ff. Ir–IXv`), a 14th-century Northern Italian Dominican scribe copied a *prothema* on Ecclesiastes 12:11 (*Verba sapientium quasi stimuli et quasi clavi in altum defixi*, "The words of the wise are as goads and as nails deeply fastened in"). The preacher divides the verse into a twofold benefit (*duplex commodum*): like goads pricking a sluggish beast, preaching drives sinners to good works and penance; like nails fastening loose planks, it makes unstable people steadfast. He closes with a personal humility topos citing James 1:5 (*Si quis indiget sapientia*) and the young prophet Jeremiah (Jer. 1:6–7), asking the Lord to teach him and the congregation to pray for him. No clear reason for disguising scattered words of an orthodox sermon preface is stated; such playful or pedagogical partial encipherment of key terms is typical of medieval monastic and mendicant notebooks catalogued by Bischoff.

## Verification and counting

- **Image-verification history:** Two initial AI passes on crops of f. Xr recovered the same 10-sign geometric alphabet and 33 active cipher words (excluding the scribe-expuncted `†̣` on line 16), but both early passes misread two plain gothic forms on lines 15–16 — taking the *st* ligature in W25 (*ista*) for `A` and the plain small `ā` (*am*) in W29 (*caream*) for `Δ̄` — and transcribed the initial sign of W15 (line 9) as plain `Δ`. Following an AI-drafted maintainer review, zoomed 3× side-by-side comparison crops checked W25 directly against the scribe's *st* ligatures in *stimuli* (L01, L04) and *instabiles* (L11), W29 directly against plain `ā` in *uitā* and *bonā* (L15), and W15 directly against plain uncial `d`, plain `h`, and clean `Δ`. This confirmed **W25 = `Δ s t V` (`ista`)** and **W29 = `c V r T a(m)` (`caream`)** without scribal mistake, and reclassified the initial glyph of **W15** as doubtful (`?`). No person has compared the signs with the images.
- **Strict and image-only counts:** Because no contemporary clear witness of this *prothema* is known, every word containing a scribal omission, a doubtful initial glyph, or a slashed/unkeyed sign is counted as a hole: **29 of 33 cipher words (87.9%)** match the key mechanically (4 strict holes: W04, W11, W15, W27), and **28 of 33 (84.8%)** from the image alone if the overwritten initial `⊤` of W05 (*duplex*, line 1) is also excluded. All 108 transcribed geometric signs match `key.tsv` cleanly (`108/108`, `0` unmarked differences on `docs/_replay.py`).
- **Statistical validation note:** `validation.tsv` includes unenciphered plain Latin letters (`plain_*`) alongside the 10 geometric signs across the 29 exact cipher words (193 tokens, 28 types) so `docs/_validate.py` can score full word strings (`la-letters`: reading `-2.153`, random keys `-6.093`, `z = 7.8`, `p = 0.005`; shuffled refit `-3.190`, `z = 15.4`; annealer power `-2.792`; verdict `pass`). Because permuting `plain_*` letters inflates `z`, `control.py` runs a fixed-plain 10-sign permutation control holding every clear letter fixed and permuting only the 10 geometric signs over `{a,b,d,e,i,l,o,p,s,u}` (`n = 2,000`, `la-letters`): `real = -2.1526`, `null mean = -4.7985`, `sd = 0.5044`, `max = -3.0521`, `z = 5.25`, `0/2000` exceedances.
- **Scripts:** `python3 decode.py --check` reproduces `decryption.txt` and checks `words.tsv` and `key.tsv` counts; `python3 control.py` runs the fixed-plain 10-sign permutation control; `docs/_replay.py clm28642 --check` confirms zero unmarked emendations.

## Transcription doubts

- `⊤` (L01, W05 `duplex`) - read: `⊤` (`d`); checked: image, decode; initial glyph is heavily overwritten over a smudged correction, though the top-left hook and vertical stem of `⊤` remain visible on the enlarged crop and the remaining five signs (`u p 3 T x` = `uplex`) fix *duplex* under the key established across lines 6–17; excluding W05 gives the image-only figure of 28 of 33 (84.8%) beside the main figure of 29 of 33 (87.9%).
- `?` (L01, W04 `[ultimo]`) - read: unread (`?`, contextual `[ultimo]`); checked: image, decode; crisp `A 3` (`ul`) is followed by a cup/V-like glyph crossed by a long diagonal slash before an ink blot (likely a suspension for *ultimo*, citing Eccl. 12, where the BSB catalogue read *Illud*); counted as a strict hole.
- `Δ̄` (L06, W11 `[predicationis]`) - read: `Δ` with macron (`i(n)`), scribal omission of `+` (`o`); checked: image, decode; enlarged crop clearly shows closed triangle `Δ` under a macron after `t` (contrasting with clean `p(re) ⊤ Δ c V t i + (n)Δ Λ` on L09); counted as a strict hole.
- `?` (L09, W15 `[homini]`) - read: unread (`?`, open between `d` for *domini* and `h` for *homini*); checked: image, decode; zoomed 3× comparison crop shows a closed triangular base with a pronounced straight diagonal stroke extending to the upper left that `Δ` never has on f. Xr (compare final `Δ` in W15 itself, `claui` L08, and `predicationis` L09); that upper-left stroke matches the ascender angle of the scribe's plain uncial `d` (`dei` L02, `dicit` L04, `doceat` L18), which before `+̄ Δ` could point to *dōi* = *domini* (*domini uerba predicationis*, though L17 contracts *dominus* as `dn̄s` and *domini* leaves singular `retinet` without an expressed subject), whereas context and clear `hōies` on L11 favour `h` (*hōi* = *homini*, though plain `h` in `hōies` L11 and `haberem` L15 has a vertical stem and descending right bow); left open as `?` and counted as a strict hole.
- `?` (L16, W27 `[predicare]`) - read: unread arch `?` after cursive `a` (contextual `[predicare]`); checked: image, decode; enlarged crop shows cursive `a` followed by a two-legged `n`/`Π`-like arch before final `T` instead of plain `r`; counted as a strict hole.

## Escalation

- [x] siblings: checked the rest of Munich, BSB, Clm 28642 (index ff. Ir–IXv and following sermon leaves in IIIF manifest `bsb00138536`); f. Xr is the only enciphered passage in the codex, and no second witness of this *prothema* is listed in Handschriftenportal or the BSB catalogue.
- [x] clear-pages: checked the surrounding clear Latin prose on f. Xr and adjacent flyleaves; the clear text supplies the biblical framing (Eccl. 12:11, Jas. 1:5, Jer. 1:6–7) and paleographic comparanda (*st* ligatures, plain `ā`, uncial `d`, `hōies`), but carries no contemporary key or separate clear copy of the four remaining holes.
- [x] known-keys: checked Bischoff (1954, no. 61) and the other medieval geometric alphabets in Bischoff's survey; Bischoff no. 61 is known only from Ernst Schulz's incomplete notes on this same manuscript, and no other catalogued key shares this 10-sign set.
- [x] print: searched Hauke (1986, BSB catalogue of Clm 28615a–28786), Bischoff (1954 / 1981), Handschriftenportal, and printed editions of Aldobrandinus de Cavalcantibus; Hauke prints only the incipit and explicit without transcribing the body.
- [x] key-rebuild: verified all 10 geometric signs across all 33 active cipher words (108/108 matching sign attestations) and ran a fixed-plain 10-sign permutation control (`control.py`, `n = 2,000`, `z = 5.25`, `0/2000` exceedances); every sign is fixed by 2–22 clean attestations, leaving no unmapped regular signs.
- [x] retry: re-examined all doubtful words on 3× side-by-side comparison crops, resolving W25 (*ista*, plain *st* ligature) and W29 (*caream*, plain `ā`) and recoding W15's initial sign as doubtful (`?`); the four remaining holes (W04, W11, W15, W27) are a slashed suspension, a scribal omission, an ambiguous initial glyph, or a hapax arch in the unique witness.

## Remaining gaps

Four of the 33 cipher words fail mechanical decoding on the unique manuscript witness:

- Line 1, W04 (`A 3 ?`, `[ultimo]`) - blocker: illegible; first two signs give `ul`, followed by a cup/V-shape crossed by a long diagonal slash before an ink blot (likely a suspension for *ultimo*, citing Eccl. 12, where the BSB catalogue read *Illud*), and the available BSB scan is grayscale from microfilm; a colour photograph of f. Xr or a second manuscript witness of this *prothema* would settle it.
- Line 6, W11 (`p(re) ⊤ Δ c V t Δ n i Λ`, `[predicationis]`) - blocker: too-short; scribal omission in the unique witness, writing `Δ̄` (closed triangle with macron) after `t` and omitting `+` (`o`), whereas line 9 spells the same word cleanly as `p(re) ⊤ Δ c V t i + (n)Δ Λ`.
- Line 9, W15 (`? +(min) Δ`, `[homini]`) - blocker: illegible; the initial glyph has a triangular base with a pronounced diagonal upper-left stroke that `Δ` does not have on f. Xr, matching the ascender of plain uncial `d` (which could read *domini* in *domini uerba*), whereas syntax (*tanto fortius ea retinet*) and `hōies` (line 11) favour `h` (*homini*); a colour photograph of f. Xr or a second manuscript witness of this *prothema* would settle it.
- Line 16, W27 (`p(re) ⊤ Δ c a ? T`, `[predicare]`) - blocker: too-short; scribal slip or single-occurrence variant in the unique witness, with a two-legged arch resembling `n` before final `T` (`e`) instead of plain `r` and a cursive `a`.

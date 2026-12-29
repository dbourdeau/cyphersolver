# Geometric sign cipher in a 14th-century Dominican sermon preface (Munich, BSB, Clm 28642, f. Xr)

Status: 27 of 33 cipher words exact from the recovered key (81.8%; 26 of 33, 78.8%, if the overwritten initial sign of *duplex* is also excluded); 32 of 33 transparent in context. Key recovered from ciphertext alone; no earlier reading found.

## Source and prior work

- **Manuscript:** Munich, Bayerische Staatsbibliothek, Clm 28642, f. Xr, lines 1–19 (BSB MDZ open IIIF scan `bsb00138536_00025`, `https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00138536/manifest`, native resolution 1315 × 1733 px).
- **Date and origin:** 14th century (possibly late 13th century per Bischoff's note), Northern Italy; parchment codex (294 ff.) containing sermons, *miracula*, and *exempla* of the Dominican preacher Aldobrandinus de Cavalcantibus (d. 1279), acquired by the BSB around 1945.
- **Prior publications:**
  - Bernhard Bischoff, *"Übersicht über die nichtdiplomatischen Geheimschriften des Mittelalters"*, *Mitteilungen des Instituts für Österreichische Geschichtsforschung* 62 (1954), p. 11, no. 61 (reprinted in *Mittelalterliche Studien*, vol. 3, Stuttgart 1981, p. 131), lists this alphabet as *"Italienisches Zeichenalphabet"* based only on incomplete notes by Ernst Schulz (*"Nach Aufzeichnungen von Ernst Schulz in einer Hs. saec. XIII von Predigten des Aldobrandinus O. P. verwendet. Soweit die sehr lückenhafte Reihe erkennen läßt, könnten jeweils mehrere aufeinanderfolgende Zeichen aus derselben Grundform gebildet sein"*). Neither Schulz nor Bischoff printed a transcription or reading of the passage.
  - Hermann Hauke, *Katalog der lateinischen Handschriften der Bayerischen Staatsbibliothek München: Clm 28615a–28786* (Wiesbaden, 1986), cites Bischoff no. 61 and prints only the opening and closing phrases of the *Prothema* (*"Verba sapientium quasi stimuli etc. Eccl. (12,11). Illud duplex comodum surgit ex auditu uerbi dei....... vnde uos humiliter rogo. quatenus etc."*) without transcribing or reading the body. Our image check shows the word after *Eccl.* begins `A 3` (*ul-*), pointing to *ultimo* ("last chapter", Eccl. 12) rather than *Illud*.
- **No earlier reading found:** No full transcription or decipherment of f. Xr appeared in web searches, Handschriftenportal, or this repository.

## How the cipher works

The scribe writes a 19-line Latin sermon preface (*Prothema*) mostly in ordinary Italian gothic minuscule, but disguises 33 key words (plus one expuncted false start on line 16) by substituting geometric signs for ten Latin letters — all five vowels (`a, e, i, o, u`) and five consonants (`b, d, l, p, s`) — while leaving the remaining consonants and standard medieval Latin abbreviation marks (`p̄` = *pre-*, macrons for *m/n/er*, `q` with crossbar = *qui*, `t^o` = *tro*, `q;` = *que*) in clear. The scribe also mixes plain and enciphered forms freely (for instance `s` and `Λ`, `p` and `†`, `b` and `χ`).

Every one of the ten geometric signs is attested at least twice across distinct words (106 matching sign attestations in the table below, excluding the 5 corrupt/slip sign occurrences in W15, W25, and W29 out of 111 total geometric signs in `transcription.txt`):

| Sign | Shape | Plain | Count | Clean examples |
|---|---|---|---|---|
| `V` | downward chevron | `a` | 17 | `u(er)bV` (*uerba*), `c3VAΔ` (*claui*) |
| `χ` | curved X | `b` | 5 | `AT(r)χi` (*uerbi*), `hVχTre(m)` (*haberem*) |
| `⊤` | tau with top-left hook | `d` | 6 | `c+m+⊤A(m)` (*comodum*), `i(n)⊤igTt` (*indiget*) |
| `T` | plain tau | `e` | 17 | `dTΔ` (*dei*), `p+ΛΛT(m)` (*possem*) |
| `Δ` | closed triangle | `i` | 21 | `pΔgri` (*pigri*), `c3VAΔΛ` (*clauis*) |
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

- **Blind second-reader check (AI agent):** A second AI pass examined seven high-resolution crops of f. Xr without seeing the primary transcription or key. It separately derived the exact same 10-sign geometric alphabet, counted the exact same 33 active cipher words (excluding the scribe-expuncted `†̣` on line 16), and agreed on every clean word and every anomaly.
- **Strict count:** Because no contemporary clear witness of this *prothema* is known, every word containing a scribal slip, an overwritten/slashed sign, or a corrupt sequence is counted as a hole: **27 of 33 cipher words (81.8%)** match the key mechanically (or **26 of 33, 78.8%**, if the blotted initial `⊤` of *duplex* on line 1 is excluded). Allowing transparent single-letter slips yields **32 of 33 (97.0%)** readable in context.
- **Statistical validation note:** `validation.tsv` includes unenciphered plain Latin consonants (`plain_*`) alongside the 10 geometric signs so the full word sequences can be scored by `docs/_validate.py` (`z = 7.7` random keys, `z = 10.3` shuffled refit); because permuting `plain_*` letters inflates `z`, a fixed-plain 10-sign permutation control (holding clear letters fixed and permuting only the 10 geometric signs over `{a,b,d,e,i,l,o,p,s,u}`, `n = 2,000` under `la-letters`) was also run and passes cleanly (`real = -742.12`, `null mean = -1270.55`, `sd = 83.54`, `max = -1008.45`, `z = 6.33`, `0/2000` exceedances).
- **Scripts:** `python3 decode.py --check` reproduces `decryption.txt` and checks `words.tsv`; `docs/_replay.py clm28642 --check` confirms zero unmarked emendations.

## Transcription doubts

- `⊤` (L01, W05 `duplex`) - read: `⊤` (`d`); checked: image, decode; initial glyph is heavily overwritten over a smudged correction, though the top-left hook and vertical stem of `⊤` remain visible on the enlarged crop and the remaining five signs (`u p 3 T x` = `uplex`) fix *duplex* under the key established across lines 6–17; excluding W05 gives the image-only figure of 26 of 33 (78.8%) beside the main figure of 27 of 33 (81.8%).
- `?` (L01, W04 `[ultimo]`) - read: unread (`?`, contextual `[ultimo]`); checked: image, decode; crisp `A 3` (`ul`) is followed by a cup/V-like glyph crossed by a long diagonal slash before an ink blot (likely a suspension for *ultimo*, citing Eccl. 12, where the BSB catalogue read *Illud*); counted as a strict hole.
- `Δ̄` (L06, W11 `[predicationis]`) - read: `Δ` with macron (`i(n)`), scribal omission of `+` (`o`); checked: image, decode; enlarged crop clearly shows closed triangle `Δ` under a macron after `t` (contrasting with clean `p(re) ⊤ Δ c V t i + (n)Δ Λ` on L09); counted as a strict hole.
- `Δ` (L09, W15 `[homini]`) - read: `Δ` (`i`), scribal slip for `h`; checked: image, decode; enlarged crop shows an unambiguous closed triangle `Δ` before `+(min) Δ`, yielding `iomini` where context and clear `hōies` on L11 require *homini*; counted as a strict hole.
- `Δ A V` (L15, W25 `[###]`) - read: `Δ A V` (`iua`, unread `[###]`); checked: image, decode; all three geometric signs are crisp on the enlarged crop and mechanically decode to `iua`, a corruption in the unique witness (context calls for *ista* or Tuscan *dua*); counted as a strict hole.
- `a ?` (L16, W27 `[predicare]`) - read: cursive `a` plus unread arch `?` (contextual `[predicare]`); checked: image, decode; enlarged crop shows cursive `a` followed by a two-legged `n`/`Π`-like arch before final `T` instead of plain `r`; counted as a strict hole.
- `Δ̄` (L16, W29 `[caream]`) - read: `Δ(m)` (`im`/`um`), scribal slip for `V(m)` (`am`); checked: image, decode; enlarged crop shows a closed upward triangle under a macron after `c V r T` rather than downward chevron `V`; counted as a strict hole.

## Escalation

- [x] siblings: checked the rest of Munich, BSB, Clm 28642 (index ff. Ir–IXv and following sermon leaves in IIIF manifest `bsb00138536`); f. Xr is the only enciphered passage in the codex, and no second witness of this *prothema* is listed in Handschriftenportal or the BSB catalogue.
- [x] clear-pages: checked the surrounding clear Latin prose on f. Xr and adjacent flyleaves; the clear text supplies the biblical framing (Eccl. 12:11, Jas. 1:5, Jer. 1:6–7) but carries no contemporary key or separate clear copy of the six slipped or corrupt words.
- [x] known-keys: checked Bischoff (1954, no. 61) and the other medieval geometric alphabets in Bischoff's survey; Bischoff no. 61 is known only from Ernst Schulz's incomplete notes on this same manuscript, and no other catalogued key shares this 10-sign set.
- [x] print: searched Hauke (1986, BSB catalogue of Clm 28615a–28786), Bischoff (1954 / 1981), Handschriftenportal, and printed editions of Aldobrandinus de Cavalcantibus; Hauke prints only the incipit and explicit without transcribing the body.
- [x] key-rebuild: verified all 10 geometric signs across all 33 active cipher words and ran a fixed-plain 10-sign permutation control (`n = 2,000`, `z = 6.33`, `0/2000` exceedances); every sign is fixed by 2–21 clean attestations, leaving no unmapped regular signs.
- [x] retry: re-examined all six strict holes (W04, W11, W15, W25, W27, W29) and blotted W05 on enlarged crops in a second blind AI pass; every remaining hole is a scribal slip, corruption, or slashed suspension in the unique witness.

## Remaining gaps

Six of the 33 cipher words fail mechanical decoding on the unique manuscript witness:

- Line 1, W04 (`A 3 ?`, `[ultimo]`) - blocker: illegible; first two signs give `ul`, followed by a cup/V-shape crossed by a long diagonal slash before an ink blot (likely a suspension for *ultimo*, citing Eccl. 12, where the BSB catalogue read *Illud*), and the available BSB scan is grayscale from microfilm; a colour photograph of f. Xr or a second manuscript witness of this *prothema* would settle it.
- Line 6, W11 (`p(re) ⊤ Δ c V t Δ n i Λ`, `[predicationis]`) - blocker: too-short; scribal omission in the unique witness, writing `Δ̄` (closed triangle with macron) after `t` and omitting `+` (`o`), whereas line 9 spells the same word cleanly as `p(re) ⊤ Δ c V t i + (n)Δ Λ`.
- Line 9, W15 (`Δ +(min) Δ`, `[homini]`) - blocker: too-short; scribal slip in the unique witness, writing closed triangle `Δ` (`i`) instead of `h` in `hōi` (matching clear `hōies` on line 11).
- Line 15, W25 (`Δ A V`, `[###]`) - blocker: too-short; crisp ink reads `Δ A V` (`iua`), a scribal corruption in the unique witness where context (*Si enim haberem ___, scilicet bonam uitam et ueram scripturarum notitiam*) calls for *ista* or Tuscan medieval Latin *dua*; another manuscript copy of the *prothema* would settle the intended word.
- Line 16, W27 (`p(re) ⊤ Δ c a ? T`, `[predicare]`) - blocker: too-short; scribal slip or single-occurrence variant in the unique witness, with a two-legged arch resembling `n` before final `T` (`e`) instead of plain `r` and a cursive `a`.
- Line 16, W29 (`c V r T Δ(m)`, `[caream]`) - blocker: too-short; scribal slip in the unique witness, writing a closed upward triangle under a macron (`Δ̄`/`Ā`, mechanically `im`/`um`) instead of `V̄` (`am`), apparently by visual confusion with capital `A`.

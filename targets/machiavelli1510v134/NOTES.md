# Dieci di Balìa → Machiavelli at the French court, cipher letters of August 1510 (catalogue 2911 V/134, 2910 V/125)
Status: in progress. V/134 decoded, not read (single pass); V/125 decoded, not read as an independent reading (17 lines, 21 Dec 2026,
checked against the text already printed in Fachard VI, 2011). Period key identified; its pre-registered
test FAILED the 0.85 threshold (0.660 against a best control of 0.303), so the key is reported as partial.

Contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5 agents.
Images: Biblioteca Nazionale Centrale di Firenze (BNCF), Teca digitale. **No image or derivative is included here**
(BNCF condition: links only). Teca folders: V/134-136 `idr=BNCF0003856980`, V/124-133 `idr=BNCF0003856930`,
key VI/82 via Internet Culturale (oai ...AutografiPalatini:Machiavelli_VI_82).

## 1. Machiavelli's own decipherments do not cover these two letters
I/80 cc. 1-2 ("Decifrato", opening "El papa dopo assai dibactito con cotesta maestà") is about 3,500 letters of clear text;
V/134 has about 650 cipher signs and V/125 about 1,300. Contents differ (I/80: the pope, the cardinal of Auch, Genoa, Marcantonio;
V/134: Giovanni Girolami's arrival, the Venetian galleys). I/80 c. 3r is a letter "de ij di"; I/81 is the decipherment of the
28 July letter (V/150, per the BNCF record). No clear/cipher pair from I/80-I/81.

## 2. The key: BNCF Carte Machiavelli VI/82 c. 2r
Headed "Roma & Francia da scrivere"; endorsed on c. 2v "Cifera a li Oratori di Francia et Roma ... con Francesco Gualterotti et
Luigi della Stufa". Alphabet with homophones (rows 2-4), nulls, syllables ba ... tu, sul/sal/sel, doubles bb ... tt, dictions
(che, come, quando, sempre, et, non, bene, perché, anchora, nostro, nondimeno ...). Transcribed as `key/KEY.tsv`
(label -> plain; labels whose shapes coincide on the sheet are given as a|b, the first value being the decode), frozen
(`key/KEY.sha256`). Learning only on V/124 copy 2 (c. 236r) lines 3-4 against Opere VI (1877) pp. 76-77
(`protocol/learn_124b.txt`): "a Milano sopra a una richiesta fattaci", "mandare le gente nostre in Lombardia la quale".
The modern slip on VI/82 c. 1r is a partial 19th-century transcription of the same table.

## 3. Pre-registered test (one measure) — partial, threshold not met
`protocol/PREREG.md` (SHA-256 in `PREREG.sha256`, frozen before any decoding of the held-out portion).
Held-out: V/131 (c. 248r, "Copia della di Ruberto Acciaiuoli", Dieci to Roberto Acciaiuoli), lines 1-7, 333 signs, two blind
passes (`transcription/T1_V131.txt`, `T2_V131.txt`; final `T_V131_final.txt`, frozen in `protocol/TRANSCRIPTION.sha256`
before the reference was read; the arbitration comment in that file is in French, kept verbatim for the hash).
Reference: printed text, Passerini-Milanesi, *Le opere di Niccolò Machiavelli* VI (1877) p. 89, archive.org OCR
(`leoperediniccol03milagoog`; the right edge of several lines is lost in the OCR), `protocol/ref_V131_opere6_ocr.txt`.
Result (`protocol/MESURE_V131.txt`, re-run with `protocol/rerun.sh`): **score 0.660; best of 200 permuted-key controls
0.303; margin 0.356 -> PARTIAL; the 0.85 threshold is not met.** The decode carries the printed sense ("in corte al
Machiavello et a Milano al Pandolfino ... et sempre ... in Lombardia ... replicheremo ... dal Machiavello ... facilmente"),
so the system is right; the loss is in the transcription.

Limits: Teca images are about 900 px wide; the two blind passes agree on only 0.64 of the signs; several glyph pairs of the
table (su/ta bb/66, la/ri theta, ga/pa, to/s, so vs a+a) cannot be told apart at that size. Higher-resolution reproductions
of V/134, V/125, V/124 and V/131 have been asked for; with them, a second measure on a fresh portion (V/124 copy 1, V/127 or
V/129, all printed) would settle the key.

## 4. V/134 (catalogue 2911), 17 Aug 1510 — decoded, not read
`reading/V134_reading_in_part.md` (single pass, decoded in part): Giovanni Girolami's arrival (in cipher), the Venetian galleys,
"in porto et da Genova", "l'armata", "da Roma ... intendiamo che", lances, Marcantonio [Colonna], troops. Only Giovanni Girolami is secure (about two of 152 cipher words). The earlier 30% estimate included conjectures.

## 5. V/125 (catalogue 2910), "Summario di l(ette)ra de 18 di", 22 Aug 1510 — not decoded at this date (17 Nov 2026; see the sections of 3 and 21 Dec)
Hypothesis only: V/125 is enclosed with V/124 of 22 Aug, which opens "Scrivemoti a di xviij per via di Milano"; it may be a
ciphered summary of the Dieci letter of 18 Aug 1510 printed in Opere VI pp. 72-74. Not tested.

## Prior work checked (17 Nov 2026)
PRs and issues of this repository (2910, 2911, Machiavelli; issue #590 is lead 1549, Luppi); targets/ and research/
(wave 17 sweep notes); Opere VI (1877) searched for 17 Aug and the summary of the 18th (not printed); Tommasini II.2 p. 1356
only lists them. Not checked: Bertelli, *Legazioni e commissarie* (1964), the Edizione Nazionale *Legazioni*, ASF Dieci di
Balìa missive registers.

## Published decipherments identified on 19 November 2026

Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), prints both passages.
- [V/134, document 270, p. 493](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4386) (the letter starts at np-4386; the cipher passage starts at np-4389)
- [V/125, document 276, pp. 505–507](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4533)

The 17 November decode was made before the edition was identified. A later comparison reported in PR #753 found 59% of letters in agreeing runs of at least three, against at most 7% in shuffled decodes. The printed text gives che where the provisional decode had come, and 300 where it proposed an unspecified number of thousands.

## V/125 check of 3 December 2026 (catalogue 2910)
- The leaf is BNCF Carte Machiavelli V/125, c. 252r, Teca image `idr=BNCF0003856940` (909 x 1266 px; no larger size offered by the viewer): clear heading "Summario di lra d'18 di", 14 cipher lines, then four lines ending "Bn valn Ex Palatio Florentie die 22 Augusti 1510".
- Printed text: Fachard (2011), document 276, fetched from portalemachiavelli.it: the Dieci's summary of their letter of the 18th (thanks to the King, Pierfrancesco Tosinghi sent as orator to Rome on 14 August, the reply to Chaumont's herald on the troops for Lombardy, the Ferrara campaign, doubts about the Pope). This settles the open question in section 5: the summary is the letter of 18 August, and it is already published.
- Opening checked by eye on the 3x crop: theta (la), rr (so), y (ma), aa (di), 9 (qua) agree with "La somma di quanto". Then measured on lines 1-3 (see below).
- Measured (`transcription/T_V125_l1-3.txt`, hash in `T_V125.sha256`; `protocol/measure_v125.py`, output `protocol/MESURE_V125.txt`): 149 signs of lines 1-3, one pass, made after the printed text was read (not blind), decoded with KEY.tsv: 23.0% of 187 decoded letters lie in runs of 3+ that agree with Fachard's text, against a median 7.0% and maximum 13.4% over 200 shuffled-token controls. The system is the right one; the transcription is too uncertain to count as a reading. Result: partial, far from the 95% read bar.
- (Note of 21 Dec 2026: the transcription and the comparison of the whole leaf have since been made, see the next section.) Not done: transcription of lines 4-18 and a scored comparison of the whole leaf. Blocker: the 909 px image (the two earlier blind passes on V/131 agreed on 0.64 of signs); a higher-resolution copy from BNCF or Internet Culturale would be needed. The catalogue entry 2910 still lists the leaf as undeciphered and should be corrected to point to Fachard document 276.

---

## V/125 (catalogue 2910) — Full 17-line transcription, mechanical decode, and collation (Jakub Frąckiewicz / KubaFracek, 21 Dec 2026)

*Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro.*

**Scope and coordination:** This section expands only **V/125 (catalogue 2910, BNCF Carte Machiavelli V/125 f. 252 / 5r, 22 August 1510)**. All existing V/134 files, `key/KEY.tsv`, `key/decode.py`, `key/KEY.sha256`, and `protocol/*` remain untouched (V/134 is under review in PR #2614). No BNCF images or derivatives are committed; image viewer link: [BNCF0003856940](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003856940&azione=showImg) (909 × 1266 px).

**Not blind / honest provenance:** Prior EXP18–19 tables (86 local labels derived from V/136 5r/7r/7v and V/130 14r) were frozen before locating Fachard VI (2011) doc. 276. During EXP20, **Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), [doc. 276, §§3–8, pp. 505–507](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4533)** and BNCF **VI/82** ([2r writing key](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858592&azione=showImg), [3r names](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858594&azione=showImg), [3v reading key](https://teca.bncf.firenze.sbn.it/ImageViewer/servlet/ImageViewer?idr=BNCF0003858595&azione=showImg)) were consulted for the crosswalk and review. This is **not** a blind or ciphertext-only claim.

### Files added for V/125
- `transcription/V125_full_l1-17.txt` — full 17-line sign-by-sign transcription (**707 tokens**, 94 distinct labels, EXP20 post-review labels).
- `key/V125_key_map.tsv` — exact local-label mapping against `key/KEY.tsv`, including the 3 `VI/82 c. 3r` nomenclator additions below and `tri={d/cc}`.
- `key/decode_v125.py` — deterministic replay script (`python key/decode_v125.py key/V125_key_map.tsv transcription/V125_full_l1-17.txt`).
- `reading/V125_decoded_raw.txt` — unedited mechanical replay output (13 `{d/cc}` forks and line 14 `[?ink]` preserved verbatim).
- `reading/V125_reading_it.md` — coherent Italian reading with `[?word]` markings (268/284 unmarked, 94.37%; 258/284 if every word with a `{d/cc}` fork is excluded).
- `reading/V125_translation_en.md` — full English translation with matching `[?word]` markings and historical summary.
- `WORKLOG.md` — chronological log including Brice Dudout's entries and KubaFracek's EXP18–20 expansion.

### VI/82 c. 3r nomenclator notes (absent from `key/KEY.tsv`, which covers c. 2r only)
- `32` -> `re` (king of France; `VI/82 c. 3r` nomenclator; witness `V/136:8`). Note: article omitted in expansion.
- `43` -> `papa` (the pope; `VI/82 c. 3r` nomenclator; witnesses `V/130:7`, `130:18`, `V/136:17`). Note: article omitted in expansion.
- `3name` -> `ciamonte` (Chaumont; `VI/82 c. 3r` Ciamonte, correction by numeral 3; the marks before `3` are obscured in the 909 px image).

### Quantitative comparison against Fachard VI (2011) doc. 276 (1,223 normalised characters)
(Review of PR #2986, 21 Dec 2026, AI agent: the 78 edits, the 707 groups and the 268 of 284 unmarked words were recomputed here. The 199,
984 and 124 figures are the contributor's record; their files are not in the repository: the frozen EXP19 key and decode, the shuffle script
and the crosswalk decode.)
- **Frozen EXP19** (before locating doc. 276): **199 edits (83.73%)**, vs best of 200 shuffled EXP19 keys = **984 edits** (`at_least_as_good = 0`).
- **VI/82 global crosswalk** (EXP20): **124 edits (89.86%)**, 20 unknown chars.
- **After visual and textual review** (EXP20, `reading/V125_decoded_raw.txt`): **78 edits (93.62%)**, 14 unknown chars, 707 groups.
- Catalogue entry 2910 is closed on Fachard VI, doc. 276 (review round 21, 21 Dec 2026): the text was in print, and this section is a transcription and check of it, not a new reading.

## Transcription doubts

V/125 (EXP20, 909 × 1266 px BNCF Teca image):
- **13 triangular `{d/cc}` forks (`tri`):** lines 2 (`aloa{d/cc}ordo` → *cc*, `ntia{d/cc}con` → *d*, `con{d/cc}urre` → *d*), 3 (`ntoa{d/cc}adev` → *cc*; two Italian models split `d`/`cc`), 4 (`orea{d/cc}roma` → *d*), 8 (`onoa{d/cc}ordi` → *d*, overriding both models which preferred `cc` for syntax *ad ordine*; `ecio{d/cc}o` → *cc*), 9 (`dare{d/cc}uaco` → *d*, `eloa{d/cc}ordo` → *cc*), 14 (`unia{d/cc}visi` → *d*), 15 (`ilsu{d/cc}esso` → *cc*), 17 (`sipo{d/cc}ubit` → *d*, `saea{d/cc}ogni` → *d*). Retained verbatim as `{d/cc}` in the raw mechanical output.
- **L1 (`y p`, `Q`):** raw gives `somaadi` (*somma*) with single `m` and extra `a`; `9`-like tail read as `qua`. `po` in *dispositione* across L1–2 supplied from context.
- **L2 (`hh`, `g`, `Aplus`):** tall double arches resemble `su`; ambiguous vowel tentatively `g` (`e`); residual *essore* edited to *essere*.
- **L3 (`hook`, `Q`):** raw `hook` still decodes as `non` (reversing the sense; compare Fachard 273 §8, dispatch of 18 August, which supports a positive statement).
- **L4 (`?ppStar` → `tt`):** overwritten pair with an addition above before `ma`; *n* in *Francesco* is editorial.
- **L6 (`Oplain 3name IX`):** marks before `3` on *Ciamonte* obscured; raw *donote* edited to *dovute* using 271 §4.
- **L7 (`?u` → `loop`):** crossed loop resembles `si` at line end.
- **L8 (`yb four`, `X4 two`):** compare `B` and `G` series on VI/82 2r; dotted cross and low zigzag before *erebbono* read as `me` and `tt`; L8–9 *occoreva* lacks one `r`.
- **L11 (`?4` → `tail`):** barred `q` supports *securtà*; raw *liquapao* remains problematic and supplies *quali se* after *li*.
- **L12 (`?x` → `y1 e`):** upper stroke before `te` suggests a ligature; *vario* edited to *varie*.
- **L13 (`?p` → `shortPhi`):** loop with short downstroke before `arch` supports *più*; raw *poi* interpreted as *puoi*.
- **L14 (`?ink`):** three `q`-like strokes (`qq q`, suggesting *nn* + *o*) precede a dense ink cancellation. The deleted strokes are not deciphered and are excluded from word counts.
- **L16 (`box Q`, `Q 8 A`):** both share a lower stroke; `A` after the second `8` favours `ba`.
- **L17 (`wide3`):** broad 3-form yields *po*, edited to *può*.

## Remaining gaps

- **V/125 line 14 cancellation (`[?ink]`):** obscured/crossed-out ink after `qq q` cannot be read from the 909 × 1266 px image.
- **V/125 13 `{d/cc}` triangular forks (`tri`):** shape ambiguity between `D` (`d`) and `d_cc` (`cc`) is unresolved at 909 px; kept explicit in raw decode.
- **V/125 `3name` (`Ciamonte`, L6):** marks before numeral `3` are obscured at 909 px.
- **V/125 post-review status:** text-informed collation (not blind) reaches 268/284 unmarked words (94.37%), slightly below the 95% read bar; `outcome.class` remains `"not read"` pending maintainer review and grading.
- **V/134:** the plaintext is in print (Fachard VI, doc. 270), so this is an existing decipherment. Brice Dudout aligned the frozen
  VI/82 decode with it after the event (PR #2614, 18 Dec 2026): 416 of 689 letters (60.4%) in agreeing runs of three or
  more, against a median of 7.3% and a maximum of 12.3% in 100 shuffled controls; 62 of 149 words (41.6%) agree in full. The
  print gives sign `pe` = vi, `r0` = gi or ua, `bb` = ta as often as su, and `r` also = g. In clear on the sheet: che, xv, 300.
  These figures are from the thread and were not rerun; `key/KEY.tsv` is not changed.

## Escalation

- **Higher-resolution BNCF imaging:** Request high-resolution scans (≥ 2,000 px) of BNCF Carte Machiavelli **V/125 (f. 252)** and **VI/82 (c. 2r–3v)** to separate `tri` (`d`/`cc`), `3name`, and inspect the line 14 cancellation (`[?ink]`).
- **Catalogue correction:** done in review round 21 (21 Dec 2026): entry **2910** points to Fachard VI (2011), doc. 276, pp. 505–507, and to this 17-line collation.


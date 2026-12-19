# Dieci di Balìa → Machiavelli at the French court, cipher letters of August 1510 (catalogue 2911 V/134, 2910 V/125)
Status: V/134 decoded, not read (single pass); V/125 not decoded. Period key identified; its pre-registered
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

## 5. V/125 (catalogue 2910), "Summario di l(ette)ra de 18 di", 22 Aug 1510 — not decoded
Hypothesis only: V/125 is enclosed with V/124 of 22 Aug, which opens "Scrivemoti a di xviij per via di Milano"; it may be a
ciphered summary of the Dieci letter of 18 Aug 1510 printed in Opere VI pp. 72-74. Not tested.

## Prior work checked (17 Nov 2026)
PRs and issues of this repository (2910, 2911, Machiavelli; issue #590 is lead 1549, Luppi); targets/ and research/
(wave 17 sweep notes); Opere VI (1877) searched for 17 Aug and the summary of the 18th (not printed); Tommasini II.2 p. 1356
only lists them. Not checked: Bertelli, *Legazioni e commissarie* (1964), the Edizione Nazionale *Legazioni*, ASF Dieci di
Balìa missive registers.

## Published decipherments identified on 19 November 2026

Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011), prints both passages.
- [V/134, document 270, p. 493](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4389)
- [V/125, document 276, pp. 505–507](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4533)

The 17 November decode was made before the edition was identified. A later comparison reported in PR #753 found 59% of letters in agreeing runs of at least three, against at most 7% in shuffled decodes. The printed text gives che where the provisional decode had come, and 300 where it proposed an unspecified number of thousands.

## V/125 check of 3 December 2026 (catalogue 2910)
- The leaf is BNCF Carte Machiavelli V/125, c. 252r, Teca image `idr=BNCF0003856940` (909 x 1266 px; no larger size offered by the viewer): clear heading "Summario di lra d'18 di", 14 cipher lines, then four lines ending "Bn valn Ex Palatio Florentie die 22 Augusti 1510".
- Printed text: Fachard (2011), document 276, fetched from portalemachiavelli.it: the Dieci's summary of their letter of the 18th (thanks to the King, Pierfrancesco Tosinghi sent as orator to Rome on 14 August, the reply to Chaumont's herald on the troops for Lombardy, the Ferrara campaign, doubts about the Pope). This settles the open question in section 5: the summary is the letter of 18 August, and it is already published.
- Opening checked by eye on the 3x crop: theta (la), rr (so), y (ma), aa (di), 9 (qua) agree with "La somma di quanto". Then measured on lines 1-3 (see below).
- Measured (`transcription/T_V125_l1-3.txt`, hash in `T_V125.sha256`; `protocol/measure_v125.py`, output `protocol/MESURE_V125.txt`): 149 signs of lines 1-3, one pass, made after the printed text was read (not blind), decoded with KEY.tsv: 23.0% of 187 decoded letters lie in runs of 3+ that agree with Fachard's text, against a median 7.0% and maximum 13.4% over 200 shuffled-token controls. The system is the right one; the transcription is too uncertain to count as a reading. Result: partial, far from the 95% read bar.
- Not done: transcription of lines 4-18 and a scored comparison of the whole leaf. Blocker: the 909 px image (the two earlier blind passes on V/131 agreed on 0.64 of signs); a higher-resolution copy from BNCF or Internet Culturale would be needed. The catalogue entry 2910 still lists the leaf as undeciphered and should be corrected to point to Fachard document 276.

## 17 December 2026 — Catalogue 2911, identifying V/134 in the edition

The [catalogue brief](https://cyphersolver.com/solve/2911.html) still asks whether the letter was printed.
The answer recorded here on 19 November can be checked from the
[start of document 270](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4386)
in Niccolò Machiavelli, *Legazioni, commissarie, scritti di governo*, VI, 1507–1510,
ed. Denis Fachard (Rome, Salerno, 2011), p. 493. The earlier link starts at §4, after the first cipher passage.

| Paragraphs in the edition | Evidence for BNCF Carte Machiavelli V/134, f. 1r (old 230r) |
| --- | --- |
| §§1–3 | The addressee is Machiavelli. The letter of the 10th sent through Pandolfini precedes Girolami’s arrival. Compare the opening and line 2 in the [first pass](reading/V134_reading_in_part.md). The edition has *Giovan* where the first pass reads *Giovanni*. |
| §§4–6 | Fifteen Venetian galleys at Civitavecchia, news from Genoa about the French fleet, then a lack of news from Rome. Compare lines 3–7. |
| §§7–9 | The Duke of Urbino returned to Bologna with 300 lances and 3,500 infantry. The Dieci report competing explanations for his move, then place Marcantonio in Sienese territory. Compare lines 7–13. |
| [§§10–12](https://www.portalemachiavelli.it/testi/6-legazioni-commissarie-scritti-di-governo-1507-1510/#np-4395) | The farewell, Florence dateline of 17 August 1510 and subscription of the Dieci close the letter. Document 271 begins a separate copy addressed to Pandolfini in Milan. |

For the catalogue, record **existing decipherment** and retain V/134 as a known-plaintext test.
The comparison identifies the document. It does not establish a sign-by-sign match or a new token score.
The [earlier work](https://github.com/dbourdeau/cyphersolver/pull/753) remains **decoded, not read**.
See the [work log](WORKLOG.md) for the source check by BenHammersley with Codex (GPT-6).

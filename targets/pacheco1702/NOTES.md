# Sousa Pacheco to Luís da Cunha, The Hague, 21 April 1702

Numbers, letters and letter pairs encode a homophonic alphabet with higher whole-word codes. The alphabet was fitted on PDF 6L–7L with a Portuguese letter model. Two fits agreed. A null-capable fit deleted necessary letters and was discarded.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 176, ff. 1r–4r](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0176_md.pdf#page=5), 21 April 1702 | 250 | [Reading](letters/17020421/reading.md) | [Translation](letters/17020421/translation.md) |

## Tests and counts

The unchanged key gave 148 strict words on the fit pages and 92 on reserved 7R–8L. The planted recovery scored 843/844 letters. Zero of 1,000 fixed-key shuffles matched either segment. The independent sample agreed on 101/114 groups before adjudication. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. The share of each whole letter that reads is measured under Remaining gaps. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

## Transcription doubts

- 7R17.2, 7R18.9 and 7R19.7 - read: 101, 33 and 30; checked: image, decode, independent transcription. These give teria, pencionario and dispor.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. Reinspection of the reserved folio supports 101 at 7R17.2, 33 at 7R18.9 and 30 at 7R19.7. Two q/d readings remain unresolved.

## Remaining gaps

Whole letters: 250 of 312 word slots are strict words (0.801). The word table divides every cipher group of each letter into word slots, and `replay.py` measures the share. Per letter: 21 April 1702: 250 of 312. This is a lower bound: a word that reads only with a value settled after the test counts as a hole.

- Code groups without a value: 16 word slots (higher whole-word codes such as 120 and 126) - blocker: open-codes; no key or decipherment has been found. Pacheco’s other letters to Cunha, BNP COD. 8580 (1702, 103 signed originals) and COD. 6687//3 (1700–01), may use the same table; they are not digitised.
- Doubtful signs: 11 word slots, including the two unresolved q/d readings - blocker: needs-physical-access; checked against the scan, the decode and the independent sample; the public PDF is the only image.
- Spelling outside the accepted list under the frozen key: 35 word slots - blocker: no-key-material; the values were retried at every occurrence; a clear copy or a sibling letter in the same table (BNP COD. 8580, COD. 6687//3) would settle them, and neither is online.

## Escalation

- [x] siblings: the leaves of Azul 176 around the letter were opened; no decipherment. Pacheco’s letters to Cunha in the BNP were found in the catalogue (11 December 2026): COD. 8580, The Hague 1702, 103 signed originals (bad condition, access by authorisation), and COD. 6687//3, 1700–01, 80 documents (microfilm F. 3546 in Lisbon). Neither is digitised. DECODE has no record.
- [x] clear-pages: the clear passages of the letter itself were read; Alves (2014) summarises them and leaves the cipher unread.
- [x] known-keys: the other tables of the Cunha correspondence in the Academia (Foyos, the two Brochado tables, the Infante) are different keys. The Portuguese tables known elsewhere are later or belong to other correspondents and could not be tried: BNP COD. 4418, ff. 16–23 (Tarouca, 1707–09), is not digitised; the British decipherers’ Portuguese tables in BL Add MS 32301 (DECODE 7832, 1725; 7837, Cunha at The Hague, 1735) show no public images.
- [x] print: Alves 2014 (thesis, appendix C), Peres 1931, DECODE, George Lasry’s lists and Cryptiana; see PRIOR_ART.md.
- [x] key-rebuild: two fits on PDF 6L–7L agreed; a fit allowing nulls deleted necessary letters and was discarded.
- [x] retry: the doubtful groups were rechecked against the scan; reinspection supports 101, 33 and 30 at 7R17.2, 7R18.9 and 7R19.7; two q/d readings stay open.

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Some tools refuse the Academia’s TLS certificate (it has been reported as revoked; on 11 December 2026 curl reported an incomplete certificate chain), so a scripted download of these PDFs can fail where a browser opens them. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/pacheco1702/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py pacheco1702 --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py pacheco1702` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

[Earlier readings and edition checks](PRIOR_ART.md).

## Review updates (24 Dec 2026)

- Promoted 6 scan-verified historical Portuguese spellings whose signs are all crisp under `PHASE1_FROZEN_KEY.json`: `desobrigace` (`g78`), `comdisois` (`g92`, `g1287`), `resois` (`g327`), `asigurou` (`g395`), `comceruar` (`g930`).
- Applied 7 reviewed word-boundary revisions on pre-correction `audit-transcription.tsv`: `g210` `em tender -> emtender` (-1 slot), `g515` `asv[57?]sas -> as + v[57?]sas` (+1 strict, +1 slot), `g545` `desobrigariamos -> desobrigariam + os` (+1 strict, +1 slot), `g684` `asi ro -> asir + o` (0 net), `g1139` `se mos -> sem + os` (0 net), `g1172` `peraa -> pera + [a]` (+1 slot), and `g1358` `achaise -> achais + e` (+2 strict, +1 slot). Total pre-correction strict count: **250 of 312 (80.1%)**.
- Recorded interlinear `10` at `7R16` position 9 (`1? -> 1 10`, *falado*, confirmed on the scan) in `corrections.tsv`, `transcription.tsv`, `decryption.tsv`, and `validation.tsv` (1,382 cipher tokens; `g1095` remains uncounted in pre-correction `words.tsv` per the `audit-transcription.tsv` convention).
- `7R17` position 2 (*materia*, `g1105`) stays uncounted (`strict=0`) due to the heavy ink blot on the scan; `g831` `ueria` stays `strict=1` after scan confirmation of all five signs.

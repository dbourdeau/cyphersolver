# Brochado to Luís da Cunha from Paris, 1701 (second cipher)

An irregular numerical alphabet with homophones and larger whole-word codes. The fit used 13 and 20 April 1701. Only the latter training letter and the reserved June letter have readings included here. A marginal reference to the Marquis of Cascais is uncertain.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 554, ff. 54–55](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=57), 20 April 1701 | 30 | [Reading](letters/17010420/reading.md) | [Translation](letters/17010420/translation.md) |
| [Azul 554, ff. 73–74](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=76), June 1701 (day unclear) | 8 | [Reading](letters/170106xx/reading.md) | [Translation](letters/170106xx/translation.md) |

## Tests and counts

The plant gave 188/189 correct. The June reserve mapped 43/44 groups and beat all 1,000 fixed-key controls. An independent transcription of previously unseen lines agreed on 113/113 groups. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. The share of each whole letter that reads is measured under Remaining gaps. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

## Transcription doubts

- 78 (58L, final run) - read: 78; checked: image, decode, independent transcription. The 8 is overwritten. The final 34 was retained after inspection.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. Cipher ganha lacks the expected infinitive ending on 20 April. The day of the June letter and the marginal identification of its cipher remain uncertain.

- 8 (57R line 1, 10th group, the g of `[?ganha]`) - read: 8 (g); checked: image, decode, transcription; Brice Dudout's blind transcription from the 300 dpi render (issue #2523, 16 Dec 2026, with AI agents) reads it as an 8, or just possibly a 3; the decode 8 18 67 24 18 = g-a-n-h-a gives the word, and no group stands for an r before *tempo*, so the reading stands.

Verification by Brice Dudout (issue #2523, 16 Dec 2026, with AI agents): PDF p. 57R, all 7 cipher lines,
transcribed from the 300 dpi render with the key read first: 72/72 groups and 13/13 words agree with
`letters/17010420/`. The 8 of line 1 above is the only doubt, and it is graphic. 58L not checked.

## Remaining gaps

Whole letters: 38 of 41 word slots are strict words (0.927). The word table divides every cipher group of each letter into word slots, and `replay.py` measures the share. Per letter: 20 April 1701: 30 of 32; June 1701: 8 of 9. This is a lower bound: a word that reads only with a value settled after the test counts as a hole.

- Code groups without a value: 3 word slots (229 on 20 April; 232 on 20 April and in June) - blocker: open-codes; whole-word codes. No key for this table was found in DECODE or the BNP catalogue; the marginal attribution to the Marquis of Cascais is uncertain, and no Cascais key was found.

## Escalation

- [x] siblings: the Azul 554 letters around these were opened; the fit used 13 and 20 April 1701 and the June letter was held out. Brochado’s Fonte Arcada table (brochado1701a) is a different key. DECODE has no record for these letters.
- [x] clear-pages: the clear text around each cipher run was read; none is a decipherment. Brochado’s online register, BNP COD. 253, begins in February 1702, after these letters.
- [x] known-keys: the Fonte Arcada table does not fit this cipher. The Portuguese tables known elsewhere are later or belong to other correspondents and could not be tried: BNP COD. 4418, ff. 16–23 (Tarouca, 1707–09), is not digitised; the British decipherers’ Portuguese tables in BL Add MS 32301 (DECODE 7832, 1725; 7837, Cunha at The Hague, 1735) show no public images.
- [x] print: Dória 1944 (pp. 1–158 checked by date and passage), Morel-Fatio 1892, DECODE, George Lasry’s lists and Cryptiana; see PRIOR_ART.md.
- [x] key-rebuild: the alphabet was fitted on 13 and 20 April 1701 and frozen; the June letter tested it unchanged (43 of 44 groups).
- [x] retry: the doubtful signs were rechecked against the scan and the decode; the independent transcription agreed on 113 of 113 groups.

Checks asked for in the review of 11 December 2026:

- BnF Portugais 18, ff. 60–101 (67 copied Brochado letters, 1698–1702): not compared. The volume is not digitised and Gallica blocked our search (PRIOR_ART.md).
- Clear copies in Lisbon: BNP COD. 9595–9599 (copies of Brochado’s Paris letters, 1695–1704) are on microfilm in the Lisbon reading room only. They are the next check (PRIOR_ART.md).

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Some tools refuse the Academia’s TLS certificate (it has been reported as revoked; on 11 December 2026 curl reported an incomplete certificate chain), so a scripted download of these PDFs can fail where a browser opens them. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

## Reproduce the checks

Run `python3 targets/brochado1701b/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py brochado1701b --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py brochado1701b` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The repository language-model test pools the 20 April and June passages. The separate June transfer result uses the unchanged training key.

[Earlier readings and edition checks](PRIOR_ART.md).

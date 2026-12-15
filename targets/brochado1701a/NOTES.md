# Brochado to Luís da Cunha from Paris, 1701–1702 (Fonte Arcada cipher)

A numerical alphabet dominated by steps of five, with larger codes for unresolved names or powers. The March and April 1701 passages supplied the training signs. A letter of 13 April identifies the cipher previously used as that of the Viscount of Fonte Arcada. Later image and word checks supplied the readings 51=l and 31=b.

| Manuscript | Strict words | Portuguese | English |
|---|---:|---|---|
| [Azul 554, ff. 42–43](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=45), 30 March 1701 | 17 | [Reading](letters/17010330/reading.md) | [Translation](letters/17010330/translation.md) |
| [Azul 554, ff. 46–47](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=49), 6 April 1701 | 25 | [Reading](letters/17010406/reading.md) | [Translation](letters/17010406/translation.md) |
| [Azul 554, ff. 225–226](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=228), 26 April 1702 | 9 | [Reading](letters/17020426/reading.md) | [Translation](letters/17020426/translation.md) |
| [Azul 554, ff. 272–273](https://biblioteca.acad-ciencias.pt/pacweb/files/ma0554_md.pdf#page=275), 31 July 1702 | 10 | [Reading](letters/17020731/reading.md) | [Translation](letters/17020731/translation.md) |

## Tests and counts

The planted alphabet gave 202/204 correct. On 26 April and 31 July 1702 the frozen fit mapped 46/50 and 49/49 groups. Zero of 1,000 fixed-key controls matched either held-out score. Independent image transcription agreed on 59/59 groups. The blind transcriptions, their comparison and the original control scores are in [evidence](evidence/). The key freezes were local. No external timestamp is claimed.

Strict words exclude the original clear writing. They count accepted historical spellings on specified sign alignments, under the key available for the test. The share of each whole letter that reads is measured under Remaining gaps. Each words.tsv gives the 1-based position in the numerical or mixed-sign stream, span length, earlier segmented reading, audit output and decision. For a passage with corrections, positions refer to audit-transcription.tsv. The accompanying transcription.tsv and decryption.tsv give the reviewed signs and literal key output by scan line. An index after a slash numbers the field on a line divided by clear text. Italics mark clear context where supplied. Editorial punctuation and accents are modern. Square brackets mark unresolved codes, damaged text and repairs. See the per-letter basis.json for key versions.

## Transcription doubts

- 16 (46L, final cipher run) - read: 16, apparent overwriting retained; checked: image, decode. The mark does not establish a replacement numeral.

[Doubtful manuscript signs](doubts.tsv) lists each unresolved marked group by document, scan line and position. A question mark remains where the image does not settle a sign. A damaged group can stand for more writing than is visible. No inferred code expansion earns a strict word. The review reads 31=b in bombas and boa. Unseen values 61=q and 91=z remain tentative. The final run on 30 March contains an apparent correction to 16.

## Remaining gaps

Whole letters: 61 of 75 word slots are strict words (0.813). The word table divides every cipher group of each letter into word slots, and `replay.py` measures the share. Per letter: 30 March 1701: 17 of 23; 6 April 1701: 25 of 28; 26 April 1702: 9 of 13; 31 July 1702: 10 of 11. This is a lower bound: a word that reads only with a value settled after the test counts as a hole.

- Code groups without a value: 8 word slots (the larger codes for names or powers, such as 139, 166, 169 and 170) - blocker: open-codes; the Fonte Arcada key has not been found (see Escalation); a value guessed from context would still count as a hole.
- 26 April 1702: 61 and 91, in que and dezeia, unseen in the training letters (tentatively q and z) - blocker: no-key-material; two occurrences only; a clear copy or the key would confirm them.
- Spelling under the frozen table: 4 word slots (liga twice and bombas, which read with 51 = l and 31 = b found after the fit, and one word on 31 July 1702) - blocker: no-key-material; 51 = l and 31 = b rest on these same letters; a clear copy (BNP COD. 9595–9599 or BnF Portugais 18) or the Fonte Arcada key would let them count.

## Escalation

- [x] siblings: the Azul 554 letters around these were opened; the letter of 13 April 1701 names the cipher previously used as the Viscount of Fonte Arcada’s. Brochado’s second table (brochado1701b) is a different key. DECODE has no record for these letters.
- [x] clear-pages: Brochado’s register BNP COD. 253 (Paris, February 1702 to 1704, online) has no letter of 26 April 1702, and its 31 July 1702 letter is a different text; the 30 July letter gives the neutrality context and mentions a cipher dispatch of 25 April.
- [x] known-keys: no Fonte Arcada key was found (details below). The Portuguese tables known elsewhere are later or belong to other correspondents and could not be tried: BNP COD. 4418, ff. 16–23 (Tarouca, 1707–09), is not digitised; the British decipherers’ Portuguese tables in BL Add MS 32301 (DECODE 7832, 1725; 7837, Cunha at The Hague, 1735) show no public images.
- [x] print: Dória 1944 (pp. 1–158 checked by date and passage), Brasão 1932, Morel-Fatio 1892, DECODE, George Lasry’s lists and Cryptiana; see PRIOR_ART.md.
- [x] key-rebuild: the alphabet was fitted on March and April 1701 and frozen; later image and word checks gave 51 = l and 31 = b; 61 = q and 91 = z remain tentative.
- [x] retry: the doubtful signs were rechecked against the scan and the decode; the independent transcription agreed on 59 of 59 groups.

Checks asked for in the review of 11 December 2026:

- BnF Portugais 18, ff. 60–101 (67 copied Brochado letters, 1698–1702): not compared. The volume is not digitised and Gallica blocked our search (PRIOR_ART.md).
- Clear copies in Lisbon: BNP COD. 9595–9599 (copies of Brochado’s Paris letters, 1695–1704) are on microfilm in the Lisbon reading room only. They are the next check (PRIOR_ART.md).
- Fonte Arcada key: not found. A.T. 229//1–3, COD. 4419 (with its twin COD. 6441) and COD. 4417 are not online and need a visit; COD. 4417 could not be identified in the online catalogue (PRIOR_ART.md).

## Sources and credit

Academia das Ciências de Lisboa, Biblioteca, Manuscritos, Série Azul. The links above open the public scans. Some tools refuse the Academia’s TLS certificate (it has been reported as revoked; on 11 December 2026 curl reported an incomplete certificate chain), so a scripted download of these PDFs can fail where a browser opens them. Craig Vander Galien directed the work with Codex, Claude and Gemini and takes responsibility for the readings.

Images: the Academia’s rules for images (Regulamento de obtenção e utilização de imagens, 2 November 2023) require prior authorisation for any use and forbid altering the original, so the write-up page carries no crop of the cipher (checked 11 December 2026).

## Reproduce the checks

Run `python3 targets/brochado1701a/replay.py` from the repository root to check every published line and strict word. Run `python3 docs/_replay.py brochado1701a --check` to compare the earlier diplomatic word segmentation with its source signs and alignment key. This second command checks the transcribed words. It does not assess the English or supply a manuscript word division. `python3 docs/_validate.py brochado1701a` runs the repository’s separate Portuguese language-model test on the signs in validation.tsv.

The two reserved 1702 passages alone are too short for that last test. Its pooled sample includes the two training letters and both reserved passages. The separate 1,000-control results above use only the reserved letters where indicated.

[Earlier readings and edition checks](PRIOR_ART.md).

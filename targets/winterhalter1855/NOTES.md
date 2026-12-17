# Catalogue 787 • An A–I cipher legend on a reproduction of Florinda

**Key recovered. Under the README word rule, 15 of 27 words are clean (55.6%).** Twelve words contain at least one bracketed letter. The provisional submission is *decoded, not read*. The maintainers will set the catalogue class.

**Method — key recovered from ciphertext-only.** The A–I hypothesis used adjacent material. Friedman's worksheet on p. 8 supplied the order of the line starts. It supplied no plaintext for the key search. The Compiègne names were known beforehand. The search did not use them as cribs. No holdout was registered.

The nine marginal groups index a list that appears to name the Empress and eight ladies of her court. English titles occur alongside French forms. The wording is irregular, the third identification is particularly uncertain and the writer and date are unknown.

## Source and context

William F. Friedman Collection, George C. Marshall Foundation, Item 1040. The supplied 13-page scan contains the two lower blocks on pp. 1–2, the entire reproduction on p. 3, details of the three margins on p. 4 and working sheets on pp. 5–13. Pages refer to the supplied PDF. The picture is *Florinda*, closely matching a crop of an [Eichens engraving](https://oldgravura.ru/uploads/files/1-odinochnye/22983.jpg). Its [publication history](https://d2aohiyo3d3idm.cloudfront.net/publications/virtuallibrary/0892365366.pdf#page=239) includes proofs preceding the April 1858 edition. The date of the print cannot date the writing. The signature is too faint to name an author.

**Publication status.** The Foundation supplied the scans for personal research only. The [library FAQ](https://www.marshallfoundation.org/research-library/library-faqs/) describes written approval for publication of material for which the library controls copyright. It does not expressly address our numeric transcription. Permission to publish or redistribute that transcription remains unconfirmed. This submission contains no archive images, facsimiles or private correspondence.

The [earlier investigation](pre_scan.md) selected Winterhalter’s 1855 group portrait from the Vizetelly extract. That identification was wrong for the image. The **names** do fit the [Compiègne portrait, MMPO 941](https://compiegne-peintures.fr/notice/notice.php?id=611). Both compositions are [related](https://smarthistory.org/fashion-politics-franz-xaver-winterhalters-empress-eugenie/). The [Royal Collection](https://www.rct.uk/collection/404860/florinda) records a rumour that these women had posed for *Florinda*. The picture was exhibited in 1852, before Eugénie’s marriage in 1853 and before the 1855 portrait. The annotations could reflect that story. There are eleven women in the picture and nine labels. No one-to-one assignment to the figures is established. Whether the annotator was claiming to recognise individuals, making a joke, or using the picture for another purpose is unknown. The list cannot show who modelled for *Florinda*.

## Reading

Spaces and the apostrophe are editorial. Brackets record doubtful literal letters excluded from the conservative count. Historical names are supplied separately and do not replace the raw output. The BnF’s [De Vinck 16672](https://gallica.bnf.fr/ark:/12148/btv1b53020205t) also spells ESSELING with an extra E. Its numbers follow their own order, recorded in [sitters.tsv](sitters.tsv). The names were known to the investigation before the scan arrived. Neither their spellings nor their order was supplied to the key search.

| Line | Margin | Spaced output of the key | Proposed historical identification |
|---|---|---|---|
| 1 | 1a | `A PRINCESS D'ESSELING` | Princesse d’Essling |
| 2 | 1c | `B COU[M]TESSE DE P[G]ERRE` | Baronne de Pierres |
| 3 | 1b | `C C[Z]O[NU]TESSE DE M[S]NES[S]IA` | Vicomtesse de Lezay-Marnésia [?] |
| 4 | 1d | `D BARONE DE MA[T]ARET` | Baronne de Malaret |
| 5 | 2a | `E [S]HE EMPRESS[SSSSYS]` | Empress Eugénie |
| 6 | 2b | `F [Z]OUNTESS DE MONT[A]BELL[P]` | Comtesse de Montebello |
| 7 | 2c | `G DUCHESS DE BAS[S]SNO[K]` | Duchesse de Bassano |
| 8 | 3a | `H MARQUISE LAS MARI[A]MAS` | Marquise de Las Marismas |
| 9 | 3b | `I MADAME DE LA TOUR MAU[RA]OURG[H]` | Marquise de La Tour-Maubourg |

- [Transcription](analysis/pistes/ciphertext.txt) and [mechanical decryption against every sign](analysis/pistes/decryption.txt)
- [Reading](analysis/pistes/reading.txt), [English gloss](analysis/pistes/english.txt), [key](analysis/pistes/key.csv) and [position ledger](analysis/pistes/readings.csv)
- [Analysis in French](analysis/pistes/NOTES.md), [image identification](analysis/pistes/PROVENANCE.md), [reproduction instructions](analysis/pistes/README.md), [dated log](WORKLOG.md)

## Quick check

Run these checks from the repository root with the Python standard library.

```sh
python3 docs/_replay.py winterhalter1855 --check
python3 targets/winterhalter1855/replay.py
python3 targets/winterhalter1855/analysis/pistes/check_dots.py
```

The [target adapter](replay.py) compares the unspaced key output with the nine bodies. It verifies both copies of each index separately and excludes fitted nulls. All 165 body letters match, including the doubtful ones. The [mechanical replay](replay.json) therefore reports 27 exact words. A bracket preserves the literal letter in this comparison. It still makes the word a hole in the README measure below.

Running the adapter directly calls [the sign audit](analysis/pistes/replay.py), checks the word count against the profile and ledger, and verifies all 183 letter positions including the 18 indices. All 256 combinations of the eight original alternatives preserve the nine margin matches under this key. Only the bodies of G and H change. The alternatives at 6.1 (24) and 7.19–20 (43) are stress tests. These combinations do not cover every possible misreading.

The [source ledger](analysis/pistes/readings.csv) gives page, group and one-based position for every entry. Its `remarque` column records doubt about the drawing. The separate `sens_retenu` column counts the interpretation. For the 5,760-key search and the checks on language scores see [reproduction instructions](analysis/pistes/README.md).

## Method and verification

Treat all two-dot signs as probable nulls. Each marginal inscription leaves exactly one sign. In photographic order the groups give **A C B D / E F G / H I**. The first surviving signs of the nine lines in the order of worksheet p. 8 are **31 41 33 43 34 44 01 11 02**. An alternating plain and single-dot form for each successive pair of letters suggests A to I in order. Even the troublesome fifth line starts with E after removing 21, as does 2a after removing 52 54. The full hypothesis is

```
A  B  C  D  E  F  G  H  I  J  K  L  M  N  O  P  Q  R  S  T  U  V  W  X  Y  Z
31 41 33 43 34 44 01 11 02 12 03 13 04 14 05 15 06 16 07 17 08 18 09 19 32 42
Nulls   21 22 23 24 25 26 27 28 29 51 52 53 54
```

The key places three angles before the square grid and one after it. Earlier geometries had kept the four angles together. Their scoring broke words at nulls. Joining across them gives, for example, MADAME DE from 04 31 43 31 04 23 34 43 34. The repeated pair 43 34 gives DE in all seven instances.

Only one of 5,760 candidate alphabets satisfies A–I in Friedman's order. Six of the 362,880 possible line orders admit an A–I fit somewhere in the family. The order matters. The search uses eight grid orientations, 24 angle orders, five placements of the grid among the angles, six ordered choices of dot levels. With one line removed at a time there is a unique solution in eight trials. Omitting line 9 leaves two candidates. The study is exploratory and no holdout was registered.

Using only the bodies from position five onwards and excluding the margins, the very same key ranks first by mean four-gram log probability under the shared English, French and German models, including all 27 runs dropping one line. Each language test also retrieves the correct key on its own matched synthetic text. The languages and leave-one-out fits are dependent checks. Of 120 synthetic examples covering the wider family, all retain the correct key from the starts alone but only 14 make it unique. See [structural results](analysis/pistes/alphabet.json) and [body controls](analysis/pistes/readback.json).

The [standard project validation](validation.tsv) scored the whole mechanical output with en-modern, including the 24 doubtful letters, the nine margin labels and the starts. The key scored −3.638 against a maximum of −5.751 among 200 random keys and −3.964 among six fits to shuffled text. The tool returned **pass**. It counted 180 four-letter windows over the concatenated 183 letters, crossing line breaks. The separate body test above keeps lines apart. Neither score certifies the names or any individual spelling.

A separate [roster comparison](analysis/pistes/roster.json) scores the minimum edit distance of each comparison term to a substring of each body after its letter label. The proposed allocation alone minimizes the total over all 362,880 orders. The terms were selected after reading and include shortened MARNESIA. C remains weak in isolation. No prior decipherment was identified in the searches recorded in the log. Historical priority is unverified.

## Transcription doubts

- 52/53 (1.25) - read: 52?; checked: image, decode, transcription. The angle on p. 2 appears to be 52. Pages 8–9 have 53. Either is removed.
- 51/52 (1b.1) - read: 51?; checked: image, decode, transcription. The drawing on pp. 4–5 and the number on p. 7 support 51. The number under the drawing on p. 5 is 52. Both leave C.
- 21 (6.1) - read: 21?; checked: image, decode, transcription. Heavy ink on p. 1. Worksheet p. 8 supports 21. A different two-dot sign would give the same reading. F as first letter depends on treating this sign as a null.
- 53 (7.19, 7.20) - read: 53? 53?; checked: image, decode, transcription. Indistinct dots on p. 1. Worksheet p. 8 supports 53 twice. Both are treated as nulls. The following run of S remains irregular.
- 16/13 and 06/03 (8.7, 8.8) - read: 16? 06?; checked: image, decode, transcription. The photo and context on p. 13 favour R Q, giving MARQUISE. The overwritten alternative on p. 8 would give MALKUISE.
- 02/03 (8.21) - read: 02?; checked: image, decode, transcription. The photo favours 02. Other contexts on pp. 10 and 13 suggest 03. The alternatives give MARIAMAS and MARKAMAS. Neither gives the exact surname.

## Follow-up checks

Two further AI transcriptions of the same photographs, made without the key or names, agreed at 270 of 282 positions. These were separate sessions of the same model. Both gave an extra N before F, which conflicts with the expected index. Both also suggested COUNTESS. Keeping the original first sign preserves the match to margin 2b. The [dot check](analysis/pistes/check_dots.py) varies only the dot counts at F.3 and F.5. One of nine settings gives COUNTESS. The choice of those positions was retrospective. The image is too ambiguous to remove the bracket.

The same sessions suggested an extra N in D, an A and R in C and an A in G. The resulting candidates BARONNE, MARNESSIA and BASSANOK depend on how the other disputed signs are treated. BARONE already counted as a clean word. The latter two candidates still have an extra letter. None of these alternatives changes the posted transcription or score. The photographs and further transcriptions are private, so the visual observations cannot be audited from this repository.

The dot check also counts 53 two-dot signs immediately followed by a letter in the nine lower lines. Twelve share the following sign's outline. Permuting only the two-dot outlines within their own lines gives an expectation of 4.38. This exploratory pattern does not establish that all 99 signs are nulls or that they carry a second message.

## Coverage

**README word rule — 15 of 27 words clean (55.6%), 12 holes.** Count the words of [reading.txt](analysis/pistes/reading.txt) on lines 1–9 after removing each index. Exclude the nine margins and editorial identifications. A word with one or more bracketed letters is one hole. For example, `M[S]NES[S]IA` counts once. The clean counts for A–I are 2/2, 1/3, 1/3, 2/3, 0/2, 1/3, 2/3, 2/3 and 4/5.

The [position ledger](analysis/pistes/coverage.json) accounts separately for 159 letters in context and 99 probable nulls, giving 258 of 282 positions (91.5%). The two-dot rule is a fitted null hypothesis. Those 99 signs contribute no read text. All 183 projected letters round-trip exactly under the key. Restoring the nulls requires keeping their original identities and positions. The 24 flagged letters are printed as decoded. There is no basis to count them all as meaningful. J, V, W and X are unseen. K, Y and Z occur only in uncertain contexts. In particular, the six consecutive 07s on line 5 stand as six S’s. The initial title on B conflicts with the sitter’s actual rank. Lezay and Eugénie do not appear in the raw text.

Run `python3 verify.py` from `analysis/pistes` to check the results offline. The supplied scan has not been published with this work. Research by obvioussss with OpenAI Codex (GPT-6). No independent human review claimed.

## Remaining gaps

- B and C, titles and names — blocker: too-short. COUMTESSE and CZONUTESSE occur once each. PGERRE and MSNESSIA cannot establish the expected spellings or ranks. The roster favours the third identification only in context.
- D, F and I, irregular spellings — blocker: too-short. Each surname occurs once. The repeated 17 in MATARET gives T both times. MONTABELLP and MAURAOURGH remain literal. A second witness could distinguish author spellings from copying errors.
- E, SHE and the ending — blocker: too-short. The six consecutive 07 signs are clear. A single entry cannot decide what the four extra S signs and YS mean. The name Eugénie comes from the portrait.
- G and H, disputed dots and strokes — blocker: needs-physical-access. The alternative signs yield D insertions or change MARQUISE and MARIAMAS. Inspect the original print and any other photographs to resolve the marks. None of the recorded variants restores either expected name.
- K, Y and Z in C, E, F and G — blocker: too-short. K and Y appear once and Z twice, always in doubtful passages. The order of the grid predicts them. There is no independent example here. J, V, W and X are absent.

## Escalation

- [x] siblings — The supplied photographs and worksheets were compared. No related cipher or parallel copy was identified in the archive and DECODE searches listed in the [log](WORKLOG.md).
- [x] clear-pages — The worksheets index the signs. The guide and the Vizetelly extract give context. None supplies the decipherment.
- [n/a] known-keys — No key or related correspondence in this system was identified. The unrelated imperial correspondence has no demonstrated link to the anonymous annotations.
- [x] print — The [earlier search](pre_scan.md) covers the guide, Vizetelly, the two BnF sheets, Cryptiana and published literature. The [engraving comparison](analysis/pistes/PROVENANCE.md) addresses the correct picture.
- [x] key-rebuild — Reconstructed the geometric alphabet using the margins and line starts. Checked the alternatives against the bodies and synthetic controls.
- [x] retry — Rechecked the eight doubtful signs with the worksheets and the decoded text, tested their alternatives and compared the uncorrected names to the historical roster. The differences above remain unresolved.

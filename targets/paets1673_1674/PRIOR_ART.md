# paets1673_1674: prior art

Searched 11 December 2026, twice: before the reading (18:26-18:40 CST) and again before this pull request (20:40-21:00
CST). Result: **the cipher is not new and the key is published**; the three letters were read in 1892 from the
originals, and extracts printed; **no full text of any of the three letters** was found in print or online.
`prior_solution.exists` is "partial" (Krämer's extracts).

## Earlier readers of this cipher

1. **F.J.L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den Vrede van Nijmegen* (Utrecht 1892).** Preface
   (Internet Archive `denederlandschs00krgoog`, leaf n10, text and page image read): the clerks' decipherment written
   on the letters is often wrong and can only be corrected with the keys; he compiled "den cijfer-sleutel voor het
   vijfvoudige alphabet, door HHM. in 1672 ten behoeve der correspondentie met Madrid aangenomen". He used Paets's
   originals to the States General and the Griffier and quotes or paraphrases the missives of 21 June 1673, 17 January
   1674 and 5 December 1674 (pp. 43-45, 110-111, 128, 135-137, 186-189, 197, 205-206). He printed neither the key nor
   a letter in full. His example of a clerk's error has the codes 136 and 336 the wrong way round (NOTES.md).
2. **minimumnz on Cyphersolver, 7-8 December 2026**: seven letters of the same folder read and merged
   (`paets1673_feb` 4332, `paets1673_mar` 4333, `paets1674_oct` 4336, `paets1674_oct24` 4337, `paets1675_feb` 4339,
   `paets1675_mar` 4340, `paets1675_jun` 4341). Their `key.tsv` files publish the five letter tables and 29 code
   values. This target uses that key unchanged.
3. Troost, *Stadhouder-koning Willem III* (2001; English ed. 2005) quotes one sentence of 5 December 1674 after
   Krämer p. 189.

## Searches

| Where | What was searched | Result |
|---|---|---|
| Cyphersolver `catalogue.json` (upstream main f1c8b7c27, 12 Dec 2026 01:20 UTC) | 4334, 4335, 4338 | open entries, vetted 6 Dec 2026 by dbourdeau ("No matching decipherment found for the specified runs"); 4334 notes the two copies of 21 June 1673 ("treat the same-day material as one case until the two witnesses have been collated") |
| Cyphersolver `targets/` | paets, fagel | the seven `paets*` targets above; `fagel1804` (unrelated) |
| Cyphersolver pull requests and issues, all states (`gh`) | paets, Fagel, 4334, 4335, 4338, "inv. 385", 3.01.18 | minimumnz's PRs #1455, #1456, #1460, #1461, #1467, #1468, #1470, #1484-#1486, #1488, #1490 and the maintainer's integration PRs #1457, #1471, #1474, #1505, #1508: all on the seven sibling letters. No PR, issue or open PR names 4334, 4335 or 4338 or touches these scans |
| minimumnz/cyphersolver branches | paets, fagel, 385 | 12 branches, all for the seven sibling letters |
| DECODE public record search (de-crypt.org/decrypt-web/RecordsList?search=) | Paets, Fagel, "Madrid 1673", "Madrid 1674", "Nationaal Archief", 3.01.18 | no record for Paets or inv. 385; the Fagel hits are 18th-century ciphers of collection 1.10.29 (Familie Fagel, inv. 5345). Records visible only after login not checked |
| Cryptiana (Tomokiyo): code/index.htm, code/unsolved.htm | Paets, Fagel, Madrid, 1673, 1674, Dutch | nothing on Paets or Fagel (the 1673-1674 hits are Colbert's correspondence) |
| Lasry's list on Cryptiana (code/GL.htm) | same terms | nothing on Paets or Fagel |
| Zenodo (API; the second time through a fetch agent, the API refusing direct calls from this network) | Paets; Paets Fagel; Paets Madrid; "Adriaan Paets"; "Adriaen Paets"; Fagel cipher; Fagel cijfer; minimumnz; and 16 more in the first search | no record on Paets or this cipher; "Fagel" hits are an entomologist and a 1753 French code from the Fagel archive (Prizmic, record 24239449) |
| GitHub code search | Paets Fagel; paets1673; "Adriaan Paets"; "Adriaen Paets"; Paets cipher; Paets cijfer; NL-HaNA_3.01.18_385; "inv. 385" Fagel; Paets Madrid 1674 | hits only in the Cyphersolver repositories and unrelated text (Vermeer provenance files) |
| GitHub repository search | Paets; Paets cipher; Fagel cipher; Paets Fagel; Fagel cijfer; geheimschrift Fagel; dutch diplomatic cipher 1673; nationaal archief cipher; cijferbrieven; Dutch cipher letters 17th century; raadpensionaris Fagel; topic historical-cryptography | nothing relevant (`yatzy200011-spec/Paets` is an empty repository) |
| Google Books full text (volume feed) | first search, 12 queries: Paets/Fagel/Madrid/cijfer; the three dates; Krämer; De Jonge. Second search: "compagnon uyt te mergelen"; "hartiger spreken" Paets; the three dates with Paets; Paets Madrid ontcijferd | first search: Krämer 1892 (extracts) and Troost 2001; no edition of the letters. The second search was refused by the API (HTTP 429) |
| Internet Archive | Krämer, full OCR text and page images of the preface | read for every statement on the cipher and every citation of the three dates |

## Not checked

- Records of DECODE visible only after login.
- A full-text search of Krämer's sources in NA 1.01.02 (the originals) and the registers of received letters.

# The Spinello word list and the Penn manuscripts

## Source of the Italian word list

The 7,207 entries in `spinello/lex_italian.txt` were generated on 28 November 2026 for the first Carpi test. Rebuilding the file twice from the two original Italian inputs reproduced the frozen SHA-256 `fda8ea071746535e4af9eb8e32c2107198af5cea0b714f2e97f69939fa5ab72e`. The upstream generator and the local script used for the rebuild have the same Git blob. [Carpi generator](../../targets/carpi1515/verification/r1_2026-11-28/scripts/build_lexicon.py) · [Spinello test plan](spinello/PLAN_v1.md)

| Italian input used in full | SHA-256 |
| --- | --- |
| Alessandro Manzoni, *I promessi sposi*, Project Gutenberg 45334, UTF-8 plain text including the Gutenberg header and end matter. [Edition](https://www.gutenberg.org/ebooks/45334) | `4cdd962f1910a49091b945eff4233798b8c13f74b011cee75a8cccc7467d3612` |
| The repository’s Morosini dispatch plaintext, stored locally as `morosini1588_plain.txt`. It is byte-identical to [plaintext_by_record.txt](../../targets/morosini1588/plaintext_by_record.txt). | `19a3787d1e634a4f4d468242b85fb28ab176cdf9de47b36c0b1a945122b1c6c1` |

The generator tokenizes both inputs, lowercases the tokens, replaces j/y with i, v with u, k with c, ae/oe with e, and removes all characters outside ASCII a–z. After pooling counts, it keeps tokens at least two letters long that occur at least three times, adds a, e and o, and sorts the result. The Latin texts and the script’s extra diplomatic vocabulary feed its separate Latin list. The Spinello scorer takes entries of at least three letters from the Italian file and also uses its own fixed short-word set. Its reported score is coverage under that rule. [Frozen scoring script](spinello/heldout_test.py)

## Manuscript-level vetting of Ms. Coll. 637

Penn’s manifest for *Correspondence, 1512–1523* describes 125 items, including letters in code. An earlier survey inspected all 446 digital views at thumbnail resolution, then the candidate pages in larger images. The known ciphers belong to four letters. A short additional cipher in the surrounding clear prose could have escaped the thumbnail check. The inventory and shelfmark identify the collection. The image links below identify the individual letters. [Penn finding aid](https://findingaids.library.upenn.edu/records/UPENN_RBML_PUSP.MS.COLL.637) · [Penn manuscript and manifest](https://digitalcollections.library.upenn.edu/items/45b36c15-129f-4daa-8cf3-6f3300ebe11e)

| Penn digital pages | Earlier reading and remaining work |
| --- | --- |
| [227–229](https://digitalrepository.library.upenn.edu/iiif/assets/f84c4c35-5232-42f5-8e9b-f4826b8ba95b/canvas), 30 December 1512 | Partly deciphered in the merged Penn study. The attribution to Lionello rests on the monogram. 129 of the 814 edited units were still unread. |
| [239–241](https://digitalrepository.library.upenn.edu/iiif/assets/afc77534-6f5d-4cc0-9957-3cb6623db241/canvas), Mantua, 25 May 1516 | Signed by Lionello and partly deciphered in the merged Penn study. 51 of 786 units were still unread. Domenico Tessari deciphered a related letter going the other way in 1843. The text and facsimile were printed by Paolo Guaitoli in 1880. [Printed comparison](https://books.google.com/books?id=Sn1PihzUbR0C&pg=PA344) |
| [365](https://digitalrepository.library.upenn.edu/iiif/assets/4aa5e1b6-82ba-4dd0-8ead-8b063797d1db/canvas), Verona, probably 13 June 1516 | Partly deciphered with the contemporary key witness on p. 367. The corrected day leaves 19 wholly unread groups in the revised 100-group transcription. The year is inferred. [Day and limitations](spinello/DATELINE.md) |
| [367](https://digitalrepository.library.upenn.edu/iiif/assets/5ba60f52-0d83-45cd-81e6-f04fefba790d/canvas), Verona, 26 January 1515 as written | An unidentified contemporary reader wrote the decipherment over the cipher. This is the key witness for p. 365. The identity of the second hand is unresolved. |

At revision `0cc79ebb035b26eb208d38351ba05494e37886c4`, the 1,193 records in the lead queue and the 2,199 entries in the catalogue returned no record for this shelfmark, digital item identifier or Lionello correspondence. Lead 886 is held in Vienna. The Penn volume had previously been mentioned in the Maximiliana target, and the source transcriptions and partial readings of these four Penn letters are already public in this research folder. A collection-wide entry advertising fresh unchecked ciphers would duplicate that work. For item-level indexing, the three partial readings can link back here and the fully glossed January letter can be cited as their comparator where applicable. The printed and online searches to date leave open the possibility of an earlier edition of individual passages. [Penn study](README.md) · [Earlier reference in Maximiliana](../../targets/maximiliana1510/NOTES.md)

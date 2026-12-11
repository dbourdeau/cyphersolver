# The Breisach inspection report, 18 August 1634

The writers report that officials wanted them to show their instructions. On scan 703 the cipher gives *les mostrasemos la instrucion*, “we should show them the instruction.” The surrounding ordinary Spanish supplies *en querer que*, “in wanting [us] to.” Philipp Ruppert records the other side of the same dispute. The Margrave of Baden complained on 3 August that the commissioners would only read their instructions aloud. [Manuscript, scan 703](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=703) · [Ruppert, p. 344](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344)

München, Bayerische Staatsbibliothek, Clm 10406, n. 215, ff. 193r–198r (scans 697–707). Karl Halm catalogued the enciphered report from Breisach. The raw transcript on scan 707 gives *Ant. Cristiani*. A second inspection suggested *Ant. Cristanell[o?]*. The Italian signature remains doubtful, the other signature is unresolved, and the recipient is addressed by honorific only. [First page](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=697) · [Signatures](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=707) · [Halm, Cam. 56, n. 215](https://www.digitale-sammlungen.de/en/view/bsb11184610?page=145)

## What can be read

The edition gives 421 cipher word items in manuscript order. On scan 699, for instance, the key gives *todas las menudencias*, “all the details.” A considerable part of the report remains unread. Each ellipsis in the Spanish and English separates runs of directly supported letters. The intervening material can include ordinary writing (available in full in the transcription), open codes, damaged figures or signs with doubtful values. The facing texts omit all conjectural cipher words. Isolated Spanish pronouns, articles and verbs sometimes admit more than one English sense. [Spanish](reading_es.md) · [English](translation_en.md) · [Parallel texts with locators](decryption.tsv)

An earlier count described 470 of 722 editorial items as sure. It counted pieces on opposite sides of some lacunae separately. A second count kept broken words together and identified 443 complete-looking unmarked items. Of these, 421 exactly match the letters from consecutive, non-doubtful signs of grade A or B after spelling normalization. Five other matches involve a weaker or doubtful sign. Seventeen have no exact alignment. Even an exact letter match does not prove a word boundary. A lost run can contain several words, so the percentage of original words recovered is unknown.

## The numerical key

The report uses five-vowel syllabic rows, single letters with homophones, and separate crossed or longer codes. For example, the fitted plain 70–74 row gives *ca, ce, ci, co, cu*, where attested. A dot following a figure in the transcription represents a mark underneath it. In the independent comparison files the dot precedes the number. Unattested cells are conjectural. Galende Díaz describes other Spanish tables of this general design under Philip IV. Their numerical assignments differ. [Proposed key and grades](key.tsv) · [Galende Díaz](https://dialnet.unirioja.es/descarga/articulo/6561357.pdf)

A single-letter model failed. Spanish language-model fits to the numerical runs recovered syllabic values without a lexical crib. The first solver had seen the whole manuscript when choosing the cipher family. The split-half test therefore measures transfer of fitted values within a known family. Eight consonant series agreed across the two ordinary half-fits. The later reading key pinned fourteen series. Grade A indicates a replicated series, B a stable value in the selected fits, and C a weaker value. These are model-based grades.

A second reader transcribed scans 699 and 704 before seeing the first transcription, assignments or reading. The reviewer knew the five-vowel hypothesis and later consulted the model specification. The two-page fit agreed with 24 of 43 comparable within-series values. Expanding it to all eleven pages gave 58 of 63. On those two pages the independent transcription and two-page key reproduced 40 of 114 eligible unmarked word items. The expanded key gave 99 of 114. [Word comparison on scans 699 and 704](two_page_word_checks.tsv) The evidence for the cipher system is stronger than for any proposed complete key. [Independent assignments](independent_keys.tsv) · [Two-page comparison](two_page_comparison.tsv)

## Replaying the reading

The transcription distinguishes 2,030 ordinary signs, 114 code occurrences, 148 loss markers and 343 clear spans. In the word list, an identifier such as 703.02.0 gives the scan, physical line and zero-based position on that line. Offsets start at zero and exclude the end position. A word can begin or end inside a syllable. The replay checks every admitted letter against its sign, grade and doubt flag. For the statistical check an entire sign must be covered. Clear spans, losses and codes break the sequence. The resulting coverage counts signs and boundary markers. It is unsuitable as an estimate of the percentage of words read. [Transcription](transcription.tsv) · [421 word positions](words.tsv) · [Replay script](replay.py)

## Transcription doubts

- At 699.02 the second reader saw dotted 16 where the revised transcription leaves a loss at the line end. The proposed word spanning the break is omitted.
- At 704.22 a disputed underdotted sign can begin a different reading of the passage. The edition retains the gap.
- At 704.26 the independent copy has dotted 26 where the first has dotted 76. Both emit *re* under this key. The word alone cannot decide the numeral.
- The crossed groups read as +103 or +163, and +108 or +106, differ between the two copies. They remain unidentified. The transcription’s raw and doubt columns preserve further doubtful signs and lost digits.

## Remaining gaps and prior work

Plain 90–94, several single-letter values, the longer codes and the personal identifications remain uncertain. The wording on scan 704 does not warrant assigning names to +99 or +150 or translating the damaged verb as an accusation. A second letter using the same assignments, with contemporary plaintext, would test both the unrecovered signs and the proposed word divisions.

Searches of Cyphersolver, Google Books and Zenodo under “Clm 10406”, “Camerariana”, “Breisach”, “Brisach” and phrases from the report found Halm’s notice, other Camerariana letters and historical accounts. The closest Cyphersolver manuscript in this volume is n. 206, a different letter dated 1633. Ruppert’s account of the inspection and provisioning dispute predates this reading. Searches located no edition of the 18 August report. Unindexed copies and the full Saavedra correspondence remain open. [Halm](https://www.digitale-sammlungen.de/en/view/bsb11184610?page=145) · [Ruppert, pp. 343–347](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344) · [Saavedra correspondence](https://books.google.com/books?id=HL06BdjN04UC)

Craig Vander Galien directed the work and takes responsibility for this contribution. AI tools (Claude and Codex) performed the transcription, key reconstruction and review. The digitized manuscript is credited to München, Bayerische Staatsbibliothek. Its IIIF manifest carries the Public Domain Mark 1.0. [BSB manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00116454/manifest)

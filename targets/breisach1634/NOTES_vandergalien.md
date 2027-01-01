# The Breisach inspection report, 18 August 1634: notes to the first reading

By Craig Vander Galien, 11 December 2026, kept as published. The later reading and its notes: [NOTES.md](NOTES.md).

The writers report that officials wanted them to show their instructions. On scan 703 the cipher gives *les mostrasemos la instrucion*, “we should show them the instruction.” The surrounding ordinary Spanish supplies *en querer que*, “in wanting [us] to.” Philipp Ruppert records the other side of the same dispute. The Margrave of Baden complained on 3 August that the commissioners would only read their instructions aloud. [Manuscript, scan 703](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=703) · [Ruppert, p. 344](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344)

München, Bayerische Staatsbibliothek, Clm 10406, n. 215, ff. 193r–198r (scans 697–707). Karl Halm catalogued the enciphered report from Breisach. The raw transcript on scan 707 gives *Ant. Cristiani*. A second inspection suggested *Ant. Cristanell[o?]*. The Italian signature remains doubtful, the other signature is unresolved, and the recipient is addressed by honorific only. [First page](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=697) · [Signatures](https://www.digitale-sammlungen.de/en/view/bsb00116454?page=707) · [Halm, Cam. 56, n. 215](https://www.digitale-sammlungen.de/en/view/bsb11184610?page=145)

## What the key gives

The Spanish and English give the whole report in manuscript order: the clear Spanish as transcribed, the 421 cipher words that the key supports in bold, and […] for unread cipher, codes and losses. A few passages read with the clear text around them, such as the instruction passage on scan 703 (*en querer que les mostrasemos la instrucion*) and *todas las menudencias* on 699. Elsewhere the supported words stand alone between unread stretches. Of their 241 runs, 30 have clear Spanish directly on both sides, 126 on one side and 85 on neither. The report is therefore decoded, not read. [Spanish](reading_es.md) · [English](translation_en.md) · [Runs with locators](decryption.tsv)

A supported word is a complete-looking item whose letters all come from consecutive, non-doubtful signs of grade A or B. Of 443 complete-looking items, 421 match exactly after spelling normalization, five involve a weaker or doubtful sign, and seventeen have no exact alignment. An earlier count of 470 of 722 items counted pieces on opposite sides of some lacunae separately. An exact letter match does not prove a word boundary. Measured in tokens, 883 of the 2,144 cipher tokens (2,030 ordinary signs and 114 codes) lie inside the 421 words, 41%. That is the share with a supported value, not the share read as sense.

## The numerical key

The report uses five-vowel syllabic rows, single letters with homophones, and separate crossed or longer codes. For example, the fitted plain 70–74 row gives *ca, ce, ci, co, cu*, where attested. A dot following a figure in the transcription represents a mark underneath it. In the independent comparison files the dot precedes the number. Unattested cells are conjectural. Galende Díaz describes other Spanish tables of this general design under Philip IV. Their numerical assignments differ. [Proposed key and grades](key.tsv) · [Galende Díaz](https://dialnet.unirioja.es/descarga/articulo/6561357.pdf)

A single-letter model failed. Spanish language-model fits to the numerical runs recovered syllabic values without a lexical crib. The first solver had seen the whole manuscript when choosing the cipher family. The split-half test therefore measures transfer of fitted values within a known family. Eight consonant series agreed across the two ordinary half-fits. The later reading key pinned fourteen series. Grade A indicates a replicated series, B a stable value in the selected fits, and C a weaker value. These are model-based grades.

A second reader transcribed scans 699 and 704 before seeing the first transcription, assignments or reading. The reviewer knew the five-vowel hypothesis and later consulted the model specification. The two-page fit agreed with 24 of 43 comparable within-series values. Expanding it to all eleven pages gave 58 of 63. On those two pages the independent transcription and two-page key reproduced 40 of 114 eligible unmarked word items. The expanded key gave 99 of 114. [Word comparison on scans 699 and 704](two_page_word_checks.tsv) The evidence for the cipher system is stronger than for any proposed complete key. [Independent assignments](independent_keys.tsv) · [Two-page comparison](two_page_comparison.tsv)

## Statistical test

The test runs on the whole cipher text with the whole key. Every ordinary sign takes its key value, grades A, B and C alike, and doubtful figures take the value of their transcribed label. Codes, losses and clear Spanish break the sequence. On 2,030 tokens of 145 types the key scores −2.084 per letter under the Golden Age Spanish letter model. Random keys of the same structure score −3.616 (z 11.5). Keys annealed onto the shuffled ciphertext reach at best −2.441 (z 13.9 above their mean), and the same annealer on the real text from a random start reaches −2.416. The verdict is a pass. The key was fitted to this letter, so this is not a held-out test. It shows that the whole key gives more Spanish-like letter sequences than a key fitted to shuffled text can. The earlier test on the 421 chosen words is withdrawn. [Test input](validation.tsv)

## Replaying the reading

In the word list, an identifier such as 703.02.0 gives the scan, physical line and zero-based position on that line. Offsets start at zero and exclude the end position. A word can begin or end inside a syllable. The replay checks every admitted letter against its sign, grade and doubt flag. It rebuilds the Spanish text page by page from the transcription and the word list, and checks that the English has the same pages and the same […] marks. It also recounts the runs and the unread signs given here. [Transcription](transcription.tsv) · [421 word positions](words.tsv) · [Replay script](replay_vandergalien.py)

## Transcription doubts

- At 699.02 the second reader saw dotted 16 where the revised transcription leaves a loss at the line end. The proposed word spanning the break is omitted.
- At 704.22 a disputed underdotted sign can begin a different reading of the passage. The edition retains the gap.
- At 704.26 the independent copy has dotted 26 where the first has dotted 76. Both emit *re* under this key. The word alone cannot decide the numeral.
- The crossed groups read as +103 or +163, and +108 or +106, differ between the two copies. They remain unidentified. The transcription’s raw and doubt columns preserve further doubtful signs and lost digits.

## Remaining gaps

Every unread stretch is marked […] in the texts, and the transcription locates each sign.

- **Signs with grade A or B values outside the supported words (1,016 signs in 306 runs).** The key gives them letters, but the letters do not divide into Spanish words that fit the clear text. Some values are probably wrong, or the system has homophones the key does not hold. Plain 90–94 and several single-letter values are the least secure. Blocker: the only check on a value is the Spanish it gives in this one letter. A second text in the same key or a contemporary decipherment would test the values, and none is known (see Escalation).
- **Grade C values (112 signs) and doubtful figures (19 signs) outside the words.** They are left out by rule. Blocker: a C value rests on one fit and cannot be confirmed from this letter alone; the doubtful figures are unclear on the only available copy, a black-and-white microfilm scan.
- **Codes (114 occurrences of 57 groups).** The crossed and longer codes, such as +99 (10 times) and +150 (8), stand for names and words. None has a value. The wording on scan 704 does not warrant assigning names to +99 or +150 or translating the damaged verb there as an accusation. Blocker: no key or decipherment is known, and the clear Spanish does not identify them.
- **Losses (148).** Figures are lost at line ends and in the gutter. Blocker: the original in Munich has not been seen; the microfilm scan is the only copy online.

## Escalation

- **Other letters by the same writers.** Halm's catalogue of the Camerariana (1874) was searched in full text for Breisach, the signatures (Cristiani, Cristanello), Saavedra, Spanish letters and the Spanish commanders of 1633–1634. N. 215 is the only Breisach letter of 1634 and the only item by these writers. The other Breisach items are of 1639. Halm notes no key, copy or decipherment for n. 215, and pieces 206–216 of the volume hold none. [Halm, Cam. 56](https://www.digitale-sammlungen.de/en/view/bsb11184610?page=145)
- **Saavedra correspondence.** The edition is Quintín Aldea Vaquero, *España y Europa en el siglo XVII: correspondencia de Saavedra Fajardo* (CSIC, 1986–2008). Volume I (1631–1633) is in partial view and ends before this letter. The volumes for 1634, II (*La tragedia del Imperio: Wallenstein, 1634*) and III (*El Cardenal Infante en el imposible camino de Flandes, 1633–1634*), have no preview. Google Books and HathiTrust did not allow searches inside them, and full-text searches for Brisac with *visita*, Cristiani and Saavedra found nothing relevant. Halm lists no Saavedra item in the Camerariana. Blocker: a library copy of volumes II and III is needed. [Volume I](https://books.google.com/books?id=HL06BdjN04UC)
- **DECODE, Tomokiyo and Lasry.** DECODE (as harvested in this repository, with the update queue), Cryptoole and HCPortal have no record of the letter. Satoshi Tomokiyo's list of unsolved ciphers and George Lasry's list have no match for Breisach, Brisach, Clm 10406, Camerarius or Cristiani.
- **Published keys.** No published table matches this one; the Philip IV tables in Galende Díaz have other numbers (see The numerical key).
- **Recipient's papers.** A clear copy or decipherment would most likely be among the recipient's papers. The recipient is addressed only as *V.S. Ill.ma* and is not identified, so no archive can be named.

## Prior work

Searches of Cyphersolver, Google Books and Zenodo under “Clm 10406”, “Camerariana”, “Breisach”, “Brisach” and phrases from the report found Halm's notice, other Camerariana letters and historical accounts. The closest Cyphersolver manuscript in this volume is n. 206, a different letter dated 1633. Ruppert's account of the inspection and provisioning dispute predates this reading. Searches located no edition of the 18 August report. Unindexed copies remain possible. [Ruppert, pp. 343–347](https://books.google.com/books?id=t_gtAAAAYAAJ&pg=PA344)

Craig Vander Galien directed the work and takes responsibility for this contribution. AI tools (Claude, Codex and Gemini) performed the transcription, key reconstruction, translation and checks. The digitized manuscript is credited to München, Bayerische Staatsbibliothek. Its IIIF manifest carries the Public Domain Mark 1.0. [BSB manifest](https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00116454/manifest)

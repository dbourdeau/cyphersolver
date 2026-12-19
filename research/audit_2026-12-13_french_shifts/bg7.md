# B.G.7 in Le Journal

Keep these 22 notices out of the unsolved calendar. Two short repeating shifts yield substantial readings across different issues. The key fits are stronger than the readings of some individual notices. The transcription errors prevent a complete solution.

* [29 August 1901](https://gallica.bnf.fr/ark:/12148/bpt6k76241749) begins with Ktjmyqtlaq. Adding 2, 6 and 4 cyclically in a 25-letter alphabet gives MANOEUVRES.
* The 1 September notice opens RIEN RECU DEP DIMAN. On 19 August the end under the third alignment gives REND V POUR EXPLIQ ET T EMBR B FORT after the initial T. The printed spaces cannot be recovered reliably.
* The 22 December opening gives RECU VIDE POCHE ET COUPE PAPIER under the second key. The same shifts give MERCI LET CHARM on 1 November and SILENCE CRUEL on 11 May.
* Evidence for 27 August, 10 October, 19 March and 1 May is fragmentary. The 18 and 19 March notices share IBTAH, which reads JEUDI with the appropriate phase. Recheck the original glyphs before proposing continuous text.

## Replay

[Mechanical readings](bg7.tsv) includes the rejected or alternate phases so that suspected alignment changes are visible. Each original identifier joins to [the initial screen](review.tsv). Extract the specified complete_text slice from the [pinned PleIAs release](https://huggingface.co/datasets/PleIAs/French-PD-Newspapers/tree/b1ce8d95cb66432879a34cdedfda9a0dad478204) before normalization. Rows and slices are zero-based. Each slice was compared to the original Parquet field and SHA-256 checked over UTF-8.

Remove everything through the first 7. Lowercase, apply NFD, drop non-ASCII characters, then remove nonletters. Use abcdefghijklmnopqrstuvxyz in that order. For zero-based position i add offsets[(i + phase) modulo period] to the letter index modulo 25. Phase zero starts at the beginning. The 26-letter version gives BRZVO and MZNOEUVRES where omission of W gives BRAVO and MANOEUVRES.

## Comparing keys

The groups below were selected after observing recurrent shifts, so these are descriptive scores. Count overlapping four-letter windows within each independently normalized training text from [training.tsv](training.tsv) using the same normalization without header removal. Sum ln(count + 0.1) over overlapping windows of each decoded body, with no windows crossing between notices. Start every notice at phase zero. For each period search every offset tuple over 0–24.

| Dates | Notices | Trials | Best offsets | Full score | Runner-up | First 14 letters only, best and runner-up |
|---|---:|---:|---|---:|---:|---|
| 8 July – 14 October 1901 | 11 | 15,625 | 2,6,4 | 803.0 | 132.3 | 445.4 and 188.7 |
| 1 November 1901 – 11 May 1902 | 11 | 625 | 1,3 | 946.6 | 96.9 | 428.4 and 121.6 |

The same keys win when scoring only the first 14 letters. No date of an actual key change is established. Individual OCR characters, lost letters, surviving abbreviations and possible extra heading material can shift or obscure a reading.

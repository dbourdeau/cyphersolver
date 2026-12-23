# vivas1610: Don Juan Vivas, Spanish ambassador in Turin, to the Count of Fuentes, governor of Milan, June 1610 (BNE Mss/8695, vol. 1): key rebuilt from the decipherments of the time

**Already solved at the time.** Each letter has a clear leaf beside it in the volume, apparently Fuentes's chancery deciphering it. The text is theirs; no new reading is claimed. What this folder adds is the key, tested once on a letter kept aside, and transcriptions.

**Corrected on 23 December 2026, after the test:** five wrong words in the frozen clear text of V8, six words missing at the end of a paragraph of V5, and cut line ends completed without a mark. See `ERRATA.md`; read the clear leaves in `transcriptions/*_clear_reread.txt`. The key does not change. The test was not run again.

## Documents

Biblioteca Nacional de España, Mss/8695, vol. 1. "PDF" is the page of the library's file; folios are the modern pencil numbers, some hard to read. All 1610, from Turin, signed Don Juan Vivas.

| here | date | cipher | clear leaf | groups | use |
|---|---|---|---|---|---|
| V7 | 12 June | PDF 751 (f. 788) | PDF 752 (f. 789) | 191 | learning |
| V8 | 24 June | PDF 762-763 (f. 800) | PDF 760-762 (ff. 798-800) | 1,195 | learning |
| V6 | 25 June | PDF 743-744 (f. 780) | PDF 744-745 (ff. 781-782) | 925 | learning |
| V5 | 26 June | PDF 741 (f. 766v), after a page in clear | PDF 741-742 (f. 767) | 447 | held out |

Two more letters look to be in this cipher and are not transcribed: 31 May 1610 (PDF 104-107) and 26 June 1610 (PDF 835-837).

Images: the PDF was downloaded by hand from bnedigital.bne.es on 23 December 2026. Its pages carry "© Biblioteca Nacional de España" and the file states no licence; the reuse terms were not established. No image is in this folder.

Subject: the arrest of the marquis of Dogliani by the Duke of Savoy, the Spaniards held at Asti, the state of Piedmont after the death of Henri IV, and what Vivas advises.

## The system

Homophonic and syllabic, with a nomenclator. 207 values in `key.tsv`:
- numbers 10-29 and 71-89: single letters, in pairs or more (80, 81 a; 82, 83 e; 84, 85 i; 86, 87 o; 88, 89 u; 12, 20 r; 71, 29 n);
- numbers 32-65: consonant and vowel in order (32 ra, 33 re, 34 ri, 35 ro; 37-41 sa-su; 42-46 ta-tu; 47-51 pa-pu; 52-56 ga-gu); 67-70 as, es, is, os;
- two-letter groups: syllables under another consonant (xa-xu ca-cu; Ja-Ju da-du; na-nu la-lu; la-lu ma-mu; ba-bu na-nu; ra-ru ba-bu);
- longer groups and numbers from 99: words (bri *duque*, pun *marques*, 141 *su magestad*, 174 *vuestra excelencia*);
- a hook above a number: another list of words (89~ *italia*, 16~ *estado*, 66~ *gente*); a small cross above: doubled letter (12^ rr, 73^ ll); a cross stroke after a word sign: its feminine (lis *nuestro*, lis_ *nuestra*; 115 *alguno*, 115_ *alguna*); fir *que*, fir# *qui*.

`status` is `attested` or `probable` (seen once, or not firm). `gil` is weak: the clear has *consejo* once and *entendimiento* once. X is *yu* in *ayude*.

## Method and test

1. V6, V7 and V8 transcribed with their clear leaves; `learn.py` aligns them (22 hand seeds, then repeated best alignment); the table was then set by hand (`build_key.py`).
2. Key, scorer and protocol hashed before the pages of V5 were opened by this agent. The cipher side of V5 was transcribed and hashed before its clear leaf was opened (`FREEZE.txt`).
3. One measure (`MEASURE-V5.txt`): coverage 0.980 (bar 0.90), similarity 0.866 (bar 0.80) against the frozen `V5_clear.txt`, which lacks six words of the leaf (`ERRATA.md`), best of 200 shuffled keys 0.305 (bar: best + 0.20). **Pass.**

Similarity is 1 minus edit distance over the longer length, after the spelling normalisation in `score.py` (u/v/b, i/y/j, h dropped, doubles reduced). The groups lost in the gutter at the ends of lines count against the key.

Nine groups of V5 had no value. Their meaning from the clear leaf is in `key_added_after_test.tsv`, outside the tested key.

`python3 score.py V5` repeats the measure (standard library, under two minutes). `python3 learn.py` rebuilds the alignment.

## Limits

- One AI agent did the transcriptions, the key and the test. A second AI agent reread the four clear texts and five cipher lines (`ERRATA.md`); the rest of the cipher has one transcription. No person has checked the signs.
- Hashes stayed on our machine. One trailing space was removed from `learn.py` after the freeze, so its hash differs from `FREEZE.txt`.
- The ends of lines on versos (V5, V6, V8) are cut in the gutter and marked `?`.
- In V5 three groups before *tiene perdido el respeto* (51 82 Je, *puede*) are marked in the manuscript as if cancelled; they are transcribed and counted.
- One line of the letter of 31 May was used by eye for the vowel signs `yo` and `ye`. That letter was not part of the test.

## Prior art (23 December 2026)

- This repository, its pull requests and issues: nothing on Mss/8695 or on Vivas in Turin. A search for this table among the key files here found no match. Lead 754 has Vivas earlier, as ambassador in Genoa (to 1603).
- Cryptiana, `spanish3.htm` and `spanish4.htm`: no Vivas, no key of this kind. Three web searches: nothing.
- DECODE, public list of records (10,106 entries, metadata only): no entry for Mss/8695, Vivas, or the Count of Fuentes of 1610. Its entries for the Biblioteca Nacional de España are mss. 994 and 20211. Two groups could not be compared, because their images need an account: a Milan State Archives set of keys (record 1857, 24 pages, no date given) and undated Spanish keys in Florence (for instance 7077 and 7450, dated only 1601-1800). So a copy of this key there is not excluded.
- Not consulted: Devos 1950; the article on the 1614 cipher letters of Luis Gaytán, a later ambassador in Turin (*Avisos* of the Real Biblioteca, download 830/715), whose site answered with a bot check. It should be compared by a person: the embassy may have kept the cipher.

## Another cipher in the same volume: the Añover key

The king's letter to Fuentes of 5 March 1610 (PDF 42-43, f. 40) is in the cipher of `anover1610`. On five lines of it, `targets/anover1610/key.tsv` gives a value to 85 of 97 groups and runs as Spanish (*... lo avisareis ... de todas partes entendereis se preuen...*). A look, not a measure; the line ends are cut. That key is already here, so nothing was rebuilt. The clear leaves beside that letter, and beside others in the volume that look alike, could settle open codes of `anover1610`.

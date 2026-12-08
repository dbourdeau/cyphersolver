# Kurtz cipher 1623/24: data and code

Data accompanying the preprint by Andreas Jäger, "The Cipher of Johann Jakob Kurtz von Senftenau, Imperial Envoy at the Porte, 1623/24: Key, First Reading of the Report of 23 December 1623, and Blind Tests" (Zenodo, 2026). Licence of this archive: CC BY 4.0, except the TEI files of the edition (see below).

## Main files

| File | Content |
|---|---|
| `readings.csv` | All 49 newly read passages (Hungaricana regests 59078, 59133, 59173): reading in the original spelling, certainty (high or medium), English translation, modern German paraphrase, sentence in context |
| `key_system1.tsv` | Key of the main system: 54 sign forms from the contemporary decipherment of 12 Dec 1623, plus the signs first seen in 1624 with their values and the log-likelihood margin |
| `key_system2.tsv` | Second system (letter to Althan, 8 Oct 1624): 25 signs, values from simulated annealing, stability over the ten best runs, three corrections made in the reading |
| `daten/lesefassung_<letter>.md` | Reading files in German: every passage with each editorial change and its reason, certainty, sentence in context, modern German |
| `daten/lesung_<letter>.md`, `daten/lesung_roh*.json` | Raw decryptions of both independent transcriptions (x, y) before any editing |
| `daten/abschrift_1212_A.txt`, `daten/schluessel_A.tsv`, `daten/bericht_A.md`, `daten/zeichenliste.md` | Key transcription of the 24 deciphered passages of 12 Dec 1623, aligned with the contemporary decipherment, and the sign list |
| `daten/lanes/<lane>/` | Blind transcriptions: instruction, neutral sign list without values, passages, transcription, new signs |
| `daten/blindtest.csv`, `daten/blindtest_zusammenfassung.txt` | Test 1 (33 held-out passages) and leave-one-out over the 24 key passages |
| `daten/blindtest_0829.txt` | Test 2 (fully enciphered letter of 29 Aug 1624 against the chancery copy) |
| `daten/doppelabschrift_1223.json` | Agreement of the two independent transcriptions of 23 Dec 1623 after decryption |
| `daten/kontrollschluessel.json` | Test 1 against 200 shuffled keys |
| `daten/wortzaehlung.json` | Words per letter: sure (unchanged in both raw decryptions), probable (editorial change), unresolved |
| `daten/althan_*.json` | Second system: solution, second transcription, control runs |
| `code/` | Pipeline 01 to 18 (Python 3, standard library; PIL only for the transcription agents) |
| `prompts/` | Instructions given to the model runs |
| `tei/`, `tei_corpus/` | TEI files of the QhoD edition used as context and as the language-model corpus |

Working files are in German, as the letters are.

## Reproducing the figures

From this folder, with Python 3:

- `python3 code/05_schluessel_blindtest.py` rebuilds the key from `daten/abschrift_1212_A.txt` and recomputes test 1 (`daten/blindtest.csv`).
- `python3 code/11_blindtest_0829.py` recomputes test 2.
- `python3 code/16_doppelabschrift.py` recomputes the agreement of the two transcriptions of 23 Dec 1623.
- `python3 code/17_kontrollschluessel.py` runs test 1 with 200 shuffled keys; `python3 code/18_wortzaehlung.py` counts sure, probable and unresolved words.
- `python3 code/06_sprachmodell.py` rebuilds the character language model from `tei/` and `tei_corpus/`.
- `python3 code/10_althan_sa.py daten/lanes 40` solves the second system again; `code/14_althan_kontrolle.py` runs the solver on three self-enciphered control texts; `code/15_althan_ohne_parallelbrief.py` solves it with the parallel letter to the emperor removed from the language model.

The transcription steps (`code/02_agent.py`, `03`, `04`, `12`, `agent_A_*`) call a language model on the page images and cannot run without them.

## Images

No images or image details are included. The QhoD edition grants no licence for the facsimiles, which belong to the Österreichisches Staatsarchiv. They are freely viewable at the GAMS objects, for example https://gams.uni-graz.at/o:kuse.l.hbg.16231223a (full-size JPEG at `<object>/IMAGE.N`). File names in the scripts (`bilder/<letter>_f<page>.jpg`) refer to these downloads. Pixel coordinates in the transcriptions refer to the full-size images.

## Edition text

The TEI files are from: Aneliya Stoyanova, Zsuzsanna Cziráki and Stephan Kurz (eds.), Die Gesandtschaft des Johann Jakob Kurtz von Senftenau (1623/24), in: Digitale Edition von Quellen zur habsburgisch-osmanischen Diplomatie 1500 bis 1918 (QhoD), Austrian Academy of Sciences and University of Graz, 2024, CC BY 4.0. They are unchanged. My readings are additions to the edition and are marked as new.

## Use of AI

Claude (Anthropic) made the sign transcriptions, the key transcription, the reading files and the English translations; the scripts in `code/` computed the key, the decryptions and all tests. Claude and GPT (OpenAI) also assisted with code and literature search. I directed the work and am responsible for every claim.

# The later pages of the two letters of August 1927

Page 2 of DCXXI.15.1471.1 (30 August 1927) and pages 2 and 3 of DCXXI.15.1466.1 (25 August 1927), CEHM-Carso, Fondo DCXXI. The parent folder transcribes page 1 of each. The key is [../key.tsv](../key.tsv), unchanged. Nothing in the parent folder is changed, and the state of the letters is not touched here.

## Counts
`python3 -I -B decode.py` checks this folder and prints [result.txt](result.txt). Rates are cut, not rounded.

| | cipher words | by the key alone (strict) | with the clear of the time ‡ |
|---|---|---|---|
| 1471.1 page 1 (parent folder, unchanged) | 42 | 40 | 42 |
| 1471.1 page 2 | 35 | 32 (0.914) | 35 |
| **1471.1, whole letter** | **76** | **71 (0.934)** | **76** |
| 1466.1 page 1 (parent folder, unchanged) | 39 | 35 | 39 |
| 1466.1 page 2 | 80 | 76 (0.950) | 80 |
| 1466.1 page 3 | 17 | 17 | 17 |
| **1466.1, whole letter** | **136** | **128 (0.941)** | **136** |

The whole of 1471.1 is 76 words, not 77: the word begun at the foot of page 1 (*co*) and typed in full at the top of page 2 (*correligionarios*, p2.01) is already one of the 40 of 42.

The two columns stand side by side because of the maintainers' answer on #4889: a word that a clear text of the time gives counts as read when it is written over the cipher or stands in a clear copy of the same message; the strict count stands in the files until the recount. On 1471.1 the clear is typed **above** the cipher line. On pages 2 and 3 of 1466.1 it is typed **below** it, word by word. Whether "over the cipher" covers that is for the maintainers to say; it decides four words, all on page 2.

## Holes
Seven words ([holes.tsv](holes.tsv)). Every departure from the word is a hole, as in the parent folder.
- 1471.1: *inponiendo* for *imponiendo*, *concientes* for *conscientes*, *extrangeros* for *extranjeros*.
- 1466.1: *aqud* for *aqui*, *felisista* for *felicista*, *coreligionarios* for *correligionarios*, *extrangeros* for *extranjeros*.

*Extrangeros* is typed the same way in both letters, and the clear part has *perplegidad*: this looks like the writer's spelling, not a slip. We still count it as a hole. No hole comes from a sign that cannot be read.

## Where the clear of the time is not the cipher word
On 13 words that the key reads, the clear typed at the word is another word or form (last line of result.txt). The reading follows the cipher: *valer* (note: orden), *hostiles* (contrarios), *esta* (la), *entidades* (estados), *nuevas* (noticias), *circulan* (entran), *vigilancia* (sensura), *ejercen* (existe), and others. *Privo* has an accent added in ink over its last sign, so *privó*, where the note has *prive*. The notes are thus sometimes a paraphrase, which matters when a hole is filled from them; in the seven holes the note and the key output differ by one letter each.

## How it was done
1. The signs were copied from enlargements of the public scans, and the copy hashed, before `key.tsv` was opened for this work. The first reader had seen the signs of page 1 and a few header lines of the parent tables, and knew the system in outline. SHA-256: transcription.txt `cd41a2a1a31725ee34a22cc25b5f8fd8b2db382daf298f4bb8bd5099d0c4611f`, glosses.tsv `166b42615bf437cc187b553ed8e5d264ca7a357aa89f862e4ba0b34d72e08deb`, as_typed.tsv `b4572a4382ed6c199ae23c0175de960ddd7535b0918f8531ef7e058117c3c3a1`. None was changed afterwards.
2. A second reader, given only the image crops, copied the signs again without the key, the first copy or the values: 132 of 132 words and 992 of 992 signs agree ([second_copy.tsv](second_copy.tsv), with its doubts).
3. The key was applied once; key_output.tsv `46644be960e7754d993d50feb544758518d511cc096c8718fd0893b241c88906`. The holes were then listed.
4. Letters agreeing with the clear of the time: 0.951 of 291 signs on 1471.1 page 2, best of 200 shuffled keys 0.323; 0.950 of 701 signs on 1466.1 pages 2 and 3, best 0.356. The bars of the first round were 0.85, and 0.30 above the best control. This measure was not announced beforehand.

## Limits
- The clear of the time is typed between the lines of the same images. Neither reader could avoid seeing it, so the list of holes could not be fixed before the clear was seen. It was asked of the second reader not to use it.
- Both readers are AI agents of the same model family (Claude Opus). Equal copies do not exclude equal mistakes. No person has checked the signs, the reading or the English.
- Hashes were made on our own machine; there is no outside timestamp.
- Sign doubts: in 1471.1 p2.28 a stroke lies over the second 6; if that word were a hole, page 2 would be 31 of 35 and the letter 70 of 76. In 1466.1 the feet of several signs are under the typed clear (p2.09, p2.30, p2.77, p2.78). Both readers read them alike.
- Four hyphens in 1466.1 (p2.31, p2.65, p2.80, p3.01) and one more seen on enlargement (p3.11) are typed over a faint earlier sign. The hyphen is taken as the correction.
- The pencilled postscript at the foot of 1471.1 page 2 is in clear and is not transcribed.
- The letters were readable at the time through these notes. What is new here is the transcription and the check of the key, not the sense of the letters.

## Files
[transcription.txt](transcription.txt) signs · [as_typed.tsv](as_typed.tsv) with the typist's hyphens and line ends · [glosses.tsv](glosses.tsv) clear of the time · [key_output.tsv](key_output.tsv) · [readings.tsv](readings.tsv) · [holes.tsv](holes.tsv) · [reading.md](reading.md) in context, with English · [second_copy.tsv](second_copy.tsv) · [decode.py](decode.py), [result.txt](result.txt)

Scans: CEHM's public viewer, linked in [../NOTES.md](../NOTES.md); rights reserved, not copied here.

# A ciphered memorandum on a mustering place, Hesse-Darmstadt 1644

**A clear copy confirms 217 of the 223 word forms counted in the ciphertext-only reading, including 172 of the 176 in its conservative count.** The unsigned German *Pronota* of 1644 survive in cipher in HStAD D 4 Nr. 115/5. A fair copy and a corrected draft survive in HStAD E 8 A Nr. 212/2. Version 1.1.0 prints both clear witnesses and tests the earlier reading against them. [Cipher images 12](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_012.jpg) and [13](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_013.jpg) · [Clear manuscripts and collation](WITNESSES.md) · [Cyphersolver entry 1635](https://cyphersolver.com/solve/1635.html)

The key was recovered from the cipher signs before either clear text was located. For the numbers and capital letters, the earlier edition used context and other papers to propose people, places and connecting words. The clear copy supports all 11 proposals at that level. The remaining eight signs now have parallels in the clear text; the wording of 101 and the function of ß remain partly open. No original key sheet has been identified.

## What it says

Landgrave Johann of Hesse-Braubach has asked his brother, Landgrave Georg II of Hesse-Darmstadt, to let him use a mustering place in Georg's Lower County of Katzenelnbogen for three or at most four weeks, outside fortified places and towns. The recruits would pay cash and burden no subjects. Georg makes conditions. He wants to know first whether France will act against the King of Denmark, and he wants the Lower Hessians to permit the recruiting. Otherwise he fears drawing a great enemy on himself, and that Johann's troops would not be safe. If these obstacles were removed he would gladly consent. He counts in return on the King of Denmark and Archbishop Friedrich to protect his interests, and refers to a written declaration dated Friderichsburgk, 13 December 1643.

- [German reading](reading_de.md) and [English translation](translation_en.md), with every hole bracketed
- [Transcription](transcription.txt), and [sign by sign](transcription.tsv) with the position of each sign on the archive image
- [Mechanical decryption](decryption.txt), [key with evidence](key.tsv), [codes](codes.tsv), [word list](words.tsv)
- [How the key was obtained and tested](KEY_METHOD.md), [transcription doubts](TRANSCRIPTION_DOUBTS.md), [alignment of the glossed letters](gloss_113_9.tsv)

## How much is read

| Count | Words in letter signs | With the code signs as holes |
|---|---:|---:|
| Internal: the key's values, and nulls that the text itself supports | 223 of 231 | 223 of 304 |
| Conservative: only nulls that the glossed letters of 1643 also show | 176 of 231 | 176 of 304 |

The counts above measure how many words the earlier edition accepted from the signs. In the fair copy, 185 of the internal 223 and 148 of the conservative 176 also match in spelling when case and punctuation are ignored. Allowing spelling variants, numeral notation and word division gives 217/223 and 172/176. Five internal slots differ grammatically, and one reading remains doubtful. Excluding agreements that required the clear-copy reader to revise the first transcription gives 211/223 and 166/176. The manuscript confirms two of three supplied endings or letters; both clear copies read *gestanden* in place of *gewe‹s›en*. [Slot-by-slot comparison](witnesses/collation.tsv) · [Scoring and nulls](WITNESSES.md)

## The clear papers, and a correction to the catalogue entries

The file's title, in the archive and in Cyphersolver, says that the councillor Johann Christoph Cobe was sent to Duke Friedrich III of Holstein-Gottorp. The clear papers show someone else. The [credential of 26 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_011.jpg) sends Cobe to Friedrich, elected archbishop of Bremen and bishop of Verden, coadjutor of Halberstadt, heir to Norway and duke of Schleswig and Holstein. This is the son of Christian IV who became King Frederick III of Denmark in 1648.

The same papers state the purpose: to negotiate Johann's appointment as lieutenant general of the archbishop's troops, with a regiment of 2,000 foot. The [side memorial of 27 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_018.jpg) tells Cobe to find out whether "Franckreich und Hessen sich deß wesens nicht würden theilhafftig machen" and links this to the mustering places. Georg's conditions are set out in full in both clear witnesses. A May protocol in D 4 Nr. 115/4 records the proposed terms, and a letter of 24 November records the king's decision to defer. [Archival checks](WITNESSES.md#checks-on-the-companion-file-identifications)

## A related letter

The ciphered words in Johann Jacob Wolff von Todenwarth's letter of 22 November 1643 ([published by Cyphersolver](https://cyphersolver.com/todenwarth1643b.html) from Brice Dudout's transcription) probably use this alphabet too. His letter of 15 November does not. We worked from the published sign labels and have not seen the images. See [KEY_METHOD.md](KEY_METHOD.md#todenwarth).

## Earlier work

- The decipherers of 1643, who wrote the clear text into the two letters in D 4 113/9.
- Cyphersolver (Daniel Bourdeau) located the memorandum (catalogue [1635](https://cyphersolver.com/solve/1635.html)) and had already noted that the two letters in 113/9 are deciphered on the page (catalogue [568](https://cyphersolver.com/solve/568.html)). Brice Dudout worked on Georg II's other keys (568) and transcribed the Todenwarth letters.
- An earlier partial reading with OpenAI Codex, made from the cipher signs, had 60 of the words right.

## Check it

Python 3.10 or later, nothing else: `python3 code/replay.py` decodes the whole text again and checks every count, the word list, the reading and the glossed letters. It also verifies the frozen transcriptions, the fair-copy quotations in all 304 slots, the accuracy counts, the null table and the four gloss samples from April 1644. Diplomatic readings and alignments remain editorial judgments. `code/fit/refit.py` repeats the recovery of the key; it needs numpy, a C++ compiler and three free texts from Project Gutenberg.

Images are linked, not copied. See [SOURCES_AND_RIGHTS.md](SOURCES_AND_RIGHTS.md).

## AI disclosure

Anthropic Claude transcribed the text, recovered the key and drafted the reading and the translation. OpenAI Codex made the earlier partial reading. It later checked this one: it copied 21 lines without seeing the transcription, aligned the two glossed letters itself, and corrected the counts and several claims. Google Gemini located the clear witnesses in the lab’s archive search. OpenAI Codex transcribed and collated them for this edition. Claude also coordinated the work. No human specialist has checked the reading word by word. Craig Vander Galien directs the research and is responsible for the edition.

Version 1.1.0 adds the clear witnesses. The DOI for version 1.0.0 is [10.5281/zenodo.25074616](https://doi.org/10.5281/zenodo.25074616). The all-versions record is [10.5281/zenodo.25074615](https://doi.org/10.5281/zenodo.25074615).

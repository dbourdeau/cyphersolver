# A ciphered memorandum on a mustering place, Hesse-Darmstadt 1644

**Read in part. The key was recovered from the cipher signs.** The text is an unsigned German memorandum ("Pronota") of 1644 in the Hessisches Staatsarchiv Darmstadt, D 4 Nr. 115/5, images [12](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_012.jpg) and [13](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_013.jpg), [Cyphersolver catalogue 1635](https://cyphersolver.com/solve/1635.html).

**Not settled**

- The 73 code signs (numbers and capital letters) are unproven. No key sheet was found. Eleven of the 19 codes have a probable meaning from the context and from the clear papers in the same file; eight stay open.
- Whether some signs are nulls. The count depends on it (see below).
- Who wrote the memorandum, and whether anything came of it. It describes a request and conditions, not recruiting that took place.
- Whether it has been printed before. We found no edition; see [PRIOR_ART.md](PRIOR_ART.md).

**What is supported.** Two letters of November 1643 in the same archive, D 4 Nr. 113/9 fol. 2 and fol. 5, carry a decipherment written between the lines at the time. They use the same letter alphabet: our key, fixed before we opened them, agrees with the old decipherment in 227 of 243 signs.

## What it says

With the probable names: Landgrave Johann of Hesse-Braubach has asked his brother, Landgrave Georg II of Hesse-Darmstadt, to let him use a mustering place on Georg's land for three or at most four weeks, outside fortified places and towns. The recruits would pay cash and burden no subjects. Georg makes conditions. He wants to know first whether France will act against the King of Denmark, and he wants the Hessian opposing party, probably Kassel, to stay out. Otherwise he fears drawing a great enemy on himself, and that Johann's troops would not be safe. If these obstacles were removed he would gladly consent. He counts in return on the King of Denmark and Archbishop Friedrich to protect his interests, and refers to a written declaration dated Friderichsburgk, 13 December 1643.

- [German reading](reading_de.md) and [English translation](translation_en.md), with every hole bracketed
- [Transcription](transcription.txt), and [sign by sign](transcription.tsv) with the position of each sign on the archive image
- [Mechanical decryption](decryption.txt), [key with evidence](key.tsv), [codes](codes.tsv), [word list](words.tsv)
- [How the key was obtained and tested](KEY_METHOD.md), [transcription doubts](TRANSCRIPTION_DOUBTS.md), [alignment of the glossed letters](gloss_113_9.tsv)

## How much is read

| Count | Words in letter signs | With the code signs as holes |
|---|---:|---:|
| Internal: the key's values, and nulls that the text itself supports | 223 of 231 | 223 of 304 |
| Conservative: only nulls that the glossed letters of 1643 also show | 176 of 231 | 176 of 304 |

Both counts use our division into words. In three words the signs lack letters, which we supply and mark: welch‹en›, gewe‹s›en, nachthei‹l›. The gap of 47 words between the two counts comes from four signs; [KEY_METHOD.md](KEY_METHOD.md#nulls) gives the evidence for each.

## The clear papers, and a correction to the catalogue entries

The file's title, in the archive and in Cyphersolver, says that the councillor Johann Christoph Cobe was sent to Duke Friedrich III of Holstein-Gottorp. The clear papers show someone else. The [credential of 26 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_011.jpg) sends Cobe to Friedrich, elected archbishop of Bremen and bishop of Verden, coadjutor of Halberstadt, heir to Norway and duke of Schleswig and Holstein. This is the son of Christian IV who became King Frederick III of Denmark in 1648.

The same papers state the purpose: to negotiate Johann's appointment as lieutenant general of the archbishop's troops, with a regiment of 2,000 foot. The [side memorial of 27 June 1644](https://digitalisate-he.arcinsys.de/hstad/d_4/115--5/hstad_d_4_nr_115--5_018.jpg) tells Cobe to find out whether "Franckreich und Hessen sich deß wesens nicht würden theilhafftig machen" and links this to the mustering places. It does not give Georg's conditions; those stand only in the cipher.

## A related letter

The ciphered words in Johann Jacob Wolff von Todenwarth's letter of 22 November 1643 ([published by Cyphersolver](https://cyphersolver.com/todenwarth1643b.html) from Brice Dudout's transcription) probably use this alphabet too. His letter of 15 November does not. We worked from the published sign labels and have not seen the images. See [KEY_METHOD.md](KEY_METHOD.md#todenwarth).

## Earlier work

- The decipherers of 1643, who wrote the clear text into the two letters in D 4 113/9.
- Cyphersolver (Daniel Bourdeau) located the memorandum (catalogue [1635](https://cyphersolver.com/solve/1635.html)) and had already noted that the two letters in 113/9 are deciphered on the page (catalogue [568](https://cyphersolver.com/solve/568.html)). Brice Dudout worked on Georg II's other keys (568) and transcribed the Todenwarth letters.
- An earlier partial reading with OpenAI Codex, made from the cipher signs, had 60 of the words right.

## Check it

Python 3.10 or later, nothing else: `python3 code/replay.py` decodes the whole text again and checks every count, the word list, the reading and the glossed letters. The word division is ours, so the script shows consistency, not independent proof. `code/fit/refit.py` repeats the recovery of the key; it needs numpy, a C++ compiler and three free texts from Project Gutenberg.

Images are linked, not copied. See [SOURCES_AND_RIGHTS.md](SOURCES_AND_RIGHTS.md).

## AI disclosure

Anthropic Claude transcribed the text, recovered the key and drafted the reading and the translation. OpenAI Codex made the earlier partial reading. It later checked this one: it copied 21 lines without seeing the transcription, aligned the two glossed letters itself, and corrected the counts and several claims. Claude also coordinated the work. No human specialist has checked the reading word by word. Craig Vander Galien directs the research and is responsible for the edition.

Zenodo DOI: pending.

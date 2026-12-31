# Rule for bayard1530 (BnF fr. 2976 f. 7r-v), written 31 Dec 2026 before any count or alignment
1. Held-out portion: all of f. 7v (12 cipher lines with their glosses). The key is built on f. 7r only.
2. The signs of f. 7v are copied from the image, then its glosses, and both files are hashed BEFORE the key is built
   and before f. 7v is decoded. No change to them afterwards; later doubts go to a separate file.
3. Labels: targets/bayard1530/legend.md with the added labels of transcriptions A and B.
4. Key: each sign gets the value it has most often in the glossed lines of f. 7r. Status: sure = at least 3 glossed
   places and at least 80 % of them agree; probable = 2 places that agree, or 3 or more with 60-79 %; once = one place.
   A sign with no place stays open. A sign may be a null or a word.
5. Measure, ONE time: each line of f. 7v is decoded with the key and aligned (edit distance) with its gloss.
   Letters are compared after u=v, i=j=y; abbreviations in the gloss are written out in the frozen file;
   a gloss passage we cannot read is '#', matches any run of signs and is not counted. A sign with no value is an error.
   Agreement = 1 - edits / max(letters of the gloss, letters decoded), over all lines, outside '#'.
6. Controls: 200 keys with the values shuffled among the signs (seed 20261231), same measure.
7. The key holds if agreement >= 0.85 AND >= best control + 0.30. Otherwise nothing is committed.
8. Already seen when this was written: the page images with their glosses, NOTES.md, transcriptions A and B (f. 7r) and
   part of gloss_alignment_C.md; while reading them we saw that "pour y parvenir" and "petite" on f. 7r line 11 fit one letter to a sign.
   No sign of f. 7v had been given a value. No blind second copy.

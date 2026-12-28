# birago1572 - rule fixed before the measure (27 Dec 2026)
Known when writing: the files of origin/main 5b0a84a96d9 (key, signs_v2, readings, count 758/836). Not blind to the readings. Not yet opened: images, the slip of no. 87, blind_transcription.txt.
README bar: "a word is read when the key gives it, or the plain text beside it does, with nothing supplied".
A word now marked [?word] becomes sure only if ALL hold:
 R1 every sign of the word is written (no letter supplied, no sign lost in the gutter or under a blot);
 R2 every sign has, in key.tsv or key_additions.tsv, a value from Tomokiyo's table (T, T*), from the slip of the time (87s), or a value R that also stands in at least 2 OTHER words that are sure without it;
 R3 the values, unedited, spell the word (a sign with two listed values may take either); an odd or missing letter = stays a hole;
 R4 the sign forms agree with KubaFracek's blind transcription, or, where that is silent, with the image;
 R5 no other Italian word fits the same letters and the sentence.
 Alternative for no. 87 only: R1 is met or the lost letters are read on the slip, and the slip of the time, copied by a reader who has not seen any reading, gives the same word at the same place ("the plain text beside it does"). A word the slip leaves out or spells into another word does not qualify.
Values that come from context alone stay holes: psi = si, barred 8 = come, bracket alone = del, codes 53 58 67 15, y, X71.
Symmetry: every word now sure that contains a sign failing R2 or a letter the key does not give is demoted to a hole and counted.
Controls: (c1) blind slip copy against no. 87 decode on words already sure: at least 90% agree, else the slip is not used; (c2) each word sign claimed (Sua Maesta, questo, questi, non, ancor) must be given by the slip at every one of its places in no. 87 that the slip covers; one contradiction = that sign stays a hole.
Count: verification_kubafracek/count_words.py, unchanged. Whatever the result, it is reported.

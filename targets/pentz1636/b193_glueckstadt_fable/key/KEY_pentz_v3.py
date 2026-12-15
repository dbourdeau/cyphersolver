# KEY_pentz_v3 (b193, Claude Fable): KEY CHANGE TEST. Made from image 2 of unit 274999 only, BEFORE any decode of image 3.
# Question put: is figure 28 = o a homophone missing from the 1636 table (b157's suspicion)?
# Answer from image 2: NO ADDITION IS FORCED. v3 = the 1636 tables unchanged (T1, T2 exactly as KEY_pentz1636_T1T2.py, md5 8306f733).
# Evidence (image 2, second looks after my frozen transcription and one decode; crops work/sh28.png):
#  - The writer's 1 has two forms: a plain stroke, and a hooked stroke that looks like a 2 without its base stroke.
#  - The three places where o is wanted and both readers read 28 (L06 'bek-o-me', L06/L07 'u-o-n', L09 'k-o-men') have the hooked 1:
#    the same glyph stands in the 16 (= m) next to it and in the 18 of L06 'w-o-rt'. They are 18 = o, the table value.
#  - The one 28 on image 2 with a true z-form 2 (base stroke; L17, marked 28? in my transcription) gives z in 'zur'. Vienna 1636 also has 28 = z ('zuerhalten').
#  - 26 (L11 'holt-26', by form; I had read 16?) may be a second z or a slip; one doubtful instance, not forced, NOT added.
#  - The crossed 7-like sign (L02), 7 and 67 (L04) and the codes 182, 220, 232, 260, 280: no value can be forced; NOT added.
# So the fault was in the transcriptions (b157 and mine), not in the key. The frozen transcriptions stay as they are.
AL="abcdefghiklmnopqrstuwxyz"
T1={37-i:AL[i] for i in range(9)}; T1.update({14+i:AL[9+i] for i in range(15)})
T2={38+i:AL[i] for i in range(9)}; T2.update({61:'n',60:'o',57:'r',56:'s',54:'u'})

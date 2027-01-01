"""The clear words of the sample letter (transcription.txt, f. 73r line 8 to f. 73v line 7) and its 30 written code groups.
Used by both tests (chance.py, unexplained.py). STRETCHES: six stretches, cut by place after the readings were made (so not
blind); every clear word stands in exactly one. LINES: the same words and groups by line of the page, for a check with no
choice in it. Not counted: the drawn signs, the struck group at the head of f. 73r line 10, and the word rab (f. 73v line 3),
which may be clear or code."""
A='قال مولانا السلطان الملك الظاهر له من احد من كذا على كذا بالمترجم الاول'.split()        # f. 73r 8, 10, 11 (black)
B='وحلف له العسكر جميعه وخرج الامر ان يقبضوا'.split()                                    # f. 73r 11 (red), 12, 13
E='على فلان الدين وفلان الدين وينهبوا مالهم وبايع الامرا وسير رسول'.split()              # f. 73r 14, f. 73v 1
F='الى المكان الفلانى وهو يريد ليستنجد عليهم بسبب'.split()                              # f. 73v 2, 3
H='بعد تقبيل الارض وسال الله تعالى عفوا'.split()                                        # f. 73v 4, 5
K='الديوان الكريم واحسانه'.split()                                                      # f. 73v 7
GROUPS=[(c,A) for c in 'لايد قل سعد طعس لكن هر'.split()]+[(c,B) for c in 'مر حد سر عه طهم صهر را صوا'.split()]\
      +[(c,E) for c in 'ور عاكع هب مهم بع بسم'.split()]+[(c,F) for c in 'قاسد نجسد علم'.split()]\
      +[(c,H) for c in 'لعل صا تال هى وع'.split()]+[(c,K) for c in 'كمر سنه'.split()]
SECOND={'قل':'مل','تال':'ببال','هى':'لهى','كمر':'كمن'}   # the second reading's shapes where they differ
ALL=A+B+E+F+H+K
LINES=[(A[:5],[]),([],'لايد قل سعد طعس لكن هر'),(A[5:12],[]),(A[12:]+B[:2],'مر حد'),(B[2:5],[]),(B[5:],'سر عه طهم صهر'),(E[:6],'را صوا'),   # f. 73r 8-14
       (E[6:],'ور عاكع هب مهم بع'),(F[:4],'بسم'),(F[4:],[]),(H[:3],'قاسد نجسد علم'),(H[3:],[]),([],'لعل صا تال هى وع'),(K,[]),([],'كمر سنه')]    # f. 73v 1-8
LINES=[(w,g.split() if g else []) for w,g in LINES]
assert sum((w for w,_ in LINES),[])==ALL and sum((g for _,g in LINES),[])==[c for c,_ in GROUPS]
BY_LINE=[(c,sum((w for w,_ in LINES[max(0,i-1):i+2]),[])) for i,(_,g) in enumerate(LINES) for c in g]   # own line, the one before and the one after

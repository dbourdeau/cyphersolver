"""WRONG WAY UP: first transcription, made before the leaf was turned. Kept only so that the failed cipher tests can be rerun.
L1='K N T P t 9 m 9 m m V E Q X H'.split()
L2='Z S H S H Z 9 4 N Y F m 9 m K U H'.split()
L3='A U H 7 P K S m N 4 Y N B T 9 4 9 m 9 4'.split()
VARIANTS={
 'A all shapes kept apart':[L1,L2,L3],
 'B only clear merges (A=N, t=T, Q=P, B=9, no X)':[[{'t':'T','Q':'P'}.get(x,x) for x in L1 if x!='X'],L2,[{'A':'N','B':'9'}.get(x,x) for x in L3]],
}
FIX={'t':'ט','9':'ב','m':'י','H':'ה','Z':'ל'}

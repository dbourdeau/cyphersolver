from common import *
syn,cnt=J.extract_auto_synsets(T,SG,40,patterns=J.HARDENED_CONCEPT_PATTERNS,unpooled_semitic=True,include_ba_semitic=True)
V='VESSEL'
pic=[('SU-PU',V),('PA-TA-QE',V),('DA-RO-PA',V)]; pa3=[('QA-PA₃',V),('KA-RO-PA₃',V),('SU-PA₃-RA',V)]
ar=[('KU-RO','TOTAL'),('KI-RO','DEFICIT')]
sets={'their CLEAN_8':J.LA_VESSEL_CLEAN_8,'  minus KU-NI-SU':[x for x in J.LA_VESSEL_CLEAN_8 if x[0]!='KU-NI-SU'],
'  minus A-KA-NU':[x for x in J.LA_VESSEL_CLEAN_8 if x[0]!='A-KA-NU'],
'drawn/arith strict (5)':ar+pic,'drawn/arith +PA3 (8)':ar+pic+pa3,'vessels drawn only (6)':pic+pa3}
langs=[l for l in syn['TOTAL']]
for n,A in sets.items():
    p=parse(A); print('\n##',n,[x[0] for x in A])
    for l in langs:
        s={c:syn[c][l] for c in syn}
        if any(not s[c] for _,c in A): print('  ',l,'missing concept'); continue
        o,g=grid_p(p,s); print(f'   {l:13s} LL {o:8.2f}  p_grid {g:.4f}  p_concept {concept_p(p,s)}')
print('\nclosest dictionary words, akkadian/ba_sem/greek')
inv=lambda w:'-'.join(c+v.upper() for c,v in w)
for w,c in parse(J.LA_VESSEL_CLEAN_8+pa3):
    print(inv(w),c,{l:[(inv(x),round(D.cv_distance(w,x),2)) for x in sorted(syn[c][l],key=lambda x:D.cv_distance(w,x))[:2]] for l in('akkadian','ba_sem_admin','greek')})

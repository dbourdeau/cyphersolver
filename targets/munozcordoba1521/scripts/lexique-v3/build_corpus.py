# Corpus castillan 1496-1525 HORS Osuna (aucun texte des liasses OSUNA C.1635/C.1634), pour le lexique V3.
import re,sys,collections,os
B=sys.argv[1]
SRC={ # fichier : type (imprime = OCR d'edition, lecture = nos lectures validees/arbitrees, balisage retire)
'lope-hurtado-1520/sources/danvila_MHE36_p25-29_lope_23sept1520.txt':'imprime',
'lope-hurtado-1520/sources/danvila_MHE36_p688-690_lope_10dic1520_clair.txt':'imprime',
'lopez-ayala-tortosa-1520/sources/gayangos-delafuente-1875_carta-LIII_ocr.txt':'imprime',
'sanchez-1522/transcriptions/R9607_reading.txt':'lecture','sanchez-1522/transcriptions/R9610_reading.txt':'lecture',
'sanchez-1522/transcriptions/R9614_reading.txt':'lecture','sanchez-1522/transcriptions/R9640_reading.txt':'lecture',
'sanchez-1522/transcriptions/R9647_reading.txt':'lecture','carlosV-italia-1520/c10/lecture_52-7_c10.txt':'lecture'}
C=collections.Counter(); per={}
for f,t in SRC.items():
    s=open(os.path.join(B,f),encoding='utf-8',errors='ignore').read()
    s='\n'.join(l for l in s.split('\n') if not l.startswith('#'))
    if t=='lecture':
        s=re.sub(r'<[^>]*>|‹[^›]*›|\[[^\]]*\]',' ',s)   # irresolus / restitues retires
        s=re.sub(r'^\S+\s','',s,flags=re.M)               # numeros de ligne
    s=re.sub(r'-\s*\n\s*','',s)                           # cesures d'edition
    w=re.findall(r"[a-zA-ZñÑçÇáéíóúÁÉÍÓÚüÜ]+",s); per[f]=len(w); C.update(x.lower() for x in w)
open('corpus_freq.tsv','w').write('\n'.join(f'{w}\t{n}' for w,n in C.most_common())+'\n')
print(per,len(C))

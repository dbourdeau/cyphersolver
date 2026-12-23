"""Key of the incense cipher. GLOSS = letters an early hand wrote over the signs on view 71 (y 1135 and 1190), one over each sign.
REST = signs with no gloss there, from words that repeat (bukhur al-kana'is, may'a, labakh, kammun aswad, muql azraq);
EE, BW = j (shahdanaj, jawi, jild, al-jiha), LPM and TRI = f (qunfud, ihfir, lihf, fam, kharuf) after the check on the images."""
import csv,sys
sys.stdout.reconfigure(encoding='utf8')
GLOSS=dict(O='ق',K='د',BN='ي',TL='م',HAT='ه',C='و',VX='ش',LAM='ا',HA='ن',HH='ت',AD='ر',MLY='م',SH='س',N='ب',H='ك',TWO='ز',V='ع',AA='ل',MA='ا')
REST=dict(SAD='ص',LPM='ف',ALY='ل',DD='خ',M='ح',MIM='ز',LAMT='ا',TA='م',AY='و',AYN='ز',DS='ر',SLY='م',I='ا',DL='ر',Y4='خ',EE='ج',BW='ج',TRI='ف',D2=' ',D3=' ',Q1='ا',LA='لا',HT='ت',II='ع')
K={**GLOSS,**REST}
# signs that carry a second (third) letter; the first value is the one decoded, a choice of another is marked in the reading
SECOND=dict(SAD='ضط',HAT='ف',VX='غ')
OTHER=('10 y=1520','64 y=895','106 y=1590','109 y=830','39 y=865','57 y=430')  # other sign sets or separated ordinary letters: not this alphabet
if __name__=='__main__':
    n=k=0
    for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        t=''
        for g in (r['signs'] or '').split():
            if g[0]=='{' or g[-1]=='}': t+=g; continue
            q=g.rstrip('?'); n+=q not in('D3','D2'); k+=q in K and q not in('D3','D2'); t+=K.get(q,'<'+g+'>')
        print(r['view'],r['line'][:16],'|',(r['before'] or '')[-22:],'| [',t,']')
    print('signs',n,'valued',k)

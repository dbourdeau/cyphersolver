"""names.py BASE TEXT: lines holding two or more colophon words (names, son of, the priest, I wrote ...) in any simple letter cipher.
The shift systems nobody used serve as the chance level."""
import sys,re,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hebcipher import SYS,INV,dec,FIN
W='''אברהמ יצחק יעקב יוספ יהודה משה אהרנ שלמה דוד שמואל ישראל אליהו אלעזר אליעזר יהושע ישועה עמרמ מנחמ נתנ נתנאל נסימ חלפונ
 שמעונ לוי ראובנ בנימינ חייא זכריה עובדיה עזרא נחמיה ירמיה ישעיה יחזקאל דניאל מבשר סעדיה שמריה שבתי שרירא האיי פינחס מרדכי יצליח
 מצליח צדקה שאול חנניה חננאל טוביה יואל יונה אפרימ מנשה עלי הלל כלב גרשמ שלומ מאיר ברוכ בנ בר הכהנ הלוי החזנ הסופר המלמד הרופא הזקנ
 התלמיד המשורר הפרנס השר הנשיא אני כתבתי כתב נכתב הכותב הספר חזק אמנ סלה לעולמ ועד נוחו עדנ זלהה זצל רוח תניחנו חתמ שמי ברכה ושלומ
 אלהימ יהוה אדני עבד הקטנ הצעיר תלמיד קנה לנפשו שנת לשטרות ליצירה בחדש'''.split()
base=collections.Counter(w for l in open(sys.argv[1],encoding='utf-8') for w in l.split())
E=collections.defaultdict(dict)
for nm in INV:
    for w in W:
        e=dec(w,INV[nm])
        if len(w)>=2 and (base[e]<=(1 if len(w)<4 else 3) or e=='שט') and e!=w: E[e][nm]=w
C=collections.Counter(); page='';n=0
for l in open(sys.argv[2],encoding='utf-8'):
    if l.startswith('==> '): page=l[4:49];n=0;continue
    n+=1
    ws=re.findall('[א-ת]+',l.replace("'",'').translate(FIN)); h=collections.defaultdict(list)
    for w in set(ws):
        for nm,p in E.get(w,{}).items(): h[nm].append((w,p))
    for nm,x in h.items():
        s=sum(len(a) for a,_ in x)
        if len(x)>=2 and s>=7 or any(len(a)>=5 for a,_ in x): C[nm]+=1; print(s,nm,page,n,' '.join(a+'='+b for a,b in x),l.strip()[:140],sep='\t')
print(C,file=sys.stderr)

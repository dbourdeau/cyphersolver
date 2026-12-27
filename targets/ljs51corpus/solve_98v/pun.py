"""98v.10: do other verses join the freedwoman/tadbir/inheritance vocabulary, or put a verb of S17's frame before 'land'?
Verse windows of three lines over lang/corpora/ar-*.txt. Run from the repository root."""
import glob, re, unicodedata
def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFKD', t) if not unicodedata.combining(c)).replace('ـ', '')
    return re.sub(r'[إأآٱ]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه')
A = re.compile(r'\b[وفب]?(?:ال)?(?:عتيق|معتق|مدبر|عتق)\w*'); D = re.compile(r'\b[وف]?(?:دبر(?:ت|ته|تها|ها|ه)|تدبير|مدبره?)\b')
H = re.compile(r'\b[وف]?(?:ورثت|ورثته|ورثتها|ارث|ارثها|ميراث|ورثه|وارث)\w*'); G = re.compile(r'\b(?:ور.ت)\s+(?:ال)?ارض\w*')
W = re.compile(r'\b[وف]?(?:فروه|فروتي|فروتها|جبه|جبتي|ثوب|قميص|طيلسان)\b')
seen = set(); n = 0
for f in sorted(glob.glob('lang/corpora/ar-*.txt')):
    ls = [norm(x) for x in open(f, encoding='utf8')]
    for i in range(len(ls)):
        w = ' / '.join(ls[i:i + 2]); 
        if len(w) > 400: w = w[:400]
        a, d, h, g, c = (bool(x.search(w)) for x in (A, D, H, G, W))
        t = [k for k, v in dict(garment_tadbir=c and d, freed_tadbir=a and d, tadbir_inherit=d and h, freed_inherit_garment=a and h and c, frame_land=g).items() if v]
        if t:
            k = re.sub(r'\W', '', w)[:60]
            if k in seen: continue
            seen.add(k); n += 1; print(f.split('ar-')[1][:-4], i + 1, '+'.join(t), '|', w.strip()[:230].replace('\n', ' '))
print('windows', n)

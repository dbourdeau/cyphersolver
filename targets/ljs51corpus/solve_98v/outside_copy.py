"""98v.10: look for a copy of the verse in Mamluk biographical and literary works of the OpenITI corpus (read over the network, nothing
stored). Lists the files of the 750-1100 AH repositories that match AUTHORS, then greps each text for the verse and its rarer pairs."""
import re, json, sys, unicodedata, urllib.request, concurrent.futures as cf
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'python'}), timeout=120).read()
def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFKD', t) if not unicodedata.combining(c)).replace('ـ', '')
    t = re.sub(r'[إأآٱ]', 'ا', t).replace('ى', 'ي').replace('ة', 'ه')
    return ' '.join(re.findall('[ء-ي]+', t))
AUTHORS = re.compile(r'Safadi|IbnNubata|IbnFadlAllah|Cumari|IbnHijja|IbnHajar|Kutubi|IbnHabib|IbnWardi|Subki|Qalqashandi|IbnTaghribirdi|IbnAbiHajala|Ibshihi|Nawaji|Maqrizi|Suyuti|Hilli|Qirati|Macmar|Isfahani|IbnQadiShuhba|Sakhawi|Shihab', re.I)
AR = r'[ء-ي]*'
PAT = {'opening': rf'\bلي فروه لم\b', 'l.2': r'طولا جعلت عرضها', 'l.3': rf'\bعتيقه (?:د|خ|ص|س|ح|ك)برتها', 'l.4': r'فاعجب ور.ت', 'end': r'\bور.ت ارضها',
       'fur+arda': rf'\bفرو[هت]{AR} (?:\S+ ){{0,12}}ارضها', 'fur+atiqa': rf'\bفرو[هت]{AR} (?:\S+ ){{0,12}}عتيق', 'Durayhim': r'ابن الدريهم|ابن دريهم'}
def trees():
    for r in ['0750AH', '0775AH', '0800AH', '0825AH', '0850AH', '0875AH', '0900AH', '0925AH']:
        try: d = json.loads(get(f'https://api.github.com/repos/OpenITI/{r}/git/trees/master?recursive=1'))
        except Exception as e: print('tree', r, e); continue
        best = {}
        for x in d['tree']:
            p = x['path']
            if x['type'] == 'blob' and re.search(r'-ara\d(\.\w+)?$', p) and not p.endswith('.yml') and AUTHORS.search(p):
                k = p.split('/')[-2]
                if k not in best or x.get('size', 0) > best[k][1]: best[k] = (p, x.get('size', 0))
        for p, s in best.values(): yield r, p, s
L = list(trees()); print('works', len(L), 'MB', round(sum(s for *_, s in L) / 1e6))
def one(a):
    r, p, s = a
    try: t = norm(get(f'https://raw.githubusercontent.com/OpenITI/{r}/master/{p}').decode('utf8', 'ignore'))
    except Exception as e: return p, [('error', str(e))]
    return p, [(k, t[max(0, m.start() - 90):m.end() + 130]) for k, v in PAT.items() for m in list(re.finditer(v, t))[:12]]
with cf.ThreadPoolExecutor(4) as ex:
    for p, h in ex.map(one, L):
        for k, c in h: print(p.split('/')[-1], '|', k, '|', c, flush=True)
print('done')

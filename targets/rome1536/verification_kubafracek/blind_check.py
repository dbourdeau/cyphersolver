"""Blind check of rome1536 (KubaFracek, 23 Dec 2026).

  python targets/rome1536/verification_kubafracek/blind_check.py compare R4239L1
  python targets/rome1536/verification_kubafracek/blind_check.py compare R4238
  python targets/rome1536/verification_kubafracek/blind_check.py decode  R4239L1

compare: aligns the blind sign-by-sign transcription (macon_key.md aliases) with the pass-5 value-class
transcription (pass5/*_trans.txt) line by line (difflib), and lists every difference.
decode:  decodes the blind transcription of R4239 letter 1 with the Mascon key, after the two corrections
that the image check gave against the blind record (CORR below); upper case = a sign marked doubtful.
"""
import sys, os, re, difflib, collections
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__)); P5 = os.path.join(HERE, '..', 'pass5')
# pass-5 token -> blind alias (same sign class)
T2M = {'nE':'n','S6':'6','Uv':'V','R27':'R','Lx':'X','Eo':'o','F':'F','A3':'3','I':'A','C4':'4','Tg':'G','D5':'5','Up':'U',
 'Mq':'M','Rr':'r','Gh':'g','N7':'7','O2':'D','Nx':'N','Eb':'b','Pc':'P','Pn':'=','E9':'9','Um':'m','A8':'8','L10':'l','Il':'L',
 'LL':'W','I#':'H','A+':'+','Of':'f','OD':'D','H':'h','Q':'q','ET':'&','Tx':'T','Sr':'s','Sinf':'C','M1':'1','B':'z','PP':'w',
 'RR':'E','X':'x','FF':'J','Ft':'J','Z':'s','SS':'S','Cr':'c','Y':'y','20':'[20]','30':'[30]','40':'[40]','60':'[60]','?':'?'}
# blind alias -> plain value (macon_key.md; J = triangle-headed 4 = F, see comparison_R4239_L1.md)
VAL = {'3':'a','8':'a','+':'a','z':'b','4':'c','c':'c','5':'d','9':'e','o':'e','b':'e','F':'f','J':'f','g':'g','h':'h','A':'i',
 'L':'i','H':'i','l':'l','X':'l','W':'ll','1':'m','M':'m','7':'n','N':'n','f':'o','D':'o','=':'p','P':'p','w':'pp','q':'q',
 'R':'r','r':'r','E':'rr','6':'s','C':'s','s':'s','S':'ss','G':'t','T':'t','U':'u','m':'u','V':'u','x':'x','&':'&','n':'',
 '[20]':'<EMPEREUR>','[30]':'<PAPE>','[40]':'<ROY>','[60]':'<60>'}
CORR = {('R06', 4): 'U', ('R28', 29): 'X'}   # blind sign position (1-based, clear text left out) -> corrected alias
SETS = {
 'R4239L1': ('blind_transcription.txt', 'R4239_trans.txt',
             {**{f'R{i:02d}': f'35r_L{i:02d}' for i in range(2, 36) if i != 12},
              **{f'V{i:02d}': f'35v_L{i:02d}' for i in range(1, 19)}}),
 'R4238': ('blind_transcription_R4238.txt', 'R4238_trans.txt',
           {**{k: f'L{i + 1:02d}' for i, k in enumerate([f'A{i:02d}' for i in range(11)] + [f'B{i:02d}' for i in range(1, 14)])},
            **{f'C{i:02d}': f'R{i:02d}' for i in range(1, 5)}})}

def blind(fn):
    d = {}
    for l in open(fn, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k, r = l.rstrip('\n').split(' ', 1)
        r = re.sub(r'\{[^}]*\}', ' ', r)
        toks = []
        for t in re.findall(r'\[[^\]]*\]|\S+', r):
            doubt = t.endswith('?') and len(t) > 1 and not t.startswith('[')
            b = t[:-1] if doubt else t
            toks.append(('n' if b == '~' else b, doubt))
        d[k] = toks
    return d

def trans(fn):
    d = {}
    for l in open(fn, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k, s = l.rstrip('\n').split('\t')[:2]
        toks = []
        for t in s.split():
            if t == '|': continue
            if t == '~': t = 'nE'
            al = re.match(r'\{(.*)\}', t).group(1).split('|') if t.startswith('{') else [t]
            toks.append([T2M.get(a, a) for a in al])
        d[k] = toks
    return d

def compare(name):
    bf, tf, M = SETS[name]
    B = blind(os.path.join(HERE, bf)); T = trans(os.path.join(P5, tf))
    st = collections.Counter(); rows = []
    for bk, tk in M.items():
        b = B[bk]; t = T.get(tk, [])
        bs = [x[0] for x in b]; ts = [x[0] for x in t]
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, bs, ts, autojunk=False).get_opcodes():
            if op == 'equal': st['same sign'] += i2 - i1; continue
            if op == 'replace' and i2 - i1 == j2 - j1:
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    if bs[i] in t[j]: st['same sign (one of the pass-5 alternatives)'] += 1; continue
                    sv = VAL.get(bs[i], '?') == VAL.get(ts[j], '!')
                    st['other sign, same value' if sv else 'other sign'] += 1
                    rows.append(f"{bk}/{tk} pos {i + 1}: blind {bs[i]}{'?' if b[i][1] else ''} | pass5 {'|'.join(t[j])}{' (same value)' if sv else ''}")
            else:
                st['signs in unequal runs'] += max(i2 - i1, j2 - j1)
                rows.append(f"{bk}/{tk} pos {i1 + 1}: {op} blind [{' '.join(bs[i1:i2])}] | pass5 [{' '.join('|'.join(x) for x in t[j1:j2])}]")
    nb = sum(len(B[k]) for k in M); nt = sum(len(T.get(v, [])) for v in M.values())
    print(f'{name}: blind signs {nb}, pass-5 signs {nt}, lines {len(M)}')
    for k, v in st.items(): print(f'  {k}: {v}')
    print('\n'.join(rows))

def decode(name):
    bf = SETS[name][0]
    for l in open(os.path.join(HERE, bf), encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        k, r = l.rstrip('\n').split(' ', 1)
        out, pos = [], 0
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', r):
            if t.startswith('{'): out.append(' ' + t + ' '); continue
            pos += 1
            doubt = t.endswith('?') and len(t) > 1 and not t.startswith('[')
            b = t[:-1] if doubt else t
            b = CORR.get((k, pos), 'n' if b == '~' else b)
            v = VAL.get(b, '[?]')
            out.append(v.upper() if doubt else v)
        print(k, ''.join(out))

if __name__ == '__main__':
    {'compare': compare, 'decode': decode}[sys.argv[1]](sys.argv[2])

"""Make one EM pair for a letter: the settled cipher (all groups, clear passages dropped) against its translation
with the original's clear passages removed (word blocks of 3 or more matching the clear text, in order).
Usage: python3 -I letter_pair.py TARGET_DIR SETTLED.tsv TRANSLATION.tsv  -> JSON {"tokens": [...], "plain": "..."} on stdout,
report on stderr. TARGET_DIR gives verification/prep_tokens.py and prep_reference.py."""
import sys, re, json, difflib, subprocess
T, S, R = sys.argv[1:4]
sys.path.insert(0, T + '/verification'); from prep_tokens import prep
import unicodedata
VE = re.compile(r'V\s*\[?u?e?s?t?r?a?\]?\s*\.?\s*E\s*\[?x?c?e?l?e?n?c?i?a?\]?\.?(?=\W|$)')
def pre(s):  # the whole-text steps of prep_reference.py
    s = re.sub(r'\[\.\.+\]', '', s); s = VE.sub(' ue ', s); s = re.sub(r'(?i)vuestra\s+excelencia', ' ue ', s)
    return s.replace('[', '').replace(']', '').replace('?', '')
def norm(s):  # the per-letter steps of prep_reference.py
    s = s.lower().replace('ç', 'c').replace('ñ', 'n')
    s = ''.join(ch for ch in unicodedata.normalize('NFD', s) if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('v', 'u').replace('j', 'i'))
toks, clear = [], []
for l in open(S, encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4: continue
    for t in re.findall(r'\{[^}]*\}|\S+', f[3]):
        if t.startswith('{'): clear.append(t[1:-1]); continue
        x = prep(t)
        if x and x not in ('|', '?'): toks.append(x)
trans = ' '.join(l.rstrip('\n').split('\t')[3] for l in open(R, encoding='utf-8') if l.count('\t') >= 3)
trans = pre(re.sub(r'=\s+', '', trans))
tw = [w for w in trans.split() if norm(w)]; cw = [norm(w) for w in pre(' '.join(clear)).split() if norm(w)]
tn = [norm(w) for w in tw]
keep = [True] * len(tw); removed = 0
for a, b, n in difflib.SequenceMatcher(None, tn, cw, autojunk=False).get_matching_blocks():
    if n >= 3:
        for i in range(a, a + n): keep[i] = False
        removed += n
plain = ''.join(w for w, k in zip(tn, keep) if k)
print(json.dumps({'tokens': toks, 'plain': plain}))
print(f'{S}: {len(toks)} groups, translation {len(tw)} words, {removed} clear words removed, {len(plain)} letters, ratio {len(plain)/max(1,len(toks)):.2f}', file=sys.stderr)

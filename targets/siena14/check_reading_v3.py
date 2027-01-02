"""Check that transcripts/no14_v3_reading.md says what the word table says, word for word.
S, D and O stand as plain words, L as [?word], U as [...], K as <..>, C as the word. Exit 1 on any difference."""
import csv, pathlib, re, sys, unicodedata, difflib
H = pathlib.Path(__file__).resolve().parent / 'transcripts'
def flat(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub(r"[.,;:'’ ]", '', s).replace('v', 'u')
W = []
for r in csv.DictReader(open(H / 'no14_v3_words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['read as'].startswith('-') and W and W[-1][0].endswith('-'):
        W[-1] = [W[-1][0][:-1] + r['read as'][1:], max(W[-1][1], r['status'], key='SDLOU'.index)]
    else: W.append([r['read as'], r['status']])
exp = [x for w, s in W for x in (['[...]'] if s == 'U' else [w if w[0] == '<' else '<' + w.strip('()') + '>'] if s == 'K' else
       ['[?' + flat(w) + ']'] if s == 'L' else [flat(w)])]
t = open(H / 'no14_v3_reading.md', encoding='utf-8').read().split('## Reading', 1)[1]
got = [x if x[0] in '[<' and x != '[...]' and x[0] == '<' else x for x in re.findall(r'\[\.\.\.\]|\[\?[^\]]*\]|<[^>]*>|[^\s\[\]<>]+', t)]
got = [x if x == '[...]' or x[0] == '<' else '[?' + flat(x[2:-1]) + ']' if x[0] == '[' else flat(x) for x in got]; got = [x for x in got if x]
a, b = '|'.join(exp), '|'.join(got); bad = 0
for op, i, j, k, l in difflib.SequenceMatcher(None, exp, got, autojunk=False).get_opcodes():
    if op != 'equal' and ''.join(exp[i:j]) != ''.join(got[k:l]): bad += 1; print('table', exp[i:j], ' reading', got[k:l])
print(len(exp), 'words in the table;', bad, 'differences'); sys.exit(bool(bad))

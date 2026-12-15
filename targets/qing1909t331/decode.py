"""Decode telegram 331 with key.tsv: python decode.py > decryption.txt (writes nothing else)."""
import re, csv, os
H = os.path.dirname(os.path.abspath(__file__))
key = {r['code']: (r['reading'], r['grade']) for r in csv.DictReader(open(os.path.join(H, 'key.tsv'), encoding='utf8'), delimiter='\t')}
CLEAR = {'1120': '外', '0523': '務', '6752': '部', '0015': '丞', '0639': '參', '1016': '堂', '0971': '均', '7003': '鑒', '3163': '洪'}
lines = [l for l in open(os.path.join(H, 'transcription.txt'), encoding='utf8') if not l.startswith('#')]
gs = re.findall(r'\b\d{4}\b', ''.join(lines))
out = []
for i, g in enumerate(gs):
    if i < 9:
        out.append(f'{g}\t{CLEAR[g]}\tclear (public code)')
    else:
        ch, k = key.get(g, ('□', 'U'))
        out.append(f'{g}\t{ch if k != "U" else "[" + ch + "?]"}\t{k}')
print('group\treading\tgrade (C parallel text, P probable, U unread; clear = public Chinese Telegraph Code)')
print('\n'.join(out))
body = [l.split('\t') for l in out[9:]]
print('\n# body:', ''.join(b[1] for b in body))
print('# groups in body:', len(body), '| C', sum(b[2] == 'C' for b in body), '| P', sum(b[2] == 'P' for b in body), '| U', sum(b[2] == 'U' for b in body))

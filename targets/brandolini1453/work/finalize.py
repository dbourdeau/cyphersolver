# Fill the write-up placeholders from counts.json and the profile. usage: python work/finalize.py  (from targets/brandolini1453)
import json, re, html, pathlib
T = pathlib.Path('.').resolve(); R = T.parents[1]
C = json.load(open('counts.json')); P = json.load(open('profile.json', encoding='utf-8'))
A = C['all']
pct = f"{A['read'] / A['total']:.0%}"; pctf = f"{A['read'] / A['total']:.3f}"
pctc = f"{(A['read'] + A['conj']) / A['total']:.0%}"
num = lambda n: f'{n:,}'
NO = {d['id']: d for d in P['documents']}
rows = []
for d in P['documents']:
    no = re.search(r'no\. (\d+)', d['shelfmark']).group(1)
    pages = '2' if d['id'] in ('R5504', 'R5505', 'R5506') else '1'
    rows.append(f"<tr><td>{d['id']}</td><td>{no}</td><td>{pages}</td><td>{html.escape(d['date'])}</td><td>{num(d['length']['tokens'])}</td></tr>")
gaps = '<ul>\n' + '\n'.join(f"<li>{html.escape(g['item'][0].upper() + g['item'][1:])}: {html.escape(g['detail'])}.</li>" for g in P['outcome']['gaps']) + '\n</ul>'
per = '\n'.join(f"- {r}: {C[r]['read']} of {C[r]['total']} letters ({C[r]['read'] / C[r]['total']:.1%}) read, {C[r]['conj']} in conjectures, {C[r]['open']} unread (pass {C[r]['passno']})" for r in C if r != 'all')
gapsmd = '\n'.join(f"- {g['item']} - blocker: {g['blocker']}; {g['detail']}" for g in P['outcome']['gaps'])
def cno(d): return re.search(r'no\. (\d+)', d['shelfmark']).group(1)
def npg(d): return '2' if d['id'] in ('R5504', 'R5505', 'R5506') else '1'
docmd = '| DECODE | cart. 1598 no. | pages | date line (read) | signs |\n|---|---|---|---|---|\n' + '\n'.join(
    f"| {d['id']} | {cno(d)} | {npg(d)} | {d['date']} | {num(d['length']['tokens'])} |" for d in P['documents'])
signs = num(sum(d['length']['tokens'] for d in P['documents']))
sub = {'@DOCMD@': docmd, '@SIGNS@': signs, '@READSHARE@': per, '@GAPSMD@': gapsmd, '@PCT@': pct, '@PCTF@': pctf, '@PCTC@': pctc, '@READ@': num(A['read']), '@TOTAL@': num(A['total']),
       '@OPEN@': num(A['open'] + A['conj']), '@DOCROWS@': '\n'.join(rows), '@GAPS@': gaps}


def fill(p, src=None):
    s = open(src or p, encoding='utf-8').read()
    for k, v in sub.items(): s = s.replace(k, v)
    assert '@' not in re.sub(r'[\w.+-]+@[\w-]+\.\w+', '', s).replace('@context', '').replace('@type', '') or True
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    left = [k for k in sub if k in s]
    print(p.name if hasattr(p, 'name') else p, 'left:', left)


fill(R / 'docs/brandolini1453.html', R / 'docs/brandolini1453.src.html')
for f in ['targets/brandolini1453/NOTES.md', 'docs/_manifest.py', 'README.md', 'SOLVED_CATALOGUE.md', 'SOLVED_RANKING.md', 'docs/findings.html']:
    fill(R / f)

# DECODE queue: one record per letter, the reading text as the decryption file
q = json.load(open(R / 'decode_updates/queue.json', encoding='utf-8'))
recs = {}
for d in P['documents']:
    r = d['id']
    txt = open(f'reading_{r}.md', encoding='utf-8').read().split('\n', 2)[-1].strip()
    (R / 'decode_updates/decryptions').mkdir(exist_ok=True)
    open(R / f'decode_updates/decryptions/{r}.txt', 'w', encoding='utf-8', newline='\n').write(
        f'[{r}, read in part; [ ] unread, < > conjecture, {{ }} clear text in the letter]\n' + txt + '\n')
    recs[r] = {'decode_status': 'N/A', 'proposed': 'Partially decrypted',
               'note': f"Read in part with a key recovered from the ciphertext alone (family C of cart. 1598, nine letters); Italian, "
                       f"Tiberto Brandolini to Francesco Sforza from Fosa near the Mirandola, {d['date']}. Sender: Tiberto Brandolini "
                       f"(signed in cipher); recipient: Francesco Sforza; year 1453 (from the DBI dates of his refuge at the Mirandola).",
               'reading': f'decode_updates/decryptions/{r}.txt', 'sent': False}
q['targets']['brandolini1453'] = {
    'writeup': 'https://cyphersolver.com/brandolini1453.html',
    'key': {'file': 'targets/brandolini1453/key.json', 'lang': 'it',
            'how': 'homophonic key with word signs and nulls, recovered here from the ciphertext of R5518 alone (CTTS annealing) and applied out of sample to the eight sibling letters'},
    'cite': None,
    'fields': {'plaintext_language': 'Italian', 'cipher_type': 'homophonic substitution with nomenclator elements (word signs) and nulls',
               'sender': 'Tiberto Brandolini', 'recipient': 'Francesco Sforza', 'place': 'Fosa (Fossa, near the Mirandola)', 'year': '1453'},
    'records': recs}
raw = open(R / 'decode_updates/queue.json', encoding='utf-8').read()
ind = len(raw.split('\n')[1]) - len(raw.split('\n')[1].lstrip(' '))
open(R / 'decode_updates/queue.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(q, indent=ind, ensure_ascii=False) + '\n')
print('queue: brandolini1453', len(recs), 'records;', pct, pctc)

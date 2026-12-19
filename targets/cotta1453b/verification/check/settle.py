"""Rebuild transcription_r54*.txt from reader I's files: first choice of alternatives, reader notes in square brackets -> {x},
rcH -> rcH. (as settled in cotta1453), plain lambdas -> g or a by lam_choose.py, signatures re-read on the images.
usage: python3 settle.py   (needs it_lexicon_top30000.tsv from make_lexicon.py here); writes ../../transcription_*.txt"""
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(here, '..', '..')
fix = {'R5437': {'L06': 'Idem fidelissimus servitor + Petrus Cotta manu propria'},
       'R5443': {'L19': 'Idem fidelissimus servitor + Petrus Cotta manu propria'},
       'R5444': {'L14': 'Idem servitor + Petrus Cotta manu propria'}}
for L in ('R5437', 'R5443', 'R5444', 'R5467'):
    out = []
    for ln in open(os.path.join(here, '..', 'reader_I', f'{L}.txt')).read().splitlines():
        if not re.match(r'^L\w+:', ln): continue
        lab, body = ln.split(':', 1); nb = ''
        for p in re.split(r'(<clear>.*?</clear>)', body):
            if p.startswith('<clear>'): nb += ' ' + p + ' '; continue
            p = re.sub(r'\[[^\]]*\]', ' {x} ', p); toks = []
            for t in p.split():
                if t == '/': toks.append(t); continue
                if not t.startswith('{') and '|' in t: t = t.split('|')[0]
                if t != '?': t = t.rstrip('?')
                if t == 'rcH': t = 'rcH.'
                toks.append(t)
            nb += ' ' + ' '.join(toks)
        out.append(lab + ': ' + ' '.join(nb.split()))
    tmp1 = tempfile.mktemp(); tmp2 = tempfile.mktemp()
    open(tmp1, 'w').write('\n'.join(out) + '\n')
    subprocess.run([sys.executable, os.path.join(here, 'lam_choose.py'), tmp1, tmp2], check=True)
    res = []
    for ln in open(tmp2).read().splitlines():
        lab, body = ln.split(':', 1)
        if lab in fix.get(L, {}):
            c = '<clear>' + fix[L][lab] + '</clear>'
            body = ' ' + re.sub(r'<clear>.*?</clear>', c, body) if '<clear>' in body else body + ' ' + c
        res.append(lab + ':' + body)
    hdr = f'# {L}: settled transcription (reader I, blind, with the cotta1453 sign catalogue; plain lambdas assigned g or a by verification/check/lam_choose.py; rcH read as rcH. as in cotta1453). Tokens in braces are shapes not in the catalogue (holes).\n'
    open(os.path.join(T, f'transcription_{L.lower()}.txt'), 'w').write(hdr + '\n'.join(res) + '\n')

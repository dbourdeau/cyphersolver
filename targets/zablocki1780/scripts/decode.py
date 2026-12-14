"""Decoder: apply a key file to a cipher transcription, group by group, nothing edited (the decryption).
Same rules as the frozen decoder of 3 Dec 2026 (decryptions/v6_4_frozen/decode.py; scripts/frozen/), with paths relative
to this folder and the cipher files named in a list instead of found by file time.

    python3 -I scripts/decode.py KEY.tsv LIST.tsv OUTDIR        (run from the target folder)
LIST.tsv: lines '<despatch>\t<cipher transcription path>'. Output: OUTDIR/DECODE_No<n>.txt and OUTDIR/COVERAGE.tsv.
Marks: plain = S/P value; (x) = T value; [code] = no value; [?code] = doubtful group; {clear} = clear text in the
original; punctuation groups 3371-3383 as signs. 3078 is never given a value (decoder note N10). A lettered group with no
key line of its own takes the bare number's value (the frozen rule; decoder note N3 says this should be a gap: open)."""
import re, sys, os
keyf, listf, outd = sys.argv[1:4]
key = {}
for l in open(keyf, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t = l.rstrip('\n').split('\t')
    if t[0] == 'code': continue
    key[t[0]] = (t[1], t[2])
STOP = {'3375': '(', '3376': ')', '3371': '¶', '3377': ',', '3378': '.', '3380': ';', '3381': '.', '3382': '«', '3383': '»', '3374': '—'}
HEAD = sys.argv[4] if len(sys.argv) > 4 else '# Decoded with %s. Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group; {clear} = clear text in the original.' % os.path.basename(keyf)
os.makedirs(outd, exist_ok=True)
out = ['despatch\tgroups\tS\tP\tT\tN_or_none\tunsure\tmarks\tSP_share']
for row in open(listf, encoding='utf-8'):
    if row.startswith('#') or not row.strip() or row.startswith('no\t'): continue
    n, f = row.rstrip('\n').split('\t')[:2]
    cnt = dict(g=0, S=0, P=0, T=0, X=0, U=0, M=0); text = []
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        l = re.sub(r'\{[^}]*\}', ' [clear] ', l.split(' #')[0]); t = l.split()
        if t[0].endswith('CW'): continue
        rowo = []
        for g in t[1:]:
            if g == '[clear]': rowo.append('{clear}'); continue
            if g == '--': continue
            cnt['g'] += 1; raw = g.replace('^', '').lstrip('~'); unsure = '?' in raw; c = raw.replace('?', '').replace('_', '')
            if unsure: cnt['U'] += 1; rowo.append(f'[?{c}]'); continue
            base = re.sub(r'[a-z]$', '', c)
            if base in STOP and c == base: cnt['M'] += 1; rowo.append(STOP[base]); continue
            v = None if base == '3078' else (key.get(c) or (key.get(base) if c != base else None))
            if v and v[1] in ('S', 'P', 'T'):
                cnt[v[1]] += 1; rowo.append(v[0] if v[1] != 'T' else f'({v[0]})')
            else: cnt['X'] += 1; rowo.append(f'[{c}]')
        text.append(t[0] + '  ' + ' '.join(rowo))
    w = cnt['g'] - cnt['M']
    out.append(f"{n}\t{cnt['g']}\t{cnt['S']}\t{cnt['P']}\t{cnt['T']}\t{cnt['X']}\t{cnt['U']}\t{cnt['M']}\t{(cnt['S']+cnt['P'])}/{w}={100*(cnt['S']+cnt['P'])/w:.1f}%")
    open(os.path.join(outd, f'DECODE_No{n}.txt'), 'w', encoding='utf-8').write(HEAD + '\n' + '\n'.join(text) + '\n')
open(os.path.join(outd, 'COVERAGE.tsv'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[-3:]))

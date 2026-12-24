# AI work (Claude Fable 5.2 subagent, for Malcolm McBratney), not checked by a person. Not frozen: the lead freezes and stamps.
"""Decoder v9 (Z13, v1.0 19Dec2026): apply a key file to a cipher transcription, group by group, nothing edited.
A new file. scripts/decode.py (sha256 3b1e42e9...) is untouched and stays the decoder of record for v8.

    python3 -I decode_v9.py KEY.tsv LIST.tsv OUTDIR [HEADER LINE] [options]
LIST.tsv: lines '<despatch>\t<cipher transcription path>'. Output: OUTDIR/DECODE_No<n>.txt and OUTDIR/COVERAGE.tsv.
Marks: plain = S/P value; (x) = T value; [code] = no value; [?code] = doubtful group; {clear} = clear text in the
original; punctuation groups 3371-3383 as signs.

Three points differ from decode.py (Z12 README section 4.7; Z13 README Job A):
 1. FALLBACK REMOVED. A lettered number with no key line of its own prints as no value, with its full label
    ([326d]), and is counted in N_or_none. It no longer takes the bare number's value. This is decoder notes N7 and
    N8 of key/v6_4/key_v6_4_decoder_notes.tsv (the header of decode.py calls the rule "N3", the name the 1792 test
    used for its fallback list). --fallback-hint prints [326d~magazin] instead (N7's hint form); still no value.
 2. 3078 stays without a value, as in decode.py: RUN_LOG 2026-12-03T12:29:47Z set "3078 forced to no value in the
    decoder (N10)" as a rule before the v6.4 test. It was not a temporary test, so it is not undone here. Note N10
    itself would print -ente inside a sentence; that half of N10 is not applied (open, Z13 README).
 3. 3377 and 3378 print the sign the KEY gives (key v8: 3377 ':' and 3378 ','), the one stated source for these two
    codes. decode.py took them from its own table (',' and '.'). The other signs still come from the table below,
    exactly as in decode.py. A key with no S or P line for 3377 or 3378 stops the run.

Options (none changes the default output):
 --numbers          print each group's number before its value: 1037=quelque, 2117=(Commission), 3378=, .
                    Groups already shown by number ([1172], [?1037]) and {clear} are unchanged.
 --fallback-hint    see 1.
 --fallback=bare    v8 behaviour for point 1 (regression only).
 --stops=table      v8 behaviour for point 3 (regression only).
With --fallback=bare --stops=table and the same header line the output equals decode.py byte for byte."""
import re, sys, os
args = [a for a in sys.argv[1:] if not a.startswith('--')]
opts = [a for a in sys.argv[1:] if a.startswith('--')]
KNOWN = {'--numbers', '--fallback-hint', '--fallback=bare', '--fallback=none', '--stops=table', '--stops=key'}
bad = [o for o in opts if o not in KNOWN]
if bad or len(args) < 3: sys.exit('usage: decode_v9.py KEY.tsv LIST.tsv OUTDIR [HEADER] [--numbers] [--fallback-hint] [--fallback=bare] [--stops=table]; unknown: %s' % bad)
keyf, listf, outd = args[:3]
NUMBERS = '--numbers' in opts; HINT = '--fallback-hint' in opts
FALLBACK_BARE = '--fallback=bare' in opts; STOPS_TABLE = '--stops=table' in opts
key = {}
for l in open(keyf, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t = l.rstrip('\n').split('\t')
    if t[0] == 'code': continue
    key[t[0]] = (t[1], t[2])
STOP = {'3375': '(', '3376': ')', '3371': '¶', '3377': ',', '3378': '.', '3380': ';', '3381': '.', '3382': '«', '3383': '»', '3374': '—'}
STOP_FROM_KEY = ('3377', '3378')
if not STOPS_TABLE:
    for c in STOP_FROM_KEY:
        v = key.get(c)
        if not v or v[1] not in ('S', 'P') or not v[0].strip(): sys.exit('key has no S or P sign for %s: stop (use --stops=table for the v8 table)' % c)
        STOP[c] = v[0]
DEFHEAD = '# Decoded with %s by decode_v9.py (no fallback for lettered numbers; 3377 and 3378 print the key\'s sign). Plain = S/P value; (x) = T tentative; [code] = no value; [?code] = doubtful group; {clear} = clear text in the original.' % os.path.basename(keyf)
HEAD = args[3] if len(args) > 3 else DEFHEAD
os.makedirs(outd, exist_ok=True)
out = ['despatch\tgroups\tS\tP\tT\tN_or_none\tunsure\tmarks\tSP_share']
extra = ['despatch\tlettered_no_own_line_unvalued\t3078_unvalued\tsign_3377\tsign_3378']
for row in open(listf, encoding='utf-8'):
    if row.startswith('#') or not row.strip() or row.startswith('no\t'): continue
    n, f = row.rstrip('\n').split('\t')[:2]
    cnt = dict(g=0, S=0, P=0, T=0, X=0, U=0, M=0); text = []
    ex = dict(fb=0, n3078=0, s3377=0, s3378=0)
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
            pre = (c + '=') if NUMBERS else ''
            if base in STOP and c == base:
                cnt['M'] += 1; rowo.append(pre + STOP[base])
                if base == '3377': ex['s3377'] += 1
                if base == '3378': ex['s3378'] += 1
                continue
            if base == '3078':
                v = None; ex['n3078'] += 1
            else:
                v = key.get(c)
                if not v and c != base:
                    b = key.get(base)
                    if FALLBACK_BARE: v = b
                    elif b and b[1] in ('S', 'P', 'T'):
                        ex['fb'] += 1; cnt['X'] += 1
                        rowo.append(f'[{c}~{b[0]}]' if HINT else f'[{c}]'); continue
            if v and v[1] in ('S', 'P', 'T'):
                cnt[v[1]] += 1; rowo.append(pre + (v[0] if v[1] != 'T' else f'({v[0]})'))
            else: cnt['X'] += 1; rowo.append(f'[{c}]')
        text.append(t[0] + '  ' + ' '.join(rowo))
    w = cnt['g'] - cnt['M']
    out.append(f"{n}\t{cnt['g']}\t{cnt['S']}\t{cnt['P']}\t{cnt['T']}\t{cnt['X']}\t{cnt['U']}\t{cnt['M']}\t{(cnt['S']+cnt['P'])}/{w}={100*(cnt['S']+cnt['P'])/w:.1f}%")
    extra.append(f"{n}\t{ex['fb']}\t{ex['n3078']}\t{ex['s3377']}\t{ex['s3378']}")
    open(os.path.join(outd, f'DECODE_No{n}.txt'), 'w', encoding='utf-8').write(HEAD + '\n' + '\n'.join(text) + '\n')
open(os.path.join(outd, 'COVERAGE.tsv'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[-3:]))
if not (FALLBACK_BARE and STOPS_TABLE):
    open(os.path.join(outd, 'COVERAGE_V9_EXTRA.tsv'), 'w').write('\n'.join(extra) + '\n')

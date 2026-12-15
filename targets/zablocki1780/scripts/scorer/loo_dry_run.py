"""loo_dry_run.py: leave-one-despatch-out dry run of scorer A on TRAINING data only (Nos 200 and 201 p1).

Written 3 Dec 2026 by an AI agent (scorer side job). Not checked by a person. Run: python3 -I loo_dry_run.py [--shuffles N]
Steps:
 1. cipher files: the groups of each training despatch, taken from align_v6_pairs.txt with the values STRIPPED
    (group, letter, '~' and '?' kept), written to dry_run/cipher_No<n>_from_align.txt.
 2. keys: build_key_loo.py rule (re-implementation, verified to reproduce key_v6.tsv exactly) on v5 only, v5 + No 200,
    v5 + No 201.
 3. scorer A on the held-out training despatch.
 4. The adviser's token-level method, reproduced: for each aligned token of the test despatch, stops and paragraph
    marks left out, hit = the key's S/P value equals the token's aligned value (normalised: lower case, accents and
    hyphens removed); denominator = all tokens. ('exact code and value match, stops left out, two-context rule',
    ADVICE.md A1.)
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from zcommon import PUNCT, parse_align, read_key, strip_accents  # noqa: E402

ZB = '<workdir>/zablocki1780/'
OUT = os.path.join(HERE, 'dry_run')
CLEAR = {'200': ZB + 'transcription/clear_373_No200_v6.txt', '201': ZB + 'transcription/clear_373_No201_p1_v6.txt'}


def vn(v):
    return strip_accents(v.lower()).replace('-', '')


def write_cipher(no, toks):
    path = os.path.join(OUT, 'cipher_No%s_from_align.txt' % no)
    lines = {}
    order = []
    for t in toks:
        if t['unit'] != no:
            continue
        if t['line'] not in lines:
            order.append(t['line'])
            lines[t['line']] = []
        lines[t['line']].append(t['raw'].split('=')[0])
    with open(path, 'w', encoding='utf-8') as f:
        f.write('# Cipher groups of No %s taken from align_v6_pairs.txt with values stripped (training data; dry run only).\n' % no)
        for ln in order:
            f.write('%s | %s\n' % (ln, ' '.join(lines[ln])))
    return path


def adviser_method(keypath, toks, no):
    key = read_key(keypath)
    test = [t for t in toks if t['unit'] == no and t['code'] not in PUNCT]
    n = len(test)
    sp = hits = 0
    for t in test:
        r = key.get(t['code'])
        if t['unsure'] or r is None or r['status'] not in ('S', 'P'):
            continue
        sp += 1
        if t['value'] and t['value'] != '?' and vn(r['value']) == vn(t['value']):
            hits += 1
    return {'groups': n, 'sp': sp, 'hits': hits, 'cov': sp / n, 'hit_rate': hits / n, 'precision': hits / sp if sp else 0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--shuffles', type=int, default=5000)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    pr = parse_align(ZB + 'transcription/align_v6_pairs.txt', 'pairs')
    ciph = {no: write_cipher(no, pr) for no in ('200', '201')}
    keys = {}
    for tag, pairs in (('v5only', []), ('v5+No200', ['200']), ('v5+No201', ['201'])):
        kp = os.path.join(OUT, 'key_loo_%s.tsv' % tag)
        subprocess.run([sys.executable, '-I', os.path.join(HERE, 'build_key_loo.py'), '--out', kp, '--pairs'] + pairs, check=True)
        keys[tag] = kp
    runs = [('v5+No200', '201'), ('v5+No201', '200'), ('v5only', '200'), ('v5only', '201')]
    lines = ['Adviser token-level method, reproduced (ADVICE.md A1 table):',
             '%-10s %-8s %6s %10s %16s %9s' % ('key', 'test', 'groups', 'S/P cov', 'hits of all', 'precision')]
    for tag, no in runs:
        r = adviser_method(keys[tag], pr, no)
        lines.append('%-10s No %-5s %6d %9.1f%% %6d = %5.1f%% %8.1f%%' % (tag, no, r['groups'], 100 * r['cov'], r['hits'],
                                                                        100 * r['hit_rate'], 100 * r['precision']))
    with open(os.path.join(OUT, 'adviser_method_reproduced.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    for tag, no in runs:
        name = 'No%s_key_%s' % (no, tag)
        cmd = [sys.executable, '-I', os.path.join(HERE, 'scorer_A.py'), '--key', keys[tag], '--cipher', ciph[no],
               '--clear', CLEAR[no], '--name', name, '--out', OUT, '--shuffles', str(a.shuffles)]
        if tag == 'v5only':
            cmd.append('--no-controls')
        subprocess.run(cmd, check=True)


if __name__ == '__main__':
    main()

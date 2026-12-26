"""decode.py X: apply key.tsv to X_transcription.txt and write X_decryption.txt (letters by the reciprocal alphabet, j as i;
code numbers as [value], [.] for punctuation and nulls, [number] for a number not in the key; clear text kept in << >>)."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def key():
    with open(os.path.join(HERE, 'key.tsv'), encoding='utf-8') as f:
        return {r[0]: r[1] for r in csv.reader(f, delimiter='\t') if r and not r[0].startswith('#') and r[0] != 'cipher'}
def group(g, K):
    g = g.replace('=', '')   # a word split at a line end
    if re.fullmatch(r'\d[\d?]+', g) and not g.isdigit(): return '[.]'   # illegible figure, null range
    if g.isdigit():
        v = K.get(g)
        return '[.]' if v == '-' else '[%s]' % (v if v else g)
    return ''.join(K.get('i' if c == 'j' else c, '?') for c in g)
def main(x):
    K = key(); out = []
    with open(os.path.join(HERE, x + '_transcription.txt'), encoding='utf-8') as f:
        for line in f:
            if line.startswith('#'): continue
            tag, _, rest = line.rstrip('\n').partition(' ')
            parts = re.split(r'(<<.*?>>)', rest)
            out.append(tag + ' ' + ' '.join(p.strip() if p.startswith('<<') else ' '.join(group(g.rstrip('='), K) + ('=' if g.endswith('=') else '') for g in p.split()) for p in parts if p.strip()))
    with open(os.path.join(HERE, x + '_decryption.txt'), 'w', encoding='utf-8') as f:
        f.write('# %s_transcription.txt under key.tsv (decode.py); unedited.\n' % x + '\n'.join(out) + '\n')
if __name__ == '__main__':
    for x in (sys.argv[1:] or ['A', 'B']): main(x)

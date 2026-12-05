"""Own replay (not the contributor's script). For images 00110, 00111 and 00112L of R0003581, split the cipher tokens of the
contributor's transcription by line type (CT = cipher under the volume's own interlinear gloss, C = bare cipher with no gloss,
T = clear text only) and report how many bare tokens the training key and the full key give a value to; also compare his
key with hopken1739/key.tsv (R0003582). Run from the repository root:
python -I targets/hopken1735/replay/replay_bare.py"""
import glob, collections
H = 'targets/hopken1735/contributor_kvant/'
def load(f):
    k = {}
    for l in list(open(f, encoding='utf-8'))[1:]:
        p = l.rstrip('\n').split('\t')
        if len(p) > 1 and p[1]:
            k[p[0]] = p[1]
    return k
full, tr = load(H + 'nyckel_full.tsv'), load(H + 'nyckel_traning.tsv')
print('keys: training', len(tr), 'full', len(full))
for page in ('00110', '00111', '00112L'):
    rows = [l.rstrip('\n').split('\t') for l in list(open(H + 'D/%s.tsv' % page, encoding='utf-8'))[1:]]
    ct = sum(len(r[3].split()) for r in rows if r[2] == 'CT')
    c = [k for r in rows if r[2] == 'C' for k in r[3].split()]
    print(page, 'cipher tokens under gloss (CT)', ct, '| bare (C)', len(c), '| bare with a training-key value', sum(1 for k in c if k in tr),
          '| with a full-key value', sum(1 for k in c if k in full))
ours = {}
for l in open('targets/hopken1739/key.tsv', encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit():
        ours[p[0]] = p[1]
both = [k for k in full if k in ours]
print('hopken1739 key (R0003582):', len(ours), 'values; shared groups', len(both), '; same value', sum(1 for k in both if full[k] == ours[k]))

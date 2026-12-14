"""Replay the three SALAMBO telegrams from Viktor Kopp in Berlin to Moscow (30 November and 7 December 1920).

Run from the repository root with NumPy installed:  python3 targets/kopp1920/replay.py

6208 (no. 608) and 6644 (no. 669) are replayed with the shared ROSSIA engine (targets/rossia1920/replay.py):
first transcription, scan collation, edits, frozen keys (keys.json), saved controls (controls.json) and the word
counts. 6645 (no. 673) keeps its own frozen inputs (frozen/), evidence and checks below. The cipher words and holes
of all three are measured with the same rule (rossia1920 replay.measure) and must match profile.json.
"""
from pathlib import Path
import csv
import json
import random
import sys
import subprocess
import numpy as np

TARGET = Path(__file__).resolve().parent
sys.path.insert(0, str(TARGET.parent / 'rossia1920'))
import replay as shared
sys.path.insert(0, str(TARGET.parent / 'stomoniakov1921'))
import verify_stomoniakov as model


def check_6645():

    folder = TARGET/'telegrams/6645'
    key = json.loads((TARGET/'frozen/key.json').read_text())
    order = key['readout_order_zero_based']
    groups = (TARGET/'frozen/6645.txt').read_text().split()
    duplicate = [i for i in range(len(groups)-1) if groups[i:i+2]==['svvcv','svvcv']]
    assert len(duplicate)==1
    def read(gs):
        i = duplicate[0]
        ciphertext = ''.join(gs[:i]+gs[i+1:])
        assert len(ciphertext)==key['n']
        literal = model.dec_col(ciphertext,order)
        assert ''.join(literal[i::len(order)] for i in order)==ciphertext
        return ciphertext,literal
    ciphertext, literal = read(groups)
    with (folder/'words.tsv').open() as handle:
        words = list(csv.DictReader(handle,delimiter='\t'))
    assert ''.join(w['raw'] for w in words)==literal
    lexical = [w for w in words if w['strict'] in ('0','1') and w['raw']!='stop']
    count = sum(w['strict']=='1' for w in lexical)
    blind = json.loads((TARGET/'evidence/blind_6645.json').read_text())['all_151_body_groups_blind']
    assert sum(a!=b for a,b in zip(''.join(groups),''.join(blind),strict=True))==5
    _, other = read(blind)
    assert 'policii' in other and 'po?icii' in literal
    # For each ciphertext letter give its original group and its plaintext offset.
    plain_indices = [j for col in order for j in range(col,len(literal),len(order))]
    lines = ['source_group\tgroup\tplaintext_offsets_zero_based\tliteral_at_offsets']
    k = 0
    for i,g in enumerate(groups):
        if i==duplicate[0]:
            lines.append(f'{i+1}\t{g}\t-\t[repeated group]')
            continue
        inds = plain_indices[k:k+len(g)]
        chars = ''.join(literal[z] for z in inds)
        assert chars==g
        lines.append(f'{i+1}\t{g}\t{",".join(map(str,inds))}\t{chars}')
        k += len(g)
    for name, data in [('decryption.tsv','\n'.join(lines)+'\n'),('literal.txt',literal+'\n')]:
        path = folder/name
        if '--write' in sys.argv:path.write_text(data)
        assert path.read_text()==data
    wiki = model.load_frozen_wikipedia()
    sample = model.translit_1921(wiki[int(len(wiki)*.6):],2026,False)
    arr,probs = model.build_kn_probs(sample,4)
    assert len(arr)==56647
    table = np.log(np.maximum(probs[4],1e-12)).ravel()
    def score(s):
        x=np.frombuffer(s.encode('ascii'),np.uint8).astype(int)-97
        windows=np.lib.stride_tricks.sliding_window_view(x,4)
        w=windows[((windows>=0)&(windows<26)).all(axis=1)]
        return table[w@np.array([26**3,26**2,26,1])].mean()
    rng=random.Random(6645)
    null=[]
    for _ in range(2000):
        perm=order.copy()
        rng.shuffle(perm)
        null.append(score(model.dec_col(ciphertext,perm)))
    observed=score(literal)
    assert observed>max(null) and (count,len(lexical))==(46,97)
    print(f'{count}/{len(lexical)} strict lexical words; {len(ciphertext)} letters round-trip')
    print(f'LP4 {observed:.5f}; best of 2000 wrong keys {max(null):.5f}; z={(observed-np.mean(null))/np.std(null):.2f}')
    controls=json.loads((TARGET/'evidence/search-controls.json').read_text())
    planted_plaintext = sample[2200:2200 + len(ciphertext)]
    for width in (15,23,25):
        test = controls[f'plant{width}']
        assert test['width'] == width and test['order'] == test['true_order']
        plant = (TARGET/'evidence'/f'plant{width}.txt').read_text().strip()
        decoded = model.dec_col(plant, test['order'])
        assert len(decoded) == len(planted_plaintext)
        assert all(a == '?' or a == b for a,b in zip(decoded,planted_plaintext))
    shuffled = (TARGET/'evidence/equal_budget_shuffle.txt').read_text().strip()
    assert sorted(shuffled) == sorted(ciphertext) and shuffled != ciphertext
    reserve = controls['masked_holdout']
    hide = set(reserve['withheld_indices'])
    assert len(hide) == reserve['withheld_count'] == 112
    masked = (TARGET/'evidence/masked_holdout.txt').read_text().strip()
    assert masked == ''.join('?' if i in hide else ch for i,ch in enumerate(ciphertext))
    assert model.dec_col(ciphertext,reserve['order']) == reserve['unmasked_replay']
    assert reserve['width'] != len(order)
    print('Original search: 112-slot reserve gave width',controls['masked_holdout']['width'],
          '(failed); shuffled maximum delta',controls['equal_budget_shuffle']['delta'])

    items = []
    for w in words:
        if w['strict'] == 'separator':
            continue
        hole = shared.HOLE.search(w['reading'])
        items.append(('read' if w['strict'] == '1' else ('unread' if hole else 'hole'), len(w['raw'])))
    n, holes = shared.measure(items)
    entry = {t['doc']: t for t in json.loads((TARGET / 'profile.json').read_text())['outcome']['texts']}['6645']
    assert (entry['cipher_words'], entry['holes']) == (n, holes)
    print(f'6645: {n - holes}/{n} cipher words read (with the three transmitted stops)')
    return n - holes, n


def main():
    read, total = shared.run(TARGET, ['6208', '6644'], sub='telegrams', others=['6645', '6816', '6817'])
    r, n = check_6645()
    shared.check_share(TARGET, read + r, total + n)
    # The 17 December projections do not enter the measured readings above.
    supplement = TARGET / 'supplement-771-772'
    subprocess.run([sys.executable, '-IB', 'replay.py'], cwd=supplement, check=True)


if __name__ == '__main__':
    main()

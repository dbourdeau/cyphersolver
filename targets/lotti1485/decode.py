"""Apply key.tsv to transcription.txt and write decryption.txt (the unedited key output).
Signs with no value print as [SIGN]; clear text prints in « »; | (divider) prints as a space."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))

def key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    return {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}

def lines():
    for raw in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        raw = raw.rstrip('\n')
        if not raw or raw.startswith('#'):
            continue
        lab, rest = raw.split(': ', 1)
        yield lab, re.findall(r'"[^"]*"|\S+', rest)

def decode():
    K = key(); out = []
    for lab, toks in lines():
        s = []
        for t in toks:
            if t.startswith('"'):
                s.append(' «' + t.strip('"').replace('_', ' ') + '» ')
            elif t == '|':
                s.append(' ')
            else:
                v = K.get(t)
                s.append(v if v else f'[{t}]')
        out.append(f"{lab}: " + re.sub(' +', ' ', ''.join(s)).strip())
    return out

if __name__ == '__main__':
    out = decode()
    open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write(
        "# unedited output of key.tsv on transcription.txt; [SIGN] = sign with no value; «...» = the writer's clear text\n" + '\n'.join(out) + '\n')
    print('\n'.join(out))

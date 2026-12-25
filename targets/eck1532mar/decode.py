"""eck1532mar: write decryption.txt, the unedited output of key.tsv on transcription.txt (word spaces as in the cipher).
Run from the repository root: python targets/eck1532mar/decode.py"""
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rp', os.path.join(HERE, 'replay.py')); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
lines = ['# unedited output of key.tsv on transcription.txt; [?] = a sign with no value (an unidentified name sign, a Q sign or UNK); the null gives nothing']
for lab, words in rp.mechanical():
    lines.append(lab + ': ' + ' '.join(''.join('[?]' if v is None else v for u, v in w) for w in words))
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(len(lines) - 1, 'lines written')

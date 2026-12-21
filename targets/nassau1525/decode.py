"""nassau1525 (letters of 1525 and 1523): write decryption.txt, the unedited output of key.tsv on transcription.txt.
Run from the repository root: python3 targets/nassau1525/decode.py"""
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rp', os.path.join(HERE, 'replay.py')); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
lines = ['# unedited output of key.tsv on transcription.txt; [?] = sign not read on the image; nulls give nothing']
for lab, words in rp.mechanical():
    lines.append(lab + ': ' + ''.join('[?]' if v is None else v for w in words for u, v in w))
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(len(lines) - 1, 'lines written')

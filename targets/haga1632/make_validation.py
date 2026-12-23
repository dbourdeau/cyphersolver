"""python make_validation.py > validation.tsv: every cipher sign of the three Italian letters with the value key.tsv gives it, for docs/_validate.py. With `la` as argument: the two Latin letters."""
import sys
import replay
la = 'la' in sys.argv; k = replay.key()
print(f"# model: {'la' if la else 'it-cinquecento'}\n# source: transcriptions of nn. {'307, 316' if la else '350, 351, 352'} with key.tsv\n# note: values as the key gives them, nothing corrected; null -")
for _, _, s in replay.lines(['307', '316'] if la else ['350', '351', '352']):
    for x in s: print(replay.bare(x) + '\t' + k[replay.bare(x)].replace(' ', '').lower())

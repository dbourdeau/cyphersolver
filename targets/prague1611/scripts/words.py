# Word tables, readings and counts for prague1611 (checking agent, Claude Opus 5.5, 9 Dec 2026).
# Input: the unedited key output of each letter (decryption/letterN_decode.tsv: cipher word, key output, HOLE flag,
# lexicon flag; written by the frozen scripts in verification/test1_frozen) and, below, the word-by-word judgement
# against the decipherment of the time (transcriptions/decipherment_letterN.txt).
# Output: reading/letterN_words.tsv, reading/letterN_de.md and the counts printed (run from the target folder:
#   python3 scripts/words.py).
# Status: read = the key gives the word (period spelling kept; u/v, i/j, y, umlaut dots and doubled letters not marked);
#   code = a code number whose value is in key/key.tsv; probable = the key gives the word but a sign is doubtful;
#   corrected = the key gives another letter or word, the decipherment of the time gives this one;
#   decipherment = a code value known only from the decipherment (not in the frozen table);
#   probable_open = letter 3 only (cold check, 10 Dec 2026): the key does not give the word and the decipherment word
#   was read only with the decode in view (three blind readings differ); counted as a hole, marked [word?];
#   open = neither the key nor a legible decipherment gives it; clear = not enciphered (numerals, signs, clear words);
#   cont = second piece of a word the encipherer split (counted with the first).
import csv, os, sys
CODES = {'3': 'Kaiser', '6': 'König', '7': 'E. F. D.', '8': 'Erzherzog Leopold', '9': 'Haus Österreich',
         '11': 'Landgraf von Leuchtenberg', '15': 'Malart?', 'ꝛꝛ': 'Prag', 'll': 'Prag'}
J = {1: {  # letter 1 (training letter: the table was built from it)
  2: ('corrected', 'hiesige'), 3: ('probable', None), 8: ('probable', None), 9: ('corrected', 'von'), 11: ('probable', None),
  15: ('corrected', 'undergang'), 17: ('corrected', 'catholischen'), 22: ('probable', None), 27: ('code_probable', 'E. F. D.'),
  30: ('corrected', 'catholischen'), 32: ('corrected', 'seyn'), 37: ('probable', None), 41: ('corrected', 'jezigen'),
  43: ('corrected', 'schluessen'), 44: ('probable', None), 47: ('probable', None), 48: ('corrected', 'gantze'),
  49: ('corrected', 'linie'), 58: ('corrected', 'zelus'), 61: ('corrected', 'est'), 62: ('probable', None),
  69: ('corrected', 'wierdet'), 71: ('probable', None), 72: ('probable', None), 73: ('corrected', 'tractiert'),
  80: ('corrected', 'ja'), 82: ('probable', None), 86: ('corrected', 'jezt'), 95: ('probable', None), 102: ('probable', None)},
 2: {
  8: ('corrected', 'hinnen'), 14: ('probable', None), 21: ('corrected', 'disgustiert'), 22: ('corrected', 'aus'),
  24: ('corrected', 'österreichischen'), 25: ('cont', None), 26: ('corrected', 'landen'), 31: ('probable', None),
  38: ('probable', None), 39: ('probable', None), 40: ('corrected', 'anreizen'), 43: ('corrected', 'aemulorum'),
  46: ('corrected', 'etiam'), 51: ('probable', None), 52: ('corrected', 'cron'), 62: ('corrected', 'füren'),
  71: ('corrected', 'einem andern'), 83: ('corrected', 'werden'), 96: ('corrected', 'residenz'), 98: ('decipherment', 'Prag'),
  100: ('corrected', 'weiln'), 101: ('corrected', 'dan'), 102: ('corrected', 'an'), 103: ('corrected', 'diesem'),
  104: ('corrected', 'allem'), 112: ('corrected', 'gelegen'), 115: ('corrected', 'jetzt'), 117: ('corrected', 'leichtlich'),
  122: ('code_probable', 'E. F. D.'), 124: ('corrected', 'es'), 125: ('corrected', 'gehorsamist'), 126: ('corrected', 'avisirn'),
  127: ('corrected', 'wollen'), 133: ('corrected', 'consenso'), 143: ('corrected', 'ganzes'), 147: ('corrected', 'behandelt'),
  155: ('probable', None)}}
def letter3():
    rows = list(csv.DictReader(open('reading/letter3_words_judged.tsv', encoding='utf-8'), delimiter='\t'))
    m = {'read': 'read', 'code_read': 'code', 'probable': 'probable', 'corrected': 'corrected', 'code_hole': 'open',
         'clear': 'clear', 'clear_probable': 'clear', 'cont': 'cont',
         'gloss_probable': 'probable_open'}
    out = {}
    for r in rows:
        st = m[r['status']]
        if r['n'] == '26': st = 'open'          # Herrn? : the decipherer's word is doubtful and the key gives scr
        out[int(r['n'])] = (st, r['reading'] if st not in ('read', 'code') else None)
    return out
res = {}
for L in (1, 2, 3):
    dec = [l.rstrip('\n').split('\t') for l in open(f'decryption/letter{L}_decode.tsv', encoding='utf-8') if not l.startswith('#')]
    jj = letter3() if L == 3 else J[L]
    rows = []; words = []
    for i, d in enumerate(dec, 1):
        c, p = d[0], d[1]
        st, rep = jj.get(i, (None, None))
        if st is None:
            st = 'code' if p.startswith('[') else 'read'
        if st == 'read' and p.startswith('['): st = 'code'
        if st == 'code': w = '{' + CODES.get(c, p.strip('[]')) + '}'
        elif st == 'read': w = p
        elif st == 'probable': w = '{?' + (rep or p) + '}'
        elif st == 'clear': w = rep if rep and L == 3 else p
        elif st == 'cont': w = ''
        elif st == 'probable_open': w = '[' + (rep or p) + '?]'
        else: w = '[' + (rep or p) + ']'
        rows.append((i, c, p, st, w)); words.append(w)
    with open(f'reading/letter{L}_words.tsv', 'w', encoding='utf-8') as f:
        f.write('n\tcipher\tkey_output\tstatus\treading\n')
        for r in rows: f.write('\t'.join(map(str, r)) + '\n')
    cw = [r for r in rows if r[3] not in ('clear', 'cont')]
    key_only = sum(1 for r in cw if r[3] in ('read', 'code') and not (r[3] == 'code' and r[1] in ('11', '15', 'll', 'ꝛꝛ')))
    with_dec = sum(1 for r in cw if r[3] not in ('open', 'probable_open'))
    res[L] = (len(cw), key_only, with_dec)
    print(f'letter {L}: cipher words {len(cw)}; key alone, frozen table (codes 11, 15, Prague count as holes): {key_only} '
          f'({key_only/len(cw):.3f}); key or the decipherment beside it: {with_dec} ({with_dec/len(cw):.3f})')
    open(f'reading/letter{L}_de_words.txt', 'w', encoding='utf-8').write(' '.join(w for w in words if w) + '\n')

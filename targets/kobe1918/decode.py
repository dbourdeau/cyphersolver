"""Apply key.tsv to transcription.txt and write decryption_key.txt (the key's output, unedited).

    python decode.py            # from this folder; prints the counts

Number groups are replaced by their key.tsv value; a group with no value is printed ?<group>. The four date-time
words are replaced by the dates NOTES.md gives for them (month letter, tens digit as vowel, units, hour, final y =
p.m.). Spelled letters (K3 'lilum eo') and clear signatures are printed between < >, as written.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATETIME = {'BURGY': 'January 30, 5 p.m.', 'COLRI': 'February 7, 10 a.m.', 'COMFY': 'February 8, 4 p.m.',
            'COPKY': 'February 9, 6 p.m.'}


def load_key():
    key = {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        g, v = line.rstrip('\n').split('\t')[:2]
        key[g] = v
    return key


def main():
    key = load_key()
    out = ['# Kobe 1918: key.tsv applied to transcription.txt by decode.py, group by group, nothing edited.',
           '# A group with no key.tsv value is printed ?<group>. Date-time words are replaced by their date (NOTES.md,',
           '# System and key). Spelled letters and clear signatures stand between < > as written.',
           '# K1 53303 has no value: the group was mutilated in transmission (Frazer, K2); the clerk\'s clear text has "Thy" (53033).',
           '# K3 <lilum> <eo>: the codebook spelling code, division 1, key 25131, gives T H Y S for L I L U; M, E, O give no letter.']
    groups = unread = 0
    for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('#') or not line.strip():
            continue
        if line.startswith('K'):
            out.append('')
            out.append(line)
            continue
        words = []
        for t in line.split():
            if t.isdigit():
                groups += 1
                if t in key:
                    words.append(key[t])
                else:
                    words.append('?' + t)
                    unread += 1
            elif t.upper() in DATETIME:
                words.append('{%s}' % DATETIME[t.upper()])
            else:
                words.append('<%s>' % t)
        out.append(' | '.join(words))
    open(os.path.join(HERE, 'decryption_key.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('number groups %d, without a key value %d' % (groups, unread))


if __name__ == '__main__':
    main()

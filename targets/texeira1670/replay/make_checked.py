"""Write transcription_checked.txt: the contributor's corpus D (transcription.txt) with the unsure and corrected chains as the full-size
scan R0003795_00291 (2,528 x 3,644 px) shows them (17, 21 and 22 Dec 2026, AI agents), and decryption.txt, the unedited output of key.tsv on it.
Standard library only."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent.parent
FIX = {  # chain id: digits on the scan; # = a digit under a blot or a deletion
    '10.6': '7731592185', '10.8': '29317177', '10.11': '2735578531', '11.2': '5313772171192161', '11.5': '29533119', '12.2': '8531194385',
    '12.5': '5185212123', '12.6': '7121675143', '13.1': '77612143432161', '13.8': '35155921', '14.1': '29533185613543', '14.3': '19831529',
    '14.4': '35155921', '15.2': '192171', '15.4': '97537115612171', '15.5': '2357856713432177', '16.5': '15837161858343215385',
    '16.8': '3171271721711921', '17.1': '852177978371192171152171', '17.5': '35155921', '17.7': '673571198521', '18.1': '5983676731',
    '18.8': '514335235331', '19.1': '6731357161357121853#61', '19.4': '23578523574335318521', '19.6': '5953711921', '20.1': '592161',
    '20.5': '433519', '20.8': '2913711921437721', '21.3': '59.51.', '21.6': '29.59.67', '22.8': '59.51', '22.11': '216161',
    '23.2': '235785214357972185', '24.9': '7757592185', '24.13': '7761576131', '25.3': '3523851771', '25.10': '852115836797317177',
    '26.1': '2161', '26.3': '77316753216121', '26.4': '6717776121', '26.8': '778353433127218531', '27.2': '61351371318521',
    '27.4': '2935134357', '27.7': '67313571613571218531', '28.1': '15837161#53115612161', '28.3': '293123532185', '29.2': '35272171',
    '29.5': '61354343312719', '30.1': '192177',
}
key = dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[:1].isdigit())


def decode(chain):
    return '.'.join(''.join(key.get(g[i:i + 2], '#') for i in range(0, len(g), 2)) for g in chain.split('.'))


ids = [l.split(' | ')[0] for l in (HERE / 'reading.txt').read_text(encoding='utf-8').splitlines() if l[:1].isdigit()]
lines = [[c.strip() for c in l.split(',')] for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()]
lines[0].insert(1, '353127')  # chain 10.2, not in D: under the flourish of the clear line above
it = iter(ids)
out = [[FIX.get(cid, c) for cid, c in ((next(it), c) for c in row)] for row in lines]
assert next(it, None) is None
assert not any('?' in c for row in out for c in row)
assert all(len(g) % 2 == 0 for row in out for c in row for g in c.split('.'))
T = ['# Riksarkivet K 419, R0003795 image 291, the 21 cipher lines (page lines 10-30). Corpus D of Viktor Kvant (transcription.txt) with the',
     '# unsure and corrected chains as the full-size scan shows them (replay/make_checked.py). # = digit under a blot or a deletion.']
D = ['# Unedited output of key.tsv on transcription_checked.txt, line for line (replay/make_checked.py). # = pair not legible.']
for n, row in enumerate(out, 10):
    T.append('%d: %s' % (n, ', '.join(row)))
    D.append('%d: %s' % (n, ' '.join(decode(c) for c in row)))
(HERE / 'transcription_checked.txt').write_text('\n'.join(T) + '\n', encoding='utf-8', newline='\n')
(HERE / 'decryption.txt').write_text('\n'.join(D) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(D))

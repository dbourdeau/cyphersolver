"""Partition five-digit blocks without reading any Russian."""
def phrases(groups, split):
    # Each path minimizes (bad pairs plus incomplete triplets, number of
    # phrases). Earlier left boundary wins a tie. The 00 reset is mandatory.
    best = {0: (0, 0, [])}
    for i in range(len(groups)):
        if i not in best:
            continue
        cost, parts, path = best[i]
        for j in range(i + 1, len(groups) + 1):
            if j < len(groups) and not (split and groups[j-1].endswith('0')):
                continue
            digits = ''.join(groups[i:j])
            bare = digits.rstrip('0')
            if j == len(groups) and digits.endswith('00'):
                body = bare
            else:
                size = len(digits) - len(digits) % 3
                body = digits[:max(len(bare), size)] if split else digits
            pairs = [body[k:k+2] for k in range(0, len(body)-2, 3)]
            bad = sum(not ('01' <= p <= '29') for p in pairs)
            rank = (cost + bad + int(len(body) % 3 != 0), parts + 1)
            if j not in best or rank < best[j][:2]:
                best[j] = (*rank, path + [(i, j, pairs)])
    return best[len(groups)][2]

def decode(keys, witnesses):
    manuscript = next(iter(witnesses.values()))
    companion = witnesses.get('Station5_70_partial')
    edited = manuscript.copy()
    if companion is not None:
        assert manuscript[90] == '00028' and companion[90] == '90028'
        edited[90] = companion[90]
    for mode, tokens in [('raw', manuscript), ('edition', edited)]:
        start = 0
        for i, g in enumerate(tokens + ['[end]']):
            clear = g.startswith('[')
            if not clear and not g.endswith('00'):
                assert len(g)==5 and g.isdigit()
                continue
            stop = i if clear else i+1
            if start < stop:
                for a,b,pairs in phrases(tokens[start:stop], mode=='edition'):
                    yield mode, start+a+1, tokens[start+a:start+b], pairs
            if clear and i < len(tokens):
                yield mode, i+1, [g], []
            start = i+1

def check(rows, n, literal):
    expected = {'9538':(27,38), '9599':(8,8)}
    tests = [line.split() for line in (n/'raw_words.txt').read_text(encoding='utf-8').splitlines()]
    output = {start:plain for mode,start,_,_,plain in rows if mode=='raw'}
    words = []
    for start,offset,word in tests:
        start,offset=int(start),int(offset)
        assert start > 16 or n.name=='9599'
        assert output[start][offset-1:offset-1+len(word)]==word
        words.append(word)
    assert (len(words),len(literal))==expected[n.name]
    it=iter(literal)
    assert all(w in it for w in words)
    print(n.name,'strict raw',len(words),'counted',len(literal))

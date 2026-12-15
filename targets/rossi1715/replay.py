"""Rebuild the edition's tables and check the local prediction, using only the standard library."""
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from hashlib import sha256
from itertools import accumulate, groupby
from pathlib import Path
from random import Random
import csv
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='april30.txt', reading='comparison.txt')


def text(name):
    return (HERE/name).read_text(encoding='utf-8')


def check(name, data):
    if '--write' in sys.argv and not name.startswith('frozen/'):
        (HERE/name).write_text(data, encoding='utf-8')
    elif text(name) != data:
        raise ValueError('Mismatch in ' + name)


def dutch(name):
    runs = defaultdict(list)
    for line in text(name).splitlines():
        if line.startswith('@'):
            doc = line.split()[1]
        elif line.startswith('/'):
            run = doc + line.split()[1]
        elif re.fullmatch('[0-9? ]+', line):
            runs[run].extend(line.split())
    return dict(runs)


def french(name):
    for line in text(name).splitlines():
        if line.startswith('@'):
            _, volume, media, folio, doc = line.split()
        elif line.startswith('/'):
            run = doc + line.split()[1]
        elif not line.startswith('#') and ' | ' in line:
            nums, gloss = line.split(' | ')
            yield run, volume+'.'+media+'/'+folio, nums.split() if nums != '-' else [], gloss


def normalize(s):
    s = s.lower().replace('œ', 'oe').replace('[nul]', '')
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', s))


def expand(s):
    for pattern, word in [('Mr?', 'monsieur'), ('Cte', 'comte'), ('Pr', 'prince')]:
        s = re.sub(r'\b'+pattern+r'\b', word, s)
    return s


def gloss(s):
    return normalize(expand(s.replace('[biffé]', '')))


def matches(nums, truth, key):
    """Complete groups in contiguous matches of >=2 groups and >=5 letters."""
    parts = [key.get(n, '#') for n in nums]
    start = list(accumulate(map(len, parts), initial=0))
    for x, y, length in SequenceMatcher(None, ''.join(parts), truth, autojunk=False).get_matching_blocks():
        if length < 5:
            continue
        ix = [i for i in range(len(nums)) if x <= start[i] and start[i+1] <= x+length]
        if len(ix) >= 2 and start[ix[-1]+1]-start[ix[0]] >= 5:
            yield ix, truth[y:y+length]


def recover():
    """Reapply the original support filter, never reading the April 30 files."""
    proposals = dict(l.split() for l in text('frozen/key.txt').splitlines() if l and not l.startswith('#'))
    values = {n:normalize(s) for n,s in proposals.items() if '?' not in s and normalize(s)}
    hits = defaultdict(list)
    counts = Counter()
    train = dutch('frozen/train.txt')
    for run, rows in groupby(french('frozen/paris.txt'), lambda row: row[0]):
        rows = list(rows)
        nums = [n for _,_,a,_ in rows for n in a] or train[run]
        assert run[:3] != 'A30'
        counts.update(nums)
        truth = gloss(' '.join(g for _,_,_,g in rows if g != '-'))
        for ix, context in matches(nums, truth, values):
            for i in ix:
                hits[nums[i]].append((run,i+1,context))
    support = {n:len({r[:-1] for r,_,_ in v}) for n,v in hits.items()}
    lines = ['group\thypothesis\toccurrences\tmatches\tdocuments\trun:position=normalized matching context']
    for n,v in proposals.items():
        detail = ' '.join(f'{r}:{i}={g}' for r,i,g in hits[n])
        lines.append(f'{n}\t{v}\t{counts[n]}\t{len(hits[n])}\t{support.get(n,0)}\t{detail}')
    check('frozen/support.tsv', '\n'.join(lines)+'\n')
    key = {n:values[n] for n in proposals if n in support}
    assert (len(proposals),len(key),sum(c>1 for c in support.values())) == (445,402,266)
    lines = ['group\tvalue\tdocuments\tgrade\tproposal']
    for n,v in key.items():
        grade = 'M' if support[n]==1 or n in {'127','2'} else 'C'
        lines.append(f'{n}\t{v}\t{support[n]}\t{grade}\t{proposals[n]}')
    check('key.tsv', '\n'.join(lines)+'\n')
    return proposals, key, support


def predict(proposals, key, support):
    def marked(n):
        if n in key:
            return key[n] + ('?' if support[n]==1 else '')
        return '['+proposals[n].strip('?')+'?]' if n in proposals else '…'
    runs = dutch('frozen/april30.txt')
    lines = []
    for run,nums in runs.items():
        lines.append('@ '+run)
        lines.append(' '.join(f'{i}.{n}={marked(n)}' for i,n in enumerate(nums,1)))
        lines.append(' '.join(marked(n) if n in key else '['+n+']' for n in nums))
    data = '\n'.join(lines)+'\n'
    check('frozen/prediction.txt', data)
    digest = sha256(data.encode('utf-8')).hexdigest()
    assert digest == text('frozen/blind.txt').split()[-1]
    print('Verified original prediction', digest)
    assert runs == dutch('april30.txt')
    return runs


def interlines(name):
    for run, rows in groupby(french(name),lambda row:row[0]):
        rows = list(rows)
        nums = [x for _,_,a,_ in rows for x in a]
        s = ' '.join(g for _,_,_,g in rows).replace('[biffé]', '').replace('[','').replace(']','')
        yield run, nums, s.replace('bien- seance','bienseance').split()


def score(runs, key):
    def compare(name, table):
        return {r:[i+1 for ix,_ in matches(runs[r],gloss(' '.join(words)),table) for i in ix]
                for r,_,words in interlines(name)}
    original = 'frozen/paris_april30.txt'
    hits = compare(original, key)
    after = compare('paris_april30.txt', key)
    observed = sum(map(len,hits.values()))
    print('Exact groups before and after correction', observed, sum(map(len,after.values())))
    assert observed == 260
    if '--controls' in sys.argv:
        bins = defaultdict(list)
        for n in sorted(set(sum(runs.values(),[])) & key.keys(),key=int):
            bins[len(key[n])].append(n)
        pairs = [(runs[r],gloss(' '.join(w))) for r,_,w in interlines(original)]
        for seed in (17150430,20261213):
            rng = Random(seed)
            scores = []
            for _ in range(999):
                test = {}
                for group in bins.values():
                    values = [key[n] for n in group]
                    rng.shuffle(values)
                    test.update(zip(group,values))
                scores.append(sum(len(ix) for a,b in pairs for ix,_ in matches(a,b,test)))
            print(seed,len(scores),'mean',round(sum(scores)/len(scores),2),'max',max(scores),
                  '>= observed',sum(v>=observed for v in scores))
    return hits, after


def alignment(run):
    """Pair visible Paris figures with Dutch positions. Zero means absent."""
    if run=='A30a':
        yield from zip(range(1,10), range(1,10))
        yield 10,0
        yield from zip(range(11,25),range(10,24))
        yield 0,24
        yield from zip(range(25,119),range(25,119))
        for j in range(119,135):
            yield 0,j
        yield from zip(range(119,219),range(135,235))
        yield 219,0
        yield from zip(range(220,278),range(235,293))
        for i in range(278,291):
            yield i,0
        yield from zip(range(291,310),range(293,312))
    else:
        yield from zip(range(1,34),range(1,34))
        yield 34,0
        yield from zip(range(35,57),range(34,56))


def collate(runs,key,support,hits,after):
    rows = ['run\tParis_pos\tParis\tDutch_pos\tDutch\tnote\tkey_Dutch\tdocuments\tmatch_original\tmatch_corrected']
    for r,a,_ in interlines('paris_april30.txt'):
        b = runs[r]
        pairs = list(alignment(r))
        for k,v in enumerate((a,b)):
            assert [p[k] for p in pairs if p[k]] == list(range(1,len(v)+1))
        for i,j in pairs:
            x,y = a[i-1] if i else '',b[j-1] if j else ''
            if not j:
                note = 'omission'
            elif not i:
                note = 'binding' if j==24 else 'repeat'
            elif '?' in x+y:
                note = 'uncertain'
            else:
                note = 'same' if x==y else 'variant'
            rows.append('\t'.join(map(str,[r,i or '',x,j or '',y,note,key.get(y,'-'),support.get(y,0),
                                         int(j in hits[r]),int(j in after[r])])))
    check('collation.tsv','\n'.join(rows)+'\n')
    print('Collation', Counter(row.split('\t')[5] for row in rows[1:]))


def word_counts(runs, key, support):
    rows = ['run\tword\tFrench\tParis_pos\tDutch_pos\tDutch_groups\toutput\tmin_documents\twhole_bundle\tnormalized_word']
    comparison = []
    totals = Counter()
    active = []
    proposals = {v["group"]:v["proposal"] for v in key_rows()}
    folded = str.maketrans('vyj','uii')
    for r,a,words in interlines('paris_april30.txt'):
        plan = text('boundaries.txt').split('\n'+r[-1].upper()+'\n')[1].split('\nB')[0].split()
        by_pos = dict(alignment(r))
        offset = start = literal = normalized = 0
        active.extend(gloss(w) for w in words)
        for item in plan:
            end,_,count = item.partition('*')
            end, count = int(end), int(count or 1)
            fr = list(range(start+1,end+1))
            nl = [by_pos[i] for i in fr]
            if r=='A30a' and start==end==24:
                nl = [24]  # French gloss 'a', no visible number at the binding
            start = end
            if not count:
                # The decipherer cancelled the gloss of 223 105. Leave other
                # figures with no identifiable gloss explicitly unassigned.
                label = f'{r}.{end}'
                annotation = '[ce que]' if label=='A30a.197' else '[…]'
                comparison.append(f'{label}\t{annotation}')
                continue
            groups = [runs[r][i-1] if i else '-' for i in nl]
            level = min((support.get(n,0) for n in groups),default=0)
            values = [key.get(n,'?') for n in groups]
            given = words[offset:offset+count]
            raw = ''.join(values)
            full = level>=2 and raw == gloss(' '.join(given))
            # A code can spell several words. Match whole components, never substrings.
            outputs = raw.split()
            if count>1:
                assert len(groups)==1
                outputs = proposals[groups[0]].split('_')
            same = SequenceMatcher(None,[normalize(v).translate(folded) for v in outputs],
                                   [gloss(v).translate(folded) for v in given],autojunk=False)
            exact = {j+i for _,j,k in same.get_matching_blocks() for i in range(k)} if level>=2 else set()
            marked = []
            for j,w in enumerate(given):
                offset += 1
                normalized += j in exact
                literal += full
                fields = [r,offset,w,fr,nl,groups,raw or '-',level,int(full),int(j in exact)]
                rows.append('\t'.join(' '.join(map(str,x)) or '-' if isinstance(x,list) else str(x) for x in fields))
                marked.append(expand(w) if full else '['+expand(w)+']')
            label = f'{r}.{end}' + ('.extra' if not fr else '')
            comparison.append(label+'\t'+' '.join(marked))
            if r=='A30a' and end==118:
                comparison.append('A30a.repeat\t[pas plus a l’Empereur que la domination de ce Prince convient]')
        assert start==len(a) and offset==len(words)
        print(r,'active words',offset,'exact complete bundles',literal,'normalized words',normalized)
        totals.update(words=offset, complete=literal, normalized=normalized)
    assert totals==dict(words=248, complete=147, normalized=153)
    reading_words = ' '.join(re.findall('⟦(.*?)⟧', text('reading.md'))).split()
    assert active == [normalize(w) for w in reading_words]
    check('words.tsv','\n'.join(rows)+'\n')
    check('comparison.txt','\n'.join(comparison)+'\n')
    assert list(reading()) == [label for label, _ in mechanical()]
    assert [n for _,ww in mechanical() for word in ww for n,_ in word] == sum(runs.values(),[])


def key_rows():
    return csv.DictReader(text('key.tsv').splitlines(),delimiter='\t')


def mechanical():
    key = {v['group']:v['value'] for v in key_rows()}
    # Use the edited segmentation to anchor the comparison. No deletion of
    # the repeated passage, unread figures or groups under the cancellation.
    for r,nums in dutch('april30.txt').items():
        seen = []
        by_pos = dict(alignment(r))
        start = 0
        plan = text('boundaries.txt').split('\n'+r[-1].upper()+'\n')[1].split('\nB')[0].split()
        for item in plan:
            end = int(item.split('*')[0])
            indices = [by_pos[i] for i in range(start+1,end+1) if by_pos[i]]
            if r=='A30a' and start==end==24:
                indices = [24]
            label = f'{r}.{end}' + ('.extra' if start==end else '')
            start = end
            seen.extend(indices)
            yield label, [[(nums[i-1], key.get(nums[i-1]))] for i in indices]
            if r=='A30a' and end==118:
                seen.extend(range(119,135))
                yield 'A30a.repeat', [[(n,key.get(n))] for n in nums[118:134]]
        assert seen == list(range(1,len(nums)+1))


def reading():
    return dict(line.split('\t') for line in text('comparison.txt').splitlines())


def tables(runs, key):
    """Unedited decryption of both witnesses, validation input and corrected concordance."""
    header = ('# model: fr-1750-nospace\n# source: april30.txt and key.tsv\n'
              '# note: Both Dutch runs intact, no repaired numbers or values.\n')
    check('validation.tsv', header+''.join(n+'\t'+key.get(n,'?')+'\n' for a in runs.values() for n in a))
    series = {**dutch('train.txt'), **runs}
    paris = defaultdict(list)
    for name in ('paris.txt', 'paris_april11.txt', 'paris_april30.txt'):
        for r,ref,nums,g in french(name):
            if r in series and nums:
                paris[r].append((ref,nums,g))
    assert paris.keys() == series.keys()
    rows = ['run\t97CP.media/folio\tNL_count\tFR_visible\tequal_clear\tNL_figures\tFR_figures\tFR_interline_in_line_order']
    for run,nums in series.items():
        refs = ', '.join(dict.fromkeys(p for p,_,_ in paris[run]))
        other = [x for _,a,_ in paris[run] for x in a]
        words = ' '.join(g for _,_,g in paris[run] if g!='-')
        pairs = SequenceMatcher(None, nums, other, autojunk=False).get_matching_blocks()
        agree = sum('?' not in n for i,_,k in pairs for n in nums[i:i+k])
        rows.append('\t'.join(map(str,[run,refs,len(nums),len(other),agree,' '.join(nums),' '.join(other),words])))
    check('concordance.tsv','\n'.join(rows)+'\n')
    print('Dutch training groups',sum(map(len,dutch('train.txt').values())))
    for name, source in [('Paris','paris_april30.txt'), ('Dutch','april30.txt')]:
        rows = ['# '+name+' witness. Figures followed by the unedited output of key.tsv.',
                '# Each space separates groups. […] means no assignment. Colons introduce clear text.']
        body = []
        transcription = ['# Signed letter, 97CP/73. For interlines see paris_april30.txt.']
        for line in text(source).splitlines():
            if line and line[0].isdigit():
                line = line.split(' | ')[0]
                body.append(line)
                transcription.append(line)
                rows.extend([line,'= '+' '.join(key.get(n,'[…]') for n in line.split())])
            elif line.startswith(('@','>',':','/','!')):
                rows.append(line)
                transcription.append(line)
        if name=='Paris':
            check('paris_cipher.txt','\n'.join(transcription)+'\n')
        check(name.lower()+'_decryption.txt','\n'.join(rows)+'\n')
        check(name.lower()+'_groups.txt','\n'.join(body)+'\n')


def hashes():
    for line in text('SHA256SUMS.txt').splitlines():
        expected,name = line.split('  ',1)
        digest = sha256((HERE/name).read_bytes().replace(b'\r',b'')).hexdigest()
        if digest != expected:
            raise ValueError('Hash mismatch in '+name)


def main():
    if "--write" not in sys.argv:
        hashes()
    proposals,key,support = recover()
    runs = predict(proposals,key,support)
    hits,after = score(runs,key)
    collate(runs,key,support,hits,after)
    word_counts(runs,key,support)
    tables(runs, key)


if __name__ == '__main__':
    main()

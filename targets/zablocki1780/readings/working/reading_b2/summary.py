import json,sys,collections,re,importlib.util
sys.path.insert(0,'<workdir>/zab_reading_b2'); sys.path.insert(0,'<workdir>/zab_reading_b2/src')
import gaps,gists
sp=importlib.util.spec_from_file_location('gaps_b1','<workdir>/zab_reading_b1/gaps.py'); g1=importlib.util.module_from_spec(sp); sp.loader.exec_module(g1)
rows=json.load(open('src/counts.json'))
H="| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
L=[H]; tot=collections.Counter()
for r in rows:
    s=r['S']+r['P']; g=r['B']+r['Wk']+r['D']+r['D2']; o=r['O']+r['Nn']; gp=r['N']+r['U']
    assert s+r['T']+gp==r['W'] and g+o==gp
    L.append(f"| {r['title']} | {r['date']} | {r['G']} | {r['M']} | {r['W']} | {s} | {r['T']} | {gp} | {r['B']} | {r['Wk']} | {r['D']} | {r['D2']} | {g} | {o} | {100*s/r['W']:.1f}% |")
    for k,v in dict(G=r['G'],M=r['M'],W=r['W'],sp=s,T=r['T'],gp=gp,B=r['B'],Wk=r['Wk'],D=r['D'],D2=r['D2'],g=g,o=o,O=r['O'],Nn=r['Nn'],tov=r['tov']).items(): tot[k]+=v
L.append(f"| **All eleven** | | {tot['G']} | {tot['M']} | {tot['W']} | {tot['sp']} | {tot['T']} | {tot['gp']} | {tot['B']} | {tot['Wk']} | {tot['D']} | {tot['D2']} | {tot['g']} | {tot['o']} | {100*tot['sp']/tot['W']:.1f}% |")
def plus(k): return ' + '.join(str(x) for x in k)
sums=f"""- Word groups: {plus([r['W'] for r in rows])} = **{tot['W']}**.
- Read from S/P: {plus([r['S']+r['P'] for r in rows])} = **{tot['sp']}** = {100*tot['sp']/tot['W']:.1f}% of {tot['W']}.
- T used: {plus([r['T'] for r in rows])} = **{tot['T']}** ({tot['tov']} of them replaced by a guess because the T value breaks the sense).
- Gaps: {plus([r['N']+r['U'] for r in rows])} = **{tot['gp']}**.
- Guesses: B {tot['B']} + W {tot['Wk']} + D {tot['D']} + D2 {tot['D2']} = **{tot['g']}**. None is counted as read.
- Left open: {plus([r['O']+r['Nn'] for r in rows])} = **{tot['o']}** ({tot['O']} inside a sentence, {tot['Nn']} opening/closing groups).
- Check: {tot['sp']} + {tot['T']} + {tot['g']} + {tot['o']} = {tot['sp']+tot['T']+tot['g']+tot['o']} (= {tot['W']})."""
num=lambda x:(int(''.join(ch for ch in x if ch.isdigit())),x)
def uniq(xs):
    o=[]
    [o.append(x) for x in xs if x not in o]
    return o
def collect(G):
    by=collections.defaultdict(list)
    for d in G:
        for c,(k,g,r) in G[d].items():
            if k in('B','W'): by[c.lstrip('?')].append((d,g,k))
    return by
b2=collect(gaps.G); b1=collect(g1.G)
# A. across batches
ra=['| group | guess in batch 1 | batch 1 despatches | guess in batch 2 | batch 2 despatches | same? |','|---|---|---|---|---|---|']
nsame=ndiff=0
norm=lambda s: re.sub(r'[^a-zà-ÿ0-9]','',s.lower())
for c in sorted(set(b1)&set(b2),key=num):
    a=sorted(set(g for _,g,_ in b1[c])); b=sorted(set(g for _,g,_ in b2[c]))
    na={norm(x) for x in a}; nb={norm(x) for x in b}
    same=any(x.startswith(y) or y.startswith(x) for x in na for y in nb)
    nsame+=same; ndiff+=(not same)
    ra.append(f"| {c} | {' / '.join(a)} | {', '.join(uniq(d for d,*_ in b1[c]))} | {' / '.join(b)} | {', '.join(uniq(d for d,*_ in b2[c]))} | {'yes' if same else 'no'} |")
# open in one batch, guessed or open in the other
op1={c.lstrip('?') for d in g1.G for c,(k,g,r) in g1.G[d].items() if k=='O'}
op2={c.lstrip('?') for d in gaps.G for c,(k,g,r) in gaps.G[d].items() if k=='O'}
mixed=[]
for c in sorted((op1&(set(b2)|op2))|(op2&set(b1)),key=num):
    def f(by,op,G):
        out=[]
        if c in by:
            ds=[]; [ds.append(d) for d,*_ in by[c] if d not in ds]
            out.append(' / '.join(sorted(set(g for _,g,_ in by[c])))+' ('+', '.join(ds)+')')
        if c in op: out.append('open ('+', '.join(d for d in G if any(x.lstrip('?')==c and G[d][x][0]=='O' for x in G[d]))+')')
        return '; '.join(out) or '-'
    mixed.append(f"| {c} | {f(b1,op1,g1.G)} | {f(b2,op2,gaps.G)} |")
# B. within batch 2
rb=['| group | guess | class | despatches |','|---|---|---|---|']
for c in sorted(b2,key=num):
    if len(uniq(d for d,*_ in b2[c]))>1 and c not in b1: rb.append(f"| {c} | {' / '.join(sorted(set(g for _,g,_ in b2[c])))} | {'/'.join(sorted(set(k for *_,k in b2[c])))} | {', '.join(uniq(d for d,*_ in b2[c]))} |")
# C. T values replaced
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_3.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t'); key[t[0]]=t
TAG=re.compile(r'<([^<>|]*?)\?\|T([^<>|]+)>')
tv=collections.defaultdict(list)
for r in rows:
    for m in TAG.finditer(open(f"src/No{r['d']}.fr.txt",encoding='utf-8').read()): tv[m.group(2)].append((r['d'],m.group(1)))
tv1=collections.defaultdict(list)
for d in g1.G:
    for m in TAG.finditer(open(f"<workdir>/zab_reading_b1/src/No{d}.fr.txt",encoding='utf-8').read()): tv1[m.group(2)].append((d,m.group(1)))
rc=['| group | key value (T) | read here as | times | batch 2 despatches | batch 1 |','|---|---|---|---|---|---|']
for c in sorted(tv,key=num):
    ds=[]; [ds.append(d) for d,_ in tv[c] if d not in ds]
    o=tv1.get(c); one=' / '.join(sorted(set(g for _,g in o)))+' ('+', '.join(sorted(set(d for d,_ in o)))+')' if o else '-'
    kv=key.get(c) or key[re.sub(r"[a-z]$","",c)]
    rc.append(f"| {c} | {kv[1]} | {' / '.join(sorted(set(g for _,g in tv[c])))} | {len(tv[c])} | {', '.join(ds)} | {one} |")
ntv=sum(len(v) for v in tv.values()); assert ntv==tot['tov'],(ntv,tot['tov'])
files=', '.join(f"`READING_No{r['d']}.md`" for r in rows)
md=f"""# Zabłocki, Berlin 1792: reading of eleven newly decoded cipher despatches (batch B2, Nos 263 to 273)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All eleven despatches (16 June to 24 July 1792) now have a running French text and an English translation. {tot['sp']} of {tot['W']} word groups ({100*tot['sp']/tot['W']:.1f}%) are read from S/P key values. {tot['T']} more rest on tentative (T) values. Of the {tot['gp']} gaps, {tot['g']} carry a guess shown in angle brackets and {tot['o']} are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: {files}. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b2_part1/` (Nos 263 to 268) and `stamp_decode_b2_part2/` (Nos 269 to 273), the transcriptions in `<workdir>/zablocki1780/stamp_read_b2_part2/`, `key_v6_3.tsv`, and the batch 1 reading in `<workdir>/zab_reading_b1/`. No outside source was consulted. The request named the batch as June to August 1792; the headers as transcribed run from 16 June to 24 July.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with the two `COVERAGE.tsv` files, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, and that every T group is either marked ° or replaced by a tagged guess. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

{chr(10).join(L)}

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

{sums}

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each despatch

""" + '\n\n'.join(f"**{r['title']} ({r['date']}).** {gists.GIST[r['d']]}" for r in rows) + f"""

## Key review 1: groups without a key value guessed in both batches

{len(ra)-2} groups that have no key value carry a bounded or sentence guess in batch 1 and again in batch 2. In {nsame} the two guesses are the same word or syllable; in {ndiff} they differ. The agreeing ones are the first candidates for a key update, after a check against the scans. The batch 2 guesses were made with the batch 1 list in hand, so the two batches are not independent witnesses: what counts is whether the batch 1 value makes sense in the new sentence.

{chr(10).join(ra)}

Groups left open in one batch that occur in the other:

| group | batch 1 | batch 2 |
|---|---|---|
{chr(10).join(mixed) if mixed else '| none | | |'}

## Key review 2: new guesses that recur inside batch 2

{len(rb)-2} further groups without a key value take the same guess in two or more despatches of this batch.

{chr(10).join(rb)}

## Key review 3: T values replaced by a guess

{ntv} T groups ({len(tv)} different codes) were replaced because the tentative value breaks the sense. The last column shows the same code replaced in batch 1.

{chr(10).join(rc)}

## Key review 4: other candidates

Each reading file lists its own in section 4. The ones that recur or matter most:

- 1010 "-cki" (T) stands alone as a surname 7 times in this batch (Nos 263, 264, 270, 273) and twice in No 262: the Marshal each time, except in No 270, where it is the Polish envoy at Stockholm. The slot before 1011 Potzdam fits Potocki. In the signature of No 273 a doubtful 1010d closes Zabło-cki, so -cki is right for the lettered form.
- 21 "-eu-" (T) reads as heure / heureu- in three despatches (heures twice, heureusement, malheureuse). 2114 "-ge-" (T) reads as argent in three despatches, once in the set phrase "en argent comptant".
- 2223 "beau" (T) reads as base in No 272 and gives no sense in No 269. 1736 "-c" (T) is taken as -wi- / Wi- in two surnames (Matuszewicz in No 266; an unread name in No 273): low confidence.
- 136 "-mis-" (T) is -is again (Louis seven times, partis, permis, caisse), as in batch 1. 1563 "-us" and 1564 "-venus" (T) are both -us (écus, Alopéus, prévenus, tenus, rendus). 2383 "cher-" (T) is chez three times and ch- / che- in Schlieffen and chevaux. 3413 "quatorze" (T) is 12 again; 3415 (no value) is 14 by the number run and by the sense in No 272.
- S/P values that do not fit: 484 "-né" serves as ne throughout; 2325 "celui" (P) is cent twice more (Nos 263, 270); 3278 "Françoise" (P) is François; 121 "interven-" (P) is inter-; 2134 "augment-" (P) is attenti- in No 263.
- Lettered groups with no line of their own in the key fall back in the decode on the bare number, and then read as the opening syllable of that word, not the word: 868c pro-, 3166c ex-, 388d mécon-, 2460c consi-, 713a pai-, 1613a vér-, 3356b gra-, 1201c réu-, 2708c cré-, 385d Mau-, 1168b résu-, 3061c em-, 2130c atte-, 251d Lan-, 2257e Brü-, 2371a Char-. A rule for the decode script, not a change to single values.
- Groups one digit away from the group the sense wants (not marked doubtful in the transcription): 1383 for 1583 (No 264); 3038 for 3058, 3005 for 3065, 3384 for 3304, 3275 for 2275 (No 266); 2802 for 2852, 3013 for 3015 (No 267); 201 for 301, 78 for 68 (No 268); 1204 for 1207 twice? no, once, and 276 for 267 (No 272); 444 for 414, 1057 for 1037 (No 273); 1037 for 1057 twice (Nos 266, 268), and twice more as a doubtful group (Nos 264, 265); 2712 for 2212 in the signature (No 271). With batch 1 this makes a pattern: 3 and 5, 0 and 5, and a dropped or added 0 (121 for 1021, 314 for 3014 or 3114, 3027 for 327). They may be slips in the original or in the transcription; the scans were not looked at for this reading.
- 314 (no value) wants "en" in No 263 and in No 260 of batch 1, and "Envoyé" in No 270. 252 (no value) is open in No 263 and in No 260. 2343, guessed Chambellan twice in batch 1, does not take that word in No 263. 3010 fits -ei- in No 271 and not in No 264. 2408 is Collège in Nos 265 and 269; the doubtful 2408 in No 263 is something else.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the syllables spell them. Where a name rests on a guess or on a replaced T value (Potocki, Wurtemberg, Chreptowicz, Matuszewicz, Brzesc, Lithuanie, Neustadt, Maucler, Sources / Forces, Dannemarc, Aschaffenbourg, Hesse-Cassel) the tag shows it. Zwykowski, Schlieffen, Lindenau, Moellendorff, Simolin, Alopéus, Hohenlohe, Bojanowski and Obniski are spelt out in S/P or T syllables. Who these people were, and the weekday checks (8 July 1792 a Sunday, 10 July a Tuesday, 27 June a Wednesday), are the editor's general knowledge and reckoning and were not looked up.
- Clear passages in the originals of Nos 264, 265, 267, 268, 269, 272 and 273 were not transcribed and are not part of this reading; the transcription headers give their first words, quoted in the notes.
- Punctuation groups are rendered freely (the decode gives most of them as a full stop).
"""
md=md.replace("1204 for 1207 twice? no, once, and 276 for 267 (No 272)","1204 for 1207 and 276 for 267 (No 272)")
open('SUMMARY.md','w',encoding='utf-8').write(md)
print(chr(10).join(L)); print(sums); print(chr(10).join(ra)); print(chr(10).join(mixed)); print(chr(10).join(rb)); print(chr(10).join(rc))

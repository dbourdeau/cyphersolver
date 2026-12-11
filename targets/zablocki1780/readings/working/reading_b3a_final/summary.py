import json,sys,collections,re,importlib.util
B='<workdir>/zab_reading_b3a'
sys.path.insert(0,B); sys.path.insert(0,B+'/src')
import gaps,gists
def load(name,path):
    sp=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
g1=load('gaps_b1','<workdir>/zab_reading_b1/gaps.py'); g2=load('gaps_b2','<workdir>/zab_reading_b2/gaps.py')
rows=json.load(open(B+'/src/counts.json'))
H="| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
L=[H]; tot=collections.Counter()
for r in rows:
    s=r['S']+r['P']; g=r['B']+r['Wk']+r['D']+r['D2']; o=r['O']+r['Nn']; gp=r['N']+r['U']
    assert s+r['T']+gp==r['W'] and g+o==gp
    L.append(f"| {r['title']} | {r['date']} | {r['G']} | {r['M']} | {r['W']} | {s} | {r['T']} | {gp} | {r['B']} | {r['Wk']} | {r['D']} | {r['D2']} | {g} | {o} | {100*s/r['W']:.1f}% |")
    for k,v in dict(G=r['G'],M=r['M'],W=r['W'],sp=s,T=r['T'],gp=gp,B=r['B'],Wk=r['Wk'],D=r['D'],D2=r['D2'],g=g,o=o,O=r['O'],Nn=r['Nn'],tov=r['tov'],dag=r['dag']).items(): tot[k]+=v
L.append(f"| **All twelve** | | {tot['G']} | {tot['M']} | {tot['W']} | {tot['sp']} | {tot['T']} | {tot['gp']} | {tot['B']} | {tot['Wk']} | {tot['D']} | {tot['D2']} | {tot['g']} | {tot['o']} | {100*tot['sp']/tot['W']:.1f}% |")
plus=lambda k:' + '.join(str(x) for x in k)
assert tot['sp']+tot['T']+tot['g']+tot['o']==tot['W']
sums=f"""- Groups: {plus([r['G'] for r in rows])} = **{tot['G']}**. Marks: {plus([r['M'] for r in rows])} = **{tot['M']}**.
- Word groups: {plus([r['W'] for r in rows])} = **{tot['W']}** (= {tot['G']} - {tot['M']}).
- Read from S/P: {plus([r['S']+r['P'] for r in rows])} = **{tot['sp']}** = {100*tot['sp']/tot['W']:.1f}% of {tot['W']}.
- T used: {plus([r['T'] for r in rows])} = **{tot['T']}** ({tot['tov']} of them replaced by a guess because the T value breaks the sense).
- Gaps: {plus([r['N']+r['U'] for r in rows])} = **{tot['gp']}**.
- Guesses: B {tot['B']} + W {tot['Wk']} + D {tot['D']} + D2 {tot['D2']} = **{tot['g']}**. None is counted as read.
- Left open: {plus([r['O']+r['Nn'] for r in rows])} = **{tot['o']}** ({tot['O']} inside a sentence, {tot['Nn']} opening/closing groups).
- Check: {tot['sp']} + {tot['T']} + {tot['g']} + {tot['o']} = {tot['sp']+tot['T']+tot['g']+tot['o']} (= {tot['W']})."""
num=lambda x:(int(''.join(ch for ch in x if ch.isdigit()) or 0),x)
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
def opens(G): return {c.lstrip('?'):[d for d in G if any(x.lstrip('?')==c.lstrip('?') and G[d][x][0]=='O' for x in G[d])] for d0 in G for c,(k,g,r) in G[d0].items() if k=='O'}
b3=collect(gaps.G); b1=collect(g1.G); b2=collect(g2.G)
o3=opens(gaps.G); o1=opens(g1.G); o2=opens(g2.G)
norm=lambda s: re.sub(r'[^a-zà-ÿ0-9]','',s.lower())
def cell(by,c):
    if c not in by: return '-'
    return ' / '.join(sorted(set(g for _,g,_ in by[c])))+' ('+', '.join(uniq(d for d,*_ in by[c]))+')'
ra=['| group | batch 1 | batch 2 | batch 3a | despatches in 3a | same? |','|---|---|---|---|---|---|']; nsame=ndiff=0
for c in sorted(set(b3)&(set(b1)|set(b2)),key=num):
    prev={norm(x) for by in (b1,b2) if c in by for _,g,_ in by[c] for x in g.split(' / ')}
    now={norm(x) for _,g,_ in b3[c] for x in g.split(' / ')}
    same=any(x and y and (x.startswith(y) or y.startswith(x)) for x in prev for y in now)
    nsame+=same; ndiff+=(not same)
    ra.append(f"| {c} | {cell(b1,c)} | {cell(b2,c)} | {' / '.join(sorted(set(g for _,g,_ in b3[c])))} | {', '.join(uniq(d for d,*_ in b3[c]))} | {'yes' if same else 'no'} |")
mixed=[]
for c in sorted((set(o3)&(set(b1)|set(b2)|set(o1)|set(o2)))|(set(b3)&(set(o1)|set(o2))),key=num):
    if c=='--': continue
    def f(by,op):
        out=[]
        if c in by: out.append(cell(by,c))
        if c in op: out.append('open ('+', '.join(op[c])+')')
        return '; '.join(out) or '-'
    mixed.append(f"| {c} | {f(b1,o1)} | {f(b2,o2)} | {f(b3,o3)} |")
rb=['| group | guess | class | despatches |','|---|---|---|---|']
for c in sorted(b3,key=num):
    if len(uniq(d for d,*_ in b3[c]))>1 and c not in b1 and c not in b2: rb.append(f"| {c} | {' / '.join(sorted(set(g for _,g,_ in b3[c])))} | {'/'.join(sorted(set(k for *_,k in b3[c])))} | {', '.join(uniq(d for d,*_ in b3[c]))} |")
key={}
for l in open('<workdir>/zablocki1780/key/key_v6_3.tsv',encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    t=l.rstrip('\n').split('\t'); key[t[0]]=t
TAG=re.compile(r'<([^<>|]*?)\?\|T([^<>|]+)>')
def tvs(G,base):
    tv=collections.defaultdict(list)
    for d in G:
        for m in TAG.finditer(open(f"{base}/src/No{d}.fr.txt",encoding='utf-8').read()): tv[m.group(2)].append((d,m.group(1)))
    return tv
tv=tvs({r['d']:0 for r in rows},B); tv1=tvs(g1.G,'<workdir>/zab_reading_b1'); tv2=tvs(g2.G,'<workdir>/zab_reading_b2')
rc=['| group | key value (T) | read here as | times | batch 3a despatches | batch 1 | batch 2 |','|---|---|---|---|---|---|---|']
for c in sorted(tv,key=num):
    def one(t):
        o=t.get(c); return ' / '.join(sorted(set(g for _,g in o)))+' ('+', '.join(uniq(d for d,_ in o))+')' if o else '-'
    kv=key.get(c) or key[re.sub(r"[a-z]$","",c)]
    rc.append(f"| {c} | {kv[1]} | {' / '.join(sorted(set(g for _,g in tv[c])))} | {len(tv[c])} | {', '.join(uniq(d for d,_ in tv[c]))} | {one(tv1)} | {one(tv2)} |")
ntv=sum(len(v) for v in tv.values()); assert ntv==tot['tov'],(ntv,tot['tov'])
# D2 list
rd=['| despatch | group as read | read as | remark |','|---|---|---|---|']; nd2=0
for r in rows:
    for c,(k,g,rem) in gaps.G[r['d']].items():
        if k=='D2': rd.append(f"| {r['title']} | {c} | {g} | {rem} |"); nd2+=1
# open in sentence list
ro=['| despatch | group | remark |','|---|---|---|']; no=0
cnt_open=collections.Counter()
for r in rows:
    fr=open(f"{B}/src/No{r['d']}.fr.txt",encoding='utf-8').read()
    for c,(k,g,rem) in gaps.G[r['d']].items():
        if k=='O':
            n=len(re.findall(r'\['+re.escape(c)+r'\]',fr))
            if n: ro.append(f"| {r['title']} | {c}{' (x'+str(n)+')' if n>1 else ''} | {rem} |"); no+=n
assert no==tot['O'],(no,tot['O'])
files=', '.join(f"`READING_No{r['d']}.md`" for r in rows)
md=f"""# Zabłocki, Berlin 1792: reading of twelve newly decoded cipher despatches (batch B3a, Nos 274 to 291)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All twelve despatches (28 July to 9 October 1792: Nos 274, 275, 279, 280, 282, 284, 285, 286, 288, 289, 290, 291) now have a running French text and an English translation. {tot['sp']} of {tot['W']} word groups ({100*tot['sp']/tot['W']:.1f}%) are read from S/P key values. {tot['T']} more rest on tentative (T) values. Of the {tot['gp']} gaps, {tot['g']} carry a guess shown in angle brackets and {tot['o']} are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: {files}. Inputs were read only: the decodes in `<workdir>/zablocki1780/stamp_decode_b2_part3/` (Nos 274, 275) and `stamp_decode_b3_fix2_114612/` (the other ten); the transcriptions in `stamp_read_b2_final/` (Nos 274, 275), `stamp_read_b3_279/`, `stamp_read_b3_zab_read_b3_w1_113959/` (280, 282), `w2_114045/` (284, 285), `w3_114132/` (286, 288), `w4_114221/` (289, 290) and `w5_114316/` (291); `key_v6_3.tsv`; and the readings of batches 1 and 2 in `<workdir>/zab_reading_b1/` and `<workdir>/zab_reading_b2/`. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with the two `COVERAGE.tsv` files, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group, that every T group is either marked ° or replaced by a tagged guess, and that every clear-text mark in the transcription lines appears in both texts. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

{chr(10).join(L)}

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

{sums}

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense: {tot['dag']} places in the French texts carry ‡, where an S/P value breaks the sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

Four of the {tot['O']} groups left open inside a sentence are not cipher groups: a dash written in the line in Nos 279, 285, 286 and 290 is counted as a group by the decode, and is carried as `[--]` so that the counts agree with `COVERAGE.tsv`.

## Gist of each despatch

""" + '\n\n'.join(f"**{r['title']} ({r['date']}).** {gists.GIST[r['d']]}" for r in rows) + f"""

## Key review 1: groups without a key value guessed here and in an earlier batch

{len(ra)-2} groups that have no key value carry a bounded or sentence guess in batch 1 or batch 2 and again here. In {nsame} the guesses are the same word or syllable; in {ndiff} they differ. The agreeing ones are the first candidates for a key update, after a check against the scans. These guesses were made with the earlier lists in hand, so the batches are not independent witnesses: what counts is whether the earlier value makes sense in the new sentence.

{chr(10).join(ra)}

Groups left open in one batch that occur in another:

| group | batch 1 | batch 2 | batch 3a |
|---|---|---|---|
{chr(10).join(mixed) if mixed else '| none | | | |'}

## Key review 2: new guesses that recur inside this batch

{len(rb)-2} further groups without a key value take the same guess in two or more despatches of this batch.

{chr(10).join(rb)}

## Key review 3: T values replaced by a guess

{ntv} T groups ({len(tv)} different codes) were replaced because the tentative value breaks the sense. The last two columns show the same code replaced in batches 1 and 2. The batch 2 values for 21, 1010, 1171, 1736 and 2114 were known when this batch was read. Those for 466 (muni-), 1266 (secrét-) and 2242 (bruit) were not looked at beforehand, and the same word was reached here from the sentence and the slot.

{chr(10).join(rc)}

## Key review 4: doubtful groups read with one digit changed (D2)

{nd2} different groups in {tot['D2']} places (two of them stand twice in No 285). Each needs a look at the scan.

{chr(10).join(rd)}

## Key review 5: groups left open inside a sentence

{tot['O']} places.

{chr(10).join(ro)}

## Key review 6: other candidates

Each reading file lists its own in section 5. The ones that recur or matter most:

- 326 / 326d "nomm-" (T): Mag- in Magistrat (No 275) and magasins three times (Nos 285, 289 twice). With batch 1 (magnanime, Magdebourg) the value mag- looks settled for both forms.
- 2114 "-ge-" (T): argent in Nos 285 (twice, once doubtful) and 290, as in batch 2. 21 "-eu-" (T): heure(s) in Nos 279 and 282, as in batch 2.
- 1242 "-ti-" (T): sacri- / sacr- (sacrifices in No 279, sacrée in No 289). 1736 "-c" (T): Wi- (Winspel in No 275, Wintzingerode in No 288); batch 2 had -wi- with low confidence.
- 2375 / 2375c "avoir" (T): Château and -chat (Nos 275, 274). 2242 "-it" (T): bruit twice (No 274). 744 "promi-" (T): patriot- twice (No 291). 1155 "-eu" (T): résist- (No 291). 171 "o-" (T): jusque (No 289). 466 "Mr" (T): muni- (No 290). 582 "-noi-" (T): -oi- (No 288). 1266 "con-" (T): secrét- (No 280). 765 "peu" (T): peuple (No 286).
- 1010 "-cki" (T): Potocki three times as a surname standing alone (No 279; No 286 twice, the second with -a for Potocka); in the signatures of Nos 288 and 290 it is plain -cki.
- 136 "-mis-" (T) is -is again throughout (Louis, marquis, permis, surpris, dentiste, patriotisme). 1564 "-venus" (T) is -us (Alopeus, Sartorius, revenus).
- S/P values that do not fit: 2325 "celui" (P) is cent in Nos 274, 275, 280 (as -cen-) and 291, as in batches 1 and 2; 365 "mal" (P) is mais four times in No 291; 2302d "campagne" (P) is camp six times (Nos 286, 288, 291); 2706 "crain-" (P) stands for cours in No 280; 2703 "Courier" (S) is cou- / coû- (Nos 285, 291); 1044 "quoi" and 1034 "quel" (S) stand for -r- (No 288); 2826 "devoit" is devoir (No 291).
- 1628 (no value): vingt in three despatches (long service of .. years, No 280; .. deux chariots, No 285; 16 jusqu'à .. mille hommes, No 289). The sense is strong; the slot lies before Ville (1634, T), so the order is only approximate.
- 1315 (no value): sistème in Nos 279 and 286 on the sentence; 1315d closes a-ma-nu-en-sis in No 291, which supports sis- for the number.
- 3276 frais (No 280, twice), 2484 cordon (No 274, three times) with 2484c cor- (No 288), 3117 équipage and 3116 épargne (Nos 274, 275), 2787 dépense (Nos 275, 285), 252 lent- / -lent (No 279 twice; open in batches 1 and 2), 535 n'ont (Nos 274 twice, 291), 87r / 87h indé- (Nos 274, 286), 1712 vous (No 286, three times).
- 874 stands three times in No 285 where pour (814) is wanted, twice as a doubtful group. 3033 stands for elle (3053) in Nos 280 and 285 and for éclat in No 288. 2835, doubtful twice, wants donn- (2855) in No 280 and devien- (2825) in No 289. 1037 is -re / ré- in Nos 284, 285 and 291, as in batch 2: the 3 and the 5 are confused in this hand.
- 3078, a closing group everywhere else, stands inside a sentence in No 280 after appar-, in the slot after 3077 -ent: -ente. 1350 "Her-" (T) stands in a closing run in No 284 as in No 261.
- 3382 and 3383 are opening and closing quotation marks (Nos 286, 289); the decode script prints them as ":" and "?". 3374 and 3375 work as brackets in No 291. 3387 (no value, Nos 274, 286) lies in the same run.
- The numbers 3441b, 3468, 3470 and 3471a (page, year, year, year) are left open; 3401 is 1 by the run.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the syllables spell them. Where a name rests on a guess or on a replaced T value (Wurtemberg, Chreptowicz, Lindenowski, Bernstorff, Dannemarc, Potocki, Reitzenstein, Brühl, Breteuil, Małachowski, Wintzingerode, Lithuanie, Clèves, Mława, Buchholtz in No 279, Staroste Radziszewski) the tag shows it. Möllendorf, Lucchesini, Schulenbourg, Bischofwerder, Heymann, Alopeus, Nesselrode, Sartorius, Szwykowski, Grabowski, Sołtan, Elmpt, Spielmann, Lévêque and Pontarrier are spelt out in S/P or T syllables. Who these people were, and the weekday reckoning for "mardi dernier", are the editor's general knowledge and were not looked up.
- Clear passages stand in the originals of Nos 275, 279, 280, 282, 284, 286, 288, 289, 290 and 291. They were not transcribed and are not part of this reading; section 4 of each file gives their opening words as recorded in the transcription header. Nos 274 and 285 are wholly in cipher. In Nos 284, 286, 288 and 289 the cipher depends on the clear text around it.
- Nos 276 to 278, 281, 283 and 287 are not in this batch; the transcription headers record that no header for Nos 276 to 278 or 287 stands in the unit.
- Punctuation groups are rendered freely.
"""
open(B+'/SUMMARY.md','w',encoding='utf-8').write(md)
print(chr(10).join(L)); print(sums); print(len(ra)-2,nsame,ndiff,len(rb)-2,ntv,nd2,tot['O'])

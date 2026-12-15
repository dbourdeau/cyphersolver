import json,sys,collections,subprocess
sys.path.insert(0,'<workdir>/zab_reading_b1'); sys.path.insert(0,'<workdir>/zab_reading_b1/src')
import gaps,gists
rows=json.load(open('src/counts.json'))
H="| despatch | date | groups | marks | word groups | S/P read | T used | gaps | guesses B | guesses W | doubtful D | doubtful D2 | guesses in all | left open | S/P share |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"
L=[H]; tot=collections.Counter()
for r in rows:
    sp=r['S']+r['P']; g=r['B']+r['Wk']+r['D']+r['D2']; o=r['O']+r['Nn']; gp=r['N']+r['U']
    assert sp+r['T']+gp==r['W'] and g+o==gp
    L.append(f"| {r['title']} | {r['date']} | {r['G']} | {r['M']} | {r['W']} | {sp} | {r['T']} | {gp} | {r['B']} | {r['Wk']} | {r['D']} | {r['D2']} | {g} | {o} | {100*sp/r['W']:.1f}% |")
    for k,v in dict(G=r['G'],M=r['M'],W=r['W'],sp=sp,T=r['T'],gp=gp,B=r['B'],Wk=r['Wk'],D=r['D'],D2=r['D2'],g=g,o=o,O=r['O'],Nn=r['Nn'],tov=r['tov']).items(): tot[k]+=v
L.append(f"| **All seven** | | {tot['G']} | {tot['M']} | {tot['W']} | {tot['sp']} | {tot['T']} | {tot['gp']} | {tot['B']} | {tot['Wk']} | {tot['D']} | {tot['D2']} | {tot['g']} | {tot['o']} | {100*tot['sp']/tot['W']:.1f}% |")
def plus(k): return ' + '.join(str(x) for x in k)
sums=f"""- Word groups: {plus([r['W'] for r in rows])} = **{tot['W']}**.
- Read from S/P: {plus([r['S']+r['P'] for r in rows])} = **{tot['sp']}** = {100*tot['sp']/tot['W']:.1f}% of {tot['W']}.
- T used: {plus([r['T'] for r in rows])} = **{tot['T']}** ({tot['tov']} of them replaced by a guess because the T value breaks the sense).
- Gaps: {plus([r['N']+r['U'] for r in rows])} = **{tot['gp']}**.
- Guesses: B {tot['B']} + W {tot['Wk']} + D {tot['D']} + D2 {tot['D2']} = **{tot['g']}**. None is counted as read.
- Left open: {plus([r['O']+r['Nn'] for r in rows])} = **{tot['o']}** ({tot['O']} inside a sentence, {tot['Nn']} opening/closing groups).
- Check: {tot['sp']} + {tot['T']} + {tot['g']} + {tot['o']} = {tot['sp']+tot['T']+tot['g']+tot['o']} (= {tot['W']})."""
# guesses seen in more than one despatch
by=collections.defaultdict(list)
for d in gaps.G:
    for c,(k,g,r) in gaps.G[d].items():
        if k in('B','W') : by[c.lstrip('?')].append((d,g,k))
rep=['| group | guess | class | despatches |','|---|---|---|---|']
for c in sorted(by,key=lambda x:(int(''.join(ch for ch in x if ch.isdigit())),x)):
    if len(by[c])>1: rep.append(f"| {c} | {' / '.join(sorted(set(g for _,g,_ in by[c])))} | {'/'.join(sorted(set(k for *_,k in by[c])))} | {', '.join(d for d,*_ in by[c])} |")
nrep=len(rep)-2
md=f"""# Zabłocki, Berlin 1792: reading of seven newly decoded cipher despatches (batch B1)

PRIVATE working paper. Nothing sent, posted or filed. Version 1.0, 3 Dec 2026.

**Bottom line.** All seven despatches now have a running French text and an English translation. {tot['sp']} of {tot['W']} word groups ({100*tot['sp']/tot['W']:.1f}%) are read from S/P key values. {tot['T']} more rest on tentative (T) values. Of the {tot['gp']} gaps, {tot['g']} carry a guess shown in angle brackets and {tot['o']} are left open. The guesses are not readings. No clear copy is known to this project, and no person has checked the key or this reading group by group.

Files: `READING_No248.md`, `READING_No249annex.md`, `READING_No258.md`, `READING_No259.md`, `READING_No260.md`, `READING_No261.md`, `READING_No262.md`. Inputs were read only: the decodes in `<workdir>/zab_decode_b1/`, the transcriptions in `<workdir>/zab_read_b1/`, and `key_v6_3.tsv`. No outside source was consulted.

Check tool: `python3 -I build.py` recounts every despatch from the transcription and the key, compares with `COVERAGE.tsv`, and checks that every gap in the decode appears exactly once in the French and once in the English, either as a tagged guess or as an open group. Result: validation: no errors. There is no project checker for a reading of this kind; `_check_writeup.py` and `_check_profile.py` were not run, because no target folder, page or profile was touched.

## Counts per despatch

{chr(10).join(L)}

Classes: B = bounded guess, key order and sentence agree. W = sentence guess, key order only approximate. D = doubtful group in the transcription whose key value, digits as read, fits. D2 = doubtful group read with one digit changed. Left open includes the opening and closing groups that have no place in the sentence.

Sums, written out:

{sums}

"S/P share" is the same figure as `SP_share` in the decode's `COVERAGE.tsv`. It is a count of groups with a strong or probable key value, not a measure of how much reads as sense. The project's read bar (95% of tokens read as sense, measured) was not measured here.

## Gist of each despatch

""" + '\n\n'.join(f"**{r['title']} ({r['date']}).** {gists.GIST[r['d']]}" for r in rows) + f"""

## Guesses that recur across despatches

{nrep} groups without a key value take the same guess in two or more despatches. These are the first candidates for a key update, after a check against the scans.

{chr(10).join(rep)}

## Main candidates for key review

Each reading file lists its own in section 4. The ones that recur or matter most:

- 326d "nomm-" (T) reads as Mag- three times (magnanime, Magdebourg twice).
- 3354 "gouverne-" (T) reads as grâce twice (grâce, dis-grâce).
- 1010 "-cki" (T) stands alone as a surname twice in No 262; the slot before 1011 Potzdam fits Potocki.
- 1338 "trouppes" (T) reads as sond- (sonder). 1146 "répon-" (T) reads as repos. 3413 "quatorze" (T) is 12 by the number run.
- 181 "-kel" (T) reads as Ke- twice. 136 "-mis-" (T) reads as -is three times. 1564 "-venus" (T) reads as -us twice.
- 2826 "devoit" (S) reads as devoir throughout. 2325 "celui" (P) reads as cent in No 260.
- One-digit differences worth a look on the scans: 1252 for 1222 and 2778 3124 for 2768 3134 in No 258; 3138 for 3183 in No 259; 3383 for 3183 in the annex; 1531 for 1551, 2862 for 2802, 3847 for 2847, 3001 for 301 (twice) and 1381 for 3381 in No 262. These may be slips in the original or in the transcription; the scans were not looked at for this reading.

## Limits

- The reading was made from the decode and the transcription, not from the images.
- Names are given as the text spells them. Where a name rests on a guess (Chreptowicz, Wurtemberg, Courlande, Potocki, Ogiński, Oborski, Maucler, Soldin, Bestuchef, Stadhouder, la Haye), the tag shows it. These identifications lean on general knowledge of the period and were not looked up.
- Clear passages in the originals of Nos 248, 258 and 262 were not transcribed and are not part of this reading.
"""
open('SUMMARY.md','w',encoding='utf-8').write(md)
print(chr(10).join(L)); print(sums); print(nrep)

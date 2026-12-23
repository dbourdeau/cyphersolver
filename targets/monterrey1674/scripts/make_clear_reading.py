"""Write a reading file for a cipher letter whose text is read from a clear of the time (a translation or decipherment
of the Duke's secretariat). The reading follows the clear's own lines. A word counts as read when the clear gives it with
nothing supplied; a hole is a word with letters lost in the binding ('[..]', '[...]') or supplied by the transcriber
('no[ticias]?'), or a word on which the two readers of the clear differ and the image did not decide (HOLES). Words
the cipher has and the clear leaves out are added where key v3 gives them (EXTRA, marked "cipher only"). Heading lines
of the clear that are not in cipher are skipped (SKIP). Usage (from the target folder):
python3 -I scripts/make_clear_reading.py SPEC.json OUT.md"""
import json, re, sys
S = json.load(open(sys.argv[1]))
EXP = re.compile(r'\[(?:uestra|xcelencia|ue|o|cis|eri|ane|celentisi|eño|elas|ela|iembr|celenci|erci|uar|io|on|es|neu|cellen|ætera|c|esté|es|ajestad|ar|ori|uard|eñore)\]')
def is_hole(w, lid):
    if (lid, w) in {tuple(x[:2]) for x in S.get('holes', [])}: return True
    if re.search(r'\[\.+\]', w): return True
    w2 = EXP.sub('', w.replace('[del:', '['))
    return '[' in w2 and not w2.startswith('[del')
L = [f"# {S['doc']}: {S['title']}", '', S['header'], '',
     'COUNTS', '']
strict = dep = 0; body = []
for l in open(S['clear'], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) < 4: continue
    lid = f'{f[0]}{f[1]}{f[2]}'
    if lid in S.get('skip', []): continue
    txt = re.sub(r'\[del:[^\]]*\]', '', f[3]).replace('\\', '').replace('/', ' ')
    txt = re.sub(r'V\[uestra\]\s*E\[xcelencia\]', 'V.E.', txt)  # one word, as the cipher's one code
    out = []
    for w in txt.split():
        if not re.search(r'[A-Za-zÀ-ÿ]', w): out.append(w); continue
        if is_hole(w, lid):
            out.append(f"«{w.replace('[', '(').replace(']', ')')}»[hole: {dict((tuple(h[:2]), h[2]) for h in S.get('holes', [])).get((lid, w), 'letters lost in the binding or supplied in the clear')}]"); dep += 1
        else:
            out.append(EXP.sub(lambda m: m.group(0)[1:-1], w)); strict += 1
    for x in S.get('extra', []):
        if x[0] == lid: out.append(f"{x[1]} [cipher only, read with key v3: {x[2]}]"); strict += len(x[1].split())
    body.append(f'**{lid}** ' + ' '.join(out)); body.append('')
L[4] = f"Count: strict words {strict}; holes {dep}; unread stretches 0 (cipher groups: {S['groups']})." 
open(sys.argv[2], 'w').write('\n'.join(L + body))
print(S['doc'], 'strict', strict, 'holes', dep, f'{strict/(strict+dep):.3f}')

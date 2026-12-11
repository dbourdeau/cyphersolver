"""make_reading_L.py: write the second-pass German reading of batch L and its word count.

Input: the first-pass reading (gerlach_next/L/reading.md, its word breaks and line numbers), reconcile_L.tsv
(which marked words the second-pass decode now gives as written) and the undecided-sign words below.
Marks in the output: plain word = read (the decoded letters give it, period spelling);
  <word> = a hole: the decode gives another form (decoded form in the page notes), the reading's sense supplied;
  word? = a hole: the word stands on a sign still undecided on the image;
  [?] = a hole: no sense.
Count rule (README read bar, by cipher words): a word is read only if it is plain. Clear-script text {..} is not counted.
"""
import re, collections, os
os.chdir('/home/claude/fr_gerlach/L2')
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
txt = open('/home/claude/gerlach_next/L/reading.md', encoding='utf-8').read()
R = [l.rstrip('\n').split('\t') for l in open('reconcile_L.tsv', encoding='utf-8')][1:]
status = {(r[0], int(r[1]), r[2]): r for r in R}
MANUAL = {('110', 21, '[?]'): 'wider', ('110', 22, '[?]'): 'gedecket', ('118', 20, 'l[?]s'): 'las'}
READ_LEFT = {('115', 3), ('116', 5)}  # first pass: judged sense or period form, printed as decoded
UNDECIDED = {('111', 16, 'nemet'): 'TRI? (8-like or triangle)', ('113', 24, 'sondern'): 'H? (H/HASH)',
             ('115', 14, 'calciniret'): 'DOT? (no dot visible)', ('117', 19, 'umb'): 'THE? (THE/CC at the frame)'}
UNDEC_IN_HOLES = {('110', 19, 'hinein'): 'HASH?, DOT?', ('112', 23, 'rosmist'): 'SEVEN?', ('118', 3, 'fein'): 'THE?',
                  ('118', 6, 'treuge'): '4U?', ('118', 8, 'zigel'): '4U?', ('118', 15, 'mit'): 'THE?', ('118', 16, 'eine'): 'THE?',
                  ('119', 5, 'kalt'): 'ARW?', ('119', 12, 'wie'): 'THE?', ('119', 14, 'super'): '4R?, SEVENX? (ink blot)'}
PASS2_DEC = {('117', 6, 'calcinatum'): 'ualcinatum'}
out, tot, holes = [], collections.Counter(), collections.defaultdict(list)
for sec in re.split(r"^## p\. ?", txt, flags=re.M)[1:]:
    page = sec.split("\n", 1)[0].strip()
    out.append(f"\n## p.{page}\n")
    for m in re.finditer(r"^`(\d+)\.(\d+)` (.*?)\s*$", sec, re.M):
        ln = int(m.group(2)); new = []
        for w in m.group(3).split():
            mm = re.match(r"^(.*?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)$", w)
            base = mm.group(1) if mm else w
            if w.startswith('{'):
                new.append(w); continue
            if not re.search(r"[a-z?]", w):
                continue  # a stray footnote mark of the first pass (115.03), not a word
            tot[page] += 1
            if mm:
                r = status.get((page, ln, base))
                key = (page, ln, base)
                if key in MANUAL:
                    new.append(MANUAL[key]); continue
                if r and r[3] == 'left' and (page, ln) in READ_LEFT:
                    new.append(base); continue
                if r and r[6] == 'resolved':
                    new.append(r[5]); continue
                dec = r[4] if r else ''
                tgt = (r[5] if r else '') or ''
                if base.startswith('⟨'):
                    shown = '<' + base.strip('⟨⟩') + '>'
                elif '[?]' in base:
                    shown = '[?]'
                else:
                    shown = '<' + (tgt or base) + '>'
                why = UNDEC_IN_HOLES.get((page, ln, tgt))
                p2 = PASS2_DEC.get((page, ln, tgt))
                holes[page].append(f"{page}.{ln:02d} {shown}: first pass decoded *{dec}*" + (f", second pass *{p2}*" if p2 else ", unchanged in the second pass") + (f"; sign undecided on the image: {why}" if why else ""))
                new.append(shown)
            else:
                if (page, ln, base) in UNDECIDED:
                    holes[page].append(f"{page}.{ln:02d} {base}?: stands on {UNDECIDED[(page, ln, base)]}, undecided on the image")
                    new.append(base + '?')
                else:
                    new.append(base)
        out.append(f"`{page}.{ln:02d}` " + ' '.join(new) + "  ")
    out.append("\nHoles:\n" + "\n".join(f"- {h}" for h in holes[page]) + "\n" if holes[page] else "\nHoles: none\n")
open('reading_L_pass2_body.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
rows = []
T = [0, 0]
for p in sorted(tot, key=int):
    t, h = tot[p], len(holes[p]); T[0] += t; T[1] += t - h
    need = -(-95 * t // 100)
    rows.append(f"| p.{p} | {t} | {h} | {t} - {h} = {t-h} | {100*(t-h)/t:.1f}% | {need} | {'yes' if t-h >= need else 'no, ' + str(need-(t-h)) + ' short'} |")
open('count_L_pass2.md', 'w').write("| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |\n|---|---|---|---|---|---|---|\n" + '\n'.join(rows) + f"\n| All | {T[0]} | {T[0]-T[1]} | {T[0]} - {T[0]-T[1]} = {T[1]} | {100*T[1]/T[0]:.2f}% | {-(-95*T[0]//100)} | {'yes' if T[1] >= -(-95*T[0]//100) else 'no'} |\n")
print(open('count_L_pass2.md').read())

"""python summary.py run_*.txt : one line per language from run_solver.py output."""
import re,collections,sys
for f in sys.argv[1:]:
    d=collections.defaultdict(list);a=collections.defaultdict(list)
    for l in open(f,encoding='utf-8'):
        k=re.match(r'(LB 892|both tablets), (.*?): (-\d\.\d+)(?: letters right (\S+))?',l)
        if l[:2]=='##': name=l[3:].strip()
        if k: d[k[1],'real0' if 'real text 0%' in k[2] else 'real' if 'real' in k[2] else 'shuf' if 'shuf' in k[2] else 'tab'].append(float(k[3])); ' 0%' in k[2] and a[k[1]].append(k[4])
    for t in ('LB 892','both tablets'): print(f"{name}\t{t}\ttablet best {max(d[t,'tab']):.3f}\tshuffled {min(d[t,'shuf']):.3f} to {max(d[t,'shuf']):.3f}\tclean real text {min(d[t,'real0']):.3f} to {max(d[t,'real0']):.3f}, letters right {min(a[t])}-{max(a[t])}")

# diagnostic.py copieA copieB corpus cle : mesurer.py inchange, mais le nom propre 114.197.279.414 (Ca-do-ga-n) remplace par une coupure dans les deux copies
import sys, os, runpy
d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, d)
import commun
orig = commun.pages; NOM = ['114', '197', '279', '414']
def pages(f):
    p = orig(f); o = {}
    for k, s in p.items():
        r = []; i = 0
        while i < len(s):
            if [str(x) for x in s[i:i+4]] == NOM: r.append('{'); i += 4
            else: r.append(s[i]); i += 1
        o[k] = r
    return o
commun.pages = pages
sys.argv = [os.path.join(d, 'mesurer.py')] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')

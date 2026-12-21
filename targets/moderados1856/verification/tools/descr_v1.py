import sys,os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import measure_v as M
V=sys.argv[1]
key=M.load_key(V+'/key_v1.tsv'); g=open(V+'/holdout_v1.txt').read().split()
lex={M.norm(w) for w in open(V+'/lexicon_v1.txt') if M.norm(w)}
for p in 'BR':
    gg=[t for t in g if t=='|' or t=='?' or t[0]==p]
    print(p, 'groupes', sum(1 for t in gg if t not in '|'), 'lex', round(M.score_lex(gg,key,lex,4,2,20),4), 'couv', round(sum(1 for t in gg if t in key)/max(1,sum(1 for t in gg if t!='|')),3))

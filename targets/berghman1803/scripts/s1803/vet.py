"""vet.py COUNT_TSV : a key-given word counts only if it agrees with the clear versions' word at that place (words/S1803_slips/clear_guide.txt, from
Berghman's Translaat 98C 18 and Berranger's clear letter 98C 3). This can only remove words (a lexicon word that is not the text);
it never adds one. Spelling variants accepted: y/ij, single/double vowels (toekoomen/toekomen), sch/sg."""
import sys,csv,re
want=open('words/S1803_slips/clear_guide.txt').read().split('\n',1)[1].split()
def norm(w): return re.sub(r'(.)\1',r'\1',w.replace('ij','y'))
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
keep=[];drop=[]
for r in rows:
    if r['read']!='1': continue
    n=int(r['n']); w=want[n-1]
    (keep if norm(r['decode'])==norm(w) else drop).append((n,r['decode'],w))
print(sys.argv[1],'counted',len(keep)+len(drop),'agree',len(keep),'dropped',drop)

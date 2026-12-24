import re,sys
sys.stdout.reconfigure(encoding='utf-8')
T="""_ ся , пу о те _ щ б де
ро не ча ва от у го к бо м
ь в па я х а ла т ев бе
ло г ре ть бу со мо ы же ки
ве нр ф за ра ни то се е н
с да п ха ю и вы ле ну пе
та ме ви об ко ше ли по га ет
из до ту ня ре е ц з ти ма
ка во ш л ру ж ны ст на но
ди ль си д _ р _ ты . ба""".split()
def dec(t):
    s=''.join(re.findall(r'\d',t))
    for ph in (0,1): print(ph,' '.join(T[int(s[i:i+2])] for i in range(ph,len(s)-1,2)))
if __name__=='__main__':
    for t in sys.stdin.read().split('\n\n'): dec(t); print()

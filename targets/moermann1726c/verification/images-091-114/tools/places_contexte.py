# places_contexte.py lignes.tsv : lignes.tsv = numero de cle <tab> phrase lue avec ____ a la place ; ecrit le questionnaire (sans reponse) et le corrige, graine 1
import random,sys
NOMS='385 386 400 403 405 407 456 505x 521 523 556 561 635 652 655 656 687 716 717 763 766 805 810 813 832 861 885 886 888 1001 1022 1023 1030 1057 1060 1061 1068 1082 1083 1102 1111 1113 1152 1173 1176'.replace('505x ','').split()
MOTS='353 355 357 362 365 366 377 380 388 415 423 425 427 431 436 450 461 481 505 508 536 553 576 578 582 583 587 588 601 610 622 623 625 626 632 676 681 707 712 725 727 752 756 757 783 785 822 823 825 827 830 853 877 880 883 1008 1012 1020 1032 1035 1038 1100 1122 1128 1132 1133 1136 1167'.split()
K={r[0]:r[1].split(' / ')[0] for r in (l.split('\t') for l in open('corpus/key-b823cbe3.tsv',encoding='utf-8').read().splitlines()[1:])}
r=random.Random(1); Q=[];R=[]
for i,l in enumerate(open(sys.argv[1],encoding='utf-8').read().splitlines(),1):
    n,p=l.split('\t'); pool=NOMS if n in NOMS else MOTS; c=r.sample([x for x in pool if x!=n and K[x]!=K[n]],5)+[n]; r.shuffle(c)
    Q.append(f'{i}. {p}\n   '+' | '.join(f'{"ABCDEF"[j]}) {K[x]}' for j,x in enumerate(c))); R.append(f'{i}\t{n}\t{"ABCDEF"[c.index(n)]}')
open('contexte-questions.txt','x',encoding='utf-8').write('\n'.join(Q)+'\n'); open('contexte-corrige.tsv','x').write('\n'.join(R)+'\n')

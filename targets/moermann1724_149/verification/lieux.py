LOTS=("S1",)
VOL="149"
PLACES=[
("111D.8","dise tagen","diser tagen","copy B"),
("111D.11","[barre:das]","[barre:daß]","copy B"),
("111D.12","2(0/w)3 khäme","203 khomme","image: a plain zero; copy B"),
("111D.13","[barre:das solches? und hindlich?]","[barre:daß solches und sonderlich]","copy B; image"),
("111D.19","ohnendliche?","wunderliche","copy B; image"),
("111D.26","[barre:hat?] khönte d? meinung","[barre:hätte] khönte der meinung","copy B; image"),
("112G.3","also machte","also erachte","copy B; image"),
("112G.4","die sach gemacht, wie","dise sach gemacht, waß","copy B; image"),
("112G.5","hiengfahls?","hierinfahls","copy B; image"),
("112G.12","iezo?","iezo","copy B"),
("112G.17","Anbey?","Anbey","copy B"),
("112D.13","[barre:als] [ajout:nach?]","[barre:alß] [ajout:nach?]","image: the word above the line is doubtful"),
("112D.15","[barre:habe Selbe?]","[barre:habe Selbe]","image"),
("112D.17","[barre:hatte?]","[barre:...]","image: not read"),
("112D.19","[barre:wissen?]","[barre:...]","image: not read"),
("112D.m1","deßelbigen?","dselbigen","copy B"),
("112D.m2","hatt","habe","copy B; image"),
("104D.3","[barre:hin?]","[barre:...]","image: not read"),
("104D.22","wary?","waren","copy B; image"),
("105G.1","70?","70","image: written over another figure, 0 clear; Nei-be-r-g"),
("105G.20","bzeuget?","bezeiget","copy B; image"),
("105G.23","21(3/w)","213","image: 3 as in 123 and 413; copy B"),
("105G.24","[barre:erst ...]","[barre:erst mit]","copy B; image"),
("105G.m1","x","","a sign, not a number"),
("105D.4","windt","würdt","image, probable"),
("105D.7","22?","22","copy B; image"),
("105D.9","[barre:106?]","[barre:106]","image"),
("105D.17","im?","in","copy B; image"),
("105D.19","[ajout:mit wissen?]","[ajout:mit wissen?]",""),
("106G.12","gnadt","genadt","copy B"),
("106D.2","2(0/w)0","200","copy B; image"),
("106D.8","[barre:15?]","[barre:15]","image"),
("106D.17","Anbey? zu ...","Anbey zu [barre:...]","copy B; image"),
("106D.22","ao?","ao","image"),
]
PLACES=[p for p in PLACES if p[1]!=p[2]]
DOC=[("A","image111-112-1723-12-24","Whole draft to the Elector of Bavaria, Vienna, 24 December 1723, with a postscript (images 111 and 112)",["111D","112G","112D"]),
("B","image104-106-1724-01-05","Whole draft to the Elector of Bavaria, Vienna, 5 January 1724 (images 104 to 106)",["104D","105G","105D","106G","106D"])]
D8={"111D.m4","112G.18","112G.19","104D.m4","106G.7","106D.21","106D.22","106D.m1"}
BAR=set()

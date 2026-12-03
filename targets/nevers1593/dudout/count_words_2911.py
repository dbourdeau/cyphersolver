# word-by-word count, f168 and f209 (29 Nov 2026). class: S sure (key gives it, nothing supplied; one-digit slips under the 14 Nov rule count),
# H hole (supplied letter or word, guessed word, unread groups). before = class before the plate (if different).
import sys, csv  # run: python count_words_2911.py > count_words_2911.tsv
W = {
'f209': [
 ('P1','l\'on','50̄','S',''),('P1','dissuadoit','54 73 17 25 74 55 1 46 83 12','S','spelled disuadoit; 1 = null'),
 ('P1','[?Roy]','99̈','H','99̈ = Pape; the sense wants 98̈ Roy (whole-word group, the 14 Nov rule does not apply)'),
 ('P1','de','80̄','S',''),('P1','rechercher','5̄ 1 42','S','recherche + r, 1 = null'),
 ('P1','[que]','-','H','word supplied, no figure'),('P1','Pape','99̈','S',''),('P1','luy','51̄','S',''),
 ('P1','dones[t]','76̄ 79 18','H','don-e-s, t supplied'),
 ('P1','l\'absoluti[on]','53̄ 90 17 36 77 25 12 83 29̄','H','last group 29̄ = ou where on is wanted (27̄ would be on); not checked on a plate'),
 ('P2','[Duc de Nevers]','88̈','S',''),('P2','allegoyt','97̄ 40 36 76 13','S','alle + g o y t'),('P2','qu\'il','9̄','S',''),
 ('P2','n\'estoyt','38̄ 73̄ 46 76 12','S',''),('P2','besoin','90 69 17 46 73 58','S',''),('P2','qu\'il','9̄','S',''),
 ('P2','alat','34 65 74 13','S','T5: 65 (was read 61); before the plate a[l]la[s]t, a hole','H'),
 ('P2','sans','28','S',''),('P2','cela','85̄ 53̄','S',''),('P2','parce','26̄ 29','S',''),('P2','qu\'il','11̄ 63 77','S','que + il'),
 ('P2','ne','38̄','S',''),('P2','fer[o]it','71 69 42 83 12','H','o supplied'),('P2','rien','32 63 79 58','S',''),
 ('P3','l\'on','65 46 58','S',''),('P3','n\'a','57 34','S',''),
 ('P3','volont[é]','15 46 77 26 58 13','H','T6: 15 = u (was read 11); é supplied, so still a hole'),
 ('P3','d[14]e','55 14 69','H','14 (x) inside de, no one-digit correction gives de'),
 ('P3','contanter','92 36 57 12 74 58 13 79 42','S',''),('P3','le','77 69','S',''),('P3','Pape','21 34 52 79','S','across the line end'),
 ('P3','que','19 35 79','S','19 = qu, the clerk adds u (35); nothing supplied'),('P3','l\'on','65 26 58','S',''),
 ('P3','[y]','(58 57)','H','n\' read, y supplied'),('P3','[a]ille','57 83 84 77 65 1 79','H','57 83 84 where y a i is wanted (Daniel\'s NOTES)'),
 ('P3','poynt','21 46 76 57 13','S',''),
],
'f168': [
 ('1','[Duc de Nevers]','88̈','S',''),('1','ne','38̄','S',''),('1','sera','29 42 74','S',''),('1','receu','32 69 66 9 1 5 79 15','S','66, 9 1 5 nulls (Daniel)'),
 ('1','come','82̄','S',''),('1','[Ambassadeur]','1̈','S',''),('1','pour','19̄','S',''),('1','pluseurs','52 77 35 18 69 25 42 17','S',''),
 ('1','resons','22 79 18 26 58 80 17','S','80 null'),('1','Je','56̄','S',''),('1','luy','51̄','S',''),('1-2','ay','74 / 76','S',''),
 ('2','demande','55 69 45̄ 58 80̄','S',''),('2','come','82̄','S',''),
 ('2','[...]','7̄ 69 2','H','T1: the figure is 7 with a bar (7̄ quelque); quelque + e + 2 gives no word; one word estimated'),
 ('2','Pape','99̈','S',''),('2','voloit','25 36 77 26 87 12','S',''),('2','que','11̄','S',''),('2','j\'y','56̄ 76','S',''),
 ('2','alase','34 65 74 18 69','S',''),('2','el[le]','79 77','H','le supplied'),('2','m\'a','45̄','S',''),('2','dit','96 54 83 12','S','96 null'),
 ('3','n\'avoir','58 92̄','S',''),('3','autre','93̄','S',''),('3','ch{+a}rge','95 27 24 42 40 69','S','24 for 34 (a): one-digit slip inside the word, seen on the image (Daniel\'s re-read 22 Oct)'),
 ('3','ne','38̄','S',''),('3','me','43̄','S',''),('3','declarans','54 79 95 77 34 42 74 58 17','S',''),('3','que','11̄','S',''),('3','j\'y','56̄ 76','S',''),
 ('3','{+a}le','24 65 79','S','24 for 34, as in charge'),
 ('3','[ou]','27̄','H','T2: 27̄ (on) confirmed as written; ou (29̄) is wanted; whole-word group, stays a hole'),
 ('3','non','36̄','S',''),('3','Je','56̄','S',''),('3','me','43̄','S',''),('3','sui[s]','18 35 83','H','s supplied'),
 ('4','content[é]','92 46 57 12 69 57 12','H','c o n t e n t; contenté wants é'),('4','[...]','27 9','H','unread'),
 ('4','de','80̄','S',''),('4','cela','85̄ 53̄','S',''),('4','et','74̄','S',''),('4','luy','51̄','S',''),
 ('4','{+a}y','24 66 76','S','24 for 34, 66 null'),('4','faict','69̄','S',''),('4','pl[a]inte','21 65 73 58 13 79','H','a supplied'),
 ('4','de','80̄','S',''),('4','lettre','47̄','S',''),('4','qu\'il','9̄','S',''),('4','m\'est','43̄ 73̄','S',''),('4','[...]','58 76 12','H','n y t, unread'),
 ('5','faict','69̄','S',''),('5','ale[...]','34 65 69 43 45 8 13','H','"alleguant" would need two changes'),
 ('5','pluseurs','52 65 15 18 79 35 32 17','S',''),('5','resons','22 69 18 26 57 17','S',''),('5','et','74̄','S',''),
 ('5','[...]','10','H','T3: the second figure is 0, so 10 (renvoie) stays, unread'),
 ('5','pour','19̄','S',''),('5','en','79 57','S',''),('5','parler','26̄ 52̄ 32','S',''),('5','[...]','9̄ 5','H','unread'),
 ('5','vous','62','S',''),('5','a','74','S',''),
 ('6','[Cardinal Gondi]','70̈','S',''),('6','[Duc de Mantoue]','89̈','S',''),('6','avec','95̄','S',''),('6','de','80̄','S',''),
 ('6','m\'avenser','43̄ 74 15 79 57 18 69 22','S',''),('6','de','80̄','S',''),('6','plus','20̄','S',''),('6','pour','19̄','S',''),
 ('6','faire','68̄','S',''),('6','ce','85̄','S',''),('6','que','11̄','S',''),('6','m\'a','45̄','S',''),('6','esté','73̄ 12 69','S',''),
 ('6','escrit','70̄','S',''),('6','qui','10̄','S',''),('6','est','73̄','S',''),('6','conforme','92 36 57 71 26 22 49 69','S',''),
 ('7','au','99̄','S','66 null before'),('7','nostre','33̄','S',''),('7','Ce','85̄','S',''),('7','qu\'il','9̄','S',''),('7','faict','69̄','S',''),
 ('7','tenir','44','S',''),('7','segret','29 40 32 69 12','S',''),('7','et','74̄','S',''),('7','le','52̄','S',''),
 ('7','[faire]','6 82̄','H','ct_3986_f168_r2.txt has 6 82̄; f168_corrections.tsv and the reading give 68̄ faire; not settled here'),
 ('7','savoir','24 25 46 83 22','S','24 = sa'),('7','a','34','S',''),('7','[Cardinal Gondi]','70̈','S',''),
 ('7','a','74','S',''),('7','Gondi','40 26 57 54 63','S','T4: 57 (was read 51), 80 and final 1 nulls; before the plate a hole','H'),
 ('8','[...]','53̄ 47̄ 89̄','H','la lettre beaucoup: values, no sentence (extent estimated 3)'),('8','[...]','.','H','(2 of 3)'),('8','[...]','.','H','(3 of 3)'),
 ('8','[?iules]','83 25 77 69 17','H','i u l e s, unread'),
 ('9','s\'est','18 73̄','S',''),('9','nostre','33̄','S',''),('9','[...]','15̄ 18 12 63 26 57','H','propos + s t i o n'),
 ('9','est','73̄','S',''),('9','bruit','87̄','S',''),('9','[?retour]','3̄','H','value, no sentence'),('9','segrete','29 40 42 69 12 79','S',''),
 ('9','tout','45','S',''),('9','yra','76 22 74','S',''),('9','[...]','80 34 77','H','a l, unread'),
]}
out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
out.writerow(['doc','line','word','groups','class','class_before_plate','note'])
for d, ws in W.items():
    s = h = sb = 0
    for w in ws:
        c = w[3]; before = w[5] if len(w) > 5 else c
        out.writerow([d, w[0], w[1], w[2], c, before, w[4]])
        s += c == 'S'; h += c == 'H'; sb += before == 'S'
    n = s + h
    print(f'# {d}: {n} cipher words, sure {s} ({100*s/n:.1f}%), holes {h}; before the plate sure {sb} ({100*sb/n:.1f}%)', file=sys.stderr)

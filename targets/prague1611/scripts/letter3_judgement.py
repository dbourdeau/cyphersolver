# Usage (from the target folder): python3 scripts/letter3_judgement.py decryption/letter3_decode.tsv > reading/letter3_words_judged.tsv
# Builds letter3_reading.tsv from the frozen decode plus the checking agent's word-by-word judgement (9 Dec 2026).
# gloss_probable (cold check, 10 Dec 2026): the key does not give the word and none of the three blind readings of the
# decipherment (transcriptions/raw/blind_2026-12-09_L3.txt, coldcheck_2026-12-10_*) has it or a spelling within two
# letters; the decipherment word was read only by readers who had the decode, so it counts as a hole.
import sys
dec=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if not l.startswith('#')]
R={ # index: (reading, status, note)
1:('von','gloss_probable','cipher l (decodes r) where v is meant; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give Das / Das / Das'),
2:('unseren','probable','first sign doubtful (q or g)'),
3:('ministris','corrected','decode bilfmistris; two doubtful signs and a slip'),
4:('wierdt','read',''),5:('dem','read','decipherer: der'),6:('Kaiser','code_read','code 3; decipherer: Kayser'),
7:('wenig','read',''),8:('zu','read',''),
9:('gemütlicher','gloss_probable','decode gemtlicler; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give genug? / [...]glich / Jmgleich[s?]'),10:('versöhnung','gloss_probable','decode uersömyfng; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give säumnus? / x-sammens / [x]schäuung'),
11:('mit','read',''),12:('dem','read',''),13:('König','code_read','code 6; decipherer: König'),
14:('geratten','probable','decode matches; one doubtful sign'),15:('ich','read',''),16:('fürcht','read',''),17:('die','read',''),
18:('practiken','read',''),19:('werden','read',''),20:('kein','gloss_probable','decode krin; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give bey / bey / bey'),21:('endt','probable','decode matches; one illegible sign'),
22:('haben','read',''),23:('dan','read',''),24:('sich','corrected','decode sch (i left out by the encipherer)'),
25:('etliche','read',''),26:('Herrn?','corrected','decode scr; decipherer struck a word and wrote Herrn (probable); cipher fits neither Herrn nor sehr well'),
27:('wol','read',''),28:('darbey','gloss_probable','decode matches; one doubtful sign; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give dortsij? / dortsij / dessÿ'),29:('befinden','read','decipherer: befindt'),
30:('Malart?','code_hole','code 15; decipherer writes a name read Malart/Malors; person not identified'),
31:('hott (hat)','read','dialect form; decipherer: hatt or soll, undecided on the image'),
32:('ein','corrected','decode eic'),33:('feudum','read',''),
34:('in','gloss_probable','decode matches; first sign doubtful; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give dz / Dz / zu'),35:('Savoia','corrected','decode sayoia (g for v); one doubtful sign'),
36:('70','clear','numeral with superscript m (thousand), not enciphered'),37:('Δ','clear','sign for scudi, with d\'oro above; not enciphered'),
38:('werdt','read','= wert'),39:('erlangt','read',''),40:('Landgraf von Leuchtenberg','code_read','code 11; decipherer writes it out'),
41:('sol','read',''),42:('final','read','reviews 1-2 and this check: decipherer writes final'),43:('prätendiren','read','decode pretendirn'),
44:('Landgraf von Leuchtenberg','code_read','code 11'),45:('expedirt','probable','decode matches; one doubtful sign'),
46:('alles','read',''),47:('allein','read',''),
48:('wie','clear_probable','written in clear German current hand, not cipher (this check); decipherer: wie man sagt'),
49:('man','clear_probable','as above'),50:('sagt','clear_probable','as above'),
51:('vil','read',''),52:('ohne','corrected','decode ?nle'),53:('vorwissen','read',''),54:('des','read',''),55:('Kaisers','code_read','code 3'),
56:('er','read',''),57:('sähe','read',''),58:('gern','gloss_probable','decode germx; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give verschwigen? / verschwigen / verlassen'),59:('das','read','decipherer: dz'),60:('der','read',''),
61:('Kaiser','code_read','code 3'),62:('ins','gloss_probable','decode imxs; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give in d[ie] / in d[ie] / in D[r]eich'),63:('reich','read',''),64:('züge','read','decode zuge'),
65:('es','read',''),66:('wirdt','corrected','decode wirwt'),67:('andern','probable','decode matches; one doubtful sign'),
68:('jetzt','corrected','decode iett'),69:('sehr','read',''),70:('schwer','read',''),71:('fallen','read','decode falen'),
72:('bey','corrected','decode beg'),73:('solcher','gloss_probable','decode salcher; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give jetzigen / jetzigen / allisen'),
74:('beschaffenheit','corrected','split over two cipher groups; second decodes fenhsit'),75:('(cont.)','cont','second half of 74'),
76:('an','read','review 1 saw bey in the decipherment; cipher gives an'),77:('diesem','read',''),78:('hoff','read',''),79:('ferners','read',''),
80:('zu dienen','gloss_probable','decode zudiemfen; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give Zerrüttung / Zerrüttung / Jurlung'),81:('es','gloss_probable','decode er; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give ob / ob / ob'),82:('müst','read',''),83:('einer','gloss_probable','decode einör; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give sein / sein / sein'),
84:('schier','read',''),85:('entweder','read','decode endweder, a period spelling'),86:('bey','probable','decode matches; one doubtful sign'),
87:('den','read','decipherer: dem'),88:('Kaiser','code_read','code 3'),89:('oder','read',''),90:('den','read','decipherer: dem'),
91:('gantzen','corrected','decode ganten'),92:('Haus Österreich','code_read','code 9; decipherer: haus'),93:('in','read',''),
94:('ungnaden','read',''),95:('oder','read',''),96:('doch','read',''),97:('suspicion','corrected','decode su?riciomem'),
98:('kommen','read','decode komen'),99:('die','read',''),100:('union','read',''),101:('der','read',''),102:('andern','read',''),
103:('länder','probable','decode matches; one doubtful sign'),104:('mit','read',''),105:('diesen','gloss_probable','decode dieren; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give dess / dess / dessÿ'),
106:('ist','read',''),107:('auf','read',''),108:('künftigen','gloss_probable','decode künlfftügen; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give Kurtzwyl / Kurtzwyl / hefftigh'),109:('landtag','corrected','decode landag (t supplied)'),
110:('differirt','gloss_probable','decode dilferirt; cold check 10 Dec 2026: the decipherment word was read only with the decode in view; three blind readings of the German give diffamiren / diffamiren / dissoniarn'),
}
print('n\tcipher\tdecode\treading\tstatus\tnote')
for i,d in enumerate(dec,1):
    r=R[i]; print(f'{i}\t{d[0]}\t{d[1]}\t{r[0]}\t{r[1]}\t{r[2]}')

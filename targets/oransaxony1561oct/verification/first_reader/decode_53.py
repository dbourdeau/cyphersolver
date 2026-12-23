K=dict(zip('5 1 x 7 v z B 0 W 3 8 4 F 6 S1 S2 P D E 2 9'.split(),'n e i u r z t g h a b c m l s s p o k d f'.split()))
L=[l.split() for l in open('my_copy_53.txt') if l[0]!='#']; s=[t for l in L for t in l]
words='''neiuuer zeittung hab ich itzmals nichtz uber zu schreiben dan das dem printzen zu hispanien seines hern uatters schuuester
ehlich uermahlet uerden und hieruber diesse lande zu uregieren khomen sollen und dan ein gemein geschreit ist es uuolle der hertzog uon uandosmen
sein konigreich nauarra mit der gute oder krieg uuiederholen mich dunck aber dieuueil der konnig zu franckreich noch io iung ist es uuerd?keinen
furgang geuuinnen'''.split()
out=''.join(K.get(t,'?') for t in s)
print(len(s),'signs');
for l in L: print(''.join(K.get(t,'?') for t in l))
k57=dict(zip('1 3 4 5 6 7 8 9 0 z x v S2 P E D W F'.split(),'e a c h l n b f g d u r t s i o m p'.split()))
print('--- same copy under the key of 57/74 (lines 1-3):')
for l in L[:3]: print(''.join(k57.get(t,'?') for t in l))
a=''.join(words); print('match with word list:',a==out)
import difflib
for o in difflib.SequenceMatcher(None,a,out,autojunk=False).get_opcodes():
    if o[0]!='equal': print(o,a[o[1]-8:o[2]+8],out[o[3]-8:o[4]+8])

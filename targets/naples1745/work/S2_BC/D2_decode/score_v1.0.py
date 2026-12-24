# S2-BC strict count v1.0, held-out letters, first-pass decode with frozen key v1.0.
# Unit = one cipher group (2-digit, or 4-digit beginning with 6). Terminators and lone-digit marks are not units.
# S = group in the frozen key, inside a word that reads as Italian in context.
# E = group of a word that reads only if one group is taken differently (all the word's key groups count E).
# N = group not in the key; or a key group in a word judged nonsense; or a key group whose value does not fit; or letters/endings stuck on an unread stem.
# The judgments below were made by eye on the stamped first-pass decode (word indexes as printed there).
import sys,json,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import decode_v1_0 as d
J={
 'R8121':{'N_words':[1],'E_words':[52],'N_extra':{85:1,21:1,42:1},
   'why':{1:'"laiila": no sense',52:'"incontrontrate" for incontrate: a group doubled',85:'value COTEST does not read here (1 group)',21:'ending o on unread stem 6100',42:'ending e on unread stem 6150'}},
 'R8141':{'N_words':[66],'E_words':[21],'N_extra':{88:2,28:3,76:1,116:1,130:4,132:4},
   'why':{66:'"diteodalla": no sense',21:'"dalr" for dar: one group off',88:'a,f before unread 6027',28:'b,b,e after unread 6031',76:'value SU does not read here',116:'ending i on unread 6158',130:'i,m and i,ta around unread 6315',132:'u,a,r,la after unread 6177'}},
 'R8126':{'N_words':[],'E_words':[30],'E_extra':{3:3},'N_extra':{37:3,70:2},
   'why':{30:'"uisila" for visita: one group off',3:'"di a a" after Salas reads only as "da a" (3 groups E)',37:'u,a and ZIONE after unread 6177',70:'r,e after unread 6328'}},
}
if __name__=='__main__':
    out={}
    for r in ['R8121','R8141','R8126']:
        U=d.units(r,skip_damaged=False); j=J[r]
        S=E=N=0; wS=0; tot=0
        for i,w in enumerate(U):
            g=[(a,v) for a,v in w if '!' not in a]; n=len(g); unk=sum(1 for a,v in g if v is None); kn=n-unk; tot+=n
            if i in j['N_words']: N+=n; continue
            if i in j['E_words']: E+=kn; N+=unk; continue
            ne=j.get('E_extra',{}).get(i,0); nx=j['N_extra'].get(i,0)
            N+=unk+nx; E+=ne; S+=kn-nx-ne
            if unk==0 and nx==0 and ne==0: wS+=n
        assert S+E+N==tot
        out[r]=dict(units=tot,S=S,E=E,N=N,per_unit=round(100*S/tot,1),whole_word_S=wS,whole_word=round(100*wS/tot,1),not_in_key=sum(1 for w in U for a,v in w if '!' not in a and v is None))
        print(r,'units',tot,'S',S,'E',E,'N',N,'S+E+N',S+E+N,'per-unit S %d/%d = %.1f%%'%(S,tot,100*S/tot),'whole-word S %d/%d = %.1f%%'%(wS,tot,100*wS/tot),'not in key',out[r]['not_in_key'])
    json.dump(out,open('score_v1.0.json','w'),indent=1)

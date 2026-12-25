"""Write reading_nl.md from decryption.tsv."""
import pathlib,re
from count import rows,H
FILL={'141R.07':'defluerende','141R.11':'jegent','142L.05':'eviden','142R.16':'Hoogh','143L.33':'bejegenen','145R.07':'H'}
o=[];cur=None
for st,l,rd,nu,al,raw in rows():
    if l!=cur:
        if cur is None or l[:4]!=cur[:4]: o.append('\n\n**['+l[:4]+']** ')
        cur=l
    if st=='clear': rd=rd.replace('[...]',FILL.get(l,'[...]')); o.append(rd+' ')
    elif st=='numeral': o.append(rd+' ')
    elif st in('code','code-new'): o.append('*{'+rd+'}*'+('^new^' if st=='code-new' else '')+' ')
    else: o.append('*'+rd+'*'+('?' if st=='doubt' else '')+' ')
t=''.join(o); t=re.sub(r'(?<=[a-z])- (?=[a-z])','',t); t=re.sub(r' +\n','\n',t); t=re.sub(r' ([:,;])',r'\1',t)
open(H/'reading_nl.md','w').write('''# The States General to Adriaen Paets, The Hague, 25 December 1673

The cipher letter, NL-HaNA 1.01.02 inv. 3932, scans 0141 right to 0146 left. *Italic*: words in cipher, with u for u and v and c for c and k, as the key gives them; words run together are divided. *{Braces}*: code. ^new^: value taken from the clear resolution, not in the published key. [Square brackets] inside an italic word: letters that the numbers do not give, supplied from the clear resolution. ?: a number that is hard to read.
'''+t.rstrip()+'\n')

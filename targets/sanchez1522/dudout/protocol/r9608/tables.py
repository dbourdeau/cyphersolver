"""tables.py : étiquettes de forme (copies R9608) -> A = étiquettes et valeurs du dépôt, inchangées ; B = table publiée de Tomokiyo, lue par forme."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'cle-gelee'))
import decode_signs2 as D2
REPO = dict(D2.SIGN)
# forme (copie) -> étiquette du dépôt. pp et p : sans valeur dans le dépôt (trous dans A).
TO_REPO = {'n':'n','Zt':'Z','bb':'b','b':'b','z':'z','hk':'4','gl':'g','g9':'gp','ql':'9','qp':'q','qq':'Q','pp':'p=','p':'p','P':'P',
  'a0':'ao','tt':'tt','#':'#','ai':'ai','&':'&','t4':'t4','m':'m','m0':'mo','Y0':'Yo','20':'Yo','L0':'Lo','OO':'OO','oo':'oo','3':'3',
  'dd':'3','cf':'cf','B=':'B','X':'X','o':'o','A':'A','qu':'U'}
A = {k: REPO[v] for k, v in TO_REPO.items() if v in REPO}
B = {'n':'a','Zt':'a','bb':'b','b':'l','z':'c','hk':'e','gl':'r','g9':'y','ql':'l','qp':'t','qq':'s','pp':'o','p':'s','P':'f',
  'a0':'p','tt':'p','#':'o','ai':'i','&':'n','t4':'n','m':'u','m0':'i','Y0':'s','20':'t','L0':'s','OO':'g','oo':'d','3':'d',
  'dd':'e','cf':'e','B=':'m','X':'h','o':'x','A':'z','qu':'u'}
SWAP = {'Y0':'t','20':'s','L0':'t','OO':'d','oo':'g','B=':'r','dd':'d','cf':'a','m0':'h','gl':'y','qp':'s','b':'b'}  # l'autre valeur en concurrence
NULLS = {'ll','dt','#o'}
